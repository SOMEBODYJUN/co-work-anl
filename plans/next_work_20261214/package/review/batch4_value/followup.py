from common import *
from collections import Counter
import csv
def refs(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
s=refs(P/'evidence/experiments/direction/probe/direction_strata.csv')
dev=[r for r in refs(B/'joint_followup/structure/transfer/results/ledger.csv') if r['used']=='True' and r['partition']=='development']
pairs=[r for r in refs(B/'joint_followup/conditional/results/pairs.csv') if r['partition']=='development']
p={(r['person'],r['stage']) for r in s if r['scenario']=='original'}
eligible={r['application_id']:r for r in dev if (r['person_id'],r['stage']) in p}
codes={k for k,r in eligible.items() if r['contrast']}
def count(ids):return sum(x['positive'] in ids and x['negative'] in ids for x in pairs)
report=dict(old_dual_person_stages=len(p),all_rows=len(eligible),coded_rows=len(codes),noncode_directions=Counter(r['direction'] for r in eligible.values() if not r['contrast']),all_discord=count(eligible),with_old_dual_endpoint_filter=count(codes))
print(report)
save('subset_check.json',report)
a=R/'data/sources/articles.jsonl'
markers={
'ZH-BC82B0150B':['投学校的时候投了两个方向','河海大学-计算机（未参加）','暨南大学-计算机（未参加）','上海大学-计算机（未交材料）','问了比赛中干啥，排序第几','介绍一下项目，负责什么','我说计算机网络与数据库，后面专业课问题就是与之相关','问了一些细节我答不出来'],
'ZH-8A724643FF':['进了10所（海投了29所学校），参加了9个夏令营','上海大学（仅听报告优营，仍要参加预推免）','西南交通大学（时间冲突，没有参加）','我说高代，后来老师问我数学分析','然后老师又问了我一点数值分析','第一个注意到我ppt上的兴趣爱好的老师'],
'ZH-D0F494F9CA':['实际就准备了不到3天','提前10min交卷黯然离场,也是不出意料的挂了'],
'ZH-E3D4B25BB8':['入营后需要按照东南给的模板做ppt','面试前一天晚上9点才发出面试顺序','这个项目就是互联网+的项目拿过去打的','最后也是中位优营了'],
'XH-7A96BDD136':['让我讲讲我的工作的outline'],
'XH-202B7AFE17':['北航-人工智能学院-数学'],
'ZH-5326252E3F':['老师看着成绩单说了一句','现场随机抽题'],
'ZH-5D6B4709C1':['而时间已经到了三点半，四点我的offer学校就截止录取了','五点半，我打电话给招生老师','六点成绩正式出来']}
record=[]
with a.open(newline='\n') as f:
 for i,line in enumerate(f,1):
    doc=json.loads(line); sid=doc['source_id']
    for span in markers.get(sid,[]):
        t=doc['text']; assert t.count(span)==1,span
        start=t.index(span);record.append([i,sid,doc['sha'],start,start+len(span),span])
assert len(record)==sum(map(len,markers.values()))
with (O/'anchors.csv').open('x',newline='') as h:
 w=csv.writer(h);w.writerow(['line_lf','source','sha','start','end','text']);w.writerows(record)
print(len(record))
