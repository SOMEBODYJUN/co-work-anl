"""Run python3 diagnostic.py [path-to-repository]. No changes to source files."""
import ast, collections, csv, hashlib, json, re, sqlite3, sys
from pathlib import Path
OUT = Path(__file__).resolve().parent
R = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else OUT.parents[1]/'input/repository'
A = R/'research/A/20261212_language_study'
B = R/'research/B/20261213_quant_study'
dat = {}
def loadjl(path):
    with path.open(encoding='utf-8-sig') as f: return [json.loads(x) for x in f if x.strip()]
def text(path):return path.read_text(encoding='utf-8-sig')
def table(path):
    with path.open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
def sha(x): return hashlib.sha256(x.encode()).hexdigest()
arts=loadjl(R/'data/sources/articles.jsonl')
comms=loadjl(R/'data/sources/comments.jsonl')
articles={a['source_id']:a for a in arts}
thread=collections.defaultdict(list)
for c in comms:thread[c['thread_id']].append(c)
# Reconstruct exact source union/exposure/size restrictions of A/tools/select_materials.py.
parent={a['source_id']:a['source_id'] for a in arts}
def find(x):
    while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
    return x
def union(a,b):parent[find(a)]=find(b)
keys={};mcounts=collections.Counter()
for a in arts:
    sid=a['source_id'];m=json.loads(a['meta']) if isinstance(a.get('meta'),str) else a.get('meta',{})
    mcounts[(type(a['meta']).__name__,type(m).__name__,bool(m.get('author_key_hash')))]+=1
    kk=[('text',sha(re.sub(r'\s+','',a['text'])))] if a['text'].strip() else []
    if m.get('author_key_hash'):kk.append(('author',str(m.get('platform')),m['author_key_hash']))
    for k in kk:
        if k in keys:union(sid,keys[k])
        else:keys[k]=sid
known=set()
for base in ['research/A','research/knowledge_transfer','research/synthesis','prompts/history','verification']:
    for p in (R/base).rglob('*'):
        if p.suffix in ['.md','.json','.jsonl','.csv'] and A not in p.parents:
            known.update(re.findall(r'(?:ZH|XH|TI)-[A-F0-9]{10}',p.read_text(errors='replace')))
exposed={find(s) for s in known if s in parent}
pool=[a for a in arts if find(a['source_id']) not in exposed and len(a['text'])>=35]
materials=json.loads(text(A/'protocol/materials.json'))
assert len(exposed)==materials['excluded_exposed_families'] and len(known)==materials['historically_referenced_ids']
sel={m['source_id']:m['phase'] for m in materials['materials']}
assert set(sel).issubset({a['source_id'] for a in pool})
assert len({find(s) for s in sel})==72
assert all(find(m['source_id'])==m['family'] for m in materials['materials'])
# Proxies for candidate retrieval only. Never assign an event label or negative from keyword absence.
cand={x['source_id']:x for x in table(B/'semantic/candidate_index.csv') if x['kind']=='article'}
def matches(a):
    s=a['text']; c=cand[a['source_id']]
    p={'long':len(s)>=3000,'has_comment':len(thread[a['thread_id']])>0,
       'camp_word':bool(re.search('入营|参营|优营|夏令营|预推免',s)),
       'two_period_words':bool(re.search('夏令营|夏营',s) and re.search('预推免|预推|九推',s)),
       'long_and_two_period_words':len(s)>=3000 and bool(re.search('夏令营|夏营',s) and re.search('预推免|预推|九推',s)),
       'B_schedule_release':int(c['schedule_release'])==1,'B_option_release':int(c['option_release'])==1,
       'B_language_and_rank':int(c['language'])==int(c['rank'])==1,
       'B_rank_lang_research_condition':all(c[k]=='1' for k in ['rank','language','research','condition']),
       'many_outcome_mentions':len(re.findall('入营|优营|参营|入面|候补|未入|被拒|没进|放弃|拿到|没去',s))>=8}
    return p
def describe(lst):
    return dict(N=len(lst),families=len({find(a['source_id']) for a in lst}),median_body_chars=__import__('statistics').median(len(a['text']) for a in lst),total_comments=sum(len(thread[a['thread_id']]) for a in lst),**{k:sum(matches(a)[k] for a in lst) for k in matches(lst[0])})
dat['metadata']={str(k):v for k,v in mcounts.items()}
dat['selection']={'corpus':describe(arts),'pool':describe(pool),'A72':describe([articles[s] for s in sel])}
for p in ['dev1','dev2','holdout']:
    dat['selection'][p]=describe([articles[s] for s in sel if sel[s]==p])
dat['alternative_pool_examples']=[dict(id=a['source_id'],family=find(a['source_id']),body_chars=len(a['text']),title=a['title']) for a in pool if matches(a)['long_and_two_period_words'] and matches(a)['many_outcome_mentions'] and find(a['source_id']) not in {find(s) for s in sel}]
# Literal alias sensitivity on B/semantic/scan.py's research and paper P_self screen
db=sqlite3.connect((R/'data/current/current_fusion.sqlite').as_uri()+'?mode=ro&immutable=1',uri=True);db.row_factory=sqlite3.Row
astree=ast.parse(text(B/'semantic/scan.py'))
d=ast.literal_eval(next(n for n in astree.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='FAMILY').value)
base={key:set(d[key].split()) for key in ('research','paper')}
add={'research':set('research_role research_participation research_experience research_experience_count research_join research_experience_group'.split()),'paper':set('publication publication_status paper_output'.split())}
facts=[dict(row) for row in db.execute("select * from facts where actor_kind='P' and mode='self_report' and source_quality='reported_source_not_independently_verified' and person_id is not null")]
entry={r[0] for r in db.execute('select distinct person_id from application_analysis_wide where include=1 and activity_entry_value=1')}
eps={r[0]:r[1:] for r in db.execute('select person_id,sum(include),sum(include*activity_entry_value) from application_analysis_wide group by 1')}
def counts(dictionary):
    result={}
    for name,rows in [('P_self',facts),('P_self_in_entry_groups',[f for f in facts if f['person_id'] in entry])]:
        out={}
        for level,fields in [('person',['person_id']),('person_exact_phase',['person_id','phase']),('same_application',['person_id','application_id'])]:
            domains={k:{tuple(f[l] for l in fields) for f in rows if f['feature'] in feats and all(f[l] and f[l] not in {'unknown','other_or_unknown'} for l in fields)} for k,feats in dictionary.items()}
            observed=domains['research'] & domains['paper']
            out[level]=dict(research=len(domains['research']),paper=len(domains['paper']),joint=len(observed),pair_keys=sorted(observed))
        result[name]=out
    return result
current=counts(base)
new=counts({k:base[k]|add[k] for k in base})
for r in table(B/'semantic/joint_coverage.csv'):
    if r['scope'] in current and r['family_left']=='research' and r['family_right']=='paper':
        o=current[r['scope']][r['level']]
        assert (o['research'],o['paper'],o['joint'])==tuple(int(r[k]) for k in ('left_units','right_units','shared_units'))
dat['alias_sensitivity']={'added_candidate_features':{k:sorted(v) for k,v in add.items()},'current':current,'alternative':new}
dat['alias_evidence']=[]
for pid, in new['P_self']['person']['pair_keys']:
    ids=[f['fact_id'] for f in facts if f['person_id']==pid and any(f['feature'] in base[k]|add[k] for k in base)]
    details=[]
    for fid in ids:
        for doc,feat,phase,quote,ok,v,i,j,eid in db.execute("select e.source_id,f.feature,f.phase,e.quote,e.span_valid,f.value,e.start,e.end,e.evidence_id from facts f join evidence e on e.owner_type='fact' and e.owner_id=f.fact_id where f.fact_id=?",(fid,)):
            assert ok and quote == articles[doc]['text'][i:j],(doc,quote)
            details.append(dict(source_id=doc,source_sha=articles[doc]['sha'],feature=feat,phase=phase,fact_id=fid,evidence_id=eid,value=v,quote=quote,start=i,end=j))
    dat['alias_evidence'].append(dict(pid=pid,entry_rows_and_positives=eps.get(pid),records=details))
dat['alias_sensitivity']['current_features']={k:sorted(v) for k,v in base.items()}
notes={
'M01-A-v0.2:ZH-2515DC369B:P001':'两段CV科研经历和“成果：无”。须结合另段“没有论文劣势明显”。成果包括什么应单核。',
'M01-A-v0.2:ZH-7D06E30BB2:P001':'跨文，具身实习项目组和图像生成论文。作者候选相同也不等于同一项目或同一时点。',
'M01-B-v0.1:P00042':'作者称无论文，并在预推面试回答未参加科研。保留双否定，不能扩大到所有早期提交时点。',
'M01-B-v0.1:P00124':'大三上并行多项任务和A刊大修二审。同学期不够连接项目与论文，待审也不保证接收。',
'M02-A-v0.1:01-0001':'实验室打杂未出成果，另列专利授权和A会在投。不能把专利当作论文或把论文归到打杂经历。',
'R01:N74:main':'项目负责人的角色贯穿周期，论文状态在夏令营与预推不同。不得回填。',
'XH-6CDAE4E230:P001':'原表唯一交集。自发探索且没发论文，无发表仍有行动。',
'ZH-19D7910EDB:P001':'PJLab经历无成果，同时有一作A。须验证二者来源及时点，不能直连。'
}
for item in dat['alias_evidence']:
    item['caveat']=notes[item['pid']]
    for r in item['records']:
        r['screen']='base' if any(r['feature'] in feats for feats in base.values()) else 'added'
terms=ast.literal_eval(next(n for n in astree.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='TERMS').value)
assert len(cand)==len(articles)==2234
for sid,a in articles.items():
    for k,pat in terms.items():assert int(cand[sid][k])==int(bool(re.search(pat,a['text']))),(sid,k)
dat['screen_definitions']={'scope':'data/sources/articles.jsonl, text only, re.search default, char offsets [start,end). Post hoc retrieval signals, no event labels.',
'B_rank_lang_research_condition':{k:terms[k] for k in ['rank','language','research','condition']},
'long_and_two_period_words':{'length_at_least':3000,'period1':'夏令营|夏营','period2':'预推免|预推|九推'}}
flags=('B_rank_lang_research_condition','long_and_two_period_words')
dat['pool_screen_matches']={k:[a['source_id'] for a in pool if matches(a)[k]] for k in flags}
dat['selected_screen_matches']={k:[sid for sid in sel if matches(articles[sid])[k]] for k in flags}
dat['pool_both_screen_ids']=sorted(set.intersection(*(set(dat['pool_screen_matches'][k]) for k in flags)))
dat['validated_candidates']=[]
examples={
'ZH-230F05FA6A':(['科研：完全无，连经历都没有','优营是在7.24拿到的','也就没有继续套其他学校老师以及报名夏令营/预推免了','后续等我认为这个老师实际上并不太合适的时候已经是八月中旬了','最后经过斟酌放弃了该offer','等入了北航计院的预推免以后才开始抱佛脚拼命复习','我刚好19面完北航就可以高铁跑路回南京20面南航'],'早期优营后停止部分搜索，放弃后重启，19日与20日两地连续面试。核对机会、准备和出行顺序。'),
'ZH-6554E2D8FE':(['绩点排名：3/250','大三上六级是445，后来8月份预推免之后是498','六级成绩更新为498，开始了我的广泛海投','老师对我很满意，被学院筛被拒','最终去面试的仅有北京交通大学和北京邮电大学','最后拒绝了北交去了北邮'],'六级更新前后时点存在张力。老师肯定和学院初筛分立，概述的面试还需下钻到北交机试。'),
'ZH-8B75F9CD9C':(['必修绩点8%，综合排名6%','无论文，六级613','只入了吉大的','收到初审通过的短信后','最后连复试通知都不给你发','在老师的推荐下我成功进了面试','天大也没给我发复试通过承诺书'],'西交初审短信、后续复试通知和天大老师推荐、面试、正式承诺逐层核对。'),
'ZH-992DC141D0':(['北深cs（无效力）','七月份的时候给我推荐到了夏令营','清华效率很高，第二天早上就出结果了，下午本校的推免资格也出来了','放掉了本校的预推免，北深的预推免'],'活动正式效力和认识老师分开。接收方结果、本校资格和本人释放备选的先后。'),
'ZH-E692CDE540':(['上岸厦门大学，研究方向是医疗检测机器人','第二天面试了三轮，叫实验室轮换','第三天应该是真正意义上的考核面试','争取通过六级','来源公众号：新祥旭北京考研'],'转载文。三轮轮换与第三天考核不能计为四次申请，六级建议不能当自己的成绩。')
}
for sid,(quotes,note) in examples.items():
    a=articles[sid]
    assert all(sid in dat['pool_screen_matches'][k] for k in flags) and find(sid) not in {find(s) for s in sel}
    spans=[]
    for q in quotes:
        i=a['text'].index(q)
        spans.append({'quote':q,'start':i,'end':i+len(q)})
    dat['validated_candidates'].append(dict(id=sid,source_sha=a['sha'],family=find(sid),title=a['title'],body_chars=len(a['text']),examples=spans,note=note))
db2=sqlite3.connect((R/'research/A/v5_p2/state/knowledge.sqlite').as_uri()+'?mode=ro&immutable=1',uri=True)
for name,conn,rel in [('V5',db2,'source'),('fusion',db,'source_documents')]:
    if 'meta' not in {r[1] for r in conn.execute('pragma table_info('+rel+')')}:continue
    cnt=collections.Counter()
    for sid,x in conn.execute('select source_id,meta from '+rel+' where kind="article"'):
        m=json.loads(x) if isinstance(x,str) else x
        cnt[str((type(x).__name__,type(m).__name__,bool(isinstance(m,dict) and m.get('author_key_hash'))))]+=1
    dat[name+'_metadata']=dict(cnt)
with (OUT/'diagnostic.json').open('w',encoding='utf8') as f: json.dump(dat,f,ensure_ascii=False,indent=2)
print(json.dumps({k:v for k,v in dat.items() if k!='alias_evidence'},ensure_ascii=False,indent=2))
