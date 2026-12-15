"""Assemble the evidence-level matrix. Labels are read judgements, never token hits."""
import tempfile
from frame import A, B, D, ROOT, V, db, frame, csvdata, checksum, write, csv, json, sys, Q
from collections import Counter
from itertools import combinations
from hashlib import sha256
from pathlib import Path

# These require recall of Chinese -> English terminology, rather than passage work.
VOCAB={'X10','X20','X25','X28','X31'}
BORDER={
    'ZH-2864BF9523':('M2-5','考研复试自编一页稿并调用，复试经验不转为保研场次'),
    'ZH-D7B5D0B7F0':('M2-7','题集有重复及反问，不能给作者生成75次观察'),
    'XH-57FDA29DC3':('F01','标题建议，不能验证一周掌握'),
    'ZH-871521A92C':('F5','写作复习属于初试'),
    'ZH-A6ABB30896':('F12','复试分项未展开，不能按录取反推问题'),
    'XH-73E5D2F5F5':('F1','亲历统计面试数学问题，未指明英语环节'),
}
def psv(name):
    with (D/name).open(newline='') as f:
        rows=list(csv.DictReader(f,delimiter='|'))
    assert all(None not in r and None not in r.values() for r in rows)
    return rows

def subsets(letters,n=None):
    return [''.join(x) for k in range(1,len(letters)+1) if k==n or n is None
            for x in combinations(letters,k)]

def expand(form):
    if form=='-':return []
    if form=='U':return subsets('IGPR')
    if form.endswith('Q'):return [form[:-1]+q for q in ('G','P','GP')]
    assert form in subsets('IGPR'),form
    return [form]

def materialize(out):
    out.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        docs,allrows,_=frame(Path(tmp))
        for p in (D/'locked').iterdir():
            assert p.read_bytes()==(Path(tmp)/p.name).read_bytes()
    idx={r['source']:r for r in allrows}
    led=psv('sessions.psv')
    by_id={r['id']:r for r in led}
    assert len(led)==len(by_id)
    reason={int(x['n']):x['reason'] for x in psv('xh_omissions.psv')}
    reviewed=[]
    for n,r in enumerate(x for x in allrows if x['frame']=='XH'):
        key=f'X{n:02}'
        assert (n in reason)!=(key in by_id)
        if key in by_id:assert by_id[key]['source']==r['source']
        reviewed.append(dict(**r,decision=reason.get(n,key)))
    write(out/'xh_review.csv',reviewed)
    spans=[]
    def add(s,key,field,start,end):
        raw=docs[s][field]
        assert 0<=start<end<=len(raw)
        spans.append(dict(id=key,source_id=s,source_sha=docs[s]['sha'],field=field,
            field_sha256=sha256(raw.encode()).hexdigest(),start=start,end=end,quote=raw[start:end]))
        return raw[start:end]
    borders=[]
    for s,(key,reason_) in BORDER.items():
        path=A/'outputs/m2'/(s+'.json')
        j=json.loads(path.read_text())
        assert idx[s]['frame']=='A_M2' and j['source_sha']==docs[s]['sha']
        r=next(x for x in j['claims'] if x['id']==key)
        for e in r['evidence']:
            assert add(e['source_id'],s+'#'+key,e['field'],e['start'],e['end'])==e['quote']
        borders.append(dict(source_id=s,claim=key,sha256=checksum(path),statement=r['statement'],judgment=reason_))
    write(out/'A_M2_boundaries.csv',borders)
    badges={}
    for r in psv('credentials.psv'):
        s=r['source']
        phrase=r['phrase']
        field='text' if phrase in docs[s]['text'] else 'title'
        raw=docs[s][field]
        assert raw.count(phrase)==1
        pos=raw.index(phrase)
        add(s,s+'#credential',field,pos,pos+len(phrase))
        badges[s]=r
    with db() as c:
        source_set={r['application_id'] for r in c.execute(Q)}
        apps={r['application_id']:r for r in c.execute('SELECT * FROM application_analysis_wide')}
        facts={r['fact_id']:r for r in c.execute("SELECT * FROM facts WHERE feature='assessment_component'")}
    old=csvdata(V)
    matrix=[]
    for r in led:
        s,k=r['source'],r['id']
        sr=idx[s]
        assert sr['frame'] in ('development','XH') and not sr['AI_excluded']
        for part in r['ranges'].split(','):
            add(s,k,'text',*map(int,part.split(':')))
        fid=old[int(r['record'])]['record_id'] if r['record'] else ''
        app0=facts[fid]['application_id'] if fid else ''
        if fid:assert facts[fid]['doc_id']==s
        aid=app0 if r['application']=='=' else r['application']
        if aid:assert s in json.loads(apps[aid]['source_docs'])
        choices=expand(r['tasks'])
        assert (r['tier'] in ['experienced','chosen','room','inferred_language','conditional'])==bool(choices)
        if r['prior_work']=='en': assert all('P' in t for t in choices)
        if k in VOCAB:assert choices==['R']
        profile=badges.get(s,{})
        rec=dict(id=k,source=s,family=sr['family'],frame=sr['frame'],source_sha=sr['source_sha'],
                 prior_wide_b9_v1=sr['prior_wide_b9_v1'],record_id=fid,record_app=app0,
                 application_id=aid,person_id=apps[aid]['person_id'] if aid else '',
                 research_anchor=int(aid in source_set),phase=r['phase'],program=r['program'],
                 tier=r['tier'],tasks=r['tasks'],options='/'.join(choices),
                 read_unit='term' if k in VOCAB else 'passage' if 'R' in r['tasks'] else '',
                 prior_work=r['prior_work'],course=r['course'],credential=profile.get('credential','?'),
                 timing=profile.get('timing','?'),prep=r['prep'],response=r['response'],note=r['note'])
        matrix.append(rec)
    assert len({r['application_id'] for r in matrix if r['application_id']})==sum(bool(r['application_id']) for r in matrix)
    write(out/'matrix.csv',matrix)
    write(out/'evidence.csv',spans)
    return matrix

if __name__=='__main__':
    print(Counter((x['frame'],x['tier']) for x in materialize(Path(sys.argv[1]))))
