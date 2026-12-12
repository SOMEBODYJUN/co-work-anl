"""Summarize recorded work without fabricating tokens, prices or matched budgets.

Intervals are merged within an actor and arm; overlapped batch intervals are not
counted once per article. Wall intervals include waiting/thinking/other work.
Character counts are reproducible artifact sizes, not model token usage.
"""
import datetime as dt
import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
ARMS = ('primary', 'independent', 'm0', 'm1', 'm2')

def iso(value):
    try:
        return dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
    except (TypeError, ValueError, AttributeError):
        return None

def merge_seconds(intervals):
    ordered = sorted(intervals)
    merged = []
    for start, end in ordered:
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(end, merged[-1][1]))
        else:
            merged.append((start, end))
    return sum((b-a).total_seconds() for a, b in merged), len(merged)

def actor(reader):
    if isinstance(reader, str):
        return reader
    return str(reader.get('agent') or reader.get('task') or reader.get('name') or reader)

def main():
    manifest = json.loads((BASE/'protocol/materials.json').read_text())
    ids = [r['source_id'] for r in manifest['materials'] if r['phase']=='dev1']
    rows=[]
    for sid in ids:
        for arm in ARMS:
            f = BASE/'outputs'/arm/(sid+('.first' if arm in ARMS[:2] else '')+'.json')
            if not f.exists():
                continue
            raw=f.read_bytes(); d=json.loads(raw); c=d.get('cost', {})
            start = next((iso(c.get(k)) for k in ('started_utc','start_utc','read_started_utc') if iso(c.get(k))), None)
            end = next((iso(c.get(k)) for k in ('completed_utc','record_utc','recorded_utc') if iso(c.get(k))), None)
            rows.append(dict(source_id=sid, arm=arm, actor=actor(d.get('reader',{})),
                path=str(f.relative_to(BASE)), sha256=hashlib.sha256(raw).hexdigest(),
                artifact_chars=len(raw.decode()), reported_cost=c,
                observed_interval=[start.isoformat(),end.isoformat()] if start and end and end>=start else None))
    complete=[sid for sid in ids if all(any(r['source_id']==sid and r['arm']==a for r in rows) for a in ARMS)]
    summaries={}
    for name, selected in [('all_dev1',ids),('complete_five_outputs',complete)]:
        summaries[name]={}
        for arm in ARMS:
            sub=[r for r in rows if r['arm']==arm and r['source_id'] in selected]
            by_actor={}
            for r in sub:
                if r['observed_interval']:
                    by_actor.setdefault(r['actor'], []).append(tuple(map(iso,r['observed_interval'])))
            union={a:dict(zip(('wall_seconds','disjoint_intervals'),merge_seconds(v))) for a,v in by_actor.items()}
            summaries[name][arm]=dict(files=len(sub), artifact_chars=sum(r['artifact_chars'] for r in sub),
                interval_files=sum(bool(r['observed_interval']) for r in sub), per_actor_observed_union=union,
                actor_wall_seconds_sum=sum(v['wall_seconds'] for v in union.values()))
    result=dict(scope='Recorded article-level intervals and artifact sizes only. Not net model execution time, not a budget-matched causal comparison. Common background, indexing, publication, evaluator time and unlogged overhead excluded. Do not sum arm intervals as parallel elapsed time.',
        tokens=None, price=None, complete_source_ids=complete,
        missing_m0_source_ids=[sid for sid in ids if not any(r['source_id']==sid and r['arm']=='m0' for r in rows)],
        matched_budget_extra_m0='not executed; mechanism attribution remains unresolved',summaries=summaries,records=rows)
    target=BASE/'analysis/dev1_observed_costs.json'
    target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ('scope','complete_source_ids','missing_m0_source_ids','summaries')},ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
