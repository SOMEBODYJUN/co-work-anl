"""Read public source pages through the hosted Jina Reader API."""

from datetime import UTC, datetime, timedelta
from email.utils import parsedate_to_datetime
from http.client import HTTPException
from ipaddress import ip_address
import json
import math
import os
import re
from threading import Lock
import time
from urllib.error import HTTPError
from urllib.parse import parse_qsl, quote, urlsplit, urlunsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


_READER_ENDPOINT = "https://r.jina.ai/"
_TIMEOUT_SECONDS = 18
_UPSTREAM_SECONDS = 12
_MAX_RESPONSE_BYTES = 1024 * 1024
_MAX_TEXT_CHARS = 16_000
_MAX_TOKENS = 5_000
_LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\Z", re.ASCII)
_PRIVATE_SUFFIXES = {"arpa", "example", "home", "internal", "invalid", "lan", "local", "localdomain", "localhost", "onion",
                     "test"}
_PRIVATE_PARAMETERS = {"access_token", "api_key", "apikey", "auth_token", "authorization", "client_secret",
                       "password", "sessionid", "sig", "signature", "token", "x-amz-credential",
                       "x-amz-security-token", "x-amz-signature",
                       "x-goog-credential", "x-goog-signature"}
_ACCESS_SCREEN = re.compile(
    r"(?:^|[|｜–—-]\s*)(?:access denied|just a moment(?:\.\.\.)?|attention required[!！]?|"
    r"verify (?:that )?you are human|(?:re)?captcha|"
    r"checking your browser(?: before accessing [a-z0-9.-]+)?[ .…]*|"
    r"sign in|log in|login|欢迎登录|请先登录|登录|人机验证|安全验证|访问受限|访问被拒绝)"
    r"(?:$|\s*[|｜–—-])", re.IGNORECASE,
)
_PARTIAL_WARNING = re.compile(r"not (?:yet )?fully loaded|incomplete|truncat", re.IGNORECASE)
_cooldown_lock = Lock()
_cooldown_until = 0.0


class _RejectRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _public_url(value):
    if not isinstance(value, str) or not value or len(value) > 4096:
        return None
    if "\\" in value or any(char.isspace() or ord(char) < 32 or ord(char) == 127 for char in value):
        return None
    try:
        parts = urlsplit(value)
        if parts.scheme not in {"https", "http"} or not parts.hostname or parts.username is not None:
            return None
        if parts.port not in (None, 443 if parts.scheme == "https" else 80):
            return None
        host = parts.hostname.rstrip(".").encode("idna").decode("ascii").lower()
        if any(key.casefold() in _PRIVATE_PARAMETERS for key, _ in parse_qsl(parts.query, max_num_fields=256)):
            return None
        try:
            ip_address(host)
        except ValueError:
            pass
        else:
            return None
        labels = host.split(".")
        if (len(labels) < 2 or len(host) > 253 or labels[-1] in _PRIVATE_SUFFIXES
                or not re.match(r"^[a-z]", labels[-1]) or not all(map(_LABEL.fullmatch, labels))
                or host in {"jina.ai", "r.jina.ai", "s.jina.ai"}):
            return None
        path = quote(parts.path or "/", safe="/%:@!$&'()*+,;=-._~")
        query = quote(parts.query, safe="/?%:@!$&'()*+,;=-._~")
        return urlunsplit((parts.scheme, host, path, query, ""))
    except (ValueError, UnicodeError):
        return None


def _text(value):
    if not isinstance(value, str):
        return ""
    return re.sub(r"[\x00-\x08\x0b-\x1f\x7f\ud800-\udfff]", "", value).strip()


def _status_for_http(code):
    if code == 429:
        return "rate_limited"
    if code in {401, 403, 451}:
        return "blocked"
    return "error"


def _retry_after(headers):
    value = headers.get("Retry-After", "")
    if value.isascii() and value.isdecimal() and len(value) <= 10:
        return int(value)
    try:
        return max(0, math.ceil((parsedate_to_datetime(value) - datetime.now(UTC)).total_seconds()))
    except (OverflowError, TypeError, ValueError):
        return None


def _set_cooldown(seconds):
    global _cooldown_until
    with _cooldown_lock:
        _cooldown_until = max(_cooldown_until, time.monotonic() + seconds)


def _cooldown_remaining():
    with _cooldown_lock:
        return max(0, math.ceil(_cooldown_until - time.monotonic()))


def _rate_limited(result, seconds, error):
    return dict(result, status="rate_limited", error=error, retry_after_seconds=seconds,
                retry_at=(datetime.now(UTC) + timedelta(seconds=seconds)).isoformat())


def _result():
    return {
        "provider": "jina-reader",
        "requested_url": None,
        "url": None,
        "at": datetime.now(UTC).isoformat(),
        "status": "error",
        "http_requests": 0,
        "http_status": None,
        "origin_http_status": None,
        "title": "",
        "text": "",
        "description": "",
        "published_at": None,
        "truncated": False,
        "warning": None,
        "error": None,
        "retry_after_seconds": None,
        "retry_at": None,
    }


def read_source(url: str) -> dict:
    """Extract untrusted text from a public page, with access and truncation status."""
    result = _result()
    target = _public_url(url)
    if not target:
        return dict(result, status="invalid_url", error="Use a public HTTP(S) URL without credentials.")
    result["requested_url"] = target
    if remaining := _cooldown_remaining():
        return _rate_limited(result, remaining, "Reader cooldown is active.")
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "User-Agent": "ShopSearch",
        "X-Timeout": str(_UPSTREAM_SECONDS),
        "X-Retain-Images": "none",
        "X-Max-Tokens": str(_MAX_TOKENS),
        "X-Robots-Txt": "ShopSearch",
    }
    key = os.getenv("JINA_API_KEY")
    if key:
        if not re.fullmatch(r"[!-~]+", key):
            return dict(result, error="Check JINA_API_KEY configuration.")
        headers["Authorization"] = f"Bearer {key}"
    request = Request(_READER_ENDPOINT, data=json.dumps({"url": target}).encode("ascii"), headers=headers)
    result["http_requests"] = 1
    try:
        with build_opener(_RejectRedirect()).open(request, timeout=_TIMEOUT_SECONDS) as response:
            result["http_status"] = response.status
            data = response.read(_MAX_RESPONSE_BYTES + 1)
    except HTTPError as error:
        with error:
            status = _status_for_http(error.code)
            result["http_status"] = error.code
            message = f"Reader returned HTTP {error.code}."
            after = _retry_after(error.headers) if error.headers else None
            if status == "rate_limited" or (error.code == 503 and after is not None):
                # Reuse the upstream delay across concurrent calls in this process.
                seconds = after if after is not None else 60
                _set_cooldown(seconds)
                return _rate_limited(result, seconds, message)
            return dict(result, status=status, retry_after_seconds=after, error=message)
    except (OSError, HTTPException):
        return dict(result, error="Reader connection failed or timed out.")
    if len(data) > _MAX_RESPONSE_BYTES:
        return dict(result, error="Reader response exceeds the size limit.")
    try:
        body = json.loads(data)
    except (ValueError, RecursionError):
        return dict(result, error="Reader returned invalid JSON.")
    return _page_data(result, body)


def _page_data(result, body):
    if not isinstance(body, dict) or not isinstance(page := body.get("data"), dict):
        return dict(result, error="Reader response contains no page record.")
    source = _public_url(page.get("url"))
    final = _public_url(page["finalUrl"]) if page.get("finalUrl") else source
    if not source or not final:
        return dict(result, error="Reader returned no valid public source URL.")
    result["url"] = final
    code = page.get("httpStatus")
    if type(code) is int and 100 <= code <= 599:
        result["origin_http_status"] = code
        if code >= 400:
            return dict(result, status=_status_for_http(code), error=f"Page returned HTTP {code}.")
    title = _text(page.get("title"))[:500]
    content = _text(page.get("content"))
    content_header = content.split("\n", 1)[0].lstrip("#* ").rstrip("* ")
    if _ACCESS_SCREEN.search(title) or _ACCESS_SCREEN.fullmatch(content_header):
        return dict(result, title=title, status="blocked", error="Page requires access or verification.")
    if not content.strip(" .-#*\n\t"):
        return dict(result, title=title, status="empty", error="Reader extracted no page text.")
    warning = _text(page.get("warning"))[:500]
    usage = page.get("usage")
    tokens = usage.get("tokens") if isinstance(usage, dict) else None
    truncated = len(content) > _MAX_TEXT_CHARS or (type(tokens) is int and tokens >= _MAX_TOKENS)
    return dict(
        result,
        title=title,
        description=_text(page.get("description"))[:600],
        published_at=_text(page.get("publishedTime"))[:80] or None,
        text=content[:_MAX_TEXT_CHARS],
        status="partial" if truncated or _PARTIAL_WARNING.search(warning) or result["http_status"] == 206 else "read",
        warning=warning or None,
        truncated=truncated,
    )
