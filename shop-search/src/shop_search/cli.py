"""Optional journal and search tools for an AI-led purchase investigation."""

import argparse
from importlib.metadata import PackageNotFoundError, version
from importlib.resources import files
import json
import os
from pathlib import Path
import sys

from .providers import PROVIDER_NAMES, configured_provider, provider_status
from .reporting import render
from .service import load, read_for_run, resume, search


MAX_INPUT_BYTES = 8 * 1024 * 1024


def _read_json(path):
    if path == "-":
        raw = sys.stdin.buffer.read(MAX_INPUT_BYTES + 1)
    else:
        with Path(path).open("rb") as file:
            raw = file.read(MAX_INPUT_BYTES + 1)
    if len(raw) > MAX_INPUT_BYTES:
        raise ValueError("JSON input exceeds 8 MB")
    try:
        return json.loads(raw)
    except (ValueError, RecursionError):
        raise ValueError("Invalid JSON input") from None


def _dump(payload):
    print(json.dumps(payload, ensure_ascii=False, indent=2, allow_nan=False))


def _provider(args):
    if args.offline:
        return configured_provider("offline", state_dir=args.state_dir)
    if args.searxng_url:
        return configured_provider("searxng", searxng_url=args.searxng_url, state_dir=args.state_dir)
    return configured_provider(args.provider, state_dir=args.state_dir)


def _request(args):
    if args.request is not None:
        if args.need is not None:
            raise ValueError("Pass a shopping need or --request")
        data = _read_json(args.request)
        if not isinstance(data, dict):
            raise ValueError("Request JSON must be an object")
    elif args.need is not None:
        data = {"need": args.need}
    else:
        raise ValueError("Provide a shopping need or --request")
    for key in ("market", "depth"):
        if getattr(args, key) is not None:
            data[key] = getattr(args, key)
    if args.max_queries is not None:
        if not isinstance(data.get("budget", {}), dict):
            raise ValueError("budget must be an object")
        data["budget"] = {**data.get("budget", {}), "max_queries": args.max_queries}
    return data


def _output(report, output_format):
    if output_format == "markdown":
        print(render(report))
    else:
        _dump(report)


def _network_options(parser):
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--provider", choices=PROVIDER_NAMES,
                       help="select one provider or auto to run the configured route")
    group.add_argument("--searxng-url", metavar="URL", help="configured SearXNG instance")
    group.add_argument("--offline", action="store_true", help="do not use a search provider")


def _output_options(parser, default="json"):
    parser.add_argument("--format", choices=("json", "markdown"), default=default)


def _parser():
    parser = argparse.ArgumentParser(prog="shop-search", description="Tools for AI-led consumer research; the calling AI makes all research judgments")
    parser.add_argument("--state-dir", type=Path, default=Path(os.getenv("SHOP_SEARCH_STATE_DIR", ".shop-search")))
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("search",):
        command = commands.add_parser(name)
        command.add_argument("need", nargs="?")
        command.add_argument("--request", metavar="FILE", help="structured JSON file, or - for stdin")
        command.add_argument("--market")
        command.add_argument("--depth", choices=("quick", "standard", "deep"))
        command.add_argument("--max-queries", type=int)
        _network_options(command)
        _output_options(command)
    command = commands.add_parser("resume")
    command.add_argument("run_id")
    command.add_argument("--extra-queries", type=int, default=0)
    command.add_argument("--entries", metavar="FILE", help="JSON array of AI-authored journal entries, or - for stdin")
    command.add_argument("--queries", metavar="FILE",
                         help="JSON array of strings or objects with query, optional axis, purpose and provider "
                              "(one active search route); use - for stdin")
    _network_options(command)
    _output_options(command)
    command = commands.add_parser("report")
    command.add_argument("run_id", nargs="?", default="latest")
    _output_options(command, default="markdown")
    command = commands.add_parser("audit")
    command.add_argument("run_id", nargs="?", default="latest")
    command = commands.add_parser("read", help="read a public source and save its receipt in the run")
    command.add_argument("run_id")
    command.add_argument("url")
    command = commands.add_parser("serve", help="serve the local JSON API for external model clients")
    command.add_argument("--host", choices=("127.0.0.1", "localhost"), default="127.0.0.1")
    command.add_argument("--port", type=int, default=8787)
    _network_options(command)
    command = commands.add_parser("schema")
    command.add_argument("kind", choices=("request", "report", "entry"))
    commands.add_parser("workflow", help="read the complete AI research workflow before starting or resuming")
    _network_options(commands.add_parser("doctor"))
    return parser


def _status(provider):
    try:
        sdk = version("mcp")
    except PackageNotFoundError:
        sdk = None
    return {
        "python": sys.version.split()[0],
        "core": "ready",
        "research_driver": "calling AI: selects queries, evaluates sources, and writes assessments",
        "automatic_semantic_judgment": False,
        "search_on_start": False,
        "searxng": "configured" if os.getenv("SHOP_SEARCH_SEARXNG_URL") else "unconfigured",
        "search": provider_status(provider),
        "mcp_sdk": sdk,
    }


def main(argv=None):
    parser = _parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "search":
            request = _request(args)
            _output(search(request, state_dir=args.state_dir, provider=_provider(args)), args.format)
        elif args.command == "resume":
            _output(resume(
                args.run_id, state_dir=args.state_dir, provider=_provider(args),
                extra_queries=args.extra_queries,
                entries=_read_json(args.entries) if args.entries else None,
                queries=_read_json(args.queries) if args.queries else None,
            ), args.format)
        elif args.command == "report":
            _output(load(args.run_id, state_dir=args.state_dir), args.format)
        elif args.command == "read":
            _dump(read_for_run(args.run_id, args.url, state_dir=args.state_dir))
        elif args.command == "serve":
            from .http_api import build_http_server

            if not 1 <= args.port <= 65535:
                raise ValueError("--port must be between 1 and 65535")
            with build_http_server(host=args.host, port=args.port, state_dir=args.state_dir,
                                   provider=_provider(args), token=os.getenv("SHOP_SEARCH_API_TOKEN")) as server:
                print(f"Shop Search API listening at http://127.0.0.1:{server.server_port}", file=sys.stderr, flush=True)
                try:
                    server.serve_forever()
                except KeyboardInterrupt:
                    pass
        elif args.command == "audit":
            from .service import audit

            _dump(audit(args.run_id, state_dir=args.state_dir))
        elif args.command == "schema":
            schema = files("shop_search").joinpath("data", "schemas", f"{args.kind}.json")
            print(schema.read_text(encoding="utf-8").rstrip())
        elif args.command == "workflow":
            print(files("shop_search").joinpath("data", "workflow.md").read_text(encoding="utf-8").rstrip())
        else:
            _dump(_status(_provider(args)))
    except FileNotFoundError:
        print("shop-search: requested file or research run was not found", file=sys.stderr)
        return 2
    except OSError:
        print("shop-search: unable to read or save research state", file=sys.stderr)
        return 2
    except ValueError as error:
        print(f"shop-search: {error}", file=sys.stderr)
        return 2
    return 0
