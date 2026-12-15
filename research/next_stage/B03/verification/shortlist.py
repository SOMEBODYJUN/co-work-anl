"""Replay the shortlisting snippets. This search is enriched for likely questions."""
from pathlib import Path
import csv
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from leads import D, I, docs, family, csvdata, write


def shortlist():
    skip = {family(r['sid']) for p in [D/'prior.psv', D/'followup/prior.psv']
            for r in csv.DictReader(p.open(), delimiter='|')}
    skip.update(family(r[key]) for f,key in [('base/gates','sid'), ('base/language','source')]
                for r in csvdata(I/(f+'.csv')))
    extra = []
    for d in csvdata(D/'pool/candidates.csv'):
        s = d['sid']
        t = docs[s]['text']
        if family(s) in skip or not int(d['gate_score']):
            continue
        a = [m.start() for m in re.finditer(r'问|让我|拷打|哪|为什么|怎么|原理|如何|做了什么', t)]
        b = [m.start() for m in re.finditer(r'大创|项目|论文|比赛|美赛|科研|竞赛|实现|复现|算法', t)]
        w = [p for p in a if any(abs(q-p)<25 for q in b)]
        lines = [q.strip() for q in re.split('[；。，！？\n]', t[:min(1400,len(t)//2)])
                 if re.search('一作|二作|投稿|在投|负责|实现|复现|大创|科研经历|参与|论文|比赛|项目',q)
                 and not re.search(r'问|怎么|拷打|面试|提到|让我|老师|建议|推免|申请|要求|通知|结果|答|报考|难度|入营|名额|判断|命题|如何',q)
                 and 2<len(q)<75]
        if w and lines:
            extra.append((len(w),s,d['length'],d['blocked'],'~'.join(lines)[:110]))
    return [dict(place=i, proximity=n, sid=s, length=l, blocked=b, snippets=t)
            for i,(n,s,l,b,t) in enumerate(sorted(extra,reverse=True),1)]


if __name__ == '__main__':
    rows = shortlist()
    write(Path(sys.argv[1]), rows[:42])
    print('matched',len(rows),'exposed',len(rows[:42]))
