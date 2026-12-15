#!/usr/bin/env python3
"""Audit session ownership and permanent deletion using a disposable Codex home."""

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time


HELPER = Path(__file__).resolve().parents[4] / "internal" / "workbench" / "codex_sessions.py"
CONNECTION = "00000000-0000-4000-8000-000000000001"
OTHER_CONNECTION = "00000000-0000-4000-8000-000000000002"
THREAD = "00000000-0000-4000-8000-000000000003"
CONTROL_THREAD = "00000000-0000-4000-8000-000000000004"

# Both file formats can be deleted by this CLI stand-in if the helper calls it.
# Its scope is the synthetic history under the isolated CODEX_HOME.
CODEX_STAND_IN = '''
import os
from pathlib import Path
import sys

args = sys.argv[1:]
if args == ["--version"]:
    print("codex-cli 0.171.0")
elif args == ["--help"]:
    print("Commands:\\n  delete  Permanently delete a saved session")
elif args == ["delete", "--help"]:
    print("Usage: codex delete --force SESSION")
elif args == ["delete", "--force", "00000000-0000-4000-8000-000000000003"]:
    home = Path(os.environ["CODEX_HOME"])
    (home / "delete-called").touch()
    for path in (home / "sessions").rglob("rollout-*-" + args[2] + ".jsonl*"):
        path.unlink()
else:
    sys.exit(1)
'''


class Fixture:
    def __init__(self, root):
        self.env = {"HOME": str(root), "CODEX_HOME": str(root / ".codex"),
                    "PATH": str(root / "bin"), "TMPDIR": str(root), "LC_ALL": "C.UTF-8"}
        self.home = Path(self.env["CODEX_HOME"])
        self.state = root / ".local" / "share" / "cage" / "codex-sessions"
        self.project = root / "project"
        self.project.mkdir(parents=True)

    def helper(self, operation, **request):
        run = subprocess.run(
            [sys.executable, "-I", str(HELPER), operation, "-"],
            input=json.dumps(request), text=True, capture_output=True, check=True,
            timeout=20, cwd=self.project, env=self.env,
        )
        return json.loads(run.stdout)

    def state_path(self, connection):
        return self.state / connection / "state.json"

    def write_state(self, connection, **details):
        path = self.state_path(connection)
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps({"account": "default", "cwd": str(self.project), **details}), encoding="utf-8")
        return path

    def rollout(self, thread, prompt, created):
        current = time.gmtime(created)
        day = time.strftime("%Y/%m/%d", current)
        date = time.strftime("%Y-%m-%dT%H-%M-%S", current)
        stamp = time.strftime("%Y-%m-%dT%H:%M:%S.000Z", current)
        path = self.home / "sessions" / day / f"rollout-{date}-{thread}.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        records = [
            ("session_meta", {"id": thread, "cwd": str(self.project), "source": "cli"}),
            ("event_msg", {"type": "user_message", "message": prompt}),
            ("event_msg", {"type": "task_complete", "last_agent_message": "synthetic answer"}),
        ]
        path.write_text("".join(json.dumps({"timestamp": stamp, "type": kind, "payload": payload}) + "\n"
                                for kind, payload in records), encoding="utf-8")
        return path

    def install_cli_stand_in(self):
        binary = Path(self.env["PATH"]) / "codex"
        binary.parent.mkdir()
        binary.write_text(f"#!{sys.executable}\n" + CODEX_STAND_IN, encoding="utf-8")
        binary.chmod(0o700)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def result(case, expected, observed, **detail):
    reported = {"id": case, "status": "PASS" if observed == expected else "FAIL",
                "expected": expected, "observed": observed}
    if detail:
        reported["detail"] = detail
    return reported


def ended_lease(fixture, lease_id, acquired_at):
    # Capture the same process fingerprint stored by the guest TUI launcher.
    # The placeholder keeps stdin open until its acquisition has been recorded.
    with subprocess.Popen([sys.executable, "-I", "-c", "import sys; sys.stdin.read()"],
                          stdin=subprocess.PIPE, env=fixture.env, start_new_session=True) as terminal:
        stat = Path(f"/proc/{terminal.pid}/stat").read_text(encoding="utf-8")
        start = stat.rsplit(")", 1)[1].split()[19]
        terminal.communicate(timeout=5)
    return {"id": lease_id, "pid": terminal.pid, "start": start, "pgid": terminal.pid,
            "account": "default", "thread": "", "cwd": str(fixture.project), "acquired_at": acquired_at}


def ownership(root, *, other_already_bound):
    fixture = Fixture(root)
    # Model the disk left by two completed terminals for the same account and project.
    # A was blank; only B produced a rollout. No running CLI needs to be simulated.
    now = time.time()
    blank_state = fixture.write_state(CONNECTION, lease=ended_lease(fixture, CONNECTION, now - 15))
    b_details = {"thread_id": THREAD} if other_already_bound else {"lease": ended_lease(fixture, OTHER_CONNECTION, now - 10)}
    other_state = fixture.write_state(OTHER_CONNECTION, **b_details)
    source = fixture.rollout(THREAD, "terminal B synthetic turn", now - 3)
    old_source = fixture.rollout(CONTROL_THREAD, "previous day", now - 86400)
    os.utime(old_source, (now - 86400, now - 86400))
    before = {path: digest(path) for path in (other_state, source, old_source)}

    expected = {"first_read_thread": "", "second_read_thread": "", "stored_thread": "",
                "first_read_turns": 0, "lease_cleared": True, "other_files_unchanged": True}
    first = fixture.helper("view", connection=CONNECTION)
    second = fixture.helper("view", connection=CONNECTION)
    state = json.loads(blank_state.read_text(encoding="utf-8"))
    observed = {"first_read_thread": first.get("thread_id"), "second_read_thread": second.get("thread_id"),
                "stored_thread": state.get("thread_id", ""), "first_read_turns": len(first.get("turns", [])),
                "lease_cleared": "lease" not in state,
                "other_files_unchanged": all(path.is_file() and digest(path) == previous for path, previous in before.items())}
    return result("S-01-control" if other_already_bound else "S-01", expected, observed,
                  sibling_binding_present=other_already_bound)


def permanent_deletion(root, *, compressed):
    fixture = Fixture(root)
    fixture.install_cli_stand_in()
    fixture.write_state(CONNECTION, thread_id=THREAD)
    now = time.time()
    target = fixture.rollout(THREAD, "purge this fixture", now)
    neighbor = fixture.rollout(CONTROL_THREAD, "retain this fixture", now)
    if compressed:
        zstd = shutil.which("zstd")
        if zstd is None:
            return {"id": "S-02", "status": "BLOCKED", "expected": "a valid Zstandard rollout",
                    "observed": "zstd is unavailable"}
        cold = target.with_suffix(".jsonl.zst")
        subprocess.run([zstd, "-q", str(target), "-o", str(cold)], check=True, timeout=10, capture_output=True)
        target.unlink()
        target = cold
    before = digest(target)
    neighbor_before = digest(neighbor)
    visible_before = fixture.helper("view", thread=THREAD)
    receipt = fixture.helper("purge", thread=THREAD, connection=CONNECTION, workspace=str(fixture.project))
    visible_after = fixture.helper("view", thread=THREAD)
    observed = {"success_receipt": receipt.get("ok") is True, "rollout_exists": target.exists(),
                "connection_state_exists": fixture.state_path(CONNECTION).exists(),
                "neighbor_unchanged": neighbor.is_file() and digest(neighbor) == neighbor_before,
                "compression_recognized_before": visible_before.get("history_compressed"),
                "compression_recognized_after": visible_after.get("history_compressed")}
    expected = {"success_receipt": True, "rollout_exists": False, "connection_state_exists": False,
                "neighbor_unchanged": True, "compression_recognized_before": compressed,
                "compression_recognized_after": False}
    return result("S-02" if compressed else "S-02-control", expected, observed,
                  retained_bytes_match=target.is_file() and digest(target) == before,
                  cli_delete_called=(fixture.home / "delete-called").exists())


def main():
    with tempfile.TemporaryDirectory(prefix="cage-history-audit-") as folder:
        root = Path(folder)
        results = [ownership(root / "ownership", other_already_bound=False),
                   ownership(root / "ownership-control", other_already_bound=True),
                   permanent_deletion(root / "deletion", compressed=True),
                   permanent_deletion(root / "deletion-control", compressed=False)]
    print(json.dumps(results, indent=2, ensure_ascii=False))
    return 1 if any(item["status"] == "FAIL" for item in results) else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, subprocess.SubprocessError, ValueError) as error:
        print(f"History audit did not complete: {error}", file=sys.stderr)
        sys.exit(2)
