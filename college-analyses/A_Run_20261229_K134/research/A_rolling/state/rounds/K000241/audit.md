# K241 独立审计

## 审计范围

本审计先独立读取 K241 的 `input.json`、完整 `thread.md`、正文两个 block、评论 30 个 thread block、semantic index、现行 Claim、报告清单与相关报告。未读取 K241 Research、Review 或其他本轮新稿。

- thread：`XH-09EAC7BC9E`
- 文章：`如题。`，正文讨论 27fall 港新一年制 MSc 的 AI/CS/EE 申请、top3 本科和均分 95+、六级 600+、一个月雅思计划，以及保研入学后放弃、旧中英文绩点证明和退学征信问题。[src:XH-09EAC7BC9E#title:0001] [src:XH-09EAC7BC9E#text:0001] [src:XH-09EAC7BC9E#text:0002]
- 评论：30 个评论来源，内容集中在成绩单或学信网认证、教务是否开具材料、申请批次和春季入学、雅思准备、MSc/MPhil/PhD 选择、退学流程及个人经验。评论之间存在明显冲突，尤其是“推免后不能打印出国成绩单”和“毕业后会有中英成绩单”、以及“可直接申请”和“需先确认教务材料”的冲突。[src:XH-09EAC7BC9E:comment-0001#text:0001] [src:XH-09EAC7BC9E:comment-0006#text:0001] [src:XH-09EAC7BC9E:comment-0021#text:0001] [src:XH-09EAC7BC9E:comment-0022#text:0001]

## 同源核验

现行 semantic 111 为 `111-extreme-overseas-application-and-transcript-constraint-open`，其文本与 K241 使用同一 `source_id`、同一标题、同一正文 block。semantic 111 已保存正文提出的申请、旧成绩单、退学征信问题和关键评论证据，并明确记录该线索的范围是“个体提问和评论经验”，缺少目标项目官方要求、本科教务政策以及学籍或资助文件。K241 没有新的文章或评论来源，只有同一 thread 的完整采集范围，因此本轮是 semantic 111 的完整同源复读，不是新材料。

## 现有知识中的可保存事实

1. 作者具有自报的强本科和成绩背景，并准备在短时间内取得英语成绩，目标横跨港新授课硕士及研究型项目。背景、语言计划和目标选择属于作者自述，不能直接转为录取概率。[src:XH-09EAC7BC9E#text:0001]
2. 申请能否继续取决于多个阶段条件，至少包括目标项目的截止日、接受的英语凭证、成绩单版本、学信网或其他认证、教务盖章或直送要求，以及放弃保研的具体时间点。评论提供了互相不一致的个人经验，没有形成统一规则。[src:XH-09EAC7BC9E:comment-0001#text:0001] [src:XH-09EAC7BC9E:comment-0006#text:0001] [src:XH-09EAC7BC9E:comment-0010#text:0001] [src:XH-09EAC7BC9E:comment-0024#text:0001]
3. “已经发送材料”“可以使用旧版本成绩单”“教务会通融”“正常退学没有影响”“点就送”“一个月足够”均只是作者或评论者的经验、判断或鼓励，不能替代项目官网、本科教务书面答复、学籍文件和申请回执。[src:XH-09EAC7BC9E:comment-0003#text:0001] [src:XH-09EAC7BC9E:comment-0006#text:0001] [src:XH-09EAC7BC9E:comment-0010#text:0001] [src:XH-09EAC7BC9E:comment-0019#text:0001] [src:XH-09EAC7BC9E:comment-0030#text:0001]
4. 讨论中出现了保研报道前后、已注册后退学、春季入学和毕业后提交完整成绩单等不同时间路径。它们的资格、材料和学籍后果不能合并处理。[src:XH-09EAC7BC9E:comment-0013#text:0001] [src:XH-09EAC7BC9E:comment-0024#text:0001] [src:XH-09EAC7BC9E:comment-0026#text:0001]
5. 研究型 MPhil/PhD 与授课型 MSc 的匹配、研究经历、资助和申请环节不同。评论只表达了鼓励或可能性，未提供项目要求、导师确认、资助证明或结果链。[src:XH-09EAC7BC9E:comment-0004#text:0001] [src:XH-09EAC7BC9E:comment-0008#text:0001] [src:XH-09EAC7BC9E:comment-0011#text:0001] [src:XH-09EAC7BC9E:comment-0015#text:0001]

## 与 semantic 111 及报告逐条对照

- semantic 111 已覆盖“强背景与材料或学籍硬关卡的条件关系”。K241 的完整评论没有提供新的官方条件、申请回执或最终结果，保持 `open`。
- `R-000002` 要求比较比例时锁定届次、分母和结果端点。K241 的评论没有提供项目申请总量、录取分母或明确的结果端点，不能从“想去哪都行”“有奖学金”或“点就送”推导录取率。[report:R-000002@2] [src:XH-09EAC7BC9E:comment-0008#text:0001] [src:XH-09EAC7BC9E:comment-0010#text:0001]
- `R-000003` 关于活动报道不能替代个人收益链的边界同样适用。K241 的评论者经验没有给出可核验的申请材料、审核记录、正式 offer 或入学结果，不能将单个成功叙述扩展为普遍申请路径。[report:R-000003@3]
- 现行 `LEG-A-TRANSCRIPT-VERSIONS` 只支持按当届要求核对成绩单版本，缺期时取得书面补救路径。K241 的评论恰好显示版本和递交时间存在冲突，不能以某位评论者的学校经验套用到作者本科或目标项目。[report:LEG-A-TRANSCRIPT-VERSIONS@2]
- 现行 `LEG-A-ENGLISH-SUBMISSION` 支持按报名截止和可接受凭证倒推英语安排。K241 的“一月雅思”“6.5 稳”“刷几套题即可”等说法没有目标项目清单、官方分数要求或作者实际考试结果，不能升级为英语准备充分性判断。[report:LEG-A-ENGLISH-SUBMISSION@3] [src:XH-09EAC7BC9E:comment-0009#text:0001] [src:XH-09EAC7BC9E:comment-0019#text:0001]
- 现行 `LEG-LEGACY-MC04` 要求按批次、容量和退出动态理解机会。K241 提到 12 月 1 日主轮、春季入学和提前申请，但没有给出目标项目清单或实际截止核验，不能判定申请仍然可行。[report:LEG-LEGACY-MC04@4] [src:XH-09EAC7BC9E:comment-0013#text:0001] [src:XH-09EAC7BC9E:comment-0027#text:0001]

## 证据边界与待核事项

- 未知作者是否已经取得英语成绩、是否已经报到或注册保研项目、教务是否会出具中英文成绩单、目标学校是否接受当前版本、申请是否递交、是否收到 offer，以及是否实际退学。
- 未知评论者的学校、项目、年份、学位类型和身份。评论中的“我去年极限申请”“我就是用那个换的 firm offer”等是个体经验，不能合并成同一规则。[src:XH-09EAC7BC9E:comment-0006#text:0001] [src:XH-09EAC7BC9E:comment-0021#text:0001]
- “征信”可能混用学籍记录、奖助或贷款记录、学校系统记录与一般信用记录。原文没有给出学校规定或实际查询结果，不能判断退学影响。[src:XH-09EAC7BC9E#text:0002]
- 不能把评论中的高评价转为录取保证、奖学金保证或研究型项目机会。也不能把材料限制转为必然 gap 一年，因为是否 gap 取决于项目入学批次、材料补救和教务政策。[src:XH-09EAC7BC9E:comment-0001#text:0001] [src:XH-09EAC7BC9E:comment-0010#text:0001] [src:XH-09EAC7BC9E:comment-0020#text:0001]

## 审计建议

K241 建议由 Review 处置为 `duplicate`，`revisit_of=111`，继承 semantic 111 的 `open` 状态，不新增或修改 Claim、report、semantic record、observation、category 或 relation。Review 应确认两点。第一，完整评论虽扩展了语义 111 的证据索引，但没有新增官方材料、可追踪申请结果或教务书面政策。第二，评论冲突本身可以作为“成绩单版本和退学时点是硬关卡”的待核线索保留，不能把任何一方的经验升格为规则。
