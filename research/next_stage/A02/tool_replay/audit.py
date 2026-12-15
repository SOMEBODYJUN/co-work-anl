"""Replay scoring and links, without modifying any old run. All slices refer to source text."""
from pathlib import Path
import json, csv, hashlib, sys, subprocess
from collections import Counter

R=Path(__file__).resolve().parents[4]
old=R/'plans/next_work_20261214/package/evidence/experiments/retrieval'
src=Path(sys.argv[1])
out=Path(sys.argv[2])
out.mkdir(parents=True,exist_ok=True)
def get(path):
    return json.loads(path.read_text())
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,data):
    (out/name).write_text(json.dumps(data,ensure_ascii=False,indent=1)+'\n')
def cleaned(r):
    return [{**a,'requests':[{k:v for k,v in q.items() if k!='query_seconds'} for q in a['requests']]} for a in r]
a=src/'replay'
assert sha(a/'metrics.csv')==sha(old/'measured/metrics.csv')
runs=get(a/'ranks.json')
assert cleaned(runs)==cleaned(get(old/'measured/ranks.json'))
labels=get(old/'probes.json')
methods=['first','rrf_literal','rrf','reserve']
res=[]
for run,case in zip(runs,labels['cases'],strict=True):
    assert run['id']==case['id']
    # Post-hoc sensitivity, without using a target ID to order the lists.
    rare=[q for q in run['requests'] if q['channel']=='literal' and 0<q['total_threads']<=4]
    reserved=list(dict.fromkeys(hit[0] for q in rare for hit in q['ordered_hits']))[:4]
    queues=dict(run['rankings'],reserve=list(dict.fromkeys(reserved+run['rankings']['rrf_literal'])))
    for method in methods:
        eight=queues[method][:8]
        included=[]
        left=20000
        for sid in eight:
            if run['chars'][sid]<=left:
                included.append(sid)
                left-=run['chars'][sid]
        res.append(dict(case=case['id'],method=method,front8=eight,
            known=[s for s in eight if s in case['targets']],chars=sum(run['chars'][s] for s in eight),
            skip20k=[s for s in included if s in case['targets']],skip_chars=20000-left))
write('budget.json',res)
for mode in methods:
    rows=[r for r in res if r['method']==mode]
    print(mode,sum(len(r['known']) for r in rows),sum(len(r['skip20k']) for r in rows),sum(r['chars'] for r in rows),sum(r['skip_chars'] for r in rows))
t=dict(replay_argv=['python3','-B',str(old.relative_to(R)/'replay.py'),'.',str(src/'replay')],
  script='research/A/20261212_language_study/tools/corpus.py',A_SEARCH_DB=str(src/'db.sqlite'),
  build=['build'],metrics_sha256=sha(a/'metrics.csv'),old_ranks_sha256=sha(old/'measured/ranks.json'),
  old_ranks_equal_except_query_seconds=True,checks=[])
for name in ['phrase','long']:
    v=get(src/(name+'.json'))
    hits=v.pop('hits')
    args=['search',*v['terms'],'--mask','none','--limit',str(v['limit']),'--distinct-threads','--origin','guided']
    t['checks'].append(dict(argv_suffix=args,meta=v,hits=[[i,h['source_id'],h['thread_id'],h['bm25'],
        [[m['field'],m['start'],m['end']] for m in h['evidence']]] for i,h in enumerate(hits,1)]))
write('teaching.json',t)

cases=[
 ('ZH-5217BD1AC0','family_in_prior','same_activity_only','南开应统 C 优营，中科大 O+C 优营候补。只可比较同一申请人的同类追问，未指明同届建模题或唯一建模作品。寒假无论文不排除后来有建模稿。',['三四个还不错的奖，没有论文','南开应统：入营且优营','中科大：入营+优营候补','建模中承担了什么工作','建模论文的主要内容以及我承担的工作']),
 ('ZH-02597860BC','primary','pooled_recall','保研、考研一志愿、调剂都问数模。题目 O 和分工 C 属跨场合述，不能分给某场，收获不等验证或局限。未述逐关结果。',['我经历过保研面试，考研一志愿面试，调剂面试，每次面试都提问了我关于数模的问题','你们选择的题目是什么','你在里面充当什么角色','你觉得这次数模你最难忘的是什么']),
 ('ZH-355EA29434','family_in_prior','set_not_item','原载转述。中山两项获问、获 offer，西交北理合述两项大创。厦大专业面自选一项，外经贸预推英问论文，不能定同作。图像识别 mAP 一问未定位学校，不配给传染病预测。',['原载于公z号','第二个大创的申请正值新冠疫情期间','主要问了我的两个项目','最终拿到offer','重点突出了我的两项大创','选择你的一个项目做介绍','介绍一下你的论文；','为什么你们的图像识别mAP值不高']),
 ('XH-60BE24E2E8','prior_joint_X12','one_gate','国科叉计算所夏营同场，数学问题项目追问如何处理幻觉，英语另问简历未展示的另一项目。后续沿用 PPT 有据，同作再次受问和首场结果无据。',['后续其他面试都是在这次制作的ppt上稍加修改的','你的项目提到对于一些数学问题的研究，当遇到幻觉问题时怎么解决','用英语介绍简历上写的但是ppt没介绍到的另一个项目']),
 ('ZH-118FBB1547','primary','advice_not_gate','作者有主动进组经历，谈分工、技术、选法和实验是面试建议，没有指明个人哪一场实际被问。',['我是主动自发进组科研','你能否清晰完整地讲通整个项目','明确自己负责的模块']),
 ('ZH-E377375A22','teaching','wait_not_converted','中科大华为工程博士未补到。两处复述为一次候补，和人大、同济撞期不证明冲突时已经知道名次。',['中科大华为AI infra工程博士，候补第一，未候补到','中科大华为的工程博士我作为候补第一最终并没有候补到']),
 ('ZH-4807042AA2','teaching','converted_declined','南开统计学学硕先候补，9月初补上后本人拒绝。人大另一次候补属入营阶段。',['统计学学硕（入营，候补第一）','9月初南开学硕候补上了，直接拒掉了','人大统计与大数据研究院竟然候补入营成功了'])]
outrows=[]
for sid,layer,decision,note,quotes in cases:
    file=src/(sid+'.json')
    item=get(file)
    docs=item['documents']
    d=docs[0]
    spans=[]
    for q in quotes:
        assert d['text'].count(q)==1,q
        idx=d['text'].index(q)
        spans.append(dict(source_id=sid,field='text',start=idx,end=idx+len(q),quote=q))
    args=['python3','-B',t['script']]
    if layer!='teaching':
        args+=['--db','../a-run/batch1.sqlite']
    args+=['thread',sid,'--mask','none']
    outrows.append(dict(thread_id=sid,layer=layer,source_sha=d['sha'],origin='guided' if layer!='teaching' else 'informed',
        decision=decision,strict_pair=False,assessment=note,evidence=spans,full_documents=len(docs),
        title_text_chars=sum(len(i['title'])+len(i['text']) for i in docs),argv=args,output_chars=len(file.read_text()),
        seconds=item['seconds']))
(out/'relation_decisions.jsonl').write_text(''.join(json.dumps(i,ensure_ascii=False)+'\n' for i in outrows))
print(sum(i['title_text_chars'] for i in outrows[:5]),sum(i['title_text_chars'] for i in outrows[5:]))
