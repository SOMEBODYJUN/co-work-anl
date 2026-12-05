"""Loopback JSON interface for a model client or a private tool gateway."""

from functools import partial
import hmac
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from importlib.resources import files
import json
from pathlib import Path
import re

from .input import object_fields
from .providers import provider_status
from .service import load, read_for_run, resume, search


MAX_BODY = 2 * 1024 * 1024
RUN_PATH = re.compile(r"/v1/runs/([a-f0-9]{32})(?:/(read|resume))?\Z")
SCHEMA_PATH = re.compile(r"/v1/schemas/(request|entry|report)(?:\.json)?\Z")


class ApiError(Exception):
    def __init__(self, status: int, message: str):
        super().__init__(message)
        self.status = status


class Handler(BaseHTTPRequestHandler):
    def __init__(self, *args, state_dir, provider, token, **kwargs):
        self.state_dir = state_dir
        self.provider = provider
        self.token = token
        super().__init__(*args, **kwargs)

    def setup(self):
        self.request.settimeout(12)
        super().setup()

    def log_message(self, *_):
        # Requests can contain research terms or private access tokens.
        pass

    def _json(self, status, value):
        data = json.dumps(value, ensure_ascii=False, allow_nan=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        if status == 401:
            self.send_header("WWW-Authenticate", 'Bearer realm="Shop Search"')
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(data)

    def _check_access(self):
        port = self.server.server_port
        hosts = ("127.0.0.1", "localhost", f"127.0.0.1:{port}", f"localhost:{port}")
        if self.headers.get("Host", "").casefold() not in hosts or self.headers.get("Origin"):
            raise ApiError(403, "Use a direct machine-to-machine request to the local Shop Search API.")
        if self.token is None:
            return
        actual = self.headers.get_all("Authorization", [])
        expected = f"Bearer {self.token}".encode("ascii")
        if len(actual) != 1 or not hmac.compare_digest(actual[0].encode("latin-1"), expected):
            raise ApiError(401, "A valid Shop Search bearer token is required.")

    def _body(self):
        lengths = self.headers.get_all("Content-Length", [])
        if self.headers.get("Transfer-Encoding") or len(lengths) != 1:
            raise ApiError(400, "Provide one Content-Length header.")
        length = lengths[0]
        if not length.isascii() or not length.isdecimal() or len(length) > 10:
            raise ApiError(400, "Invalid Content-Length.")
        size = int(length)
        if size > MAX_BODY:
            raise ApiError(413, "JSON request body exceeds 2 MiB.")
        if self.headers.get_content_type() != "application/json":
            raise ApiError(415, "Use Content-Type application/json.")
        body = self.rfile.read(size)
        if len(body) != size:
            raise ApiError(400, "Incomplete request body.")
        try:
            return json.loads(body.decode("utf-8"))
        except (ValueError, RecursionError):
            raise ApiError(400, "Invalid JSON body.") from None

    def _route(self):
        data = files("shop_search").joinpath("data")
        if self.command == "GET":
            if self.path == "/v1/workflow":
                return 200, {"workflow": data.joinpath("workflow.md").read_text("utf-8")}
            if self.path == "/v1/search/status":
                return 200, provider_status(self.provider)
            if match := SCHEMA_PATH.fullmatch(self.path):
                return 200, json.loads(data.joinpath("schemas", match[1] + ".json").read_text("utf-8"))
        if self.command == "POST" and self.path == "/v1/runs":
            args = object_fields(self._body(), "body", {"request"})
            return 201, search(args.get("request"), state_dir=self.state_dir, provider=self.provider)

        match = RUN_PATH.fullmatch(self.path)
        if not match:
            raise ApiError(404, "Unknown Shop Search API endpoint.")
        run_id, action = match.groups()
        if self.command == "GET" and action is None:
            return 200, load(run_id, state_dir=self.state_dir)
        if self.command == "POST" and action == "read":
            args = object_fields(self._body(), "body", {"url"})
            return 200, read_for_run(run_id, args.get("url"), state_dir=self.state_dir)
        if self.command == "POST" and action == "resume":
            args = object_fields(self._body(), "body", {"queries", "entries", "extra_queries"})
            return 200, resume(run_id, state_dir=self.state_dir, provider=self.provider, batch_limit=4, **args)
        raise ApiError(405, "Method is not supported at this endpoint.")

    def _dispatch(self):
        try:
            self._check_access()
            code, value = self._route()
        except ApiError as error:
            code, value = error.status, {"error": str(error)}
        except FileNotFoundError:
            code, value = 404, {"error": "Research run not found."}
        except TimeoutError:
            code, value = 408, {"error": "Request body timed out."}
        except OSError:
            code, value = 503, {"error": "Shop Search could not access its state or provider."}
        except ValueError as error:
            code, value = 400, {"error": str(error)[:800]}
        try:
            self._json(code, value)
        except (BrokenPipeError, ConnectionResetError, TimeoutError):
            pass

    do_GET = do_POST = _dispatch


def build_http_server(*, host: str, port: int, state_dir: Path, provider, token: str | None):
    """Keep the built-in server local; TLS termination belongs to a trusted gateway."""
    if host not in {"127.0.0.1", "localhost"}:
        raise ValueError("Shop Search serves on loopback only. Use 127.0.0.1 or localhost.")
    if token is not None and (not token or not all(33 <= ord(char) <= 126 for char in token)):
        raise ValueError("SHOP_SEARCH_API_TOKEN must contain printable ASCII without spaces.")
    handler = partial(Handler, state_dir=state_dir, provider=provider, token=token)
    return ThreadingHTTPServer(("127.0.0.1", port), handler)
