"""Search adapters return discovery leads for independent verification."""

from __future__ import annotations

from collections import OrderedDict
from email.utils import parsedate_to_datetime
from http.client import HTTPException
from ipaddress import ip_address
import json
import os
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


class ProviderUnavailable(ProviderError):
    """Pause a batch when further calls would hit the same access or rate limit."""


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


class _JsonSearchProvider:
    _max_response_bytes = 1024 * 1024
    _max_results = 100
    _cache_size = 32
    _cache_seconds = 300
    _request_interval = 0.25
    _cache_credits = None

    def __init__(self, *, timeout: float, retries: int, local: bool = False):
        if isinstance(timeout, bool) or not isinstance(timeout, (int, float)) or not (0 < timeout <= 60):
            raise ProviderError(f"{self.name} timeout must be greater than 0 and at most 60 seconds.")
        if type(retries) is not int or not 0 <= retries <= 3:
            raise ProviderError(f"{self.name} retries must be an integer between 0 and 3.")
        self._timeout = timeout
        self._retries = retries
        self._opener = (build_opener(ProxyHandler({}), _RejectRedirect()) if local
                        else build_opener(_RejectRedirect()))
        self._next_request = 0.0
        self._rate_limited_until = 0.0
        self._cache: OrderedDict[tuple[str, str], tuple[float, list[dict[str, str]]]] = OrderedDict()
        self._lock = Lock()
        self.requests_made = 0
        self.last_credits: int | None = None
        self.last_unresponsive_engines: list[str] = []

    def search(self, query: str, *, market: str, limit: int) -> list[dict[str, str]]:
        with self._lock:
            self.last_credits = None
            self.last_unresponsive_engines = []
            return self._search(query, market, limit)

    def _search(self, query: str, market: str, limit: int) -> list[dict[str, str]]:
        if (not isinstance(query, str) or len(query) > 1500 or not query.strip()
                or any(0xD800 <= ord(char) <= 0xDFFF for char in query)):
            raise ProviderError(f"{self.name} query must be nonempty Unicode text of at most 1500 characters.")
        if type(limit) is not int or limit < 0:
            raise ProviderError(f"{self.name} result limit must be a nonnegative integer.")
        if not isinstance(market, str):
            raise ProviderError(f"{self.name} market must be text.")
        if limit == 0:
            return []
        key = (query.strip(), "cn" if market.casefold() == "cn" else "all")
        cached = self._cache.get(key)
        if cached is not None and time.monotonic() - cached[0] < self._cache_seconds:
            self._cache.move_to_end(key)
            self.last_credits = self._cache_credits
            return [result.copy() for result in cached[1][:limit]]

        results = self._search_page(self._make_request(*key))
        if not self.last_unresponsive_engines:
            self._cache[key] = (time.monotonic(), results)
            self._cache.move_to_end(key)
            if len(self._cache) > self._cache_size:
                self._cache.popitem(last=False)
        return [result.copy() for result in results[:limit]]

    def _search_page(self, request: Request) -> list[dict[str, str]]:
        for attempt in range(self._retries + 1):
            now = time.monotonic()
            if now < self._rate_limited_until:
                raise ProviderUnavailable(f"{self.name} rate limit is active. Retry later.")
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
                    raise ProviderUnavailable(f"{self.name} requested a pause. Retry later.") from None
                if code in {401, 403, 432, 433}:
                    raise ProviderUnavailable(self._http_error(code)) from None
                if code not in {408, 500, 502, 503, 504} or attempt == self._retries:
                    raise ProviderError(self._http_error(code)) from None
            except (OSError, HTTPException):
                if attempt == self._retries:
                    raise ProviderError(f"{self.name} connection failed or timed out.") from None

        if len(raw) > self._max_response_bytes:
            raise ProviderError(f"{self.name} response exceeds the size limit.")
        try:
            payload = json.loads(raw)
        except (ValueError, RecursionError):
            raise ProviderError(f"{self.name} returned invalid JSON.") from None
        if not isinstance(payload, dict) or not isinstance(payload.get("results"), list):
            raise ProviderError(f"{self.name} response has no results list.")
        return self._normalize_results(payload)

    def _http_error(self, code: int) -> str:
        return f"{self.name} returned HTTP {code}."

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
            engines = result.get("engines")
            if isinstance(engines, list):
                names = [_plain_text(name, 100) for name in engines[:20]]
                if names := list(dict.fromkeys(filter(None, names))):
                    lead["engines"] = ", ".join(names)
            results.append(lead)
            seen_urls.add(url)
            if len(results) == self._max_results:
                break
        return results


class SearxngProvider(_JsonSearchProvider):
    """Use a configured SearXNG instance with JSON enabled and one result page."""

    name = "searxng"

    def __init__(self, base_url: str, *, timeout: float = 8.0, retries: int = 1):
        parsed = _web_url(base_url)
        if parsed is None or not base_url.isascii() or parsed.query or parsed.fragment:
            raise ProviderError("SearXNG requires an ASCII base URL without credentials, a query or a fragment.")
        local = _loopback(parsed.hostname)
        if parsed.scheme == "http" and not local:
            raise ProviderError("SearXNG requires HTTPS for a remote instance.")
        self._endpoint = parsed.geturl().rstrip("/") + "/search"
        super().__init__(timeout=timeout, retries=retries, local=local)

    def _make_request(self, query: str, market: str) -> Request:
        fields = {"q": query, "format": "json", "language": "zh-CN" if market == "cn" else "all",
                  "categories": "general"}
        return Request(
            self._endpoint,
            data=urlencode(fields).encode("ascii"),
            headers={"Accept": "application/json", "User-Agent": "ShopSearch"},
        )

    def _http_error(self, code: int) -> str:
        if code == 403:
            return "SearXNG returned HTTP 403. Check access and enable search.formats JSON."
        return super()._http_error(code)

    def _normalize_results(self, payload: dict) -> list[dict[str, str]]:
        engines = payload.get("unresponsive_engines")
        if isinstance(engines, list):
            for item in engines[:20]:
                if isinstance(item, list) and item and (name := _plain_text(item[0], 100)):
                    self.last_unresponsive_engines.append(name)
        results = super()._normalize_results(payload)
        if not results and self.last_unresponsive_engines:
            raise ProviderError("SearXNG found no usable results and reported unresponsive engines.")
        return results


class TavilyProvider(_JsonSearchProvider):
    """Use the Tavily web search API at basic credit cost per request."""

    name = "tavily"
    _endpoint = "https://api.tavily.com/search"
    _max_results = 20
    _cache_credits = 0

    def __init__(self, api_key: str, *, timeout: float = 12.0):
        if not api_key or not all(33 <= ord(char) <= 126 for char in api_key):
            raise ProviderError("Configure a valid TAVILY_API_KEY in the environment.")
        self._api_key = api_key
        # A timed-out request may already have consumed credits.
        super().__init__(timeout=timeout, retries=0)

    def _make_request(self, query: str, market: str) -> Request:
        fields = {
            "query": query, "topic": "general", "search_depth": "basic", "auto_parameters": False,
            "max_results": self._max_results, "include_answer": False, "include_raw_content": False,
            "include_usage": True,
        }
        if market == "cn":
            fields["country"] = "china"
        return Request(
            self._endpoint,
            data=json.dumps(fields, ensure_ascii=False).encode("utf-8"),
            headers={"Authorization": f"Bearer {self._api_key}", "Accept": "application/json",
                     "Content-Type": "application/json", "User-Agent": "ShopSearch"},
        )

    def _normalize_results(self, payload: dict) -> list[dict[str, str]]:
        usage = payload.get("usage")
        credits = usage.get("credits") if isinstance(usage, dict) else None
        self.last_credits = credits if type(credits) is int and credits >= 0 else None
        return super()._normalize_results(payload)

    def _http_error(self, code: int) -> str:
        if code in {401, 403}:
            return f"Tavily returned HTTP {code}. Check the API key and access."
        if code in {432, 433}:
            return f"Tavily returned HTTP {code}. Check account usage limits."
        return super()._http_error(code)


class UnconfiguredProvider(OfflineProvider):
    def __init__(self, name: str):
        self.name = name


def configured_provider(name: str | None = None, *, searxng_url: str | None = None) -> SearchProvider:
    """Resolve one provider without falling back to another search service."""
    endpoint = searxng_url or os.getenv("SHOP_SEARCH_SEARXNG_URL")
    selected = name or os.getenv("SHOP_SEARCH_PROVIDER") or ("searxng" if endpoint else "offline")
    if selected == "searxng":
        return SearxngProvider(endpoint) if endpoint else UnconfiguredProvider(selected)
    if selected == "tavily":
        key = os.getenv("TAVILY_API_KEY")
        return TavilyProvider(key) if key else UnconfiguredProvider(selected)
    if selected == "offline":
        return OfflineProvider()
    raise ProviderError("SHOP_SEARCH_PROVIDER must be searxng, tavily or offline.")


def provider_status(provider: SearchProvider | None) -> dict:
    return {
        "provider": provider.name if provider else "offline",
        "configured": provider is not None and not isinstance(provider, OfflineProvider),
    }
