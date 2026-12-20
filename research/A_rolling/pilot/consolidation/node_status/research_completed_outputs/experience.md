# 汇合Research经验与真实阅读记录

## 一、阶段、状态和边界

角色Research，kind=pilot，phase=pilot_consolidation。输入根与输出根均为本consolidation目录；阶段规则来自packets/research/context.md、input/CONSOLIDATION.md与模块DATA_TOOLS.md。依汇合说明完整接续已复核发现，按分歧与重要关联定向回原文，没有重新声称读完14篇全部长底层。研究、完整草案、词典、修订和检索交接均已完成，尚待独立Review。

未访问网络、Library或其他会话文件；未改输入、旧交付、提示词、工具和数据库。只读库查询全部显式指定本模块state/knowledge.sqlite。没有向外发送信息，没有提交或发布操作。

## 二、本人实际阅读

### 完整阅读

- 14篇input/pilot_articles/01—14/review.md，逐篇完整读完。
- input/categories.json的20类全部字段，按分块补足首次被截断输出。
- semantic_batches 007—013共115条完整记录：26、19、16、14、20、18、2条。010/011曾合并输出被外层截断，随后将缺失部分和011分段完整重读；没有用截断片段代替这些记录。
- input/CONSOLIDATION.md及DATA_TOOLS.md的研究所用完整约定；packet的共同、角色及研究指南正文，后部冗长资产清单不算完整阅读证据。
- 当前原篇完整thread.md：001、002、003、006、007、008、009、010、011、013、014，含各篇全部已采评论和元数据。
- 原08 review_evidence/threads/ZH-0BB66E87E6.md全文。
- 本次导出的LEG-A-LOCAL-ELIGIBILITY@5完整报告。
- 原14 review_evidence/report_LEG-A-FUNDING-SCHEDULE_v2.md与thread_ZH-69B9CF5FC6.md全文。
- helper的report.md、9项recommended_proposals拟修订完整记录和两项可选精简完整拟记录；没有自动照单应用。

### 定向阅读，不冒充全文

- 原04 thread：ZH-181FF875CA#text:0013、#text:0027，及comment-0031#text:0001完整块。
- 原05 thread：ZH-78E211A208#text:0001完整正文。
- 原05 review_evidence_clean/thread_e815.md：ZH-E815385590正文0003、0004、0005、0009、0010完整块。
- 原12 thread：ZH-158FB1EB3B正文0013、0042、0043、0045、0054完整块。
- 原02 review_evidence/ZH-52B17682D8.md：comment-0001完整评论正文及完整元数据；和当前002/comment0005对照昵称键。
- 原Research：04的学习反馈/复盘/投入段；05的三个培养类别及旧类边界段；12的版本、分化组、学生关联与多科预算段。其他原Research只作索引/既有Review接续，不算本次全文新读。
- input/semantic_record_provenance.json：总规则、路径基准、涉及修订的入口及全部7个多版本ID；没有逐字新读全部索引重复项。生成各条origin注释使用机械latest定位，不代作新的语义判断。
- 已完整读的115条之外，亲读helper提案所涉及原记录及01四条跨篇最新修订；其余001—006的完整阅读由下列真实helper承担。

## 三、真实helper及采用情况

| 项目 | 实际值 |
| --- | --- |
| canonical task_name | /root/native_main_run/pilot_consolidation_research/semantic_boundary_audit |
| 派发 | 真实spawn成功，fork_turns=none |
| 输入 | /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/helpers/research/semantic_boundary_audit/task.md |
| 完整核心范围 | 20类；semantic_batches 001—006全部154条，即01的34、02的29、03的24、04的47、05前20 |
| 状态 | completed，已收到完成消息和最终回报 |
| 产物 | 同目录report.md、proposals.json |
| 父席处理 | 完整读报告与拟修订对象，采纳9项建议及2项可选精简；两项精简中p02-17与文本修订属同一ID，不重复计算 |

helper完整/定向原文与报告阅读在其report.md逐项列明；本席不将这些未经自己重读的底层写成本人新读。helper完成后没有要求继续全库核验或算SHA。未再派其他helper，失败调用不计作完成工作。

## 四、实际遇到的问题及处理

1. **长输出截断。** 词典与语义合并输出曾超预算。词典按5类一组、011按两段补读，010缺段补齐；没有据首屏完成阅读。服务器/token宽查询原始结果已落文件，仅查看全部ID与部分片段，收窄到报销token并用完整0BB原文裁定，不宣称读完30个候选。
2. **版本命令误用。** 起初把report写成ID --version 5，被工具拒绝；回看DATA_TOOLS改为ID@5 --format markdown，成功全文回读。空输出文件已移除，失败命令不当证据。
3. **K0前不存在持久类别。** status显示categories/semantic均0，因此用本地269条试检类别，用关键词查旧claim/report；没有用@alias查库后制造假性无命中。正式首轮必须先取持久ID。
4. **后来新增类别不会机械回补旧记录。** Main的latest只接续相同ID的后篇完整修订；此机制没有错。本席以实际语义用途补旧记录，避免让类别出现时间决定是否能召回同一种过程。
5. **元数据键的关系强度。** 两评论同昵称哈希不等同账号；本次把p02-17收回候选，既不证同人也不制造确定异人。单纯身份未知不自动挂信息确认类。
6. **相对路径和过程语言会漂移。** 旧record里的current_run、review_evidence、input/previous等仍属最新原篇，而非汇合。每条补consolidation_origin、handoff说明全局基准，保留历史文件原状；“本轮已读”也仍表示原篇所述过程。
7. **整体核验及时停止。** 本次只做草案本身所需的结构自检，未重做每一原篇覆盖、哈希、逐文件总检或全库扫描。最终SHA/bytes与整体检查由Main/Root承担。

## 五、实际产出变化

完整草案含20类、269原ID。12条实质修订，共12个类别补挂、2个移除、1条text/evidence_status身份关系修订；所有记录另附origin注释。20类未删、未并、未改别名；保留既有定义、例证、检索词和边界，增加统一用法字段。

本次没有新增独立语义ID或正式观点。新增研究主要体现为跨类比较条件、来源连接强度、后来类别回补、两个泛挂边界精简及正式首轮可执行入口。未取得原件/后续结果继续按具体缺项保存，不将缺属性变成否认已知结果。

交付位置见research.md。Research研究与重要关联已经完成，收口交独立Review；余下是其语义裁定及Main/Root的最终总检和授权提交。
