#!/usr/bin/env python3
"""Run real V5 CLI smoke/regression tests against the bundled frozen package.
All mutating commands operate on a temporary DB copy, never the bundled DB.
Standard library only.
"""
import csv,hashlib,json,os,shutil,subprocess,sys,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DB=ROOT/"state"/"knowledge.sqlite"
RT=ROOT/"runtime"
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    h=digest(DB);results=[]
    def call(name,script,args,expect=0):
        argv=[sys.executable,"-S",str(RT/script),*map(str,args)]
        r=subprocess.run(argv,cwd=ROOT,capture_output=True,text=True,encoding="utf8",timeout=60,env={**os.environ,"PYTHONIOENCODING":"utf-8"})
        if (expect==0 and r.returncode!=0) or (expect!=0 and r.returncode==0):
            raise AssertionError(f"{name} exit {r.returncode}: {r.stderr[-2000:]}")
        results.append({"test":name,"status":"pass","exit_code":r.returncode})
        return json.loads(r.stdout) if expect==0 else None
    def rows(path):
        with path.open(encoding="utf-8-sig",newline="") as f:return list(csv.DictReader(f))
    with tempfile.TemporaryDirectory(prefix="v5_handoff_cli_") as folder:
        t=Path(folder);scratch=t/"scratch.sqlite";shutil.copy2(DB,scratch)
        assert call("runner_default_status","runner.py",["status"])=={"committed":26,"pending":2208}
        missing=t/"typo.sqlite"
        call("missing_database_rejected","runner.py",["--db",missing,"status"],1)
        assert not missing.exists()
        call("next_actual_source","runner.py",["next","--source","ZH-B8404EDAE7","--out",t/"input.json"])
        inp=json.loads((t/"input.json").read_text(encoding="utf8"))
        assert inp["thread_id"]=="ZH-B8404EDAE7" and len(inp["sources"])==1 and inp["sources"][0]["text"]
        old=call("lookup_current_packet","runner.py",["lookup","ZH-B8404EDAE7"])["current"]
        assert old["revision"]==2
        q=json.dumps({"groups":[["双选","导师容量"],["培养机会","可接受","名额"],["优营","录取"]],"limit":15},ensure_ascii=False)
        hits=call("find_current_mechanisms","runner.py",["find",q])
        assert any(h["layer"]=="current" and h["payload"].get("feature")=="mechanism_hypothesis" for h in hits)
        query=json.dumps({"groups":[["哈工威"],["面试"]],"limit":4},ensure_ascii=False)
        assert call("search_raw_material","runner.py",["search",query])
        assert call("discover_title_candidates","discover.py",["title",'[["保研"],["数学"]]'])
        z=call("legacy_subject_cli","v4_view.py",["subject","R02P00040"])
        assert len(z["records"])>=118 and len(z["measurements"])>=42 and len(z["applications"])==5 and len(z["source_entities"])==2
        z=call("actor_scoped_AP_subject_cli","v4_view.py",["subject","ZH-B8404EDAE7:AP001"])
        assert z["applications"][0]["initial_screen"]=="failed" and z["applications"][0]["submission"]=="listed_as_submitted" and z["applications"][0]["assessment_available"]=="no"
        assert z["application_related_subjects"][0]["initial_screen"]=="通过，未联系老师"
        call("v4_export_fresh_directory","v4_view.py",["export",t/"analysis"])
        for f in (t/"analysis").glob("*.csv"):
            assert f.read_bytes()==(ROOT/"analysis"/f.name).read_bytes(),f"packaged CSV not reproducible: {f.name}"
        call("runner_export_fresh_directory","runner.py",["export",t/"raw_export"])
        for name in ("applications","application_related_subjects","application_event_ledger","application_projection_review"):
            left=rows(t/"raw_export"/(name+".csv"));right=rows(t/"analysis"/(name+".csv"))
            assert len(left)==len(right)
            for a,b in zip(left,right):assert all(b.get(k)==v for k,v in a.items()),f"two exporter mismatch: {name}"
        p=old["packet"];original=json.loads(json.dumps(p))
        e=p["records"][0]["evidence"][0]
        quote=e["quote"];text=inp["sources"][0]["text"] if e["field"]=="text" else inp["sources"][0]["title"]
        assert text.count(quote)==1
        e.pop("start");e.pop("end")
        (t/"ungrounded.json").write_text(json.dumps(p,ensure_ascii=False),encoding="utf8")
        call("ground_exact_quote","runner.py",["--db",scratch,"ground",t/"ungrounded.json","--out",t/"grounded.json"])
        assert json.loads((t/"grounded.json").read_text(encoding="utf8"))==original
        report=call("commit_idempotent","runner.py",["--db",scratch,"commit",t/"grounded.json","--expected-revision",old["revision"]])
        assert report["action"]=="idempotent"
        p=original;p["memo"]+="\n[scratch regression only]"
        (t/"changed.json").write_text(json.dumps(p,ensure_ascii=False),encoding="utf8")
        call("stale_revision_rejected","runner.py",["--db",scratch,"commit",t/"changed.json","--expected-revision",0],1)
        report=call("commit_revision_on_scratch","runner.py",["--db",scratch,"commit",t/"changed.json","--expected-revision",old["revision"]])
        assert report["revision"]==old["revision"]+1
        call("reindex_scratch","runner.py",["--db",scratch,"reindex"])
        assert call("lookup_scratch_updated","runner.py",["--db",scratch,"lookup","ZH-B8404EDAE7"])["current"]["revision"]==old["revision"]+1
    assert digest(DB)==h,"bundled database modified"
    print(json.dumps({"tests":results,"pass_count":len(results),"bundled_db_unchanged":True},ensure_ascii=False,indent=2))
if __name__=="__main__":main()
