"""Read-only baseline check and packet smoke test on a disposable real DB copy.

No models, research judgments or round commits are run. The synthetic Research
placeholder exists only inside the disposable directory and claims no reading.
Run from any working directory; emits checks.json beside this script.
"""
import hashlib
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
MODULE = REPO / "research/A_rolling"
sys.path.insert(0, str(MODULE))
import knowledge as k
import packet


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    baseline = k.load(HERE / "before.json")
    protected = baseline["protected_files"]
    assert all(digest(REPO / p) == h for p, h in protected.items())
    production = MODULE / "state/knowledge.sqlite"
    with tempfile.TemporaryDirectory(prefix="a-copy-smoke-", dir=REPO) as temporary:
        work = Path(temporary)
        db = work / "copy with spaces.sqlite"
        with k.connect(production) as source, sqlite3.connect(db) as target:
            source.backup(target)
        run = work / "K000135 copy"
        with k.connect(db) as c:
            prepared = k.prepare_round(c, run)
            assert prepared["seq"] == 135 and prepared["kind"] == "revisit"
            assert prepared["revisit_of"] == 77
            copy_status = k.status(c)
        research = packet.build(REPO, run, "research", "formal", run / "packets/research", db=db)
        assert research["phase"] == "formal"
        checkpoint = k.load(run / "research.checkpoint.json")
        prefix = (run / "research.md").read_bytes()[:checkpoint["prefix_bytes"]].decode("utf-8")
        (run / "research.md").write_text(
            prefix + "\nSynthetic packet smoke placeholder only; no model or research was run.\n"
            "<!-- research-complete -->\n", encoding="utf-8")
        review = packet.build(REPO, run, "review", "formal", run / "packets/review", db=db)
        assert review["phase"] == "formal"
        assert review["research_checkpoint_guard"]["prefix_sha256"] == checkpoint["prefix_sha256"]
        for role in ("research", "review"):
            first = (run / "packets" / role / "first_read.md").read_text(encoding="utf-8")
            assert "Synthetic packet smoke placeholder" not in first
            assert "read_ar report " not in first
        refresh_path = work / "refresh.json"
        result = subprocess.run(
            [sys.executable, str(MODULE / "refresh_context.py"), "--db", str(db),
             "--out", str(refresh_path), "--reason", "quality_repair_copy_smoke"],
            capture_output=True, text=True, check=True)
        refresh = k.load(refresh_path)
        assert refresh["status"]["last_round"] == 134
        assert all(digest(REPO / item["path"]) == item["sha256"] for item in refresh["canonical_files"])
        smoke = {"prepared": prepared, "phase": research["phase"],
                 "both_packets_built": True, "source_first_packet_checked": True,
                 "checkpoint_prefix_preserved": True, "main_refresh_built": True,
                 "canonical_files_verified": len(refresh["canonical_files"]),
                 "copied_db_last_round": copy_status["last_round"],
                 "model_calls": 0, "commits": 0,
                 "research_placeholder": "synthetic; disposable; no reading claimed"}
    with k.connect(production) as c:
        current = k.status(c)
        integrity = c.execute("PRAGMA integrity_check").fetchone()[0]
    unchanged = {p: digest(REPO / p) == h for p, h in protected.items()}
    assert all(unchanged.values()) and integrity == "ok"
    assert current["last_round"] == baseline["last_round"]
    assert current["completed_articles"] == baseline["completed_articles"]
    checks = {"production_status": current, "integrity_check": integrity,
              "protected_files_unchanged": unchanged, "smoke": smoke,
              "limits": "Structural verification only; no model judgment or production reading was tested."}
    k.save(HERE / "checks.json", checks)
    print(json.dumps({"protected_files_unchanged": len(unchanged), "integrity": integrity,
                      "production_K": current["last_round"], "coverage": current["coverage"],
                      "smoke_passed": True}, ensure_ascii=False))


if __name__ == "__main__":
    main()
