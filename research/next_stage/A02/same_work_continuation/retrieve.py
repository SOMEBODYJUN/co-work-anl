"""Reuse A's corpus and B's family mask, preserving source order and index scope."""
from collections import defaultdict
from pathlib import Path
import json, re, sys, sqlite3, time, hashlib, tempfile
D=Path(__file__).resolve().parent
O=D.parent/'same_work_followup'
N=D.parents[1]
R=N.parents[1]
sys.path.insert(0,str(O))
from search import corpus,readlists,query,snapshot,lines,write,call
import preview

SEED='ZH-E815385590'
Q=[SEED,'基础模型 面试','现在的研究 面试','科研项目 计算所 线上面试','计算所 线下 线上','面试 机试 没去','线上面试 放弃 机试',
   '面试 论文 都问','面试 项目 都问','又问了 面试 项目','也问了 面试 论文','面试 一篇论文 追问','面试 项目 上次','面试 之前问',
   '面试 数模 问','面试 大创 问','面试 国创 问','面试 负责 细节 论文','面试 细节 项目 候补','面试 论文 失败',
   '私面 院面 问','面试 模型 追问','面试 研究意义','面试 研究的意义','面试 问 意义 项目','面试 问 创新点','面试 都是问','面试 也被问']
assert len(Q)<=28

def sha(p): return readlists.checksum(p)
def rawhash(t): return hashlib.sha256(t.encode()).hexdigest()

def build(path):
    # Prior reader's own input fingerprint and family tags. No text is presented here.
    with tempfile.TemporaryDirectory(dir=R.parent,prefix='a02-prev-') as td:
        base,index,_=snapshot(Path(td)/'base.sqlite')
    base.pop('index_sha')
    _,families,_=readlists.inputs(R)
    files=[O/'relation_decisions.jsonl',N/'G01_A/batch_reports/w01/window.json',O/'extra.json',
            D/'BUDGET.md',Path(__file__),O/'preview.py',O/'search_runs/shown.jsonl',O/'search_runs/tail.jsonl']
    base['inputs'].update({str(p.relative_to(R)):sha(p) for p in files})
    previous={row['family'] for row in map(json.loads,files[0].open())}
    w01={families[row['source_id']]['family'] for row in json.loads(files[1].read_text())['window']}
    masked=w01|previous
    active={k:v for k,v in index.items() if v['family'] not in masked}
    assert SEED in active
    assert not any(families[k]['family'] in masked for k in active)
    base['extra_masks']={'prior_followup_families':len(previous),'w01_families':len(w01),
                         'newly_removed_articles':len(index)-len(active)}
    path.touch(mode=0o600,exist_ok=False)
    with sqlite3.connect(path) as db:
        corpus.initialize(db)
        corpus.append(db,(r for r in corpus.documents() if r['thread_id'] in active))
        db.execute("INSERT INTO words(words,rank) VALUES('integrity-check',1)")
        base['active_inventory']=corpus.inventory(db)
    prev_preview={r['sid'] for p in files[-2:] for r in map(json.loads,p.open())}
    for k,row in active.items(): row['earlier_followup_preview']=k in prev_preview
    return base,active

def search(out):
    start=time.perf_counter()
    out.mkdir(exist_ok=False)
    path=out/'a.sqlite'
    base,idx=build(path)
    write(out/'inputs.json',base)
    t=time.perf_counter()
    logs=[]
    data=[]
    pool=defaultdict(dict)
    for i,q in enumerate(Q):
        label=f'Q{i+1:02d}'
        result,cost=query(path,q,label,i==0)
        data.append(result)
        logs.append(cost)
        print(label, q, result['total_threads'],result.get('author_key',''))
        for rank,s,_ in result['ranks']: pool[s][label]=rank
    lines(out/'queries.jsonl',data)
    db=corpus.open_cache(path)
    keep=[s for s,_ in json.loads((O/'extra.json').read_text())['queue'] if s in idx]
    rows=[]
    for s in sorted(set(pool)|set(keep)):
        row=db.execute("SELECT title, text, sha FROM docs WHERE source_id=?",(s,)).fetchone()
        txt=row['text']
        # Two passages separated in text: question and work, or participation and method.
        def windows(regex):
            loc=[]
            for m in re.finditer(regex,txt):
                if not loc or m.start()-loc[-1]>130: loc.append(m.start())
            return loc
        positions=windows('基础模型|现在的研究|研究的意义|研究意义|五年以后|你的研究|线上面试|线下面试|线下机试|没有过去|计算所|没去')
        work=windows(r'(?:问.{0,18}(?:大创|模型|数模|项目|论文|文章|科研|课题|专利|实验|研究|竞赛|代码|实习|比赛)|(?:大创|模型|数模|项目|论文|文章|科研|课题|专利|实验|研究|竞赛|代码|实习|比赛).{0,17}(?:问|拷打|回答)|又问了|又被问|也问了|再次问|都问了|创新点)')
        special=sorted(k for k in pool[s] if k<='Q07')
        hints=sorted(set(work+positions)) if special else work
        score=4*min(len(work),4)+2*min(4,len(pool[s]))+3*bool(preview.PERSON.search(txt))+3*bool(preview.PATH.search(txt))
        score-=8*bool(preview.GENRE.search(row['title']))+2*idx[s]['earlier_followup_preview']
        score+=5*(not idx[s]['family_in_prior'])+3*('old_measured' not in idx[s]['tags'])
        score+=8*any(k in pool[s] for k in ('Q01','Q02','Q03','Q04','Q05','Q08','Q11','Q23','Q24'))
        if s in keep: score+=100
        spans=[[max(0,n-59),min(len(txt),n+86)] for n in sorted({hints[0],hints[len(hints)//2],hints[-1]})] if hints else [[0,min(200,len(txt))]]
        rows.append(dict(sid=s,**idx[s],seed=s==SEED,sha=row['sha'],ranks=pool[s],old_queue=s in keep,priority=score,spans=spans))
    rows.sort(key=lambda r:(-r['priority'],r['sid']))
    lines(out/'queue.jsonl',rows)
    elapsed=time.perf_counter()-start
    write(out/'calls.json',dict(argv=sys.argv,python=sys.version,queries=logs,index_wall_s=round(t-start,6),wall_s=round(elapsed,6)))
    db.close()
    print('pool',len(rows),'metadata',base['extra_masks'],base['active_inventory'])

def show(out):
    rows=list(map(json.loads,(out/'queue.jsonl').open()))
    db=corpus.open_cache(out/'a.sqlite')
    pick={}
    def choose(seq,n):
        old=len(pick)
        for r in seq:
            if r['seed'] or r['family'] in pick: continue
            pick[r['family']]=r
            if len(pick)==old+n: return
    choose((r for r in rows if r['old_queue']),2)
    choose((r for r in rows if any(k in r['ranks'] for k in ('Q01','Q02','Q03','Q04','Q05','Q06','Q07'))),9)
    choose((r for r in rows if not r['family_in_prior'] and 'old_measured' not in r['tags']),13)
    choose((r for r in rows if 'old_measured' not in r['tags']),18)
    choose(rows,18)
    selected=[]; used=0
    for i,r in enumerate(pick.values()):
        d=db.execute("SELECT title,text FROM docs WHERE source_id=?",(r['sid'],)).fetchone()
        snippets=[d['title']]+[d['text'][a:b] for a,b in r['spans']]
        chars=sum(map(len,snippets))
        if used+chars>32000: continue
        used+=chars
        r.update(shown_chars=chars,n=i+1)
        selected.append(r)
        with (out/f'preview_{i//12}.txt').open('a') as f:
            print(i+1,r['sid'],r['chars'],'prior',r['family_in_prior'],','.join(r['ranks']),*snippets,sep=' / ',file=f)
    db.close()
    lines(out/'shown.jsonl',selected)
    print('preview',len(selected),used)
    assert len(selected)<=60 and used<=32000

def fetch(out,ids):
    index={r['sid']:r for r in map(json.loads,(out/'queue.jsonl').open())}
    p=out/'reads.jsonl'
    prev=list(map(json.loads,p.open())) if p.exists() else []
    for sid in ids:
        assert sid not in {r['sid'] for r in prev} and len(prev)<8
        data,cost=call(out/'a.sqlite',['thread',sid])
        parts=[]; n=0; sections=[]
        for doc in data['documents']:
            s=doc['source_id']; txt=doc['text']; title=doc['title']
            n+=len(txt)+len(title)
            spans=[]
            for a in range(0,max(len(txt),1),4500):
                b=min(len(txt),a+4500)
                spans.append([a,b])
                sections.append(f"{s} {doc['year']} {title if a==0 else ''} [{a}:{b}]\n{txt[a:b]}\n")
            parts.append(dict(source_id=s,sha=doc['sha'],text_sha256=rawhash(txt),title_chars=len(title),body_chars=len(txt),spans=spans))
        assert n==index[sid]['chars'] and sum(r['chars'] for r in prev)+n<=66000
        view=''.join(sections)
        (out/f'{sid}.txt').write_text(view)
        prev.append(dict(sid=sid,chars=n,parts=parts,view_chars=len(view),view_sha256=rawhash(view),cost=cost))
        print(sid,n,len(parts)-1)
    lines(p,prev)
    print('total',len(prev),sum(r['chars'] for r in prev))
if __name__=='__main__':
    out=Path(sys.argv[2])
    if sys.argv[1]=='search':
        search(out)
        show(out)
    elif sys.argv[1]=='read':
        fetch(out,sys.argv[3:])
    else: raise ValueError('search or read')
