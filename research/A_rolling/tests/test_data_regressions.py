"""Temporary synthetic fixtures for storage/recovery, never research-quality tests."""
import concurrent.futures
import hashlib
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import threading
import unittest
from unittest import mock
import zipfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import knowledge as k

QUALITY={
    "strongest_judgment":"Synthetic condition makes the stated outcome more likely",
    "mechanism":"The synthetic condition changes the relevant decision stage",
    "decision_rule":"Check the synthetic condition before choosing the action",
    "ranked_competing_explanations":["A competing synthetic explanation"],
    "reversal_evidence":"A synthetic case with the condition and opposite outcome",
    "boundary":"Synthetic fixture only",
}
QUALITY_REPORT="""Synthetic report [src:T-0#text:0001]

## Strongest judgment

Synthetic condition makes the stated outcome more likely.

## Mechanism

The synthetic condition changes the relevant decision stage.

## Decision rule

Check the synthetic condition before choosing the action.

## Ranked competing explanations

The competing synthetic explanation is secondary.

## Reversal evidence

A synthetic case with the condition and opposite outcome would change the judgment.

## Boundary

Synthetic fixture only.
"""


class StorageRegressionTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(prefix="synthetic_data_test_",dir=ROOT)
        self.root=Path(self.temp.name)
        self.repo=self.root/"repo"
        src=self.repo/"data/sources";src.mkdir(parents=True)
        self.articles=[dict(source_id=f"T-{i}",thread_id=f"T-{i}",kind="article",title="Synthetic title",text=f"Synthetic source {i}. 甲乙。\n\nSecond paragraph.",meta={"author_key_hash":"fixture-author"}) for i in range(4)]
        comments=[dict(source_id="T-0:comment-1",thread_id="T-0",kind="comment",title="",text="Synthetic comment.",meta={})]
        for name,rows in (("articles",self.articles),("comments",comments)):
            (src/f"{name}.jsonl").write_text("\n".join(json.dumps(x,ensure_ascii=False) for x in rows),encoding="utf-8")
        old=self.repo/"research/next_stage/A01";old.mkdir(parents=True)
        (old/"claims.jsonl").write_text(json.dumps({"claim_id":"OLD","title":"Synthetic legacy","statement":"Synthetic historical statement","evidence":[]}),encoding="utf-8")
        self.db=self.root/"knowledge.sqlite"
        k.init(self.db,self.repo,None)
        self.c=k.connect(self.db,True)
        self.run_number=0

    def tearDown(self):
        self.c.close()
        self.temp.cleanup()

    def write(self,path,decision,files=None):
        for name in ("research.md","review.md"):
            body="SYNTHETIC STORAGE FIXTURE: "+name
            if name=="research.md" and k.load(path/"input.json").get("kind")!="pilot":
                checkpoint = path/"research.checkpoint.json"
                if checkpoint.is_file():
                    meta=k.load(checkpoint)
                    prefix=(path/"research.md").read_bytes()[:int(meta["prefix_bytes"])].decode("utf-8")
                    prefix=prefix.replace("<!-- research-in-progress -->", "")
                    body = prefix + "\nSYNTHETIC STORAGE FIXTURE BODY\n"
                body += "\n<!-- research-complete -->\n"
            (path/name).write_text(body,encoding="utf-8")
        # These are storage fixtures; their default keeps synthetic records open.
        if k.load(path/"input.json").get("kind")!="pilot" and isinstance(decision,dict) and "promotion_audit" not in decision:
            decision=dict(decision,promotion_audit=[{
                "semantic_ids":[x["id"]],"disposition":"keep_semantic",
                "rationale":"Synthetic storage fixture only",
                "evidence":x.get("source_blocks") or ["T-0#text:0001"]
            } for x in decision.get("semantic_records",[]) if isinstance(x.get("id"),str) and x["id"]])
        k.save(path/"decision.json",decision)
        for name,body in (files or {}).items():
            f=path/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(body,encoding="utf-8")

    def pilot(self,semantic=None):
        path=self.root/"pilot"
        k.prepare_pilot(self.c,0,path,["T-0"])
        decision={"categories":[{"ref":"@cat","name":"Synthetic category","definition":"Synthetic fixture only"}],"handoff":"Synthetic pilot handoff"}
        if semantic:decision["semantic_records"]=semantic
        self.write(path,decision)
        receipt=k.commit(self.c,path,True)
        self.cat=receipt["aliases"]["@cat"]
        return path,receipt

    def prepared(self,**kwargs):
        self.run_number+=1
        path=self.root/f"run-{self.run_number}"
        k.prepare_round(self.c,path,**kwargs)
        return path

    def first_knowledge(self):
        self.pilot()
        path=self.prepared()
        decision={"reports":[{"ref":"@paper","body":QUALITY_REPORT}],"claims":[{"ref":"@claim","summary":"Synthetic condition makes the stated outcome more likely","report":"@paper","categories":[self.cat],"quality":QUALITY}],"handoff":"Synthetic next"}
        self.write(path,decision)
        rec=k.commit(self.c,path)
        return rec["aliases"]["@paper"],rec["aliases"]["@claim"]

    def counts(self):
        return {name:self.c.execute(f"SELECT count(*) FROM {name}").fetchone()[0] for name in ("rounds","categories","category_history","reports","claims","observations","semantic_records","semantic_links","evidence","report_dependencies")}

    def assert_rejected(self,path,decision,pattern=None):
        before=self.counts()
        self.write(path,decision)
        context=self.assertRaisesRegex(ValueError,pattern) if pattern else self.assertRaises((ValueError,sqlite3.Error))
        with context:k.commit(self.c,path)
        self.assertEqual(self.counts(),before)

    def test_exact_pilot_and_preserved_sample_queue(self):
        with self.assertRaisesRegex(ValueError,"at least one"):
            k.prepare_pilot(self.c,0,self.root/"empty",[])
        path=self.root/"exact"
        k.prepare_pilot(self.c,0,path,["T-2","T-2"])
        self.assertEqual([x["id"] for x in k.load(path/"input.json")["threads"]],["T-2"])

        extended=self.root/"extended"
        k.prepare_pilot(self.c,0,extended,["T-1"],path/"input.json")
        self.assertEqual([x["id"] for x in k.load(extended/"input.json")["threads"]],["T-2","T-1"])
        self.write(extended,{"categories":[{"name":"Sample class","definition":"Synthetic only"}],"handoff":"Synthetic"})
        k.commit(self.c,extended,True)
        self.assertEqual(k.status(self.c)["completed_articles"],0)
        next_run=self.prepared()
        self.assertEqual(k.load(next_run/"input.json")["thread"],"T-0")

    def test_quality_is_editorial_not_a_heading_or_prefix_test(self):
        rid,cid=self.first_knowledge()
        path=self.prepared()
        self.write(path,{"reports":[{"ref":rid,"body":"A different style [src:T-1#text:0001]"}],
                         "claims":[{"ref":cid,"summary":"Independent paraphrase","report":rid}]})
        k.commit(self.c,path)
        self.assertEqual(k.claim_detail(self.c,cid)["summary"],"Independent paraphrase")

    def test_revisit_recovery_and_no_double_count(self):
        self.first_knowledge()
        expected=k.next_article(self.c)
        self.c.execute("INSERT INTO meta VALUES('reading_plan',?)",(json.dumps({"first":1,"last":1,"after":1}),))
        self.c.commit()
        path=self.prepared()
        inp=k.load(path/"input.json")
        self.assertEqual((inp["kind"],inp["revisit_of"],inp["thread"]),("revisit",1,"T-1"))
        self.assertIn("T-1",(path/"input/thread.md").read_text())
        self.write(path,{"semantic_records":[{"id":"e","kind":"test","text":"example","source_blocks":["T-0#text:0001"]}],
                         "promotion_audit":[{"semantic_ids":["e"],"categories":[self.cat],"disposition":"keep_semantic","rationale":"Synthetic revisit fixture","evidence":["T-0#text:0001"]}]})
        receipt=k.commit(self.c,path)
        self.assertEqual(receipt,k.commit(self.c,path))
        self.assertEqual(receipt["revisit_of"],1)
        self.assertEqual(k.status(self.c)["completed_articles"],1)
        self.assertEqual(k.find(self.c,"example","semantic",self.cat)[0]["seq"],2)
        self.assertEqual(k.load(self.prepared()/"input.json")["thread"],expected["id"])
        self.assertEqual(k.reading_progress(self.c)["units"],1)

    def test_selected_revisit_then_chronological_recovery(self):
        self.first_knowledge()
        second=self.prepared()
        self.write(second,{"reports":[{"ref":"@standalone","body":"independent"}]})
        report=k.commit(self.c,second)["aliases"]["@standalone"]
        self.c.execute("INSERT INTO meta VALUES('reading_plan',?)",
                       (json.dumps({"first":1,"last":2,"priority":2,"after":2}),))
        self.c.commit()
        for old in (2,1):
            replay=self.prepared()
            self.assertEqual(k.load(replay/"input.json")["revisit_of"],old)
            self.assertIn(report,[r["id"] for r in k.load(replay/"input/report_manifest.json")["unbound"]])
            self.write(replay,{})
            k.commit(self.c,replay)
        self.assertEqual(k.status(self.c)["completed_articles"],2)
        self.assertEqual(k.reading_progress(self.c)["remaining_revisits"],0)
        self.assertEqual(k.load(self.prepared()/"input.json")["thread"],"T-3")

    def test_semantic_index_includes_pilot_and_unclassified_and_counts_actual_status(self):
        self.pilot([{"id":"a","text":"alpha","kind":"k","status":"open"}])
        path=self.prepared()
        self.write(path,{"semantic_records":[{"id":"b","text":"alpha beta","kind":"k","status":"reviewed","categories":[self.cat],"source_blocks":["T-0#text:0001"]},
                                             {"id":"c","text":"alpha","kind":"k","source_blocks":["T-0#text:0001"]}]})
        k.commit(self.c,path)
        status=k.status(self.c)
        self.assertEqual((status["semantic_open"],status["semantic_after_pilot"]),(1,2))
        index=k.load(self.prepared()/"input/semantic_index.json")
        self.assertEqual([(r["record_id"],r["categories"]) for r in index["records"]],[("a",[]),("b",[self.cat]),("c",[])])
        self.assertEqual([x["record_id"] for x in k.find(self.c,"alpha","semantic",self.cat,also=["beta|gamma"])],["b"])
        self.assertFalse(k.find(self.c,"alpha","semantic",also=["beta","none"]))

    def test_refresh_relative_to_plan_excludes_synthesis(self):
        self.first_knowledge()
        self.c.execute("INSERT INTO meta VALUES('reading_plan',?)",(json.dumps({"after":1}),))
        for n in range(2,13):
            self.c.execute("INSERT INTO rounds SELECT ?,?,thread,task,folder,input,artifacts,changes,handoff,digest,created FROM rounds WHERE seq=1",
                (n,"synthesis" if n==5 else "revisit"))
            self.assertEqual(k.reading_progress(self.c)["refresh_due"],n==12)
        self.assertEqual(k.reading_progress(self.c)["units"],10)
        self.assertEqual(k.load(self.prepared()/"input.json")["base"],12)

    def test_formal_queue_excludes_a_pilot_sample(self):
        path, _ = self.pilot()
        next_run = self.prepared()
        self.assertEqual(k.load(path / "input.json")["threads"][0]["id"], "T-0")
        self.assertEqual(k.load(next_run / "input.json")["thread"], "T-1")

    def test_pilot_previous_run_merges_three_articles_without_rewriting_sources(self):
        def snapshot(path):
            return {f.relative_to(path).as_posix():f.read_bytes() for f in path.rglob("*") if f.is_file()}
        db_before=hashlib.sha256(self.db.read_bytes()).hexdigest()
        first=self.root/"pilot-01"
        k.prepare_pilot(self.c,0,first,["T-0"])
        self.assertEqual(k.load(first/"input/categories.json"),[])
        self.assertFalse((first/"input/pilot_previous.json").exists())
        first_input=k.load(first/"input.json");first_input["task"]="Synthetic pilot T-0";k.save(first/"input.json",first_input)
        first_categories=[{"ref":"@a","name":"Synthetic A","definition":"Original A definition","examples":["old example"],"notes":"original notes"},{"ref":"@b","name":"Synthetic B","definition":"Original B definition","boundary":{"keep":"unchanged"}}]
        first_decision={"categories":first_categories,"semantic_records":[{"id":"first-open","kind":"fixture","text":"First reviewed open discovery"}],"handoff":{"research":"first discovery","review":"first correction","next":"compare second"}}
        self.write(first,first_decision)
        first_experience="第一篇经验\r\n保留原始换行。\r\n".encode("utf-8")
        (first/"experience.md").write_bytes(first_experience)
        first_before=snapshot(first)

        second=self.root/"pilot-02"
        k.prepare_pilot(self.c,0,second,["T-1"],previous_run=first)
        self.assertEqual(k.load(second/"input/categories.json"),first_categories)
        control=k.load(second/"input/pilot_previous.json")
        self.assertEqual(control["task"],"Synthetic pilot T-0")
        self.assertEqual(control["handoff"],first_decision["handoff"])
        for name in ("research.md","review.md","decision.json","experience.md"):
            self.assertEqual((second/control["previous"][Path(name).stem]).read_bytes(),(first/name).read_bytes())
        self.assertEqual(k.load(second/control["semantic_records"]["file"])[control["semantic_records"]["field"]],first_decision["semantic_records"])
        self.assertEqual((second/control["previous_run"]).resolve(),first.resolve())
        second_decision={"categories":[{"ref":"@a","examples":["replacement example"],"notes":"revised notes only"},{"ref":"@b","definition":"Revised B definition"},{"ref":"@c","name":"Synthetic C","definition":"New C definition"}],"semantic_records":[{"id":"second-open","kind":"fixture","text":"Second reviewed open discovery"}],"handoff":"Second reviewed handoff"}
        self.write(second,second_decision)
        second_experience="第二篇经验\r\n接续原发现。\r\n".encode("utf-8")
        (second/"experience.md").write_bytes(second_experience)
        second_before=snapshot(second)

        third=self.root/"pilot-03"
        process=subprocess.run([sys.executable,str(ROOT/"knowledge.py"),"--db",str(self.db),"prepare-pilot","--n","0","--include","T-2","--previous-run",str(second),"--out",str(third)],capture_output=True,text=True)
        self.assertEqual(process.returncode,0,process.stderr)
        self.assertEqual(json.loads(process.stdout)["threads"],1)
        merged=k.load(third/"input/categories.json")
        self.assertEqual(merged,[dict(first_categories[0],examples=["replacement example"],notes="revised notes only"),dict(first_categories[1],definition="Revised B definition"),second_decision["categories"][2]])
        third_control=k.load(third/"input/pilot_previous.json")
        self.assertEqual(third_control["task"],"T-1")
        self.assertEqual(third_control["handoff"],second_decision["handoff"])
        self.assertEqual((third/third_control["previous"]["experience"]).read_bytes(),second_experience)
        self.assertEqual(k.load(third/third_control["semantic_records"]["file"])[third_control["semantic_records"]["field"]],second_decision["semantic_records"])
        self.assertEqual(snapshot(first),first_before)
        self.assertEqual(snapshot(second),second_before)
        with self.assertRaisesRegex(ValueError,"new output directory"):
            k.prepare_pilot(self.c,0,second,["T-2"],previous_run=first)
        self.assertEqual(snapshot(second),second_before)
        self.assertEqual(hashlib.sha256(self.db.read_bytes()).hexdigest(),db_before)
        self.assertEqual(k.latest(self.c),-1)
        self.assertEqual(k.categories(self.c),[])

    def test_pilot_previous_full_dictionary_compatibility_and_invalid_new_category(self):
        previous=self.root/"old-pilot"
        k.prepare_pilot(self.c,0,previous,["T-0"])
        (previous/"input/categories.json").unlink()
        full=[{"ref":"@old","name":"Old complete definition","definition":"Synthetic previous full dictionary","examples":["preserved"]}]
        self.write(previous,{"categories":full,"handoff":"Legacy complete dictionary"})
        following=self.root/"new-pilot"
        k.prepare_pilot(self.c,0,following,["T-1"],None,previous)
        self.assertEqual(k.load(following/"input/categories.json"),full)
        self.assertNotIn("experience",k.load(following/"input/pilot_previous.json")["previous"])
        self.write(following,{"categories":[{"ref":"@new","name":"Missing its definition"}]})
        decision_before=(following/"decision.json").read_bytes()
        rejected=self.root/"invalid-pilot"
        with self.assertRaisesRegex(ValueError,"definition"):
            k.prepare_pilot(self.c,0,rejected,["T-2"],previous_run=following)
        self.assertFalse(rejected.exists())
        self.assertEqual((following/"decision.json").read_bytes(),decision_before)
        self.assertEqual(k.latest(self.c),-1)

    def test_manifest_invariants_and_old_null_row_do_not_end_queue(self):
        self.pilot();path=self.prepared();original=k.load(path/"input.json")
        self.write(path,{"handoff":"Synthetic empty increment"})
        before=self.counts()
        for change in ({"thread":None},{"thread":"T-2"},{"seq":9},{"kind":"other"},{"base":-1}):
            with self.subTest(change=change):
                k.save(path/"input.json",dict(original,**change))
                with self.assertRaises(ValueError):k.commit(self.c,path)
                self.assertEqual(self.counts(),before)
        k.save(path/"input.json",original)
        k.commit(self.c,path)
        with self.c:self.c.execute("UPDATE rounds SET thread=NULL WHERE seq=1")
        next_run=self.prepared()
        self.assertEqual(k.load(next_run/"input.json")["thread"],"T-1")

    def test_category_report_search_keeps_the_claims_exact_version(self):
        rid,cid=self.first_knowledge()
        path=self.prepared()
        self.write(path,{"reports":[{"ref":rid,"body":f"Synthetic revision [report:{rid}@1] [src:T-1#text:0001]"}],"handoff":"Report revised independently"})
        k.commit(self.c,path)
        self.assertEqual(k.claim_detail(self.c,cid)["report_version"],1)
        self.assertEqual([(x["id"],x["version"]) for x in k.find(self.c,"","report",self.cat)],[(rid,1)])
        self.assertEqual(next(x["version"] for x in k.find(self.c,"","report") if x["id"]==rid),2)
        self.assertEqual({x["block"] for x in k.trace(self.c,rid+"@2")["original_blocks"]},{"T-0#text:0001","T-1#text:0001"})

    def test_report_references_fail_loudly_and_forward_aliases_work(self):
        rid,_=self.first_knowledge();path=self.prepared()
        for citation in ("[report:@missing]",f"[report:{rid}]","[report:@category]"):
            with self.subTest(citation=citation):
                self.assert_rejected(path,{"categories":[{"ref":"@category","name":"Another synthetic class","definition":"Fixture"}],"reports":[{"ref":"@paper","body":"Synthetic "+citation}]})
        self.write(path,{"reports":[{"ref":"@first","body":"Synthetic forward link [report:@second]"},{"ref":"@second","body":"Synthetic target [src:T-1#text:0001]"}]})
        rec=k.commit(self.c,path)
        first=rec["aliases"]["@first"];second=rec["aliases"]["@second"]
        self.assertEqual(k.report_detail(self.c,first)["dependencies"],[{"dep_id":second,"dep_version":1}])

    def test_duplicate_ids_and_invalid_category_parent_roll_back(self):
        rid,cid=self.first_knowledge();path=self.prepared()
        examples=[
            {"reports":[{"ref":rid,"body":"one"},{"ref":rid,"body":"two"}]},
            {"claims":[{"ref":cid,"summary":"one"},{"ref":cid,"summary":"two"}]},
            {"categories":[{"ref":self.cat,"notes":"one"},{"ref":self.cat,"notes":"two"}]},
            {"categories":[{"ref":"@same","name":"Synthetic collision","definition":"Fixture"}],"reports":[{"ref":"@same","body":"Fixture"}]},
            {"categories":[{"ref":"@bad","name":"Bad parent","definition":"Fixture","parent":"@missing"}]},
            {"categories":[{"ref":"@a","name":"Cycle A","definition":"Fixture","parent":"@b"},{"ref":"@b","name":"Cycle B","definition":"Fixture","parent":"@a"}]},
            {"claims":[{"ref":"@empty","report":rid}]},
        ]
        for decision in examples:
            with self.subTest(decision=decision):self.assert_rejected(path,decision)

    def test_paths_are_normalized_and_archived_absolute_keys_are_safe(self):
        self.pilot();path=self.prepared()
        report=path/"reports/paper.md";report.parent.mkdir()
        report.write_text("Original synthetic report [src:T-0#text:0001]",encoding="utf-8")
        self.write(path,{"reports":[{"ref":"@paper","file":str(report)}]})
        with self.assertRaisesRegex(ValueError,"relative"):k.commit(self.c,path)
        outside=self.root/"outside.md";outside.write_text("Outside synthetic fixture",encoding="utf-8")
        (path/"linked.md").symlink_to(outside)
        self.write(path,{"reports":[{"ref":"@paper","file":"linked.md"}]})
        with self.assertRaisesRegex(ValueError,"inside"):k.commit(self.c,path)
        self.write(path,{"reports":[{"ref":"@paper","file":"reports/../reports/paper.md"}]})
        k.commit(self.c,path)
        archived=k.round_data(self.c,1)["artifacts"]
        self.assertIn("reports/paper.md",archived)
        body=archived.pop("reports/paper.md");archived[str(report)]=body
        with self.c:self.c.execute("UPDATE rounds SET artifacts=? WHERE seq=1",(json.dumps(archived),))
        report.write_text("Do not overwrite this old file",encoding="utf-8")
        following=self.prepared()
        self.assertEqual(report.read_text(),"Do not overwrite this old file")
        self.assertFalse((following/"input/previous").exists())
        self.assertNotIn("artifacts",k.load(following/"input/previous.json"))
        self.assertEqual(k.round_data(self.c,1)["artifacts"][str(report)],body)

    def test_open_semantic_payload_optional_links_and_full_retrieval(self):
        self.pilot();path=self.prepared()
        extra={"condition":{"who":["one","two"],"unresolved":True},"original_wording":"保留未知自然语义"}
        item={"id":"same-record","kind":"unexpected_condition","text":"Synthetic open fact [src:T-0#text:0001] [report:@paper]","source_blocks":["T-0:comment-1#text:0001"],"categories":["@newcat"],"claims":["@claim"],"reports":["@paper"],**extra}
        self.write(path,{"categories":[{"ref":"@newcat","name":"Semantic fixture class","definition":"Synthetic"}],"reports":[{"ref":"@paper","body":QUALITY_REPORT}],"claims":[{"ref":"@claim","summary":"Synthetic condition makes the stated outcome more likely","report":"@paper","quality":QUALITY}],"semantic_records":[item],"observations":[{"text":"Independent synthetic observation [src:T-0#text:0001]"}]})
        rec=k.commit(self.c,path)
        row=k.semantic_detail(self.c,"same-record",1)
        self.assertEqual(row["data"],{key:value for key,value in item.items() if key not in ("id","kind","text")})
        self.assertIn({"kind":"category","target":rec["aliases"]["@newcat"],"version":0},row["links"])
        self.assertIn({"kind":"report","target":rec["aliases"]["@paper"],"version":1},row["links"])
        self.assertEqual(len(k.find(self.c,"","semantic",rec["aliases"]["@newcat"])),1)
        self.assertEqual(k.find(self.c,"","semantic",self.cat),[])
        with self.assertRaisesRegex(ValueError,"Category filtering"):k.find(self.c,"","source",self.cat)
        following=self.prepared()
        for field,value in (("source_blocks","not-a-block"),("categories","@missing"),("claims","C-missing"),("reports","R-missing@1")):
            with self.subTest(field=field):
                self.assert_rejected(following,{"semantic_records":[{"id":"bad","kind":"fixture","text":"Fixture",field:[value]}]})
        self.write(following,{"semantic_records":[{"id":"same-record","kind":"second","text":"Second synthetic record","source_blocks":["T-0#text:0001"],**extra}]})
        k.commit(self.c,following)
        with self.assertRaisesRegex(ValueError,"--seq"):k.semantic_detail(self.c,"same-record")
        self.assertEqual(k.semantic_detail(self.c,"same-record",2)["data"],dict(extra,source_blocks=["T-0#text:0001"]))
        out=self.root/"export";k.export(self.c,out)
        self.assertIn("Independent synthetic observation",(out/"OBSERVATIONS.md").read_text())
        self.assertIn("保留未知自然语义",(out/"SEMANTIC.md").read_text())
        self.assertEqual(k.load(out/"semantic_records.json")[0]["data"],row["data"])

    def test_readonly_old_schema_then_transactional_migration_preserves_json(self):
        original={"id":"old-open","kind":"legacy_open","text":"Synthetic historical fact","categories":["@cat"],"source_blocks":["T-0#text:0001"],"unrecognized":{"nested":[1,2,3]}}
        self.pilot([original]);payload=self.c.execute("SELECT data FROM semantic_records").fetchone()[0]
        self.c.close()
        old=sqlite3.connect(self.db)
        with old:
            old.execute("DROP TABLE semantic_links")
            old.execute("PRAGMA user_version=0")
        old.close()
        readonly=k.connect(self.db)
        try:
            self.assertEqual(k.status(readonly)["schema_version"],0)
            self.assertEqual(len(k.find(readonly,"","semantic",self.cat)),1)
            self.assertEqual(k.semantic_detail(readonly,"old-open",0)["data"],json.loads(payload))
        finally:readonly.close()
        self.c=k.connect(self.db,True)
        self.assertEqual(k.status(self.c)["schema_version"],2)
        self.assertEqual(self.c.execute("SELECT data FROM semantic_records").fetchone()[0],payload)
        self.assertEqual(len(k.semantic_detail(self.c,"old-open",0)["links"]),2)
        self.assertEqual(self.c.execute("PRAGMA foreign_key_check").fetchall(),[])

    def test_schema_without_semantic_table_is_readable_and_upgradable(self):
        self.c.close();old=sqlite3.connect(self.db)
        with old:
            old.execute("DROP TABLE semantic_links");old.execute("DROP TABLE semantic_records");old.execute("PRAGMA user_version=0")
        old.close()
        readonly=k.connect(self.db)
        try:
            self.assertEqual(k.status(readonly)["semantic_records"],0)
            self.assertEqual(k.find(readonly,"","semantic"),[])
        finally:readonly.close()
        self.c=k.connect(self.db,True)
        self.assertTrue(k.has_table(self.c,"semantic_links"))
        self.assertEqual(k.status(self.c)["schema_version"],2)

    def test_receipt_recovery_and_concurrent_identical_submission(self):
        self.pilot();path=self.prepared();self.write(path,{"handoff":"Synthetic retry test"})
        actual_save=k.save
        def failing_receipt(file,value):
            if Path(file).name=="receipt.json":raise OSError("Synthetic receipt failure")
            return actual_save(file,value)
        with mock.patch.object(k,"save",side_effect=failing_receipt):
            with self.assertRaisesRegex(OSError,"receipt failure"):k.commit(self.c,path)
        self.assertEqual(k.latest(self.c),1)
        self.assertFalse((path/"receipt.json").exists())
        receipt=k.commit(self.c,path)
        self.assertEqual(k.load(path/"receipt.json"),receipt)
        following=self.prepared();self.write(following,{"handoff":"Synthetic concurrent retry"})
        barrier=threading.Barrier(2)
        def worker():
            conn=k.connect(self.db,True)
            try:
                barrier.wait(timeout=5)
                return k.commit(conn,following)
            finally:conn.close()
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            results=list(pool.map(lambda _:worker(),range(2)))
        self.assertEqual(results[0],results[1])
        self.assertEqual(self.c.execute("SELECT count(*) FROM rounds WHERE seq=2").fetchone()[0],1)
        self.write(following,{"handoff":"Different synthetic artifacts"})
        with self.assertRaisesRegex(ValueError,"different artifacts"):k.commit(self.c,following)

    def test_backup_captures_wal_and_refuses_overwrite(self):
        self.c.execute("PRAGMA journal_mode=WAL")
        self.pilot()
        destination=self.root/"snapshot.sqlite"
        result=k.backup(self.c,destination)
        self.assertEqual(result["sha256"],hashlib.sha256(destination.read_bytes()).hexdigest())
        snap=k.connect(destination)
        try:
            self.assertEqual(k.status(snap),k.status(self.c))
            self.assertEqual(snap.execute("PRAGMA integrity_check").fetchone()[0],"ok")
        finally:snap.close()
        with self.assertRaisesRegex(ValueError,"overwrite"):k.backup(self.c,destination)

    def test_thread_markdown_keeps_long_text_all_comments_metadata_and_json(self):
        article=dict(self.articles[0],title="Unique long article title",text="".join(f"ARTICLE-PARAGRAPH-{i:04d}：完整正文 {i}。"+"甲乙丙丁。"*20+"\n\n" for i in range(80)),sha="synthetic-article-sha",meta={"author_key_hash":"fixture-author","nested":{"preserve":[1,"二"]}})
        comments=[dict(source_id=f"T-0:comment-{i}",thread_id="T-0",kind="comment",title=f"Unique comment title {i:03d}",text="".join(f"COMMENT-{i:03d}-PARAGRAPH-{j:03d}：全部采集评论。\n\n" for j in range(14)),sha=f"synthetic-comment-sha-{i}",meta={"reply_to":"T-0","position":i}) for i in range(17)]
        for name,items in (("articles",[article,*self.articles[1:]]),("comments",comments)):
            (self.repo/f"data/sources/{name}.jsonl").write_text("\n".join(json.dumps(x,ensure_ascii=False) for x in items),encoding="utf-8")
        db=self.root/"reading.sqlite";k.init(db,self.repo,None)
        def cli(*options):
            proc=subprocess.run([sys.executable,str(ROOT/"knowledge.py"),"--db",str(db),"thread","T-0",*options],capture_output=True,text=True)
            self.assertEqual(proc.returncode,0,proc.stderr)
            return proc.stdout
        before=hashlib.sha256(db.read_bytes()).hexdigest()
        default=json.loads(cli())
        self.assertIsInstance(default,list)
        self.assertEqual([x["source"] for x in default],[article,*comments])
        self.assertEqual(json.loads(cli("--format","json")),default)
        markdown=cli("--format","markdown")
        metadata=[json.loads(line.removeprefix("Metadata: ")) for line in markdown.splitlines() if line.startswith("Metadata: ")]
        self.assertEqual(metadata,[{key:value for key,value in source.items() if key not in ("title","text")} for source in [article,*comments]])
        self.assertEqual(markdown.count("ARTICLE-PARAGRAPH-"),80)
        self.assertEqual(markdown.count("：全部采集评论。"),17*14)
        for part in default:
            for block in part["blocks"]:
                self.assertEqual(markdown.count(f"[{block['id']}]"),1,block["id"])
                self.assertEqual(markdown.count(block["text"]),1,block["id"])
        conn=k.connect(db)
        try:k.write_thread(conn,"T-0",self.root/"prepared-thread")
        finally:conn.close()
        self.assertEqual((self.root/"prepared-thread/thread.md").read_text(encoding="utf-8"),markdown)
        self.assertEqual(k.load(self.root/"prepared-thread/thread.json"),{"thread":"T-0","parts":default})
        self.assertEqual(hashlib.sha256(db.read_bytes()).hexdigest(),before)

    def test_report_markdown_preserves_full_selected_version_and_json(self):
        rid,_=self.first_knowledge()
        original=k.report_detail(self.c,rid+"@1")
        path=self.prepared()
        body="# 完整合成报告\n\n"+"".join(f"REPORT-PARAGRAPH-{i:04d}：应完整保留的论证段落。"+"详细论述。"*20+"\n\n" for i in range(100))+f"[report:{rid}@1] [src:T-1#text:0001]\n"
        self.write(path,{"reports":[{"ref":rid,"title":"Synthetic long report","body":body}]})
        k.commit(self.c,path)
        def cli(ref,*options):
            proc=subprocess.run([sys.executable,str(ROOT/"knowledge.py"),"--db",str(self.db),"report",ref,*options],capture_output=True,text=True)
            self.assertEqual(proc.returncode,0,proc.stderr)
            return proc.stdout
        default=json.loads(cli(rid+"@2"))
        self.assertEqual(default,k.report_detail(self.c,rid+"@2"))
        self.assertEqual(json.loads(cli(rid+"@2","--format","json")),default)
        markdown=cli(rid+"@2","--format","markdown")
        self.assertTrue(markdown.startswith(f"# 报告 {rid}@2\n"))
        self.assertIn("标题：Synthetic long report",markdown)
        self.assertIn("知识轮次：2",markdown)
        self.assertEqual(markdown.count(body),1)
        self.assertEqual(markdown.count("REPORT-PARAGRAPH-"),100)
        self.assertIn(f"- [report:{rid}@1]",markdown)
        self.assertIn("- [src:T-1#text:0001]",markdown)
        first=cli(rid+"@1","--format","markdown")
        self.assertTrue(first.startswith(f"# 报告 {rid}@1\n"))
        self.assertEqual(first.count(original["body"]),1)
        self.assertNotIn("REPORT-PARAGRAPH-",first)

    def test_all_data_cli_commands_on_a_synthetic_full_cycle(self):
        db=self.root/"cli.sqlite"
        def cli(*args,dbpath=db):
            proc=subprocess.run([sys.executable,str(ROOT/"knowledge.py"),"--db",str(dbpath),*map(str,args)],capture_output=True,text=True)
            self.assertEqual(proc.returncode,0,proc.stderr)
            return json.loads(proc.stdout)
        cli("init","--repo",self.repo)
        pilot=self.root/"cli-pilot"
        cli("prepare-pilot","--n",0,"--include","T-0","--out",pilot)
        self.write(pilot,{"categories":[{"ref":"@cli","name":"CLI fixture class","definition":"Synthetic"}],"handoff":"Fixture"})
        pilot_receipt=cli("pilot-commit","--run",pilot)
        cat=pilot_receipt["categories"][0]
        path=self.root/"cli-round"
        cli("prepare-round","--out",path)
        self.write(path,{"reports":[{"ref":"@r","body":QUALITY_REPORT.replace("[src:T-0#text:0001]","CLI fixture [src:T-0#text:0001]")}],"claims":[{"ref":"@c","summary":"Synthetic condition makes the stated outcome more likely","report":"@r","categories":[cat],"quality":QUALITY}],"observations":[{"text":"CLI observation [src:T-0#text:0001]","categories":[cat],"claims":["@c"]}],"semantic_records":[{"id":"cli-open","kind":"fixture","text":"CLI open fact","categories":[cat],"source_blocks":["T-0#text:0001"]}],"handoff":"Fixture"})
        receipt=cli("round-commit","--run",path)
        for args in (("status",),("categories",),("thread","T-0"),("block","T-0#text:0001"),("legacy","A01:OLD:1"),("claim",receipt["aliases"]["@c"]),("report",receipt["aliases"]["@r"]+"@1"),("trace",receipt["aliases"]["@r"]+"@1"),("observation",1),("semantic","cli-open","--seq",1),("round",1)):
            with self.subTest(command=args):cli(*args)
        for scope in ("claim","report","observation","semantic","source","author","legacy"):
            cli("search","fixture|synthetic","--scope",scope,"--limit",1,"--offset",0)
        self.assertEqual(len(cli("search","--scope","semantic","--category",cat)),1)
        cli("export","--out",self.root/"cli-export")
        cli("backup","--out",self.root/"cli-backup.sqlite")
        cli("prepare-round","--question","Synthetic synthesis question","--reports",receipt["aliases"]["@r"]+"@1","--out",self.root/"cli-synthesis")
        archive=self.root/"fixture.zip"
        with zipfile.ZipFile(archive,"w") as z:
            for file in self.repo.rglob("*"):
                if file.is_file():z.write(file,"synthetic/"+file.relative_to(self.repo).as_posix())
        result=cli("init","--snapshot",archive,dbpath=self.root/"snapshot-init.sqlite")
        self.assertEqual(result["source_counts"],[{"kind":"article","n":4},{"kind":"comment","n":1}])


if __name__=="__main__":unittest.main(verbosity=2)
