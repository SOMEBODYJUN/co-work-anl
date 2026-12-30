"""Packet delivery tests; synthetic fixtures make no semantic research claims."""
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
sys.path.insert(0, str(ROOT))
import knowledge as k
import packet

QUALITY={"strongest_judgment":"Fixture condition makes the outcome more likely","mechanism":"The condition changes the decision stage","decision_rule":"Check the condition before acting","ranked_competing_explanations":["Other fixture explanation"],"reversal_evidence":"Opposite fixture outcome under the condition","boundary":"Fixture only"}
QUALITY_REPORT="""Fixture [src:TEST-A#text:0001]
## Strongest judgment
Fixture condition makes the outcome more likely.
## Mechanism
The condition changes the decision stage.
## Decision rule
Check the condition before acting.
## Ranked competing explanations
Other fixture explanation is secondary.
## Reversal evidence
Opposite fixture outcome changes the judgment.
## Boundary
Fixture only.
"""


class TestPacket(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="packet-test-", dir=REPO)
        self.addCleanup(self.temporary.cleanup)
        self.work = Path(self.temporary.name)
        self.repo = self.work / "checkout with spaces"
        self.module = self.repo / "research/A_rolling"
        self.module.mkdir(parents=True)
        for name in ("context", "prompts"):
            shutil.copytree(ROOT / name, self.module / name)
        transfer = self.repo / "research/knowledge_transfer"
        transfer.mkdir(parents=True)
        for name in ("06_现实推断操作.md", "07_Claim判断传承.md"):
            shutil.copy2(ROOT.parent / "knowledge_transfer" / name, transfer / name)
        for name in ("packet.py", "knowledge.py", "refresh_context.py", "schema.sql", "DATA_TOOLS.md",
                     "cognition_packet.md", "cognition_history_index.md", "cognition_history_map.md"):
            shutil.copy2(ROOT / name, self.module / name)
        source = self.repo / "data/sources"
        source.mkdir(parents=True)
        articles = [dict(source_id=tid, thread_id=tid, kind="article", title="Synthetic fixture",
                         text="Synthetic process only.\n\n第二段完整原文。", meta={}, sha="fixture")
                    for tid in ("TEST-A", "TEST-B")]
        comments = [dict(source_id="TEST-A:comment-1", thread_id="TEST-A", kind="comment",
                         title="", text="Synthetic comment from a separate person.", meta={}, sha="fixture")]
        for name, rows in (("articles", articles), ("comments", comments)):
            (source / f"{name}.jsonl").write_text(
                "\n".join(json.dumps(row, ensure_ascii=False) for row in rows), encoding="utf-8")
        self.db = self.repo / "custom state/actual database.sqlite"
        k.init(self.db, self.repo, None)
        with k.connect(self.db, True) as connection:
            connection.execute("INSERT INTO reports VALUES(?,?,?,?,?)", ("LEG-FIXTURE", 1, "Fixture inherited report", "Inherited report body [src:TEST-A#text:0001]", -1))
            connection.execute("INSERT INTO claims VALUES(?,?,?,?,?,?,?)", ("LEG-FIXTURE", 1, "Fixture inherited claim", "Inherited claim summary", "LEG-FIXTURE", 1, -1))

    def prepare_pilot(self, name="pilot"):
        run = self.repo / "runs" / name
        with k.connect(self.db) as connection:
            k.prepare_pilot(connection, 0, run, ["TEST-A"])
        return run

    def write_artifacts(self, run, decision):
        research = f"CURRENT_RESEARCH_SECRET::{run.name}"
        if k.load(run / "input.json").get("kind") != "pilot":
            checkpoint = run / "research.checkpoint.json"
            if checkpoint.is_file():
                meta = k.load(checkpoint)
                prefix = (run / "research.md").read_bytes()[:int(meta["prefix_bytes"])].decode("utf-8")
                research = prefix.replace("<!-- research-in-progress -->", "") + "\n" + research
            research += "\n<!-- research-complete -->\n"
        (run / "research.md").write_text(research, encoding="utf-8")
        (run / "review.md").write_text("Synthetic review fixture only", encoding="utf-8")
        if k.load(run / "input.json").get("kind") != "pilot" and "promotion_audit" not in decision:
            decision=dict(decision,promotion_audit=[{
                "semantic_ids":[x["id"]],"disposition":"keep_semantic",
                "rationale":"Synthetic packet fixture only","evidence":["TEST-A#text:0001"]
            } for x in decision.get("semantic_records",[])])
        k.save(run / "decision.json", decision)

    def build(self, run, role="research", stage="pilot"):
        out = run / "packets" / role
        result = packet.build(self.repo, run, role, stage, out, db=self.db)
        return result, (out / "context.md").read_text(encoding="utf-8")

    def run_packet_commands(self, context):
        section = context.split("## Exact tool commands\n", 1)[1].split("\n\n## ", 1)[0]
        commands = "\n".join(re.findall(r"```sh\n(.*?)\n```", section, flags=re.S))
        commands += "\nread_ar status"
        result = subprocess.run(["bash", "-e", "-c", commands], cwd=self.work,
                                capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('"source_counts"', result.stdout)

    def test_real_prepare_flow_all_stages_and_commands(self):
        """Use the actual preparation/commit/query code on an isolated fixture DB."""
        pilot = self.prepare_pilot()
        result, context = self.build(pilot)
        self.assertEqual(Path(result["database"]["absolute_path"]), self.db)
        self.assertIn("input/001/thread.md", context)
        self.assertIn("input/001/thread.json", context)
        self.assertIn("TEST-A:comment-1", (pilot / "input/001/thread.md").read_text())
        self.run_packet_commands(context)
        self.write_artifacts(pilot, {"categories": [{"name": "Fixture category", "definition": "Synthetic only"}],
                                     "semantic_records": [{"id": "fixture-k0", "kind": "fixture", "text": "K0 reviewed semantic fixture", "source_blocks": ["TEST-A#text:0001"], "evidence_status": "author_report"}],
                                     "handoff": "Synthetic previous handoff"})
        _, review_context = self.build(pilot, "review")
        self.assertNotIn("CURRENT_RESEARCH_SECRET::pilot", review_context)
        self.assertIn("Research artifact to inspect after independent reading", review_context)
        with k.connect(self.db, True) as connection:
            k.commit(connection, pilot, True)
            formal = self.repo / "runs/formal"
            k.prepare_round(connection, formal)
        self.assertEqual(k.load(formal / "input.json")["thread"], "TEST-B")
        category_index = k.load(formal / "input/categories_index.json")
        self.assertEqual(len(category_index), 1)
        self.assertEqual(set(category_index[0]), {"id", "name", "definition"})
        k0_snapshot = k.load(formal / "input/k0_semantic_records.json")
        self.assertEqual(k0_snapshot["count"], 1)
        self.assertEqual(k0_snapshot["records"][0]["record_id"], "fixture-k0")
        k0_claims = k.load(formal / "input/k0_claims.json")
        self.assertEqual(k0_claims["count"], 1)
        self.assertEqual(k0_claims["claims"][0]["id"], "LEG-FIXTURE")
        self.assertEqual(len(k.load(formal / "input/k0_claim_reports_manifest.json")["reports"]), 1)
        current_claims = k.load(formal / "input/current_claims.json")
        self.assertEqual(current_claims["count"], 1)
        self.assertEqual(current_claims["claims"][0]["id"], "LEG-FIXTURE")
        self.assertEqual(len(k.load(formal / "input/report_manifest.json")["current"]), 1)
        self.assertTrue(k.load(formal / "input/claim_history.json")["claims"])
        packet_result, context = self.build(formal, stage="formal")
        self.assertEqual(packet_result['phase'],'formal')
        self.assertIn('phase: formal',context)
        self.assertNotIn("Synthetic previous handoff", context)
        self.assertNotIn(str(formal / "input/previous/research.md"), context)
        self.assertIn(str(formal / "input/k0_semantic_records.json"), context)
        self.assertIn("input/categories_index.json", context)
        self.assertIn("input/current_claims.json", context)
        first=Path(packet_result['first_read']['absolute_path']).read_text()
        for name in ('06_现实推断操作.md','07_Claim判断传承.md'):
            method=(self.repo/'research/knowledge_transfer'/name).read_text()
            self.assertEqual(first.count(method),1)
            self.assertNotIn(method,context)
        self.assertEqual(context.count('read_ar()'),1)
        self.assertIn("claim_transfer", packet_result)
        self.run_packet_commands(context)
        self.write_artifacts(formal, {
            "reports": [{"ref": "@paper", "title": "Synthetic report", "body": QUALITY_REPORT}],
            "claims": [{"ref": "@claim", "summary": "Fixture condition makes the outcome more likely", "report": "@paper", "quality": QUALITY}],
            "handoff": "Synthetic formal handoff",
        })
        _, formal_review_context = self.build(formal, "review", "formal")
        self.assertLess(formal_review_context.index("input/k0_semantic_records.json"),
                        formal_review_context.index("Research artifact to inspect after independent reading"))
        with k.connect(self.db, True) as connection:
            receipt = k.commit(connection, formal)
            report_ref = receipt["aliases"]["@paper"] + "@1"
            synthesis = self.repo / "runs/synthesis"
            k.prepare_round(connection, synthesis, question="Synthetic comparison only", reports=[report_ref])
        result, context = self.build(synthesis, stage="synthesis")
        self.assertEqual(len(result["prompt_sources"]), 3)
        self.assertIn("Synthesis prompt overlay", context)
        self.assertIn("Synthetic comparison only", context)
        self.assertIn(str(synthesis / "input/reports/001.md"), context)
        self.assertNotIn('first_read.md',context)
        self.run_packet_commands(context)
        self.write_artifacts(synthesis, {"handoff": "Synthetic synthesis only"})
        _, review_context = self.build(synthesis, "review", "synthesis")
        self.assertNotIn("CURRENT_RESEARCH_SECRET::synthesis", review_context)

    def test_article_first_read_is_independent_for_both_roles(self):
        pilot=self.prepare_pilot()
        self.write_artifacts(pilot,{"categories":[{"name":"A","definition":"cat"}],"handoff":"EARLIER_OPINION"})
        with k.connect(self.db,True) as c:
            k.commit(c,pilot,True)
            run=self.repo/"formal"
            k.prepare_round(c,run)
        for role in ("research","review"):
            if role=="review":
                self.write_artifacts(run,{})
                (run/"drafts").mkdir()
                (run/"drafts/PROPOSED_CONCLUSION.md").write_text("PRIVATE_DRAFT")
            result,full=self.build(run,role,"formal")
            first=Path(result["first_read"]["absolute_path"]).read_text()
            for name in ("06_现实推断操作.md","07_Claim判断传承.md"):
                self.assertIn((self.repo/"research/knowledge_transfer"/name).read_text(),first)
            for secret in ("EARLIER_OPINION","PROPOSED_CONCLUSION","PRIVATE_DRAFT","CURRENT_RESEARCH_SECRET","Inherited claim summary"):
                self.assertNotIn(secret,first)
            self.assertIn(str(run/"input/thread.md"),first)
            self.assertIn(str(run/(role+".first.md")),first)
            original_lookup=first.split("## Exact tool commands",1)[1]
            self.assertNotIn("read_ar report",original_lookup)
            self.assertNotIn("read_ar categories",original_lookup)
            self.assertNotIn("EARLIER_OPINION",full)
            self.assertNotIn("ARCHIVE_INDEX",full)
            self.assertFalse(result["previous_sources"])
            self.assertFalse(any(x["layer"].startswith("archive") for x in result["cognition_sources"]))
            self.assertIn("input/semantic_index.json",full)
            command=next(t for t in full.splitlines() if t.startswith("read_ar()"))
            subprocess.run(["bash","-ec",command+"\nread_ar search 'second|第二段' --also 完整 --scope source"],
                           capture_output=True,check=True)
            actual=json.loads((run/(role+".reads.jsonl")).read_text())
            self.assertEqual(actual["request"]["also"],["完整"])
            self.assertEqual({m["thread"] for m in actual["matches"]},{"TEST-A","TEST-B"})

    def test_build_is_deterministic_and_does_not_change_database(self):
        run = self.prepare_pilot()
        before = hashlib.sha256(self.db.read_bytes()).hexdigest()
        one, context_one = self.build(run)
        manifest_one = (run / "packets/research/manifest.json").read_bytes()
        two, context_two = self.build(run)
        self.assertEqual(one, two)
        self.assertEqual(context_one, context_two)
        self.assertEqual(manifest_one, (run / "packets/research/manifest.json").read_bytes())
        self.assertEqual(before, hashlib.sha256(self.db.read_bytes()).hexdigest())
        self.assertEqual(len([r for r in one["cognition_sources"] if r["layer"] == "archive"]), 14)
        for record in one["cognition_sources"]:
            if record["layer"] == "archive":
                self.assertFalse(record["inline"])

    def test_relocation_uses_moved_checkout_prompts_inputs_db_and_commands(self):
        run = self.prepare_pilot()
        _, old_context = self.build(run)
        original_repo = self.repo
        moved = self.work / "relocated package"
        self.repo.rename(moved)
        self.repo = moved
        self.module = moved / "research/A_rolling"
        self.db = moved / self.db.relative_to(original_repo)
        run = moved / run.relative_to(original_repo)
        common = self.module / "prompts/common.md"
        common.write_text(common.read_text() + "\nMOVED_CURRENT_COMMON_SENTINEL\n")
        _, context = self.build(run)
        self.assertIn("MOVED_CURRENT_COMMON_SENTINEL", context)
        self.assertNotIn(str(original_repo), context)
        self.assertIn(str(original_repo), old_context)
        self.assertIn(str(self.db), context)
        self.run_packet_commands(context)
        command = [sys.executable, str(self.module / "packet.py"), "--repo", str(moved),
                   "--run", str(run), "--db", str(self.db), "--role", "research", "--stage", "pilot",
                   "--out", str(run / "packets/direct_cli")]
        result = subprocess.run(command, cwd=self.work, capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["database"]["absolute_path"], str(self.db))

    def test_knowledge_packet_cli_forwards_explicit_database(self):
        run = self.prepare_pilot()
        result = subprocess.run(
            [sys.executable, str(self.module / "knowledge.py"), "--db", str(self.db), "packet",
             "--repo", str(self.repo), "--run", str(run), "--role", "research", "--stage", "pilot",
             "--out", str(run / "packets/knowledge_cli")],
            capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["database"]["absolute_path"], str(self.db))

    def test_review_requires_a_real_nonempty_research_file(self):
        run = self.prepare_pilot()
        for content in (None, "", "\n \n"):
            if content is not None:
                (run / "research.md").write_text(content)
            with self.assertRaisesRegex(FileNotFoundError, "nonempty research.md"):
                self.build(run, "review")
            self.assertFalse((run / "packets/review").exists())

    def test_review_keeps_current_research_and_drafts_deferred(self):
        run = self.prepare_pilot()
        (run / "research.md").write_text("PRIVATE_CURRENT_RESEARCH_SENTINEL")
        (run / "drafts").mkdir()
        (run / "drafts/paper.md").write_text("PRIVATE_CURRENT_DRAFT_SENTINEL")
        result, context = self.build(run, "review")
        self.assertNotIn("PRIVATE_CURRENT_RESEARCH_SENTINEL", context)
        self.assertNotIn("PRIVATE_CURRENT_DRAFT_SENTINEL", context)
        self.assertEqual({r["run_relative_path"] for r in result["deferred_research_artifacts"]},
                         {"research.md", "drafts/paper.md"})
        self.assertIn(str(run / "research.md"), context)
        self.assertIn(str(run / "drafts/paper.md"), context)

    def test_pilot_previous_controls_and_consolidation_phase(self):
        run = self.prepare_pilot("consolidation")
        control = run / "input/pilot_previous.json"
        k.save(control, {"categories": ["Earlier category"], "handoff": "Earlier reviewed handoff",
                         "previous": {"review": "previous/review.md"}})
        (run / "previous").mkdir()
        (run / "previous/review.md").write_text("Previously reviewed result")
        inputs = k.load(run / "input.json")
        inputs["phase"] = "pilot_consolidation"
        k.save(run / "input.json", inputs)
        result, context = self.build(run)
        self.assertEqual(result["phase"], "pilot_consolidation")
        self.assertIn("Earlier reviewed handoff", context)
        self.assertIn("Pilot consolidation input", context)
        self.assertIn("pilot_previous.json", context)
        self.assertIn(str(run / "previous/review.md"), context)
        self.assertTrue(any(r["run_relative_path"] == "previous/review.md" for r in result["previous_sources"]))
        k.save(control, {"handoff": "LARGE_CONTROL_SENTINEL" + "x" * 10000})
        result, context = self.build(run)
        self.assertIn(str(control), context)
        self.assertNotIn("LARGE_CONTROL_SENTINEL", context)
        previous_control = next(r for r in result["control_files"]
                                if r["run_relative_path"] == "input/pilot_previous.json")
        self.assertFalse(previous_control["inline"])

    def test_formal_review_rejects_in_progress_research(self):
        run = self.prepare_pilot("formal-progress")
        inputs = k.load(run / "input.json")
        inputs["kind"] = "article"
        inputs["base"] = 0
        k.save(run / "input.json", inputs)
        (run / "research.md").write_text("# checkpoint\n<!-- research-in-progress -->\n")
        with self.assertRaisesRegex(ValueError, "in-progress"):
            self.build(run, "review", "formal")
        self.assertFalse((run / "packets/review").exists())

    def test_formal_review_rejects_both_research_markers(self):
        run = self.prepare_pilot("formal-both-markers")
        inputs = k.load(run / "input.json")
        inputs["kind"] = "article"
        inputs["base"] = 0
        k.save(run / "input.json", inputs)
        (run / "research.md").write_text(
            "# checkpoint\n<!-- research-in-progress -->\nbody\n<!-- research-complete -->\n",
            encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "in-progress"):
            self.build(run, "review", "formal")
        self.assertFalse((run / "packets/review").exists())

    def test_formal_review_rejects_marker_embedded_in_prose(self):
        run = self.prepare_pilot("formal-marker-contamination")
        inputs = k.load(run / "input.json")
        inputs["kind"] = "article"
        inputs["base"] = 0
        k.save(run / "input.json", inputs)
        (run / "research.md").write_text(
            "# checkpoint\nResearch paragraph <!-- research-in-progress -->\n",
            encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "occupy its own line"):
            self.build(run, "review", "formal")
        self.assertFalse((run / "packets/review").exists())

    def test_formal_review_rejects_nonterminal_complete_marker(self):
        run = self.prepare_pilot("formal-nonterminal-complete")
        inputs = k.load(run / "input.json")
        inputs["kind"] = "article"
        inputs["base"] = 0
        k.save(run / "input.json", inputs)
        (run / "research.md").write_text(
            "# checkpoint\nBody\n<!-- research-complete -->\nTrailing prose\n",
            encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "final line"):
            self.build(run, "review", "formal")
        self.assertFalse((run / "packets/review").exists())

    def test_quoted_source_escape_does_not_break_valid_completion_protocol(self):
        run=self.prepare_pilot('literal-source-escape')
        inputs=k.load(run/'input.json');inputs.update(kind='article',base=0)
        k.save(run/'input.json',inputs)
        text='# Research\nSource quotes `\\n# heading` literally.\n<!-- research-complete -->\n'
        (run/'research.md').write_text(text,encoding='utf-8')
        k.validate_formal_research_marker(text)
        result,_=self.build(run,'review','formal')
        self.assertEqual(result['phase'],'formal')

    def test_finish_research_owns_completion_state_and_is_idempotent(self):
        run=self.prepare_pilot("finish-research")
        inputs=k.load(run/"input.json");inputs.update(kind="article",base=0,seq=1)
        k.save(run/"input.json",inputs)
        k.bootstrap_research_checkpoint(run)
        with self.assertRaisesRegex(ValueError,"empty"):
            k.finish_research(run)
        with (run/"research.md").open("a") as f:
            f.write("\nReal fixture body; no reading declaration.\n")
        self.assertEqual(k.finish_research(run)["state"],"research_complete")
        before=(run/"research.md").read_bytes()
        k.finish_research(run)
        self.assertEqual(before,(run/"research.md").read_bytes())
        result,_=self.build(run,"review","formal")
        self.assertEqual(result["phase"],"formal")

    def test_refresh_modes_separate_methods_from_dynamic_state(self):
        outputs={}
        for mode in ("startup","periodic"):
            path=self.repo/(mode+".json")
            result=subprocess.run([sys.executable,str(self.module/"refresh_context.py"),
                "--db",str(self.db),"--mode",mode,"--out",str(path)],capture_output=True,text=True)
            self.assertEqual(result.returncode,0,result.stderr)
            outputs[mode]=path.with_suffix(".md").read_text()
            self.assertEqual(k.load(path)["mode"],mode)
        for name in ("06_现实推断操作.md","07_Claim判断传承.md"):
            text=(self.repo/"research/knowledge_transfer"/name).read_text()
            self.assertEqual(outputs["startup"].count(text),1)
            self.assertNotIn(text,outputs["periodic"])
        self.assertIn("LEG-FIXTURE",outputs["startup"])
        self.assertIn("LEG-FIXTURE",outputs["periodic"])
        self.assertNotIn("sha256",outputs["startup"])
        self.assertNotIn("Review：独立深化",outputs["startup"])
        self.assertLess(len(outputs["periodic"]),len(outputs["startup"]))

    def test_refresh_reason_defaults_to_effective_mode_and_preserves_explicit_label(self):
        cases = [([], "startup", "startup"),
                 (["--mode", "periodic"], "periodic", "periodic"),
                 (["--mode", "resume"], "resume", "resume"),
                 (["--reason", "periodic_10_article_refresh"], "periodic", "periodic_10_article_refresh"),
                 (["--mode", "resume", "--reason", "host_recovery"], "resume", "host_recovery")]
        for index, (arguments, mode, reason) in enumerate(cases):
            with self.subTest(arguments=arguments):
                path=self.repo/f"reason-{index}.json"
                result=subprocess.run([sys.executable,str(self.module/"refresh_context.py"),
                    "--db",str(self.db),"--out",str(path),*arguments],capture_output=True,text=True)
                self.assertEqual(result.returncode,0,result.stderr)
                metadata=k.load(path)
                self.assertEqual(metadata["mode"],mode)
                self.assertEqual(metadata["reason"],reason)

    def test_model_facing_delivery_is_entry_points_only(self):
        run=self.prepare_pilot("small-stdout")
        manifest,_=self.build(run)
        brief=packet.delivery(manifest)
        self.assertTrue(Path(brief["packet"]).is_file())
        self.assertTrue(Path(brief["manifest"]).is_file())
        self.assertNotIn("cognition_sources",brief)
        self.assertNotIn("run_files",brief)
        self.assertNotIn("sha256",json.dumps(brief))

    def test_prepared_custom_location_is_discovered_after_relocation(self):
        pilot=self.prepare_pilot("recover-base")
        self.write_artifacts(pilot,{"categories":[{"name":"A","definition":"fixture"}]})
        with k.connect(self.db,True) as c:
            k.commit(c,pilot,True)
            run=self.repo/"freely chosen runs"/"current"
            k.prepare_round(c,run)
            self.assertIn(str(run),k.status(c)["pending_runs"])
        index=self.db.parent/".pending_runs.json"
        self.assertTrue(index.is_file())
        self.assertTrue(all(not Path(x).is_absolute() for x in k.load(index)))
        moved=self.work/"moved package"
        shutil.copytree(self.repo,moved)
        new_db=moved/self.db.relative_to(self.repo)
        new_run=moved/run.relative_to(self.repo)
        with k.connect(new_db) as c:
            actual=k.status(c)["pending_runs"]
        self.assertIn(str(new_run),actual)
        self.assertNotIn(str(run),actual)

    def test_bundle_preserves_recovered_research_relative_paths(self):
        pilot=self.prepare_pilot("package-base")
        self.write_artifacts(pilot,{"categories":[{"name":"A","definition":"fixture"}]})
        with k.connect(self.db,True) as c:
            k.commit(c,pilot,True)
            run=self.repo/"freely chosen runs"/"current"
            k.prepare_round(c,run)
        archive=self.work/"standalone.zip"
        result=subprocess.run([sys.executable,str(ROOT/"delivery/build_production_package.py"),
            "--database",str(self.db),"--workspace",str(self.repo),"--out",str(archive),
            "--name","Portable"],capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)
        with zipfile.ZipFile(archive) as z:
            self.assertIn("Portable/freely chosen runs/current/input/thread.md",z.namelist())
            z.extractall(self.work/"fresh location")
        root=self.work/"fresh location/Portable"
        db=root/"research/A_rolling/state/knowledge.sqlite"
        result=subprocess.run([sys.executable,str(root/"research/A_rolling/knowledge.py"),
            "--db",str(db),"status"],capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertIn(str(root/"freely chosen runs/current"),json.loads(result.stdout)["pending_runs"])

    def test_archival_integrity_and_missing_database_fail_before_dispatch(self):
        run = self.prepare_pilot()
        with self.assertRaisesRegex(FileNotFoundError, "provide --db"):
            packet.build(self.repo, run, "research", "pilot", run / "packets/missing_db",
                         db=self.repo / "absent.sqlite")
        provenance = k.load(self.module / "context/archives_manifest.json")
        self.assertEqual(len(provenance["unavailable_full_sources"]), 2)
        for missing in provenance["unavailable_full_sources"]:
            self.assertFalse((self.repo / missing["path"]).exists())
        archive = self.repo / provenance["archives"][0]["path"]
        archive.write_text(archive.read_text() + "\nUNAUTHORIZED_ARCHIVAL_REWRITE\n")
        with self.assertRaisesRegex(ValueError, "historical archive changed"):
            self.build(run)
        self.assertFalse((run / "packets/research").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
