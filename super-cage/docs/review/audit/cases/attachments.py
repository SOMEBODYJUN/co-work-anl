#!/usr/bin/env python3
"""Audit delivered desktop attachments with a lost completion receipt (F-01)."""

import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import traceback


CAGE = Path(__file__).resolve().parents[4]
PAYLOAD = "品目,金额\n纸张,12\n纸张,8\n纸张,10\n".encode()
EXPECTED = {"size": len(PAYLOAD), "sha256": hashlib.sha256(PAYLOAD).hexdigest()}
REOPEN = """
import hashlib
import json
from pathlib import Path
import sys

try:
    data = Path(sys.argv[1]).read_bytes()
    print(json.dumps({"size": len(data), "sha256": hashlib.sha256(data).hexdigest()}))
except FileNotFoundError:
    print("null")
"""


def reopen(path):
    """Read the captured path in a new process with no Broker state or file handle."""
    proc = subprocess.run(
        [sys.executable, "-c", REOPEN, str(path)],
        check=True, capture_output=True, text=True, timeout=5,
    )
    return json.loads(proc.stdout)


def check(case, condition, expected, observed, **detail):
    return {"id": case, "status": "PASS" if condition else "FAIL",
            "expected": expected, "observed": observed, "detail": detail}


def run(root, broker_class):
    original = root / "报告 📎.csv"
    original.write_bytes(PAYLOAD)
    staging = root / "guest-uploads"
    delivered = {}

    def receive_paths(request, paths):
        delivered.setdefault(request["id"], []).append(tuple(paths) if paths is not None else None)

    broker = broker_class(staging, receive_paths)

    def upload():
        key = broker.start("chooser", multiple=False)["id"]
        data = original.read_bytes()
        broker.receive(key, original.name, [data[:12], data[12:]])
        return key

    def finish(key):
        receipt = broker.finish(key)
        events = delivered.get(key, [])
        if len(events) != 1 or events[0] is None or len(events[0]) != 1:
            raise RuntimeError("completion did not hand off one path")
        path = Path(events[0][0])
        if not path.is_relative_to(staging / key) or path.name != original.name:
            raise RuntimeError("delivered path was outside the isolated batch or renamed")
        return receipt, path

    completed = upload()
    receipt, control_path = finish(completed)
    control = reopen(control_path)
    normal = check(
        "F-01-NORMAL", receipt.get("ok") is True and control == EXPECTED,
        "正常完成后新进程可从交付路径读到原字节",
        "新进程读取成功" if control == EXPECTED else "新进程读取失败或字节不一致",
        receipt=receipt, reopened=control, file_name=original.name,
    )

    cancelled = upload()
    broker.cancel(cancelled)
    staging_removed = not (staging / cancelled).exists()
    cancel_control_kept = reopen(control_path) == EXPECTED
    original_kept = reopen(original) == EXPECTED
    cancel_control = check(
        "F-01-CANCEL-BEFORE-FINISH",
        staging_removed and delivered.get(cancelled) == [None] and cancel_control_kept and original_kept,
        "完成前取消清理待交付副本，保留宿主原件和先前已交付副本",
        "检查暂存目录、取消通知、宿主原件及对照副本",
        staging_removed=staging_removed, cancelled_without_path=delivered.get(cancelled) == [None],
        source_preserved=original_kept, earlier_delivery_preserved=cancel_control_kept,
    )

    timed_out = upload()
    lost_receipt, path = finish(timed_out)
    before = reopen(path)
    # The completed service reply is observed by the auditor and withheld from
    # the caller. Its recovery branch sends the ordinary cancellation.
    cancel_receipt = broker.cancel(timed_out)
    after = reopen(path)
    isolated = reopen(control_path) == EXPECTED and reopen(original) == EXPECTED
    late_cancel = check(
        "F-01", lost_receipt.get("ok") is True and before == EXPECTED and after == EXPECTED and isolated,
        "交付完成、回执遗失并触发取消后，仍能从同一路径重新读到原字节",
        "迟到的取消后回读路径不存在" if after is None else "迟到的取消后路径仍可打开",
        completion_receipt_withheld=lost_receipt, cancel_receipt=cancel_receipt,
        before_cancel=before, after_cancel=after, source_and_earlier_delivery_preserved=isolated,
    )
    return [normal, cancel_control, late_cancel]


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    try:
        spec = importlib.util.spec_from_file_location("desktop_files", CAGE / "internal/cage/desktop-files.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory(prefix="cage-audit-attachments-", dir=Path.cwd()) as work:
            results = run(Path(work), module.Broker)
    except Exception:
        traceback.print_exc()
        sys.exit(2)
    print(json.dumps(results, ensure_ascii=False, indent=2))
    sys.exit(1 if any(result["status"] == "FAIL" for result in results) else 0)
