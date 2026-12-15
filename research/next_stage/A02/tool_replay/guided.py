"""A02 → B03, guided retrieval only. No labels or selected positives supplied."""
import argparse
import csv
import hashlib
import json
import re
import sqlite3
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

R = Path(__file__).resolve().parents[4]
A = R/'research/A/20261212_language_study/tools'
B = R/'research/next_stage/B03'
QUERIES = [
    '问了 项目 为什么 面试', '我的论文 面试', '问我 论文 贡献', '问了 数模 比赛 面试',
    '一作 问我 面试', '问了 大创 面试', '问了 课题 面试', '第一个项目 面试',
    '项目 细节 面试 追问', '研究内容 问 面试', '论文 创新点 面试', '介绍一下 项目 面试',
    '问了 竞赛 项目 面试', '我的项目 面试', '问了 科研 复试 夏令营',
]
PROTECTED = ['ZH-40770816AF','XH-0E02B185D3','ZH-EBB5A174A3','ZH-CA6FCA5FF2']
WINDOW = 8
ORIGIN = 'guided_A02_B03'
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def run(db, ref, out):
    t0 = time.perf_counter()
    out.mkdir(parents=True,exist_ok=False)
    sys.path.insert(0, str(ref/'research/B/20261213_quant_study/portfolios/v2'))
    import readlists
    docs, ids, hashes = readlists.inputs(ref)
    hashes[str(Path(readlists.__file__).relative_to(ref))] = digest(Path(readlists.__file__))
    hashes[str((A/'corpus.py').relative_to(R))] = digest(A/'corpus.py')
    hashes[str(Path(__file__).resolve().relative_to(R))] = digest(Path(__file__))
    def rows(p):
        hashes[str(p.relative_to(R))] = digest(p)
        with p.open(encoding='utf-8-sig', newline='') as stream:
            return list(csv.DictReader(stream, delimiter='|' if p.suffix=='.psv' else ','))
    def family(sid):
        return ids[sid]['family']
    strata = {r['source_id']:r for r in rows(B/'gate_joint/heldout/locked/frame.csv')}
    assert all(r['family']==family(s) for s,r in strata.items())
    protected = {family(s) for s in PROTECTED}
    # Reject whole families, including unscored boundary cases, before any display.
    used = {family(r['source_id']) for p in [
        B/'gate_joint/development/observations.psv',B/'gate_joint/heldout/reviews.psv',
        B/'paired_followup/observations.psv',B.parent/'G00_B/gate_joint_trial/observations.psv'
    ] for r in rows(p)}
    used |= {family(r['sid']) for p in [B/'prior.psv',B/'followup/prior.psv',
              B/'verification/prior.psv',B/'validation_followup/prior.psv'] for r in rows(p)}
    with sqlite3.connect((ref/'data/current/current_fusion.sqlite').resolve().as_uri()+'?mode=ro&immutable=1',uri=True) as c:
        ai = {family(s) for s, in c.execute('select doc_id from source_quality where exclude_from_strict_view=1')}
    with sqlite3.connect(db.resolve().as_uri()+'?mode=ro',uri=True) as c:
        active = set(s for s, in c.execute("select source_id from docs where kind='article'"))
        cache_count = dict(c.execute('select kind,count(*) from docs group by kind'))
        assert set(PROTECTED) <= active
        assert cache_count == {'article':2230,'comment':6242}
    def veto(sid):
        fam = family(sid)
        return ('A00' if fam in protected else 'B03_or_G00' if fam in used else
                'quality' if fam in ai else '')
    cmds, records, pool = [], [], {}
    for i,q in enumerate(QUERIES,1):
        argv = ['python3','-B',str((A/'corpus.py').relative_to(R)),'--db',str(db),
                'search',*q.split(),'--mask','none','--distinct-threads','--kind','article',
                '--limit','2234','--origin',ORIGIN]
        raw = subprocess.check_output(argv,cwd=R)
        data = json.loads(raw)
        hits = data.pop('hits')
        assert data['total_threads']==len(hits)
        skipped = Counter(veto(x['thread_id']) for x in hits)
        allowed = []
        for rank,h in enumerate(hits,1):
            sid = h['thread_id']
            if veto(sid):
                continue
            assert sid in active and h['sha']==docs[sid]['sha']
            a = dict(rank=rank,eligible_rank=len(allowed)+1,source_id=sid,thread_id=sid,sha=h['sha'],
                     evidence=[[v['field'],v['start'],v['end'],v['match']] for v in h['evidence']])
            allowed.append(a)
            pool.setdefault(sid,[]).append(i)
            if len(allowed) == WINDOW:
                break
        cmds.append(dict(id=i,argv=argv,output_chars=len(raw.decode()),**data))
        records.append(dict(id=i,query=q,engine=data['engine'],total_threads=len(hits),
                            eligible=skipped.pop('',0),excluded=skipped,window=WINDOW,hits=allowed))
    shortlist = []
    # Use proximity only to select passages for inspection, never to classify evidence.
    for sid, hit_queries in pool.items():
        d = docs[sid]
        assert not veto(sid)
        s = d['text']
        keys = list(re.finditer('项目|论文|课题|大创|数模|建模|竞赛|毕设|科研|创新点|比赛|实验|我的研究',s))
        question = list(re.finditer('问了|问的|问到|问我|追问|拷打|提问|问[啥过起]|介绍一下|介绍了|[？?]',s))
        close = [k.start() for k in keys if any(abs(k.start()-v.start())<=45 for v in question)]
        separated = []
        for at in close:
            if not separated or at-separated[-1] >= 140:
                separated.append(at)
        st = strata.get(sid,{})
        shortlist.append(dict(source_id=sid,family=family(sid),queries=hit_queries,
            title=d['title'],length=len(s),works_near_questions=separated,
            old_B_frame=st.get('exclude') or st.get('stratum','outside_frame'),
            family_in_prior=ids[sid]['family_in_prior']))
    shortlist.sort(key=lambda r: (-len(r['works_near_questions']),-len(r['queries']),r['source_id']))
    for name,x in [('guided_queries',records),('candidate_order',shortlist)]:
        (out/(name+'.jsonl')).write_text(''.join(json.dumps(v,ensure_ascii=False)+'\n' for v in x))
    meta=dict(argv=sys.argv,origin=ORIGIN,sha256=hashes,cache_sha=digest(db),cache_count=cache_count,
              A00_families=len(protected),A00_excluded_on_cache=sum(family(s) in protected for s in active),
              B03_families=len(used),wall_seconds=time.perf_counter()-t0,commands=cmds)
    (out/'guided_meta.json').write_text(json.dumps(meta,ensure_ascii=False,indent=1)+'\n')
    print(len(shortlist),meta['A00_excluded_on_cache'],meta['B03_families'])
    for r in shortlist[:26]:
        print(r['source_id'],r['length'],len(r['works_near_questions']),len(r['queries']),r['old_B_frame'],r['title'])

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('db',type=Path)
    ap.add_argument('out',type=Path)
    ap.add_argument('--ref',type=Path,default=R)
    args=ap.parse_args()
    run(args.db,args.ref.resolve(),args.out)
