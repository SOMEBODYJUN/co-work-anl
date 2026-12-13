"""Verify both ID locks, then materialize observations without running policy comparisons."""
import argparse
from pathlib import Path
import json
import csv
import sys

from extend import HERE, ROOT, OPTIONS, checksum, frame, extended, write
from evaluate import locate
# The project and extension both expose a top-level frame.py. Keep the frozen imports local.
local_frame=sys.modules.pop('frame')
sys.path.insert(0,str(OPTIONS/'extension'))
try:
    from estimate import possible, calculate
finally:
    sys.modules['frame']=local_frame
    sys.path.remove(str(OPTIONS/'extension'))


def read(path):
    with path.open(encoding='utf8',newline='') as stream:
        rows=list(csv.DictReader(stream,delimiter='|' if path.suffix=='.psv' else ','))
    assert all(None not in r and all(r.values()) for r in rows)
    return rows


def check_lock(prefix, folder, rows):
    info=json.loads((folder/'frame.json').read_text())
    for k,v in info['outputs'].items(): assert checksum(folder/k)==v,k
    for k,v in info['sha256'].items(): assert checksum((ROOT if prefix=='A' else HERE)/k)==v,k
    saved=[]
    with (folder/'selected.csv').open(encoding='utf8',newline='') as stream:
        saved=list(csv.DictReader(stream))
    assert [{k:str(v) for k,v in r.items()} for r in rows]==saved
    return {f'{prefix}{n:02}':r for n,r in enumerate(rows,1)}


def measure(out):
    docs,ids,_,a,_=frame()
    b=extended()[-1]
    assert not {r['family'] for r in a} & {r['family'] for r in b}
    index=check_lock('A',HERE/'locked',a)|check_lock('B',HERE/'expansion',b)
    evidence=[]
    tables={}
    for name in ('reviews','actions','contrasts'):
        rows=read(HERE/(name+'.psv'))
        result=[]
        for r in rows:
            doc=r['doc']
            q=index[doc]
            k=q['source_id']
            ident=r.get('key',doc)
            info=dict(source_id=k,source_sha=q['source_sha'],family=q['family'],
                      frame=doc[0],tier='prior_B' if q['other_B'] else 'outside_B_list',year=docs[k]['year'])
            assert docs[k]['sha']==q['source_sha'] and ids[k]['family']==q['family']
            evidence.extend(locate(docs,info,ident,r.pop('anchors')))
            if name=='actions':
                assert r['observed'] in ('attempt','release','continue')
                assert r['scope'] in ('main','boundary')
                assert r['scope']!='main' or r['observed']!='attempt'
                for mode in ('direct','context'):
                    r[mode]=' '.join(possible(r['signal'],r['ack'],mode=='direct'))
            result.append(dict(**r,**info))
        result.sort(key=lambda r:(r['doc'],r.get('key','')))
        assert len({r.get('key',r['doc']) for r in result})==len(result)
        tables[name]=result
    assert [r['doc'] for r in tables['reviews']]==list(index)
    assert {r['doc'] for r in tables['reviews'] if r['verdict']=='index'}=={
        r['doc'] for r in tables['actions'] if r['scope']=='main'}
    actions={r['key']:r for r in tables['actions']}
    for r in tables['contrasts']:
        for key in (r['left']+' '+r['right']).split():
            if key!='-': assert actions[key]['doc']==r['doc']
    roster=[]
    for doc,q in index.items():
        for k,v in docs.items():
            if v['thread_id']==q['source_id']:
                roster.append(dict(doc=doc,source_id=k,kind=v['kind'],source_sha=v['sha'],chars=len(v['text'])))
    assert len(roster)==len(index)+sum(r['comments'] for r in index.values())
    tables.update(evidence=evidence,threads=roster)
    out.mkdir(parents=True,exist_ok=False)
    for name,rows in tables.items(): write(out/(name+'.csv'),rows)
    paths=[HERE/n for n in ['measure.py','reviews.psv','actions.psv','contrasts.psv',
                            'locked/frame.json','expansion/frame.json']]
    paths.extend([OPTIONS/'evaluate.py', OPTIONS/'extension/estimate.py', OPTIONS/'extension/frame.py'])
    record=dict(sha256={str(p.relative_to(ROOT)):checksum(p) for p in paths},
                outputs={p.name:checksum(p) for p in sorted(out.glob('*.csv'))})
    (out/'measure.json').write_text(json.dumps(record,indent=2)+'\n')
    print({k:len(v) for k,v in tables.items()})


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    measure(parser.parse_args().output)
