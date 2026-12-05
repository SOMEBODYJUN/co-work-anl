"""Standard-library Shop Search API example for a tool-calling host."""

import argparse
import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlsplit
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class ShopSearchClient:
    def __init__(self, endpoint, token=None):
        parts = urlsplit(endpoint)
        if not parts.hostname or parts.username is not None or parts.query or parts.fragment:
            raise ValueError("Set a Shop Search service URL without credentials, queries or fragments.")
        local = parts.hostname in {"127.0.0.1", "localhost", "::1"}
        if parts.scheme != "https" and not (parts.scheme == "http" and local):
            raise ValueError("Use HTTPS for a non-local Shop Search service.")
        self.endpoint = endpoint.rstrip("/")
        self.headers = {"Accept": "application/json", "Content-Type": "application/json"}
        if token:
            self.headers["Authorization"] = f"Bearer {token}"
        self.opener = build_opener(NoRedirect(), ProxyHandler({})) if local else build_opener(NoRedirect())

    def call(self, path, payload=None):
        data = None if payload is None else json.dumps(payload, ensure_ascii=False).encode("utf-8")
        request = Request(self.endpoint + path, data=data, headers=self.headers)
        try:
            with self.opener.open(request, timeout=120) as response:
                return json.load(response)
        except HTTPError as error:
            error.close()
            raise RuntimeError(f"Shop Search {request.get_method()} {path} returned HTTP {error.code}.") from None
        except URLError:
            raise RuntimeError(f"Shop Search {request.get_method()} {path} could not be reached.") from None

    def workflow(self):
        return self.call("/v1/workflow")

    def status(self):
        return self.call("/v1/search/status")

    def start(self, request):
        return self.call("/v1/runs", {"request": request})

    def report(self, run_id):
        return self.call(f"/v1/runs/{quote(run_id, safe='')}")

    def resume(self, run_id, *, queries=None, entries=None, extra_queries=0):
        payload = {"extra_queries": extra_queries}
        if queries is not None:
            payload["queries"] = queries
        if entries is not None:
            payload["entries"] = entries
        return self.call(f"/v1/runs/{quote(run_id, safe='')}/resume", payload)

    def read(self, run_id, public_url):
        return self.call(f"/v1/runs/{quote(run_id, safe='')}/read", {"url": public_url})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--endpoint", default=os.getenv("SHOP_SEARCH_API_URL", "http://127.0.0.1:8787"))
    parser.add_argument("need", nargs="?", help="create a run for this exact shopping need")
    parser.add_argument("--query", action="append", help="submit an AI-authored query, repeat for several")
    parser.add_argument("--read", metavar="URL", help="read and record this public source in the new run")
    args = parser.parse_args()
    if not args.need and (args.query or args.read):
        parser.error("A shopping need is required to create a run before searching or reading.")
    try:
        client = ShopSearchClient(args.endpoint, os.getenv("SHOP_SEARCH_API_TOKEN"))
        if not args.need:
            output = client.status()
        else:
            client.workflow()
            report = client.start({"need": args.need, "market": "cn", "depth": "quick"})
            run_id = report["run_id"]
            if args.query:
                report = client.resume(run_id, queries=args.query)
                while report["stop_reason"] == "batch_limit" and report["pending_queries"]:
                    report = client.resume(run_id)
            if args.read:
                client.read(run_id, args.read)
            output = client.report(run_id)
        print(json.dumps(output, ensure_ascii=False, indent=2))
    except (KeyError, TypeError, ValueError, RuntimeError, TimeoutError) as error:
        print(f"Shop Search: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
