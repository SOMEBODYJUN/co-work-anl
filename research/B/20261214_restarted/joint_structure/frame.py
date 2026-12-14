"""Read-only source split, using the family definition already used by B."""
from pathlib import Path
import csv, json, re, sqlite3, sys
D = Path(__file__).resolve().parent
ROOT = D.parents[3]
B = ROOT/'research/B/20261213_quant_study'
A = ROOT/'research/A/20261212_language_study'
V = ROOT/'research/A/v5_p2/analysis/assessments.csv'
DB = ROOT/'data/current/current_fusion.sqlite'
sys.path.insert(0,str(B/'portfolios/v2'))
from readlists import inputs, csvdata, checksum, write
Q = """SELECT application_id,person_id,source_docs FROM application_analysis_wide
WHERE include=1 AND person_id IN (SELECT person_id FROM facts
WHERE feature LIKE '%paper%' OR feature LIKE '%competition%' OR feature LIKE '%research%'
OR feature LIKE '%award%' OR feature LIKE '%contest%') ORDER BY application_id"""
RETRIEVAL = ['面试|复试|面经|面完','英[语文]|翻译','保研|夏令营|推免|入营|预推|九推']


def db():
    c=sqlite3.connect(DB.as_uri()+'?mode=ro&immutable=1',uri=True)
    c.row_factory=sqlite3.Row
    return c


def frame(out):
    docs,ids,sha=inputs(ROOT)
    with db() as c:
        base=list(c.execute(Q))
        ai={s for s, in c.execute('select doc_id from source_quality where exclude_from_strict_view=1')}
    old=csvdata(V)
    v={r['thread_id'] for r in old}
    anchor={s for r in base for s in json.loads(r['source_docs'])}
    new={p.stem for p in (A/'inputs').glob('*.json')}
    assert len(base)==155 and len(new)==72 and len(old)==140
    blocked={ids[s]['family'] for s in anchor|v|new}
    rows=[]
    for s,d in sorted(docs.items()):
        if d['kind']!='article':
            continue
        f=ids[s]['family']
        hit=all(re.search(p,d['title']+d['text']) for p in RETRIEVAL)
        group=('development' if s in v|anchor else 'A_M2' if s in new else
               'XH' if s.startswith('XH-') and hit and f not in blocked else '')
        if group or hit:
            rows.append(dict(source=s,source_sha=d['sha'],family=f,frame=group,AI_excluded=int(s in ai),
                             v5=int(s in v),research_anchor=int(s in anchor),retrieved=int(hit),
                             blocked_family=int(f in blocked),prior_wide_b9_v1=ids[s]['family_in_prior']))
    counts={key:len(x) for key,x in [('anchor_docs',anchor),('anchor_person_ids',{r['person_id'] for r in base}),
                                     ('anchor_applications',base),('v5_docs',v),('A_M2_docs',new)]}
    counts['hits']=sum(r['retrieved'] for r in rows)
    for group in ('development','XH'):
        sub=[r for r in rows if r['frame']==group]
        counts[group]=dict(n=len(sub),families=len({r['family'] for r in sub}),ai=sum(r['AI_excluded'] for r in sub))
    for p in [B/'portfolios/v2/readlists.py',D/'DESIGN.md',D/'frame.py',V,A/'protocol/materials.json']:
        sha[str(p.relative_to(ROOT))]=checksum(p)
    out.mkdir(exist_ok=True,parents=True)
    write(out/'sources.csv',rows)
    (out/'frame.json').write_text(json.dumps(dict(sha256=sha,counts=counts),sort_keys=True,indent=2)+'\n')
    return docs,rows,counts


if __name__=='__main__':
    print(frame(Path(sys.argv[1]))[-1])
