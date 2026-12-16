"""Use the frozen A index and B family rules. Write only to an unoccupied scratch path."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import argparse, csv, json, re, sqlite3, subprocess, sys, time

D = Path(__file__).resolve().parent
R = D.parents[3]
B = D.parents[1]/'B03'
T = R/'research/A/20261212_language_study/tools'
Q = R/'research/B/20261213_quant_study'
J = R/'research/B/20261214_restarted/joint_structure'
O = D.parent/'tool_replay'
sys.path[:0] = [str(T), str(Q/'portfolios/v2')]
import corpus, readlists

# Same candidate universe for both routes. Include spoken expressions and short variants.
BASE = ['面试 问 项目', '面试 问 论文', '面试 课题 问', '面试 科研 问', '复试 项目 问',
        '面试 问 建模', '夏令营 问 大创', '面试 问 研究内容', '面试 问 竞赛', '私面 问 项目',
        '面试 问 实习', '面试 问 毕设', '复试 问 论文', '导师 问 科研', '面试 问 比赛',
        '面试 项目 拷打', '面试 论文 拷打', '面试 问 文章', '面试 问 实验', '面试 问 代码']
WORK = re.compile(r'实习|科研|课题|项目|论文|毕设|大创|数学建模|建模|数模|比赛|竞赛|文章|实验|代码|课设|专利|复现|毕业设计')
ASK = re.compile(r'问了|提问|问我|问的|问到|被问|追问|问起|问[完过下啥题：:道]|拷打|介绍一下|讲一下|[?？]')
REF = re.compile(r'(?:第[一二三123]|同一|这|那|上[一次]|前[一面]|自己|本人|我的|唯[一有])(?:个|篇|份|项|的|做的|做过的)?(?:小)?(?:作品|工作|论文|文章|科研|课题|项目|数模|建模|比赛|实验|大创|实习)|又问|也问了|都问了|再次问|还是问')
GATE = re.compile(r'夏令营|预推|优营|入营|院面|所面|组面|导师面|私面|面试|初面|二面|复试|一面|[0-9]{1,2}月[0-9]{1,2}日')
SIGNAL = re.compile(r'保研|直博|推免|预推|夏令营|入营|九推|优营|优秀营员|复试')
# Ignore common interview phrases. Keys are candidate hints, never labels.
TERM = re.compile(r'[A-Za-z][A-Za-z0-9+_-]{1,18}|(?=([一-龥]{3}))')
NO = re.compile(r'项目|论文|比赛|研究|课题|问|面试|自我|介绍|考核|老师|大创|学|有|了|我|的|是|这|那|来|很|和|时|然后|最后|个人|个|到|笔试|英语|就是|简历|报名|专业|经历|科学|学院|实习|科研|入营|推免|保研|夏令|令营|优营|开始|没有|复习|硕士|可以|需要|怎么|自己|我们|复试|一个|哪|什么|如何|学院|导师|负责|情况|通过|内容|细节|主要|或者|比较|方向|计算机|大家|当时|数学|建模|工作|ppt|offer|rank|http|pdf|www|com|985|211|gpa|bg|bar|wl|cv|cs|ai|rk|ok|qwq|orz', re.I)

def write(p, obj):
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1)+'\n')

def lines(p, seq):
    p.write_text(''.join(json.dumps(v, ensure_ascii=False, separators=(',',':'))+'\n' for v in seq))

def snapshot(db_file):
    docs, ids, sha = readlists.inputs(R)
    def track(p):
        sha[str(p.relative_to(R))] = readlists.checksum(p)
        return p
    for p in (D/'BUDGET.md', Path(__file__).resolve(), Path(corpus.__file__), Path(readlists.__file__)):
        track(p)
    def rows(p):
        with track(p).open(encoding='utf-8-sig', newline='') as f:
            if p.suffix == '.jsonl':
                return list(map(json.loads, f))
            return list(csv.DictReader(f, delimiter='|' if p.suffix == '.psv' else ','))
    def fam(s):
        return ids[s]['family']
    seeds = json.loads(track(B.parent/'A00/seed_manifest.json').read_text())['seeds']
    hidden = {s for r in seeds for s in r['family_members']}
    used = {fam(r['source_id']) for p in [B/'gate_joint/development/observations.psv',
             B/'gate_joint/heldout/reviews.psv', B/'paired_followup/observations.psv',
             B.parent/'G00_B/gate_joint_trial/observations.psv'] for r in rows(p)}
    used.update(fam(r['sid']) for p in (B, B/'followup', B/'verification', B/'validation_followup')
                for r in rows(p/'prior.psv'))
    prev = {fam(r['thread_id']) for r in rows(O/'relation_decisions.jsonl')}
    with sqlite3.connect((R/'data/current/current_fusion.sqlite').as_uri()+'?mode=ro&immutable=1',uri=True) as c:
        quality = {fam(s) for s, in c.execute('select doc_id from source_quality where exclude_from_strict_view=1')}
    masks = {'blind_and_first':{fam(s) for s in hidden}, 'B03_G00':used, 'A02_read':prev, 'quality':quality}
    blocked = set.union(*masks.values())
    raw = list(corpus.documents())
    active = [r for r in raw if fam(r['source_id']) not in blocked]
    assert not any(d['thread_id'] in hidden for d in active)
    db_file.touch(mode=0o600,exist_ok=False)
    with sqlite3.connect(db_file) as db:
        corpus.initialize(db)
        corpus.append(db, active)
        db.execute("INSERT INTO words(words,rank) VALUES('integrity-check',1)")
        inv = corpus.inventory(db)
    joint = rows(J/'locked/sources.csv')
    tags = {'joint_index':{r['family'] for r in joint},
            'joint_frame_or_blocked':{r['family'] for r in joint if r['frame'] or r['blocked_family']=='1'},
            'old_final_candidates':{r['family'] for p in ('locked','follow_locked')
                                    for r in rows(Q/'final_joint'/p/'candidates.csv')},
            'old_measured':{r['family'] for p in (J, Q/'final_joint') for r in rows(p/'results/matrix.csv')},
            'prior_B_snippet':{fam(r['sid']) for p in (B/'verification/seen.csv',B/'validation_followup/shown.jsonl') for r in rows(p)},
            'prior_A_preview':{fam(r['source_id']) for p in sorted((O/'search_runs').glob('*_ranges.jsonl')) for r in rows(p)}}
    frame = {r['source_id']:r for r in rows(B/'gate_joint/heldout/locked/frame.csv')}
    by = defaultdict(int)
    for d in active:
        by[d['thread_id']] += len(d['title'])+len(d['text'])
    info = {sid:dict(family=fam(sid),chars=n,family_in_prior=ids[sid]['family_in_prior'],
                     tags=[k for k,v in tags.items() if fam(sid) in v],
                     old_frame=frame.get(sid,{}).get('exclude') or frame.get(sid,{}).get('stratum','not_listed'))
            for sid,n in by.items()}
    return dict(inputs=sha,excluded_family_counts_nonexclusive={k:len(v) for k,v in masks.items()},
                excluded_families=len(blocked),inventory=inv,sqlite=sqlite3.sqlite_version,
                index_sha=readlists.checksum(db_file)),info,{s:docs[s]['text'] for s in by}

def call(db, cmd):
    argv = ['python3','-B',str((T/'corpus.py').relative_to(R)),'--db',str(db),*cmd,'--mask','none']
    t = time.perf_counter()
    output = subprocess.check_output(argv,cwd=R).decode()
    parsed = json.loads(output)
    seconds = parsed.pop('seconds')
    return parsed, dict(argv=argv,output_chars=len(output),seconds=seconds,wall_s=round(time.perf_counter()-t,6))

def query(db, q, label, seed=False):
    cmd = ['--seed',q] if seed else [*q.split(),'--kind','article']
    data, cost = call(db, ['search',*cmd,'--distinct-threads','--limit','2234','--origin','guided','--parent',label])
    hits = data.pop('hits')
    assert len(hits)==data['total_threads']
    ranks = [[rank,h['source_id'],[[x['field'],x['start'],x['end'],x['match']] for x in h['evidence']]]
             for rank,h in enumerate(hits,1)]
    return dict(id=label,**data,ranks=ranks),dict(id=label,**cost)

def tokens(t):
    for m in TERM.finditer(t):
        key = m[1] or m[0].lower()
        if not NO.search(key):
            yield m.start(),key

def directed(s,df):
    asks = [m.start() for m in ASK.finditer(s)]
    gates = [m.start() for m in GATE.finditer(s)]
    works = [m.start() for m in WORK.finditer(s)]
    refs = [m.start() for m in REF.finditer(s)]
    keys = defaultdict(list)
    def near(x,seq,k):
        return any(abs(x-p)<=k for p in seq)
    for x,key in tokens(s):
        if df[key]<=8 and near(x,asks,80):
            keys[key].append(x)
    pairs = [(a,b,k) for k,loc in keys.items() for a,b in combinations(loc,2) if b-a>=160 and
             any(a<g<b for g in gates) and (near(a,works,125) or near(b,works,125))]
    def spread(xs):
        keep=[]
        for x in xs:
            if not keep or x-keep[-1]>=160:
                keep.append(x)
        return keep
    ws = spread([w for w in works if near(w,asks,55)])
    rs = spread([r for r in refs if near(r,asks,55)])
    gs = spread(gates)
    # cap repeated descriptions in long narratives, use rank only to allocate reading
    score = (12*min(2,len(spread(sorted({a for a,b,k in pairs}))))+
             4*min(2,len(rs))+3*min(4,len(ws))+min(3,len(gs))) if SIGNAL.search(s) else 0
    return dict(score=score,keys=pairs,ref=rs,work=ws,gate_count=len(gs))

def choose(ranked):
    n, chosen, seen, skipped = 0, [], set(), []
    for r in ranked:
        if len(chosen)==3:
            break
        if n+r['chars']>24000 or r['family'] in seen:
            skipped.append([r['sid'],'same_family' if r['family'] in seen else 'chars'])
            continue
        n+=r['chars']
        chosen.append(r['sid'])
        seen.add(r['family'])
    return dict(full=chosen,chars=n,skipped=skipped)

def search(out):
    t=time.perf_counter()
    out.mkdir(parents=True,exist_ok=False)
    db=out/'a.sqlite'
    meta,info,texts=snapshot(db)
    meta['index_wall_s']=round(time.perf_counter()-t,6)
    ranks,logs,raw=[],[],defaultdict(dict)
    for i,q in enumerate(BASE,1):
        data,cost=query(db,q,'Q%02d'%i)
        logs.append(cost)
        ranks.append(data)
        for rank,sid,_ in data['ranks']:
            raw[sid][i]=rank
    lines(out/'ranks.jsonl',ranks)
    t2=time.perf_counter()
    df=Counter()
    for s in texts.values():
        df.update(set(k for a,k in tokens(s)))
    rows=[dict(sid=s,**info[s],rrf=sum(1/(60+n) for n in hits.values()),**directed(texts[s],df))
          for s,hits in raw.items()]
    rows.sort(key=lambda x:(-x['rrf'],x['sid']))
    for n,r in enumerate(rows,1):
        r['ordinary']=n
    chosen={'ordinary':choose(rows)}
    rows.sort(key=lambda x:(-x['score'],x['ordinary']))
    for n,r in enumerate(rows,1):
        r['targeted']=n
    chosen['targeted']=choose(rows)
    lines(out/'queue.jsonl',rows)
    write(out/'selected.json',chosen)
    write(out/'inputs.json',meta)
    write(out/'calls.json',dict(driver=sys.argv,python=sys.version,queries=logs,
          rerank_wall_s=round(time.perf_counter()-t2,6),total_wall_s=round(time.perf_counter()-t,6)))
    print(len(rows),meta['inventory'],chosen)

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('out',type=Path)
    arg=cli.parse_args()
    search(arg.out)
