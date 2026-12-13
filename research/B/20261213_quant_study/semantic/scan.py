"""Read-only measurement inventory. Candidate terms never set a participation outcome."""
from pathlib import Path
from itertools import combinations_with_replacement
import hashlib, json, sqlite3, sys, re
import pandas as pd
OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
DB = ROOT/'data/current/current_fusion.sqlite'
V5 = ROOT/'research/A/v5_p2/analysis'
B9 = ROOT/'research/B/v0.9_recovered/data'
NEW = ROOT/'research/A/20261212_language_study/outputs/holdout_connections_v9/current.json'
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def save(name, frame):
    frame.to_csv(OUT/(name+'.csv'),index=False)
def write(name, data):
    (OUT/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2,sort_keys=True)+'\n')
def read(sql):
    with sqlite3.connect(DB.as_uri()+'?mode=ro&immutable=1',uri=True) as conn:
        return pd.read_sql_query(sql,conn)
def refs(series):
    return '|'.join(sorted(set(series.dropna().astype(str))))
# Prospective feature families for coverage only. A mention of 'paper' need not imply a paper.
FAMILY = {
    'rank': 'rank rank_pct rank_ordinal rank_percentile_raw rank_raw academic.rank comprehensive_rank',
    'language6':'CET6 CET6_status cet6_score cet4_and_cet6_passed',
    'school':'undergraduate_tier undergraduate_tier_raw undergraduate_school undergraduate_school_raw tier',
    'award':'award awards awards_raw competition_awards CMC_award',
    'research':'research research_project_self_report research_action personal_contribution research_role_and_skill_gap',
    'paper':'paper paper_status paper_count publication.published_count',
    'mentor_contact':'mentor_contact mentor_contact_result mentor_feedback mentor_confirmation mentor_commitment',
    'application':'submission',
    'opportunity':'activity_access assessment_available initial_screen formal_interview_available',
    'participation':'attendance',
    'exam':'assessment_component assessment interview_reached',
    'choice':'choice withdrawal withdrawal_report',
    'alternative':'prior_option alternative_offer decline_reason_candidate',
    'constraint':'time_constraint multiple_constraints family_constraint_view academic_competition_conflict city_constraint',
}
TERMS = {'schedule':'撞车|冲突|撞上|撞了|撞时间|时间重叠',
         'release':'放弃|拒掉|推掉|不去|没去|未去|没参加|未参加|释放',
         'option':'[优好]营|[Oo][Ff][Ff][Ee][Rr]|保底|接收|拟录取',
         'condition':'名额|机试|双选|预推免|入营',
         'language':'六级|CET.?6','rank':'排名|专业第|绩点|综测','research':'科研|论文|一作|在投|大创'}
def census():
    docs=read('select source_id,thread_id,kind,sha,title,text from source_documents order by source_id')
    # Preserve negatives of the query, not fictitious negatives of the underlying behavior.
    cols=['source_id','thread_id','kind','sha']
    for name,pattern in TERMS.items():
        docs[name]=docs.text.fillna('').str.contains(pattern,regex=True).astype(int)
    docs['schedule_release']=(docs.schedule & docs.release)
    docs['option_release']=(docs.option & docs.release)
    save('candidate_index',docs[cols+list(TERMS)+['schedule_release','option_release']])
    save('candidate_counts',docs.groupby('kind')[list(TERMS)+['schedule_release','option_release']].sum().reset_index())
    facts=read('select fact_id,person_id,doc_id,application_id,actor_kind,feature,kind,mode,phase,origin,source_quality from facts order by fact_id')
    ev=read('select evidence_id,owner_type,owner_id,source_id,field,span_valid from evidence order by evidence_id')
    claims=read('select claim_id,application_id,person_id,field,value,origin,is_inference from application_state_claims order by claim_id')
    meas=read('select measurement_id,person_id,thread_id,record_id,variable,form,actor_kind,mode from measurements')
    temp=read('select field,temporal_status,exact_asof_verdict,person_id,application_id from temporal_provenance')
    v5=pd.read_csv(V5/'semantic_records.csv',dtype=str)
    va=pd.read_csv(V5/'applications.csv',dtype=str)
    b9=pd.read_csv(B9/'all_named_frozen.csv',low_memory=False)
    a=read('select * from application_analysis_wide order by application_id')
    positive=a[(a.include==1)&(a.activity_entry_value==1)]
    fe=ev[ev.owner_type=='fact'].groupby('owner_id').agg(evidence_n=('evidence_id','size'),evidence_ids=('evidence_id',refs),source_ids=('source_id',refs))
    f=facts.join(fe,on='fact_id',validate='one_to_one')
    assert len(f)==f.fact_id.nunique()==len(fe) and f.evidence_n.sum()==(ev.owner_type=='fact').sum()
    f['v5_trace']=f.fact_id.isin(v5.record_id).astype(int)
    f['family']=f.feature.map({k:v for v,keys in FAMILY.items() for k in keys.split()})
    save('fact_inventory',f.groupby(['feature','family','actor_kind','mode','origin'],dropna=False).agg(
        facts=('fact_id','size'),evidence=('evidence_n','sum'),groups=('person_id','nunique'),
        objects=('application_id','nunique'),docs=('doc_id','nunique'),v5_overlap=('v5_trace','sum')).reset_index())
    save('state_inventory',claims.groupby(['origin','is_inference','field','value'],dropna=False).agg(
        claims=('claim_id','size'),objects=('application_id','nunique'),groups=('person_id','nunique')).reset_index())
    save('evidence_inventory',ev.groupby(['owner_type','field','span_valid'],dropna=False).agg(
        spans=('evidence_id','size'),owners=('owner_id','nunique'),sources=('source_id','nunique')).reset_index())
    save('measure_inventory',meas.groupby(['variable','actor_kind','mode','form'],dropna=False).agg(
        measures=('measurement_id','size'),groups=('person_id','nunique'),records=('record_id','nunique')).reset_index())
    save('time_inventory',temp.groupby(['field','temporal_status','exact_asof_verdict'],dropna=False).agg(
        rows=('person_id','size'),groups=('person_id','nunique'),objects=('application_id','nunique')).reset_index())
    # Non-fact codes stay in the inventory. Joint references never attach a P record to a U speaker.
    take=f[f.person_id.notna() & f.family.notna()].copy()
    self=take[(take.actor_kind=='P') & (take['mode']=='self_report') &
              (take.source_quality=='reported_source_not_independently_verified')]
    save('family_links',take)
    sets=[]
    for scope,z in [('all_mapped',take),('P_self',self),('P_self_in_entry_groups',self[self.person_id.isin(positive.person_id)])]:
        for level,keys in [('person',['person_id']),('person_exact_phase',['person_id','phase']),('same_application',['person_id','application_id'])]:
            q=z.dropna(subset=keys)
            if 'phase' in keys: q=q[~q.phase.isin(['','unknown','other_or_unknown'])]
            pairs={k:set(q[q.family==k][keys].itertuples(index=False,name=None)) for k in FAMILY}
            for k,l in combinations_with_replacement(FAMILY,2):
                sets.append([scope,level,k,l,len(pairs[k]),len(pairs[l]),len(pairs[k]&pairs[l]),len({i[0] for i in pairs[k]&pairs[l]})])
    save('joint_coverage',pd.DataFrame(sets,columns='scope level family_left family_right left_units right_units shared_units shared_groups'.split()))
    # Presence of a usable B9 stage field, not a guarantee it preceded submission.
    pcols=['rank_pct_stage','cet_score_stage','math_award_stage','model_award_stage','research_stage','paper_stage']
    old=b9.dropna(subset=['person_id','phase']).groupby(['person_id','phase'])[pcols].agg(lambda z:z.notna().any()).astype(int)
    save('b9_stage_presence',old.reset_index())
    save('b9_joint',old.T.dot(old).reset_index())
    summary={}
    for name,df in [('source_documents',docs),('facts',f),('evidence',ev),('state_claims',claims),('measurements',meas),('temporal_provenance',temp),('V5_records',v5),('V5_applications',va),('B9_events',b9),('wide',a),('entry',a[a.include==1]),('entry_positive',positive)]:
        summary[name]={'rows':len(df),**{k:int(df[k].nunique()) for k in ['thread_id','person_id','doc_id','application_id','event_id'] if k in df}}
    summary['V5_to_fact_ids']=int(f.v5_trace.sum())
    summary['B9_event_id_overlap']=int(b9.event_id.isin(a.application_id).sum())
    latest=json.loads(NEW.read_text())
    summary['new_A_conclusion_groups']=list(latest['conclusions'])
    summary['all_B9_stage_fields']=int(old.all(axis=1).sum())
    summary['hashes']={str(p.relative_to(ROOT)):digest(p) for p in [DB,V5/'semantic_records.csv',V5/'applications.csv',B9/'all_named_frozen.csv',NEW]}
    summary['environment']={'python':sys.version.split()[0],'pandas':pd.__version__}
    write('inventory',summary)
    print(json.dumps(summary,ensure_ascii=False,indent=2))
if __name__=='__main__': census()
