#!/usr/bin/env python3
"""Read V3-compatible packets and V4 curated relations. No LLM inference or automatic identity matching."""
import argparse,csv,json,sqlite3
from pathlib import Path
from collections import defaultdict,Counter
import runner
ROOT=Path(__file__).resolve().parents[1]
def jl(p):return runner.readjl(ROOT/p)
def canonical_map(decisions):
    parent={}
    def root(x):
        while x in parent and parent[x]!=x:x=parent[x]
        return x
    for d in decisions:
        if d.get('merge_for_person_view'):
            a,b=root(d['left']),root(d['right'])
            if a!=b:parent[b]=a
    return {k:root(k) for k in parent}
def num(x):return isinstance(x,(int,float)) and not isinstance(x,bool)
def m(var,unit,form='exact',value=None,lower=None,upper=None,scope='',approx=False,li=None,ui=None):
    return dict(variable=var,unit=unit,form=form,value=value,lower=lower,upper=upper,scope=scope,approximate=approx,lower_inclusive=li,upper_inclusive=ui)
def adapt_v3(r):
    # Explicit conservative mappings for useful inherited measurements only.
    f,v,s=r['feature'],r['value'],r.get('scope','')
    z=[]
    if f=='rank':
        if num(v):z.append(m('academic.rank','rank',value=v,scope=s))
        elif isinstance(v,dict):
            sc=v.get('scope') or s
            if num(v.get('rank')):z.append(m('academic.rank','rank',value=v['rank'],scope=sc))
            if num(v.get('n')):
                z.append(m('academic.rank_denominator','person',value=v['n'],scope=sc))
                if num(v.get('rank')) and v['n']>0:z.append(m('academic.rank_pct','percent','derived',100*v['rank']/v['n'],scope=sc+'; same reported rank denominator'))
            if num(v.get('approx')):z.append(m('academic.rank','rank','approximate_point',v['approx'],scope=sc,approx=True))
            if isinstance(v.get('approx_range'),list) and len(v['approx_range'])==2:
                z.append(m('academic.rank','rank','approximate_interval',lower=v['approx_range'][0],upper=v['approx_range'][1],scope=sc,approx=True))
    elif f=='rank_pct' and num(v):
        var='academic.streaming_rank_pct' if r['id'].startswith('TI-8A2C33F4DF:') else 'academic.rank_pct'
        z.append(m(var,'percent','derived' if r['kind']=='inference' else 'reported_point',v,scope=s))
    elif f in ('CET4','CET6','IELTS'):
        var='language.'+f+'.score';unit='band' if f=='IELTS' else 'point'
        if num(v):z.append(m(var,unit,value=v,scope=s))
        elif isinstance(v,dict):
            if num(v.get('lower')):z.append(m(var,unit,'lower_bound',lower=v['lower'],scope=s,li=True))
            if num(v.get('attempts')):z.append(m('language.'+f+'.attempt_count','attempt',value=v['attempts'],scope=s))
    elif f=='GPA' and isinstance(v,dict):
        sc=s+'; scale='+str(v.get('scale'))
        if num(v.get('value')):z.append(m('academic.GPA.reported','GPA',value=v['value'],scope=sc))
        if num(v.get('approx')):z.append(m('academic.GPA.reported','GPA','approximate_point',v['approx'],scope=sc,approx=True))
        if num(v.get('scale')):z.append(m('academic.GPA.scale','GPA',value=v['scale'],scope=s))
    elif f=='paper' and isinstance(v,dict):
        if num(v.get('author_order')):z.append(m('publication.author_order','rank',value=v['author_order'],scope=s))
        if num(v.get('count')):z.append(m('publication.reported_count','work',value=v['count'],scope=s))
        if v.get('status') and v['status']!='unknown':z.append(m('publication.status','category','categorical',v['status'],scope=s))
    elif f=='paper_status' and isinstance(v,str):
        z.append(m('publication.status','category','categorical',v,scope=s))
    elif f in {'job_search_count','job_exchange_count','job_interview_count','job_offer_count','competition_count','research_project_count','application_total','access_total','interview_total','mentor_interviews'}:
        vars={'job_search_count':('career.job_search.submission_count','submission_event'),'job_exchange_count':('career.job_search.exchange_count','exchange_event'),'job_interview_count':('career.job_search.interview_count','interview'),'job_offer_count':('career.job_search.offer_count','offer'),'competition_count':('award.competition.reported_count','award'),'research_project_count':('research.project.reported_count','project'),'application_total':('application.reported_total','application_reported_unit'),'access_total':('application.access.reported_total','reported_access_unit'),'interview_total':('assessment.reported_interview_count','interview'),'mentor_interviews':('mentor.interview.reported_count','interview')}
        var,unit=vars[f]
        if num(v):z.append(m(var,unit,value=v,scope=s))
        elif isinstance(v,dict):
            if num(v.get('approx')):z.append(m(var,unit,'approximate_point',v['approx'],scope=s,approx=True))
            if num(v.get('lower_approx')):z.append(m(var,unit,'approximate_lower',lower=v['lower_approx'],scope=s,approx=True))
    elif f=='machine_score_pct' and num(v):z.append(m('assessment.machine.score_pct','percent','derived',v,scope=s))
    return z
def snapshot(c):
    packets=runner.latest(c)
    decisions=list({tuple(sorted((d['left'],d['right']))):d for d in jl('research/identity_decisions.jsonl')}.values())
    cmap=canonical_map(decisions)
    legacy=jl('history/object_crosswalk.jsonl')
    amb=defaultdict(list)
    for d in decisions:
        if d['status']=='candidate_only':
            amb[d['left']].append(d['id']);amb[d['right']].append(d['id'])
    rev={r['thread_id']:r['revision'] for r in c.execute('SELECT thread_id,revision FROM latest_packet')}
    es={e['id']:dict(e,thread_id=p['thread_id'],source_type=p['source_type'],revision=rev[p['thread_id']]) for p in packets for e in p['entities']}
    rr=[];mm=[];ee=[];bb=[];aa=[];qq=[];ln=[]
    for p in packets:
        th=p['thread_id']
        for r in p['records']:
            actor=r['actor'];canonical=cmap.get(actor,actor);e=es[actor];obj=es.get(r.get('object'))
            base=dict(thread_id=th,packet_revision=rev[th],record_id=r['id'],local_actor=actor,canonical_actor=canonical,actor_role=e.get('role'),actor_kind=e.get('kind'),local_object=r.get('object'),object_kind=obj.get('kind') if obj else None,object_name=obj.get('name') if obj else None,phase_raw=r.get('phase'),event_date=r.get('event_date'),kind=r['kind'],feature=r['feature'],mode=r['mode'],scope=r.get('scope'),source_ids=list(dict.fromkeys(x['source_id'] for x in r['evidence'])),raw_quotes=r.get('raw_value') or [x['quote'] for x in r['evidence']],identity_candidate_ids=amb.get(actor,[]),evidence=r['evidence'])
            rr.append(dict(**base,semantic_value=r['value'],rule=r.get('rule'),record_layer='v4' if 'normalized' in r else 'v3'))
            values=r.get('normalized') if 'normalized' in r else adapt_v3(r)
            for i,x in enumerate(values or [],1):
                mm.append(dict(**base,measurement_id=r['id']+':M'+str(i).zfill(2),mapping_origin='semantic_v4' if 'normalized' in r else 'v3_adapter',**{k:v for k,v in x.items() if k!='scope'},measurement_scope=x.get('scope'),fact_family=runner.jd([canonical,r.get('object'),r.get('phase'),x['variable'],x.get('scope','')])))
            if r['kind']=='event':ee.append(dict(**base,state_value=r['value']))
            if r['kind']=='behavior':bb.append(dict(**base,**(r['value'] if isinstance(r['value'],dict) else {'description':r['value']})))
            if r['kind']=='assessment':aa.append(dict(**base,**(r['value'] if isinstance(r['value'],dict) else {'description':r['value']})))
            if r['feature']=='user_question':qq.append(dict(**base,question=r['value']))
        ln.extend(dict(thread_id=th,packet_revision=rev[th],**l) for l in p.get('links',[]))
    people=[dict(**e,canonical_actor=cmap.get(k,k),identity_candidate_ids=amb.get(k,[]),aggregation_note='local speaker node; not independently identified natural person' if e['kind']=='U' else 'use canonical_actor and role; candidate overlap is not independent') for k,e in es.items() if e['kind'] in ('P','U')]
    projection=runner.projection(c)
    apps=projection['applications']
    for a in apps:
        a['canonical_actor']=cmap.get(a['actor'],a['actor'])
        a['packet_revision']=rev[a['thread_id']]
        a['identity_candidate_ids']=amb.get(a['actor'],[])
    for name in ('application_related_subjects','application_event_ledger'):
        for a in projection[name]:
            a['canonical_actor']=cmap.get(a['actor'],a['actor'])
            a['owner_canonical_actor']=cmap.get(a['owner_actor'],a['owner_actor'])
            a['identity_candidate_ids']=amb.get(a['actor'],[])
    return dict(entities=list(es.values()),subject_sources=people,semantic_records=rr,measurements=mm,events=ee,applications=apps,application_related_subjects=projection['application_related_subjects'],application_event_ledger=projection['application_event_ledger'],application_projection_review=projection['application_projection_review'],behaviors=bb,assessments=aa,user_questions=qq,relations=ln,identity_decisions=decisions,legacy_crosswalk=legacy,program_groups=jl('research/program_groups.jsonl'))
def subject_view(c,key):
    data=snapshot(c)
    cw=[x for x in data['legacy_crosswalk'] if x['legacy_id']==key]
    requested=key
    if cw:key=cw[0]['current_id']
    ent={x['id']:x for x in data['entities']}
    if key not in ent:raise ValueError('object not found '+key)
    e=ent[key]
    if e['kind'] in ('P','U'):
        subject=next(x['canonical_actor'] for x in data['subject_sources'] if x['id']==key)
        src=[x for x in data['subject_sources'] if x['canonical_actor']==subject]
        rec=[x for x in data['semantic_records'] if x['canonical_actor']==subject]
        mea=[x for x in data['measurements'] if x['canonical_actor']==subject]
        app=[x for x in data['applications'] if x['canonical_actor']==subject]
    else:
        subject=None;src=[e]
        rec=[x for x in data['semantic_records'] if x['local_object']==key]
        mea=[x for x in data['measurements'] if x['local_object']==key]
        app=[x for x in data['applications'] if x['application_id']==key]
    ids={x['id'] for x in src}
    related=[x for x in data['application_related_subjects'] if (x['actor'] in ids or x['owner_actor'] in ids or x['application_id']==key)]
    legacy_links=[x for x in data['legacy_crosswalk'] if x['current_id'] in ids or x['current_id']==key]
    candidates=[]
    for x in legacy_links:
        row=c.execute('SELECT collection,version,payload FROM history WHERE object_id=?',(x['legacy_id'],)).fetchone()
        if row:candidates.append(dict(**x,collection=row['collection'],version=row['version'],payload=json.loads(row['payload'])))
    return dict(requested=requested,resolved=key,canonical_actor=subject,source_entities=src,records=rec,measurements=mea,applications=app,application_related_subjects=related,legacy_candidates=candidates,identity_decisions=[d for d in data['identity_decisions'] if d['left'] in ids or d['right'] in ids],relations=[l for l in data['relations'] if l['left'] in ids or l['right'] in ids or l['left']==key or l['right']==key])
def export(c,folder):
    p=Path(folder);p.mkdir(parents=True,exist_ok=True)
    from application_projection import EMPTY_TABLE_HEADERS
    data=snapshot(c)
    for name,rows in data.items():
        keys=list(dict.fromkeys(k for row in rows for k in row)) or EMPTY_TABLE_HEADERS.get(name,[])
        with (p/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
            if not keys:continue
            w=csv.DictWriter(f,fieldnames=keys);w.writeheader()
            for row in rows:w.writerow({k:runner.jd(v) if isinstance(v,(dict,list)) else v for k,v in row.items()})
    return {k:len(v) for k,v in data.items()}
def main():
    p=argparse.ArgumentParser();p.add_argument('--db',default=str(ROOT/'state'/'knowledge.sqlite'))
    q=p.add_subparsers(dest='cmd',required=True)
    s=q.add_parser('subject');s.add_argument('id')
    s=q.add_parser('export');s.add_argument('folder')
    a=p.parse_args()
    if not Path(a.db).is_file():p.error('database not found: '+str(a.db))
    c=runner.dbopen(a.db)
    print(json.dumps(subject_view(c,a.id) if a.cmd=='subject' else export(c,a.folder),ensure_ascii=False,indent=2))
if __name__=='__main__':main()
