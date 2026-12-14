"""Eligibility and rank search. Use frozen family keys only for isolation."""
import csv, json, re, sys
from pathlib import Path

D=Path(__file__).resolve().parent
B=D.parent
ROOT=B.parents[2]
sys.path.insert(0,str(B/'portfolios/v2'))
from readlists import inputs,write,checksum

QUERIES={
    'cet4':r'四级.{0,16}(资格|[筛卡替]|过不了|没(过|有)|名次|推免|[校院][内级]|排名|不(到|过|符合|达))|[卡无不过]四级|六级.{0,16}(被[校院]卡|四级[5５][0-9０-９]{2})|四级.{0,6}5[5-9][0-9].{0,10}(代替|替代)|西南林业|上海工程技术',
    'substitute':r'(?:六级|CET.?6).{0,26}(?:雅思|托福|IELTS|TOEFL)|(?:雅思|托福|IELTS|TOEFL).{0,26}(?:六级|CET.?6)|直博英语门槛',
    'campus':r'(?:推免|保研).{0,12}(?:四级|CET.?4)|(?:CET.?4|四级).{0,12}(?:保研|推免)|六级.{0,10}(?:本校|校内)',
}
SCOPE=['XH-49971017A9','ZH-A4B261341C','ZH-8443D2DDFC','XH-53645B120B']
PANELS=[
    ('joint_followup/credentials/observations.psv','source'),
    ('joint_followup/structure/profiles.psv','doc'),
    ('continuation/interaction_next/origins.psv','sid'),
    ('continuation/gate_contrast_next/sources.psv','source'),
    ('continuation/score_rules/evidence.psv','source_id'),
]

def search(out):
    docs,ids,hashes=inputs(ROOT)
    def track(p):hashes[str(p.relative_to(ROOT))]=checksum(p)
    track(B/'portfolios/v2/readlists.py')
    prior={}
    for fname,key in PANELS:
        p=B/fname
        track(p)
        with p.open() as f:
            for r in csv.DictReader(f,delimiter='|'):
                for d in re.findall(r'(?:XH|TI|ZH)-[0-9A-F]{10}',r[key]):
                    prior.setdefault(ids[d]['family'],set()).add(fname.split('/')[1])
    rows=[]
    for sid,d in docs.items():
        flags={q:len(re.findall(pat,d['text'],re.I)) for q,pat in QUERIES.items()}
        if any(flags.values()):
            fam=ids[sid]['family']
            rows.append(dict(source=sid,kind=d['kind'],year=d['year'],sha=d['sha'],
                        **ids[sid],**flags,prior_panels='+'.join(sorted(prior.get(fam,[]))),
                        targeted=int(d['thread_id'] in SCOPE)))
    assert set(SCOPE)<={r['source'] for r in rows}
    out.mkdir(exist_ok=True,parents=True)
    write(out/'screen.csv',rows)
    manifest={'hashes':hashes,'all_docs':len(docs),'hits':len(rows),'hit_families':len({r['family'] for r in rows}),
              'new_vs_five':len({r['family'] for r in rows if not r['prior_panels']}),
              'target_threads':SCOPE,'checks':{s:dict(**ids[s],panels=sorted(prior.get(ids[s]['family'],[]))) for s in SCOPE}}
    (out/'screen.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
    return docs,ids

if __name__=='__main__':search(Path(sys.argv[1]))
