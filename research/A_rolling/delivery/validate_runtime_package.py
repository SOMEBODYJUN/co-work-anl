"""Check runtime-only delivery in isolation. This validator is not shipped."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

REPO = Path(__file__).resolve().parents[3]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    archive = args.archive.resolve()
    with tempfile.TemporaryDirectory(prefix="runtime unpacked ", dir=archive.parent) as temporary:
        unpack = Path(temporary)
        with zipfile.ZipFile(archive) as z:
            assert z.testzip() is None
            assert len(z.infolist()) == 39
            assert all(not p.startswith("/") and ".." not in Path(p).parts for p in z.namelist())
            z.extractall(unpack)
        root = unpack / "A_Run_20261229_K134"
        manifest = json.loads((root / "PACKAGE_MANIFEST.json").read_text())
        for item in manifest["files"]:
            p = root / item["path"]
            assert p.stat().st_size == item["bytes"] and sha(p) == item["sha256"]
        for absent in ("data", "research/A_rolling/pilot", "research/A_rolling/tests",
                       "research/A_rolling/audit", "research/A_rolling/validation",
                       "research/A_rolling/experiments", "research/A_rolling/checkpoints"):
            assert not (root / absent).exists(), absent
        module = root / "research/A_rolling"
        sys.path.insert(0, str(module))
        import knowledge as k
        import packet
        db = module / "state/knowledge.sqlite"
        original_hash = sha(db)
        assert original_hash == sha(REPO / "research/A_rolling/state/knowledge.sqlite")
        with k.connect(db) as c:
            assert c.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
            status = k.status(c)
            assert status["last_round"] == 134
            raw = {r["id"]: json.loads(r["raw"]) for r in k.records(c, "SELECT id,raw FROM sources")}
            verified = 0
            for name in ("articles", "comments"):
                # Match the importer: byte line boundaries preserve Unicode
                # line-separator characters occurring inside JSON strings.
                for line in (REPO / f"data/sources/{name}.jsonl").read_bytes().splitlines():
                    if not line.strip():
                        continue
                    item = json.loads(line)
                    assert raw[item["source_id"]] == item
                    verified += 1
            assert verified == len(raw) == 8488
            claim = k.one(c, "SELECT * FROM current_claims LIMIT 1")
            assert k.claim_detail(c, claim["id"])
            ref = claim["report_id"] + "@" + str(claim["report_version"])
            assert k.report_detail(c, ref) and k.trace(c, ref)
            assert k.round_data(c, 77)["artifacts"]
            run = root / "smoke/new round"
            inp = k.prepare_round(c, run)
            assert inp["seq"] == 135 and inp["kind"] == "revisit" and inp["revisit_of"] == 77
            block = k.get_thread(c, inp["thread"])[0]["blocks"][0]["id"]
            assert k.find(c, "", "source", limit=1)
            report = k.one(c, "SELECT id,version FROM current_reports LIMIT 1")
            synth = root / "smoke/synthesis"
            k.prepare_round(c, synth, question="Synthetic delivery smoke only",
                            reports=[f"{report['id']}@{report['version']}"])
        for stage, folder in (("formal", run), ("synthesis", synth)):
            result = packet.build(root, folder, "research", stage, folder / "packets/research", db=db)
            assert result["phase"] == "formal"
            checkpoint = k.load(folder / "research.checkpoint.json")
            prefix = (folder / "research.md").read_bytes()[:checkpoint["prefix_bytes"]].decode()
            (folder / "research.md").write_text(
                prefix + "\nSynthetic delivery smoke only; no model call or reading claimed.\n"
                "<!-- research-complete -->\n", encoding="utf-8")
            result = packet.build(root, folder, "review", stage, folder / "packets/review", db=db)
            assert result["phase"] == "formal"
        actual = module / "state/rounds/K000135"
        packet.build(root, actual, "research", "formal", actual / "packets/research_local", db=db)
        refreshed = subprocess.run(
            [sys.executable, str(module / "refresh_context.py"), "--db", str(db),
             "--out", str(root / "smoke/refresh.json"), "--reason", "runtime_delivery_smoke"],
            capture_output=True, text=True, check=True)
        assert json.loads(refreshed.stdout)["last_round"] == 134
        # Write only an additional disposable DB copy, not the delivered DB.
        write_db = root / "smoke/write.sqlite"
        shutil.copyfile(db, write_db)
        (run / "review.md").write_text("Synthetic smoke only; no research verification claimed.", encoding="utf-8")
        k.save(run / "decision.json", {
            "kind": "revisit", "phase": "formal",
            "semantic_records": [{"id": "delivery-smoke", "kind": "synthetic",
                                  "text": "Synthetic fixture only", "source_blocks": [block]}],
            "observations": [{"ref": "@smoke", "text": "Synthetic fixture only [src:" + block + "]"}],
            "promotion_audit": [{"semantic_ids": ["delivery-smoke"], "disposition": "observation",
                                 "observation_refs": ["@smoke"], "rationale": "Synthetic transaction smoke only",
                                 "evidence": ["[src:" + block + "]"]}]})
        with k.connect(write_db, True) as c:
            receipt = k.commit(c, run)
            assert receipt["seq"] == 135 and receipt["observation_ids"]
            assert k.observation_detail(c, receipt["observation_ids"][0])
            next_input = k.prepare_round(c, root / "smoke/next")
            assert next_input["seq"] == 136 and k.status(c)["reading_progress"]["remaining_revisits"] == 129
            assert k.backup(c, root / "smoke/backup.sqlite")
            assert k.export(c, root / "smoke/export")["reports"] > 0
        assert sha(db) == original_hash
        baseline = json.loads((REPO / "research/A_rolling/audit/quality_repair_20261229/before.json").read_text())
        assert all(sha(REPO / p) == h for p, h in baseline["protected_files"].items())
        report = {
            "filename": archive.name, "bytes": archive.stat().st_size, "sha256": sha(archive),
            "archive_files": 39, "manifest_file_hashes": "passed", "sqlite_integrity": "ok",
            "full_original_source_objects_verified": verified, "database_identical_to_production": True,
            "K135_original_files_preserved": True, "unneeded_history_directories_absent": True,
            "standalone_queries": "source/claim/report/trace/round passed",
            "relocated_current_and_new_article_packets": "passed", "synthesis_packets": "passed",
            "main_refresh": "passed", "synthetic_copy_round_commit_and_next_round": "K135 then K136 passed",
            "copy_backup_and_export": "passed", "source_22_protected_files_unchanged": True,
            "model_calls": 0, "production_knowledge_commits": 0}
        out = Path(__file__).with_name("runtime_package_validation_20261229.json")
        out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    main()
