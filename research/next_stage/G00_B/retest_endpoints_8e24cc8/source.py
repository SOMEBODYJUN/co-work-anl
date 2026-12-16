"""Run at repo root. Reproduce filtering and open just the selected thread."""
import hashlib, re, sqlite3, sys
sys.path.insert(0, 'research/next_stage/G00_B/cold_read_a21ce8c')
from screen import blocked, leads, git
s='XH-C56EFBBF74'
rev='8e24cc8208e7febb806086ea5394d8261a771f2c'
old=blocked()
with sqlite3.connect((leads.R/'data/current/current_fusion.sqlite').as_uri()+'?mode=ro&immutable=1',uri=True) as c:
    excluded={k for k, in c.execute('select doc_id from source_quality where exclude_from_strict_view=1')}
def candidate(i,d):
    t=d['text']
    return (d['kind']=='article' and i not in excluded and leads.family(i) not in old and
            i not in ('ZH-67EB787AF1','ZH-701715D033','XH-904E2E1AC5','XH-B7944BCD28') and
            re.search('保研|推免|夏令营|优营|入营|预推|九推',d['title']+t) and
            re.search('通过.{0,4}面试',t) and re.search('未进入|失败|未通过|被刷',t) and '问' in t)
hits=[i for i,d in leads.docs.items() if candidate(i,d)]
assert s in hits
related=[k for k in leads.ids if leads.family(k)==leads.family(s) and leads.docs[k]['kind']=='article']
paths=git('ls-tree','-r','--name-only',rev,'research/next_stage/B03','research/next_stage/G00_B').splitlines()
used=any(any(k in body for k in related) for body in (
    git('show', rev+':'+p) for p in paths if p.endswith('.psv') and 'results' not in p.split('/')))
assert not used
print('shortlist',len(hits),'excluded by quality',s in excluded,'previous PSV',used)
for k,d in leads.docs.items():
    if d['thread_id']!=s: continue
    print(k,leads.ids[k],d['sha'],hashlib.sha256(d['text'].encode()).hexdigest())
    if '--read' in sys.argv: print(d['title'],d['text'],sep='\n')
