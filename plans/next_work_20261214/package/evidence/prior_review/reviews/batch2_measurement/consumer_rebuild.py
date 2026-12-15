"""Rebuild in a disposable tree. Original frozen inputs are always read-only.
Use Python 3.12 and the versions from joint_followup/structure/requirements.txt."""
import json, shutil, hashlib, os,sys, tempfile,subprocess,difflib
from pathlib import Path
import pandas as pd, numpy as np
from adjudications import F,B8,BB,REPEAT

here=Path(__file__).resolve().parent
R=Path(sys.argv[1]).resolve()
study=Path('research/B/20261213_quant_study')
J=Path('joint_followup/structure')
C=Path('joint_followup/conditional')
S=Path('continuation/structure_transfer')
I=Path('continuation/interaction_next')
b0=R/study
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
deltas=[]
def replace(file,left,right):
    src=file.read_text()
    assert src.count(left)==1,(str(file),left)
    dst=src.replace(left,right)
    rel=str(file.relative_to(b))
    deltas.extend(difflib.unified_diff(src.splitlines(True),dst.splitlines(True),fromfile='a/'+rel,tofile='b/'+rel))
    file.write_text(dst)
def run(*args,extra=None):
    cp=subprocess.run([sys.executable,'-B',*map(str,args)],cwd=temp,env={**env,**(extra or {})},capture_output=True,text=True)
    print(*[str(s).replace(str(b),'.').replace(str(temp),'(copy)') for s in args],cp.returncode,flush=True)
    if cp.returncode!=0: raise ValueError((cp.stdout,cp.stderr))
    return cp.stdout

def csv(p):
    return pd.read_csv(p,low_memory=False)
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

with tempfile.TemporaryDirectory(dir=here,prefix="measure-") as loc:
    temp=Path(loc)
    b=temp/study
    # No link from the copy to the repository.
    for p in [Path('data/current/current_fusion.sqlite'),Path('data/current/application_analysis_wide.csv'),
         Path('data/sources/articles.jsonl'),Path('data/sources/comments.jsonl'),
         Path('research/B/v0.9_recovered/data/document_report_indicator_matrix.csv'),
         study/'reporting/report_structure.py', study/'entry/entry_model.py']:
        (temp/p).parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(R/p,temp/p)
    for sec in [J,C,S,I,Path('portfolios'),Path('joint_followup/credentials'),Path('joint_followup/eligibility')]:
        shutil.copytree(b0/sec,b/sec)
    # Rebuild conditional baseline with independent likelihood and previously saved folds.
    pkg=b/C/'src/entryconditional'
    shutil.copyfile(here/'review_exact.py',pkg/'review_exact.py')
    replace(pkg/'model.py','from statsmodels.discrete.conditional_models import ConditionalLogit','from .review_exact import ReviewConditional')
    replace(pkg/'model.py','model = ConditionalLogit(y, x, groups=groups)','model = ReviewConditional(y, x, groups=groups)')
    c0=temp/'conditional_base'
    c1=temp/'conditional_deduplicated'
    def cond(out):
        run('-m','entryconditional.run',temp,out,extra={'PYTHONPATH':str(pkg.parent)})
    cond(c0)
    condscores=['conditional_school','conditional_track','pooled_school','pooled_track']
    x=csv(b0/C/'results/scores.csv').set_index('application_id')[condscores].sort_index()
    y=csv(c0/'scores.csv').set_index('application_id')[condscores].sort_index()
    maxerror=(x-y).abs().max().to_dict()
    assert x.index.equals(y.index) and max(maxerror.values())<1e-4
    x=csv(b0/C/'results/metrics.csv'); y=csv(c0/'metrics.csv')
    assert x.equals(y)
    # Freeze the source component splits for comparing altered measurements.
    # The person/profile ix is a historical join key. Change analytical counts only afterwards.
    m=b/J/'measure.py';shutil.copyfile(here/'adjudications.py',b/J/'adjudications.py')
    replace(m,next(line for line in m.read_text().splitlines() if line.startswith('DUPE = ')),
             'from adjudications import REPEAT as DUPE, ordinal')
    replace(m,'assert set(a[a.ix==59].application_id)==set(DUPE)',
        """assert set(a[a.ix==59].application_id)<=set(DUPE)
        assert set(DUPE).isdisjoint(DUPE.values())
        assert len(set(DUPE.values()))==len(DUPE)
        a['raw_case_n']=a.case_n
        counts=a[a.repeated_as.isna()].groupby('person_id').size()
        a['case_n']=a.person_id.map(counts).fillna(0).astype(int)""")
    replace(m,"""    x['rank1']=[int(v.split('/')[0]=='1') if '/' in v else (1 if ix in [8,15,54,57,59] else
                  0 if ix in [13,25] else np.nan) for v,ix in zip(x['rank'],x.ix)]""",
        """    x['ordinal']=[ordinal(t,a) for t,a in zip(x['rank'],x.rank_anchor)]
    x['rank1']=x.ordinal.eq(1).where(x.ordinal.notna()).astype(float)""")
    replace(m,"'cet500','rank1','stage_pair'","'cet500','rank1','ordinal','stage_pair'")
    replace(m,'sources=[DB,ENTRY,REPORT,',"""sources=[HERE/'adjudications.py',DB,ENTRY,REPORT,""")
    fit=b/J/'fit.py'
    shutil.copyfile(b0/J/'development/predictions.csv',b/J/'old_folds.csv')
    replace(fit,'parts=[(dev.iloc[tr],dev.iloc[ts]) for tr,ts in GroupKFold(5).split(dev,groups=dev.validation_group)]',
         """old=pd.read_csv(HERE/'old_folds.csv').set_index('application_id')
        folds=dev.application_id.map(old.fold)
        assert folds.notna().all() and set(folds)==set(range(5))
        parts=[(dev[folds!=f],dev[folds==f]) for f in range(5)]""")
    for sub,args in [('development',[]),('transfer/results',['--transfer'])]:
        shutil.rmtree(b/J/sub)
        run(fit,b/J/sub,*args)
        xx=csv(b0/J/sub/'predictions.csv').set_index('application_id')
        yy=csv(b/J/sub/'predictions.csv').set_index('application_id')
        assert xx.loc[yy.index,'fold'].equals(yy.fold)
        assert set(xx.index)-set(yy.index)==({B8+':AP009',B8+':AP011'} if args==[] else set())
    ledger=csv(b/J/'transfer/results/ledger.csv')
    assert ledger.used.sum()==728 and ledger.repeated_as.notna().sum()==9
    assert ledger.query('used and doc==@B8').case_n.unique().tolist()==[16]
    assert ledger.query('used and doc==@F and stage=="summer"').y.sum()==11
    u=ledger[ledger.used].copy(); v=csv(b0/J/'transfer/results/ledger.csv')
    assert np.allclose(u.rank1,u.application_id.map(v.set_index('application_id').rank1),equal_nan=True)
    replace(pkg/'data.py',"assert len(x) == 730 and","assert len(x) == 728 and")
    cond(c1)
    ass=b/S/'assemble.py'
    replace(ass,'    for w in active.itertuples():',
      """    # Only already-adjudicated duplicates with the other ID in the same frame.
    active=active[~active.application_id.isin(measure.DUPE)].copy()
    for w in active.itertuples():""")
    replace(ass,"    subjects['joint'] = ","""    ords=ledger[ledger.used][['person_id','stage','ordinal','rank_time']].drop_duplicates()
    ords=ords.rename(columns={'person_id':'person','stage':'phase'})
    subjects=subjects.merge(ords,on=['person','phase'],how='left',validate='m:1')
    subjects['joint'] = """)
    shutil.rmtree(b/S/'results')
    run(b/S/'replay.py',b/S/'results')
    ia=b/I/'assemble_next.py'
    replace(ia,"{'development':684,'transfer':46,'lists':131}","{'development':682,'transfer':46,'lists':131}")
    replace(ia,"pd.concat([z[cols],pd.DataFrame(units,columns=cols)]","pd.concat([z[cols+['ordinal','rank_time']],pd.DataFrame(units,columns=cols)]")
    replace(ia,"    x['top3']=x['rank'].map(lambda v: float(int(v.split('/')[0])<=3) if '/' in v else np.nan)",
      """    # Explicit ordinal separate from the rounded percentage. Old textual fractions remain valid.
    fallback=x['rank'].map(lambda v: float(v.split('/')[0]) if '/' in v else np.nan)
    same=x.ordinal.notna() & fallback.notna()
    assert x.loc[same,'ordinal'].eq(fallback[same]).all()
    x['ordinal']=x.ordinal.fillna(fallback)
    x['top3']=x.ordinal.le(3).where(x.ordinal.notna()).astype(float)""")
    shutil.rmtree(b/I/'results')
    run(b/I/'compare.py',b/I/'results')
    run(b/I/'attribution.py',b/I/'results',temp/'attribution.json')
    new=csv(b/I/'results/units.csv')
    old=csv(b0/I/'results/units.csv')
    assert len(new)==len(old) and new[['sid','phase','panel']].equals(old[['sid','phase','panel']])
    changed=(old.either.isna() & new.either.notna())
    assert new[changed].n.sum()==37 and new[changed & new.cet500.notna()].n.sum()==16
    assert new[changed].sid.nunique()==4 and changed.sum()==7
    assert ((old.n!=new.n)|(old.k!=new.k)).sum()==1
    assert new[(old.n!=new.n)].iloc[0][['sid','phase','k','n']].tolist()==[B8,'pre',5,9]
    new[changed | ((old.n!=new.n)|(old.k!=new.k)) | (old.top3.isna()&new.top3.notna())].to_csv(here/'unit_changes.csv',index=False)
    # Save only targeted output tables and compact reproducibility information.
    files={}
    for name,sub in [('conditional',C/'results/metrics.csv'),('support',C/'results/support.csv'),('dev',J/'development/scores.csv'),('transfer',J/'transfer/results/scores.csv'),('joint',I/'results/coverage.csv'),('interact',I/'results/scores.csv'),('cells',I/'results/cells.csv'),('strtransfer',S/'results/coverage.csv')]:
        tables=[]
        for label,src in [('original',b0/sub),('diagnostic',c1/sub.name if name in ('conditional','support') else b/sub)]:
            frame=csv(src)
            if name in ('dev','transfer'): frame=frame[frame.subset.isin(['all','joint','current']) & frame.model.isin(['project','both','product','ordinal'])]
            if name=='conditional':frame=frame[frame.scope.isin(['all','joint','current','same_school','track_connected'])]
            if name=='interact':frame=frame[(frame.C==1) & frame.panel.isin(['lists','development','transfer']) & frame.model.isin(['both','product','by_rank']) & frame.subset.isin(['all','joint','common'])]
            if name=='joint':frame=frame[(frame.panel=='development') & (frame.subset=='joint')]
            if name=='cells':frame=frame[(frame.panel=='development') & frame.tag.isin(['pooled','two'])]
            tables.append(frame.assign(version=label))
        pd.concat(tables).to_csv(here/(name+'.csv'),index=False)
        files[name]=dict(archived_sha=digest(b0/sub),derived_sha=digest(src))
    aliases=sorted(set(REPEAT)|set(REPEAT.values()))
    ledger[ledger.application_id.isin(aliases)].to_csv(here/'alias_ledger.csv',index=False)
    (here/'temporary_changes.diff').write_text(''.join(deltas))
    info=dict(cond_max_score_differences=maxerror,cond_archived_metrics_exact=len(csv(c0/'metrics.csv')),
              groups_in_same_fold=int(u.validation_group.nunique()),interaction_checks=json.loads((b/I/'results/checks.json').read_text()),
              source_effects=json.loads((temp/'attribution.json').read_text()),
              case_count=dict(used=int(len(u)),raw=int(len(ledger)),aliases=int(ledger.repeated_as.notna().sum())),
              files=files)
    (here/'flow.json').write_text(json.dumps(info,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps(info,indent=2,ensure_ascii=False))
    # Reverse only the two B8404 choices to identify dependence on the retained project descriptors.
    c2=temp/'conditional_current'
    with (b/J/'adjudications.py').open('a') as hh:
        hh.write("\nfor key in [B8+':AP009',B8+':AP011']:\n    REPEAT[REPEAT.pop(key)]=key\n")
    remap=pd.read_csv(b0/J/'development/predictions.csv')
    remap.application_id=remap.application_id.replace({v:k for k,v in REPEAT.items() if k.startswith(B8)})
    # Avoid duplicate fold-index keys. All versions for the same event were in the same fold.
    assert remap.groupby('application_id').fold.nunique().max()==1
    remap.drop_duplicates('application_id').to_csv(b/J/'old_folds.csv',index=False)
    for sub,args in [('development',[]),('transfer/results',['--transfer'])]:
        shutil.rmtree(b/J/sub)
        run(fit,b/J/sub,*args)
        xx=csv(b0/J/sub/'predictions.csv').set_index('application_id')
        yy=csv(b/J/sub/'predictions.csv').set_index('application_id')
        assert xx.loc[yy.index,'fold'].equals(yy.fold)
    cond(c2)
    cs=[]
    for variant,source in [('original',c0),('keep_M02',c1),('keep_AP',c2)]:
        mets=csv(source/'metrics.csv'); ppl=csv(source/'people.csv')
        t=ppl.loc[(ppl.partition=='development') & (ppl.scope=='all')].copy()
        t['difference']=t.conditional_track-t.prior_project
        lo,hi=(t.difference.sum()-t.difference.max())/(len(t)-1),(t.difference.sum()-t.difference.min())/(len(t)-1)
        print(variant,'omit',lo,hi)
        t.insert(0,'retained',variant)
        cs.append(t)
        mets[mets.scope.eq('all')].to_csv(here/('conditional_'+variant+'.csv'),index=False)
    pd.concat(cs).to_csv(here/'sensitivity_people.csv',index=False)
