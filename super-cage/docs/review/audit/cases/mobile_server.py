"""Run the mobile receipt audit with a Go test overlay and a real file store."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

CAGE = Path(__file__).resolve().parents[4]
SOURCE = Path(__file__).resolve().parent / "testdata" / "mobile_receipt_test.go"
SUITE = "TestAuditMobileReceipt"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--go", default="go", help="Go toolchain executable")
    args = parser.parse_args()
    if not (CAGE / "internal/workbench/web/index.html").is_file():
        parser.exit(2, "Build the workbench UI with `make cage-ui` in super-cage first.\n")
    with tempfile.TemporaryDirectory(prefix="cage-audit-mobile-", dir=CAGE.parents[1]) as scratch:
        root = Path(scratch)
        directories = {name: root / name for name in ("shim", "control", "tmp")}
        for directory in directories.values():
            directory.mkdir()
        (directories["shim"] / "config").touch()
        overlay = root / "overlay.json"
        virtual_test = CAGE / "internal/workbench/audit_mobile_receipt_test.go"
        overlay.write_text(json.dumps({"Replace": {str(virtual_test): str(SOURCE)}}), encoding="utf-8")
        env = dict(os.environ, CAGE_TEST_SSH_SHIM=str(directories["shim"]),
                   CAGE_TEST_SSH_CONTROL=str(directories["control"]), TMPDIR=str(directories["tmp"]),
                   GOTMPDIR=str(directories["tmp"]))
        result = subprocess.run([args.go, "test", "-overlay", str(overlay), "-count=1", "-json",
                                 "./internal/workbench", "-run", f"^{SUITE}$"],
                                cwd=CAGE, env=env, capture_output=True, text=True)
    rows = []
    for line in result.stdout.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        message = event.get("Output", "")
        if " AUDIT " in message and event.get("Test", "").startswith(SUITE + "/"):
            rows.append(json.loads(message.split(" AUDIT ", 1)[1]))
    expected = {"F-07.server", "F-07.server-control"}
    failures = int(any(row["status"] == "FAIL" for row in rows))
    if len(rows) != 2 or {row["id"] for row in rows} != expected or result.returncode != failures:
        print(result.stderr, result.stdout[-4000:], file=sys.stderr)
        return 2
    print(json.dumps(rows, ensure_ascii=False, indent=2))
    return failures


if __name__ == "__main__":
    sys.exit(main())
