#!/usr/bin/env python3
"""Check the Codex account bridge, then send and resume turns against loopback."""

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
PROMPTS = ("Reply briefly to this local transport test.", "Continue the same local session.")
TEST_KEY = "codex-cage-loopback-fixture"
INTERNAL = Path(__file__).resolve().parents[1] / "internal"
HELPER = INTERNAL / "workbench/codex_sessions.py"


class ResponsesFixture(http.server.BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def do_POST(self):
        if self.path != "/v1/responses" or self.headers.get("Authorization") != "Bearer " + TEST_KEY:
            self.send_error(400, "Unexpected route or credentials")
            return
        request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        index = len(self.server.models)
        self.server.models.append(request.get("model"))
        if index >= len(REPLIES):
            self.send_error(400, "Unexpected extra model request")
            return
        if index == 0:
            self.server.first_request.set()
            if not self.server.release_first.wait(30):
                self.send_error(500, "Timed out waiting for first-turn discovery")
                return
        message = {
            "id": f"msg_fixture_{index}", "type": "message", "role": "assistant", "status": "completed",
            "content": [{"type": "output_text", "text": REPLIES[index], "annotations": []}],
        }
        response = {
            "id": f"resp_fixture_{index}", "object": "response", "created_at": 1, "model": MODEL,
            "status": "completed", "output": [message],
            "usage": {"input_tokens": 10, "output_tokens": 5, "total_tokens": 15,
                      "input_tokens_details": {"cached_tokens": 0},
                      "output_tokens_details": {"reasoning_tokens": 0}},
        }
        events = [
            {"type": "response.created", "response": {**response, "status": "in_progress", "output": []}},
            {"type": "response.output_item.added", "output_index": 0, "item": {**message, "status": "in_progress", "content": []}},
            {"type": "response.output_text.delta", "item_id": message["id"], "output_index": 0, "delta": REPLIES[index]},
            {"type": "response.output_item.done", "output_index": 0, "item": message},
            {"type": "response.completed", "response": response},
        ]
        payload = "".join(f"event: {event['type']}\ndata: {json.dumps(event)}\n\n" for event in events).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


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
    account = runpy.run_path(str(INTERNAL / "cage/codex-account.py"))
    if account["login_mode"](binary, environment, workspace) is not None:
        raise RuntimeError("Codex reported a login in an empty test profile")
    with account["AppServer"](binary, environment, workspace, time.monotonic() + 15) as server:
        if server.account():
            raise RuntimeError("The Codex app server reported a ChatGPT account in an empty test profile")
    if server.process.returncode != 0:
        raise RuntimeError("The Codex app server did not shut down cleanly")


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
            "PATH": os.environ["PATH"], "FIXTURE_RESPONSE_KEY": TEST_KEY,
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
        }
        (codex_home / "config.toml").write_text("".join(f"{name} = {value}\n" for name, value in settings.items()))
        connection = str(uuid.uuid4())
        log = home / ".local/share/cage/codex-sessions" / connection / "exec.log"
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            check_fresh_profile(binary, environment, workspace)
            thread = ""
            listing = {"workspaces": [str(workspace)], "accounts": ["default"]}
            for number, prompt in enumerate(PROMPTS):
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
                view = wait_for_turn(request, environment, workspace, log)
                if not view["thread_id"] or (thread and view["thread_id"] != thread) or view["workspace"] != str(workspace):
                    raise RuntimeError("Codex did not keep the same thread and project")
                thread = view["thread_id"]
                expected = [(PROMPTS[index], REPLIES[index], "completed") for index in range(number + 1)]
                turns = [(turn["prompt"], turn["text"], turn["status"]) for turn in view["turns"]]
                if turns != expected:
                    raise RuntimeError(f"The guest helper did not recover the completed turns: {turns}")
            sessions = guest_call("discover", listing, environment, workspace)
            if len(sessions) != 1 or sessions[0]["thread_id"] != thread:
                raise RuntimeError("The completed Codex session could not be reopened")
        finally:
            server.release_first.set()
            server.shutdown()
        if server.models != [MODEL] * len(PROMPTS):
            raise RuntimeError("Codex did not execute exactly one model request per turn")


if __name__ == "__main__":
    test_session(Path(sys.argv[1]).resolve(strict=True))
    print("Cage verified the signed-out Codex app server and created and resumed a CLI session against loopback.")
