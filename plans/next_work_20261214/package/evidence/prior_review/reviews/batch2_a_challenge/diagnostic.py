from review import *
from datetime import datetime
from itertools import combinations
B=R/'research/B/20261213_quant_study'
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
files={}
def mark(p,scope):
 assert p.is_file(), str(p)
 files[str(p.relative_to(W))]={'scope':scope,'sha256':digest(p)}
for p in [W/'REVIEW_CONTEXT.md', W/'BATCH1_SYNTHESIS_FOR_CHALLENGE.md',Q/'report.md',C/'report.md',R/'AGENTS.md',R/'HANDOFF.md',R/'README.md',R/'prompts/CURRENT_DECISIONS.md',R/'research/knowledge_transfer/01_研究认知传承.md',R/'verification/READING_REVIEW.md',R/'archives/college-analysis/workspaces/Boss1/TASK.md',*[A/p for p in ['REPORT.md','RESUME.md','README_TOOLS.md','protocol/EXPERIMENT.md','protocol/HOLDOUT_METHOD_v3.md','tools/select_materials.py','tools/phase_costs.py','analysis/exposure_log.jsonl','analysis/main_v9/CHALLENGE.md','logs/main_v8/summarize_holdout.py','outputs/autonomous_connections_v3/questions.lock.json','outputs/holdout_connections_v8/plan.json','outputs/holdout_connections_v8/RESULTS.md','outputs/holdout_connections_v9/lock.json','outputs/holdout_connections_v9/current.json','outputs/holdout_connections_v9/RESULTS.md']]]: mark(p,'全文阅读')
for p in [Q/'coverage.json',Q/'role_comparison.json',C/'diagnostic.json',A/'protocol/materials.json',A/'analysis/dev2_eval_v4/verdict_XH-35F27DBE5A.json',A/'analysis/main_v8/BEFORE_PAIRED_13_18.md', A/'logs/main_v6/holdout_snapshot.py',A/'tools/compare_observed_costs.py',A/'analysis/main_v9/holdout_comparison.json']:mark(p,'定向核查来源、评判、角色或成本字段。材料清单另作全量程序核对')
for folder,fs in [('joint_followup/options',['alternatives.psv','evaluate.py','results/alternatives.csv','results/evidence.csv']),('continuation/options_joint_next',['RESULTS.md','clock.psv','evidence.psv','results/clock.csv','results/spans.csv','results/evidence.csv']),('final_decision/locked',['excluded.csv','leads.csv'])]:
 for file in fs:
  p=B/folder/file
  if p.is_file(): mark(p,'XH-35F27DBE5A相关行和学位、先后、计算用途等定向核查')
for q in ['continuation/structure_transfer/RESULTS.md','continuation/structure_transfer/stress.psv','continuation/structure_transfer/results/anchors.csv','continuation/structure_transfer/results/events.csv','continuation/started_within_entry/extension/RESULTS.md','continuation/started_within_entry/extension/scopes.psv','continuation/started_within_entry/extension/measured/including_activity.csv','continuation/started_within_entry/extension/measured/formal.csv','continuation/started_within_entry/extension/measured/matrix.csv','continuation/backup_transfer/outcomes/evidence.csv','continuation/backup_transfer/measured/evidence.csv','continuation/backup_transfer/outcomes/actions.csv','continuation/backup_transfer/probes.psv','continuation/backup_transfer/reviews.psv','final_joint/TIMING_CHALLENGE.md','portfolios/v1/evidence.csv','portfolios/v1/named.csv','portfolios/leads/candidates.csv']:
 mark(B/q,'检索ZH-230F05FA6A或厦大与南理相关词并核读相关摘录。核对是否已有先后判断、九推口径及备考解释')
for q in ['outputs/holdout_connections_v8/readback.json','outputs/holdout_connections_v9/initial.json','outputs/holdout_connections_v9/A.json','outputs/holdout_connections_v9/B.json']:
 mark(A/q,'定向核读候选和回读计数或摘要、节选，未逐篇复判')
articles={};cm=collections.defaultdict(list)
for i in ['articles','comments']:
 p=R/f'data/sources/{i}.jsonl'
 mark(p,'全量按原始物理行解析，核对72份材料，另按列出的文章ID定位文段')
 for line in p.open():
  y=json.loads(line)
  if i=='articles': articles[y['source_id']]=y
  else:cm[y['thread_id']].append(y)
assert len(articles)==2234 and sum(len(z)for z in cm.values())==6254
lookup={k:v['review'] for v in read(Q/'coverage.json')['files'] if '/inputs/' in (k:=v['path'])}
screen=read(C/'diagnostic.json')['screen_definitions']['B_rank_lang_research_condition']
inputs=[];chars={};threads={}
for ((phase,n),m),note in zip(M.items(),(D/'topics.txt').read_text().splitlines(),strict=True):
 sid=m['source_id'];p=A/'inputs'/f'{sid}.json';y=inp(phase,n);a=y['article'];cc=y['comments']
 assert a==articles[sid] and cc==cm[a['thread_id']]
 assert m['article_sha256']==hashlib.sha256(json.dumps(a,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
 assert m['article_chars']==len(a['text']) and m['comment_chars']==sum(len(v['text'])for v in cc)
 chars[phase,n]=m['article_chars']+m['comment_chars']
 threads[phase,n]={v['source_id']:v for v in [a,*cc]}
 mark(p,'标题、正文和每条现存评论全文阅读。元数据和字段逐项程序核同')
 inputs.append({'phase':phase,'position':n,'file':str(p.relative_to(W)),'topic_and_check':note,'previous':lookup[str(p.relative_to(R))],'matches':[f for f,e in screen.items() if re.search(e,a['text'])],**{k:m[k]for k in ['source_id','title','selection_stratum','comments','article_chars','comment_chars']}})
phases={}
for key in ['dev1','dev2','holdout','all']:
 il=[i for i in inputs if key=='all' or i['phase']==key]
 phases[key]={'articles':len(il),'threads_with_comments':sum(bool(i['comments'])for i in il),'all_4_terms':sum(len(i['matches'])==4 for i in il),'previous_partial':sum('开头' in i['previous'] for i in il),**{k:sum(i[k]for i in il) for k in ['article_chars','comment_chars','comments']}}
def ud(x):return datetime.fromisoformat(x.replace('Z','+00:00'))
def duration(*data):
 buckets=collections.defaultdict(list)
 for x in data: buckets[x['reader']].append(tuple(map(ud,x['utc'])))
 seconds=0
 for b in buckets.values():
  end=None
  for left,right in sorted(b):
   assert right>=left
   start=max(end,left) if end else left
   seconds+=max(0,(right-start).total_seconds())
   end=max(end,right) if end else right
 return round(seconds,6)
arms=roles[:-1]; keys=range(1,25); xrows={}; complete=[]
for n in keys:
 v=read(verdict(n));a=inp('holdout',n)['article']; assert a['source_id']==v['source_id'];mark(verdict(n),'完整核读target_check，按原coverage逐项并程序核对各稿散列。其余裁决字段按争议点定位')
 record={'id':a['source_id'],'n':n,'source_chars':chars['holdout',n],'targets':v['targets'],'roles':{}}
 for r in roles:
  p=route(n,r)
  if not p.exists():
   assert n==2 and r in ['m0','m0_extra'] and v['coverage'][r] is None
   continue
  assert digest(p)==next(o['sha256'] for o in v['locked_artifacts'] if o['arm']==r)
  text='全文核读语义稿。覆盖process、全部claims含范围与依据异名字段、引文内容、research_value、uncertainties、questions及状态，位置与元数据程序核对' if r in roles[:2] else '程序核对文件、作者、时间、引文、输出、参照与裁决项目数，部分语义按例定位'
  if n in [19,20,21,22,23] and r=='reference':text+='，核读主张正文及争议判项的consequence'
  if n==24 and r=='reference':text+='，本篇全文核读语义内容'
  if n in [1,5,24]:text+='，核读问题栏'
  mark(p,text)
  y=read(p);c=y['cost']; claims=y.get('claims',y.get('important_distinctions'))
  assert y['source_sha']==a['sha'] and set(y['read_sources'])==set(threads['holdout',n])
  basis=[j[k] for j in claims for k in j if k.startswith('basis')]
  num=0
  for j in claims:
   for e in j.get('evidence',[]):
    if not isinstance(e,dict) or not e.get('quote') or not e.get('source_id'):continue
    t=threads['holdout',n][e['source_id']][e.get('field','text')]
    assert (t[e['start']:e['end']]==e['quote']) if 'start' in e else (e['quote'] in t)
    num+=1
  row={'reader':y['reader']['agent'],'utc':[c.get('started_utc',c.get('start_utc')),c.get('completed_utc')or c.get('ended_utc')or c.get('end_utc')or c.get('finished_utc')],'claims':len(claims),'claim_quotes_checked':num,'questions':len(y.get('questions',[]))}
  if r=='reference': assert len(claims)==v['targets']
  else:
   row['targets']=v['coverage'][r]['targets']
   assert len(row['targets'])==v['targets'] and row['targets'].count('1')==v['coverage'][r]['covered']
  if r in roles[:2]:
   row.update({'process_statement_chars':len(y['process'])+sum(len(z['statement'])for z in claims),'basis_count':len(basis),'basis_chars':sum(len(z)for z in basis),'source_display':next(c[k] for k in ['source_display_chars','display_chars','displayed_chars'] if k in c)})
  record['roles'][r]=row
 xrows[n]=record
 if len(record['roles'])==7:complete.append(n)
assert complete==[i for i in keys if i!=2]
routes=[[r]for r in roles[:2]]+[['primary','m0'],['primary','m0','m0_extra'],['primary','m1'],['primary','independent','m2']]
def table(ids):
 out={'cases':ids,'chars':sum(xrows[i]['source_chars']for i in ids),'distinctions':sum(xrows[i]['targets']for i in ids)}
 for route_ in routes:
  r=route_[-1];sub=[xrows[n]['roles'][r]for n in ids]
  out[r]={'full':sum(s['targets'].count('1')for s in sub),'article_full':sum(set(s['targets'])=={'1'}for s in sub),'route_seconds':duration(*(xrows[n]['roles'][z]for n in ids for z in route_))}
  if r in roles[:2]:out[r].update({k:sum(s[k]for s in sub) for k in ['process_statement_chars','basis_count','basis_chars','claims','questions','source_display']})
 return out
stats={'paired':table(complete)}
for l,h in [(1,18),(19,24),(5,8),(3,12),(13,14),(15,24),(15,18)]:
 stats[f'{l}-{h}']=table([n for n in complete if l<=n<=h])
stats['I_not_longer']=table([n for n in complete if duration(xrows[n]['roles']['independent'])<=duration(xrows[n]['roles']['primary'])])
compare={}
for r1,r2 in combinations(arms,2):
 o={'only_'+r1:[],'only_'+r2:[]}
 for n in complete:
  for j,(a,b)in enumerate(zip(*[xrows[n]['roles'][r]['targets'] for r in [r1,r2]],strict=True),1):
   if (a=='1')!=(b=='1'):o['only_'+(r1 if a=='1' else r2)].append([n,j])
 compare[f'{r1}-{r2}']=o
full=read(A/'analysis/main_v9/holdout_comparison.json')
for row,official in zip(routes[2:],['self_check','extra_self_check','informed_reread','independent_fusion']):
 assert abs(stats['paired'][row[-1]]['route_seconds']-full['same_source_route_costs'][official]['actor_interval_union_seconds_sum'])<1e-4
sys.path.insert(0,str(A/'tools'));sys.dont_write_bytecode=True
import phase_costs
old=phase_costs.run('holdout')['route_summaries']['shared_all_routes']
for n in [5]:
 for r in ['primary','independent','m2']:
  p=route(n,r,'dev2')
  if n==5:mark(p,'评论27与主帖的主张、归因及提问定位')
for n,phase in [(16,'dev1'),(24,'dev2')]:
 p=route(n,'m2',phase)
 if p.exists():
  y=read(p);print(n,y['process']);mark(p,'九推语义及时间边界定位')
probes={'ZH-4374714066':'通用时间线、个人面试细节、简历建议，缺逐校过程','ZH-7969260FB5':'分段定义加中大旅院面试和地资所取舍，未点明两校结果','ZH-C8E4563F74':'挽留本校生的一般机制假说、反向风险与营销，无个人项目轨迹'}
nearby={'ZH-230F05FA6A':[(0,4025)], 'ZH-5344221920':[(1980,2225)], 'ZH-2A7835FD64':[(870,1390)], 'ZH-DA4AFAA711':[(2660,4500)],'ZH-CF7E89645F':[(0,1681)], 'ZH-E3D4B25BB8':[(2530,3460),(4100,4320),(5220,6800)]}
for sid in probes:
 assert sid in read(C/'diagnostic.json')['pool_both_screen_ids'] and all(re.search(regex,articles[sid]['text'])for regex in screen.values())
def quotes(s,terms):
 out=[]
 for term in terms:
  start=s['text'].index(term);out.append([start,start+len(term),term])
 return {'id':s['source_id'],'sha':s['sha'],'quotes':out}
evidence=[]
for sid,terms in {'ZH-230F05FA6A':['夏令营颗粒无收','南京航空航天大学计算机学院cs学硕✅✅✅线下参观营','去北航路上候补到了，行程冲突','还是去再面个南航保险一下','我就没有再额外做什么准备了','此时已经得知南理优了','直接开九推，拿了北航offer就没关注了','厦门大学信息学院某实验室(7.16-7.18)','优营是在7.24拿到的','也就没有继续套其他学校老师以及报名夏令营/预推免了','最后经过斟酌放弃了该offer','等入了北航计院的预推免以后才开始抱佛脚拼命复习','这甚至是开系统前的最后一天','我刚好19面完北航就可以高铁跑路回南京20面南航'], 'ZH-5344221920':['九推主要是指国家推免系统开放前后'],'ZH-E3D4B25BB8':['结果上来居然是英文问答','问了5个专业问题，包括数据结构，数据库，深度学习基础知识等','当时专业课只复习了数据结构','我提到了论文中的缺点，目前还没有解决的问题，老师就顺势问了我如何解决这个问题','这个项目就是互联网+的项目拿过去打的','我看你表上只写了数据结构这一门课','说成了prim算法，赶紧纠正了回来','最后也是中位优营了'],'ZH-CF7E89645F':['你说到你感兴趣的方向是数值线性代数','于是选了第一个想起来能说的QR方法','QR方法的计算复杂度是多少','贪心还没开始用','喜提中位数优营'],'ZH-DA4AFAA711':['然后抽题作答','我PPT上有写代数','接着问了点抽代问题','笔试60%+面试40%,所以失败告终'],'ZH-2A7835FD64':['老师质疑我项目的背景，我完全讲不明白','不过最后居然优营了'],'ZH-7969260FB5':['我前一天晚上还在为要不要去地资所纠结','九推：九月推免'],'ZH-4374714066':['我参加过多个名校的保研面试'],'ZH-C8E4563F74':['提前半年进入课题组']}.items(): evidence.append(quotes(articles[sid],terms))
evidence.append(quotes(inp('dev2',5)['comments'][26],['南京2学硕一直让我改专硕(极高位候补)','南京2 3点14才开始通知要发第二批，但北京2 3点截止','恨自己为什么不放弃北京的为什么不改专硕','南京联系的导师又根本不给我承诺']))
for (ph,n),terms in {('holdout',4):['特别是九月份的推免，也叫九推'],('dev1',16):['推免系统开放之后到整个系统关闭'],('dev2',24):['等国家系统开放之后'],('holdout',5):['你说过你学过矩阵不等式'],('dev2',16):['你修过动力系统这门课是吧','圆周上的有理旋转和无理旋转','推着推着时间到了'],('holdout',24):['讲的时候努力引导老师提问你熟悉内容']}.items(): evidence.append(quotes(inp(ph,n)['article'],terms))
results={'scope':'事后原裁决复算。仅1算完整，p为部分。多稿累计时钟对同一席位取并集，含等待及交错，排除未记录工时，非精确算力。','summary':stats,'different_targets_n_j':compare,'first_questions_all24':{r:sum(xrows[n]['roles'][r]['questions']for n in keys)for r in roles[:2]},'legacy_phase_costs_without_holdout_end_aliases':old,'article_details':xrows,'evidence_half_open_by_python_char':evidence}
write('findings.json',results)
write('coverage.json',{'root':'review_workspace/','scope':'原始语料按行解析，当期72份输入标题正文与现存评论、留出48份首读语义字段已全文核读。元数据程序核查。其余文件按清单给出范围。未重新检索或运行上游测试，不重判，不声称原始语料库逐字全读。','counts':phases,'files':files,'A_materials':inputs,'extra_articles_body_read_in_full':probes,'extra_articles_selected_ranges_text_half_open':nearby,'other_first_batch_examples':'另核过batch1_context/diagnostic.json下validated_candidates五条及所列摘录，其中ZH-230F05FA6A直接回原文。'})
print(phases)
print('files',len(files))
for k,g in stats.items():print(k,g['chars'],g['distinctions'],[(g[r]['full'],g[r]['article_full'],round(g[r]['route_seconds'],2))for r in arms])
print(stats['paired']);print(stats['I_not_longer']);print(compare['independent-m0'])
