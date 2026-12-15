"""Retrospective field support and fixed-score comparison, rooted at 9ae357c."""
import csv
import importlib.util
import json
from collections import defaultdict
from itertools import product
from pathlib import Path
import re
from statistics import mean
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
B = HERE.parents[1]
CONDITIONAL = ROOT / 'research/B/20261213_quant_study/joint_followup/conditional/src/entryconditional'
INV = HERE.parent/'first/run/inventory.csv'
BASE = B/'B00/derived_vnext/conditional'
FILES = [HERE/'review.psv', HERE/'context.psv', INV, HERE.parent/'first/run/sources.json',
         HERE.parent/'screen.py', B/'B01/projects/measure.py', BASE/'pairs.csv', BASE/'scores.csv',
         BASE.parent/'ledger.csv', ROOT/'data/sources/articles.jsonl', ROOT/'data/sources/comments.jsonl',
         B/'B05/entry_routes/projects.psv', B/'B05/scope_reconstruction/results/evidence.csv',
         CONDITIONAL/'run.py', CONDITIONAL/'model.py', Path(__file__).resolve(), HERE/'feedback.py']
MODELS = ['prior_project','conditional_track']
CANDIDATE = ['ZH-2515DC369B','ZH-BC82B0150B','XH-202B7AFE17','ZH-77855F6FA5','ZH-F000228C4B',
             'ZH-1526FB067A','ZH-88B64037D1','ZH-22288D1375','ZH-BE1810BBE8','ZH-2B67AA1787',
             'ZH-9C3D72A558','ZH-4602428486']
UNKNOWN = 'ZH-C766575F89'
# Local lexical retrieval is an audit of these two institutional labels only.
AI = r'清华.{0,8}(?:人工智能|AI)|清AI|CAI|清人智'
STATS = r'清统|清华.{0,10}(?:统计|数据科学系)|清数统|清统数|清华大数据'


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


measure = load(B/'B01/projects/measure.py')
screen = load(HERE.parent/'screen.py')
feedback = load(HERE/'feedback.py')


def app(key):
    if key.startswith('BC.'):
        return 'R02:BC:'+key[3:]
    num = int(key[1:])
    return dict(X=f'M01-A-v0.2:XH-202B7AFE17:A{num:03}',
                Z=f'M01-A-v0.2:ZH-2515DC369B:A{num:03}',
                F=f'V5:A{num:03}', Q=f'M03-A-v0.1:11-{num:04}', R=f'R01-A{num:04}',
                M=f'M01-B-v0.1:A{num:05}', B=f'B:A{num:03}')[key[0]]


def psv(path):
    with path.open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f, delimiter='|'))


def review(rows, out):
    articles, comments, hits = {}, defaultdict(list), []
    lines = {}
    for filename in ['articles','comments']:
        with screen.FILES[filename].open(encoding='utf8',newline='\n') as f:
            for n,line in enumerate(f,1):
                d = json.loads(line)
                sid = d['source_id']
                if filename=='comments':
                    comments[d['thread_id']].append(n)
                else:
                    articles[sid] = d
                    lines[sid] = n
                    t = d['title']+'\n'+d['text']
                    if re.search(AI,t,re.I) and re.search(STATS,t):
                        hits.append(sid)
    assert len(articles)==2234 and set(hits)=={'ZH-88B64037D1','ZH-1526FB067A',UNKNOWN}
    reading = []
    for sid in CANDIDATE+[UNKNOWN]:
        a = articles[sid]
        reading.append(dict(source=sid, title=a['title'], article_line=lines[sid], sha=a['sha'],
                            chars=len(a['text']), comment_lines='|'.join(map(str,comments[sid])),
                            paired_query=int(sid in hits), screen_candidate=int(sid in CANDIDATE)))
    screen.write(out/'sources.csv',reading)
    anchors = []

    def anchor(key, quote, role):
        i = app(key)
        sid, = json.loads(rows[i]['source_docs'])
        assert sid in CANDIDATE+[UNKNOWN]
        q = quote.replace('\\n','\n')
        d = articles[sid]
        s = d['text']
        # The pre-recommendation list contains repeated summer labels.
        start = s.index('预推免情况：') if key.startswith('X') else 0
        if key=='F34':
            start = s.index('夏令营入营：')
        assert q in s[start:], (key,q)
        begin = s.index(q,start)
        anchors.append(dict(key=key, application_id=i, source=sid, line=lines[sid], sha=d['sha'],
                            role=role, start=begin, end=begin+len(q), quote=q))
        return sid

    decisions = {}
    for r in psv(HERE/'review.psv'):
        k = r['key']
        i = app(k)
        sid = anchor(k,r['anchor'],'review')
        assert i not in decisions
        assert rows[i]['y']==r['entry'].replace('?',''), (k,rows[i]['y'],r)
        assert r['grade'] in {'P','S','U','T'} and r['area'] in {'C','M','D','H','O','K'}
        decisions[i] = {**r, 'source':sid}
    for c in psv(HERE/'context.psv'):
        assert app(c['key']) in decisions
        anchor(c['key'],c['anchor'],c['role'])
    assert all(i in decisions for i,r in rows.items() if r['doc'] in CANDIDATE and r['candidate']=='1')
    # Reconcile the previous project route list. Three outside/archive gaps stay outside.
    links = [r for r in psv(FILES[11]) if r['source_id']=='ZH-BE1810BBE8']
    assert len(links)==29 and sum(r['camp_entry']=='yes' for r in links)==7
    for a in links:
        i = a['ledger_id']
        if not i:
            assert 'LAMDA' in a['project']
            continue
        expected = int(a['camp_entry']=='yes' or a['alternate']=='alternate_exam')
        assert int(decisions[i]['entry'])==expected
    ev, = [x for x in screen.table(FILES[12]) if x['case']=='numerical_math_pre']
    s = articles['ZH-F000228C4B']['text']
    assert s[int(ev['start']):int(ev['end'])]==ev['quote']
    screen.write(out/'anchors.csv',anchors)
    return decisions


def views(rows, decisions):
    # All main scenarios keep the B00 event set and y; only eligibility of comparisons varies.
    events = {i:r for i,r in rows.items() if r['status']=='development'}
    assert len(events)==682
    source = {i:r for i,r in events.items() if r['doc'] in CANDIDATE and r['candidate']=='1'}
    assert {r['doc'] for r in source.values()}==set(CANDIDATE)
    old = {i:r['legacy'] for i,r in events.items()}
    base = {i:old[i] for i in source}
    # For these four rows only, force the host-faculty proxy. This is not a universal map.
    by_host = {**base,app('Z16'):'C',app('F33'):'C',app('X56'):'C',app('R104'):'M'}
    def side(i, allowed, mapping):
        d = decisions[i]
        value = mapping.get(d['area'],d['area'])
        return value if d['grade'] in allowed and value in {'C','M'} else ''
    def codes(allowed, **mapping):
        return {i:side(i,allowed,mapping) for i in source}
    named = codes('PS')
    precise = codes('P')
    # Science intelligence is explicitly named but also used as a school label.
    named_core = {**named, app('R83'):''}
    precise_core = {**precise,app('R83'):''}
    def dual(pool):
        return measure.dual({i:dict(person=events[i]['person'], source=events[i]['doc'],
                                    group=events[i]['group'],stage=events[i]['stage'],
                                    y=int(events[i]['y']), side=v) for i,v in pool.items()})
    scenarios = dict(legacy_all=old, legacy=base, by_host=by_host, named=named, explicit=precise,
                     explicit_core=precise_core, no_scientific_intelligence=named_core,
                     include_crypto=codes('PS',K='C'),
                     crypto_without_scientific_intelligence={**codes('PS',K='C'),app('R83'):''},
                     if_fudan_applied_stats={**named,app('R311'):'M'}, include_data=codes('PS',D='M'),
                     include_both=codes('PS',D='M',K='C'), plus_units=codes('PSU'),
                     remove_nankai={**named,app('M40'):''},
                     remove_july_xiamen={**named,app('M27'):''},
                     both_routes_out={**named,app('M40'):'',app('M27'):''},
                     host_F33_only={**base,app('F33'):'C'},
                     fix_Z16_only={**base,app('Z16'):'M'},
                     restore_BC_only={**base,**{i:v for i,v in named.items() if i.startswith('R02:BC:')}},
                     hybrid_all={**old,**named})
    duals = {v:dual(d) for v,d in scenarios.items()}
    for a,b in [('legacy','named'),('by_host','named'),('named','explicit')]:
        common = set(measure.groups(duals[a])) & set(measure.groups(duals[b]))
        for v in [a,b]:
            duals[f'{a}_to_{b}_common_{v}'] = measure.extract(duals[v],common)
    return scenarios,duals


def record_decisions(rows, decisions, codes, duals, out):
    result = []
    for i,r in rows.items():
        if r['candidate']!='1' and i not in decisions:
            continue
        d = decisions.get(i,{})
        status = ('not_reviewed' if not d else 'panel' if i in codes['legacy'] else 'context')
        result.append(dict(**r, disposition=status, source=d.get('source',''), key=d.get('key',''),
                           grade=d.get('grade',''), area=d.get('area',''), quote=d.get('anchor',''),
                           notes=d.get('notes',''),
                           **{v:codes[v].get(i,'') for v in ['by_host','named','explicit','explicit_core']},
                           **{'used_'+v:int(i in duals[v]) for v in ['legacy','by_host','named','explicit','explicit_core']}))
    screen.write(out/'direction_review.csv',result)


def background(rows):
    scores = screen.index(BASE/'scores.csv')
    for i,r in scores.items():
        assert (r['direction'],r['person_id'],r['validation_group'],r['stage'],r['y'],r['split'])==tuple(
            rows[i][k] for k in ('direction','person','group','stage','y','split'))
    pairs = {}
    for p in screen.table(BASE/'pairs.csv'):
        if p['partition']!='development':
            continue
        a,b = p['positive'],p['negative']
        assert (a,b) not in pairs
        for i,y in [(a,'1'),(b,'0')]:
            assert scores[i]['y']==y
            assert all(scores[i][k]==p[k] for k in ('person_id','split','partition','stage','validation_group'))
        for m in MODELS:
            gap = float(scores[a][m])-float(scores[b][m])
            assert float(p[m]) == (0.5 if abs(gap)<1e-4 else float(gap>0))
        pairs[a,b]=p
    return pairs


def rank_row(view, scope, selected, model):
    groups = defaultdict(list)
    for x in selected:
        groups[x['person'],x['stage']].append(float(x[model]))
    pts = defaultdict(list)
    for (p,s),v in groups.items():
        pts[p].append(mean(v))
    return dict(view=view, scope=scope, model=model, pairs=len(selected),people=len(pts),
                seasons=len(groups), ties=sum(float(x[model])==.5 for x in selected),
                wins=sum(float(x[model])==1 for x in selected),
                losses=sum(float(x[model])==0 for x in selected),
                pair_accuracy=mean(float(x[model]) for x in selected) if selected else '',
                person_accuracy=mean(map(mean,pts.values())) if pts else '')


def evaluate(views, rows, decisions, pairs, out):
    strata, totals, cross, rank = [], [], [], []
    for v,events in views.items():
        new = []
        t = measure.summarize(v,events,'C',strata,new)
        t['no_order_seasons'] = t['stages']-t['rank_stages']
        t['no_order_people'] = t['people']-t['rank_people']
        totals.append(t)
        judged=[]
        for x in new:
            i,j=x['L_id'],x['R_id']
            assert rows[i]['split']==rows[j]['split'] and rows[i]['group']==rows[j]['group']
            a,b = (i,j) if x['dy']==1 else (j,i)
            pair = pairs[a,b] if x['dy'] else {}
            x.update(source=rows[i]['doc'], split=rows[i]['split'],
                     evidence='/'.join(rows[k]['evidence'] for k in (i,j)),
                     support='/'.join(decisions.get(k,{}).get('grade','-') for k in (i,j)),
                     archived_degree='/'.join(rows[k]['degree'] or 'unknown' for k in (i,j)),
                     **{m:pair.get(m,'') for m in ('school','track','department','detail',*MODELS)})
            if pair:
                judged.append(x)
        assert len(judged)==t['discordant']
        assert {(x['L_id'],x['R_id']) if x['dy']==1 else (x['R_id'],x['L_id']) for x in judged}=={
            (a,b) for a,b in pairs if a in events and b in events and events[a]['side']!=events[b]['side']}
        if v=='legacy_all':
            assert (t['events'],t['pairs'],len(judged),sum(x['track']=='weak' for x in judged))==(231,336,115,26)
        # Full row outputs for baseline and primary comparisons. Keep sensitivity scores compact.
        if v in ('legacy_all','legacy','by_host','named','explicit','explicit_core','include_data','include_crypto'):
            cross.extend(new)
        subsets = {'all':judged}
        if v in ('legacy_all','legacy','by_host','named','explicit','explicit_core'):
            for k in ('evidence','support','school','track','department','detail','source'):
                for value in sorted({x[k] for x in judged}):
                    subsets[k+'='+value] = [x for x in judged if x[k]==value]
        rank.extend(rank_row(v,key,sel,m) for key,sel in subsets.items() for m in MODELS)
    overlap = []
    def selected_pairs(view):
        return {frozenset((x['L_id'],x['R_id'])):x for x in cross if x['view']==view and x['dy']}
    for a,b in [('legacy','named'),('by_host','named'),('named','explicit'),('named','include_data')]:
        l,r = selected_pairs(a),selected_pairs(b)
        for part,keys in [('retained',l.keys()&r.keys()),('removed',l.keys()-r.keys()),('added',r.keys()-l.keys())]:
            if part=='retained':
                assert all(l[k][m]==r[k][m] for k in keys for m in MODELS)
            group=[x for k,x in (r if part=='added' else l).items() if k in keys]
            overlap.extend(rank_row(a+'_to_'+b,part,group,m) for m in MODELS)
    screen.write(out/'pair_change.csv',overlap)
    screen.write(out/'pairs.csv',cross)
    screen.write(out/'rank.csv',rank)
    screen.write(out/'seasons.csv',strata)
    screen.write(out/'comparisons.csv',totals)
    return strata,totals,cross


def decompose(strata, totals, out):
    by_view = defaultdict(dict)
    for a in strata:
        by_view[a['view']][a['person'],a['stage']]=a
    avg = {t['view']:t['person_delta'] for t in totals}
    contrib, breakdown = [], []
    for a,b in [('legacy','named'),('by_host','named'),('named','explicit'),('named','include_data')]:
        x,y = by_view[a],by_view[b]
        parts = {k:0.0 for k in ('exit','common_change','entry')}
        for p,s in sorted(set(x)|set(y)):
            l,r=x.get((p,s),{}),y.get((p,s),{})
            step = 'common_change' if l and r else 'entry' if r else 'exit'
            def weight(g,item):
                if not item:
                    return 0
                return 1/(len({u for u,_ in g})*sum(u==p for u,_ in g))
            wl,wr=weight(x,l),weight(y,r)
            change=wr*r.get('delta',0)-wl*l.get('delta',0)
            parts[step]+=change
            contrib.append(dict(before=a,after=b,person=p,stage=s,source=(l or r)['source'],part=step,
                                old_delta=l.get('delta',''),new_delta=r.get('delta',''),
                                old_weight=wl,new_weight=wr,weighted_change=change))
        assert abs(sum(parts.values())-(avg[b]-avg[a]))<1e-12
        # Also decompose via a common population. Its weights are reset for each subcomparison.
        common=set(x)&set(y)
        def restricted(g):
            people=defaultdict(list)
            for p,s in sorted(common):
                people[p].append(g[p,s]['delta'])
            return mean(map(mean,people.values()))
        u,v=restricted(x),restricted(y)
        breakdown.append(dict(before=a,after=b,old=avg[a],new=avg[b],delta=avg[b]-avg[a],
                              common_people=len({p for p,_ in common}),common_seasons=len(common),
                              exit_seasons=len(x)-len(common),entry_seasons=len(y)-len(common),
                              common_old=u,common_new=v,exit_reweight=u-avg[a],
                              change_common=v-u,entry_reweight=avg[b]-v,
                              **{'full_weight_'+k:t for k,t in parts.items()}))
    screen.write(out/'contributions.csv',contrib)
    screen.write(out/'decomposition.csv',breakdown)


def local_check(d, pairs, out):
    # The endpoints here are participation opportunities at named units, not confirmed majors.
    strata = [('Tsinghua_2027_summer','Q25','Q26'), ('Tsinghua_2027_summer','R124','R122'),
              ('Tsinghua_2027_summer','F144','F145'), ('RUC_July_pre','F116','F123'),
              ('RUC_July_pre','F117','F123'), ('Fudan_pre_same_degree','R310','R311'),
              ('Fudan_pre_switched','R266','R265')]
    results=[]
    for target,left,right in strata:
        a,b = app(left),app(right)
        assert d[a]['source']==d[b]['source']
        u,v=d[a]['entry'],d[b]['entry']
        diff='' if '?' in (u,v) else int(u)-int(v)
        p = pairs[a,b] if diff==1 else pairs[b,a] if diff==-1 else {}
        results.append(dict(target=target,source=d[a]['source'],left=a,right=b,left_y=u,right_y=v,
                            delta=diff, **{m:p.get(m,'') for m in ('split','school','track',*MODELS)}))
    assert [x['delta'] for x in results[:3]]==[-1,1,'']
    screen.write(out/'local_pairs.csv',results)
    cases = []
    for a,b in product([0,1],repeat=2):
        ys = [(int(r['left_y']),int(r['right_y'])) for r in results[:2]]+[(a,b)]
        cases.append(dict(unknown_source=UNKNOWN,if_CAI=a,if_stats=b,n=len(ys),
                          mean_difference=mean(i-j for i,j in ys),discordant=sum(i!=j for i,j in ys)))
    screen.write(out/'unknown_sensitivity.csv',cases)


def main(out):
    out.mkdir(parents=True,exist_ok=False)
    version = {str(p.relative_to(ROOT)):screen.digest(p) for p in FILES}
    fixed = json.loads((HERE.parent/'first/run/sources.json').read_text(encoding='utf8'))
    assert all(screen.digest(ROOT/k)==v for k,v in fixed.items())
    rows = screen.index(INV)
    assert list(rows.values())==[{k:str(v) for k,v in r.items()} for r in screen.screen()]
    decisions=review(rows,out)
    codes,duals=views(rows,decisions)
    record_decisions(rows,decisions,codes,duals,out)
    pairs=background(rows)
    strata,totals,_ = evaluate(duals,rows,decisions,pairs,out)
    decompose(strata,totals,out)
    local_check(decisions,pairs,out)
    followup=feedback.run(screen,measure,app,rows,decisions,duals,out)
    screen.save(out/'inputs.json',dict(version='9ae357c845c2cc24ab9ab93e7d4b476b9e7ee854',sha256=version,
                                      screen_hashes=fixed,query_ai=AI,query_stats=STATS,read_cases=CANDIDATE,
                                      query_extra=UNKNOWN,feedback=followup,review_entries=len(decisions)))
    for t in totals[:5]:
        print(t['view'], t['people'], t['stages'], t['events'], t['person_delta'],t['discordant'])


if __name__=='__main__':
    main(Path(sys.argv[1]))
