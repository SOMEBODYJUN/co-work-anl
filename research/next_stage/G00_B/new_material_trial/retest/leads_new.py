from pathlib import Path
import sys, sqlite3, re, subprocess
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'cold_start'))
from retrieve import BASE, EXCLUDE, ROOT, docs, ids, family

def new():
    selected=list(range(1,14))+[15,16,17,18,19,20,23,24,25,28,32,33,35,39,42,44,48,53,56,57,58,59,61,65,66,70,72,73,75,77,81,82,85]
    rank=Path(__file__).resolve().parent.parent/'cold_start/rank.txt'
    shown={family(rank.read_text().splitlines()[i].split()[4]) for i in selected}
    old = subprocess.check_output(
        ['git', 'grep', '-hoE', '[A-Z]{2}-[A-F0-9]{10}', BASE, '--',
         *('research/next_stage/' + s for s in EXCLUDE), 'research/B/*.md', 'research/next_stage/B*/*.md',
         'research/next_stage/B03/validation_followup/shown.jsonl', 'research/next_stage/B03/verification/seen.csv',
         'research/next_stage/B03/decision_validation/prior_source_ids.txt'], cwd=ROOT, text=True).splitlines()
    block = {family(s) for s in set(old) if s in ids}
    with sqlite3.connect((ROOT / 'data/current/current_fusion.sqlite').as_uri()+'?mode=ro&immutable=1',uri=True) as c:
        ai={s for s, in c.execute('select doc_id from source_quality where exclude_from_strict_view=1')}
    print('shown',len(shown),'blocked',len(block))
    rows=[]
    for k,d in docs.items():
        if d['kind']!='article' or family(k) in block|shown or k in ai: continue
        t=d['text']
        if not re.search('推免|保研|夏令营|预推|九推|入营|优营',t+d['title']): continue
        if not re.search('答辩|面试|导师面|院面|面经|私面|群面|复试|考核',t):continue
        p=[m.start() for m in re.finditer('论文|作品|项目|国赛|建模|大创|美赛|科创|实习|自选|研究计划|科研|阅读|专利|展示|预习|报告|讲解|讲了|ppt|课设|毕设|毕业设计|文章',t,re.I)]
        a=[m.start() for m in re.finditer('问|让我|要求|答辩|评价|深挖|讲一|说说|介绍|拷打|解释|给我|分享|展示|怎么做',t)]
        b=[m.start() for m in re.finditer('我|本人|笔者|当时|主包|博主|本鼠',t)]
        near=sum(any(abs(x-j)<65 for j in a) and any(abs(x-j)<100 for j in b) for x in p)
        if near: rows.append((near,k,ids[k]['family_in_prior'],len(t),d['title'][:45].replace('\n',' ')))
    for row in sorted(rows,reverse=True):
        print(*row)
if __name__=='__main__': new()
