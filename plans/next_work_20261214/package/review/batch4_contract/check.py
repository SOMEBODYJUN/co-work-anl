"""Independent read-only contract exercise. No live claims. Use python3 -B check.py REPO PLAN EVIDENCE_DIR NEW_DIR"""
import csv,json,sys,re,random,hashlib,copy,collections,math
from pathlib import Path
R,P,F,O=map(lambda x: Path(x).resolve(),sys.argv[1:])
O.mkdir()
A=R/'research/A/20261212_language_study'
B=R/'research/B/20261213_quant_study'
def tab(p):
    with p.open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
def j(p):return json.loads(p.read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,d):
    with (O/n).open('x') as f:json.dump(d,f,ensure_ascii=False,indent=2)
def persist(rows,p):
    with (O/p).open('x',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
rows=tab(P/'TASK_CLAIMS.csv')
index=j(P/'TASK_INDEX.json')
def category(i):return i['task_id'].split('_')[0]
ids=[x['task_id'] for x in rows]
assert len(ids)==len(set(ids))==len(index)==15
assert len(set(map(category,rows)))==13
assert [x['task_id'] for x in rows if x['status']=='ready']==['C00']
assert sum(x['status']=='queued' for x in rows)==14
assert all(all(x[k]==v for k,v in y.items()) and not any(v for k,v in x.items() if k not in y) for x,y in zip(rows,index))
assert set(map(category,rows))==set(re.findall(r'^\| ([ABCG]\d+) \|',(P/'ACCEPTANCE.md').read_text(),re.M))
assert all((P/p).is_file() for x in rows for p in x['prompts'].split('; '))
history=tab(P/'evidence/history/history_trace.csv')
historical=[x for x in history if x['source']=='SHARED_CONTEXT_v1.md']
assert len(historical)==7 and all(x['classification']=='撤回' for x in history if x['id'] in ['H020','H094'])
for x in historical:
    p=P/'archive/design'/x['source']
    assert sha(p)==x['source_sha256'] and p.read_text().split('\n')[int(x['lines'])-1]
save('ledger.json',dict(initial_csv_sha=sha(P/'TASK_CLAIMS.csv'),index_sha=sha(P/'TASK_INDEX.json'),ids=ids,classes=13,matching_initial_fields=list(index[0]),all_remaining_fields_empty=True,all_prompt_paths_exist=True,acceptance_rows=13,archive_routed=[x['id'] for x in historical],missing_from_P_root=not (P/'SHARED_CONTEXT_v1.md').exists(),withdrawn=[x['id'] for x in history if x['classification']=='撤回']))
def m(k):return next(x for x in rows if x['task_id']==k)
def dispatch(p):return {'path':str(p),'sha256':sha(p)}
first=F
# Reproduce the dispatch example's actual scope, without treating old-score replay as semantic new selection.
directions=tab(F/'direction/direction_strata.csv')
def eligible(d):
    return {v for x in d for c in ('math_ids','cs_ids') for v in x[c].split('|') if v}
orig=[x for x in directions if x['scenario']=='original']
orig_ids,union=eligible(orig),eligible(directions)
ledger=tab(B/'joint_followup/structure/transfer/results/ledger.csv')
used=[x for x in ledger if x['used']=='True' and x['partition']=='development']
bc={x['application_id'] for x in used if x['doc']=='ZH-BC82B0150B' and x['stage']=='pre' and x['program'] and not x['direction']}
assert len(bc)==5 and all(k not in union for k in bc)
assert len(used)==684 and len(orig_ids)==231 and len(orig)==23
assert bc==set(j(F/'target-checks/direction_check.json')['matched_bc_pre_ids'])
wide={x['application_id']:x for x in tab(R/'data/current/application_analysis_wide.csv')}
assert all(k in wide for k in bc)
save('b02.json',dict(diagnostic_only=True,ledger_rows=len(ledger),used_development=len(used),with_contrast=sum(bool(x['contrast']) for x in used),original_strata=len(orig),original_ids=len(orig_ids),all_scenarios_union=len(union),missing_from_original_used_dev=len({x['application_id'] for x in used}-orig_ids),bc_pre_in_old_output=sorted(bc&union),bc_pre_before_selection=sorted(bc),bc_found_in_wide=True,actual_replay_inputs=j(F/'direction/direction_probe.json')['inputs'],required_auxiliary_not_named='joint_followup/conditional/results/direction_switches.csv'))
# Actual isolated and guided tests.
geo=j(F/'term_search.stdout')
near=j(F/'near_search.stdout')
thread=j(F/'term_read.stdout')
assert geo['origin']==near['origin']=='guided' and geo['hits'][1]['thread_id']==thread['thread_id']=='ZH-01FABC8710'
assert (near['total_sources'],near['total_threads'])==(1067,737)
def src(f):
    with (R/'data/sources'/f).open('rb') as h:return [json.loads(line) for line in h]
a=src('articles.jsonl')
c=src('comments.jsonl')
expected=[r for r in a+c if r['thread_id']==thread['thread_id']]
assert [{k:r[k] for k in thread['documents'][0]} for r in expected]==thread['documents']
route=lambda key:j(F/(key+'.stdout'))['candidate_current_versions'][0]['routes'][0]['route_to_current']
assert route('P03')==['K1.1','K1.2'] and route('P09')==['K2.1']
save('calls_checked.json',dict(term_hits=[x['thread_id'] for x in geo['hits']],thread=thread['thread_id'],ordered_documents=[x['source_id'] for x in expected],matches_jsonl=True,near=[near['total_sources'],near['total_threads']],origin=geo['origin'],P03=route('P03'),P09=route('P09'),K2_consumer=j(F/'P09.stdout')['candidate_current_versions'][0]['consumer'],concurrent_parent_exercise=['两份建议都指向K1.1','甲先入K1.2','乙以K1.1为父需先对照K1.2重判，保留差异或另开分支，无权覆盖甲'],no_writeback=True))
# Family boundaries from repository A mask logic. Only mock resource planning.
art={x['source_id']:x for x in a}
parent={k:k for k in art}
def root(k):
    while k!=parent[k]:k=parent[k]
    return k
def merge(i,k):
    a,b=sorted([root(i),root(k)]);parent[b]=a
keys={};lens={};comments=collections.defaultdict(list)
for x in c:comments[x['thread_id']].append(x)
for i,x in art.items():
    meta=json.loads(x['meta']) if type(x['meta']) is str else x['meta']
    k=meta.get('platform'),meta.get('author_key_hash')
    if all(k):merge(i,keys.setdefault(k,i))
    if x['text'].strip():merge(i,keys.setdefault(re.sub(r'\s+','',x['text']),i))
    lens[i]=len(x['title'] or '')+len(x['text'])+sum(len(y['text']) for y in comments[i])
assert sum(lens.values())==3061413
families=collections.defaultdict(list)
for k in art:families[root(k)].append(k)
top=sorted(families,key=lambda k:(-len(families[k]),k))[:8]
longest=max(lens,key=lens.get)
grps=([root(longest)]+[k for k in top if k!=root(longest)])[:8]
seeds=[max(families[g],key=lens.get) for g in grps]
assert len(set(map(root,seeds)))==8 and max(lens[x] for x in seeds)>12000
def packets(seq):
    p=[];cur=[];chars=0
    for k in seq:
        if cur and (len(cur)>=8 or chars+lens[k]>12000):
            p.append(cur);cur=[];chars=0
        cur.append(k);chars+=lens[k]
    if cur:p.append(cur)
    return [dict(seeds=piece,chars=sum(lens[k] for k in piece),oversize=(len(piece)==1 and lens[piece[0]]>12000)) for piece in p]
batches=[packets(seeds[:4]),packets(seeds[4:])]
title_only=[k for k in sorted(art) if not art[k]['text'] and not comments[k]]
assert len(title_only)==4
save('seed_cost.json',dict(note='旧库暴露材料的负荷压力演练。无语义能力、实际选材或生产吞吐结论。',families=len(families),top8_sizes=[len(families[g]) for g in top],seed_family_sizes=[len(families[g]) for g in grps],isolated_threads=sum(len(families[g]) for g in grps),initial_reading=8,by_wave=batches,total_chars=sum(lens[k] for k in seeds),later_full_candidates='另给预算，超额留队；未读不计完成',title_only=[dict(id=i,title=art[i]['title'],comments=0,questions_allowed=0) for i in title_only]))
# Dispatch walk-through with actual files/IDs, no changes to the supplied table.
(O/'dispatch').mkdir()
common=[dispatch(p) for p in (P/'prompts/00_COMMON.md',P/'ROADMAP.md',P/'ACCEPTANCE.md',P/'teaching/CASEBOOK.md')]
def spec(k,goal,files,role,over):
    base=dict(simulation_only=True,task_id=k,purpose=goal,acceptance='ACCEPTANCE.md '+category(m(k)),background=common,roots=dict(R=str(R),P=str(P)),inputs=list(map(dispatch,files)),prompts=[dispatch(P/q) for q in m(k)['prompts'].split('; ')],role=role,output=dict(directory='mock/'+k,first='mock/'+k+'/first',delta='mock/'+k+'/delta',required=m(k)['required_artifacts']))
    base.update(over);save('dispatch/'+k+'.json',base)
spec('C00','核归档与待取得的真实HEAD，后续共用一份CURRENT',[R/'AGENTS.md',A/'RESUME.md',B/'RESUME.md',R/'data/sources/articles.jsonl',B/'joint_followup/structure/transfer/results/ledger.csv',P/'FIRST_WORK_ORDERS.md'],'模拟A主控单写，B仅交增量',dict(known_status='归档，正在运行的外部任务不明。该单输出CURRENT，不能要求先已有CURRENT。',budget='读两处断点，抽一篇原件和一张矩阵，留差异及输入清单',command='sha256sum "$R/data/sources/articles.jsonl"',isolation='版本核对，无独立试验'))
spec('A00','以真实输入检查完整种子、检索、写回和裁决的派单字段',[R/'data/sources/articles.jsonl',R/'data/sources/comments.jsonl',A/'tools/corpus.py',P/'REPLAY.md',P/'evidence/experiments/reading/logs/claim_versions.json'],'模拟首批R1次批R2，J独立裁决',dict(source_ids=[seeds[:4],seeds[4:]],source_scope='种子标题和正文、现存评论按原序，逾限单列、分段后恢复。全部仅作已曝光压力测试，无真实主张和研究授权。',exposure='真实回归只给教学背景。已锁稿再查K1.2示例及其对应consumer。',budget='12,000字符/8串分包，完整超长种子单列。本模拟每批另给2万字符补证，候选超长跳过留队。',command='python3 -B "$A/tools/corpus.py" --db "$CACHE" thread "$SOURCE_ID" --mask none',vars={'A':str(A),'CACHE':str(F/'near.sqlite'),'SOURCE_ID':'依次代入source_ids，缓存按replay_contract.sh重建'},isolation='R1、R2各自先锁首稿和自主问题；J只读共同背景及原件，先锁判断再见稿。各题首稿全锁前禁止开放未屏蔽检索。示例导引标guided。'))
spec('B02','旧双投与修订前入口全集取数对照',[B/'joint_followup/structure/transfer/results/ledger.csv',B/'joint_followup/conditional/results/direction_switches.csv',R/'data/current/application_analysis_wide.csv',R/'data/sources/articles.jsonl',R/'data/sources/comments.jsonl',P/'REPLAY.md'],'模拟B主控交B项目席和独立方法复核',dict(known_status='已曝光旧码，仅用direction作旧参照。实做还要B01当前矩阵、B00相关裁决指纹及下游计算。',budget='全量筛旧输入和复查BC82五条入组前候选。本模拟不开展真实新研究。',command='python3 -B "$P/tools/replay.py" direction --repo "$R" --out "$NEW"',isolation='知情旧题，不承作独立迁移'))
exercise=copy.deepcopy(rows)
for x in exercise:
    if x['task_id'] in ['C00','A00','B02']:x['dispatch_manifest']='dispatch/'+x['task_id']+'.json'
persist(exercise,'dry_dispatch.csv')
assert all(j(O/x['dispatch_manifest'])['task_id']==x['task_id'] for x in tab(O/'dry_dispatch.csv') if x['dispatch_manifest'])
# State examples apply reading of written rules. They are not code shipped by the designer.
tests=[]
for which,other in [('A','B'),('B','A')]:
    for state in ('claimed','running'):
        preview=copy.deepcopy(rows);preview[0].update(status=state,claimed_by='mock-'+which,output_directory='mock/C00',input_version='snapshot-only',dispatch_manifest='dispatch/C00.json',next_checkpoint='接入另一侧增量')
        assert sum(bool(x['claimed_by']) for x in preview)==1
        tests.append(dict(input=preview[0],second=other,current_exists=False,action='向已领者提交增量，仅读准备，不另建CURRENT',writers=1,next_tasks_claimed=0))
for side in ('A','B'):
    other='B' if side=='A' else 'A'
    tests.append(dict(gate={side:'completed,conditional,仅登记通过的题型和实测完整复核',other:'completed,negative,无范围资格'},release={'G01_'+side:'仅适用题型可ready，未验分流不准省复核','G01_'+other:'queued'},conditions='假设对应研究任务也通过，新题未获关键救援，已走至消费者且预算已核。'))
tests += [dict(A00='completed',G00_A='queued',G01_A='queued',permission='只有A00，不扩'),dict(A01='首批有处置并已复核',A00='两批完成',A03='可复用完整校准，再经新窗口',G00_A='可另派未开发者',G01_A='对应范围实证及G00_A后才放行；余量不得计为完成'),dict(B01='仅方向问题卡核定且已起算',B00='方向所用值就绪，其他仍在办',B02='可按卡放行',B03='不随方向卡放行'),dict(B04_rules='completed',B04_options='未执行',B04='不得completed；运行中或真实受阻',part_status='分记两线证据'),dict(B04_rules='completed',B04_options='实算有效段且集合不变，其他交付有据',B04='可交completed；不称选择改善'),dict(B05='绑定B03分母口径，实算并补证重算后可completed',applicable=['reporting_sensitivity/','linked_result_changes.md','applicability.md'],inapplicable='sampling_comparison/ 仅核分母，不评检索',scope_check=j(F/'target-checks/scope_check.json')),dict(single_reader='同人先读再搜再核',verdict='自纠，不能替代独立裁决'),dict(A00='两批均无可写回；有自主问题、实际查询及回读，保留不变根据、未验与裁决成本',status='completed/negative',scope_passed='传播未验'),dict(A00='全改判',status='抽一例回查并实际消费，未变层不存在记原因，其他交付齐可结',scope_passed='按新题和真实消费检查，不能仅靠改判'),dict(A01='只有标题无正文和现存评论',status='记录真实可读范围、内容、无增量和零问题，可结本串；不足以单独验证A00'),dict(A00='未实际查证，或可写回而未消费',status='未完成'),dict(B03='仅换英语切点，未调查本人行动',status='未完成'),dict(B03='双入口回读编码，缺共同支持，有实际单项可算结果、反馈与用途',status='可交负结果，因子未验')]
save('states.json',dict(simulated=True,authority='本席按文本走读；非系统自动状态机，未实际接管仓库、启动A/B或替人认领',cases=tests))
window=sorted(art)[:32]
rng=random.Random(20261214);draw=rng.sample(window,8)
missed=next(k for k in window if k not in draw)
save('audit.json',dict(simulation='假设32串全未触发，事前固定键序和种子。未作内容评分。',window=window,reading_packets=packets(window),seed=20261214,draw=draw,case1='单读未有一致标识。独立子样先锁判断再比，对照后仍无一致则记未测。零发现/新类型若空也记未测。',case2=dict(assume_only_known_agreement=missed,add_directed=[missed],final_dedup=len(set(draw+[missed]))),case3='若窗口全触发，无未触发样本，报告0、原因和该项未验。高影响修改仍全核。',no_general_release=True))
print('all checks passed',len(tests),'scenario records',len(union),'direction known IDs',len(set(draw+[missed])),'sample+directed')
