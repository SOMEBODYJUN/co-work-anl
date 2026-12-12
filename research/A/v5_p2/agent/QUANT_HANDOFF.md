# V5.0-p2｜现行交接约定

当前26包、2120条语义记录、301条规范化测量、216个申请候选、1025条AP事件。与文末V4/V5/p1历史计数不一致时，以本节及current_counts_p2为准。

`direction`是项目、单位或导师领域，`direction_scope`区分原文专业、合列、导师方向及宽泛单位推断，`direction_group`是归类；`portfolio_direction`是阶段组合意向，不是项目具体专业。字段引用见`direction_record_ids`。`degree`保留报告/旧上下文类型；`applied_degree`是明确报名/项目学位，`achieved_degree`及`matched_degree`是获得机会的类型，`degree_level_estimate`和`degree_intent`不是实际报名类型。切勿用机会学位覆盖报名学位。`assessment_available`是实际考核机会及活动状态，包含取消、无后续、练习或效力未知类别；`selection_effect`和`selection_assessment_available`区分正式有效选拔，`formal_interview_available`区分面试邀请。缺失不等否。北大合列的`application_unit`不是独立事项计数。

`competition_pool_observations.csv`是群体过程观测索引，关联measurement_id及原语义record_id；与measurements中同ID不是独立观测。营员计划、群成员、初筛名单、实际到场、优营、录取及跨批次名额不可共用分母。2B67阶段延续的推断记录有derived_from/same_fact_as；同一稿件、同一人不能重复计数。MC04增加竞争者退出机制，作者观点、实际行为与群体过程观察分开。

详细逐项检查见quality/application_field_review.csv，字段差分见quality/application_before_after.csv。p1旧诊断位于quality/p1_snapshot，不能作为现行问题清单。

---

# V5.0-p1现行数据交接说明

以下修复说明优先于文末继承的V4历史约定。冻结库为26篇、1709条语义记录、286条测量、968条事件、216个申请候选对象、36条历史对象映射。

- `applications.csv`：每个局部AP一个候选行。依据唯一submission事件主体归属，不因共享项目名称合并人物。`actor`是局部主体，`canonical_actor`是已有身份融合视图。存在多主体提交时，主行不猜测所有者，留待核验。
- `application_related_subjects.csv`：关联但不归属于主申请者的主体及其实际观测。`independent_application=False`，不得与主表直接拼接当新的独立申请。当前2行、3条事件。
- `application_event_ledger.csv`：900条AP关联事件各保留一次，含actor、owner_actor、原字段、原值、阶段、证据、映射结果、映射状态。`context_preserved`表示原字段已保留、没有强制转换为核心状态；不是缺失证据。
- `application_projection_review.csv`：新字段/新值、主体无法确定等显式待核项。当前为仅表头的0行，不表示原始语义完整无误。未来出现新事件字段或新状态，不得静默丢弃，也不得默认赋值0。
- `assessment_components_raw`：实际考核组件详情及记录ID；整体attendance与具体interview_attendance分开，未进入面试不等未参加论文筛。`assessment_result`是原记录或显式映射的考核结果；不是录取结果。
- `excellent_status`、`offer_status`、`mentor_match_status`、`matched_degree`、`provisional_admission_status`、`acceptance_reported`、`choice`各自保留。`reported_yes`仅表示原文报告机会，不是系统正式接受。小组奖、宣讲、实验室通过、口头意向不得当正式录取。
- `event_fields_raw`保留所有原始事件字段和各次值；`state_trace`记录每项主表状态的来源ID、字段、阶段及映射规则；`*_record_ids`提供直接关联。多状态JSON不能简单取第一个、最后一个或强转布尔值。
- `submission=unknown`、`effect=unknown`、未报正式考核机会、未知结果均保持未知。B必须另行定义实际提交、有效选拔、阶段风险集和独立人物，不直接从216计算录取率。
- `quality/known_source_semantic_limits.csv`列出本轮回查的未解决源语义问题；`quality/legacy_projection_changes.csv`列出旧六字段变化；两份测试结果JSON记录实际运行结果。测量、语义记录和历史机制表未改变。

若本地Agent生成新的语义字段，可先保留原值与证据，再依据实际语义确认映射并加回归测试。不要为通过测试而改变阅读事实。原V4说明如下，旧16篇计数等为历史说明。

---

# 量化研究Agent数据交接｜V4
## 首先理解数据的研究单位
本包是阅读研究成果，不是已抽样的独立人物数据库。`semantic_records.csv`是一条一条语义记录；`subject_sources.csv`是本地主体/发言节点及融合映射；`applications.csv`是申请候选对象，包含私面、宣讲、未提交、不明效力等，不是实际提交的全量样本。`measurements.csv`是目前已规范化的高价值测量子集。其他语义值仍在semantic_records和逐篇JSON中，应根据研究问题进一步转换。
### 表的用途
| 文件 | 研究单位及用途 |
|---|---|
| entities.csv | 局部对象ID、类型、名称及属性；同一对象的引用 |
| subject_sources.csv | 局部主体→canonical_actor；P/U不同角色，U是局部发言节点 |
| semantic_records.csv | 一条语义记录：local_actor、canonical_actor、local_object、phase_raw、event_date、kind、feature、mode、scope、semantic_value、raw_quotes、evidence、版本 |
| measurements.csv | 一条明确的归一化测量：variable、unit、form、value/lower/upper、approximate、端点、measurement_scope；记录ID及证据、主体及对象、时间 |
| events.csv / applications.csv | 事件明细及申请对象状态投影。后者保留多状态或未知，不能只读结果一列 |
| behaviors.csv | 实际任务/操作/角色/支持/验证/结果；未知字段保留空 |
| assessments.csv | 要求、本人参与、个人回答及评价，必须区分一般要求和实际参加 |
| user_questions.csv | 局部主体的真实问题及背景线索，不能当录取事实 |
| relations.csv / identity_decisions.csv | 跨源关系、融合决定、候选和冲突 |
| program_groups.csv | 项目阶段相容候选，成员为不同申请对象，非官方项目数据库 |
| legacy_crosswalk.csv | 旧V12对象→V4局部对象的已支持映射，旧值不自动覆盖或合计 |
| variable_registry.json | 实际已出现的规范变量、单位、形态和样例 |
CSV复合值用JSON保存，空值不等0。每篇原始输入和完整研究包可在materials/、packets/查阅。完整研究库还有21503条历史候选，未全部纳入本轮矩阵。不要把V12历史记录与V3/V4同源记录直接相加。
## 归一化约定
exact为直接数值；derived为已计算的数值（依赖原始观测）；reported_point为报告点值；categorical为类别；approximate_point/interval/lower/upper和带approximate的记录保留语言约数；lower_bound/upper_bound保存边界与端点。`scope`和`measurement_scope`同时读取，例如本科rank、分流rank、综合rank和面试rank不是同一指标。`fact_family`只是研究单位/变量/阶段/口径组合的候选分组键，不是自动去重证明。不要用区间中点替代实值，除非具体分析明确该估计。V3 adapter只映射部分历史高价值字段；未映射并不代表缺失事实。
## 融合及取样
ID01两篇同一研究主体已进入canonical_actor视图，原来源与记录不丢失。ID02仅候选，局部ID分开且identity_candidate_ids标示潜在重叠；不能当已确认独立样本。ID03同作者字段却背景不兼容，禁止自动合并。same_work_candidate不是确认独立稿件，也不是已确认同一稿件；需研究目的下去重或范围分析。不同人的同项目组不合并背景。历史crosswalk仅8个经本轮核对的对象，其他保持候选层。
## 如何读取
完整版：
`python runtime/v4_view.py subject R02P00040`
`python runtime/v4_view.py subject ZH-79D99E2864:P001`
`python runtime/v4_view.py export analysis`
实际两次查询返回同一canonical_actor、两来源118条记录和42条规范测量。旧B|APP-037-0059查询能同时取得历史山威申请与新语义的初次失败/最终导师返回，不能直接把旧formal_acceptance作为初次通过。
轻量交接包含全部当前16篇的表、研究包、原文和关系，不含完整2234篇原文数据库。若需要其他原文或21503历史候选，请使用完整研发包。
