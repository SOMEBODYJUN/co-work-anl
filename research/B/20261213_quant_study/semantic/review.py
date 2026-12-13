"""B's targeted reading notes. Short literal anchors are checked, never used to classify other accounts."""
import json
from scan import read,save,NEW
def review(wide):
    docs=read('select source_id,thread_id,kind,text,sha from source_documents').set_index('source_id')
    h=wide.set_index('application_id')
    cases={}
    spans=[]
    def add(keys,status,anchor,note,mechanism='',timing='',source='',route=''):
        for k in keys.split():
            assert k in h.index and k not in cases,k
            srcs=json.loads(h.loc[k,'source_docs'])
            s=source or srcs[0]
            row=docs.loc[s]
            assert row.thread_id in srcs
            refs=[]
            for a in anchor.split('|'):
                pos=row.text.find(a)
                assert pos>=0,(s,a)
                eid=k+'@'+str(pos)
                spans.append((eid,k,s,row.kind,row.sha,pos,pos+len(a),a))
                refs.append(eid)
            cases[k]=[k,status,'|'.join(refs),note,mechanism,timing,route]
    # All 58 missing attendance values in the specified two-phase, invitation-positive frame.
    add('M01-B-v0.1:A00003','unknown','本人双非rank3入营','评论者仅说入营，校系及阶段由原帖语境继承，发问者不能代填。',source='XH-031BBFAA14:comment-0001')
    add('V8:E0040','yes','虽然笔试做的一坨，面试也被狠狠拷打','本人笔面试回忆。')
    add('V8:E0041 V8:E0042','unknown','我同时入了厦大经院和数院的夏令营，时间正好接着，所以正打算都参加','仅计划参加，两院分开。','adjacent_schedule','intent_only')
    add('V8:E0043','yes','夏令营未参加，参加预推免','同一文中的夏营未参加不能覆盖预推。')
    add('R01-A0185','unknown','厦大数学预推免（寄了候补都没有）','有负结果，是否本人实际到考未明。')
    add('V8:E0039','inferred_yes','具体的记不大清|学校里的饭菜我是真吃不习惯','笔试回忆、入住与就餐合读支持到场。')
    add('V8:E0038','yes','笨人没怎么准备，也能答得七七八八|虽然我很多概念都忘的差不多了，但老师们超耐心','本人作答和面试回忆。')
    add('V8:E0026','inferred_yes','北师大统计学硕：电话通知，六月底进行的，正是考试周的时候，不报销车票和住宿，难度还好，侧重概率论数理统计的内容（offer)','个人回顾含难度、内容，另列入而未去项目，支持本人参加。')
    add('V8:E0029','inferred_yes','山东大学数学学院（学硕）：夏令营报销食宿，也参加了预推免','“也”与两阶段合述支持参加夏营，但细节未分开。')
    add('V8:E0030','yes','也参加了预推免，面试比较友好','山东大学预推免明确参加。')
    add('V8:E0037','yes','今年参加厦大经济学院统计学预推免后|7月16日—17日进行面试考核','原称预推免，7月即已考核，阶段不作一律晚于夏营的时间戳。')
    add('V8:E0036','yes','我在南科大申请的方向也是基础数学/代数直博|我是代数组第一个面试的','与当前 A 记录同一叙述，分析仅一次。')
    add('V8:E0035','yes','抽到了下午面试|在面试时我已经有保底的offer','已有保底仍参加，保底获得时间相对参营决定不明。','alternative_reported','by_interview')
    for num,txt in [(6,'北理工-经济学院-金融'),(23,'中山大学-国优计划-应用统计+学科教学（数学）'),(29,'武大-湖北国家应用数学中心-数据科学\n武大-数学与统计学院-应用统计'),
                    (30,'武大-数学与统计学院-应用统计'),(32,'北师-数学科学学院-学科教学（数学）\n北航'),(33,'北航-人文社会科学学院-学科教学（数学）\n中南大学'),(39,'北理-数学与统计学院-数据科学\n山大')]:
        add(f'M01-A-v0.2:XH-202B7AFE17:A{num:03d}','unknown',txt,'列入入营或入面清单。相邻项标没去，本项未标，仅作完整标记假设的敏感性。','unmarked_list')
    add(' '.join(f'V8:E{n:04d}' for n in range(15,23)),'yes',
        '简单说下参加的学校，武汉大学，南开大学，中山大学，中国科学技术大学，南京大学，厦门大学，西安交通大学，南方科技大学。|几乎全程都是线上参加',
        '本人逐校列参加，线上为整体描述，不能逐校升级成全线上或完整考核。','mostly_remote_portfolio','retrospective')
    add('M03-A-v0.1:11-0047','unknown','南理计算机、南航ai、深大计算机、华师计算机均入面了|南理今年的操作实在太迷了','入面与别人收到优营均不能证明本人到场。')
    add('V8:E0023 V8:E0024 V8:E0025','yes','笔者在参加人大统计与大数据研究院、复旦管院DS&amp;BA和南开统计研究院的夏令营后','本人列举三校。人大直博转专硕在参营考核之后。')
    add('M03-A-v0.1:11-0002','unknown','中国科学技术大学信院六系硕士Y/Y夏令营没入，预推免入了','初筛与 offer 不自动证明到考，另述早期导师考核不移给预推。')
    add('V8:E0010','yes','中山公卫学院卫生统计|我的英文水平非常有限（六级490+），所以文献翻译与名词解释均直接gg','第一人称笔面回顾，带公众号编辑署名。')
    add('V8:E0011 V8:E0012','inferred_yes','西交、北理数学学院统计：仅有面试|我准备了ppt，并且重点突出了我的两项大创','合述两项面试，结合作者称有五校考核经验作支持推断。')
    add('V8:E0013','yes','厦大经济学院统计：夏令营活动周期较长|我被问到的问题是：选择你的一个项目做介绍','本人面试。')
    add('V8:E0014','yes','对外经贸统计学院：我参加的是预推免','本人参加。')
    add('V8:E0001','yes','26号就赶到上海去复旦报到了|我被安排到当天下午面试','新 A 追查过的金融与应统共卷。只记本人应统，不能增加金融考生。',route='new_A_finance')
    add('V8:E0002','yes','南开大学统计与数据科学学院统计学学硕本校夏令营开的最早|面试的时候我极度紧张','本人参营，后来候补转正拒绝，不是未去考核。',route='new_A_finance')
    add('V8:E0007','no','人大统计与大数据研究院应用统计专硕（候补入营，未参加）|竟然候补入营成功了，不过出于一些原因就拒掉了','后记补录机会，理由未明。',route='new_A_finance')
    add('ZH-B8404EDAE7:AP011','no','浙江大学计算机学院专硕✅没去复试','与同一篇表格的旧编码重复，只留一次。')
    add('ZH-0BB66E87E6:AP003 ZH-0BB66E87E6:AP004 ZH-0BB66E87E6:AP006 ZH-0BB66E87E6:AP007','no',
        '东南大学网安没去天津大学医学院没去东秦计算机去了当玩去的，hh深圳大学人工智能没去苏州大学计算机没去|所以把之后所有的预推免都推掉了|第二天，我就收到了老师和我说他要了别人',
        '本人自述误以为北邮导师能保证名额，明确未去四项。具体哪个邀请先于承诺不逐项推断。','perceived_mentor_security','portfolio_only')
    add('R02:66:复旦:summer R02:66:武大:summer R02:66:科大:summer','unknown','最后申请的四所学校里有三所通过（复旦，科大，武大，哈深没过）','只列筛选结果，未逐校指认参营。')
    add('M03-A-v0.1:11-0027','unknown','求真数学与人工智能学硕：入营无offer，8.27左右；只有预推免','考题难度叙述支持可能参加，未见本人答题或明确参营，进入单列敏感性。','possible_participation')
    add('V8:E0034','yes','我的笔试和机试成绩都不错，所以面试相对轻松','本人考核回忆。')
    add('ZH-6B914725D8:AP020','no','华中科技大学计算机学院✅，但是没去，和北航撞车了','本人陈述与北航冲突。','schedule','at_decision')
    add('R01-A0314','unknown','本校学硕✅️✅️直接给offer','可能无到考环节，保留入口，另做去除敏感性。','possibly_no_assessment')
    add('R01-A0033','unknown','拿了陈所的基础数学优营，最后去了哈尔滨','评论者只称优营和后续去向，不能用正文作者的南开面试代填，陈所规范名也需再核。',source='ZH-DA4AFAA711:comment-0003')
    add('R02:D6:CAS:summer2019','unknown','我当时收到了北大叉院和中科院经管的入营通知','参营描述未明确分别参加两校。')
    add('ZH-79D99E2864:AP004','no','拿到东南offer之后，再三权衡，选择放弃参加厦大AI院的预推免|过了实验室的面试以及进了厦大AI院的预推免','实验室已面，学院没去。已有另一机会且考虑方向与导师不确定。','alternative_reported','before_forfeit')
    add('M02-A-v0.1:07-0115','unknown','人大工程硕博（信院、智慧治理）入营没完整参加|信院参加一半收到了南大offer，后面就没参加','合述并未落实到智慧治理是否开始考核，信院另计。')
    # Targeted discriminating evidence on already-coded records. Keep source-specific phases.
    add('A3:XH-A240D3AB0A:AP001','inferred_yes','夏令营：复旦数院应统，上交数院应统|上面的4个项目我是全入营了的|就已经拿到了🥚的优营结果','完整清单且第一项目优营，与 A3 参营声称相容。')
    add('A3:XH-A240D3AB0A:AP002 A3:XH-A240D3AB0A:AP003 A3:XH-A240D3AB0A:AP004','no',
        '夏令营：复旦数院应统，上交数院应统|预推免：人大统院应统和人大统计与大数据学院应统|上面的4个项目我是全入营了的|在上交和人大出入营结果前就已经拿到了🥚的优营结果，就选择放弃上交和人大的参营机会',
        '本人早获复旦数院优营，放弃上交和人大两个不同学院。','alternative_reported','before_invite')
    add('M01-B-v0.1:A00136 M01-B-v0.1:A00137 M01-B-v0.1:A00138 M01-B-v0.1:A00139','no',
        '进面南开统计数据硕士，同济无人智能中心，天大智算预推免，中科院计算所。但已有清华offer，均明确书面放弃','保留已有旧四行，未再加四项 A5 同源记录。','alternative_reported','before_forfeit')
    add('M01-B-v0.1:A00130','no','进 国科大叉院夏令营？，因考试冲突，未参加','入营原文带问号，冲突未参加明确。','schedule','at_decision')
    add('M01-A-v0.2:ZH-1339832528:V2A033 M01-A-v0.2:ZH-1339832528:V2A035','no','北师大和南开都是应用统计专硕，由于和华师的笔试时间完全撞上了，遂放弃复试','冲突项目简称保留。','schedule','at_decision')
    add('M01-B-v0.1:A00153 M01-B-v0.1:A00155 M01-B-v0.1:A00157','no','中南计算机否和山大软件冲突了，没去|华南理工软件否和山大软件冲突了，然后加上太远，就没去|南航人工智能否和山大软件冲突了，没去','同一冲突源压掉多个项目，其中一项亦考虑距离。','schedule','at_decision')
    add('M03-A-v0.1:11-0045','no','吉大AI学硕入了，但期末考试冲突没去','与期末考试冲突。','schedule','at_decision')
    add('M03-A-v0.1:11-0023','no','西南交通大学（时间冲突，没有参加）','与其他安排冲突。','schedule','at_decision')
    add('R01-A0021','no','厦门大学基础数学（因为是线下的时间冲突，放弃参营）','仅正文作者。','schedule','at_decision')
    add('R01-A0164','unknown','中国人民大学ISBD研究院  应用统计专业硕士  参营后放弃|我选择了人大统院参营，人大ISBD只由于时间冲突就放弃了','概览称参与后放弃，详述称时间冲突只去另一院。到考不明，移回未知。','schedule_conflicting','unclear')
    add('R01-A0125','no','国科大数学与系统科学学院✅️鸽鸽一听到要考数分高代头就炸了，没准备，故鸽','考核要求及未准备，未臆定为何未准备。','assessment_burden','at_decision')
    add('R01-A0126','yes','国科大叉院✅️鸽鸽参加了笔试，通过后没去雁栖湖','参加过笔试即进入，不把集中活动未去等同全部未去。','partial','during')
    add('R01-A0133','no','北大人工智能研究院✅️鸽鸽第一年开，联系的导师是AI4S方向，因为当时在浙大线下实习，且与pku大数据冲突，故鸽','实习和时间冲突并存。','schedule','at_decision')
    add('R01-A0135','not_invited','交大cs❌️❌️❌️释放了zgca后直接报的硕士','原文自述直接报硕士未入，院校据上下文推断，不纳入已获邀。',route='new_A_direct_master')
    add('R01-A0144','yes','交大CS✅️✅️✅️走的lab联培的挂靠学博|因为AI Lab那边的导师给找了一个在交大CS这边挂靠的导师','同篇预推转联培挂靠路径，与仅投硕士概述有张力，不视为与夏营相同路径。',route='new_A_joint_PhD')
    add('M02-A-v0.1:07-0114','yes','信院参加一半收到了南大offer，后面就没参加|面试没去，不太了解了','笔试机试后才退出，先前机会不能反向解释是否开始。','alternative_reported','during')
    add('M02-A-v0.1:07-0117 M02-A-v0.1:07-0118 M02-A-v0.1:07-0119','no','浙大软院直博入营没去|并且当时有offer了，所以索性直接不去了。北航软入营没去有offer了，就没去同济（第二批）入营没去有offer了，就没去','已有其他机会后放弃，浙软还考虑导师情况。','alternative_reported','before_forfeit')
    add('R01-A0305','no','未参加一是当时不太想读博了，二是保研保得有点累了且考核太难','学位意愿、疲劳、难度并存。','assessment_burden','at_decision')
    add('R01-A0307','no','未参加一是保研保得有点累了，二是RUC稳了有点摆','本人认定另一项稳妥，另有疲劳。','perceived_security','before_forfeit')
    add('M01-A-v0.2:ZH-2515DC369B:A023','yes','刚到北航同济就出结果了，所以当时已经是抱着来耍的心态了','已赴考才得知另一结果，不能解释最初出发。','alternative_reported','on_arrival')
    add('V5:A049','no','北京理工大学珠海应用统计（报着玩玩，入营了没参加）|因为当时已经确定好西交选好老师了','已确定西交并选导师，不等于有学校正式拟录取。','settled_preference','before_forfeit')
    add('V5:A033','unknown','中山大学珠海数学|中山大学计算机学院计算数学|夏令营参营：同济、中山、武大、华科、西交|中山大学珠海数学这是我第一个参加的夏令营','学院级归属仅一处中山简称。V5-p2 对第二个中山项目保留未知，故不按 B9 置零。','ambiguous_subunit')
    add('ZH-6B914725D8:AP013','yes','最后也是拿到一个高位候补，并且候补成功，但是南软好像学制改3年并且不能自由实习，我就没去了','未去为后期选择，非没去考核。','decline_after_assessment','after')
    add('ZH-B8404EDAE7:AP009','yes','中国科学院大学自动化研究所硕士✅offer|纯简历面，无英语数学和专业课|本人入营前有陶瓷老师，加上第一批优营，顺利拿到offer','当前项目有参与证据，和旧自动化研究所同一行。')
    add('XH-A65F0F8AB9:AP002','yes','我第一时间就投递了山东大学数学学院|终于在面试的那一天，老师看重了我','回忆同一预推，V5和B9只留一次。')
    add('XH-7A96BDD136:AP001','yes','我是代数组第一个面试的','同一南科大数学夏营面试，只计一次。')
    add('V5:A029 V5:A030 V5:A031 V5:A032 V5:A034','yes','同济大学计算数学、中山大学珠海数学、武汉大学应用数学、华中科技大学计算数学|中山大学计算机学院计算数学、西安交通大学计算数学|夏令营参营：同济、中山、武大、华科、西交|中山大学珠海数学这是我第一个参加的夏令营','同一夏营清单；按 V5-p2 细项核对，双组只保留一套。')
    import pandas as pd
    notes=pd.DataFrame(cases.values(),columns='application_id review evidence_ref assessment mechanism explanation_time route_note'.split())
    span=pd.DataFrame(spans,columns='evidence_ref application_id source_id source_kind source_sha start end quote'.split())
    assert span.evidence_ref.is_unique
    assert set(h[h.include.eq(1)&h.phase.str.startswith(('pre','summer'),na=False)&h.activity_entry_value.eq(1)&h.attendance_value.isna()].index)<=cases.keys()
    current=json.loads(NEW.read_text())['conclusions']
    assert 'ZH-4807042AA2' in current['A']['observed'] and 'ZH-1526FB067A' in current['B']['within_person']
    save('reading_notes',notes)
    save('reading_evidence',span)
    return notes
if __name__=='__main__':
    print(review(read('select * from application_analysis_wide')).review.value_counts())
