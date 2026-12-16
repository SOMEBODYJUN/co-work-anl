"""Search adapters return discovery leads for independent verification."""

from __future__ import annotations

from datetime import UTC
from email.utils import parsedate_to_datetime
from http.client import HTTPException
from ipaddress import ip_address
import json
import os
from pathlib import Path
from threading import Lock
import time
from typing import Protocol
from urllib.error import HTTPError
from urllib.parse import SplitResult, urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

from .provider_state import ProviderState, ProviderStateBusy, ProviderStateError, digest


ROUTE_NAMES = ("searxng", "searxng_secondary", "tavily")
PROVIDER_NAMES = ("auto", *ROUTE_NAMES, "offline")


class SearchProvider(Protocol):
    name: str

    def search(self, query: str, *, market: str, limit: int) -> list[dict[str, str]]:
        """Return up to limit discovery leads with URL, title and snippet."""
        ...


class ProviderError(ValueError):
    """A provider failure with an error message suitable for a research log."""


class ProviderUnavailable(ProviderError):
    """Pause a batch when further calls would hit the same access or rate limit."""

    def __init__(self, message: str, *, retry_at: float | None = None, http_status: int | None = None,
                 status: str = "unavailable"):
        super().__init__(message)
        self.retry_at = retry_at
        self.retryable = retry_at is not None
        self.http_status = http_status
        self.status = status


class ProviderBudgetExhausted(ProviderUnavailable):
    """A route could not run within the caller's remaining budget."""

    def __init__(self):
        super().__init__("Search provider budget exhausted.", status="budget")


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
                seconds = float(value)
                return min(seconds, 253402300799.0 - time.time())
            date = parsedate_to_datetime(value)
            date = date if date.tzinfo else date.replace(tzinfo=UTC)
            return max(0.0, date.timestamp() - time.time())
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

    def __init__(self, *, timeout: float, retries: int, scope: str,
                 state_dir: Path | None, local: bool = False):
        if isinstance(timeout, bool) or not isinstance(timeout, (int, float)) or not (0 < timeout <= 60):
            raise ProviderError(f"{self.name} timeout must be greater than 0 and at most 60 seconds.")
        if type(retries) is not int or not 0 <= retries <= 3:
            raise ProviderError(f"{self.name} retries must be an integer between 0 and 3.")
        self._timeout = timeout
        self.max_http_attempts = retries + 1
        self._opener = (build_opener(ProxyHandler({}), _RejectRedirect()) if local
                        else build_opener(_RejectRedirect()))
        self._state = ProviderState(state_dir, scope)
        self.resource_key = self._state.key
        self._lock = Lock()
        self.requests_made = 0
        self.last_credits: int | None = None
        self.last_unresponsive_engines: list[str] = []
        self.last_attempts: list[dict] = []
        self.last_provider: str | None = None
        self._cache_hit = False

    def search(self, query: str, *, market: str, limit: int, attempt_budget: int | None = None,
               deadline: float | None = None) -> list[dict[str, str]]:
        with self._lock:
            self.last_credits = None
            self.last_unresponsive_engines = []
            self.last_provider = None
            self._cache_hit = False
            self.last_attempts = []
            before = self.requests_made
            receipt = {"provider": self.name}
            try:
                with self._state.access(deadline=deadline) as state:
                    results = self._search(query, market, limit, state, attempt_budget, deadline)
                receipt["status"] = "results" if results else "empty"
                receipt["results"] = len(results)
                self.last_provider = self.name
                return results
            except ProviderUnavailable as exc:
                receipt.update(status=exc.status, error=str(exc))
                if exc.retry_at is not None:
                    receipt["retry_at"] = exc.retry_at
                if exc.http_status is not None:
                    receipt["http_status"] = exc.http_status
                raise
            except ProviderStateError:
                receipt.update(status="error", error="Provider state is unavailable.")
                raise ProviderError("Provider state is unavailable.") from None
            except ProviderStateBusy:
                error = ProviderBudgetExhausted()
                receipt.update(status=error.status, error=str(error))
                raise error from None
            except ProviderError as exc:
                receipt.update(status="error", error=str(exc))
                raise
            finally:
                receipt["http_requests"] = self.requests_made - before
                if self.name == "tavily":
                    if not receipt["http_requests"]:
                        self.last_credits = 0
                    receipt["credits"] = self.last_credits
                if self.last_unresponsive_engines:
                    receipt["unresponsive_engines"] = self.last_unresponsive_engines.copy()
                if self._cache_hit:
                    receipt["cache_hit"] = True
                self.last_attempts = [receipt]

    def _search(self, query: str, market: str, limit: int, state: dict,
                attempt_budget: int | None, deadline: float | None) -> list[dict[str, str]]:
        if (not isinstance(query, str) or len(query) > 1500 or not query.strip()
                or any(0xD800 <= ord(char) <= 0xDFFF for char in query)):
            raise ProviderError(f"{self.name} query must be nonempty Unicode text of at most 1500 characters.")
        if type(limit) is not int or limit < 0:
            raise ProviderError(f"{self.name} result limit must be a nonnegative integer.")
        if not isinstance(market, str):
            raise ProviderError(f"{self.name} market must be text.")
        if limit == 0:
            return []
        market = "cn" if market.casefold() == "cn" else "all"
        key = digest(f"{market}\0{query.strip()}")
        cache = state["cache"]
        cached = cache.get(key)
        if cached is not None and time.time() < cached[0]:
            self._cache_hit = True
            self.last_credits = self._cache_credits
            return [result.copy() for result in cached[1][:limit]]

        results = self._search_page(self._make_request(query.strip(), market), state, attempt_budget, deadline)
        if not self.last_unresponsive_engines:
            cache.pop(key, None)
            cache[key] = [time.time() + self._cache_seconds, results]
            if len(cache) > self._cache_size:
                cache.pop(next(iter(cache)))
        return [result.copy() for result in results[:limit]]

    def _search_page(self, request: Request, state: dict, attempt_budget: int | None,
                     deadline: float | None) -> list[dict[str, str]]:
        if time.time() < (retry_at := state.get("retry_at", 0)):
            raise ProviderUnavailable(f"{self.name} rate limit is active. Retry later.",
                                      retry_at=retry_at, status="cooldown")
        if time.time() < state.get("access_until", 0):
            raise ProviderUnavailable(f"{self.name} recently denied access. Check its configuration.")
        attempts = self.max_http_attempts if attempt_budget is None else min(self.max_http_attempts, attempt_budget)
        if attempts <= 0:
            raise ProviderBudgetExhausted()
        for attempt in range(attempts):
            wait = max(0.0, state.get("next_request_at", 0) - time.time())
            if deadline is not None and time.monotonic() + wait >= deadline:
                raise ProviderBudgetExhausted()
            if wait:
                time.sleep(wait)
            timeout = self._timeout if deadline is None else min(self._timeout, deadline - time.monotonic())
            if timeout <= 0:
                raise ProviderBudgetExhausted()
            state["next_request_at"] = time.time() + self._request_interval
            self.requests_made += 1
            try:
                with self._opener.open(request, timeout=timeout) as response:
                    raw = response.read(self._max_response_bytes + 1)
                break
            except HTTPError as error:
                code = error.code
                retry_after = error.headers.get("Retry-After") if error.headers else None
                error.close()
                if code == 429 or (code in {503, 432, 433} and retry_after):
                    retry_at = time.time() + max(self._request_interval, _retry_after(retry_after))
                    state["retry_at"] = retry_at
                    raise ProviderUnavailable(f"{self.name} requested a pause. Retry later.",
                                              retry_at=retry_at, http_status=code, status="rate_limited") from None
                if code in {401, 403, 432, 433}:
                    state["access_until"] = time.time() + 60
                    raise ProviderUnavailable(self._http_error(code), http_status=code) from None
                if code not in {408, 500, 502, 503, 504} or attempt == attempts - 1:
                    raise ProviderError(self._http_error(code)) from None
            except (OSError, HTTPException):
                if attempt == attempts - 1:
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

    def __init__(self, base_url: str, *, timeout: float = 8.0, retries: int = 1,
                 name: str = "searxng", state_dir: Path | None = None):
        parsed = _web_url(base_url)
        if parsed is None or not base_url.isascii() or parsed.query or parsed.fragment:
            raise ProviderError("SearXNG requires an ASCII base URL without credentials, a query or a fragment.")
        local = _loopback(parsed.hostname)
        if parsed.scheme == "http" and not local:
            raise ProviderError("SearXNG requires HTTPS for a remote instance.")
        self.name = name
        host = parsed.hostname
        if ":" in host:
            host = f"[{host}]"
        default_port = 80 if parsed.scheme == "http" else 443
        port = "" if parsed.port in (None, default_port) else f":{parsed.port}"
        self._endpoint = f"{parsed.scheme}://{host}{port}{parsed.path.rstrip('/')}/search"
        super().__init__(timeout=timeout, retries=retries, local=local,
                         scope=f"searxng:{self._endpoint}", state_dir=state_dir)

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

    def __init__(self, api_key: str, *, timeout: float = 12.0, state_dir: Path | None = None):
        if not api_key or not all(33 <= ord(char) <= 126 for char in api_key):
            raise ProviderError("Configure a valid TAVILY_API_KEY in the environment.")
        self._api_key = api_key
        # A timed-out request may already have consumed credits.
        super().__init__(timeout=timeout, retries=0, scope=f"tavily:{digest(api_key)}", state_dir=state_dir)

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


class RoutedProvider:
    """Use an explicit sequence of authorized services, stopping at the first results."""

    name = "auto"

    def __init__(self, providers: list[_JsonSearchProvider]):
        # Aliases for the same service share its cache and cooldown and are never tried twice.
        unique = {}
        for provider in providers:
            unique.setdefault(provider.resource_key, provider)
        self.providers = tuple(unique.values())
        self.max_http_attempts = sum(provider.max_http_attempts for provider in self.providers)
        self.requests_made = 0
        self.last_attempts: list[dict] = []
        self.last_credits: int | None = None
        self.last_unresponsive_engines: list[str] = []
        self.last_provider: str | None = None
        self._lock = Lock()

    def search(self, query: str, *, market: str, limit: int, attempt_budget: int | None = None,
               deadline: float | None = None) -> list[dict[str, str]]:
        with self._lock:
            self.last_attempts = []
            self.last_credits = None
            self.last_unresponsive_engines = []
            self.last_provider = None
            return self._search(query, market, limit, attempt_budget, deadline)

    def _search(self, query, market, limit, attempt_budget, deadline):
        used = 0
        failed = []
        for provider in self.providers:
            remaining = None if attempt_budget is None else attempt_budget - used
            try:
                results = provider.search(query, market=market, limit=limit,
                                          attempt_budget=remaining, deadline=deadline)
            except ProviderError as exc:
                failed.append(exc)
                results = []
            finally:
                self.last_attempts.extend(provider.last_attempts)
                count = sum(receipt["http_requests"] for receipt in provider.last_attempts)
                used += count
                self.requests_made += count
                self.last_unresponsive_engines = list(dict.fromkeys(
                    self.last_unresponsive_engines + provider.last_unresponsive_engines))
                if provider.name == "tavily":
                    self.last_credits = provider.last_credits
            if results:
                self.last_provider = provider.name
                return [{**lead, "provider": provider.name} for lead in results]
        if any(isinstance(error, ProviderBudgetExhausted) for error in failed):
            raise ProviderBudgetExhausted()
        if any(receipt["status"] == "empty" for receipt in self.last_attempts):
            return []
        if failed and all(isinstance(error, ProviderUnavailable) for error in failed):
            retry_times = [error.retry_at for error in failed if error.retry_at is not None]
            if retry_times:
                raise ProviderUnavailable("No search route is available. A route is cooling down.",
                                          retry_at=min(retry_times), status="cooldown")
            raise ProviderUnavailable("No search route is available. Check provider access and configuration.")
        raise ProviderError("No search route succeeded. See the individual provider attempts.")


def configured_provider(name: str | None = None, *, searxng_url: str | None = None,
                        state_dir: Path | None = None) -> SearchProvider:
    """Select a single provider or a sequence explicitly enabled by the operator."""
    endpoint = searxng_url or os.getenv("SHOP_SEARCH_SEARXNG_URL")
    selected = name or os.getenv("SHOP_SEARCH_PROVIDER") or ("searxng" if endpoint else "offline")
    if selected == "offline":
        return OfflineProvider()
    cache_root = os.getenv("SHOP_SEARCH_PROVIDER_STATE_DIR")
    storage = Path(cache_root).expanduser() if cache_root else (state_dir / "providers" if state_dir else None)
    inputs = {
        "searxng": endpoint,
        "searxng_secondary": os.getenv("SHOP_SEARCH_SEARXNG_SECONDARY_URL"),
        "tavily": os.getenv("TAVILY_API_KEY"),
    }

    def build(route):
        value = inputs[route]
        if route == "tavily":
            return TavilyProvider(value, state_dir=storage)
        return SearxngProvider(value, name=route, state_dir=storage)

    if selected in ROUTE_NAMES:
        return build(selected) if inputs[selected] else UnconfiguredProvider(selected)
    if selected == "auto":
        order = os.getenv("SHOP_SEARCH_ROUTE", ",".join(ROUTE_NAMES)).split(",")
        routes = tuple(dict.fromkeys(route.strip() for route in order))
        if any(route not in ROUTE_NAMES for route in routes):
            raise ProviderError("SHOP_SEARCH_ROUTE must list searxng, searxng_secondary or tavily.")
        providers = [build(route) for route in routes if inputs[route]]
        return RoutedProvider(providers) if providers else UnconfiguredProvider(selected)
    raise ProviderError(f"SHOP_SEARCH_PROVIDER must be one of: {', '.join(PROVIDER_NAMES)}.")


def provider_for_query(provider: SearchProvider, requested: str | None) -> SearchProvider | None:
    """Narrow an active configuration. Never construct or enable a service from a query."""
    if requested is None:
        return provider
    routes = provider.providers if isinstance(provider, RoutedProvider) else (provider,)
    return next((route for route in routes if route.name == requested), None)


def provider_status(provider: SearchProvider | None) -> dict:
    status = {
        "provider": provider.name if provider else "offline",
        "configured": provider is not None and not isinstance(provider, OfflineProvider),
    }
    if isinstance(provider, RoutedProvider):
        status["routes"] = [route.name for route in provider.providers]
    return status
