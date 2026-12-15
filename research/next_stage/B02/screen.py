"""Screen the entire corrected ledger and wider inventory, before semantic review."""
import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FIX = HERE.parent/'B00/derived_vnext'
CARD = HERE.parent/'B01/projects/matrices'
PACK = ROOT/'plans/next_work_20261214/package/evidence/experiments/direction'
V1 = ROOT/'research/B/20261214_restarted/project_conditions/v1'
SOURCES = ROOT/'data/sources'
FILES = dict(wide=ROOT/'data/current/application_analysis_wide.csv',
             scope=CARD/'scope_1229.csv', ledger=FIX/'ledger.csv',
             pairs=FIX/'conditional/pairs.csv', scores=FIX/'conditional/scores.csv',
             articles=SOURCES/'articles.jsonl', comments=SOURCES/'comments.jsonl',
             old_probe=PACK/'direction_probe.py', units=V1/'results/matrix.csv')
SIDE = {'CS':'C', 'AI':'C', 'math':'M', 'stats':'M'}
# Retrieval only, never interpreted as an application outcome or a declared major.
TERMS = {'C': r'计算机|软件|人工智能|智能科学与技术|网安|网络信息与安全|\bCS\b|\bAI\b|CAI|软专',
         'M': r'数学|统计|应统|计数|数院|数统|数科|应数|清统'}
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def table(p):
    with p.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))

def index(p):
    rows = table(p)
    out = {r['application_id']:r for r in rows}
    assert len(rows)==len(out)
    return out

def write(p, rows):
    with p.open('w',encoding='utf8',newline='') as f:
        w = csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def save(p, d):
    p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')

def retrieve(t):
    return ''.join(x for x,pat in TERMS.items() if re.search(pat,t,re.I))

def screen():
    wide, scope, ledger, scores = (index(FILES[x]) for x in ('wide','scope','ledger','scores'))
    assert len(wide)==len(scope)==1229 and wide.keys()==scope.keys()
    assert {k for k,r in wide.items() if r['include']=='1'}==ledger.keys() and len(ledger)==861
    assert {k for k,r in ledger.items() if r['used']=='True'}==scores.keys() and len(scores)==728
    rows = []
    signals = defaultdict(lambda: defaultdict(set))
    for k,r in wide.items():
        a, b, u = ledger.get(k,{}), scores.get(k,{}), scope[k]
        assert (r['person_id'],r['activity_entry_value'],r['direction'])==(u['person'],u['entry'],u['direction'])
        if a:
            assert (a['person_id'],a['y'],a['direction'])==(u['person'],u['entry'],u['direction'])
        if b:
            assert all(a[f]==b[f] for f in ('partition','stage','validation_group','person_id','y'))
        state=('outside' if not a else 'duplicate' if a['repeated_as'] else 'unused' if not b else b['partition'])
        p,s=r['person_id'], a.get('stage') or r['phase']
        if s=='pre_recommendation': s='pre'
        hints = dict(legacy=SIDE.get(r['direction'],''),
                     field=retrieve(r['program']),
                     names=retrieve('|'.join(r[x] for x in ('school','department','program','application_names'))))
        for tag,side in hints.items():
            signals[state,p,s][tag].update(side)
        rows.append(dict(application_id=k, person=p, stage=s, status=state, doc=a.get('doc',''),
                         source_docs=r['source_docs'], split=b.get('split',''), group=b.get('validation_group',''),
                         repeat=a.get('repeated_as',''), reason=r['endpoint_reason'], y=r['activity_entry_value'],
                         current=r['include_current_supported_inference'], evidence=r['evidence_level'],
                         school=r['school'],campus=r['campus'],unit=r['department'],program=r['program'],
                         degree=r['degree'],raw_names=r['application_names'],direction=r['direction'], **hints))
    for r in rows:
        g=signals[r['status'],r['person'],r['stage']]
        for tag in ('legacy','field','names'):
            r[tag+'_both']=int(len(g[tag])==2)
        r['candidate']=int(r['status'] in ('development','transfer') and len(set.union(*g.values()))==2)
    return rows

def run(out):
    out.mkdir(parents=True,exist_ok=False)
    subprocess.run([sys.executable,'-B',str(FILES['old_probe']),str(ROOT),str(out/'probe')],check=True)
    for p in (out/'probe').iterdir():
        assert p.read_bytes()==(PACK/'probe'/p.name).read_bytes()
    rows=screen()
    write(out/'inventory.csv',rows)
    coverage=[]
    for state in sorted({r['status'] for r in rows}):
        for key in ('all','legacy_both','field_both','names_both','candidate'):
            sel=[r for r in rows if r['status']==state and (key=='all' or r[key])]
            coverage.append(dict(status=state,signal=key,objects=len(sel),
                                 persons=len({r['person'] for r in sel}),
                                 seasons=len({(r['person'],r['stage']) for r in sel}),
                                 groups=len({r['group'] for r in sel if r['group']})))
    write(out/'coverage.csv',coverage)
    save(out/'sources.json',{str(p.relative_to(ROOT)):digest(p) for p in [*FILES.values(),Path(__file__).resolve()]})

if __name__=='__main__':
    run(Path(sys.argv[1]))
