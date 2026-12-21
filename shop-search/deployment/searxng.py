"""Install and run a private SearXNG instance for Shop Search."""

import argparse
from contextlib import contextmanager
import fcntl
import json
import os
from pathlib import Path
import re
import secrets
import signal
import subprocess
import sys
import tempfile
from time import sleep


UPSTREAM = "https://github.com/searxng/searxng.git"
REVISION = "44427d4a87d6d3d78170cc57b713df1766f08cba"
# The pinned revision's Sogou adapter raises AttributeError on SXNG_Response
# (next_request) in the live 2026-12-21 run. Keep it opt-in until verified.
PRIMARY = "yahoo,360search"
SECONDARY = "baidu,yandex"


def initialized_source(path):
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=path, text=True).strip()
    if head != REVISION:
        raise RuntimeError(f"The SearXNG checkout at {path} has a different revision.")


@contextmanager
def install_lock(directory):
    directory.mkdir(parents=True, exist_ok=True, mode=0o700)
    with (directory / "install.lock").open("a", encoding="utf-8") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        yield


def install(directory):
    source = directory / f"searxng-{REVISION[:12]}"
    runtime = directory / "venv"
    python = runtime / "bin" / "python"
    server = runtime / "bin" / "granian"
    stamp = runtime / "searxng-revision"
    with install_lock(directory):
        if not source.exists():
            with tempfile.TemporaryDirectory(dir=directory) as stage:
                staged_source = Path(stage) / "source"
                subprocess.run(["git", "init", "-q", str(staged_source)], check=True)
                subprocess.run(
                    ["git", "fetch", "-q", "--depth=1", UPSTREAM, REVISION], cwd=staged_source, check=True
                )
                subprocess.run(["git", "checkout", "-q", "--detach", "FETCH_HEAD"], cwd=staged_source, check=True)
                initialized_source(staged_source)
                staged_source.rename(source)
        else:
            initialized_source(source)
        if not python.is_file():
            subprocess.run([sys.executable, "-m", "venv", str(runtime)], check=True)
        if not server.is_file() or not stamp.is_file() or stamp.read_text().strip() != REVISION:
            subprocess.run(
                [str(python), "-m", "pip", "install", "--disable-pip-version-check",
                 "-r", str(source / "requirements.txt"), "-r", str(source / "requirements-server.txt")],
                check=True,
            )
            stamp.write_text(REVISION + "\n", encoding="ascii")
    print(f"SearXNG {REVISION[:12]} ready in {directory}.", flush=True)


def split_engines(value):
    names = [name.strip() for name in value.split(",") if name.strip()]
    if not names or len(set(names)) != len(names) or any(not re.fullmatch(r"[a-zA-Z0-9 ._-]+", name) for name in names):
        raise argparse.ArgumentTypeError("Use a comma-separated list of distinct SearXNG engine names.")
    return names


def prepare_settings(directory, port, names):
    outgoing = {"request_timeout": 6.0, "max_request_timeout": 7.0, "retries": 0}
    proxy = os.environ.get("SHOP_SEARCH_SEARXNG_PROXY")
    ca_file = os.environ.get("SHOP_SEARCH_SEARXNG_CA_FILE")
    if proxy:
        outgoing["proxies"] = {"all://": [proxy]}
    if ca_file:
        ca_path = Path(ca_file).expanduser().resolve(strict=True)
        if not ca_path.is_file():
            raise ValueError("SHOP_SEARCH_SEARXNG_CA_FILE must point to a CA certificate file.")
        outgoing["verify"] = str(ca_path)
    settings = {
        "use_default_settings": {"engines": {"keep_only": names}},
        "server": {
            "bind_address": "127.0.0.1", "port": port, "secret_key": secrets.token_hex(32),
            "limiter": False, "public_instance": False, "method": "POST",
        },
        "search": {"formats": ["html", "json"], "safe_search": 1},
        "outgoing": outgoing,
        "engines": [{"name": name, "disabled": False, "retry_on_http_error": False}
                    for name in names],
    }
    # SearXNG's YAML parser accepts JSON. Keep credentials out of argv and public files.
    destination = directory / "settings.yml"
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=directory, delete=False) as staged:
        json.dump(settings, staged, ensure_ascii=False, indent=2)
        staged.write("\n")
    Path(staged.name).replace(destination)
    return destination


def serve(directory, port, engines, backup_port, backup_engines):
    source = directory / f"searxng-{REVISION[:12]}"
    server = directory / "venv" / "bin" / "granian"
    if not source.is_dir() or not server.is_file():
        raise RuntimeError("Install SearXNG first or add --install.")
    initialized_source(source)
    routes = [(port, engines)]
    if backup_port is not None:
        if backup_port == port or set(engines).intersection(backup_engines):
            raise ValueError("Primary and backup need distinct ports and nonoverlapping engine lists.")
        routes.append((backup_port, backup_engines))
    processes = {}
    previous_termination = signal.signal(signal.SIGTERM, _interrupt)
    try:
        for listen_port, names in routes:
            location = directory / f"instance-{listen_port}"
            location.mkdir(exist_ok=True, mode=0o700)
            settings = prepare_settings(location, listen_port, names)
            environment = {**os.environ, "SEARXNG_SETTINGS_PATH": str(settings)}
            processes[listen_port] = subprocess.Popen(
                [str(server), "--interface", "wsgi", "--host", "127.0.0.1", "--port", str(listen_port),
                 "--workers", "1", "searx.webapp:app"],
                cwd=source, env=environment,
            )
            print(f"SearXNG starting on http://127.0.0.1:{listen_port} ({', '.join(names)})", flush=True)
        active = dict(processes)
        while active:
            for listen_port, process in list(active.items()):
                if process.poll() is not None:
                    del active[listen_port]
                    print(f"SearXNG stopped on port {listen_port} (exit {process.returncode}).", file=sys.stderr)
            sleep(0.25)
        raise RuntimeError("No SearXNG instance is running. Check the preceding logs.")
    except KeyboardInterrupt:
        pass
    finally:
        for process in processes.values():
            if process.poll() is None:
                process.terminate()
        for process in processes.values():
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()
        signal.signal(signal.SIGTERM, previous_termination)


def _interrupt(_signum, _frame):
    raise KeyboardInterrupt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    home = Path(os.environ.get("XDG_DATA_HOME", "~/.local/share")).expanduser()
    parser.add_argument("--data-dir", type=Path, default=home / "shop-search" / "searxng")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("install", help="fetch and install the pinned SearXNG release in a private environment")
    launch = commands.add_parser("serve", help="run the local search server in the foreground")
    launch.add_argument("--install", action="store_true", help="install dependencies before starting")
    launch.add_argument("--port", type=int, default=8080)
    launch.add_argument("--engines", type=split_engines, default=PRIMARY)
    launch.add_argument("--backup-port", type=int, help="also start a separate search engine group")
    launch.add_argument("--backup-engines", type=split_engines, default=SECONDARY)
    args = parser.parse_args()
    directory = args.data_dir.expanduser().resolve()
    try:
        if args.command == "install":
            install(directory)
        else:
            if any(not 1024 <= port <= 65535 for port in (args.port, args.backup_port) if port is not None):
                parser.error("SearXNG port must be between 1024 and 65535.")
            if args.install:
                install(directory)
            serve(directory, args.port, args.engines, args.backup_port, args.backup_engines)
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
        print(f"SearXNG: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
