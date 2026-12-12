"""Verify quotes and candidate provenance without reprinting texts."""
from arrival import L, O, DELTA, write, stamp, sha
import json, sys, sqlite3


def checked(group, rows):
    # Only material previously delivered by a future-masked thread command can be cited.
    log=L/(group+'.json')
    reads={v['thread_id']:v for v in json.loads(log.read_text())}
    assert set(reads)=={r[0] for r in rows}
    out=[]
    db=sqlite3.connect(DELTA.resolve().as_uri()+'?mode=ro',uri=True)
    for tid,search,questions,relation,account,change,quotes in rows:
        assert reads[tid]['meta']['command'].endswith('--mask future')
        file,name=search.split('/')
        x=json.loads((L/(file+'_hits.json')).read_text())[name]['result']
        assert x['mask']=='future'
        rank=[h['thread_id'] for h in x['hits']].index(tid)+1
        spans=[]
        for v in quotes:
            sid,q=(tid,v) if isinstance(v,str) else (tid+':comment-'+str(v[0]).zfill(4),v[1])
            assert sid in reads[tid]['documents']
            h,s=db.execute('SELECT sha,text FROM docs WHERE source_id=?',(sid,)).fetchone()
            start=s.index(q)
            spans.append(dict(source_id=sid,sha=h,field='text',start=start,end=start+len(q),quote=q))
        out.append(dict(thread=tid,retrieved_by=search,page_rank=rank,applies_to=questions,relation=relation,
                        account=account,change_and_limits=change,evidence=spans))
    db.close()
    return dict(read_log=str(log.relative_to(L.parents[1])),read_log_sha256=sha(log),judgments=out)


def commit(group, rows):
    p=O/(group+'.json')
    x=checked(group,rows)
    write(p,dict(reader='/root/autonomous_connections_v3',locked_utc=stamp(),**x))
    print(p.name,sha(p))


if __name__=='__main__':
    for p in sorted(O.glob('*_read_*.json')):
        a=json.loads(p.read_text())
        rows=[]
        for r in a['judgments']:
            evidence=[e['quote'] if e['source_id']==r['thread'] else
                      [int(e['source_id'].split('-')[-1]),e['quote']] for e in r['evidence']]
            rows.append([r[k] for k in ('thread','retrieved_by','applies_to','relation','account','change_and_limits')]+[evidence])
        assert {k:a[k] for k in ('read_log','read_log_sha256','judgments')}==checked(p.stem,rows)
        print('verified',p.name)
