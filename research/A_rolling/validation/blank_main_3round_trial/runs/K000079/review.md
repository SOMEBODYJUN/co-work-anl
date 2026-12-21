# K000079 独立 Review 记录

## 启动与独立首读（第一阶段）

- 席位：Review；本记录在任何当前轮 `research.md` 或草稿打开前写入。当前阶段只保存独立首读基线，不作 Research 稿复核、不写 `decision.json`，也不在 `packets/` 下写交付物。
- 运行：`kind=article`，`base=78`，`seq=79`，`task/thread=WE-9F9B3F5BAD`，`promotion_audit_required=true`，`question=null`。
- 运行数据库与 packet：使用隔离数据库 `/workspace/scratch/62ceebf04f1f/co-work-anl/research/A_rolling/validation/blank_main_3round_trial/knowledge.sqlite`（manifest SHA-256 `c5b2e7bc5cbba42cc565f9c2c713c5e96e2083ae89d8fb1cb9036fa62cb90d10`）；Review packet SHA-256 `32072244929dcf25a167f0da6779d64851650234f3cfb6d7e1d04dd09098456c`。
- 已读取的当前输入与控制：`input.json`、`input/thread.md`、`input/thread.json`；Review packet `context.md` 全文（共同/角色要求、内联 06 现实推断操作和 07 Claim 判断传承、输出/状态协议）；`packets/review/manifest.json`；`input/categories_index.json` 全文；`input/categories.json` 已按本篇信息对象定向核对相关完整条目（CAT-000005、CAT-000010、CAT-000011、CAT-000012、CAT-000014、CAT-000018）；`input/last_article.json`、`input/previous.json`、`input/previous/decision.json` 的交接控制。06/07 的 packet 版本和 SHA 分别为：06 `3bb99a5019f6ec2fb9e5bee8352e27e11ef19889cc4cd989dbb34a321f171285`，07 `23c1a9f4160ef67c6859a65b8dcf4f47b4b89afd5642ec08e5127f958a696351`。
- 尚未打开：当前轮根目录 `research.md`（以及本轮草稿）；本阶段没有把上一轮的结论当作本轮答案。

## 原文和评论的首读理解

1. 当前线程只有一条 article source block（`WE-9F9B3F5BAD`）和一条独立 comment block（`WE-9F9B3F5BAD:comment-0001`）。文章标题块 `WE-9F9B3F5BAD#title:0001` 与正文块 `WE-9F9B3F5BAD#text:0001` 载荷相同，不能算两次经历；两者均来自同一条微博，source SHA-256 为 `62bd0f7f2063ee5b964523bea10d88e36ea15b351d605c1c4fba6ea4b5e9d288`。
2. 文章说话者以“我们当年”回忆过去找自习室靠口口相传、选课靠旧帖、保研信息不透明；现在“有人”把四年踩过的坑整理成 AI，新生可以提问以少走弯路。说话者同时明确承认 AI 不一定全对，并作出自己的价值判断“起码信息差被抹平了不少”，最后赞赏“这学姐挺酷的”。文中两个话题标签指向“北大学姐”和“Skill”，但没有给出被讨论者身份、工具正文、知识来源、问答记录、具体学校项目规则、使用者行为或结果。
3. 文章是转述/评价式短文本，不是工具开发或使用者的过程记录。可直接保存的事实是：该发帖者看到（或相信）一种把大学经验整理进 AI、供新生问答的做法，并认为其可能降低信息获取障碍；“可能少绕弯”和“信息差被抹平”属于发帖者的评价/推断，不能升级为 AI 准确、实际采用、准备改善、升学结果或对所有新生有效。
4. `comment-0001` 的全文是“技能2字写成中文烫手吗？？洋不洋中不中的”。评论者身份未明，针对的是“技能/Skill”称呼的语言风格（夹杂中文与英文、是否自然），没有提供工具效果、使用反馈、事实反驳或新的主体/项目。它可作为传播/命名接受度的独立观点，不能当作对文章中信息价值判断的验证或否定。
5. 目前没有明确作者身份、讲述对象的学校/院系/届别、项目或关卡、发生时间、AI 的实际交付形态、问答内容、错误纠正、谁实际使用、是否采取行动、后续反馈或录取/准备结果。`#北大学姐...` 只能作为标签中的指称线索；不能把标签当官方身份或把“新生”当已使用者样本。

## 首读形成的可核查线索（不替代第二阶段复核）

- 当前最合理的局部解释是：这条帖子的说服力主要来自对“经验整理后更容易获得”的可达性想象与对信息差的主观对比；AI 的真实准确性、覆盖范围和能否转成行动尚没有过程证据。后续核查应把“看到/相信”与“实际询问—得到回答—核对—采取准备或选择动作—反馈”分开，特别寻找会改变该解释的工具原始内容、使用者提问及时间链接的反馈。
- 评论揭示的是术语和传播语体的摩擦；它不能自动说明工具无用，也不能证明工具受欢迎。应与内容质量和使用效果分开处理。
- 预期的首轮交付边界是保持开放语义观察或有限信息需求线索，不能把营销/标签式叙述升格为 Claim；标题与正文去重，评论保留独立证据层。

本阶段结束；下一阶段在父席明确进入完整复核后，才读取当前轮 `research.md` 并逐项对照其 source blocks、语义记录、Claim preflight 与 promotion audit。

## 第二阶段：Research 实质复核

### 实际核验范围与文件协议

- 首读记录完成后才打开本轮 `research.md`；本轮 `drafts/` 不存在/无文件。没有当前 K0 semantic 或 Claim 文件，故实际核对的当前 K0 `record_id` 与 Claim ID 均为无；上一轮交接只作历史边界，不把其主体或结果移入本轮。
- 第二阶段在判断弱上下文路由前，已完整读取 `input/categories.json` 的 `CAT-000009` 条目；其边界要求实际项目/学位/培养入口，故本篇只保留为选课/保研语境召回，不把它当作已观察到的具体路径。
- `research.md` 的三类当前源锚点与 `thread.json` 相等：`WE-9F9B3F5BAD#title:0001`、`WE-9F9B3F5BAD#text:0001`、`WE-9F9B3F5BAD:comment-0001#text:0001`。标题/正文为同源重复载荷，研究稿没有把它们计作两次经历；评论保留独立说话者和命名意见。全文引用总数 10、唯一源锚点 3，与 packet reference guard `source_refs=10, report_refs=0` 对齐。
- `research.checkpoint.json` 的 198 字节 prefix SHA 校验通过（`f0649887c1cd48ca438e8199ed674f91d7a0de2903275a4b70e429259fab5c0b`）。根目录 `research.md` 的 `research-in-progress` 计数为 0、`research-complete` 计数为 1，且唯一 marker 位于 EOF；这是合法状态协议，保留不动。研究稿未被本席修改。
- Research 的 `claim_transfer_context` 两个路径与 SHA 和 packet 06/07 完全一致，`full_text_passed=true`；transfer guard 为 2 files。`claim_quality_preflight` 含当前材料对应的坏写法、原因和重写判断。

### 事实、主体、来源和分类核对

1. 研究稿对主帖的直接内容、发帖者的主观赞许与保留（“AI 不一定全对”）、以及“信息差被抹平”的评价分层准确；没有把标签中的“北大学姐”当作核实身份，也没有补出学校、届别、院系、工具载荷、问答、使用者、纠错或升学结果。
2. 研究稿把评论限定为对“技能/Skill”命名的语言风格抵触，未把它升级为功能失败、工具未被使用或效果反证。它同时把标题和正文去重，并保留评论独立证据层。
3. 研究稿的 `CAT-000012` 主路由（来源生产/传播与叙述目的）和 `CAT-000010` 并联路由（信息缺口/潜在查询入口）有直接依据；`CAT-000009` 只作为“选课和保研语境”的弱上下文路由，稿件明确没有填入具体路径、项目或规则，故接受但不把它当作实际项目证据。`CAT-000011`、`CAT-000008`、`CAT-000002/003/006/007` 保持未启用，符合边界。
4. 本轮数据库只读检索显示 `K000075-ai-major-hype-four-risk-claims-open`、`p03-17-route-comparison`、`p03-19-ai-and-format` 以及 K000005/K000007 等记录均为跨篇边界类比，没有同一工具、发帖者或当前 source block；研究稿没有伪造同篇合并或跨篇事实转移。

### 机制、最强判断、行动和 Claim 质量

- Research 将“经验具体化可能降低搜索摩擦”放在竞争解释首位，但明确标为待验证机制；把人物/标签新奇感、命名摩擦和单次传播状态依次作为较弱或保留解释。排序与原文“旧帖/口耳相传”对“问一句”的对比一致，没有把多种解释堆成同等事实。
- `Strongest judgment` 先给出方向：可把该工具作为待核导航，不能当选课、保研或培养规则权威。其后才写证据边界；这符合 07 的“先判断、再边界”要求，没有用“不能证明”替代判断。
- 学生行动阈值分低风险导航和高风险事项：前者只作索引并记录出处/院系/时间，后者要求当届官方材料、培养方案或可核记录交叉核对，并保留备选；原始载荷和时间链接的采用反馈是升级条件。这些建议被写成条件性使用规则，没有把当前单帖变成实际效果证据。
- `reversal evidence` 具体到原始页面、知识库条目、版本、问答、采用动作、反馈和官方冲突；`claim_quality_preflight` 能指出把人物包装/标签/评论反应误写为效果的坏模式，并给出当前材料的重写判断。没有正式 Claim、报告或 relation 可晋升。

### Promotion audit 决定

唯一语义记录 `K000079-ai-experience-tool-information-gap-open` 保留为 `observation`/`open`。主帖支持一名发帖者将个人经验型 AI 看作可能减少新生搜索成本的待核入口，且明确保留 AI 不一定全对；评论仅支持命名接受度摩擦。工具原始载荷、来源、范围、版本、问答、采用、纠错、实际行动反馈和结果均缺失，因此不能晋升为“AI 改善选课、准备或保研”的 Claim。标题和正文作为一个 source event 去重，评论作为不同证据层保留。`CAT-000009` 的链接仅是语境召回，不能扩大适用范围。

### Review 交接

接受 Research 的事实层、竞争解释排序、行动阈值和有限机制判断，不修改 `research.md`。Main 应写入同一唯一 semantic record，维持 `observation` 处置，不创建 Claim、报告、正式 observation 或 relation。后续先取得工具原始页面/条目出处/更新时间，围绕一个具体课程或培养信息问题与当届官方材料对照，再追踪实际询问、采用、纠错和行动反馈；只有形成时间相连的过程链，才可把导航帮助升级为条件性认识。若只有标签和赞美，保持开放观察；命名批评继续作为传播/采用门槛，不当作功能质量结论。

claim_transfer_context: [{path: "research/knowledge_transfer/06_现实推断操作.md", sha256: "3bb99a5019f6ec2fb9e5bee8352e27e11ef19889cc4cd989dbb34a321f171285", full_text_passed: true}, {path: "research/knowledge_transfer/07_Claim判断传承.md", sha256: "23c1a9f4160ef67c6859a65b8dcf4f47b4b89afd5642ec08e5127f958a696351", full_text_passed: true}]

claim_quality_preflight: {bad_pattern: "把北大学姐、Skill 标签和信息差被抹平直接写成 AI 已解决新生选课/保研问题，或把命名批评写成功能失败", why_bad: "现有证据只有传播性主帖和命名评论，缺少工具载荷、版本、问答、使用动作、纠错、反馈与结果；合并来源生产、发布者推断和评论态度会伪造效果", rewritten_judgment: "本帖支持一名发帖者把经验型 AI 视为可能减少新生搜索成本的待核入口，并保留 AI 不一定全对；学生可用它生成低风险检索线索，再以当届官方材料核对高风险事项，取得原始载荷和时间相连的采用反馈后才升级为条件性帮助。"}

<!-- review-complete -->
