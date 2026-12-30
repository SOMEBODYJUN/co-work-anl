"""Live, disposable Docker smoke tests for a dedicated GitHub-hosted Linux job."""
from contextlib import closing
from email.utils import formatdate
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from threading import Thread
import argparse
import os
import re
import sqlite3
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import workstation as ws

STATE = ROOT / ".state"
TITLE = "Synthetic station report"
ARTICLE = "https://example.invalid/local-only"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def diagnose(output):
    # Never print raw HTTP responses, env, Docker inspect dumps or secrets.
    for line in output.splitlines()[-35:]:
        if re.search(r"(?i)key|token|secret|passwd|password|credential|authorization|cookie|base64|bearer", line):
            continue
        line = re.sub(r"https?://\S+|[\w+/-]{36,}=?", "[redacted]", line)
        print("  |", line[:300].replace("::", ": :"), flush=True)


def run(argv, cwd=ROOT, timeout=80):
    result = subprocess.run(argv, cwd=cwd, env=ws.environment(), stdin=subprocess.DEVNULL,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8",
                            errors="replace", timeout=timeout)
    if result.returncode:
        diagnose(result.stdout)
        raise RuntimeError(f"{Path(argv[0]).name} exited {result.returncode}")
    return result.stdout


def recipe(roots, tables, name, *, preview=False):
    row = tables["recipes"][name]
    source = tables["sources"][row["source_id"]]
    plan = ws.run_recipe(roots, row, source, apply=False)
    require(plan["supported"] and not plan["missing"], f"{name} missing prerequisites")
    if preview:
        return plan["commands"]
    print(f"{name} · {source['revision']}", flush=True)
    ws.fetch(roots, source)
    plan["data"].mkdir(parents=True, exist_ok=True)
    # Run the exact expanded commands and working directory. The production
    # runner suppresses stderr, so collect it here for sanitized CI diagnostics.
    for index, argv in enumerate(plan["commands"], 1):
        print(f"  step {index}/{len(plan['commands'])}", flush=True)
        run(argv, plan["cwd"], timeout=650 if argv[:2] == ["docker", "build"] else 300)
    return plan["data"]


class Feed(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        if self.path != "/feed.xml":
            return self.send_error(404)
        body = f"""<rss version="2.0"><channel><title>Fixture</title><link>{ARTICLE}</link>
<description>Local test</description><item><title>{TITLE}</title><link>{ARTICLE}</link>
<guid>{ARTICLE}</guid><pubDate>{formatdate(usegmt=True)}</pubDate></item></channel></rss>""".encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/rss+xml; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
        self.server.fetched = True


def request(port, path):
    with closing(HTTPConnection("127.0.0.1", port, timeout=15)) as conn:
        conn.request("GET", path)
        response = conn.getresponse()
        require(response.status == 200, f"localhost:{port}{path} returned HTTP {response.status}")
        print(f"localhost:{port}{path} HTTP 200", flush=True)
        return response.read(2_000_000)


def information(roots, tables, project):
    state = recipe(roots, tables, "trendradar-prepare")
    recipe(roots, tables, "rsshub-up")
    request(1200, "/healthz")
    # The Docker bridge gateway belongs to this runner, and is reachable from
    # TrendRadar without changing the real Compose network or adding services.
    gateway = run(["docker", "network", "inspect", project + "_default",
                   "--format", "{{(index .IPAM.Config 0).Gateway}}"]).strip()
    require(gateway and gateway != "0.0.0.0", "No project bridge gateway")
    with HTTPServer((gateway, 0), Feed) as server:
        server.fetched = False
        url = f"http://{gateway}:{server.server_port}/feed.xml"
        config = state / "config/config.yaml"
        text = config.read_text(encoding="utf-8")
        require(text.count("feeds: []") == 1, "Expected one empty feed list")
        feed = f"feeds:\n    - id: fixture\n      name: Fixture\n      url: {url}"
        config.write_text(text.replace("feeds: []", feed), encoding="utf-8")
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            recipe(roots, tables, "trendradar-once")
            require(server.fetched, "TrendRadar did not read the synthetic RSS source")
        finally:
            server.shutdown()
    html = (state / "output/html/latest/daily.html").read_text(encoding="utf-8")
    require(TITLE in html and ARTICLE in html, "RSS title or link missing from the daily report")
    rows = []
    for file in (state / "output/rss").glob("*.db"):
        with closing(sqlite3.connect(file.as_uri() + "?mode=ro", uri=True)) as db:
            rows.extend(db.execute("SELECT feed_id,title,url FROM rss_items"))
    require(rows == [("fixture", TITLE, ARTICLE)], "Expected one exact RSS item in SQLite")
    print("PASS · synthetic RSS reached SQLite and daily.html", flush=True)


def monica(roots, tables, compose):
    recipe(roots, tables, "monica-init")
    recipe(roots, tables, "monica-up")
    request(8065, "/up")
    page = request(8065, "/login")
    require(b"<form" in page and b"current-password" in page, "Expected Monica login form")
    logs = run([*compose, "logs", "--no-color", "app"])
    require("APP_KEY already set." in logs and "APP_KEY generated" not in logs,
            "Container did not use the provided application key")
    check = """$path='/var/www/html/storage/database.sqlite';
if (!is_readable($path)) exit(1);
$db = new PDO('sqlite:'.$path);
$db->exec('PRAGMA query_only=ON');
exit((int) !$db->query('SELECT COUNT(*) FROM migrations')->fetchColumn());"""
    run([*compose, "exec", "-T", "app", "php", "-r", check])
    print("PASS · Monica secret mount, SQLite migrations, HTTP health and login form", flush=True)


def smoke(stack):
    tables = ws.load_tables()
    workdir = Path(tempfile.mkdtemp(prefix=f"smoke-{stack}-", dir=STATE))
    roots = ws.roots_for(ws.parser().parse_args(["doctor", "--state-root", str(workdir)]))
    stop, = recipe(roots, tables, stack + "-stop", preview=True)
    compose = stop[:-1]
    project = compose[compose.index("--project-name") + 1]
    require(project == "personal-" + stack and stop[-1] == "stop", "Unexpected project")
    # Preserve any pre-existing resources, including stopped containers and orphan volumes.
    label = f"label=com.docker.compose.project={project}"
    for args in (["ps", "-aq", "--filter", label],
                 ["network", "ls", "-q", "--filter", "name=" + project],
                 ["volume", "ls", "-q", "--filter", "name=" + project]):
        require(not run(["docker", *args]).strip(), f"Refusing to reuse {project} resources")
    if stack == "monica":
        require(not run(["docker", "image", "ls", "-q", project]).strip(), "Monica image already exists")
    directory = Path(compose[compose.index("--project-directory") + 1])
    try:
        if stack == "information":
            information(roots, tables, project)
        else:
            monica(roots, tables, compose)
        recipe(roots, tables, stack + "-stop")
    except Exception:
        if directory.is_dir():
            try:
                diagnose(run([*compose, "logs", "--no-color", "--tail", "80"]))
            except (RuntimeError, subprocess.TimeoutExpired):
                pass
        raise
    finally:
        # No global prune and no --remove-orphans. The runner is disposable.
        try:
            if directory.is_dir():
                run([*compose, "down", "--volumes", "--timeout", "5"])
                print(f"Removed test containers, network and volumes for {project}", flush=True)
        finally:
            if stack == "monica":
                (directory / "private/monica.key").unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stack", nargs="?", choices=("information", "monica"))
    args = parser.parse_args()
    if (sys.platform != "linux" or os.getenv("RUNNER_OS") != "Linux"
            or os.getenv("GITHUB_ACTIONS") != "true" or os.getenv("RUNNER_ENVIRONMENT") != "github-hosted"):
        parser.error("Requires a dedicated GitHub-hosted Linux job")
    require(os.getenv("DOCKER_HOST", "unix:///var/run/docker.sock") == "unix:///var/run/docker.sock"
            and os.getenv("DOCKER_CONTEXT", "default") == "default", "Use the local runner engine")
    endpoint = run(["docker", "context", "inspect", "--format", "{{.Endpoints.docker.Host}}"]).strip()
    require(endpoint == "unix:///var/run/docker.sock", "Unexpected Docker endpoint")
    print(run(["docker", "compose", "version"]).strip(), flush=True)
    ws.no_links(STATE)
    STATE.mkdir(exist_ok=True)
    failed = False
    for stack in ([args.stack] if args.stack else ["information", "monica"]):
        started = time.monotonic()
        try:
            smoke(stack)
        except subprocess.TimeoutExpired:
            print(f"FAIL · {stack} command timed out", flush=True)
            failed = True
        except (RuntimeError, ws.Problem, OSError, sqlite3.Error) as exc:
            diagnose(f"FAIL · {stack} · {exc}")
            failed = True
        print(f"{stack} finished in {time.monotonic() - started:.0f}s", flush=True)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
