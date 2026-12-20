"""Build only the current pilot Review artifact; never writes the knowledge database."""
import json
import re
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
baseline = {x['ref']: x for x in json.loads((RUN / 'input/categories.json').read_text())}
categories = []

def revise(ref, *, definition=None, boundaries=None, examples=(), retrieval_terms=(), name=None, logic_use=None):
    old = baseline[ref]
    out = {'ref': ref}
    if name is not None:
        out['name'] = name
    if definition:
        out['definition'] = old['definition'] + ' ' + definition
    if boundaries:
        out['boundaries'] = old['boundaries'] + ' ' + boundaries
    if examples:
        out['examples'] = old['examples'] + list(examples)
    if retrieval_terms:
        out['retrieval_terms'] = list(dict.fromkeys(old['retrieval_terms'] + list(retrieval_terms)))
    if logic_use:
        out['logic_use'] = old['logic_use'] + ' ' + logic_use
    categories.append(out)

revise('@preparation_practice',
    definition='包括统考多科准备、独立练习、限时混合任务、错因诊断、讲解和重做，以及根据反馈调整题量、难度与先后次序。',
    boundaries='听过课程、看懂答案、独立重做原题、完成未见变式和正式考试得分分别保存。跨套分数变化须核难度、时间和熟悉度，不把重做满分等同迁移，也不由一项训练与成功共现估净效果。基础/强化标签、年份、版本、解析可得性要连实际内容核；作者后来推荐不倒填本人过去使用。模拟分数归准备反馈，不能充作正式分数线。',
    examples=[
        '本人2021年3—5月听课少练、6月中断、11月李六70多后逐题弄懂，后续套卷表现上升；同时总投入提高，各套难度未控制。[src:ZH-181FF875CA#text:0033][src:ZH-181FF875CA#text:0034]',
        '大工跨考者由每日一张改两张后，因疲惫和无暇复盘降回一张；另一在职评论者每日约4小时、讲义三遍、数二112且复试后失利，条件不同不能定统一题量。[src:ZH-8E4BBE864C#text:0002][src:ZH-181FF875CA:comment-0194#text:0001]',
        '评论0141问新版基础含强化时是否仍跳数一部分；0085核杨威基础/强化讲义名和版本，不能只按阶段标签选资料。[src:ZH-181FF875CA:comment-0141#text:0001][src:ZH-181FF875CA:comment-0085#text:0001]'],
    retrieval_terms=['独立做题','复盘','错题','限时','同卷重做','李六','模拟卷','无暇复盘','基础三十讲','满分线性代数','详解','换老师'],
    logic_use='比较资源如何转成实际输出及反馈如何进入下一轮学习；交叉总分投入和生活条件类，判断训练安排的可执行性。')

revise('@program_degree',
    name='专业、学位、科目组合与培养路径',
    definition='统考科目组合、卷种及其切换也是入口的一部分，须连同目标项目、学位和当届要求保存。',
    boundaries='数一/数二、11408/22408本身不能自动填成学硕/专硕或学校。切换科目、换校、变学位分别确认；读者目标分不等招生线，缩招预期不等官方已改。',
    examples=[
        '评论0088自报数二转数一；0133因学硕缩招预期决定数一改数二，未明确新学校或新学位。[src:ZH-181FF875CA:comment-0088#text:0001][src:ZH-181FF875CA:comment-0133#text:0001]',
        '评论0136权衡数一目标80与数二需要120；0197报告24一战22408表现不理想，25的11408仅为再考计划。[src:ZH-181FF875CA:comment-0136#text:0001][src:ZH-181FF875CA:comment-0197#text:0001]'],
    retrieval_terms=['数学一','数一','数学二','数二','数三','11408','22408','转考','跨考','科目组合'],
    logic_use='比较切换后的目标要求、可迁移内容与新增缺口；同一课程名不替代实际考试任务。')

revise('@portfolio_exit',
    name='目标选择、投递组合、备选与退出',
    definition='纳入统考、保研、考公、工作和再考之间的取舍，以及成功故事、周边榜样、家庭支持和进度判断怎样进入具体目标选择。',
    boundaries='情绪鼓舞、形成愿望、制订计划、报名、退出与获录取分开。未具名offer不补为就业或录取，放弃保研不自动等于已获推免资格；尚未报名的条件式目标不补实际报考。',
    examples=[
        '评论0033说已放弃一个拿到的offer备考，未说明offer性质；0099说八月放弃保研冲考研，未说明是否已获本校资格。[src:ZH-181FF875CA:comment-0033#text:0001][src:ZH-181FF875CA:comment-0099#text:0001]',
        '评论0118明确刚报名软微，0198则计划正式报名前若达到自身标准才选软微；二者不是同一选择端点。[src:ZH-181FF875CA:comment-0118#text:0001][src:ZH-181FF875CA:comment-0198#text:0001]'],
    retrieval_terms=['考公','在职跨考','二战','三战','放弃保研','offer','报名软微','还愿','沉没成本','自我怀疑'],
    logic_use='先核实际选项和行动，再比较故事激励、目标分、资源和机会成本，不能用他人成功代替本人可行性。')

revise('@information_confirmation',
    name='申请与备考信息的需求、渠道与确认',
    definition='包括课程/书籍阶段和版本、练习完成程度、能力诊断、剩余时间、复试准备与培养生活安排的具体确认需求。',
    boundaries='当前更新正文不能自动充作较早评论的当时答复；同书名不同年份、基础与强化、内部与公开版本分别核。提问中已有的准备动作仍保存，不能因未答把问题全部降为无信息。',
    examples=[
        '评论0053/0128问旧版沿用，0062问新书新课未出时怎样接续，0114比较26/27版；这些是有具体版本对象的信息缺口。[src:ZH-181FF875CA:comment-0053#text:0001][src:ZH-181FF875CA:comment-0062#text:0001][src:ZH-181FF875CA:comment-0114#text:0001][src:ZH-181FF875CA:comment-0128#text:0001]',
        '评论0016/0044/0106/0109追问作者复试及背景，0132另问专硕住宿；已报复试83不能回答这些过程问题。[src:ZH-181FF875CA:comment-0016#text:0001][src:ZH-181FF875CA:comment-0044#text:0001][src:ZH-181FF875CA:comment-0106#text:0001][src:ZH-181FF875CA:comment-0109#text:0001][src:ZH-181FF875CA:comment-0132#text:0001]'],
    retrieval_terms=['还来得及','基础强化','旧版','新版','26版','27版','住宿','评估能力','换老师','死磕多久'],
    logic_use='把每个问题落到需要何时、哪个版本或哪项真实过程信息，不将未采集回复当成没有答复。')

revise('@source_production',
    definition='长期更新经验帖、免费文章与收费教学、课程重制、筛题服务和用户回报的版本归属也属于来源生产过程。',
    boundaries='标题经历年、正文更新日、资源版本、采集年和评论事件年分别记；后记也可能插入后续事件。本人旧成功不能验证后来产品。还愿不统一表示录取或完整执行，读者评论不等付费全体样本。相同作者键甚至大量聚集仍须核身份与事件，重复完整正文可证内容重复，不自动证该键下全部材料同人。',
    examples=[
        '22考研帖子面向27更新，2026年1月多次改动，2022后记又插2024减重；关联帖明确2021本人备考及2025课程重制。[src:ZH-181FF875CA#text:0002][src:ZH-181FF875CA#text:0035][src:ZH-03BF6EE1FD#text:0014]',
        '作者免费分享经历并销售思维课，可同时成立；增加周测是自报动作，学生截图无载荷，少走弯路是作者效果评价。[src:ZH-181FF875CA#text:0003][src:ZH-181FF875CA#text:0025][src:ZH-03BF6EE1FD#text:0015]',
        '评论0192自报23数一126，虽称跟帖却不愿复盘，最终仍希望上岸；不能用该回报认证当前27版课程。[src:ZH-181FF875CA:comment-0192#text:0001]'],
    retrieval_terms=['更新日志','持续更新','早鸟价','思维课','周测','反馈截图','还愿','部分采用','同键聚集','2021备考','课程重制'],
    logic_use='追踪经历、建议和产品的先后及证据转移，按实际使用版本评价回报；主体键与叙述互指交叉核。')

revise('@gate_opportunity',
    boundaries='含上岸或还愿的句子仍须核语用。无愿望/条件标记的直接结果宣告保留已知结果，不因缺学校/分数而取消；上岸后再来的条件式、插眼目标和明确愿望不能自动算已录取。对无法裁定的短句保留原文和目标属性，不把某个未知属性变成整项未知。',
    examples=[
        '评论0017明确24数一122并已上岸，学校未知仍保留结果；0064只说进复试，0192数一126却仍希望最终上岸。[src:ZH-181FF875CA:comment-0017#text:0001][src:ZH-181FF875CA:comment-0064#text:0001][src:ZH-181FF875CA:comment-0192#text:0001]',
        '0149直接宣告2025一战上岸，不能从同键0146补东南；0153上岸了来还愿兼有条件式解释，0167插眼重邮上岸亦未定，不强计确定录取。[src:ZH-181FF875CA:comment-0146#text:0001][src:ZH-181FF875CA:comment-0149#text:0001][src:ZH-181FF875CA:comment-0153#text:0001][src:ZH-181FF875CA:comment-0167#text:0001]'],
    retrieval_terms=['还愿','出成绩','进复试','上岸了来还愿','插个眼'],
    logic_use='复核回访短评时将可确定的分数、目标、参试和接收各自保存，避免把意向转成已完成事件。')

categories += [
    {
        'ref': '@score_constraints',
        'name': '总分、单科门槛与科目投入',
        'definition': '升学考试中总分、单科、复试和综合成绩的条件关系，以及学生据此提出的目标分、跨科投入、短板和风险判断。纳入规则陈述、本人经历、估计、反事实和问题；逐条标明主体、项目、年份和证据性质。',
        'boundaries': '单报成绩由考核类承载，本类须涉及多个约束、门槛或投入取舍。作者所称线、个人目标和核定制度分别记；模考不等正式分数，过总分不推出单科合格或最终录取。不同项目不共用阈值，转卷/换校后的原分数不能直接平移。题量与学习行为另联准备类，科目身份联培养入口类。',
        'examples': [
            '当前本人数学143、初试369、复试83且拟录取，40890.5险过其所称90线，高数学分没有取消另一科边缘风险。[src:ZH-181FF875CA#text:0002][src:ZH-181FF875CA#text:0034]',
            'B9B作者总分过而专业课差1分未过一志愿线，后调剂厦大拟录取；B743作者第二次考中科大应统394，单科均过、总分差1而无缘面试，是两种约束。[src:ZH-B9B07955EC#text:0001][src:ZH-B743FF92CF#text:0005][src:ZH-B743FF92CF#text:0006]',
            '评论0136在数一目标80和数二需要120之间求助，0112担心一天一数学卷挤占408；个人目标不是已核招生线。[src:ZH-181FF875CA:comment-0136#text:0001][src:ZH-181FF875CA:comment-0112#text:0001]'],
        'logic_use': '召回优势科目以外仍卡在哪个关口，比较增加某科投入是否挤压其他缺口；先核具体项目要求及个人薄弱项，不从单例制定统一时间比例。',
        'retrieval_terms': ['总分过线','单科线','差1分','90.5','408','科目投入','目标80','目标120','复试成绩','英语59','394']
    },
    {
        'ref': '@study_conditions',
        'name': '备考生活条件、身心状态与持续行动',
        'definition': '在职、在校或脱产，居住与可用时间，家庭和同伴支持，疲劳、睡眠、焦虑与信心，以及当事人据此继续、暂停、求助或调整的具体过程。用于理解准备方法能否执行和如何维持。',
        'boundaries': '有具体生活条件、状态、应对或行动影响才纳入；一般赞美、表情和许愿不自动纳入。不据情绪诊断疾病，不由睡眠、失败或成功单独定因果，不将用药或熬夜自述写成建议。脱产和在家不自动等于有效时间多，须核干扰、支持和实际动作；考场状态联考核，退出联选择，训练调整联准备。',
        'examples': [
            '本人最后四个月租房，叙述睡眠困难、反复考试梦、低分后受挫与继续学习，不由拟录取把这些状态美化为必要路径。[src:ZH-181FF875CA#text:0033][src:ZH-181FF875CA#text:0034]',
            '在职评论者每天约4小时、数二112及最终失利；全脱产大工作者仍因疲惫及无暇复盘减题量。[src:ZH-181FF875CA:comment-0194#text:0001][src:ZH-8E4BBE864C#text:0002]',
            'E014作者毕业不能留校而回家、称家中干扰大，9月回校后更专心；大工作者则自称在家全脱产时间充足，须比较具体环境功能。[src:ZH-E014A548FC#text:0001][src:ZH-8E4BBE864C#text:0002]',
            '0060因缩招信息焦虑，与朋友母亲通话后继续准备；0197明确家里支持再次备考，未给再考结果。[src:ZH-181FF875CA:comment-0060#text:0001][src:ZH-181FF875CA:comment-0197#text:0001]'],
        'logic_use': '用资源、干扰和恢复条件比较书单、日程和努力叙述，找到可调整的实际环节，不以勤奋/懒惰标签解释全部差异。',
        'retrieval_terms': ['在职','4小时','脱产','在家','回校','租房','失眠','疲惫','无暇复盘','家里支持','焦虑','朋友','母亲','二战','三战']
    }
]

records = []
def add(number, slug, kind, text, cats, evidence, status='reviewed'):
    rec = {'id': f'p04-{number:02d}-{slug}', 'kind': kind, 'text': text,
           'categories': ['@'+x for x in cats],
           'source_blocks': list(dict.fromkeys(re.findall(r'\[src:([^\]]+)\]', text))),
           'status': status, 'evidence_status': evidence}
    reports = list(dict.fromkeys(re.findall(r'\[report:([^\]]+)\]', text)))
    if reports:
        rec['reports'] = reports
    records.append(rec)

add(1, 'temporal-layers', '经历、更新与资源版本的时间层',
    '标题写22考研而面向27更新；正文有2026-01-17/22/25/26日志、2025年9月更换线代推荐，2022-04-01后记又插入2024减重。关联帖明确2021是本人备考年，故当前3—12月过程可落在2021，不能把后来推荐的26/27材料倒填本人实际使用。日志最新日不等采集日，source.year=2022也不覆盖全篇内容。[src:ZH-181FF875CA#title:0001][src:ZH-181FF875CA#text:0002][src:ZH-181FF875CA#text:0015][src:ZH-181FF875CA#text:0032][src:ZH-181FF875CA#text:0035][src:ZH-03BF6EE1FD#text:0014]',
    ['source_production','preparation_practice'], '可见时间自述与关联篇明确补足；未恢复各年旧版')

add(2, 'background-scope', '本人起点和零基础的范围',
    '作者自述末流985电子专业、排名103/133、6月六级489，本科基本未写代码、408四门均未学；3—5月已经看高数线代基础和数据结构，7月还会基本求导积分极限，自评学习能力不错。零基础需按学科/动作限定，不能推成所有数学能力为零。评论0003提醒985起点不同；0105/0109的吉大学弟/也是吉大仅给本科候选，未替正文确认具名学校。[src:ZH-181FF875CA#text:0033][src:ZH-181FF875CA#text:0034][src:ZH-181FF875CA:comment-0003#text:0001][src:ZH-181FF875CA:comment-0105#text:0001][src:ZH-181FF875CA:comment-0109#text:0001]',
    ['background_qualification','preparation_practice','source_production'], '本人背景自报；零基础为须具体化的自称')

add(3, 'scores-and-result', '完整分数结构及明确结果',
    '本人明确报告2022一战跨考北大软微计算机拟录取：政治64、英语一71、数学一143、专业课91、初试369、复试83；后记把408细化为90.5四舍五入到91。四个整数科目分相加369相符。其称数学位列软微数一方向第一，并横比清北多个学院，仅是作者的分数比较，不是多校申请或录取。学位、专业代码、复试形成过程及官方名册未核，未知属性不取消已自报拟录取。[src:ZH-181FF875CA#text:0002][src:ZH-181FF875CA#text:0003][src:ZH-181FF875CA#text:0034]',
    ['assessment_response','gate_opportunity','score_constraints','program_degree'], '本人明确成绩与拟录取；未外部独立验证')

add(4, 'early-preparation', '接触课程、停学和遗忘的过程',
    '本人3—5月看高数线代基础和数据结构但基本没做题；6月忙本专业考试并玩一个月，未学数学；7月觉得线代和数据结构几乎忘光，硬着头皮开强化，却称初期未遇太大困难。这保存早期已接触及随后恢复，不以有效半年删除前期投入。作者用此解释每天动手维持手感的建议；停学、少练和原熟练度未被分离。[src:ZH-181FF875CA#text:0004][src:ZH-181FF875CA#text:0033]',
    ['preparation_practice','study_conditions'], '动作和体验自述；遗忘原因是作者解释')

add(5, 'math-feedback-sequence', '逐卷补缺与表现改善',
    '11月中旬本人第一张数学套卷李六第一套70多，逐题弄懂后第二套95，后四套均分120+，随后所做真题均分140。最后约40天同时加大学习投入，把耳机和吃饭时间用于政治英语。优先保留反馈进入后续训练、表现改善共同出现的局部机制；不同卷难度、熟悉度、总时间和既有能力未控制，不能估复盘净增多少分或把40天推广为普遍足够。[src:ZH-181FF875CA#text:0033][src:ZH-181FF875CA#text:0034]',
    ['preparation_practice','study_conditions','score_constraints'], '本人过程序列与有依据机制候选；净因果效应未识别', 'open')

add(6, 'actual-versus-route', '实际题量与后来路线不能互换',
    '作者自称实际做李林10套加09—21真题共23套，强调考前重做能全会；现行建议一战至少约30套（09—26真题加约15模拟）、往届可增加，并多次反对按数量机械执行。23套是本人自报投入，30余套是后来建议，重做原题全对不等未见题迁移。后记真题段又说10年之后，精确真题覆盖范围仍依不同句子保留，不凭总数强行补齐逐年记录。[src:ZH-181FF875CA#text:0030][src:ZH-181FF875CA#text:0031][src:ZH-181FF875CA#text:0034]',
    ['preparation_practice','source_production'], '实际自述、建议与复测口径分开')

add(7, 'cs-bottleneck', '408覆盖缺口与单科边缘',
    '本人408无先修、少编码，不爱做大题；买王道强化课未看，11月中旬才做第一套真题且需看答案，最后20/21真题没做完、王道8套没做。曾凭旧题约110认为够用，正式考试却自称集中遇薄弱项，估不到85，实际90.5险过其所称90线。旧题信心、覆盖情况、估分和正式得分分别保存；数学143不能替代这一单科约束。[src:ZH-181FF875CA#text:0033][src:ZH-181FF875CA#text:0034]',
    ['preparation_practice','assessment_response','score_constraints'], '同一人的明确准备与结果自述；90线仅该人所述项目/年')

add(8, 'loss-and-regret', '失分回顾与未实施的反事实',
    '作者称数学曲面积分计算扣2、证明不严谨扣5；text0003先谈充分性再说必要性6分扣5，未见完整答卷，不能裁定实际扣分方向。英语作文低分归因于跑题/模板、政治主观27和北京压分为个人解释，不证总体规则。后记设想跟冲刺班、看到押题、找408答疑或能多得分，均未实施，不能编码已使用并有效；评论0199所猜没写已知条件也非阅卷证据。[src:ZH-181FF875CA#text:0003][src:ZH-181FF875CA#text:0034][src:ZH-181FF875CA:comment-0199#text:0001]',
    ['assessment_response','preparation_practice','source_production'], '分数为自报；扣分解释和后悔反事实保留强度', 'open')

add(9, 'allocation-judgment', '跨科投入的可行判断',
    '作者认为数学120后冲140耗时未必划算，建议把部分时间给政治英语专业课；其143与408边缘并存为此提供具体风险背景，评论0112也担心一天一卷挤占408。但数学120不是各项目安全线，材料没有可比边际提分率。可行动的判断是同时核总分、每科缺口、复试要求与剩余可补内容，不能由最高单科制定统一时间比例。[src:ZH-181FF875CA#text:0004][src:ZH-181FF875CA#text:0027][src:ZH-181FF875CA#text:0034][src:ZH-181FF875CA:comment-0112#text:0001]',
    ['score_constraints','preparation_practice'], '作者建议及条件化研究推断；无统一阈值或效果量')

add(10, 'single-subject-gate', '总分过而单科未过的对照',
    'B9B作者报告本科东北理工院校、报TOP3热门专业，总分过但专业课差1分未过一志愿单科线，转调剂并最终厦大拟录取。收到多个复试通知，实际因冲突选择厦大和中科院某所，后来的川大重大通知未参加；系统开放后两天未填厦大，获招办电话指导。确定经历与其混合2022—2024口径的规则攻略分开，不移用为当前规则。例子支持单科和总分约束不同，不证明同样分数在所有项目都失败。[src:ZH-B9B07955EC#text:0001][src:ZH-B9B07955EC#text:0006][src:ZH-B9B07955EC#text:0009]',
    ['score_constraints','gate_opportunity','information_confirmation','source_production'], '本人门槛与调剂经历自述；年份、具体原项目未给')

add(11, 'total-score-gate', '单科过而总分不足的对照',
    'B743作者第二次考中科大应统394，英语59、专业课124，明说单科均过而总分差1无缘面试；多项调剂被拒后开始找工作。其前一年复旦368未进复试、第二年英语由76降至59及复习放松的自述可用于追问科目配置，但不能把英语失利全归因懈怠，也不能把两校不同卷分数平移成换校本会录取。后文420/430稳等是作者当时建议，不作通用门槛。[src:ZH-B743FF92CF#text:0002][src:ZH-B743FF92CF#text:0003][src:ZH-B743FF92CF#text:0004][src:ZH-B743FF92CF#text:0005][src:ZH-B743FF92CF#text:0006][src:ZH-B743FF92CF#text:0007]',
    ['score_constraints','gate_opportunity','preparation_practice','portfolio_exit'], '实际失利和后续行动自述；换校成功为未验证反事实')

add(12, 'target-score-switch', '卷种选择要连目标分',
    '评论0136一战、高数强化到积分、线代将强化完，数一独有和概率未开始，自设数一80但数二需120，称专业课压力一般并问选哪条。作者更推荐一战跨考22408、称数二内容约数一60%，是其建议和粗略判断，未核考纲。此问题显示内容少不等达到目标更容易；须补具体项目、真实线与个人未见题表现，不能把80/120当官方线。[src:ZH-181FF875CA#text:0005][src:ZH-181FF875CA:comment-0136#text:0001]',
    ['program_degree','score_constraints','information_confirmation'], '个人进度、目标与问题明确；制度和可行性未定', 'open')

add(13, 'anticipated-capacity-switch', '缩招预期引发重排',
    '评论0133称目标学硕大概率大幅缩招，已决定数一改数二，觉得近两个月白学，列出1000基础、严选、讲义二刷及660等状态和后续五项方案。保存容量预期—选择改变—准备重排的当事人链；未核官方缩招，也未明确转专硕或新学校。共同知识是否可复用需逐项比较，两个月白学是感受而非已测知识损失。[src:ZH-181FF875CA:comment-0133#text:0001]',
    ['capacity_timing','portfolio_exit','program_degree','preparation_practice','study_conditions'], '预期、已作决定、学习状态及情绪分开')

add(14, 'switch-stages', '科目切换的不同端点',
    '0088明确自报数二转数一并计划7月下补独有部分；0113已学数一一轮、强化中，仅有转数二想法；0187双非科班、挂过科、过六级，在慢进度与未开408下犹豫数二转数一和换校；0197自报24跨考一战22408数学不理想，在家人支持下准备25再考11408，未给两年的最终录取。不能把计划当完成，也不能把数学不理想直接变成明确未录取。[src:ZH-181FF875CA:comment-0088#text:0001][src:ZH-181FF875CA:comment-0113#text:0001][src:ZH-181FF875CA:comment-0187#text:0001][src:ZH-181FF875CA:comment-0197#text:0001]',
    ['program_degree','portfolio_exit','preparation_practice','study_conditions'], '四位/四来源各自阶段分层；不拼统一轨迹')

add(15, 'scope-recheck', '换目标与改纲的准备接续',
    '回读B2-M@4及原文：中山作者原拟北师、凭印象首轮略双线性，转中山后11月才补且自报相关题多不会、高代101；E014作者第二次备考7月遇目标专业课改纲换书，称旧资料失用，9月回校后续备考，最后面试第二、综合第三被录取。当前数一数二切换补了另一种入口变化，仍需核可迁移内容和新增缺口；未定旧资料完全无用或改纲造成全部损失，保留原观点不重复建同义正式claim。[src:ZH-BE7317731E#text:0001][src:ZH-BE7317731E#text:0003][src:ZH-E014A548FC#text:0001][src:ZH-181FF875CA:comment-0133#text:0001][report:LEG-B2-M@4]',
    ['preparation_practice','program_degree','information_confirmation'], '旧完整报告与底层回读；当前增加适用条件')

add(16, 'proof-task-boundary', '证明训练的任务边界',
    '当前作者反对为统考数学极难证明过度耗时，关联帖把选择题快准置于严格证明训练之前；这些是任务取舍建议，不是所有数学专业都可省证明。回读B2-H@3、川大与中山原文，川大建议矩阵/空间两语言反复证小命题，中山强调分块与归纳，川大计算70/证明80估计说的是数分而非高代。按具体卷种、任务及目标缺口分配，原旧观点关于无统一学时比的边界继续成立。[src:ZH-181FF875CA#text:0005][src:ZH-181FF875CA#text:0027][src:ZH-03BF6EE1FD#text:0008][src:ZH-D86214515A#text:0001][src:ZH-D86214515A#text:0002][src:ZH-BE7317731E#text:0003][report:LEG-B2-H@3]',
    ['preparation_practice','program_degree','assessment_response'], '不同考试的明确建议比较；未认证考频或统一配比')

add(17, 'input-and-output', '听课完成不等独立输出',
    '评论0138明确网课过完却未认真思考例题、不会就看答案、没总结，一轮将完觉得忘光；0039虽刷过36讲及部分880仍无法评估能力；0043强化后写套卷发现遗忘。0160/0161同昵称且语句连续，合并为一段听课后仍做题慢、考虑换课的经历。这些提示检查无章节提示的独立选法、计算和限时输出，不只统计听课遍数；未控制练习与起点，不能直接裁老师无效。[src:ZH-181FF875CA#text:0006][src:ZH-181FF875CA#text:0020][src:ZH-181FF875CA:comment-0039#text:0001][src:ZH-181FF875CA:comment-0043#text:0001][src:ZH-181FF875CA:comment-0138#text:0001][src:ZH-181FF875CA:comment-0160#text:0001][src:ZH-181FF875CA:comment-0161#text:0001]',
    ['preparation_practice','information_confirmation','source_production'], '学习者动作与体验自述，教学净效应未识别')

add(18, 'review-actions', '复盘的可操作动作',
    '作者建议说明为什么从条件想到方法、用给不会的人讲题检验，再回讲义同章同类题；0006提出方法前因后果，0076则报告在iPad用思维导图把个例函数抽成特征、写解题步骤并随新变化修订，同时问是否假努力。保存动作与信息需求，不把作者称费曼学习法或本人觉得通透当迁移效果证明。后续可比较未见变式能否独立识别相同结构。[src:ZH-181FF875CA#text:0029][src:ZH-181FF875CA#text:0030][src:ZH-181FF875CA:comment-0006#text:0001][src:ZH-181FF875CA:comment-0076#text:0001][src:ZH-181FF875CA:comment-0116#text:0001]',
    ['preparation_practice','information_confirmation'], '明确方法建议和具体实践；成效待过程检验')

add(19, 'mock-functions', '套卷的多种任务及压力训练边界',
    '作者把套卷用于限时手感、混合知识查缺和对抗遗忘，把模拟卷另用于陌生题应对；真题可能已在讲义出现，学习价值与作为陌生测验的测量价值不同。难卷/缩时等压力训练是其建议，且当前正文给目标120以下者不必过于在意的条件；没有本人的可比训练验证，不能把强压力、噪音或不适写成人人必需。原题重做高分不等现场新题稳定输出。[src:ZH-181FF875CA#text:0025][src:ZH-181FF875CA#text:0026][src:ZH-181FF875CA#text:0028][src:ZH-181FF875CA#text:0029]',
    ['preparation_practice','study_conditions','score_constraints'], '作者任务分解及条件化建议；训练效果未测')

add(20, 'difficulty-diagnosis', '难题投入须有独立诊断依据',
    '作者以看答案仍难想、未来也难用来辨别偏难怪并建议减少投入；但困难感同时可能来自本人缺口，不能单凭不会想到认定题无价值。现可支持按具体考试、常规处理法、剩余时间和其他科机会成本选择题目。关联篇的函数推不出导数等为选项启发式，题干和证明图片不齐，不据其宣传或标题认证通用数学定理/标准答案。[src:ZH-181FF875CA#text:0027][src:ZH-03BF6EE1FD#text:0007][src:ZH-03BF6EE1FD#text:0008][src:ZH-03BF6EE1FD#text:0009]',
    ['preparation_practice','source_production','score_constraints'], '保留作者评价与条件化研究限制；未复证残缺题')

add(21, 'practice-capacity', '题量增加挤占反馈处理',
    '大工作者自报吉大通信跨考应用数学、初试351（政治68、英一66、数分114、高代103）且跨考到该项目；全脱产在家。其从每天一张两科交替增至每天两张，几天后因疲惫和无暇复盘降回一张；复盘包括核条件、反例、推广和反推路径。两篇8E/B559全文逐字相同、成绩背景相同，只计一段经历。它补题量挤占反馈的过程，不证明每天一张对数学一/408或在职考生最优。[src:ZH-8E4BBE864C#text:0001][src:ZH-8E4BBE864C#text:0002][src:ZH-B559951CF4#text:0001][src:ZH-B559951CF4#text:0002]',
    ['preparation_practice','study_conditions','source_production'], '具体调整自述；重复文本去重，人物跨其他贴仍需核')

add(22, 'feedback-resource-access', '答案可得性与学习反馈',
    '正文反复要求选择有详解题目、把讲义当字典查薄弱处，体现反馈资源对自学的重要性。评论0078说1800纸面答案不佳但有汤老师视频可补，是另一人的渠道建议；0168已跟方浩级数，却问其他书采用先积后导时怎样处理不会的题。不能从某一种解法或纸面答案缺点判整份资源不可用，应核能否获得适合自己且可追溯的解释，替代渠道是否实际使用仍未知。[src:ZH-181FF875CA#text:0005][src:ZH-181FF875CA#text:0007][src:ZH-181FF875CA#text:0013][src:ZH-181FF875CA:comment-0078#text:0001][src:ZH-181FF875CA:comment-0168#text:0001]',
    ['preparation_practice','information_confirmation'], '作者资源原则与评论具体补充/问题；未核外部视频内容')

add(23, 'yang-version', '杨威讲义的版本对象',
    '正文推荐强化内部蓝色牛皮纸讲义或红色满分线性代数辅导讲义，排除网上蓝色慕课版，作者称前两者内容几乎相同。0085另分基础满分线性代数和强化辅导讲义，声称市面仅24版、25/26为内部资料并附查看图片。更新日志1月22日说补版本说明，但无评论时间、图像或回复链，不能断言该评论导致改稿，也未实物证两版相同。[src:ZH-181FF875CA#text:0002][src:ZH-181FF875CA#text:0015][src:ZH-181FF875CA#text:0019][src:ZH-181FF875CA:comment-0085#text:0001]',
    ['preparation_practice','information_confirmation','source_production'], '作者和读者的版本陈述，实物及因果时序待核', 'open')

add(24, 'stage-labels', '阶段名、课程覆盖与切换',
    '作者把新版基础三十讲称基础加半个强化并建议作字典；0141因此问是否仍应先跳数一部分，0147担心基础过细挤占强化，0140在重刷基础与按章基础接强化之间犹豫。0053/0128问旧版沿用，0062问新课未出，0114问26/27版；截至2026-01-17的1000/880评价明确针对26版。基础/强化不是跨师资跨年的统一能力等级，应核内容与当前缺口，当前改版不能倒答旧评论。[src:ZH-181FF875CA#text:0006][src:ZH-181FF875CA#text:0007][src:ZH-181FF875CA#text:0018][src:ZH-181FF875CA:comment-0140#text:0001][src:ZH-181FF875CA:comment-0141#text:0001][src:ZH-181FF875CA:comment-0147#text:0001][src:ZH-181FF875CA:comment-0053#text:0001][src:ZH-181FF875CA:comment-0062#text:0001][src:ZH-181FF875CA:comment-0114#text:0001][src:ZH-181FF875CA:comment-0128#text:0001]',
    ['preparation_practice','information_confirmation','source_production'], '具体版本和阶段困惑；没有补历史答复')

add(25, 'course-production', '免费经历与收费教学并存',
    '作者称免费分享经历，同时推广思维课、手稿、大小班和周测；关联帖说明2025下半年高数线代手稿重制、超90%课程重录、后期每天10小时以上小班答疑，27年计划概率重制并提三四百早鸟价。生产、收费和改版为作者自报，未查产品实物；2021本人成功不能验证2025/27产品成效。免费文章与收费服务可同时存在，商业身份本身不裁真假。[src:ZH-181FF875CA#text:0003][src:ZH-181FF875CA#text:0015][src:ZH-181FF875CA#text:0022][src:ZH-03BF6EE1FD#text:0014][src:ZH-03BF6EE1FD#text:0015][src:ZH-03BF6EE1FD#text:0016]',
    ['source_production','preparation_practice'], '生产和价格为来源本人陈述；使用效果未核')

add(26, 'weekly-test-adjustment', '教师筛题及周测调整',
    '作者解释26模拟卷偏难怪且引起学生焦虑，自己给大班、小班各增3次周测并要求回归主流手法/手稿。增加周测和指引是行动自述，学生私聊为转述，少走弯路是作者效果评价，机构怕背锅等是其市场解释；当前与关联文复用同一过程，不增一批独立学员。累计近三千人与近几年每年1000多人口径不同，不相加或算增长率。[src:ZH-181FF875CA#text:0009][src:ZH-181FF875CA#text:0023][src:ZH-181FF875CA#text:0024][src:ZH-181FF875CA#text:0025][src:ZH-03BF6EE1FD#text:0003][src:ZH-03BF6EE1FD#text:0015]',
    ['source_production','preparation_practice','study_conditions'], '动作、转述、市场归因及效果评价分层')

add(27, 'selected-feedback', '宣传效果与可观测载荷',
    '当前成绩、反馈、目录和题例多只剩图片说明；关联帖称押题实录并用往年题串联推介手稿，也说不要抱押题心态。可研究其叙述和推荐逻辑，不能从缺图文字核押中、材料质量或学生提分。23/24回报不能验证2026后加建议，付费千人和201评论不是同一已知分母；需具体版本、使用动作、起点、完整结果及未成功者才可检验成效。[src:ZH-181FF875CA#text:0022][src:ZH-181FF875CA#text:0025][src:ZH-181FF875CA#text:0030][src:ZH-03BF6EE1FD#text:0004][src:ZH-03BF6EE1FD#text:0005][src:ZH-181FF875CA:comment-0010#text:0001][src:ZH-181FF875CA:comment-0017#text:0001]',
    ['source_production','preparation_practice'], '现存文本和采集边界；不估学习/录取率', 'open')

add(28, 'scores-only-comments', '成绩回报不自动含录取',
    '评论0010明确23数一142并还愿；0186只报数一139及数学思维重要。两条保留实际成绩自报，0010年份已知、0186年份未知，均没有明确录取，也没有可恢复的使用版本/训练过程。数字本身不证明某方法造成高分。[src:ZH-181FF875CA:comment-0010#text:0001][src:ZH-181FF875CA:comment-0186#text:0001]',
    ['assessment_response','gate_opportunity','source_production'], '明确分数；其余属性局部缺失')

add(29, 'explicit-admission-comments', '独立评论的已报上岸',
    '0015明确同上岸北大、数三143，未给年份院系；0017明确24数一122且上岸，学校未给；0019明确北邮上岸并自称按方法有用，没给分数和方法版本；0190明确二战上岸并共鸣，学校和科目未知。四来源按各自已知结果保存，不因缺属性取消结果，也不据感谢或共鸣认定完整采纳作者路线。[src:ZH-181FF875CA:comment-0015#text:0001][src:ZH-181FF875CA:comment-0017#text:0001][src:ZH-181FF875CA:comment-0019#text:0001][src:ZH-181FF875CA:comment-0190#text:0001]',
    ['assessment_response','gate_opportunity','source_production'], '明确结果自述；不额外推学习效果或学校属性')

add(30, 'partial-stage-comments', '阶段成果与正面感受',
    '0064说跟帖两年终于进复试，未证明考过两次或最终录取；0084按路线对完答案感觉不错，是考后感受；0184出成绩来还愿兼容出分后回访与等出分再来的表达，能确认其认可态度，不能确认已出分，更未报具体分数或录取。0084/0162同昵称，不能把一次感谢再计一个成功者。各自可确定阶段保留，不因正面语气补最终接收。[src:ZH-181FF875CA:comment-0064#text:0001][src:ZH-181FF875CA:comment-0084#text:0001][src:ZH-181FF875CA:comment-0162#text:0001][src:ZH-181FF875CA:comment-0184#text:0001]',
    ['gate_opportunity','source_production','assessment_response'], '明确到所述阶段，结果缺失不补')

add(31, 'ambiguous-return', '直接宣告与条件式还愿的区别',
    '0149的2025考研一战上岸是无愿望/条件标记的直接结果宣告，保留已报上岸；同昵称0146希望东南，不足补最终学校。0153原话25一战华科，上岸了来还愿兼有已上岸回访与上岸后再来两种语用，无时间戳或后续结果可裁，保留25一战华科表述、终局未定；0167插个眼，重邮上岸更像目标留名但仍保留歧义。Review修正Research将0153明确录取的过强判定，不改写成失败，也不取消其他明确上岸记录。[src:ZH-181FF875CA:comment-0146#text:0001][src:ZH-181FF875CA:comment-0149#text:0001][src:ZH-181FF875CA:comment-0153#text:0001][src:ZH-181FF875CA:comment-0167#text:0001]',
    ['gate_opportunity','source_production','portfolio_exit'], '不同句法语用裁决；0153/0167待明确结果补足', 'open')

add(32, 'partial-adoption', '沿路线但没有执行关键环节',
    '0192明确23考研数一126，基本按照经验帖并加题，同时说讨厌复盘、只愿做新题，仍希望最后上岸。跟帖不等执行全部路线，126不等失败或已录取；该个例既不能证明复盘必要，也不能反证其作用。须保留实际采用程度再比较分数和结局，不能把它并入完整训练后的效果样本。[src:ZH-181FF875CA:comment-0192#text:0001]',
    ['preparation_practice','assessment_response','gate_opportunity','source_production'], '明确分数和行为差异；录取终局未报')

add(33, 'employed-failure', '在职准备与复试后失利',
    '0194工作两年后在职跨考某985，每天利用约4小时休息，张宇高数讲义刷三遍、习题较少；数二112，初试中下边缘进复试、复试普通、最终失利，下一年想考数一。未具名项目不取消已报失败；少刷讲义多做660就能提分是未实施反事实，不能用它证明资料效果。工作、实际动作、阶段结果与沉没成本感受分别保存，不以懒惰单标签解释。[src:ZH-181FF875CA:comment-0194#text:0001]',
    ['study_conditions','preparation_practice','assessment_response','gate_opportunity','portfolio_exit'], '完整但低细节的独立失败自述；补救效果未知')

add(34, 'author-living-state', '居住与身心状态不因成功失去意义',
    '本人最后四个月租房、长期睡眠困难、反复梦见有科目不会、第一次低分后几近哭并说准备二战；考试两天总睡6小时。最后看到拟录取名单，遗憾减轻，唱歌游戏减重与上岸被串成自我肯定。保留前后状态与行动，不把用药、熬夜或极端压力解释为成功必要原因；作者懒狗等概括也不足覆盖其他人的生活约束。[src:ZH-181FF875CA#text:0005][src:ZH-181FF875CA#text:0033][src:ZH-181FF875CA#text:0034][src:ZH-181FF875CA#text:0035]',
    ['study_conditions','source_production','portfolio_exit'], '本人状态和意义解释；不作临床判断或建议')

add(35, 'support-and-continuation', '支持渠道与继续行动',
    '0060自称26考研，缩招信息引起焦虑，与朋友母亲通话、看语录、重读经验帖后表达继续准备及未来报喜；0197明说家里支持再考。0066/0069报告二战临考失眠或焦虑，0196仅三战清华愿望。能保存支持和当时行动端点，不把情绪恢复等同录取，也不假定所有往届生有更多时间和家庭支持。[src:ZH-181FF875CA:comment-0060#text:0001][src:ZH-181FF875CA:comment-0066#text:0001][src:ZH-181FF875CA:comment-0069#text:0001][src:ZH-181FF875CA:comment-0196#text:0001][src:ZH-181FF875CA:comment-0197#text:0001]',
    ['study_conditions','portfolio_exit','source_production'], '状态、支持和计划各按自身范围保存')

add(36, 'environment-function', '在家、脱产与实际环境功能',
    '大工作者称在家全脱产时间充足；E014作者2025毕业后因不能留校而回家，称干扰多、后悔未找更好环境，9月回校后学得专心；B743作者则说二战在小乡村家里比一战压力小。三个主体的在家体验方向不同。Review据完整原文补充：居住地或脱产标签不是有效学习时间的代理，应具体记录干扰、义务、支持、可用时段及调整；不能给出在家必好或必坏结论。[src:ZH-8E4BBE864C#text:0002][src:ZH-E014A548FC#text:0001][src:ZH-B743FF92CF#text:0003]',
    ['study_conditions','preparation_practice'], '不同主体条件比较；不估环境净效应')

add(37, 'reading-to-action', '励志阅读的具体行动端点',
    '0035据帖子制订高数计划，0115说看基础例题学会后赶快强化，0118明确刚报名软微；0099自报8月放弃保研想冲考研，资格是否已获未知。0033说已放弃一个拿到的offer备考，因数学近零进度慢而后悔，读帖后表达继续，offer性质未知。保存计划、安排变化、报名、退出和继续的差别，不将赞美全部升格为申请或成功。[src:ZH-181FF875CA:comment-0035#text:0001][src:ZH-181FF875CA:comment-0115#text:0001][src:ZH-181FF875CA:comment-0118#text:0001][src:ZH-181FF875CA:comment-0099#text:0001][src:ZH-181FF875CA:comment-0033#text:0001]',
    ['portfolio_exit','preparation_practice','study_conditions','source_production'], '各评论明确行动和感受，不补机会属性')

add(38, 'aspiration-and-gates', '榜样故事进入选择而关卡被升格',
    '0031原想放弃考研考公，受就业课及同校学长进哈工大复试影响而动摇，却把后者说成双非上岸C9；可核二手信息只到进复试。0163自称双非信管准大二、转专业失败挂科、经管校区难接触工科资源，受视频鼓舞重拾更高教育目标。0198仍在浙大/软微间选择，计划若正式报名前达到标准才选软微。具体动员可见，报名及终局不能补；别人成功没有替代自己的资源与要求匹配。[src:ZH-181FF875CA:comment-0031#text:0001][src:ZH-181FF875CA:comment-0163#text:0001][src:ZH-181FF875CA:comment-0198#text:0001]',
    ['portfolio_exit','gate_opportunity','study_conditions','background_qualification','source_production'], '行动意向及关卡误读明确；旁人最终结果未核')

add(39, 'interview-unanswered', '复试、履历和住宿缺口仍在',
    '0016问跨考如何复试83，0044问是否被问本科成绩，0106问三无是否无望，0109自称吉大、想跨上交并问奖项科研，0132问软微专硕住宿及作者复试准备。当前作者只有83和拟录取，没有实际问答、科研/竞赛完整背景、住宿答复。关联文补教学生产而未补这些；不能由专硕提问替作者填学位，不能用成功推制度不看本科或不需科研。[src:ZH-181FF875CA:comment-0016#text:0001][src:ZH-181FF875CA:comment-0044#text:0001][src:ZH-181FF875CA:comment-0106#text:0001][src:ZH-181FF875CA:comment-0109#text:0001][src:ZH-181FF875CA:comment-0132#text:0001][src:ZH-181FF875CA#text:0002]',
    ['information_confirmation','program_degree','background_qualification','assessment_response'], '具体问题与未采集答复；83不替代过程', 'open')

add(40, 'learner-evaluations', '师资感受与资源选择的证据层',
    '0037报告听李永乐强化后知识仍难使用；0098说自己近零基础，杨威短课轻松但仅基础不足做考研题、喻老更细；0160/0161觉得张宇读答案并想转武忠祥；0193回顾只跟汤家凤/1800后考得差，归因不能只学一家。它们是使用体验或反事实判断，课程版本、起点、练习和结果不齐，不能汇总成客观师资排名。可召回不同基础、内容覆盖及独立练习的具体条件。[src:ZH-181FF875CA:comment-0037#text:0001][src:ZH-181FF875CA:comment-0098#text:0001][src:ZH-181FF875CA:comment-0160#text:0001][src:ZH-181FF875CA:comment-0161#text:0001][src:ZH-181FF875CA:comment-0193#text:0001]',
    ['preparation_practice','information_confirmation','source_production'], '学习者自评和归因；不能当标准效果测量')

add(41, 'training-choice-questions', '完成数量之外的决策困境',
    '0121报近月做23/24/25超越数一均114/109/115且目标130+，0123列660/880/1000/严选/09—25真题已做仍问要否900；0058同昵称自称26考研并问寒假早开线代强化是否忘。身份键可作同来源线索，缺时间不能按展示顺序定阶段。0130目标数一80、概率零基础问能否放弃级数或直上强化；0075目标110—120、10月中开真题问够否；0122总在一题耗半天，0135/0137问二刷还是开套卷。已有动作、目标和缺口可保存，未见答复或结果不补万能日程。[src:ZH-181FF875CA:comment-0058#text:0001][src:ZH-181FF875CA:comment-0075#text:0001][src:ZH-181FF875CA:comment-0121#text:0001][src:ZH-181FF875CA:comment-0122#text:0001][src:ZH-181FF875CA:comment-0123#text:0001][src:ZH-181FF875CA:comment-0130#text:0001][src:ZH-181FF875CA:comment-0135#text:0001][src:ZH-181FF875CA:comment-0137#text:0001]',
    ['preparation_practice','information_confirmation','score_constraints','source_production'], '具体准备状态及问题；时间、答复及结果未全')

add(42, 'comment-identities', '评论键与重复经历边界',
    '201评论有11组重复昵称键：0002/0118，0012/0172，0024/0035/0195，0027/0028，0058/0121/0123，0084/0162，0130/0139，0146/0149，0154/0183，0160/0161，0175/0176。键支持来源候选而非独立实名；0160/0161语句连续足以合成一段，其余不按排列序构造时间进步。0028考上应该够了只是预期，0027资源评价不能补其正式分数；同键0146学校愿望不补0149录取学校。[src:ZH-181FF875CA:comment-0027#text:0001][src:ZH-181FF875CA:comment-0028#text:0001][src:ZH-181FF875CA:comment-0058#text:0001][src:ZH-181FF875CA:comment-0146#text:0001][src:ZH-181FF875CA:comment-0149#text:0001][src:ZH-181FF875CA:comment-0160#text:0001][src:ZH-181FF875CA:comment-0161#text:0001]',
    ['source_production','gate_opportunity'], '原始元数据与语句实查；同键不是完整人物证明')

add(43, 'payload-and-coverage', '完整已采集阅读与未见回复',
    '本轮完整首读标题1、正文35、评论201共237块。201评论year、parent_comment_id、is_author均空；170条有正子回复数，计644，但不是已采集644条回复。0016等具体问题仍缺可归属答案，作者承诺尽量回复不等已取得答复。0085/0142仅有查看图片，正文反馈/分数截图等无可见图像载荷；不声称原网页没图或无人回答。其余祝愿、感谢、打卡和非升学玩笑已读合并处置，不增申请结果。[src:ZH-181FF875CA#text:0001][src:ZH-181FF875CA:comment-0016#text:0001][src:ZH-181FF875CA:comment-0085#text:0001][src:ZH-181FF875CA:comment-0142#text:0001]',
    ['source_production','information_confirmation'], '输入结构与实际阅读边界；不推上游缺失原因')

add(44, 'author-continuation', '同作者两篇的互补和重用',
    '精确作者键3bc46c860ec46eb63890查询得当前与ZH-03BF6EE1FD两文；两者全文互列标题、22考研身份和叙述相容，足以作同一叙述主体工作连接。续文补2021备考、2025毕业及课程重制、27规划，不补复试问答/学位。大段26模拟卷与周测内容重用只算一次过程；文中他人资料和平台链接不因此成为作者亲历。[src:ZH-181FF875CA#text:0001][src:ZH-03BF6EE1FD#text:0001][src:ZH-03BF6EE1FD#text:0003][src:ZH-03BF6EE1FD#text:0014][src:ZH-03BF6EE1FD#text:0015]',
    ['source_production','preparation_practice'], '真实查询、全文互指与内容相容；事件去重')

add(45, 'prior-knowledge', '资料认识的跨篇接续',
    '亲读第02篇主帖及五评论，并回p02-14/15/20/21/25：它列六门自用归纳资料、有偿且读者仍问知识点/怎么买；第04篇增加持续课程生产、版本重制、筛题与读者行动，仍须分开列出、取得、使用和成效。前03卷别/缺式与实际任务的认识继续作为资料用途边界；未改变p01/p02/p03记录不因本篇省略而撤回，本篇只新增p04记录。[src:ZH-E74C77DB19#text:0001][src:ZH-E74C77DB19:comment-0002#text:0001][src:ZH-E74C77DB19:comment-0003#text:0001][src:ZH-181FF875CA#text:0022][src:ZH-03BF6EE1FD#text:0014]',
    ['source_production','preparation_practice','information_confirmation'], '已复核历史定向回读与当前新条件；不复制未改记录')

add(46, 'comment-candidate-audit', '同昵称关联候选没有补出缺失结局',
    'Review重查三组键：a8200c934367518d得4评论，9575757add1eacb2得1文4评论，31ae8ddccc3c1812得1文1评论。关联内容分别是打听导师的信息渠道、竞赛用途/导师放养意见/深先院工程硕士项目提问、管科九推捡漏意见，没有补0058/0121/0123的最终录取、0149的学校或0192的上岸结果。工程博士录取是E377主帖作者的结果，不能移到其评论0007提问者；78E所说哈佛CSC也是主帖的他人故事。关联主帖source.year不是评论时间，不能据2019/2020/2026给这些评论排个人年表。[src:ZH-C9E57BE755:comment-0010#text:0001][src:ZH-56975EDB5B#text:0001][src:ZH-78E211A208:comment-0019#text:0001][src:ZH-E377375A22:comment-0007#text:0001][src:ZH-F2EEE7190D#text:0001][src:ZH-181FF875CA:comment-0058#text:0001][src:ZH-181FF875CA:comment-0149#text:0001][src:ZH-181FF875CA:comment-0192#text:0001]',
    ['source_production','information_confirmation','gate_opportunity'], '真实查询与对应主帖/评论回读；未获所需结果不等现实中不存在结果', 'open')

add(47, 'broad-author-key', '大量同键候选要求重新核关系',
    'Review发现当前评论0022键前缀与两篇大工跨考稿一致；独立复查完整7ea3fab4a3303065a189返回102篇文章，短前缀返回102文2评论。数量与键只能给关联候选，当前仅问张宇基础接武忠祥强化的0022不足连接到大工应用数学录取；未逐篇读102文，不为该聚合键建立统一人物。两篇大工正文及背景逐字重复可据内容认定同一叙述的重复采集，只计一次，不因同键扩充独立支持；现有查询不能判定哈希碰撞或上游生成原因。[src:ZH-181FF875CA:comment-0022#text:0001][src:ZH-8E4BBE864C#text:0001][src:ZH-B559951CF4#text:0001]',
    ['source_production','preparation_practice'], '作者键实查及两篇全文比对；更广身份关系未证', 'open')

decision = {
    'categories': categories,
    'semantic_records': records,
    'handoff': {
        'research': '将2021本人准备/2022拟录取、后续教学生产、27版建议分层；完整成绩结构、反馈训练、跨科约束和生活条件进入可比较记录。本人143不替代408单科边缘，明确读者分数/机会状态及部分采纳均保留。',
        'review': '先独立首读落盘再读Research。采纳主要机制及两项新类；修正0153条件式还愿被定为明确录取，0149直接上岸仍保留且不补东南；0184出分时间亦不强定。补居住环境功能的异向对照、原题熟悉度与测量用途、资源反馈替代渠道、三组评论关联候选的负核验及102文同键聚合的身份边界。',
        'category_use': '新增@score_constraints、@study_conditions，修订准备/专业入口/选择/信息/来源/机会六类，共14类。旧数组完整继承再追加。总分+关卡查失利约束，准备+生活查可执行负荷，来源+信息查版本/使用，机会+来源复核还愿语用。',
        'semantic_scope': '仅新增p04记录；p01/p02/p03均未修订或撤回。最终汇合按id叠加各轮最新有效完整记录。',
        'next': '补本人复试过程/学位/真实单科规则、2022—2024建议旧版、杨威讲义实物和评论时间、0153/0167明确结果、训练未见变式与各科用时。前01哈威山威、前02复旦初始学位及浙大人数、前03完整公式/卷别/SIMIS问询继续未决。',
        'history_access': 'input/pilot_history.json路径以research/A_rolling为根；前01/02未改记录回各自decision，前03由input/previous/decision.json接续，不以未重复列出视为删除。',
        'database_scope': '只读state/knowledge.sqlite，last_round仍为-1；不提交、不改提示词/数据工具/原始输入，也未访问网络或Library。',
        'read_scope': '本人完整读当前原文237块、同作者续文、七篇主要对照、前02及五评论、三篇新增关联候选；另两篇仅全文正文及命中评论的定向范围。两份完整指定版本报告、当前Research、前03Review/全部24记录及p02五条已读。逐块阅读及实际范围见review.md与review_evidence/reading_disposition.json，不将helper额外评论全文算为本人读过。',
        'helper': '真实fork_turns=none helper=/root/native_main_run/pilot_04_review/comment_audit，状态completed；输入helpers/review_audit_task.md，报告helpers/review_audit/report.md（29998 bytes，sha256=d2535a419d93365e9b4ff29818cf9e1d812570b87e46b4f235a474e07b8826f4），完成清单helpers/review_audit/completion.json（10940 bytes，sha256=df46e4c702bf6d113710f02d18b00ded14e02ff6afe1fe3ab504b718fc56f935）；本人核验其30项输入/查询/产物元数据全部相符，详helpers/review_audit_verified.json。独立意见中0149的结果语用由Review裁决保留直接上岸自述。'
    }
}
(RUN / 'decision.json').write_text(json.dumps(decision, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'categories_delta':len(categories),'semantic_records':len(records),'path':str(RUN / 'decision.json')},ensure_ascii=False))
