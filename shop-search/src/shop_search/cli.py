"""Command line for Shop Search."""

import argparse
from importlib.metadata import PackageNotFoundError, version
from importlib.resources import files
import json
import os
from pathlib import Path
import sys

from .providers import OfflineProvider, SearxngProvider
from .reporting import render
from .service import load, resume, search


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
    endpoint = args.searxng_url or os.getenv("SHOP_SEARCH_SEARXNG_URL")
    if args.offline or not endpoint:
        return OfflineProvider()
    return SearxngProvider(endpoint)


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
    group.add_argument("--searxng-url", metavar="URL", help="configured SearXNG instance")
    group.add_argument("--offline", action="store_true", help="use locally supplied evidence")


def _output_options(parser, default="json"):
    parser.add_argument("--format", choices=("json", "markdown"), default=default)


def _parser():
    parser = argparse.ArgumentParser(prog="shop-search", description="Auditable consumer product research")
    parser.add_argument("--state-dir", type=Path, default=Path(os.getenv("SHOP_SEARCH_STATE_DIR", ".shop-search")))
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("search", "compare"):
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
    command.add_argument("--add-evidence", metavar="FILE")
    command.add_argument("--add-candidates", metavar="FILE")
    command.add_argument("--update-request", metavar="FILE", help="refine structured requirements and research assumptions")
    _network_options(command)
    _output_options(command)
    command = commands.add_parser("report")
    command.add_argument("run_id", nargs="?", default="latest")
    _output_options(command, default="markdown")
    command = commands.add_parser("audit")
    command.add_argument("run_id", nargs="?", default="latest")
    command = commands.add_parser("eval")
    command.add_argument("--suite", choices=("regression",), default="regression")
    command = commands.add_parser("schema")
    command.add_argument("kind", choices=("request", "report"))
    commands.add_parser("doctor")
    return parser


def _status():
    try:
        sdk = version("mcp")
    except PackageNotFoundError:
        sdk = None
    return {
        "python": sys.version.split()[0],
        "core": "ready",
        "searxng": "configured" if os.getenv("SHOP_SEARCH_SEARXNG_URL") else "unconfigured",
        "mcp_sdk": sdk,
    }


def main(argv=None):
    parser = _parser()
    args = parser.parse_args(argv)
    try:
        if args.command in {"search", "compare"}:
            request = _request(args)
            candidates = request.get("candidates")
            if args.command == "compare" and (not isinstance(candidates, list) or len(candidates) < 2):
                raise ValueError("compare requires at least two structured candidates")
            _output(search(request, state_dir=args.state_dir, provider=_provider(args)), args.format)
        elif args.command == "resume":
            _output(resume(
                args.run_id, state_dir=args.state_dir, provider=_provider(args),
                extra_queries=args.extra_queries,
                added_evidence=_read_json(args.add_evidence) if args.add_evidence else None,
                added_candidates=_read_json(args.add_candidates) if args.add_candidates else None,
                request_updates=_read_json(args.update_request) if args.update_request else None,
            ), args.format)
        elif args.command in {"report", "audit"}:
            _output(load(args.run_id, state_dir=args.state_dir), getattr(args, "format", "json"))
        elif args.command == "eval":
            from .evaluation import evaluate

            result = evaluate()
            _dump(result)
            return 0 if result["all_passed"] else 1
        elif args.command == "schema":
            schema = files("shop_search").joinpath("data", "schemas", f"{args.kind}.json")
            print(schema.read_text(encoding="utf-8").rstrip())
        else:
            _dump(_status())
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
