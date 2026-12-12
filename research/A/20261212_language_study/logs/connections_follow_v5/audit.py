"""Read-only checks of source spans, arrival membership, page provenance and costs."""
from follow import L,O,R,sha,stamp,v3,new,write
from pathlib import Path
import json,sys,sqlite3,platform
from importlib.metadata import version
from collections import Counter

def load(p):
    return json.loads(p.read_text())

def summary():
    db=sqlite3.connect(v3.ALL.as_uri()+'?mode=ro',uri=True)
    hidden=v3.corpus.masked_threads(db,'future')
    assert len(hidden)==78
    result={}
    assert sha(O/'plan.lock.json')=='f4149ab2ce2d5a535328e3a744f9dc314e97ab72f33afd2012cbfbb2ed6fef78'
    assert sha(O/'repair.lock.json')=='81098b0be9d90b09e32a1c7cf4679f124c7052c262a5cbf06408ff9864bf044d'
    assert sha(O/'old.lock.json')=='0ec06d5a936e0dcd81def79c3addd6d400e97c58ff0f85feb568390c32d7d634'
    for name,h in load(O/'old.lock.json')['source_sha256'].items():
        assert sha(R/name)==h
    previous='autonomous_connections_v3'
    for name,h in load(O/'plan.lock.json')['old_sha256'].items():
        assert sha(O.parent/previous/name)==h
    for route in [previous,L.name]:
        legacy=route==previous
        l,o=L.parent/route,O.parent/route
        pages={}
        calls=[]
        bystage={}
        for stage in ('old','update','full'):
            p={}
            for suffix in (['','_follow'] if legacy else ['_plan','_repair']):
                rows=load(l/(stage+suffix+'_hits.json'))
                p.update(rows)
                pages[stage+suffix]=rows
                calls.extend(item['meta'] for item in rows.values())
            if stage=='full':
                assert set(p)==set(bystage['update']) and all(x['equal_update_page_and_counts'] for x in p.values())
            else:
                assert len(p)==(24 if legacy else 11)
                for x in p.values():
                    a=x['result']
                    assert a['mask']=='future' and a['limit']==6
                    for h in a['hits']:
                        assert h['thread_id'] not in hidden
                        if stage=='old':assert not new(h['thread_id'])
            bystage[stage]=p
        read={}
        quotes=Counter()
        overlap={}
        matched=[]
        v3new=[]
        categories=[]
        if legacy:categories=[(p,'old' if p.stem.startswith('old') else 'update') for p in sorted(o.glob('*_read_*.json')) if p.stem.startswith(('old','update'))]
        else:categories=[(p,p.stem.split('_')[0]) for p in sorted(o.glob('*.json')) if not p.stem.endswith('.lock') and p.stem.startswith(('challenge','prior','old_','update_'))]
        for p,stage in categories:
            x=load(p)
            log=R/x['read_log']
            assert sha(log)==x['read_log_sha256']
            delivery={r['thread_id']:r for r in load(log)}
            assert set(delivery)=={j['thread'] for j in x['judgments']}
            for j in x['judgments']:
                tid=j['thread']
                d=delivery[tid]
                assert tid not in hidden and tid not in read
                assert d['arrival']==new(tid)==(stage=='update')
                assert '--mask future' in d['meta']['command']
                docs=db.execute('SELECT source_id,sha,text FROM docs WHERE thread_id=? ORDER BY rowid',(tid,)).fetchall()
                assert [a for a,_,_ in docs]==d['documents']
                assert len(docs[0][2])==d['article_chars'] and docs[0][1]==d['article_sha']
                assert sum(len(t) for _,_,t in docs[1:])==d['comment_chars'] and len(docs)-1==d['comments']
                lookup={a:(h,t) for a,h,t in docs}
                if not legacy:
                    for sid,_,t in docs:
                        for i in range(len(t)-79):
                            block=t[i:i+80]
                            other=overlap.setdefault(block,tid)
                            if other!=tid:matched.append((other,tid))
                for e in j['evidence']:
                    h,t=lookup[e['source_id']]
                    assert e['sha']==h and e['field']=='text' and t[e['start']:e['end']]==e['quote']
                    quotes[stage]+=1
                if legacy:
                    page,q=j['retrieved_by'].split('/')
                    hit=pages[page][q]['result']['hits'][j['page_rank']-1]
                    assert hit['thread_id']==tid
                    if stage=='update':
                        v3new.append(dict(tid=tid,file=p.name,by=j['retrieved_by'],rank=j['page_rank'],channels=hit.get('channels',['thread'])))
                elif stage in ('old','update'):
                    page,rest=j['source'].split('/',1)
                    q=rest.split()[0]
                    rank=int(rest.split('#')[1].split('，')[0].split('；')[0])
                    assert pages[page][q]['result']['hits'][rank-1]['thread_id']==tid
                read[tid]=(stage,d)
        stats=dict(index_seconds=load(l/'update.json')['seconds']['total_index'],
                   equal_full_pages=len(bystage['full']),equal_full_pairs=load(l/'update.json')['pairs_equal_full'],
                   query_calls=len(calls),query_seconds=sum(x['seconds_process'] for x in calls),
                   query_stdout_chars=sum(x['stdout_chars'] for x in calls))
        if legacy:stats['arrival_read']=v3new
        else:stats['shared_80char_pairs_within_v5']=sorted(set(matched))
        stats['reads']={}
        for stage,count in quotes.items():
            rows=[d for s,d in read.values() if s==stage]
            stats['reads'][stage]=dict(threads=len(rows),quotes=count,seconds=sum(x['meta']['seconds_process'] for x in rows),
                                      stdout_chars=sum(x['meta']['stdout_chars'] for x in rows),
                                      **{k:sum(x[k] for x in rows)for k in ['article_chars','comments','comment_chars']})
        if not legacy:
            stats['pages']={}
            for stage,items in bystage.items():
                if stage=='full':continue
                chosen={tid for tid,(s,d) in read.items() if s==stage}
                visible=set()
                table={}
                for q,row in items.items():
                    r=row['result']
                    ids=[h['thread_id'] for h in r['hits']]
                    visible.update(ids)
                    hits=[dict(rank=i,sources=[s['source_id'] for s in h.get('support',[h])]) for i,h in enumerate(r['hits'],1) if h['thread_id']=='XH-B5239AE6BF']
                    table[q]=dict(total=r['total_threads'],page=len(ids),new_members=sum(new(t) for t in ids),target=hits)
                stats['pages'][stage]=dict(unique=len(visible),new=sum(new(t) for t in visible),chosen=sorted(chosen),
                    not_read_by_v5=sorted(visible-read.keys()),rows=table)
            stats['hashes']={p.name:sha(p) for p,_ in categories}
        result[route]=stats
    db.close()
    return result

if __name__=='__main__':
    content=summary()
    if '--save' in sys.argv:
        write(L/'audit.json',content)
    else:
        assert content==load(L/'audit.json')
    print(json.dumps(content,ensure_ascii=False,indent=2))
