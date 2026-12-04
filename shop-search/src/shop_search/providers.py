"""Search adapters return discovery leads for independent verification."""

from __future__ import annotations

from collections import OrderedDict
from email.utils import parsedate_to_datetime
from http.client import HTTPException
from ipaddress import ip_address
import json
from threading import Lock
import time
from typing import Protocol
from urllib.error import HTTPError
from urllib.parse import SplitResult, urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener


class SearchProvider(Protocol):
    name: str

    def search(self, query: str, *, market: str, limit: int) -> list[dict[str, str]]:
        """Return up to limit discovery leads with URL, title and snippet."""
        ...


class ProviderError(ValueError):
    """A provider failure with an error message suitable for a research log."""


class OfflineProvider:
    name = "offline"

    def search(self, query: str, *, market: str, limit: int) -> list[dict[str, str]]:
        return []


class _RejectRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _web_url(value: object) -> SplitResult | None:
    if not isinstance(value, str) or len(value) > 4096:
        return None
    if "\\" in value or any(
        char.isspace() or ord(char) < 32 or ord(char) == 127 or 0xD800 <= ord(char) <= 0xDFFF
        for char in value
    ):
        return None
    try:
        parsed = urlsplit(value)
        port = parsed.port
        if (parsed.scheme in {"http", "https"} and parsed.hostname
                and parsed.username is None and port != 0):
            return parsed
    except ValueError:
        return None
    return None


def _loopback(hostname: str) -> bool:
    if hostname == "localhost":
        return True
    try:
        return ip_address(hostname).is_loopback
    except ValueError:
        return False


def _retry_after(value: str | None) -> float:
    if value:
        try:
            if value.isascii() and value.isdecimal():
                return float(value)
            return max(0.0, parsedate_to_datetime(value).timestamp() - time.time())
        except (ValueError, TypeError, OverflowError, OSError):
            pass
    return 30.0


def _plain_text(value: object, maximum: int) -> str:
    if not isinstance(value, str):
        return ""
    value = value.encode("utf-8", errors="replace").decode("utf-8")
    clean = "".join(char for char in value if ord(char) >= 32 or char.isspace())
    return " ".join(clean.split())[:maximum]


class SearxngProvider:
    """Use a configured SearXNG instance with JSON enabled and one result page."""

    name = "searxng"
    _max_response_bytes = 1024 * 1024
    _max_results = 100
    _cache_size = 32
    _cache_seconds = 300
    _request_interval = 0.25

    def __init__(self, base_url: str, *, timeout: float = 8.0, retries: int = 1):
        parsed = _web_url(base_url)
        if parsed is None or not base_url.isascii() or parsed.query or parsed.fragment:
            raise ProviderError("SearXNG requires an ASCII base URL without credentials, a query or a fragment.")
        local = _loopback(parsed.hostname)
        if parsed.scheme == "http" and not local:
            raise ProviderError("SearXNG requires HTTPS for a remote instance.")
        if isinstance(timeout, bool) or not isinstance(timeout, (int, float)) or not (0 < timeout <= 60):
            raise ProviderError("SearXNG timeout must be greater than 0 and at most 60 seconds.")
        if type(retries) is not int or not 0 <= retries <= 3:
            raise ProviderError("SearXNG retries must be an integer between 0 and 3.")
        self._endpoint = parsed.geturl().rstrip("/") + "/search"
        self._timeout = timeout
        self._retries = retries
        self._opener = (build_opener(ProxyHandler({}), _RejectRedirect()) if local
                        else build_opener(_RejectRedirect()))
        self._next_request = 0.0
        self._rate_limited_until = 0.0
        self._cache: OrderedDict[tuple[str, str], tuple[float, list[dict[str, str]]]] = OrderedDict()
        self._lock = Lock()
        self.requests_made = 0

    def search(self, query: str, *, market: str, limit: int) -> list[dict[str, str]]:
        if (not isinstance(query, str) or len(query) > 1500 or not query.strip()
                or any(0xD800 <= ord(char) <= 0xDFFF for char in query)):
            raise ProviderError("SearXNG query must be nonempty Unicode text of at most 1500 characters.")
        if type(limit) is not int or limit < 0:
            raise ProviderError("SearXNG result limit must be a nonnegative integer.")
        if not isinstance(market, str):
            raise ProviderError("SearXNG market must be text.")
        if limit == 0:
            return []
        language = "zh-CN" if market.casefold() == "cn" else "all"
        key = (query.strip(), language)
        with self._lock:
            now = time.monotonic()
            cached = self._cache.get(key)
            if cached is not None and now - cached[0] < self._cache_seconds:
                self._cache.move_to_end(key)
                return [result.copy() for result in cached[1][:limit]]

            results = self._search_page(*key)
            self._cache[key] = (time.monotonic(), results)
            self._cache.move_to_end(key)
            if len(self._cache) > self._cache_size:
                self._cache.popitem(last=False)
            return [result.copy() for result in results[:limit]]

    def _search_page(self, query: str, language: str) -> list[dict[str, str]]:
        fields = {"q": query, "format": "json", "language": language, "categories": "general"}
        request = Request(
            self._endpoint,
            data=urlencode(fields).encode("ascii"),
            headers={"Accept": "application/json", "User-Agent": "ShopSearch"},
        )
        for attempt in range(self._retries + 1):
            now = time.monotonic()
            if now < self._rate_limited_until:
                raise ProviderError("SearXNG rate limit is active. Retry later.")
            if now < self._next_request:
                time.sleep(self._next_request - now)
            self._next_request = time.monotonic() + self._request_interval
            self.requests_made += 1
            try:
                with self._opener.open(request, timeout=self._timeout) as response:
                    raw = response.read(self._max_response_bytes + 1)
                break
            except HTTPError as error:
                code = error.code
                retry_after = error.headers.get("Retry-After") if error.headers else None
                error.close()
                if code == 429 or (code == 503 and retry_after):
                    self._rate_limited_until = time.monotonic() + _retry_after(retry_after)
                    raise ProviderError("SearXNG requested a pause. Retry later.") from None
                if code == 403:
                    raise ProviderError("SearXNG returned HTTP 403. Check access and enable search.formats JSON.") from None
                if code not in {408, 500, 502, 503, 504} or attempt == self._retries:
                    raise ProviderError(f"SearXNG returned HTTP {code}.") from None
            except (OSError, HTTPException):
                if attempt == self._retries:
                    raise ProviderError("SearXNG connection failed or timed out.") from None

        if len(raw) > self._max_response_bytes:
            raise ProviderError("SearXNG response exceeds the size limit.")
        try:
            payload = json.loads(raw)
        except (ValueError, RecursionError):
            raise ProviderError("SearXNG returned invalid JSON.") from None
        if not isinstance(payload, dict) or not isinstance(payload.get("results"), list):
            raise ProviderError("SearXNG response has no results list.")
        return self._normalize_results(payload)

    def _normalize_results(self, payload: dict) -> list[dict[str, str]]:
        results = []
        seen_urls = set()
        for result in payload["results"]:
            if not isinstance(result, dict):
                continue
            url = result.get("url")
            if _web_url(url) is None or url in seen_urls:
                continue
            # The URL and returned text remain external research data.
            lead = {"url": url, "title": _plain_text(result.get("title"), 400),
                    "snippet": _plain_text(result.get("content"), 2000)}
            engine = _plain_text(result.get("engine"), 100)
            if engine:
                lead["engine"] = engine
            results.append(lead)
            seen_urls.add(url)
            if len(results) == self._max_results:
                break
        if not results and payload.get("unresponsive_engines"):
            raise ProviderError("SearXNG found no usable results and reported unresponsive engines.")
        return results
