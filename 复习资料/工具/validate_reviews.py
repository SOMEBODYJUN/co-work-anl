#!/usr/bin/env python3
"""Check review coverage and references. This does not grade mathematical judgments."""
from pathlib import Path
import collections
import json
import sys

ROOT=Path(__file__).resolve().parents[1]


def load():
    source={r['id']:r for r in map(json.loads,(ROOT/'研究记录/题目清点.jsonl').read_text().splitlines())}
    reviews={}
    errors=[]
    for f in sorted((ROOT/'研究记录/补充任务').glob('*.jsonl')):
        for line in f.read_text().splitlines():
            r=json.loads(line)
            review=r.pop('review',None)
            r.setdefault('book',r['id'].split('-')[0])
            r.setdefault('chapter',int(r['id'].split('-')[1]))
            if r['id'] in source:errors.append('duplicate source '+r['id'])
            source[r['id']]=r
            if review:reviews[r['id']]=review
    for f in sorted((ROOT/'研究记录/批次').glob('*.jsonl')):
        for n,s in enumerate(f.read_text().splitlines(),1):
            try:r=json.loads(s)
            except Exception as e:
                errors.append(f'{f.name}:{n}: {e}');continue
            if r.get('id') in reviews:errors.append('duplicate review '+r['id'])
            reviews[r['id']]=r
    audited=set()
    for f in sorted((ROOT/'研究记录/复核').glob('*.jsonl')):
        for n,line in enumerate(f.read_text().splitlines(),1):
            try:r=json.loads(line)
            except Exception as exc:
                errors.append(f'{f.name}:{n}: {exc}');continue
            key=r.get('id')
            if key in audited:errors.append('duplicate independent review '+str(key))
            audited.add(key)
            if key not in source:errors.append('unknown independent review '+str(key))
            if r.get('verdict') not in ['confirm','revise']:errors.append('bad independent verdict '+str(key))
            if not isinstance(r.get('reason'),str) or len(r['reason'].strip())<5:errors.append('empty independent reason '+str(key))
            if r.get('verdict')=='revise' and (not r.get('replacement') or r['replacement'].get('id')!=key):
                errors.append('invalid independent replacement '+str(key))
            if r.get('verdict')=='revise' and r.get('replacement'):
                reviews[r['id']]=r['replacement']
    return source,reviews,errors


def validate():
    source,reviews,errors=load()
    statuses=collections.Counter()
    audit={}
    for f in (ROOT/'研究记录/复核').glob('*.jsonl'):
        for s in f.read_text().splitlines():
            r=json.loads(s);audit[r['id']]=r
    for key,r in reviews.items():
        if key not in source:
            errors.append('unknown ID '+key);continue
        want={p['id'] for p in source[key]['parts']}
        got={p.get('part') for p in r.get('parts',[])}
        if got!=want:errors.append(f'{key}: parts {got} != {want}')
        if len(got)!=len(r.get('parts',[])):errors.append(f'{key}: duplicate part records')
        labels=[p.get('label') for p in r.get('subparts',[])]
        if len(labels)!=len(set(labels)) or any(not x for x in labels):errors.append(f'{key}: invalid subpart labels')
        for field in ['method','solution_outline','comparison']:
            if not isinstance(r.get(field),str) or len(r[field].strip())<5:errors.append(f'{key}: empty {field}')
        effective=([dict(p,part='sub:'+p.get('label','')) for p in r['subparts']]
                   if r.get('subparts') else r.get('parts',[]))
        for p in effective:
            status=p.get('status');statuses[status]+=1
            if status not in ['keep','duplicate','isolated','uncertain']:errors.append(f'{key}: bad status {status}')
            if not p.get('reason'):errors.append(f'{key}: empty reason')
            if status=='duplicate':
                target=p.get('representative')
                if not target or '#' not in target:
                    errors.append(f'{key}#{p.get("part")}: no representative');continue
                tid,tp=target.split('#',1)
                if tid not in source:errors.append(f'{key}: nonexistent representative {target}')
                elif tid not in reviews:errors.append(f'{key}: representative not reviewed yet {target}')
                else:
                    ts={x['part']:x for x in reviews[tid].get('parts',[])}
                    ts.update({'sub:'+x['label']:x for x in reviews[tid].get('subparts',[])})
                    if tp not in ts:errors.append(f'{key}: nonexistent representative part {target}')
                    elif ts[tp]['status']!='keep':errors.append(f'{key}: representative not keep {target}')
                    elif tp=='whole' and reviews[tid].get('subparts') and any(x['status']!='keep' for x in reviews[tid]['subparts']):
                        errors.append(f'{key}: specify a retained representative subpart {target}')
                if target==key+'#'+p.get('part',''):errors.append(f'{key}: self representative')
    summary=dict(source_parents=len(source),reviewed_parents=len(reviews),
        missing_parents=sorted(set(source)-set(reviews)),independently_reviewed_parents=len(audit),
        missing_independent_reviews=sorted(set(source)-set(audit)),effective_unit_statuses=dict(statuses),errors=errors)
    return summary


def main():
    summary=validate()
    (ROOT/'研究记录/验证结果.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v if not isinstance(v,list) else {'count':len(v),'first':v[:12]} for k,v in summary.items()},ensure_ascii=False))
    return 0 if not any(summary[k] for k in ['errors','missing_parents','missing_independent_reviews']) else 1


if __name__=='__main__':sys.exit(main())
