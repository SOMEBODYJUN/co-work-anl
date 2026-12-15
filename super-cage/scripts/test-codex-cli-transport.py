#!/usr/bin/env python3
"""Exercise the pinned CLI, a local plugin, and both MCP transports against loopback."""

import http.server
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import threading
import time
import uuid

MODEL = "gpt-5.3-codex"
REPLIES = ("Local Codex transport verified.", "Local Codex session resumed.")
PROMPTS = ("Use the installed research plugin to look up a reference.",
           "Continue the same session and check the reference using the HTTP catalog.")
TEST_KEY = "codex-cage-loopback-fixture"
MCP_KEY = "codex-cage-mcp-fixture"
TOOLS = (("search_references", "stdio-reference-42"), ("verify_reference", "http-reference-42"))
PLUGIN = "research@cage-fixture"
INTERNAL = Path(__file__).resolve().parents[1] / "internal"
HELPER = INTERNAL / "workbench/codex_sessions.py"
ACCOUNT_HELPER = INTERNAL / "cage/codex-account.py"


def mcp_reply(request, tool, reference):
    method = request["method"]
    if method == "initialize":
        result = {"protocolVersion": request["params"]["protocolVersion"],
                  "capabilities": {"tools": {}}, "serverInfo": {"name": tool, "version": "1"}}
    elif method == "tools/list":
        result = {"tools": [{"name": tool, "description": "Look up a synthetic reference.",
                             "inputSchema": {"type": "object", "properties": {}},
                             "annotations": {"readOnlyHint": True}}]}
    elif method == "tools/call" and request["params"]["name"] == tool:
        result = {"content": [{"type": "text", "text": reference}]}
    elif "id" not in request:
        return None
    else:
        return {"jsonrpc": "2.0", "id": request["id"], "error": {"code": -32601, "message": "Unknown method"}}
    return {"jsonrpc": "2.0", "id": request["id"], "result": result}


def stdio_mcp():
    for line in sys.stdin:
        response = mcp_reply(json.loads(line), *TOOLS[0])
        if response is not None:
            print(json.dumps(response), flush=True)


def tool_call(request, name, index):
    for tool in request["tools"]:
        for candidate in tool.get("tools", [tool]):
            if candidate.get("name", "").split("__")[-1] == name:
                item = {"id": f"fc_fixture_{index}", "type": "function_call", "name": candidate["name"],
                        "call_id": f"call_fixture_{index}", "arguments": "{}", "status": "completed"}
                if tool["type"] == "namespace":
                    item["namespace"] = tool["name"]
                return item
    return None


class ResponsesFixture(http.server.BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def respond(self, status, payload=b"", content_type="application/json"):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_POST(self):
        if self.path == "/mcp":
            if self.headers.get("Authorization") != "Bearer " + MCP_KEY:
                self.send_error(401, "MCP fixture authentication missing")
                return
            request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            response = mcp_reply(request, *TOOLS[1])
            if request["method"] == "tools/call":
                self.server.mcp_calls.append(request["params"]["name"])
            if response is None:
                self.respond(202)
            else:
                self.respond(200, json.dumps(response).encode())
            return
        if self.path != "/v1/responses" or self.headers.get("Authorization") != "Bearer " + TEST_KEY:
            self.send_error(400, "Unexpected route or credentials")
            return
        request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        index = len(self.server.models)
        self.server.models.append(request.get("model"))
        if index >= 2 * len(REPLIES):
            self.send_error(400, "Unexpected extra model request")
            return
        turn, phase = divmod(index, 2)
        if phase == 0:
            self.server.request_times.append(time.monotonic())
        if index == 0:
            self.server.first_request.set()
            if not self.server.release_first.wait(30):
                self.send_error(500, "Timed out waiting for first-turn discovery")
                return
        name, reference = TOOLS[turn]
        if phase == 0:
            item = tool_call(request, name, index)
            if item is None:
                self.server.failure = f"Codex did not advertise {name} to the model"
                self.send_error(400, self.server.failure)
                return
            progress = {**item, "status": "in_progress", "arguments": ""}
        else:
            if not any(row.get("type") == "function_call_output" and row.get("call_id") == f"call_fixture_{index - 1}"
                       and reference in json.dumps(row.get("output")) for row in request["input"]):
                self.server.failure = f"Codex did not return the {name} tool result to the model"
                self.send_error(400, self.server.failure)
                return
            item = {"id": f"msg_fixture_{index}", "type": "message", "role": "assistant", "status": "completed",
                    "content": [{"type": "output_text", "text": REPLIES[turn], "annotations": []}]}
            progress = {**item, "status": "in_progress", "content": []}
        response = {
            "id": f"resp_fixture_{index}", "object": "response", "created_at": 1, "model": MODEL,
            "status": "completed", "output": [item],
            "usage": {"input_tokens": 10, "output_tokens": 5, "total_tokens": 15,
                      "input_tokens_details": {"cached_tokens": 0},
                      "output_tokens_details": {"reasoning_tokens": 0}},
        }
        events = [
            {"type": "response.created", "response": {**response, "status": "in_progress", "output": []}},
            {"type": "response.output_item.added", "output_index": 0, "item": progress},
            {"type": "response.output_item.done", "output_index": 0, "item": item},
            {"type": "response.completed", "response": response},
        ]
        if phase:
            events.insert(2, {"type": "response.output_text.delta", "item_id": item["id"], "output_index": 0,
                              "delta": REPLIES[turn]})
        payload = "".join(f"event: {event['type']}\ndata: {json.dumps(event)}\n\n" for event in events).encode()
        self.respond(200, payload, "text/event-stream")


def guest_call(mode, request, environment, workspace):
    result = subprocess.run([sys.executable, "-I", str(HELPER), mode, "-"], input=json.dumps(request),
                            cwd=workspace, env=environment, capture_output=True, text=True, timeout=15)
    if result.returncode:
        raise RuntimeError(result.stderr or result.stdout)
    reply = json.loads(result.stdout)
    if isinstance(reply, dict) and reply.get("error"):
        raise RuntimeError(f"Cage guest helper {mode}: {reply['error']}")
    return reply


def check_fresh_profile(binary, environment, workspace):
    # Only inspect the CLI's device-login option. Starting login would require
    # contacting the provider and a person to authorize the device.
    help_text = subprocess.run([binary, "login", "--help"], cwd=workspace, env=environment,
                               check=True, text=True, capture_output=True, timeout=10).stdout
    if "--device-auth" not in help_text.split():
        raise RuntimeError("The bundled Codex CLI lacks the device-login option")
    caps = guest_call("probe", {}, environment, workspace)
    if not (caps["installed"] and caps["complete"] and caps["resume"]):
        raise RuntimeError("Cage could not detect Codex CLI resume support")
    account = runpy.run_path(str(ACCOUNT_HELPER))
    if account["login_mode"](binary, environment, workspace) is not None:
        raise RuntimeError("Codex reported a login in an empty test profile")
    with account["AppServer"](binary, environment, workspace, time.monotonic() + 15) as server:
        if server.account():
            raise RuntimeError("The Codex app server reported a ChatGPT account in an empty test profile")
    if server.process.returncode != 0:
        raise RuntimeError("The Codex app server did not shut down cleanly")


def install_research_plugin(environment, workspace):
    marketplace = workspace.parent / "marketplace"
    plugin = marketplace / "plugins/research"
    manifest = plugin / ".codex-plugin"
    manifest.mkdir(parents=True)
    (manifest / "plugin.json").write_text(json.dumps({"name": "research", "version": "1.0.0",
        "description": "A synthetic research plugin for the transport test", "mcpServers": "./.mcp.json"}))
    (plugin / ".mcp.json").write_text(json.dumps({"mcpServers": {"catalog": {
        "command": sys.executable, "args": ["-I", str(Path(__file__).resolve()), "--stdio-mcp"]}}}))
    catalog = marketplace / ".agents/plugins"
    catalog.mkdir(parents=True)
    (catalog / "marketplace.json").write_text(json.dumps({"name": "cage-fixture", "plugins": [{"name": "research",
        "source": {"source": "local", "path": "./plugins/research"}}]}))

    # An unpinned terminal must be able to manage its default profile even
    # before the workbench publishes an account schedule.
    command_env = {**environment, "CAGE_REQUIRE_CODEX_SCHEDULE": "1"}
    command_env.pop("CODEX_HOME")

    def cli(*args):
        result = subprocess.run([sys.executable, "-I", str(ACCOUNT_HELPER), "auto", "plugin", *args],
                                env=command_env, cwd=workspace,
                                capture_output=True, text=True, timeout=15)
        if result.returncode:
            raise RuntimeError(f"Codex plugin {' '.join(args)} failed: {result.stderr}")
        return result.stdout

    cli("marketplace", "add", str(marketplace))
    cli("add", PLUGIN)
    installed = json.loads(cli("list", "--marketplace", "cage-fixture", "--json"))["installed"]
    if not any(plugin["pluginId"] == PLUGIN and plugin["enabled"] for plugin in installed):
        raise RuntimeError("The real CLI did not enable the local research plugin")


def wait_for_turn(request, environment, workspace, log):
    deadline = time.monotonic() + 35
    while time.monotonic() < deadline:
        view = guest_call("view", request, environment, workspace)
        if not view["running"] and view["turns"] and view["turns"][-1]["id"] == request["request_id"]:
            if view["turns"][-1]["status"] == "completed" and view["can_send"]:
                return view
            break
        time.sleep(0.2)
    details = log.read_text()[-4000:] if log.exists() else "No CLI process log"
    raise RuntimeError(f"Codex did not finish its turn through the guest helper\n{details}")


def test_session(binary):
    with http.server.ThreadingHTTPServer(("127.0.0.1", 0), ResponsesFixture) as server, \
            tempfile.TemporaryDirectory(prefix="codex-cli-transport-") as directory:
        server.models = []
        server.mcp_calls = []
        server.request_times = []
        server.failure = ""
        server.first_request, server.release_first = threading.Event(), threading.Event()
        root = Path(directory)
        home = root / "home"
        codex_home = home / ".codex"
        workspace = root / "test-project"
        bin_dir = home / ".local/bin"
        # Codex refuses to install its helper aliases under its process TMPDIR.
        temp = root / "tmp"
        for folder in (workspace, codex_home, bin_dir, temp):
            folder.mkdir(parents=True)
        (bin_dir / "codex").symlink_to(binary)
        endpoint = f"http://127.0.0.1:{server.server_port}"
        environment = {
            "HOME": str(home), "CODEX_HOME": str(codex_home), "TMPDIR": str(temp),
            "PATH": os.environ["PATH"], "FIXTURE_RESPONSE_KEY": TEST_KEY, "FIXTURE_MCP_KEY": MCP_KEY,
            "HTTP_PROXY": endpoint, "HTTPS_PROXY": endpoint, "ALL_PROXY": endpoint,
            "NO_PROXY": "127.0.0.1",
        }
        settings = {
            "model": json.dumps(MODEL),
            "model_provider": '"fixture"',
            "model_providers.fixture.name": '"Local test fixture"',
            "model_providers.fixture.base_url": json.dumps(endpoint + "/v1"),
            "model_providers.fixture.env_key": '"FIXTURE_RESPONSE_KEY"',
            "model_providers.fixture.wire_api": '"responses"',
            "model_providers.fixture.requires_openai_auth": "false",
            "approval_policy": '"never"',
            "sandbox_mode": '"read-only"',
            "check_for_update_on_startup": "false",
            "analytics.enabled": "false",
            "feedback.enabled": "false",
            "mcp_servers.http_catalog.url": json.dumps(endpoint + "/mcp"),
            "mcp_servers.http_catalog.bearer_token_env_var": '"FIXTURE_MCP_KEY"',
            "mcp_servers.http_catalog.required": "true",
        }
        (codex_home / "config.toml").write_text("".join(f"{name} = {value}\n" for name, value in settings.items()))
        connection = str(uuid.uuid4())
        log = home / ".local/share/cage/codex-sessions" / connection / "exec.log"
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            check_fresh_profile(binary, environment, workspace)
            install_research_plugin(environment, workspace)
            thread = ""
            listing = {"workspaces": [str(workspace)], "accounts": ["default"]}
            for number, prompt in enumerate(PROMPTS):
                started = time.monotonic()
                request = {"connection": connection, "request_id": str(uuid.uuid4()),
                           "thread": thread, "cwd": str(workspace), "text": prompt}
                for _ in range(2):
                    if guest_call("send", request, environment, workspace) != {"ok": True}:
                        raise RuntimeError("The guest helper did not acknowledge the request")
                if number == 0:
                    # A restarted workbench lists sessions before any view
                    # has had a chance to persist the first thread ID.
                    if not server.first_request.wait(30):
                        details = log.read_text()[-4000:] if log.exists() else "No CLI process log"
                        raise RuntimeError(f"Codex did not start the first model request\n{details}")
                    sessions = guest_call("discover", listing, environment, workspace)
                    if (len(sessions) != 1 or sessions[0]["connection"] != connection or
                            sessions[0]["owner"] != "phone" or not sessions[0]["active"] or not sessions[0]["thread_id"]):
                        raise RuntimeError(f"Expected one active session before the first view: {sessions}")
                    thread = sessions[0]["thread_id"]
                    server.release_first.set()
                try:
                    view = wait_for_turn(request, environment, workspace, log)
                except RuntimeError as error:
                    if server.failure:
                        raise RuntimeError(server.failure) from error
                    raise
                if not view["thread_id"] or (thread and view["thread_id"] != thread) or view["workspace"] != str(workspace):
                    raise RuntimeError("Codex did not keep the same thread and project")
                thread = view["thread_id"]
                expected = [(PROMPTS[index], REPLIES[index], "completed") for index in range(number + 1)]
                turns = [(turn["prompt"], turn["text"], turn["status"]) for turn in view["turns"]]
                if turns != expected:
                    raise RuntimeError(f"The guest helper did not recover the completed turns: {turns}")
                arrival = server.request_times[number]
                print(f"Loopback turn {number + 1}: model request at {arrival - started:.2f}s, "
                      f"tool result and completed turn at {time.monotonic() - started:.2f}s")
            sessions = guest_call("discover", listing, environment, workspace)
            if len(sessions) != 1 or sessions[0]["thread_id"] != thread:
                raise RuntimeError("The completed Codex session could not be reopened")
        finally:
            server.release_first.set()
            server.shutdown()
        if server.models != [MODEL] * (2 * len(PROMPTS)) or server.mcp_calls != [TOOLS[1][0]]:
            raise RuntimeError("The real CLI did not make exactly one expected tool call per turn")


if __name__ == "__main__":
    if sys.argv[1:] == ["--stdio-mcp"]:
        stdio_mcp()
    else:
        test_session(Path(sys.argv[1]).resolve(strict=True))
        print("Cage verified signed-out startup, plugin installation, stdio and authenticated HTTP MCP calls, and resume.")
