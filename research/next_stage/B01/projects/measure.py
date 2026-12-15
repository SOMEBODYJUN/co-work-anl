"""B01 retrospective comparison. Run with an empty output path. Standard library."""
import csv
import hashlib
import json
import sys
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
from statistics import mean
from subprocess import run

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OLD = ROOT / 'research/B/20261213_quant_study/joint_followup'
V1 = ROOT / 'research/B/20261214_restarted/project_conditions/v1'
PROBE = ROOT / 'plans/next_work_20261214/package/evidence/experiments/direction'
INPUT = dict(wide=ROOT/'data/current/application_analysis_wide.csv',
             ledger=OLD/'structure/transfer/results/ledger.csv', pairs=OLD/'conditional/results/pairs.csv',
             scores=OLD/'conditional/results/scores.csv', switches=OLD/'conditional/results/direction_switches.csv',
             matrix=V1/'results/matrix.csv', contrasts=V1/'results/contrasts.csv',
             oriented=V1/'results/paired_inputs.csv', sensitivity=V1/'results/sensitivity.csv',
             articles=ROOT/'data/sources/articles.jsonl', comments=ROOT/'data/sources/comments.jsonl')
SOURCES = [PROBE/'direction_probe.py', PROBE/'probe/direction_probe.json', PROBE/'probe/direction_strata.csv',
           V1/'compare.py', V1/'build.py', V1/'persons.psv', V1/'routes.psv',
           OLD/'conditional/src/entryconditional/run.py', OLD/'conditional/src/entryconditional/model.py']
X = 'M01-A-v0.2:XH-202B7AFE17:A056'
VIPL = 'R01-A0097'
FD = ('R01-A0265', 'R01-A0266')
BC = 'ZH-BC82B0150B'
LABEL = {'CS':'C','AI':'C','math':'M','stats':'M'}
REVIEW = {X:'M', FD[0]:'', FD[1]:''}
# Key is a real object in the 1229-row table, even when no outcome is known.
BC_EVIDENCE = {
    'SU:stats:summer': ('M','苏州大学（统计学 放弃',''),
    'DH:cs:summer': ('C','东华大学（计算机 学硕 优营）','东华大学：（计算机）形式'),
    'CCNU:cs:summer': ('C','华中师范大学（计算机 入营没及时进群视为放弃）',''),
    'CUG:cs:summer': ('C','中国地质大学（武汉）（计算机 专硕 优营）','中国地质大学：（计算机）1、英语自我介绍'),
    'SWJTU:stats:summer': ('M','西南交通大学（应用统计学 放弃',''),
    'SWJTU:cs:summer': ('C','后来又投了这个学校计算机未入营',''),
    'HNU:cs:pre': ('C','湖南大学（计算机~海群）','湖南大学-计算机1、英语自我介绍'),
    'NUAA:cs:pre': ('C','南航-计算机','南航计算机是否获得推免资格两个英语问题'),
    'HHU:cs:pre': ('C','河海大学-计算机（未参加）',''),
    'ZUEL:stats:pre': ('M','中南财-应统','中南财-应统没有问什么专业问题'),
    'JNU:cs:pre': ('C','暨南大学-计算机（未参加）',''),
    'CQU:stats:pre': ('M','重庆大学-应统','重庆大学-应统群面，两个问题'),
    'SHU:cs:pre': ('C','上海大学-计算机（未交材料）',''),
    'SU:cs:pre': ('C','苏州大学-计算机（机试过了，导师推荐制）','苏州大学：（计算机）老师面试'),
}
REVIEW.update({'R02:BC:'+k:v[0] for k,v in BC_EVIDENCE.items()})


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(name):
    with INPUT[name].open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def keyed(name, col):
    rows = read(name)
    index = {r[col]:r for r in rows}
    assert len(index) == len(rows)
    return index


def write(path, rows):
    with path.open('w', encoding='utf8', newline='') as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def raw(output, wide, matrix):
    docs, anchors = {}, []
    with INPUT['articles'].open(encoding='utf-8', newline='\n') as f:
        for n,line in enumerate(f,1):
            d = json.loads(line)
            docs[d['source_id']] = dict(line=n, **d)
    for m in matrix.values():
        d = docs[m['sid']]
        assert d['sha'] == m['sha'] and d['text'][int(m['start']):int(m['end'])] == m['quote']

    def anchor(key, phrase, role):
        sid, = json.loads(wide[key]['source_docs'])
        d = docs[sid]
        i = d['text'].index(phrase)
        anchors.append(dict(application_id=key, source=sid, line=d['line'], sha=d['sha'], role=role,
                            start=i, end=i+len(phrase), quote=phrase))
    for short, (_,q,p) in BC_EVIDENCE.items():
        key = 'R02:BC:'+short
        anchor(key,q,'list')
        if p:
            anchor(key,p,'participation')
    anchor(X,'预推免情况：\n入面：','stage')
    anchor(X,'被拒：\n复旦-数学国优计划','rejected_list')
    anchor(X,'北航-人工智能学院-数学','program')
    anchor(FD[0],'复旦大数据学院直博❌️（没入，遂改报下面的计智院）','failed_then_switched')
    anchor(FD[1],'复旦计智院专硕✅','replacement')
    anchor(FD[1],'9月8日晚上填志愿，1h动态志愿','later_choice')
    anchor(FD[1],'可以勾选愿意调剂方向、调剂硕博','later_switch_possible')
    anchor(VIPL,'中科院计算所VIPL直博（传统多模态）否 （霸面）是','two_routes')
    anchor(VIPL,'计算所VIPL组一个超级好老师打电话给我，霸面了（直接来考核，不用管入没入营）','separate_invitation')
    anchor(VIPL,'VIPL组考核分为笔试 + 机试 + 面试','assessment')
    anchor(VIPL,'老师给了计算所的直博offer','subsequent')
    write(output/'anchors.csv',anchors)
    comments = defaultdict(list)
    with INPUT['comments'].open(encoding='utf8', newline='\n') as f:
        for n,line in enumerate(f,1):
            c = json.loads(line)
            comments[c['thread_id']].append((n,len(c['text'])))
    threads = []
    for sid in sorted({r['source'] for r in anchors}|{'ZH-92B7F00D9A'}):
        d = docs[sid]
        threads.append(dict(source=sid, article_line=d['line'], article_chars=len(d['text']),
                            comment_lines='|'.join(str(x) for x,_ in comments[sid]),
                            comment_chars=sum(n for _,n in comments[sid]),sha=d['sha'],
                            disposition='same_author_key_only' if sid=='ZH-92B7F00D9A' else 'informed_full_text'))
    write(output/'reading.csv',threads)


def dual(candidates, left='C', right='M'):
    sides = defaultdict(set)
    for r in candidates.values():
        sides[r['person'],r['stage']].add(r['side'])
    return {k:r for k,r in candidates.items() if r['side'] in (left,right)
            and {left,right} <= sides[r['person'],r['stage']]}


def freeze(wide, ledger, output):
    assert {k for k,r in wide.items() if r['include']=='1'} == ledger.keys()
    assert {k for k,r in wide.items() if BC in r['source_docs']} == {'R02:BC:'+k for k in BC_EVIDENCE}
    base, patched, changes = {}, {}, []
    for k,r in wide.items():
        l = ledger.get(k,{})
        if l:
            assert r['activity_entry_value'] == l['y'] and r['person_id']==l['person_id']
        old = LABEL.get(r['direction'],'')
        new = REVIEW.get(k,old)
        used = l.get('used')=='True' and l['partition']=='development'
        if used:
            e = dict(person=r['person_id'], source=l['doc'], group=l['validation_group'], stage=l['stage'],
                     y=int(l['y']), evidence=l['evidence_level'])
            base[k] = dict(**e,side=old)
            patched[k] = dict(**e,side=new)
        if k in REVIEW or k==VIPL:
            changes.append(dict(application_id=k, phase=r['phase'],school=r['school'],unit=r['department'],
                                program=r['program'],degree=r['degree'],direction=r['direction'],
                                old=old,review=new,entry=r['activity_entry_value'],
                                evidence=r['evidence_level'],basis=r['endpoint_evidence'],
                                review_reason=('named_direction' if k.startswith('R02:BC:') else
                                               'math_over_unit' if k==X else 'sequential_unknown_program'
                                               if k in FD else 'regular_no_other_yes')))
    write(output/'review.csv',changes)
    a, b = dual(base), dual(patched)
    assert len(a)==231 and not any('B8404' in r['source'] for r in [*a.values(), *b.values()])
    rows = []
    for k,w in wide.items():
        l = ledger.get(k,{})
        def status(data,selected):
            if not l: return 'outside_ledger'
            if l['partition']!='development': return l['partition']
            if k not in data: return 'unused'
            if not data[k]['side']: return 'no_side'
            return 'dual' if k in selected else 'one_side'
        rows.append(dict(application_id=k, source_docs=w['source_docs'],person=w['person_id'],
                         group=l.get('validation_group',''), stage=l.get('stage',''),phase=w['phase'],
                         school=w['school'],campus=w['campus'],unit=w['department'],program=w['program'],
                         degree=w['degree'],direction=w['direction'],basis=w['evidence_level'],
                         entry=w['activity_entry_value'],include=w['include'],reason=w['endpoint_reason'],
                         old_side=base.get(k,{}).get('side',''),old=status(base,a),
                         new_side=patched.get(k,{}).get('side',''),local=status(patched,b)))
    write(output/'scope_1229.csv',rows)
    return dict(old=a, bc_only=dual({k:r if r['source']!=BC else patched[k] for k,r in base.items()}),
                x_only=dual({**base,X:patched[X]}), fd_only=dual({**base,**{k:patched[k] for k in FD}}),
                local=b, local_regular_vipl={**b,VIPL:dict(b[VIPL],y=0)})


def units(matrix, output):
    # Equivalent to compare.py:eligible, with explicit mutually exclusive exclusion reasons.
    scope, scenarios = [], {}
    for view in ['units','no_link','explicit_ai']:
        eligible,reason = {},{}
        for k,r in matrix.items():
            flags=r['flags']
            side = r['unit']
            if view=='explicit_ai':
                side='A' if 'T' in flags else 'G' if side=='G' else ''
            why = ('mixed_phase' if r['phase'] not in ('summer','pre') else
                   'unresolved' if 'q' in flags or not r['entry'] else
                   'visit' if 'v' in flags else 'linked' if view=='no_link' and 'l' in flags else
                   'no_side' if side not in ('A','G') else '')
            reason[k]=why
            if not why:
                eligible[k]=dict(person=r['sid'], source=r['sid'], group=r['family'],stage=r['phase'],
                                 side=side,y=int(r['entry']),evidence=flags)
        chosen=dual(eligible,'A','G')
        for k,m in matrix.items():
            if view=='units':
                scope.append(dict(m, disposition=reason[k] or ('dual' if k in chosen else 'one_side')))
        scenarios[view]=chosen
    write(output/'scope_299.csv',scope)
    assert len({r['sid'] for r in matrix.values()})==len({r['family'] for r in matrix.values()})==16
    return scenarios


def groups(events):
    g=defaultdict(list)
    for key,r in events.items():
        g[r['person'],r['stage']].append(key)
    return g


def extract(events, selected):
    return {k:r for k,r in events.items() if (r['person'],r['stage']) in selected}


def summarize(name, data, left, strata, pairs):
    by_person = defaultdict(list)
    start=len(strata)
    for (p,s),keys in sorted(groups(data).items()):
        a,b=([k for k in keys if (data[k]['side']==left)==flag] for flag in (True,False))
        u,v=(sum(data[k]['y'] for k in t) for t in (a,b))
        dy=u/len(a)-v/len(b)
        by_person[p].append(dy)
        source,={data[k]['source'] for k in keys}
        group,={data[k]['group'] for k in keys}
        strata.append(dict(view=name,person=p,stage=s,source=source,group=group,
                           L=len(a),R=len(b),L_enter=u,R_enter=v,delta=dy,
                           L_wins=u*(len(b)-v),R_wins=v*(len(a)-u),pairs=len(a)*len(b),
                           L_ids='|'.join(a),R_ids='|'.join(b)))
        if pairs is not None:
            for i,j in product(a,b):
                pairs.append(dict(view=name,person=p,stage=s,group=group,L_id=i,R_id=j,
                                  L_y=data[i]['y'],R_y=data[j]['y'],dy=data[i]['y']-data[j]['y']))
    part=strata[start:]
    assert part
    people={p:mean(v) for p,v in by_person.items()}
    drop={p:mean(v for q,v in people.items() if q!=p) for p in people if len(people)>1}
    for r in part:
        r.update(person_delta=people[r['person']],drop_delta=drop.get(r['person'],''))
    totals={k:sum(r[k] for r in part) for k in ('L','R','L_enter','R_enter','L_wins','R_wins','pairs')}
    discordant=[r for r in part if r['L_wins']+r['R_wins']]
    return dict(view=name, left=left, sources=len({r['source'] for r in part}),people=len(people),
                groups=len({r['group'] for r in part}),stages=len(part),events=len(data),**totals,
                discordant=totals['L_wins']+totals['R_wins'],rank_stages=len(discordant),
                rank_people=len({r['person'] for r in discordant}),
                event_delta=totals['L_enter']/totals['L']-totals['R_enter']/totals['R'],
                person_delta=mean(people.values()),drop_min=min(drop.values(),default=''),
                drop_max=max(drop.values(),default=''))


def rank(output, data, expected):
    scores=keyed('scores','application_id')
    rows=[]
    dev=[r for r in read('pairs') if r['partition']=='development']
    for r in dev:
        i,j=r['positive'],r['negative']
        if i not in data or j not in data: continue
        a,b=data[i],data[j]
        for k,t,y in [(i,a,1),(j,b,0)]:
            x=scores[k]
            assert x['split']==r['split'] and x['person_id']==r['person_id']==t['person']
            assert x['stage']==r['stage']==t['stage'] and x['validation_group']==t['group']==r['validation_group']
            assert int(x['y'])==t['y']==y and LABEL[x['direction']]==t['side']
        rows.append(dict(**r,cross=int(a['side']!=b['side']),pos_tier=a['evidence'],neg_tier=b['evidence']))
    cross=[r for r in rows if r['cross']]
    weak=[r for r in cross if r['track']=='weak']
    assert (len(dev),len(rows),len(cross),len(weak))==(1502,571,115,26)
    assert {(r['positive'],r['negative']) for r in cross}=={
        (r['L_id'],r['R_id']) if r['dy']==1 else (r['R_id'],r['L_id'])
        for r in expected if r['view']=='old' and r['dy']}
    write(output/'frozen_pairs.csv',rows)
    results=[]
    for scope,sel in [('all_cross',cross),('track_weak',weak)]:
        for model in ['prior_project','conditional_track']:
            g=defaultdict(list)
            for r in sel:
                g[r['person_id'],r['stage']].append(float(r[model]))
            people=defaultdict(list)
            for (p,s),v in g.items(): people[p].append(mean(v))
            results.append(dict(scope=scope,model=model,people=len(people),stages=len(g),pairs=len(sel),
                                ties=sum(float(r[model])==.5 for r in sel),
                                pair_weight=mean(float(r[model]) for r in sel),
                                person_weight=mean(map(mean,people.values()))))
    write(output/'frozen_rank.csv',results)


def main(out):
    out.mkdir(parents=True,exist_ok=False)
    manifest={str(p.relative_to(ROOT)):digest(p) for p in list(INPUT.values())+SOURCES}
    (out/'inputs.json').write_text(json.dumps(manifest,indent=2)+'\n')
    if (HERE/'matrices/inputs.json').exists():
        assert manifest==json.loads((HERE/'matrices/inputs.json').read_text())
    run([sys.executable,'-B',str(PROBE/'direction_probe.py'),str(ROOT),str(out/'probe')],check=True)
    for f in (PROBE/'probe').iterdir():
        assert f.read_bytes()==(out/'probe'/f.name).read_bytes()
    wide=keyed('wide','application_id')
    matrix=keyed('matrix','route')
    raw(out,wide,matrix)
    old=freeze(wide,keyed('ledger','application_id'),out)
    projects=units(matrix,out)
    strata,pairs,totals=[],[],[]
    for v,d in old.items():
        totals.append(summarize(v,d,'C',strata,pairs if v in ('old','local','local_regular_vipl') else None))
    common=groups(old['old']).keys() & groups(old['local']).keys()
    for v in ('old','local'):
        totals.append(summarize(v+'_common',extract(old[v],common),'C',strata,None))
    for v,d in projects.items():
        totals.append(summarize(v,d,'A',strata,pairs))
        for panel in ['development','extension']:
            for major in ('M','C'):
                part={k:r for k,r in d.items() if matrix[k]['panel']==panel and matrix[k]['major']==major}
                if part:
                    name=f'{v}_{panel}_{major}'
                    result=summarize(name,part,'A',strata,None)
                    totals.append(result)
                    ref,=[r for r in read('sensitivity') if r['view']==v and r['panel']==panel and r['major']==major]
                    assert abs(result['person_delta']-float(ref['delta']))<1e-12
                    assert result['pairs']==int(ref['pairs']) and result['discordant']==int(ref['discordant'])
    for r in read('contrasts'):
        if r['view'] in projects:
            row,=[t for t in strata if t['view']==r['view'] and t['person']==r['sid'] and t['stage']==r['phase']]
            assert abs(row['delta']-float(r['delta']))<1e-12
    assert {(r['L_id'],r['R_id'],int(r['dy']>0)) for r in pairs if r['view']=='units' and r['dy']}=={
        (r['A_id'],r['G_id'],int(r['y'])) for r in read('oriented')}
    rank(out,old['old'],pairs)
    write(out/'strata.csv',strata)
    write(out/'cross_pairs.csv',pairs)
    write(out/'units_and_coverage.csv',totals)


if __name__=='__main__':
    main(Path(sys.argv[1]))
