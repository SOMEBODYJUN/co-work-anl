"""Second-stage audit and additional evidence locations, never changes the reader's artifacts."""
import csv
import hashlib
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent
READER = OUT.parent / 'reader'
ROOT = OUT.parents[5]

# id, use, treatment, finding, supplemental exact anchors (source #n for a comment)
verdicts = [
 ('R01','B2-H','保留题型','文中展示的任务是证明某组多项式线性相关；原题有缺式，考场会做人数属估计。未见要求原样复现特定教材定理。',['能完全做出来这道题目的同学应该是不多的','用数学归纳法证明']),
 ('R02','B2-H B2-M','保留并补条件','北师是原意向，跳章基于考生模糊印象。本人从三月开始、首遍未看双线性空间、数次过书、十一月用中山真题才发现需补双线性函数。四五道及101分是自述。南校复试失败、次日珠海调剂复试表现靠前是后续另两场；不能分解初试失分或归因复试结果。',['我的高代也是从三月份开始准备','又过了两遍课本','但是发现学不太懂','第二天参加了珠海调剂复试']),
 ('R03','B2-I','限缩问题范围','原稿省了“专业上的”。武大营面试是聊天为主，仅一个专业问题属复分析，不能记总共只有一问。SIMIS 面试重证明是概述，未指定高代定理；另有武大机会令本人放弃上科大面试，不能写为校方拒绝。',['夏令营的面试纯聊天向，专业上的问题只问了博主一个复分析','很满意，怕占用其他同学的名额，便放弃了面试']),
 ('R04','B2-H','保留反向建议','小定理反复证是高代建议；70/80 分在数学分析真题分析中。复试四门另述，不把课程建议、初试分值、复试科目交叉填入。',['川大是考四门课，常微分，复变，泛函，抽代']),
 ('R05','B2-I','改任务表述','R05称举反例，B2-I行动也使用该词。原题让举不可对角化二阶矩阵，未给要反驳的全称命题，现行按构造满足条件的例子。两次筛选不同，南京上午笔试按分进下午面试，正式营另考。刷书两遍是事后回顾，不能核两遍均在南京笔试前；作者还看过更早站点试题，正式营后收到候补询问并拒绝。',['他是先根据上午先笔试成绩进去面试的','举一个不可对角化的二阶矩阵','有一个同学先去了浙江考点去考试','问我要不要去中科大']),
 ('R06','B2-H','保留意见层','专业课学习方法中称常考定理证明，非指明某校高代卷。对弱基础者还建议先打课后题基础，可与种子并存。',['基础薄弱（本科数分高代掌握较差）优先吃透教材课后习题']),
 ('R07','B2-T','订正文词','原文为佐证材料。高二学生自述学过但缺材料，去年十月新领军失利及习题量解释均为自述。评论者明言申请且问出结果时间；“也”可提示别人申请，不足以给主帖学生挂确实申请和入营。',['本人高二','但没有什么佐证材料','1|哈哈我也申请了 你知道这个什么时候出结果吗']),
 ('R08','B2-T','补简称线索','题名明写国际数学夏令营(IMSC2026)，间接增强 TI 评论2前两营优先指 IMSC 与丘营的解释。异年同简称仍不转移主办者、具体营身份、报名资格和题目。',['t|国际数学夏令营(IMSC2026)']),
 ('R09','B2-J','补具体解释','作者明说老板、合伙人等人的鼓励与实际指导是无跳槽想法的原因；高强度有本人主动成分。自己萌生退意与未想跳槽可以并存，未说明退意对象，不立辞职事件。2024缺带教与后续求助前带教、向合伙人定期汇报可依时段并存。兼顾实际基础设施、反馈与职业选择。',['老板和合伙人会在我迷茫的时候给予建议，在策略回撤时给予安慰和指导','这也是我工作至今并未有跳槽想法的原因','公司是965的作息，我也高强度加班','定期和合伙人汇报']),
 ('R10','B2-I B2-P','保留同场与追加线索','数学所5月远程面试且纸写证明、成绩单偏微分、统计背景下叙述定理与应用、英文阅读翻译；六月通过。没有把口头任务改成使用条件追问。另有同人上交数院应统面试问题举例含特征值证明，不等同数学所本人明确抽题，不能增加独立人数。',['今年数学所的招生放在了5月','这四道感觉答得全是错的','读英文文献并翻译','上交的面试中','广义积分和特征值相关的证明']),
 ('R11','B2-T','补机制及证据边界','作者自述解析数论第三，称前两人能最后展示，还自述获一封推荐及拒绝另一机会。拒绝时提邮箱与国内升学用途，不能编码成无教授认可、已获两封或已凭信升学。作者称未获上台资格也有机会被推荐，评论5“最后”端点未明，不作为同结果冲突。与 TI 三亚营是否同一届同一营仍未知。',['解析数论第三','前两个人最终可做presentation','即使没有最终上台做的资格，也是有机会被推荐给大教授的','导致我收不了他的信','另一方面又觉得这对国内升学没帮助，于是就拒绝了','5|作业分数对最后影响不是很大']),
 ('R12','B2-T','无报名增量','北京大学中学生营题解，未能对到 TI 具体届次和报名期。题解提三种方法，不能推学生会答或录取。',['北京大学中学生夏令营中的一道经典证明题']),
 ('R13','B2-M','保留并补限制','教学书选择还受时间与难度制约。目标校难度不大及学长学姐推荐解释了当事人选李扬强化讲义；未定校时白皮属选项，不替任何人登记已刷。',['如果时间允许而且目标院校题目有一定难度的话','很多上岸的学长学姐也推荐']),
 ('R14','B2-I','限定批次','本人未进面试。文中往年四月提前批、七月夏令营、九月预推和笔试题型是概况，未指派本人具体批次。数学与系统科学研究院和国科大本部数学学院不同。所谓白皮题源不能接到中科大南京。',['包括4月提前批、7月夏令营、9月预推免','国科大本部也有数学学院，跟所是不一样的','9月一般来说只有面试']),
 ('R15','B2-H B2-I','保留预计问法','有“应该”条件，举的是复试可能问法，不能投影成复试实际抽到指定定理。',['应该会问数分里的微积分基本定理']),
 ('R16','B2-H B2-I','保留题库身份','标题、正文的夏营预推免用途优先于标签。声称两百题、十章属资料口径，不能写成批次数、实考、独立题数或本人遭遇。',['共十章完整内容','如果笔试没有考数分高代，面试大概率会问到']),
]
def rows(name):
    return list(map(json.loads,(READER/name).read_text().splitlines()))

rels = {r['relation_id']:r for r in rows('relation_decisions.jsonl')}
q = {j['id']:j['output'] for j in rows('search_runs.jsonl')}
i17 = json.loads((OUT/'I17.json').read_text())
assert hashlib.sha256((READER/'search_runs.jsonl').read_bytes()).hexdigest()==i17['candidate_file_sha']
assert list(rels)==[r[0] for r in verdicts]
ids = [r['thread_id'] for r in rels.values()]+[i17['source_id']]
assert len(ids)==len(set(ids))==17
src = {}
for fname, digest in q['db']['files'].items():
    raw=(ROOT/'data/sources'/f'{fname}.jsonl').read_bytes()
    assert hashlib.sha256(raw).hexdigest()==digest
    for row in map(json.loads,raw.splitlines()):
        if row['thread_id'] in ids:
            src[row['source_id']]=row

def ev(sid, tag):
    label,quote=tag.split('|',1) if '|' in tag else ('0',tag)
    field='title' if label=='t' else 'text'
    if label not in ('0','t'): sid+=f':comment-{int(label):04d}'
    t=src[sid][field]
    assert t.count(quote)==1, tag
    i=t.index(quote)
    return dict(source_id=sid,source_sha=src[sid]['sha'],field=field,start=i,end=i+len(quote),quote=quote)

def validate(e):
    d=src[e['source_id']]
    assert d['sha']==e.get('source_sha',d['sha'])
    assert d[e['field']][e['start']:e['end']]==e['quote']

result=[]
for rid, uses, status, explanation, anchors in verdicts:
    r=rels[rid]
    sid=r['thread_id']
    run=q[r['query']]
    assert run['hits'][r['raw_rank']-run['offset']-1]['thread_id']==sid
    for e in r['evidence']: validate(e)
    extra=[ev(sid,quote) for quote in anchors]
    for e in extra: validate(e)
    docs={k:d for k,d in src.items() if d['thread_id']==sid}
    result.append(dict(id=rid,thread_id=sid,consumer=uses.split(),status=status,decision=explanation,additional_anchors=extra,read_sources={k:d['sha'] for k,d in docs.items()},chars=sum(len(d['title'] or '')+len(d['text']) for d in docs.values())))
for claim in i17['claims']:
    for e in claim['evidence']: validate(e)
assert i17['source_hashes']=={k:d['sha'] for k,d in src.items() if d['thread_id']==i17['source_id']}
assert sum(r['chars'] for r in result)==22632
before=(READER/'prepare-before.md').read_text()
after=(READER/'prepare-current.md').read_text()
v=rows('claim_changes.jsonl')
with (READER/'consumer_changes.csv').open() as f:
    moves=list(csv.DictReader(f))
assert len(moves)==6 and len(v)==12
for m in moves:
    a,b=[x for x in v if x['claim_id']==m['claim_id']]
    assert m['before']==a['consumer_action'] and m['before'] in before
    assert m['after']==b['consumer_action'] and m['after'] in after
    assert b['statement'] in after and b['unresolved'] in after
    assert sorted(r['id'] for r in result if m['claim_id'] in r['consumer'])==sorted(k for k in b['support_sources']+b['counter_sources'] if k.startswith('R'))

s=''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in result)
path=OUT/'candidate_review.jsonl'
if not path.exists():
    with path.open('x') as f: f.write(s)
assert path.read_text()==s
print('16 candidate threads,',sum(r['chars'] for r in result),'characters,',sum(len(r['additional_anchors']) for r in result),'supplemental anchors, 6 action changes and I17 validated.')
