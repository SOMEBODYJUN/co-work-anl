"""Recheck complete coverage, costs and evidence. Preserve rare-key spans, not arbitrary text."""
from pathlib import Path
from search import D,R,lines,write,readlists,corpus
import sys,json

def run(out):
    def load(p):
        return json.loads((out/p).read_text())
    def rows(p):
        return list(map(json.loads,(out/p).open()))
    db=corpus.open_cache(out/'a.sqlite')
    counts=load('inputs.json')
    for path,digest in counts['inputs'].items():
        assert readlists.checksum(R/path)==digest,path
    masked={s for seed in json.loads((D.parents[1]/'A00/seed_manifest.json').read_text())['seeds']
            for s in seed['family_members']}
    assert not {s for s, in db.execute('select distinct thread_id from docs')} & masked
    queue=rows('queue.jsonl')
    for r in queue:
        r['keys']=[[a,b,len(k)] for a,b,k in r['keys']]
    lines(out/'positions.jsonl',queue)
    selected=load('selected.json')
    selected['extra']=load('extra.json')
    full=rows('full_main.jsonl')+rows('full_extra.jsonl')
    seen=rows('shown.jsonl')+rows('tail.jsonl')
    codes=rows('relation_decisions.jsonl')
    shown=sum(r['shown_chars'] for r in seen)
    assert shown<=18000 and len(seen)<=48
    assert {r['source_id'] for r in codes if r['arm']=='extra'}<={r['sid'] for r in seen}
    assert {r['source_id'] for r in codes}=={r['sid'] for r in full}
    calls=load('calls.json')['queries']+load('supplement_calls.json')
    totals=[]
    for k,s in selected.items():
        picked=[r for r in codes if r['source_id'] in s['full']]
        assert len(picked)==len(set(r['family'] for r in picked))==3
        assert sum(r['chars'] for r in picked)==s['chars']<=24000
        totals.append(dict(arm=k,threads=len(picked),source_chars=s['chars'],
                           accepted_pairs=sum(r['two_gate_same_work'] for r in picked)))
    counts=dict(arms=totals,unique_threads=len(full),comments=sum(len(r['parts'])-1 for r in full),
            readings_chars=sum(r['source_chars'] for r in full),views_chars_with_headers=sum(r['view_chars'] for r in full),
            preview_chars=shown,previews=len(seen),query_calls=len(calls),thread_calls=len(full),
            query_json_chars=sum(r['output_chars'] for r in calls),
            thread_json_chars=sum(r['output_chars'] for r in full),
            evidence=sum(len(r['evidence']) for r in codes),tokens=None,fee=None)
    write(out/'counts.json',counts)
    print(counts)

if __name__=='__main__':
    run(Path(sys.argv[1]))
