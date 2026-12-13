"""Build person/phase measures from targeted readings, with a full 861-row ledger."""
from pathlib import Path
import sqlite3, sys, argparse, json, hashlib, importlib.util
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
B = HERE.parents[1]
ROOT = B.parents[2]
DB = ROOT / 'data/current/current_fusion.sqlite'
REPORT = B / 'reporting/report_structure.py'
ENTRY = B / 'entry/entry_model.py'
DUPE = {f'ZH-F000228C4B:AP00{i}': f'V5:A0{j}' for i, j in [(1,29),(2,30),(3,31),(4,32),(6,34)]}
def sha(f):
    with f.open('rb') as h: return hashlib.file_digest(h, 'sha256').hexdigest()

def bound(a):
    """Bounds in percentage points or score units. Preserve unbounded endpoints."""
    if a == '?' or a.endswith('/?'): return np.nan, np.nan, ''
    if '/' in a:
        num, den = a.split('/')
        pct = 100 * int(num)/int(den.rstrip('+'))
        return (np.nan,pct,'<=') if den.endswith('+') else (pct,pct,'=')
    if a.startswith('~'): return np.nan,np.nan,'approx'
    if '..' in a: return *map(float,a.split('..')),'range'
    if a.startswith(('>=','>')): return float(a.lstrip('>=')),np.nan,a[:2] if '=' in a else '>'
    if a.startswith(('<=','<')): return np.nan,float(a.lstrip('<=')),a[:2] if '=' in a else '<'
    return float(a),float(a),'='

def cut(value, threshold, rank=False):
    lo,hi,op = bound(value)
    if rank:
        if hi <= threshold: return 1
        if lo > threshold or (lo == threshold and op == '>'): return 0
    else:
        if lo >= threshold: return 1
        if hi < threshold or (hi == threshold and op == '<'): return 0
    return np.nan

def load_matrix(out, extras=None):
    out.mkdir(parents=True,exist_ok=True)
    spec=importlib.util.spec_from_file_location('entry', ENTRY)
    entry=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(entry)
    base,corpus=entry.load_inputs()
    base=base[['application_id','person_id','validation_group','family_ids','log_report_length','stage','y']]
    profiles = [HERE/'profiles.psv'] + ([extras] if extras else [])
    x=pd.concat([pd.read_csv(f,sep='|',keep_default_na=False) for f in profiles], ignore_index=True)
    with sqlite3.connect(DB.as_uri()+'?mode=ro&immutable=1',uri=True) as db:
        a=pd.read_sql_query('''
        select a.application_id,a.person_id,a.source_docs,a.phase,a.school,a.campus,a.department,
               a.program,a.direction,a.degree,a.evidence_level,cast(a.activity_entry_value as integer) y,
               h.event_id,cast(nullif(json_extract(h.payload,'$.rank_pct_stage'),'') as real) b9_rank,
               cast(nullif(json_extract(h.payload,'$.cet_score_stage'),'') as real) b9_cet
        from application_analysis_wide a join applications u using(application_id)
        left join json_each(u.frozen_event_ids) p
        left join frozen_b9_events h on h.event_id=p.value
        where a.include=1 order by a.application_id''',db)
        assert a.application_id.is_unique and len(a)==861
        a=a.merge(base,on=['application_id','person_id','y'],validate='1:1')
        assert len(a)==861 and a.validation_group.nunique()==109
        # Deterministic rank within the full cohort, even when adding transfer readings.
        idx=a.groupby('person_id',sort=True).size().sort_values(ascending=False,kind='stable')
        persons=idx.index.to_list()
        a['ix']=a.person_id.map(dict(zip(persons,range(len(persons)))))
        a['case_n']=a.person_id.map(idx)
        a['partition']=np.select([a.case_n.ge(5),a.case_n.ge(2)],['development','transfer'],default='single')
        dev=set(a.loc[a.partition.eq('development'),'validation_group'])
        a.loc[a.partition.eq('transfer') & a.validation_group.isin(dev),'partition']='overlap'
        a['repeated_as']=a.application_id.map(DUPE)
        assert set(a[a.ix==59].application_id)==set(DUPE)
        f=a.set_index('application_id')
        for k,v in DUPE.items():
            for key in ['y','stage','source_docs','validation_group']: assert f.loc[k,key]==f.loc[v,key]
        assert set(x.ix[x.ix<61])==set(a.ix[a.partition.eq('development')])
        if extras: assert set(x.ix[x.ix>=61])==set(a.ix[a.partition.eq('transfer')])
        refs=[]
        for r in x.itertuples():
            sources={u for docs in a.source_docs[a.ix==r.ix] for u in json.loads(docs)}
            assert r.doc in sources,(r.ix,r.doc,sources)
            title,text,hashcode=db.execute('select title,text,sha from source_documents where source_id=?',(r.doc,)).fetchone()
            for k in ['rank_anchor','english_anchor']:
                for item in filter(bool,getattr(r,k).split('；；')):
                    field='text' if item in text else 'title'
                    st=(text if field=='text' else title).index(item)
                    refs.append([r.ix,persons[r.ix],r.cycle_or_stage,r.doc,hashcode,k,field,st,st+len(item),item])
    pd.DataFrame(refs,columns='ix person_id scope doc db_sha anchor field start end text'.split()).to_csv(out/'anchors.csv',index=False)
    x['stage']=x.cycle_or_stage.map(lambda s:[{'s':'summer','p':'pre','o':'other'}[v] for v in s])
    x=x.explode('stage')
    x['person_id']=x.ix.map(lambda i:persons[i])
    assert not x.duplicated(['ix','stage']).any()
    for k in ['rank','cet']:
        x[[k+'_lo',k+'_hi',k+'_qualifier']]=pd.DataFrame(x[k].map(bound).tolist(),index=x.index)
    x['top5']=x['rank'].map(lambda v:cut(v,5,True))
    x['top5_approx']=[int(float(r[1:])<=5) if r.startswith('~') else v for r,v in zip(x['rank'],x.top5)]
    x['cet500']=x['cet'].map(lambda v:cut(v,500))
    x['time_pair']=x.rank_time.isin(['stage','both','term5_only']) & x.cet_time.isin(['year1','stage'])
    x['stage_pair']=x.time_pair & x.top5.notna() & x.cet500.notna()
    x['rank1']=[int(v.split('/')[0]=='1') if '/' in v else (1 if ix in [8,15,54,57,59] else
                  0 if ix in [13,25] else np.nan) for v,ix in zip(x['rank'],x.ix)]
    x.to_csv(out/'profile_values.csv',index=False)
    # The article count and number of records are retrospective probes of observation.
    a['comments']=a.source_docs.map(lambda docs:sum(corpus.at[d,'comments'] for d in json.loads(docs)))
    a['source_n']=a.source_docs.map(lambda docs:len(json.loads(docs)))
    for k in ['comments','case_n']: a['log_'+k]=np.log1p(a[k])
    a=a.merge(x[['ix','stage','doc','rank','cet','scope','rank_time','cet_time','top5','top5_approx','cet500','rank1','stage_pair']],on=['ix','stage'],how='left',validate='m:1')
    a['used']=a.ix.isin(x.ix) & a.stage.isin(['pre','summer']) & a.repeated_as.isna()
    assert a.doc[a.used].notna().all()
    a['joint']=a.top5.notna() & a.cet500.notna()
    a['b9_joint']=a.b9_rank.notna() & a.b9_cet.notna()
    a['b9_flip']=(a.joint & a.b9_joint & (a.b9_rank.le(5).ne(a.top5) | a.b9_cet.ge(500).ne(a.cet500)))
    a['contrast']=a.direction.map({'CS':1,'AI':1,'math':-1,'stats':-1})
    a.to_csv(out/'ledger.csv',index=False)
    cov=[]
    for phase,part in a.groupby('partition'):
        z=part[part.used]
        parts={'in_frame':part,'staged':z,'rank5':z[z.top5.notna()],'rank1':z[z.rank1.notna()],'cet500':z[z.cet500.notna()],
               'joint':z[z.joint],'joint_approx':z[z.top5_approx.notna() & z.cet500.notna()],
               'joint_stage_anchor':z[z.stage_pair.eq(True)],'joint_current_endpoint':z[z.joint & z.evidence_level.isin(['observed','inferred'])],
               'old_stage_fields':z[z.b9_joint],'new_only':z[z.joint & ~z.b9_joint],
               'old_only':z[~z.joint & z.b9_joint],'overlap':z[z.joint & z.b9_joint],'recut':z[z.b9_flip]}
        for label,p in parts.items():
            mix=p.groupby(['person_id','stage']).y.agg(['sum','count'])
            count=mix['sum']*(mix['count']-mix['sum'])
            cov.append([phase,label,len(p),p.person_id.nunique(),p.validation_group.nunique(),len(mix),
                        int(count.sum()),count[count>0].index.get_level_values(0).nunique()])
    pd.DataFrame(cov,columns='partition subset rows people groups person_stages unlike_pairs pair_people'.split()).to_csv(out/'coverage.csv',index=False)
    sources=[DB,ENTRY,REPORT,ROOT/'data/current/application_analysis_wide.csv',ROOT/'research/B/v0.9_recovered/data/document_report_indicator_matrix.csv']+profiles
    (out/'inputs.json').write_text(json.dumps({str(f.relative_to(ROOT)):sha(f) for f in sources},indent=2)+'\n')
    return a

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('output',type=Path)
    ap.add_argument('--transfer',action='store_true')
    args=ap.parse_args()
    load_matrix(args.output,HERE/'transfer'/'transfer.psv' if args.transfer else None)
