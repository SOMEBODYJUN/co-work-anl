"""Retrospective diagnostics on saved judgments. No model calls, imputation, or editing of original responses."""
from scout import *
from datetime import datetime,timezone
def dump(name,x): (d/'logs'/name).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def obj(p):return json.loads(p.read_bytes())
def instant(z):return datetime.fromisoformat(z.replace('Z','+00:00'))
roles=dict(P='primary',I='independent',S='m0',E='m0_extra',D='m1',F='m2')
mats=[m for m in obj(A/'protocol/materials.json')['materials'] if m['phase']=='holdout']
assert len(mats)==24
items={}; all_artifacts={};old={}
for n,m in enumerate(mats,1):
    sid=m['source_id'];inp=obj(A/f'inputs/{sid}.json')
    assert inp['article']==articles[sid] and inp['comments']==cc[sid]
    source={x['source_id']:x for x in [articles[sid],*cc[sid]]}
    folder='holdout_eval_v8' if n<=12 else ('main_v8/adjudication' if n<=19 else 'main_v9/adjudication')
    vp=A/f'analysis/{folder}/{n:02d}-{sid}.json';v=obj(vp)
    assert v['source_id']==sid
    rec={'id':sid,'stratum':m['selection_stratum'],'body':m['article_chars'],'comments':len(cc[sid]),'comment_chars':m['comment_chars'],'targets':v['targets'],'verdict_file':str(vp.relative_to(A)),'verdict_sha256':sha(vp.read_bytes()),'arm':{}}
    for a,role in roles.items():
        rp=A/f'outputs/{role}'/(sid+('.first.json' if a in 'PI' else '.json'))
        if not rp.exists():
            assert n==2 and a in 'SE' and v['coverage'][role] is None
            continue
        x=obj(rp); old[n,a]=x;h=sha(rp.read_bytes())
        assert h==next(i['sha256'] for i in v['locked_artifacts'] if i['arm']==role)
        assert set(x['read_sources'])==set(source) and x['source_sha']==articles[sid]['sha']
        marks=v['coverage'][role]['targets']
        assert len(marks)==v['targets'] and set(marks)<={'1','p'} and marks.count('1')==v['coverage'][role]['covered']
        evs=[q for cl in x['claims'] for q in cl['evidence'] if isinstance(q,dict) and 'quote' in q]
        for q in evs:
            txt=source[q['source_id']][q.get('field','text')]
            assert (txt[q['start']:q['end']]==q['quote']) if 'start' in q else q['quote'] in txt
        c=x['cost']
        times=[c.get('started_utc') or c.get('start_utc'),c.get('completed_utc') or c.get('ended_utc') or c.get('end_utc')]
        display=c.get('displayed_chars') or c.get('display_chars') or (c['source_display_chars']+c['draft_display_chars'])
        rec['arm'][a]={'file':str(rp.relative_to(A)),'sha256':h,'marks':marks,'quote_count':len(evs),'comment_quote_ids':sorted({q['source_id']for q in evs}-{sid}),'agent':x['reader']['agent'],'utc':times,'display_chars':display,'artifact_chars':len(rp.read_text()),'tokens':c.get('tokens'),'price':c.get('price',c.get('amount')),'cost_fields':list(c.keys())}
    items[n]=rec
pool=[n for n in items if len(items[n]['arm'])==6];assert pool==[i for i in range(1,25) if i!=2]
def ids(a,n):return {(n,k)for k,m in enumerate(items[n]['arm'][a]['marks'],1)if m=='1'}
def cost(rows):
    dct=collections.defaultdict(list);c=0
    for row in rows:
        b,e=map(instant,row['utc']);assert b<=e
        dct[row['agent']].append((b,e))
    for spans in dct.values():
        last=None
        for b,e in sorted(spans):
            c+=max(0,(e-(max(b,last) if last else b)).total_seconds());last=max(e,last) if last else e
    return {'actor_interval_union_seconds_sum':round(c,6),'recorded_display_chars':sum(r['display_chars']for r in rows),'artifact_chars':sum(r['artifact_chars']for r in rows),'artifacts':len(rows),'tokens_known':sum(r['tokens'] is not None for r in rows),'price_known':sum(r['price'] is not None for r in rows)}
def mask(letters):return {n:letters for n in pool}
def evaluate(assign):
    selected=set().union(*(ids(v[-1],n) for n,v in assign.items()))
    return {'full':len(selected),'partial':sorted(all_targets-selected),'complete_articles':sum(len(ids(z[-1],n))==items[n]['targets']for n,z in assign.items()),'cost':cost([items[n]['arm'][a]for n,v in assign.items()for a in v])}
all_targets={(n,k) for n in pool for k in range(1,items[n]['targets']+1)}
routes=['P','I','PS','PSE','PD','PIF']
base={z:evaluate(mask(z)) for z in routes}
prior=obj(A/'analysis/main_v9/holdout_comparison.json')
assert len(all_targets)==prior['paired_finite_targets']
for z in routes:assert base[z]['full']==prior['finite_coverage'][roles[z[-1]]]['covered']
for z,k in zip(routes[2:],['self_check','extra_self_check','informed_reread','independent_fusion']):
    assert abs(base[z]['cost']['actor_interval_union_seconds_sum']-prior['same_source_route_costs'][k]['actor_interval_union_seconds_sum'])<.0001
partial={a:all_targets-set().union(*(ids(a,n)for n in pool)) for a in roles}
flags={'body_at_least_3000':[n for n in pool if items[n]['body']>=3000],'has_comments':[n for n in pool if items[n]['comments']],'body_at_least_3000_or_comments':[n for n in pool if items[n]['comments'] or items[n]['body']>=3000],'either_first_omits_any_comment_quote':[n for n in pool if any(len(items[n]['arm'][a]['comment_quote_ids'])<items[n]['comments']for a in 'PI')],'different_marks_ORACLE_NOT_AVAILABLE':[n for n in pool if ids('P',n)!=ids('I',n)]}
diag={}
for k,F in flags.items():
    diag[k]={'selected':F,'selected_text_chars':sum(items[n]['body']+items[n]['comment_chars']for n in F),'missed_both_partial':sorted((n,j)for n,j in partial['P']&partial['I'] if n not in F)}
    for aa,bb in [('P','PS'),('P','PD'),('P','PIF'),('I','PIF')]:
        if ('quote' in k or 'ORACLE' in k) and aa=='P':continue
        aa0='PI' if ('quote' in k or 'ORACLE' in k) else aa
        diag[k][aa0+'_then_'+bb]=evaluate({n:(bb if n in F else aa0) for n in pool})
bytopic={}
for n,m in [(5,2),(6,2),(6,29),(7,21)]:
    name=items[n]['id']+f':comment-{m:04d}'; row=cc[items[n]['id']][m-1];assert row['source_id']==name
    bytopic[name]={'text':row['text'],'sha':row['sha'],'directly_citing_claims':{}}
    for a in roles:
        bytopic[name]['directly_citing_claims'][a]=[{'id':c.get('id'),'statement':c['statement'],'excerpt':[e['quote']for e in c['evidence']if e['source_id']==name]}for c in old[n,a]['claims']if any(e['source_id']==name for e in c['evidence'])]
summary={'scope':'old judgments and recorded costs, not an online routing test. 1=full, p=partial. Routes concatenate actors, last actor is answer.','source_commit':'2c8b71d7191aad318ff9a8003a55bee749741953','key':roles,'excluded_from_paired':items[2]['id'],'included':pool,'text_chars':sum(items[n]['body']+items[n]['comment_chars']for n in pool),'targets':len(all_targets),'paired_routes':base,'both_first_partial':sorted(partial['P']&partial['I']),'P_partial_I_full':sorted(partial['P']-partial['I']),'P_full_I_partial':sorted(partial['I']-partial['P']),'both_full':len(all_targets-(partial['P']|partial['I'])),'M1_regression_vs_P':sorted(partial['D']-partial['P']),'M1_gain_vs_P':sorted(partial['P']-partial['D']),'retro_flags':diag}
dump('replay_by_article.json',items);dump('replay_comments.json',bytopic);dump('replay_summary.json',summary)
print(summary['text_chars'],len(all_targets),summary['both_first_partial'],summary['M1_regression_vs_P'])
for k,y in base.items():print(k,y['full'],y['cost'])
for k,y in diag.items(): print(k,y['selected'],y['selected_text_chars'],y['missed_both_partial'],[(j,z['full'],round(z['cost']['actor_interval_union_seconds_sum'],2))for j,z in y.items()if '_then_' in j])
print('elapsed_seconds',time.perf_counter()-t,'end',datetime.now(timezone.utc))
