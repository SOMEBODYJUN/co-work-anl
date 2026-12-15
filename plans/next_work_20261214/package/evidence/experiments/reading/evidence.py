"""Researcher decisions and traced, verifiable text locators. No automatic inference from keyword hits."""
from scout import *
sets=[
('P01','XH-8240A32266:comment-0002','能找到可以的工作，拜托别读研','评论建议','限定已有合意工作机会的情况。并非亲历去向，更不是对一切人的劝退。'),
('P02','XH-8240A32266:comment-0029','保完研去实习了两个月','评论自述','实习改变对工作环境的偏好。'),
('P03','XH-8240A32266:comment-0029','就业推荐表什么的直接不给我，根本报不了名','评论自述','自报报不了名，并未交代具体单位、手续、解决结果。不能把 P01 前提自动当作已满足。'),
('P04','XH-FD97358131','七月研究生教秘联系我签放弃入学申请','作者自述','五月告知导师辅导员、六月毕业、七月另有研究生端动作，标题退学不足以推出已入学后注销学籍。'),
('P05','XH-FD97358131','比如不提供就业推荐，不提供英文成绩单，可能会联系工作单位什么的','作者转述承诺','承诺书提及结果，未核实执行。就业推荐不当然等于 P03 的具体表单。'),
('P06','XH-FD97358131','但是我最后决定考研了，所以这些没什么影响','作者判断','后续用途改变限制的实际重要性。未报考研成功，未说明是否索要表格。'),
('P07','XH-805FE088F7','告知了我的导师我的变动，在原学校办理了退学','作者自述','有 CityU offer 后办理退学，与 P04 不同，不代填 P03。'),
('P08','XH-805FE088F7','一边在深圳实习，一边去香港上课，同时准备秋招','作者自述','实际并行准备不等已拿全职工作，更不是相同学校或同条件下证明 P03 不成立。'),
('P09','XH-4C3C501884:comment-0004','感觉换导师很难','评论自述','有换导难度感受，未实际换导。'),
('P10','XH-4C3C501884:comment-0005','到时候双选的时候换个老师不就行了','评论建议','换导提议依赖尚未正式双选等条件，不据此确定帖主真能换。'),
('P11','ZH-594E47F0E9','我无数次想换导师','作者自述','有换导意向，没有证据已申请或实施换导，不补成制度阻碍。'),
('P12','ZH-594E47F0E9','我可以很骄傲的说毕业了','作者后记','主观不满与后来毕业可并存。')]
lookup={**articles,**{x['source_id']:x for vals in cc.values() for x in vals}}
ev=[]
for key,s,quote,kind,inference in sets:
    r=lookup[s];a=r['text'].index(quote);b=a+len(quote)
    assert r['text'][a:b]==quote
    ev.append(dict(key=key,id=s,sha=r['sha'],field='text',start=a,end=b,quote=quote,kind=kind,note=inference))
query=json.loads((d/'logs/query.json').read_text())
assert query['run'][1]['ids'][3]=='XH-FD97358131' and set(query['run'][-1]['ids'])=={ev[2]['id'],ev[3]['id']}
prior='若可找到合意的工作，评论者 2 建议不读。先核实本人是否能报名，而不能只比较偏好。'
current='应把对替代出路的偏好、可报名、确认可去、实际切换分开。看本人选择哪条路、那条路要求的材料、谁确实不给、是否仍可补办，再判断约束。'
ledger={'source':'researcher-informed, target extension after reviewing first query. Distinct reports, no identity linkage.','evidence':ev,
'claim_versions':[{'id':'K1.1','evidence':['P01','P02','P03'],'claim':prior,'scope':'H6 两处评论对照。'}, {'id':'K1.2','prior':'K1.1','evidence':['P04','P05','P06','P07','P08'],'change':'细化条件，未推翻前件。','claim':current,'consumer':'判断“已可转就业”时，P03=自述报名受限，P05=仅称承诺书写过，P08=秋招准备，无一据此记成已有合意工作或确定不可就业。','next':'找同校同项目当期要求、本人索要及补办时间、报名与确认结果。另查有承诺仍获表与未签承诺仍被拒，以区分规则、执行与时点。'}, {'id':'K2.1','evidence':['P09','P10','P11','P12'],'claim':'换导意愿、同伴给出的时机与实际换导记录须分开。另一人后续毕业不能回答原帖主是否能换。','change':'查到相似意向，仍未找到可直接改变换导可行性判断的材料。'}]}
(d/'logs/claim_versions.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
print(len(ev),'verified spans',time.perf_counter()-t,'end',datetime.datetime.now(datetime.timezone.utc))
