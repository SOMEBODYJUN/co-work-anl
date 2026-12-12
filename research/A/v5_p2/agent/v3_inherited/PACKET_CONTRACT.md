# 逐篇研究包协议 agent-reading-3.0
一个原文thread对应一个JSON文件；评论共享thread_id但source_id独立。此协议通用，保研仅为适配层。JSON是可计算的唯一事实存储，CSV由运行器生成。
## 顶层字段
`schema`固定`agent-reading-3.0`；`thread_id`原文ID；`source_type`实际经历/混合/规则/建议/评论讨论等；`goal`研究任务；`memo`有研究价值的综合认识（可包含机制、条件、反例）；`entities`、`records`、`reading_map`、`questions`、`searches`、`links`均数组，可为空但有事实时不得省略。
## Entity
`id`：`<thread_id>:P001`等稳定局部ID，按需P(人)、U(未确认评论发言者)、AP(申请候选)、RE(研究)、OP(其他机会/任务/发展对象)；可扩展。`kind`为类型，`name`原词或保留范围的标签，`role`为实际/候选/第三方/建议等，`attrs`对象属性。AP建议attrs包括stage、degree、direction、effect、notes；不需要的信息留null。一个对象只建立一次；别名/跨篇候选用links。
## Record
`id`唯一`<thread_id>:R0001`；`kind`为observation,event,behavior,assessment,claim,inference之一；`actor`局部主体ID；`object`局部对象ID或null；`phase`事件时段、阶段、相对时间或unknown；`feature`具体构念；`value`可为数值/文本/布尔/数组/结构JSON；`mode`区分self_report、reported_requirement、reported_third_party、author_opinion、advice、promotional_claim、derived_or_conditional等；`scope`范围/口径；`evidence`非空数组。inference加`rule`，保存前提和推导。必要时另存`condition`、`relative_order`、`as_of`或`research_use`。未知不填0；没有报告个人成绩时不推得分。复合观察只在同一单位同一时点相关时使用，跨环节动作分行。
证据：`source_id`, `field`(text/title), `quote`逐字原文。可加Unicode `[start,end)`；不必手数，runner ground自动定位，重复短语时使用较长的唯一原句或明确0起始`occurrence`。多段证据可用多个quote。不要写模型概括作为引文。
例（省略其他记录，仅示意结构）：
```json
{"id":"ZH-1339832528:R0001","kind":"observation","actor":"ZH-1339832528:P001","object":null,"phase":"cycle","feature":"undergraduate_tier","value":"211","mode":"self_report","scope":"","evidence":[{"source_id":"ZH-1339832528","field":"text","quote":"本科某211理工大学"}]}
```
behavior的value推荐包含task/action/personal_role/support/validation/result/independent_design；assessment含format/requirement/actual_participation/personal_response/evaluation。没有个人表现时null；一般要求mode明确。研究变量存feature与value，并保留原文证据。
## Reading map
每个有文本的source至少一个区段，按原文顺序覆盖，第一段start=0，后续段用`start_quote`（唯一精确的段落起始锚点）或`start`。runner可用下一段起始自动补end。`status`为read，`topic`记录主题；`delta`写新增认识或修改，`record_ids`关联相关记录。简单评论可只一段。此地图用于交接和覆盖回查，不是研究成果的替代物。源中图片不可见、采集不全等在memo或question说明。
## 关系与检索
`questions`：question,target,trigger,priority,expected_update。`searches`：实际query、结果ID/证据、判定及use；未搜索则为空。`links`：type,left,right,status,basis,finding可选；端点可指当前局部对象或既有来源/记录/对象ID。建议类型same_actor_candidate、same_program_stage_candidate、corroborating_component、different_person_comparison、contradicts等。不得强行合并候选。
## 应用投影约定（当前保研领域）
AP上的event.feature至少按已知信息用submission、initial_screen、assessment_available、attendance、outcome_signal、choice。其他状态/转移事件保留新增feature。推荐状态：
- submission：listed_as_submitted / entailed_from_activity / not_submitted / unknown
- initial_screen：passed / rejected / listed_passed / not_listed / listed_access / passed_later；不把not_listed改rejected
- assessment_available：yes / cancelled / no_followup_reported / mentor_recommended / practice_or_selection_unclear
- attendance：any / partial / none / briefing_attended / private_interview_only / conflicting_summary；any只说明至少参加一些，不等完成所有环节
- outcome_signal：excellent / waitlist / waitlist_call / waitlist_converted / offer_reported / provisional_admission / mentor_verbal_offer / mentor_reserved_slot / final_destination / no_excellent等
- choice：declined、declined_conflict、declined_before_submission、declined_after_written、declined_mentor_matching、not_filled、system_filled、final_selected等。
这是可扩展的词表，不要求每对象填全字段。没有证据时无记录或null。若一特征有多个不同事件值，投影保留列表，不任意最后值覆盖。按问题选择风险集再分析，原始AP数量不是投递总量。
