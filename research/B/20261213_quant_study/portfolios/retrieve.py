"""Retrieve leads only. A match never assigns a submission, outcome or identity."""
import hashlib, csv, re, json, sqlite3
from pathlib import Path
from collections import Counter

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
B9=ROOT/'research/B/v0.9_recovered'
SOURCES=ROOT/'data/sources'

def writefile(path, rows):
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def load():
    rows={}
    for name, expected in [('articles',2234),('comments',6254)]:
        batch=list(map(json.loads,(SOURCES/f'{name}.jsonl').read_text().split('\n')[:-1]))
        assert len(batch)==expected
        rows.update((r['source_id'],r) for r in batch)
    assert len(rows)==8488
    return rows

def checksum(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def db_history(docs):
    path=ROOT/'data/current/current_fusion.sqlite'
    with sqlite3.connect(path.as_uri()+'?mode=ro&immutable=1',uri=True) as db:
        for id_,txt,sha in db.execute('select source_id,text,sha from source_documents'):
            assert (txt,sha)==(docs[id_]['text'],docs[id_]['sha'])
        wide=Counter(k for r, in db.execute('select source_docs from application_analysis_wide') for k in json.loads(r))
        b9=Counter(k for k, in db.execute('select doc_id from frozen_b9_events'))
        other={k for k, in db.execute('select source_doc from reading_portfolio_counts union select doc_id from counts')}
        legacy={r['doc_id'] for r in csv.DictReader((B9/'data/portfolio_observed_counts.csv').open(encoding='utf-8-sig'))}
    return wide,b9,other,legacy

NUM=r'[零〇0-9一两二三四五六七八九十百几]+[多余来+＋]?'
PATTERNS={
    'volume':r'(?:投|报|申|投递|申请|报名|海投|一共|合计|共计|总共|总计).{0,9}?'+NUM+r'\s*(?:所|家|个|份|次|营|校|所学校)|'+NUM+r'\s*(?:所|家)(?:学校|高校|院校|大学|院系|研究所)',
    'flow':r'(?:投|报|入|中|进|过|挂|参加|入营|初审|入围|通过|参营|优营|复试|面试|offer).{0,5}?'+NUM+r'.{0,8}?(?:入|中|进|过|挂|参加|入营|初审|入围|通过|参营|优营|复试|面试|offer)',
    'exhausted':r'全(?:军覆没|聚德|寄|拒|挂|凉|鸽|灭|沉|拒信|没过)|[零0](?:入营|营|offer|通过|入围)|(?:一所|一个|一家|一个营|一所学校)(?:都|也).{0,5}?(?:没|无|不)',
    'success':r'(?:入营|入围|进营|参营|获邀|参加|过了|优营|offer|通过初审|通过).{0,6}?'+NUM+r'(?:所|家|个|次)|'+NUM+r'(?:所|家|个|次)?.{0,2}?(?:入营|入围|进营|参营|获邀|优营|offer|通过初审)',
    'contrast':r'未入营|没入营|没进营|未通过初审|未入围|放弃参营|放弃入营|未参营|入营未|鸽了|未参加|入营[：:]|入营情况|报名情况|投递情况|申请结果',
}
def search(out):
    out.mkdir(parents=True,exist_ok=True)
    docs=load()
    wide,b9,other,legacy=db_history(docs)
    found=[]
    for sid,r in docs.items():
        text=r['text']
        h={k:m for k,pat in PATTERNS.items() if (m:=re.search(pat,text,re.I))}
        if not h:
            continue
        tid=r['thread_id']
        m=next(iter(h.values()))
        found.append(dict(source_id=sid,thread_id=tid,kind=r['kind'],source_sha=r['sha'],text_chars=len(text),
            wide_thread=wide[tid],b9_thread=b9[tid],old_count_thread=int(tid in other),
            old_portfolio_thread=int(tid in legacy),channels='|'.join(h),start=m.start(),end=m.end(),
            hit=m[0],score=sum({'volume':5,'flow':3,'exhausted':3,'success':2,'contrast':1}[k] for k in h)))
    found.sort(key=lambda r:(-r['score'],r['source_id']))
    writefile(out/'candidates.csv',found)
    inputs=[SOURCES/'articles.jsonl',SOURCES/'comments.jsonl',ROOT/'data/current/current_fusion.sqlite',B9/'data/portfolio_observed_counts.csv']
    stats={'universe':Counter(r['kind'] for r in docs.values()),'candidates':Counter(r['kind'] for r in found),
           'threads':len({r['thread_id'] for r in found}),'channels':Counter(h for r in found for h in r['channels'].split('|')),
           'sha256':{str(p.relative_to(ROOT)):checksum(p) for p in inputs}}
    (out/'coverage.json').write_text(json.dumps(stats,indent=2)+'\n')
    return found

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('out',type=Path)
    args=parser.parse_args()
    search(args.out)
