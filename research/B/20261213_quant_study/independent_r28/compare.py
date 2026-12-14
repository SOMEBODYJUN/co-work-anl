"""Compare frozen ea61f6f outputs after independent estimates are locked."""
import csv
import json
from pathlib import Path
from recheck import HERE, REP, table
import sys


def check(out):
    def at(name):
        with (out/name).open(newline="",encoding="utf8") as source:
            return list(csv.DictReader(source))
    def prior(name):
        return table(REP+"results/"+name)
    def index(records,*keys):
        entries = {tuple(r[k] for k in keys): r for r in records}
        assert len(records)==len(entries)
        return entries
    def test(left,right,keys,real_keys,exact_keys=()):
        a,b=[index(t,*keys) for t in (left,right)]
        assert set(a)==set(b)
        assert all(a[i][k]==b[i][k] for i in a for k in exact_keys)
        distances={key:max(abs(float(a[i][key])-float(b[i][key])) for i in a) for key in real_keys}
        assert all(v < 1e-10 for v in distances.values())
        return dict(rows=len(a),max_abs=distances)
    report={}
    matrix = index(prior("matrix.csv"),"scope","target")
    offsets=at("locations.csv")
    assert len(offsets)==sum(bool(r[k]) for r in matrix.values()
                              for k in ("listed","heading","content","source_evidence"))
    for loc in offsets:
        m = matrix[loc["scope"],loc["target"]]
        field=loc["field"]
        assert loc["source"]==m["source_id"] and loc["snippet"]==m[field]
        assert loc["begin"]==m[field+"_start"] and loc["end"]==m[field+"_end"]
        assert loc["scope_start"]==m["scope_start"] and loc["scope_end"]==m["scope_end"]
    report["locations"]=dict(checked=len(offsets),paths=len(matrix),
            multiple=sum(int(r["document_matches"])>1 for r in offsets),
            first_hit_wrong=sum(r["begin"]!=r["first_document_match"] for r in offsets))
    def annotate(data):
        return [dict(r,model=float(r["odds"]) if float(r["odds"])<=2 else "fit") for r in data]
    left=annotate(prior("scores.csv"))
    right=annotate([r for r in at("scores.csv") if r["panel"] in {u["panel"] for u in left}])
    report["scores"]=test(left,right,["panel","dropped_family","model"],["odds","gain_low","gain_high"],
             ["scopes","families","informative_always","informative_possible","slope_low","slope_high"])
    report["margins"]=test(prior("margins.csv"),[r for r in at("states.csv") if r["panel"].startswith("new_")],
               ["panel","scope","entry","detailed","opened","common"],["gain_at_odds_two"],["family"])
    report["followup"]=test(prior("followup.csv"),[r for r in at("followup.csv") if r["panel"]=="original"],
               ["scope","target","opened_if_confirmed"],["gain_low","gain_high"])
    print(json.dumps(report,indent=2))


if __name__=="__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else HERE/"results")
