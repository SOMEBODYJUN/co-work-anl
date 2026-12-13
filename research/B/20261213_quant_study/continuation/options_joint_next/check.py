"""Read-only alternate arithmetic and source-locator checks. Argument is a run.py output folder."""
import argparse
import csv
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]


def check(out):
    def rows(name):
        with (out/(name+'.csv')).open(encoding='utf8',newline='') as f:
            return list(csv.DictReader(f))

    meta=json.loads((out/'run.json').read_text())
    for base,key in [(ROOT,'sha256'),(out,'output_sha256')]:
        for name,fp in meta[key].items():
            assert hashlib.sha256((base/name).read_bytes()).hexdigest()==fp,name
    docs={}
    for f in ['articles.jsonl','comments.jsonl']:
        with (ROOT/'data/sources'/f).open(encoding='utf8') as stream:
            for line in stream:
                d=json.loads(line)
                docs[d['source_id']]=d
    for r in rows('spans'):
        d=docs[r['source_id']]
        assert d['sha']==r['source_sha']
        assert d[r['field']][int(r['start']):int(r['end'])]==r['quote']
    main=[r for r in rows('actions') if r['panel']=='main']
    assert len(main)==14
    for k in rows('joint'):
        if k['scope']!='main' or k['dropped']:
            continue
        go=[r for r in main if r['observed']=='continue']
        excluded={'ignore_pledges':set(),'honour_explicit':{'U25'},
                  'also_signed':{'U25','U26'},'also_reported':{'U25','U26','P17'}}[k['scenario']]
        totals={name:[F(0),F(0)] for name in ('positive','overlap','formal_pair','unblocked_overlap',
                                              'positive_without_overlap','overlap_without_formal',
                                              'overlap_blocked','dual_and_unblocked')}
        for r in go:
            w=1 if k['weight']=='action' else F(1,6*sum(m['family']==r['family'] for m in go))
            strength=[r[z] for z in ('positive','overlap','formal_pair')]
            if k['mode']=='direct':
                strength=[u if not u.islower() else '?' for u in strength]
            # Marginals from interval closure of the reached stage 0..3, without state enumeration.
            lo=max([0]+[i+1 for i,u in enumerate(strength) if u.upper()=='Y'])
            hi=min([3]+[i for i,u in enumerate(strength) if u.upper()=='N'])
            assert lo<=hi
            free=r['pledge'] not in excluded
            for name,(a,b) in {
                'positive':(1,3),'overlap':(2,3),'formal_pair':(3,3),
                'unblocked_overlap':(2,3) if free else (4,4),
                'positive_without_overlap':(1,1),'overlap_without_formal':(2,2),
                'overlap_blocked':(4,4) if free else (2,3),
                'dual_and_unblocked':(3,3) if free else (4,4)}.items():
                totals[name][0]+=w*int(a<=lo<=hi<=b)
                totals[name][1]+=w*int(lo<=b and hi>=a)
        for name,val in totals.items():
            assert val==[F(k[name+'_lo']),F(k[name+'_hi'])],(k,name,val)
    blocks=rows('blocks')
    assert [sum(int(r['unavoidable']) for r in blocks if r['scope']==name)
            for name in ('new','new_exam_only','new_direct')]==[3,2,2]
    concordance={r['rule']:int(r['agree']) for r in rows('comparison')
                 if r['scope']=='main' and r['mode']=='context' and not r['omitted'] and r['weight']=='action'}
    assert concordance==dict(ever=4,signal=4,ack=10,aim_direct=7,aim_context=8)
    timing={(r['key'],r['extension']):r for r in rows('sensitivity') if r['buffer']=='0'}
    assert timing['L1','0']['room']=='30'
    assert timing['L2','90']['personal_result']=='0'
    assert timing['L2','91']['personal_result']=='1'
    assert timing['D1','15']['strict_before']=='1' and timing['D1','15']['personal_result']=='-'
    assert all(r['strict_before']=='-' for r in rows('sensitivity') if r['key'] in ('E1','Z5'))
    print('OK: hashes,',len(rows('spans')),'source spans, full-panel bounds, rules and timing')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out',type=Path)
    check(parser.parse_args().out)
