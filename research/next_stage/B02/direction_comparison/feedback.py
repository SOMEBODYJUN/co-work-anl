"""Follow up the data-science and field-boundary sensitivity in reported lists."""
from collections import defaultdict
import json
import re

DY = 'ZH-1526FB067A'
TEST = ['XH-F53DC0FE51','XH-71ED6BBC67','XH-A5408664E7']
PATTERNS = ('应用统计|应统|计算数学','计算机|CS|AI|人工智能','入营|入面|初审|预推')
SUPPLEMENT = [
    ('中科院计算所✅️鸽鸽春闱计划','U','C','online_research_declined'),
    ('深圳河套学院（深源第一批）✅️鸽鸽','U','O','declined'),
    ('浙大AI院✅️✅️✅️','U','C','summer_internship'),
    ('南大cs✅️鸽鸽要线上科研','S','C','online_research_declined'),
    ('上海AI Lab✅️✅️✅️今年入营强弱结合','U','C','joint_route')
]
EXTRA = [
    (TEST[0],'8月27号面试（应统专硕）','Identifies a Fudan programme, not the field submitted by R311.'),
    (TEST[0],'计算机部分抽题我抽到一道用C语言写的简单算法题','Exam content, not a second application.'),
    (TEST[1],'考试内容招生人数也不大一样，只能报一个','Question on possible programmes.'),
    (TEST[2],'总结了一下身边的一些数学er跨保去向','Group examples, not a single application list.'),
    (TEST[2]+':comment-0004','计算机只入了中山，人工智能只入了吉大','Comment alone supplies neither matched field nor season.')
]


def run(screen, measure, app, rows, decisions, views, out):
    sources = {}
    lines = {}
    comments = defaultdict(list)
    for what in ('articles','comments'):
        with screen.FILES[what].open(encoding='utf8',newline='\n') as f:
            for n,line in enumerate(f,1):
                item=json.loads(line)
                sid=item['source_id']
                sources[sid]=item
                lines[sid]=n
                if what=='comments':
                    comments[item['thread_id']].append(n)

    def evidence(sid,q):
        item=sources[sid]
        i=item['text'].index(q)
        return dict(source=sid,line=lines[sid],start=i,end=i+len(q),quote=q,sha=item['sha'])

    seen={x['doc'] for x in rows.values() if x['candidate']=='1'}
    hits=[]
    for sid,item in sources.items():
        if item['kind']=='article' and sid not in seen and all(re.search(p,item['text']) for p in PATTERNS):
            hits.append(dict(source=sid,title=item['title'],chars=len(item['text']),
                             selected=int(sid in TEST), comments='|'.join(map(str,comments[sid]))))
    assert set(TEST)<={x['source'] for x in hits}
    screen.write(out/'external_candidates.csv',hits)
    screen.write(out/'boundary_evidence.csv',[dict(**evidence(s,q),use=u) for s,q,u in EXTRA])
    # Reference only the route in v1. A missing wide ID is not backfilled with a guessed ID.
    v1={int(r['start']):r for r in screen.table(screen.FILES['units']) if r['sid']==DY and r['phase']=='summer'}
    listed=[]
    for i,d in decisions.items():
        if d['source']==DY and rows[i]['stage']=='summer':
            listed.append(dict(**evidence(DY,d['anchor']),application_id=i,grade=d['grade'],area=d['area'],
                               entry=int(d['entry']),status=rows[i]['status'],notes=d['notes']))
    for q,grade,area,notes in SUPPLEMENT:
        i='R01-A0134' if '上海AI Lab' in q else ''
        if i:
            assert rows[i]['status']=='outside' and rows[i]['y']=='1'
        listed.append(dict(**evidence(DY,q),application_id=i,grade=grade,area=area,
                           entry=1,status='outside' if i else 'not_linked_to_wide',notes=notes))
    assert len(listed)==15 and sum(o['entry'] for o in listed)==11
    for o in listed:
        route=v1.get(o['start'])
        o['route_v1']=route['route'] if route else ''
        if route:
            assert sources[DY]['text'][o['start']:int(route['end'])]==route['quote']
            assert int(route['entry'])==o['entry']
    assert len(v1)==sum(bool(o['route_v1']) for o in listed)
    screen.write(out/'summer_1526.csv',sorted(listed,key=lambda x:x['start']))
    nju, = [o for o in listed if o['grade']=='S' and not o['application_id']]
    assert nju['route_v1'] and nju['area']=='C' and nju['entry']==1
    results=[]
    for v in ('named','include_data','include_both'):
        for supplement in (0,1):
            events=dict(views[v])
            ref=events.get(app('R135'))
            if ref and supplement:
                events[nju['route_v1']]={**ref,'y':nju['entry'],'side':nju['area']}
            # Nothing else in the five omissions meets the PS field rule.
            strata=[]
            t=measure.summarize(v,events,'C',strata,None)
            r=next((s for s in strata if s['source']==DY),{})
            results.append(dict(restore_nju=supplement,actual_additions=int(ref is not None and supplement),
                                summer_1526_delta=r.get('delta',''),**t))
    screen.write(out/'feedback.csv',results)
    return dict(patterns=PATTERNS,candidates=len(hits),full_text=TEST)
