# 汇合Research：实际检索与类别试检

## 范围

本文件只记录实际执行的只读查询及实际采用对象。数据库为：

    /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/state/knowledge.sqlite

工具为同模块knowledge.py，所有调用均显式传--db。没有提交、更新或初始化数据库。本地类别试检读取input/semantic_records_latest.json与本次Research拟稿；它不是持久类别检索，也不是全库召回率或精确率评估。

## 一、数据库现状

实际执行：

    python knowledge.py --db /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/state/knowledge.sqlite status

返回categories=0、semantic_records=0、current_claims=39、report_versions=86、last_round=-1、completed_articles=0。现库已有2234个article、6254个comment来源和13957个块；这些是工具范围统计，不是本次已读或确认独立人数。

因此不执行把@resource_support_referral等草案别名当持久ID的分类查询。K0之后，先用categories获得真实ID，再对semantic检索；旧观点尚未挂新类别时仍补关键词与报告全文。

## 二、共同资格与旧知识接续

### 实际查询一

    search '推荐资格|综排|体测' --scope claim --limit 30 --offset 0

返回1项：A-LOCAL-DESTINATION-CONDITION@1，指向LEG-A-LOCAL-DESTINATION-CONDITION@1。本次只将其视为候选，没有从这一片段引用新制度或改写本轮记录，也没有为凑数量继续读无关对象。

这一结果提示查询词面与旧claim摘要存在偏差，不能将它理解为库中没有其他本校资格知识。

### 实际查询二

    search '本校资格|加分|英语能力|奖助' --scope report --limit 30 --offset 0

返回3份：

- LEG-A-AWARD-RECOGNITION@2。
- LEG-A-FUNDING-SCHEDULE@2。
- LEG-A-LOCAL-ELIGIBILITY@5。

本次完整回读后两份；AWARD-RECOGNITION只保留既有Review所述入口，本次未以其搜索片段形成新事实。LOCAL全文由正确命令导出到research_evidence/report_LEG-A-LOCAL-ELIGIBILITY_v5.md：

    report LEG-A-LOCAL-ELIGIBILITY@5 --format markdown

最初曾误用report ID --version 5，工具拒绝为未知参数，未返回报告；查看DATA_TOOLS的命令约定后改用ID@5。失败命令不算成功回读，没有保留一个空json伪装成报告。

完整回读表明，旧报告能接续外校机会与本校资格的条件关系，但仍带“她”“30/34”的压缩，subject_scope及conditions还写两个来源。当前原文明确“保研34名，我排30名”，随后复试11并选直博；不同关卡及未知性别不得用旧摘要覆盖。本次不修改已提交报告，正式首轮可围绕具体采用部分修订旧知识。[report:LEG-A-LOCAL-ELIGIBILITY@5][src:XH-9455D293E6#text:0001]

## 三、支持真实交付与接收权限

### 宽词试检

    search '服务器|token' --scope source --limit 30 --offset 0

返回30块，达到限额。原始输出保存在research_evidence/q_source_resource_delivery.json。终端宽输出被截断，随后读取全部30个定位ID；没有声称全文阅读30个对象。可见候选混有本人服务器部署技能、考试使用token、研究资源、评论等不同用途。

本次没有翻下一页，因此“返回30”只是这一页结果，不是全库总命中数。未采用其他候选的片段作新事实。

### 按支持动作缩小

    search '报销token' --scope source --limit 30 --offset 0

返回1块：ZH-0BB66E87E6#text:0003。输出保存在research_evidence/q_source_resource_delivery_precise.json。该原文已由本席完整回读，采用文件为：

    /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/08/review_evidence/threads/ZH-0BB66E87E6.md

已知是服务器和token报销真实交付，同时作者称因名额未成其学生。这直接支持给p01-14-support-and-authority与p08-06-referral-and-advice-delivery补资源类；不能从实际帮助推正式接收，也不能因接收未成删掉帮助。[src:ZH-0BB66E87E6#text:0003]

此检索解决的是“已交付的支持怎样与未接收并存”，没有扩展成全库研究资源扫描。

## 四、资助时点与持续就读负担

实际执行：

    search '国助|先扣再返|到账' --scope report --limit 30 --offset 0

只返LEG-A-FUNDING-SCHEDULE@2，输出保存为research_evidence/q_report_funding.json。随后完整读取原14篇已导出的精确版本及69B9原文：

    pilot/articles/14/review_evidence/report_LEG-A-FUNDING-SCHEDULE_v2.md
    pilot/articles/14/review_evidence/thread_ZH-69B9CF5FC6.md

以上两路径相对A_rolling模块根，不是本汇合目录。本次采用69B9的个人扣返、十个月国助、所补和一次性高温补贴口径；未重新核外部官网，也未将旧报告中的外部核查充作本次新验证。F07的其余内容沿第14篇已复核记录继承，没有在本次宣称重读全文。

可接续的差别是名义学费与预缴现金、年度总额与具体月份、平均奖助与个人可得；一次发放1200相当于两个月600，不说明空档月份当时已收到钱。生活资助也不自行验证当前意见文的“学费补科研”资金来源。[src:ZH-69B9CF5FC6#text:0001][report:LEG-A-FUNDING-SCHEDULE@2]

## 五、本地类别试检

以同一269条最新已复核记录为输入，按categories直接筛选；按Research已决定的12条修订生成后再比较成员。完整成员变化见local_retrieval_trials.json。

| 类别 | 输入条数 | 拟稿条数 | 真正改变的成员 |
| --- | ---: | ---: | --- |
| 资源支持 | 18 | 20 | 加p01-14-support-and-authority、p08-06-referral-and-advice-delivery |
| 生活条件 | 39 | 42 | 加p01-17-portfolio-conditions、p01-21-pressure、p02-19-pressure-support |
| 同伴 | 17 | 18 | 加p04-38-aspiration-and-gates，仅就0031明确的同伴机会信息 |
| 准备 | 84 | 84 | 加p08-09-specific-background-and-preparation-query；去p03-09-difficulty-perception |
| 信息确认 | 82 | 82 | 加p05-14-trial-choice；去p02-17-social-identity |
| 来源生产 | 112 | 114 | 加p01-33-extra-hit-comment、p01-34-history-inheritance |

这说明类别总数相同不能代替成员质量检查：准备和信息确认的总数都未变，却分别补回具体问题与具体确认，移出纯难度感想与纯身份候选。其他类别仍可交叉，不要求一条记录只命中一个入口。

对未改变的边界也保留明确判断：p12-10-support-entry-versus-participation不是竞争互动；p09-06的fellowship尚不明用途与个人经济条件，经济问题需要联资源类及具体词项先核，而不在预算中当作确定生活收入；p13-07泛称培养目标与p13-11实际课程参与分别使用。

## 六、检索的实际停止位置

重要关联已经具备：共同资格有完整当前原文和旧报告；资源交付有完整0BB；费用时点有完整69B9与资金报告；身份措辞有两条完整评论及元数据；类别新增/精简均能回到具体已有记录和采用证据。因此没有继续扩大宽词页数、补全未使用候选，或重复全部原文及全库审计。

本地试检不证明整个词典没有其他漏挂，也不估分类总体精度。最终Review可以依据完整草案和逐项理由裁定；Main/Root负责其后的整体检查、持久提交和最终文件统计。
