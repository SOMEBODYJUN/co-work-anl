"""Data-tool tests, with deliberately synthetic research drafts, not model quality tests."""
import sys,tempfile,json,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import knowledge as k

QUALITY={"strongest_judgment":"Fixture condition makes the outcome more likely","mechanism":"The condition changes the decision stage","decision_rule":"Check the condition before acting","ranked_competing_explanations":["Other fixture explanation"],"reversal_evidence":"Opposite fixture outcome under the condition","boundary":"Fixture only"}
QUALITY_REPORT="""Fixture [src:T-0#text:0001] [src:T-0:comment-1#text:0001]
## Strongest judgment
Fixture condition makes the outcome more likely.
## Mechanism
The condition changes the decision stage.
## Decision rule
Check the condition before acting.
## Ranked competing explanations
Other fixture explanation is secondary.
## Reversal evidence
Opposite fixture outcome under the condition changes the judgment.
## Boundary
Fixture only.
"""
def write_run(path,decision,pilot=False,report_files=None):
    for f in ("research.md","review.md"):
        p=path/f;p.parent.mkdir(parents=True,exist_ok=True)
        body="SYNTHETIC TEST ONLY: "+f
        if f=="research.md" and not pilot:
            checkpoint=path/"research.checkpoint.json"
            if checkpoint.is_file():
                meta=k.load(checkpoint)
                prefix=(path/"research.md").read_bytes()[:int(meta["prefix_bytes"])].decode("utf-8")
                body=prefix.replace("<!-- research-in-progress -->", "")+"\n"+body
            body += "\n<!-- research-complete -->\n"
        p.write_text(body,encoding="utf-8")
    # These are storage fixtures; their default keeps synthetic records open.
    if not pilot and isinstance(decision,dict) and "promotion_audit" not in decision:
        decision=dict(decision,promotion_audit=[{
            "semantic_ids":[x["id"]],"disposition":"keep_semantic",
            "rationale":"Synthetic storage fixture only",
            "evidence":x.get("source_blocks") or ["T-0#text:0001"]
        } for x in decision.get("semantic_records",[]) if isinstance(x.get("id"),str) and x["id"]])
    k.save(path/"decision.json",decision)
    for name,text in (report_files or {}).items():
        p=path/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding="utf-8")
class TestKnowledge(unittest.TestCase):
    def test_graph(self):
        root=Path(__file__).resolve().parents[1]
        graph=json.loads((root/"graph.json").read_text(encoding="utf-8"))
        for stage in ("pilot","formal"):
            g=graph[stage]
            nodes={n["id"]:n for n in g["nodes"]}
            self.assertEqual([n["id"] for n in g["nodes"] if n["kind"]=="agent"],["research","review"])
            self.assertIn(["research","review"],g["edges"])
            if stage=="pilot":
                edges=[edge[:2] for edge in g["edges"]]
                self.assertIn(["review","prepare"],edges)
                self.assertIn(["review","consolidate"],edges)
                self.assertIn(["consolidate","publish"],edges)
                self.assertEqual(nodes["consolidate"]["order"],["Research","Review"])
            else:
                edges=[edge[:2] for edge in g["edges"]]
                self.assertIn(["review","main_review"],edges)
                self.assertIn(["main_review","publish"],edges)
                self.assertNotIn(["review","publish"],edges)
                self.assertEqual(nodes["main_review"]["kind"],"main")
            self.assertNotIn(["prepare","review"],g["edges"])
            self.assertIn("research.md",nodes["review"]["reads"])
            for n in g["nodes"]:
                for p in n.get("prompts",[])+n.get("synthesis_prompts",[]):
                    self.assertTrue((root/"prompts"/p).is_file())

    def test_native_graph_data_cycle(self):
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp);repo=d/"repo";src=repo/"data/sources";src.mkdir(parents=True)
            articles=[dict(source_id=f"T-{i}",thread_id=f"T-{i}",kind="article",title="Synthetic fixture",text=("Alpha sentence. 甲。\n\n"+"长文本。" * 300+"\r\n") if i==0 else "Beta 乙。",meta={"author_key_hash":"synthetic"},sha="fixture") for i in range(6)]
            comments=[dict(source_id="T-0:comment-1",thread_id="T-0",kind="comment",title="",text="Comment\n",meta={},sha="fixture")]
            for name,rows in (("articles",articles),("comments",comments)):
                (src/f"{name}.jsonl").write_text("\n".join(json.dumps(x,ensure_ascii=False) for x in rows),encoding="utf-8")
            legacy=repo/"research/next_stage/A01";legacy.mkdir(parents=True)
            a=dict(claim_id="OLD",version="first",status="superseded",title="Old",statement="Old Alpha",evidence=[])
            bb=dict(a,version="reader.2",parent_version="first",status="current",statement="Old Alpha latest")
            (legacy/"claims.jsonl").write_text("\n".join(json.dumps(x) for x in (a,bb)),encoding="utf-8")
            db=d/"a.sqlite";initial=k.init(db,repo,None)
            self.assertEqual(initial["current_claims"],1)
            with k.connect(db,True) as c:
                self.assertEqual(k.claim_detail(c,"OLD")["version"],2)
                parts=k.get_thread(c,"T-0");self.assertEqual(len(parts),2)
                self.assertTrue(k.find(c,"synthetic","author"))
                self.assertTrue(k.find(c,"Alpha","legacy"))
                for part in parts:
                    for field in ("title","text"):
                        blocks=[x for x in part["blocks"] if x["field"]==field]
                        self.assertEqual("".join(x["text"] for x in blocks),part["source"][field])
                        self.assertTrue(all(len(x["text"])<=900 for x in blocks))
                pilot=d/"pilot";k.prepare_pilot(c,1,pilot,["T-0"])
                original_plan=k.load(pilot/"input.json")
                extended=d/"pilot_extended"
                remaining=next(t["thread_id"] for t in articles if t["thread_id"] not in {x["id"] for x in original_plan["threads"]})
                k.prepare_pilot(c,2,extended,[remaining],pilot/"input.json")
                self.assertEqual(len(k.load(extended/"input.json")["threads"]),len(original_plan["threads"])+1)
                pilot=extended
                write_run(pilot,{"categories":[{"name":"Fixture category","definition":"Synthetic only"}],"semantic_records":[{"id":"pilot-open-1","kind":"unmodeled_event","text":"Pilot keeps this event open","source_blocks":["T-0#text:0001"]}],"handoff":{"research":"pilot","review":"test","next":"continue"}},True)
                (pilot/"experience.md").write_text("Synthetic pilot experience",encoding="utf-8")
                first=k.commit(c,pilot,True)
                self.assertEqual(k.round_data(c,0)["artifacts"]["experience.md"],"Synthetic pilot experience")
                self.assertEqual(k.status(c)["semantic_records"],1)
                cat=first["categories"][0]
                p1=d/"K1";self.assertEqual(k.prepare_round(c,p1)["thread"],"T-2")
                self.assertIn("research-in-progress",(p1/"research.md").read_text())
                block="T-0#text:0001"
                dec={"reports":[{"ref":"@paper","title":"Fixture paper","file":"reports/paper.md"}],"claims":[{"ref":"@claim","title":"Fixture claim","summary":"Fixture condition makes the outcome more likely","report":"@paper","categories":[cat],"quality":QUALITY}],"observations":[{"text":"Synthetic observation [src:"+block+"]","categories":[cat],"claims":["@claim"]}],"handoff":{"research":"Initial knowledge","review":"fixture correction","next":"compare next"}}
                write_run(p1,dec,report_files={"reports/paper.md":QUALITY_REPORT,"drafts/initial.md":"Synthetic research draft"})
                rec1=k.commit(c,p1);cid=rec1["aliases"]["@claim"];rid=rec1["aliases"]["@paper"]
                self.assertEqual(k.commit(c,p1),rec1)
                self.assertEqual(k.round_data(c,1)["artifacts"]["drafts/initial.md"],"Synthetic research draft")
                self.assertEqual(k.observation_detail(c,1)["claims"],[cid])
                p2=d/"K2";self.assertEqual(k.prepare_round(c,p2)["thread"],"T-4")
                current_claims=k.load(p2/"input/current_claims.json")
                self.assertEqual(current_claims["count"],2)
                self.assertEqual({x["id"] for x in current_claims["claims"]},{cid,"OLD"})
                self.assertEqual(len(k.load(p2/"input/report_manifest.json")["current"]),2)
                previous=k.load(p2/"input/previous.json")
                self.assertNotIn("handoff",previous)
                self.assertEqual(previous["changes"]["claims"],[cid+"@1"])
                self.assertFalse((p2/"input/previous").exists())
                self.assertEqual(k.round_data(c,1)["artifacts"]["research.md"],(p1/"research.md").read_text())
                self.assertEqual(k.round_data(c,1)["artifacts"]["review.md"],(p1/"review.md").read_text())
                self.assertEqual(k.find(c,"","claim",cat)[0]["id"],cid)
                nested=(p2/"packets/research/research.md")
                nested.parent.mkdir(parents=True)
                nested.write_text("wrong output location",encoding="utf-8")
                write_run(p2,{"handoff":"nested output must fail"})
                with self.assertRaisesRegex(Exception,"not packets"):
                    k.commit(c,p2)
                nested.unlink()
                bad={"observations":[{"text":"bad [src:no-such-block]","categories":[cat]}],"handoff":"bad"}
                write_run(p2,bad)
                with self.assertRaises(Exception):k.commit(c,p2)
                self.assertEqual(k.latest(c),1)
                revised=QUALITY_REPORT.replace("[src:T-0#text:0001] [src:T-0:comment-1#text:0001]","Revised fixture [report:"+rid+"@1] [src:T-1#text:0001]")
                dec2={"categories":[{"ref":"@new","name":"Another fixture category","definition":"New synthetic kind"}],"reports":[{"ref":rid,"body":revised}],"claims":[{"ref":cid,"summary":"Fixture condition makes the outcome more likely","report":rid,"quality":QUALITY}],"observations":[{"text":"Added fixture observation [src:T-1#text:0001]","categories":["@new"],"claims":[cid,"OLD"]}],"semantic_records":[{"id":"event-unknown-1","kind":"unmodeled_condition","text":"A new condition remains open until another case is found","source_blocks":["T-1#text:0001"],"status":"open"}],"handoff":{"research":"same ID revised","review":"second fixture","next":"synthesize"}}
                write_run(p2,dec2);rec2=k.commit(c,p2)
                self.assertEqual(k.claim_detail(c,cid)["version"],2)
                self.assertEqual(k.claim_detail(c,cid)["report_version"],2)
                self.assertEqual(k.claim_detail(c,cid+"@1")["report_version"],1)
                self.assertEqual(k.observation_detail(c,2)["evidence"],["T-1#text:0001"])
                self.assertEqual(k.status(c)["semantic_records"],2)
                self.assertEqual(k.find(c,"unmodeled","semantic")[0]["record_id"],"event-unknown-1")
                self.assertEqual(k.claim_detail(c,cid)["summary"],"Fixture condition makes the outcome more likely")
                self.assertEqual(k.report_detail(c,rid)["version"],2)
                newcat=rec2["aliases"]["@new"]
                self.assertEqual({x["id"] for x in k.find(c,"","claim",newcat)},{cid,"OLD"})
                self.assertEqual(len(k.find(c,"","observation",newcat)),1)
                p3=d/"K3";k.prepare_round(c,p3,question="Synthetic comparison",reports=[rid+"@2","LEG-OLD@2"])
                syn_body=QUALITY_REPORT.replace("[src:T-0#text:0001] [src:T-0:comment-1#text:0001]","Synthesis [report:"+rid+"@2] [report:LEG-OLD@2]")
                write_run(p3,{"reports":[{"ref":"@syn","title":"Synthetic synthesis","body":syn_body}],"claims":[{"ref":"@newclaim","summary":"Fixture condition makes the outcome more likely","report":"@syn","categories":[cat],"quality":QUALITY}],"relations":[{"from":"@newclaim","to":cid,"type":"extends","note":"synthetic"}],"handoff":"Synthetic completed"})
                rec3=k.commit(c,p3);syn=rec3["aliases"]["@syn"]
                trace=k.trace(c,syn)
                self.assertEqual({x["block"] for x in trace["original_blocks"]},{block,"T-0:comment-1#text:0001","T-1#text:0001"})
                self.assertEqual(k.status(c)["completed_articles"],2)
                p4=d/"K4";self.assertEqual(k.prepare_round(c,p4)["thread"],"T-5")
                self.assertEqual(k.load(p4/"input/last_article.json")["seq"],2)
                self.assertEqual(k.load(p4/"input/previous.json")["seq"],3)
                out=d/"export";k.export(c,out)
                self.assertIn("Fixture condition makes the outcome more likely",(out/"CLAIMS.md").read_text())
                self.assertTrue((out/"rounds/K000003.json").is_file())
                self.assertGreater(len(list((out/"sources").glob("*.md"))),0)
                for report in (out/"reports").glob("*.md"):
                    import re
                    for link in re.findall(r"\]\(([^)#]+\.md)(?:#[^)]*)?\)",report.read_text()):
                        self.assertTrue((report.parent/link).is_file(),link)
                self.assertEqual(c.execute("PRAGMA integrity_check").fetchone()[0],"ok")
if __name__=="__main__":unittest.main(verbosity=2)
