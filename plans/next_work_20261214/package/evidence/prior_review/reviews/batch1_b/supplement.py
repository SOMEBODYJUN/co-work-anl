"""Diagnostics called from audit.py. No source repository code is imported or run."""
import pandas as pd
import numpy as np
import json
from pathlib import Path
def claims(ROOT,B,D,read,dump,records,dupe):
    d=read('continuation/interaction_next/results/units.csv')
    j=read('joint_followup/structure/transfer/results/ledger.csv')
    p=pd.read_csv(B/'joint_followup/structure/profiles.psv',sep='|',keep_default_na=False)
    docs={}
    for name in ('articles','comments'):
        with (ROOT/f'data/sources/{name}.jsonl').open() as f:
            for line in f:
                doc=json.loads(line)
                docs[doc['source_id']]=doc
    ordinal={'ZH-F000228C4B':1, 'ZH-F9B2CC49A1':1, 'ZH-2A7835FD64':1, 'ZH-DA4AFAA711':3,'ZH-2515DC369B':1,'ZH-2EF2CACD17':3}
    rows=[]
    for i,r in d[d.panel.eq('development') & d.sid.isin(ordinal) & d.top3.isna()].iterrows():
        jj=j[j.used & j.doc.eq(r.sid) & j.stage.eq(r.phase)]
        assert len(jj)==r.n and jj.y.sum()==r.k and len(jj.ix.unique())==1
        prof=p[p.ix.eq(jj.ix.iloc[0]) & p.cycle_or_stage.str.contains(r.phase[0])]
        assert len(prof)==1
        pr=prof.iloc[0]
        assert pr['rank']==r['rank']
        doc=docs[r.sid]
        q=pr.rank_anchor
        assert doc['text'].count(q)==1
        pos=doc['text'].index(q)
        rows.append(dict(sid=r.sid,phase=r.phase,source_sha=doc['sha'],start=pos,end=pos+len(q),rank_quote=q,profile_ix=pr.ix,profile_row=pr.name+2,scope=pr.scope,time=pr.rank_time,stored_rank=r['rank'],rank1_ledger=jj.rank1.iloc[0],units_row=i+2,k=r.k,n=r.n,stored_top5=r.top5,stored_top3=r.top3,stored_either=r.either,ordinal_from_quote=ordinal[r.sid],revised_top3=1,revised_either=1,either_changes=int(pd.isna(r.either)),cet=pr.cet,cet500=r.cet500,cet550=r.cet550,adds_joint_500=r.n*int(pd.isna(r.either) and pd.notna(r.cet500)),adds_joint_550=r.n*int(pd.isna(r.either) and pd.notna(r.cet550)),application_ids='|'.join(jj.application_id)))
    x=pd.DataFrame(rows)
    assert (x.either_changes.sum(),x[x.either_changes.eq(1)].n.sum(),x.adds_joint_500.sum(),x.adds_joint_550.sum())==(7,37,16,16)
    x.sort_values(['either_changes','sid','phase'],ascending=False).to_csv(D/'ordinal_evidence.csv',index=False)
    evidence=read('semantic/reading_evidence.csv')
    for _,r in evidence.iterrows():
        a=docs[r.source_id]
        assert a['text'][r.start:r.end]==r.quote and a['sha']==r.source_sha
    m=read('entry/initial/matrix.csv')
    att=read('attendance/targeted/recalibrated.csv')
    notes=read('semantic/reading_notes.csv')
    w=pd.read_csv(ROOT/'data/current/application_analysis_wide.csv',low_memory=False)
    test=w.query('include==1 and activity_entry_value==1')
    test=test[test.phase.str.startswith(('summer','pre'),na=False)]
    assert set(test.application_id)==set(att.application_id)
    assert len(test)==len(att)==491
    rows=[]
    for a,b in dupe.items():
        t=m[m.application_id.isin([a,b])].set_index('application_id')
        assert t.validation_group.nunique()==t.stage.nunique()==1 and t.y.sum()==len(t)==2
        for app,other in ((a,b),(b,a)):
            z=t.loc[app]
            att1=att[att.application_id.eq(app)].iloc[0]
            j1=j[j.application_id.eq(app)].iloc[0]
            rn=notes[notes.application_id.eq(app)]
            e=evidence[evidence.application_id.isin([a,b])]
            assert len(e) and len(e.source_id.unique())==1 and e.source_id.iloc[0]==a.split(':')[0]
            rows.append(dict(source=e.source_id.iloc[0],app=app,paired=other,person_id=z.person_id,stage=z.stage,group=z.validation_group,school=z.school,department=z.department,program=z.program,direction=z.direction,entry=z.y,entry_line=m.index[m.application_id.eq(app)][0]+2,attendance=att1.adjudicated_attendance,attendance_line=att1.name+2,ledger_line=j1.name+2,structure_used=j1.used,structure_duplicate=j1.repeated_as,assessment='|'.join(rn.assessment),shared_source_text='|'.join('['+str(x.start)+','+str(x.end)+') '+x.quote for x in e.drop_duplicates(['start','end']).itertuples()),source_sha=e.source_sha.iloc[0]))
    pd.DataFrame(rows).to_csv(D/'duplicate_evidence.csv',index=False)
    def bounds(a):
        s='adjudicated_attendance'
        b=a.groupby(['person_id','stage'])[s].agg(['size','sum','count'])
        lo=(b['sum']/b['size']).unstack().dropna()
        hi=((b['sum']+b['size']-b['count'])/b['size']).unstack().dropna()
        summary=[]
        for stage,g in a.groupby('stage'):
            known=g[s].dropna()
            n=len(g)
            summary.append(dict(stage=stage,rows=n,persons=g.person_id.nunique(),positives=known.sum(),negatives=len(known)-known.sum(),unknown=n-len(known),row_lo=known.sum()/n,row_hi=(known.sum()+n-len(known))/n))
        return dict(rows=len(a),paired_people=len(lo),lower=(lo.summer-hi.pre).mean(),upper=(hi.summer-lo.pre).mean(),by_stage=summary)
    first=att[~att.application_id.isin(dupe)].copy()
    assert first.loc[first.application_id.eq('M02-A-v0.1:07-0013'),'adjudicated_attendance'].isna().all()
    unchanged=bounds(first)
    first.loc[first.application_id.eq('M02-A-v0.1:07-0013'),'adjudicated_attendance']=0
    dropped=att[~att.application_id.isin(list(dupe)[:7])]
    out={'evidence_checked':len(evidence),'original':bounds(att),'dedup_7_no_B8404':bounds(dropped),'dedup_9_keep_ZJU_unknown':unchanged,'dedup_9_keep_ZJU_no':bounds(first)}
    r=read('continuation/report_layers/results/matrix.csv')
    r=r[(r.scope=='AP') & (r.source_id=='ZH-B8404EDAE7')]
    assert len(r)==9 and sum(r.table_e=='1')==5 and (r.table_e==r.strict_e).all()
    for x in r.itertuples():
        assert docs[x.source_id]['text'][x.table_start:x.table_end]==x.anchor
    s=j[(j.doc=='ZH-B8404EDAE7') & (j.stage=='pre') & j.used]
    assert len(s)==11 and s.y.sum()==7
    out['scope_AP']=records(r[['target','anchor','table_start','table_end','table_e','strict_e','strict_a','context_a']])
    out['ledger_comparison']=records(s[['application_id','person_id','school','department','degree','stage','y','used','joint']])
    dump(out,'attendance')
