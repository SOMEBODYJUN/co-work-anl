#!/usr/bin/env python3
"""Run the pinned Codex binary against a local, synthetic Responses endpoint."""

import http.server
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading

MODEL = "gpt-5.3-codex"
TEXT = "Local Codex transport verified."
TEST_KEY = "codex-cage-loopback-fixture"
MESSAGE = {
    "id": "msg_fixture", "type": "message", "role": "assistant", "status": "completed",
    "content": [{"type": "output_text", "text": TEXT, "annotations": []}],
}
RESPONSE = {
    "id": "resp_fixture", "object": "response", "created_at": 1, "model": MODEL,
    "status": "completed", "output": [MESSAGE],
    "usage": {"input_tokens": 10, "output_tokens": 5, "total_tokens": 15,
              "input_tokens_details": {"cached_tokens": 0},
              "output_tokens_details": {"reasoning_tokens": 0}},
}


class ResponsesFixture(http.server.BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def do_POST(self):
        if self.path != "/v1/responses" or self.headers.get("Authorization") != "Bearer " + TEST_KEY:
            self.send_error(400, "Unexpected route or credentials")
            return
        request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.server.models.append(request.get("model"))
        events = [
            {"type": "response.created", "response": {**RESPONSE, "status": "in_progress", "output": []}},
            {"type": "response.output_item.added", "output_index": 0,
             "item": {**MESSAGE, "status": "in_progress", "content": []}},
            {"type": "response.output_text.delta", "item_id": MESSAGE["id"],
             "output_index": 0, "content_index": 0, "delta": TEXT},
            {"type": "response.output_item.done", "output_index": 0, "item": MESSAGE},
            {"type": "response.completed", "response": RESPONSE},
        ]
        payload = "".join(f"event: {event['type']}\ndata: {json.dumps(event)}\n\n" for event in events).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


def test_turn(binary):
    with http.server.ThreadingHTTPServer(("127.0.0.1", 0), ResponsesFixture) as server, \
            tempfile.TemporaryDirectory(prefix="codex-cli-transport-") as workspace:
        server.models = []
        endpoint = f"http://127.0.0.1:{server.server_port}"
        environment = {
            "PATH": os.environ["PATH"], "CAGE_FIXTURE_RESPONSE_KEY": TEST_KEY,
            "HTTP_PROXY": endpoint, "HTTPS_PROXY": endpoint, "ALL_PROXY": endpoint,
            "NO_PROXY": "127.0.0.1",
        }
        settings = {
            "model_provider": '"fixture"',
            "model_providers.fixture.name": '"Local test fixture"',
            "model_providers.fixture.base_url": json.dumps(endpoint + "/v1"),
            "model_providers.fixture.env_key": '"CAGE_FIXTURE_RESPONSE_KEY"',
            "model_providers.fixture.wire_api": '"responses"',
            "model_providers.fixture.requires_openai_auth": "false",
            "check_for_update_on_startup": "false",
            "analytics.enabled": "false",
            "feedback.enabled": "false",
        }
        args = [str(binary), "exec", "--ignore-user-config", "--ignore-rules", "--ephemeral",
                "--sandbox", "read-only", "--skip-git-repo-check", "--json", "-C", workspace]
        for name, value in settings.items():
            args.extend(("-c", f"{name}={value}"))
        args.extend(("-m", MODEL, "Reply briefly to this local transport test."))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            result = subprocess.run(args, cwd=workspace, env=environment,
                                    stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=60)
        finally:
            server.shutdown()
        if result.returncode:
            raise RuntimeError(result.stderr or result.stdout)
        events = [json.loads(line) for line in result.stdout.splitlines() if line.startswith("{")]
        if server.models != [MODEL] or not any(event.get("type") == "turn.completed" for event in events):
            raise RuntimeError("Codex did not complete exactly one local model turn")
        if not any(event.get("type") == "item.completed" and event.get("item", {}).get("text") == TEXT
                   for event in events):
            raise RuntimeError("Codex did not emit the model's completed reply")


if __name__ == "__main__":
    test_turn(Path(sys.argv[1]).resolve(strict=True))
    print("Official Codex CLI completed one loopback Responses API turn.")
