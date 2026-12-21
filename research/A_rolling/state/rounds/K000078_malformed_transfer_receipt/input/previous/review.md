# K000077 Review 首读（第一阶段）

## startup
- 角色/阶段：`review` / `formal` / `standard`；仅使用生产 DB `/workspace/scratch/62ceebf04f1f/co-work-anl/research/A_rolling/state/knowledge.sqlite`、本轮 run `/workspace/scratch/62ceebf04f1f/co-work-anl/research/A_rolling/state/rounds/K000077/` 与 review packet `/workspace/scratch/62ceebf04f1f/co-work-anl/research/A_rolling/state/rounds/K000077/packets/review/context.md`。
- 已完整读取 packet 581 行：其中内联的 07 Claim 判断传承与 06 现实推断操作全文均已读；也读完 common、Role prompt、Shared research guide、当前 input、控制文件清单、历史边界和输出协议。没有打开本轮 `run/research.md` 或 drafts/。
- 已读取 `input.json`：`kind=article`、`base=76`、`seq=77`、`thread/task=WE-95CCB5B0F0`、`question=null`、`reports=[]`、`promotion_audit_required=true`。
- 已完整读取 `input/thread.md` 与 `input/thread.json`。真实主帖只有两个 block：`WE-95CCB5B0F0#title:0001` 与 `WE-95CCB5B0F0#text:0001`；标题正文均为“保研捷径—用好本校导师资源，少走一半弯路…”的海文考研（北京总部）微博视频标题/占位正文。原文未提供学生、学校/项目、院系、学位、届别、申请过程、考核、导师接触、名额、结果或视频字幕/载荷。
- 评论来源 `WE-95CCB5B0F0:comment-0001` 的 `blocks=[]`、`text=""`；因此本轮没有评论内容或评论锚点，不能造 `comment-0001#text:*` 引用，也不能从空评论推导互动或反馈。
- 已完整读 `input/categories_index.json`（20 类）及 `input/categories.json`（20 类的完整边界、用途、例证、关键词）；本篇目前只可把来源生产/传播与待核信息需求作为候选入口（CAT-000012、CAT-000010），不能因标题标签直接填充经历、资格、筛选、考核或结果类别。
- 已读取 `input/previous.json`（seq 76 promotion；41 个历史 Claim 版本化重写，handoff 要求后续只提交符合六字段质量契约的新 Claim/修订）及 `input/last_article.json`（seq 75 WE-8A0C8B6EA6，上一轮唯一开放 semantic 为 AI 专业热门化四类风险，未升格 Claim/报告）。它们只作历史证据，不预置本轮处置。
- 已读取 `input/previous/review.md` 的完成标记和 packet 指向的上一轮 decision 记录；本轮独立首读阶段不将历史结论当作本篇事实。
- 生产 DB 文件存在且 packet manifest 给出 SHA-256 `c97e115b67469b9ef0829daf44850fcf1c8d3ab29815966166143e140aa80973`（34,906,112 bytes）；packet SHA-256 为 `6be3ac7047543223a9c4fed97cba98ef4698117742a9fe82d42efdf46504e310`。

## 独立首读理解

这是一条机构账号的微博视频宣传入口，不是可直接恢复某位保研申请者经历的经验帖。标题只提出“用好本校导师资源、少走一半弯路”的营销式方法主张，正文仅重复标题、话题和发布者信息，没有可验证的导师动作、学生目标、项目关卡、资格或结果链。当前最合理的判断是：材料支持“海文考研北京总部在宣称一种以本校导师资源为捷径的保研叙事”，不支持把导师资源、捷径或“少走一半弯路”当作实际效果、普遍机制或学生可执行建议。学生若要据此行动，应先取得视频正文/字幕、具体学校与项目、导师实际权限/动作、同学执行过程及结果，再决定是否把它当作信息线索；在这些链条缺失时不能据本帖排序学校、判断录取概率、推断导师支持或安排准备投入。

当前需要保留的现实解释有序为：
1. 最直接的是机构内容生产与招生营销：账号通过“捷径/少走一半弯路”压缩复杂过程，目标可能是吸引关注或咨询；标题和发布者支持这种生产目的，但没有转化或观看反馈证据。
2. 也可能是对某种真实经验的简写/转述；若视频字幕出现具体人物、项目、导师行动与结果，判断应随链条补证或改写。
3. “本校导师资源”可能只是泛化建议，或在特定学校/院系的权限与名额条件下有效；当前没有区分这些机制的材料。

可改变判断的首要证据是同一视频的完整字幕/画面、发布者说明与具体案例；其次是案例主体的申请阶段、导师是否真的转介/推荐/能影响接收、项目书面规则及最终结果。若只有继续重复标题而无案例与结果，仍应保持开放 semantic/observation，不晋升为 Claim。

## 质量 preflight（首读阶段）

- 坏写法：把“本校导师资源”“少走一半弯路”当作导师认可、推荐权、录取捷径等构念清单，或只写“机构宣传不能证明效果”。这会漏掉当前最合理的生产目的，也不给学生可执行分流。
- 改写后的最强判断：该微博目前最有力地说明机构在用“本校导师资源可显著缩短保研路径”的标题做招生传播；它可作为待核线索，但在视频载荷、具体项目权限、学生实际动作和结果链闭合前，学生不应把它当作成功经验、录取信号或准备优先级依据。

## 第一阶段边界

本文件是首读 checkpoint。尚未打开本轮 `research.md`、任何 drafts/，尚未进行生产 DB 的语义检索、Claim/报告回读或 promotion audit；下一阶段须在本首读记录之后按 packet 规定读取 Research 与 drafts，再开展必要的交叉核查。禁止写入 `packets/`、生产 DB 或任何 packet 文件；禁止改动 Research EOF marker。

## 第二阶段正式 Review

### Research 稿逐项核验

- 已在首读 checkpoint 之后完整读取生产 run `research.md`（77 行、12,806 bytes）；`drafts/` 不存在，`reports/` 不存在。Research EOF 标记 `<!-- research-complete -->` 保留在文件末尾，未作任何修改。
- 事实、主体和载荷：Research 正确将其识别为海文考研（北京总部）机构账号的微博视频发布载荷；标题和正文只表达“保研捷径—用好本校导师资源，少走一半弯路”及标签/发布位置，未补造学生、作者键、年份、学校院系、学位、届别、导师动作、项目关卡、名额或结果。
- source blocks：Research 全文只引用真实的 `WE-95CCB5B0F0#title:0001` 与 `WE-95CCB5B0F0#text:0001`。生产 DB `block` 回读确认两块文本、字段和 ID 与 input/thread 一致；`comment-0001` 的 `blocks=[]`，研究稿没有制造任何评论锚点。
- 机制和现实判断：Research 将“本校导师资源”拆为信息/联系人、转介入口、校内资格/排序权限三种可能作用，并明确前两种不自动等于目标院系接收权；这与旧报告提供的机制边界一致，但没有错误移植旧案例到当前机构帖。
- 最强判断与质量契约：`最强判断`先给有方向的局部判断，再写条件机制；没有用“不能证明”替代结论。`给学生的行动阈值`要求先取得视频正文/字幕、具体项目和资源交付/回执，并在席位、资格、院系条件、后续考核、期限闭合前保留备选；这一分流可执行且与证据范围相称。
- 竞争解释：Research 按“机构宣传/获客”→“真实信息/转介”→“制度化校内推荐通道”→“选择性叙述或既有优势”排序，并给出每项可区别的补证方向；不是把解释并列堆放。
- 边界与 reversal：明确本轮仅有同源两块、无作者/年份/视频正文/结果链，因而不估成功率、节省时间或录取增益；列出完整视频、当届通知、书面回执、同项目对照等会升级或改写判断的证据，也说明只有泛泛服务目录时应收缩判断。
- 分类路由：主路由 CAT-000012，辅以 CAT-000003/009/010，并以 CAT-000008/011/007/017 作为条件化后续入口；Research 明确这些不是从标题填出的事实。当前不新增或修订类别，符合材料稀薄程度。
- 旧报告与引用：已用生产 DB 只读回读 `LEG-A-ADVISOR@7`、`LEG-LEGACY-MC01@3`、`LEG-LEGACY-MC02@3`、`LEG-LEGACY-MC04@4`、`LEG-LEGACY-MC05@3`，5 个报告入口均存在且引用版本有效。它们仅作为可迁移机制与核查顺序，Research 已写明不证明当前海文帖同校、同人或同项目。
- claim quality preflight 与 transfer：Research 已写当前材料专属的坏写法、原因和重写后的最强判断，并登记 06/07 两个全文传入字段及 packet SHA 对应版本；没有复制历史示例作为当前答案。
- checkpoint/reference/transfer guards：Research 前 198 bytes SHA-256 为 `5728caeb58923bb5d47a99dc9f342e328bfb0e5a28f959f63684b063b2603498`，与 checkpoint guard 一致；`research-complete` 原始标记计数为 1 且在 EOF。研究稿的报告引用均可回读，transfer 字段齐全。

### Review 结论与实质纠偏

Research 的事实恢复和现实判断通过实质复核。唯一需要保留的限制是“海文考研（北京总部）机构账号/发布者”来自主帖元数据与发布位置，不能据此推断机构资质、服务质量、教师身份或招生权限；Research 已在边界中明确不作这些推断。本轮没有需要修改 Research 稿、既有 Claim、报告或类别的内容。Review 补充确认：标题中的“保研竞赛”标签也只是发布者标签，不是作者竞赛经历或项目要求；“少走一半弯路”没有分母、比较组、时间窗或结果样本，不能当作量化效果。

### promotion audit（Review 最终）

本轮 Research 只有一个 semantic 候选，且 Review 只审计一次：

- `K000077-home-advisor-resource-shortcut-promo-open` → `observation`。保留机构主帖对“本校导师资源/少走一半弯路”的宣传性主张及来源生产线索；证据严格为 `WE-95CCB5B0F0#title:0001`、`WE-95CCB5B0F0#text:0001` 两个真实块。没有学生、教师、项目、年度、交付、回执、资格、容量或结果，不晋升为导师资源提高保研成功率、缩短准备时间、改变排序或具有普遍捷径效力的 Claim；不创建正式 observation、报告、relation 或 comment 锚点。后续仅在取得视频正文/字幕、具体案例和项目过程证据后重审。

### 第二阶段输出边界

本阶段只写本 run 的 `review.md` 和 `decision.json`；未写 packets/、生产 DB、Research 文件或 Research EOF marker。最终 decision 的 metadata 固定为 `kind=article`、`phase=formal`、`base=76`、`seq=77`、`thread=WE-95CCB5B0F0`，并只包含一个 promotion audit entry。

<!-- review-complete -->
