"""Separate targeted omission check. No changes to the two frozen orders."""
import json,re,sys,collections
from pathlib import Path
from search import lines,write,query,corpus,WORK,SIGNAL,REF,ASK

SUPP=['同一个项目 面试','这篇论文 问','又问 论文','也问 项目','我的论文 问','贡献 论文 问','Natrue','novel view synthesis']
SEEDS=['ZH-5D7508D69D','ZH-5BF16C9066','ZH-157494CCB5','ZH-061587DE63']
A=re.compile('问了|问到|问过|问完|问我|问的是|被问|拷打|追问|让我|面试官|老师问|请你|介绍一下|讲一下|问：|问:')
W=re.compile('论文|大创|项目|建模|数模|科研|毕业设计|毕设|课题|文章|代码|竞赛|实验|专利|复现|比赛|创新点')
TECH=re.compile(r'(?i)原理|为什么|为啥|技术|方法|验证|负责|贡献|分工|工作量|指标|模型|数据|结论|[a-z]{3,}|设计|证明|对照|怎么做|实现|创新|细节|核心|过程|意义|局限')
PATH=re.compile('候补|通过|没过|被拒|优营|拿到|放弃|拟录|拒信|淘汰|offer|被刷',re.I)
GENRE=re.compile('模板|面试常见|常见问题|面试问题总结|面试攻略|面试技巧|常见问答|真题汇总|必看|怎么准备|如何准备|面试问答|常考问题')
PERSON=re.compile('问我|我被|我也|我答|我说|我当时|我选择|我感觉|我记得|本人|我面|被问|我去|面完|我回|被拒|我当|给我|让我|我抽')

def run(out):
    db=out/'a.sqlite'
    reads={s for d in json.loads((out/'selected.json').read_text()).values() for s in d['full']}
    queue={r['sid']:r for r in map(json.loads,(out/'queue.jsonl').open())}
    old={queue[s]['family'] for s in reads}
    ranks,logs=[],[]
    pool=collections.defaultdict(list)
    for i,q in enumerate(SUPP+SEEDS,1):
        data,cost=query(db,q,'S%02d'%i,i>len(SUPP))
        ranks.append(data)
        logs.append(cost)
        for rank,sid,_ in data['ranks']:
            pool[sid].append(i)
    lines(out/'supplement.jsonl',ranks)
    write(out/'supplement_calls.json',logs)
    c=corpus.open_cache(db)
    rows=[]
    for s in sorted(set(queue)|set(pool)):
        if s in reads or queue.get(s,{}).get('family') in old:
            continue
        d=c.execute('select title,text from docs where source_id=?',(s,)).fetchone()
        t=d['text']
        a=[m.start() for m in A.finditer(t)]
        positions=[]
        for m in W.finditer(t):
            p=m.start()
            span=t[max(0,p-42):p+42]
            if a and min(abs(v-p) for v in a)<=32:
                tech=bool(TECH.search(span))
                specific=bool(REF.search(span))
                positions.append((p,m.group(),tech,specific))
        pairs=[]
        for u in positions:
            for v in positions:
                if u[0]+115>v[0]:
                    continue
                eq= u[1]==v[1]
                anch=0 if u[1] in ('项目','科研','竞赛','比赛','实验') else 1
                points=2*(u[2]+v[2])+eq*(2+anch)+u[3]+v[3]
                pairs.append((points,u[0],v[0]))
        focused=any(i in (7,8,9,10,11,12) for i in pool[s])
        if not pairs and not focused:
            continue
        if pairs:
            pts,x,y=max(pairs)
            points=[x,y]
        else:
            pts=0
            points=[p[0] for p in positions[:2]] or [next((t.find(q) for q in SUPP[6:] if q in t),50)]
        score=pts+min(3,len(positions)//2)+2*bool(SIGNAL.search(t))+2*bool(PATH.search(t))
        score+=3*bool(PERSON.search(t))+2*bool(pool[s])-6*bool(GENRE.search(d['title']))+30*focused
        spans=[[max(0,x-63),min(x+91,len(t))] for x in points]
        rows.append(dict(sid=s,score=score,spans=spans,extra_queries=pool[s]))
    rows.sort(key=lambda x:(-x['score'],x['sid']))
    chosen,seen,view,n=[],set(),[],0
    for r in rows:
        s=r['sid']
        f=queue.get(s,{}).get('family',s)
        if f in seen:
            continue
        seen.add(f)
        d=c.execute('select title,text from docs where source_id=?',(s,)).fetchone()
        snippets=[d['title']]+[d['text'][a:b] for a,b in r['spans']]
        size=sum(map(len,snippets))
        if n+size>18000 or len(chosen)>=48:
            continue
        n+=size
        r['shown_chars']=size
        chosen.append(r)
        view.append(s+' '+'\n→'.join(snippets))
    lines(out/'shown.jsonl',chosen)
    for i in range(0,len(view),12):
        (out/f'preview_{i}.txt').write_text('\n'.join(view[i:i+12])+'\n')
    print('preview',len(view),n,'of',len(rows))
    print([(r['id'],r['total_threads']) for r in ranks])

if __name__=='__main__':
    run(Path(sys.argv[1]))
