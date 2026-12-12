"""Reuse v3 masked commands and split. All writes are to this new version only."""
import json, pathlib, sys, sqlite3
L = pathlib.Path(__file__).resolve().parent
R = L.parents[1]
O = R/'outputs'/L.name
sys.path.insert(0,str(L.parent/'autonomous_connections_v3'))
import arrival as v3
from arrival import sha, stamp, write, new
v3.L = L
v3.O = O

def batch(label, *threads):
    v3.DELTA = v3.ALL
    v3.read('full',label,*threads)

def store(label, rows, **extra):
    log=L/('full_read_'+label+'.json')
    read={d['thread_id']:d for d in json.loads(log.read_text())}
    assert set(read)=={r[0] for r in rows}
    out=[]
    with sqlite3.connect(v3.ALL.as_uri()+'?mode=ro',uri=True) as db:
        for tid,source,relation,interpretation,change,quotes in rows:
            assert read[tid]['meta']['command'].endswith('--mask future')
            spans=[]
            for q in quotes:
                sid,s=(tid,q) if isinstance(q,str) else (tid+':comment-'+str(q[0]).zfill(4),q[1])
                assert sid in read[tid]['documents']
                h,t=db.execute('SELECT sha,text FROM docs WHERE source_id=?',(sid,)).fetchone()
                pos=t.index(s)
                assert t.count(s)==1, (sid,s)
                spans.append(dict(source_id=sid,sha=h,field='text',start=pos,end=pos+len(s),quote=s))
            out.append(dict(thread=tid,source=source,new_in_v3=new(tid),relation=relation,
                            interpretation=interpretation,change=change,evidence=spans))
    target=O/(label+'.json')
    payload=dict(reader='/root/connections_follow_v5',locked_utc=stamp(),read_log=str(log.relative_to(R)),
                 read_log_sha256=sha(log),judgments=out,**extra)
    if target.exists():
        old=json.loads(target.read_text())
        payload['locked_utc']=old['locked_utc']
        assert old==payload
    else:
        write(target,payload)
    print(target.name,sha(target))

if __name__=='__main__':
    op,*args=sys.argv[1:]
    if op=='read':batch(*args)
