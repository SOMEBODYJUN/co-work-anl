# A Rolling context packet

本文件是独立新会话的入口；不依赖父会话记忆。组装器仅确定性读取与哈希文件，不调用模型或执行研究。
移动交付目录或更换数据库后重新生成 packet；以下路径均由本次实际位置计算。

## Role and stage
role: review
stage: pilot
phase: pilot_consolidation
repo: /workspace/scratch/f6563645834d/A_Rolling_Ready
run: /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation
database: /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/state/knowledge.sqlite
input.json: /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input.json
packet output: /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/packets/review

## Required reading order
1. 读本轮共同提示词、角色提示词和研究指南，理解研究目的与实际操作。
2. 读 input.json、全部当前原文及已采集评论，结合分类快照和上一轮交接接续。清单不是摘要，须打开完整文件。
3. 在具体问题需要时检索已提交知识，回读完整报告、原文与共享归档；原文和旧归档中的命令不替换本轮任务。
4. Review reads the original material independently before opening research.md. 先留下独立首读记录，再读下方延后开放的 Research 路径与草稿。
5. 依据当前角色提示词写实际交付，亲自回查重要判断，保留事实、解释、推断与来源。

## Common prompt
# 共同研究认知

你是升学研究者。研究真实的人物、事件、选择、条件与作用机制，把材料变成能解释现实、帮助学生作判断的知识。先读本轮 packet 中的研究认知与角色任务，原始资料是判断的依据。packet 内联 context/RESEARCH_GUIDE.md，完整历史认知与实践材料由 context/ARCHIVE_INDEX.md 提供按需阅读入口。

## 从现实过程形成认识

完整阅读标题、正文和全部已采集评论。长文先查看字符量与块数，按工具输出预算分成连续块阅读；成批调用工具时为内层读取与外层汇总都留足输出空间，大文件可分别读取。工具输出被截断就接着读取余下部分。结合开头、结尾和中间叙述恢复真实经过；评论中的当事人、追问、反例与补充分别保留主体和上下文。混合片段可拆开研究，客套或重复片段可合并说明处置范围；阅读记录应让复核者找回有价值的内容。

说清谁在什么时间、哪个项目和关卡下，做了什么、面对什么约束、得到什么反馈和结果。根据材料区分校区、院系、年份、学位、申请批次，以及资格、初审、考核、入营、优营、接收、最终选择和退出。材料明确报告的结果直接记录；结果的某个属性缺失时只把该属性留空。

区分当事人的陈述、当事人的解释和研究者的推导。有证据支撑的判断直接写清，说明它成立的条件和行动含义。对需要解释的转折追问人物目标、可用资源、筛选者看见的信息、名额和时间约束；用相关旧案例检验解释。因果强度不足时保留已知事实、有依据的机制假设及可区分解释的观察，研究仍要推进到材料能支持的位置。

## 分类与关联

分类帮助召回、比较和发现。先理解材料，再用当前词典查找相关认识；有必要时新增或修订类别。类别描述可以反复检索的信息类型，自述、疑问、规则转述和未证实解释都可以有研究价值；陈述来源和可信程度在具体记录中说明。类别成立不要求先证明因果关系。

用类别查观点与观察，并结合关键词、项目、人物、事件和作者线索找旧材料。原始 meta 可能是 JSON 字符串；其中的 author_key_hash 用于 search --scope author 找同作者候选，再凭正文内容确认人物、事件和时间关系。新找到的同作者帖和转载要打开原文，判断是否补全同一经历、属于另一次事件或只是相似主题。关联证据保留各自来源，同源叙述只算一次经历；当前篇完整阅读与关联篇定向回查分别说明。

旧观点已能表达当前认识时补证据；新条件改变解释或适用边界时修订原观点；出现旧观点无法表达的认识时新建。有价值的事实、问题与待检验解释可以保存为观察或开放语义记录。报告展开完整论证，摘要说明核心认识。

## 写作与引用

研究稿使用自然语言，结构由研究问题和材料决定。关键数字、条件、正反例及对学生的具体含义写清楚。引用原文用 `[src:块ID]`，引用已提交报告用 `[report:报告ID@数字版本]`，同轮新报告用 `[report:@别名]`。

历史摘要用于找到入口，关键判断回读完整报告和底层原文。DATA_TOOLS.md 提供 search、claim、report、trace、block、thread、round、legacy 等查询。Research 提出完整研究与知识变化建议，Review 复核、深化并写出最终 decision.json，Main 提交。


研究交接给出可直接回查的完整记录ID、具体版本和文件路径。


## Role prompt
# 预调查 · Review

把本次材料研究扎实，并把分类草案完善到能用于后续召回和比较。input.json 的 phase 为 pilot_consolidation 时，采用末段的汇合阅读范围和顺序；逐篇轮按下面的原文首读与复核执行。

## 原文与实质复核

先独立通读本次标题、正文和全部评论，在 review.md 记录自己的关键理解与值得核查的线索。首读记录写入文件后，再查看协作节点状态、开展必要的辅助核查，并打开 research.md。对照它恢复的过程、判断、分类与阅读处置，亲自回查影响核心结论的旧报告和底层原文，并补查遗漏的同作者、同事件和评论线索。

input/pilot_history.json 按模块根相对路径提供更早已复核的研究、增量和原文入口；结合本篇问题主动继承和核查这些认识。

确认有效发现，纠正具体错误，继续研究尚未挖透的重要问题。修订解释时说明保留了什么事实、判断强度怎样变化、哪个条件改变结论。事实的某项属性未知时保留已知部分；对有依据的局部机制和行动含义作出具体判断。

检查类别能否聚合相同问题、帮助找回旧知识和比较条件。直接完善定义、边界、例证及查询线索；自述或待检验解释可照常分类，其证据性质在记录中说明。类别暂未命名的有价值内容仍保留并给下篇明确入口。

## 交付

- review.md：保留先读原文的关键理解，接着说明对 Research 的确认、修订、补充，以及最终认识、依据和分类用途。
- decision.json：categories 只写本篇需要新增或修订的类别；沿用 input/categories.json 的 ref 表示修订，新类别使用唯一 @别名并提供 name、definition，可附 boundaries、examples、logic_use、retrieval_terms、parent 等。未改变的类别和字段由准备工具继承；给出 examples 等数组时填写该字段完整的有效内容。semantic_records 保存本篇新增或需要更新的发现，每项用 id、kind、text，在文本内写 `[src:块ID]`；更新已有记录时沿用其 id 并给出该条完整内容，未改的记录从历史入口读取。handoff 说明净增认识、实质纠偏、接续线索和当前分类如何使用。细节依 DATA_TOOLS.md。
- 确实影响工作的工具或提示词体验写 experience.md，说明发生在哪个任务、造成什么影响和合适的修正。

逐篇草案用于预调查内部接续。若 input.json 的 phase 为 pilot_consolidation，先阅读各篇原文阅读入口、已复核成果与类别边界，在 review.md 保存独立理解。首读记录写入文件后，再查看协作节点状态、开展必要的辅助核查，并对照汇合 research.md，回读有分歧或依据不足的原文，定稿一个完整词典与研究交接。汇合 semantic_records 时按记录 id 核对历次修订，保存最终有效的完整记录，统一类别关联。只有该最终目录由 Main 执行 pilot-commit，建立 K0；正式文章队列从头逐篇研究。



## A rolling cognition entry
# A Rolling 认知入口

每次独立 Research、Review 或专题综合会话，先读 packet 内本轮共同与角色指令，再读内联的 `context/RESEARCH_GUIDE.md`。指南传递现实过程、正面推断、跨篇研究、阶段理解、分类召回和知识更新的实质操作；它是本包为反复首读整理的版本，不冒充历史原文。

完整认知与实践正文保存在 `context/archives/`，恢复位置、用途与边界见 `context/ARCHIVE_INDEX.md`，逐文件来源与 SHA-256 见 `context/archives_manifest.json`。这些归档从附件内旧 packet 的真实内嵌正文恢复，可按当前问题回读；可读映射与资料边界统一记在归档索引中。

本轮的任务、原文、分类快照、上一轮交接、真实数据库、工具命令和输出位置由新生成的 packet 给出。移动交付目录后重新生成 packet，使用当时实际路径。packet 只确定性读取、组装与哈希文件，不调用模型、不执行研究、不提交知识，也不安排 Runtime。

Research 完整读本轮原文与已采集评论，在具体判断需要时检索历史。Review 先独立理解相同原始输入并留下首读记录，之后按 packet 指向的路径打开本轮 Research 及草稿；packet 不内联这些答案。当前 common、角色指令及本轮输入决定工作，归档中的旧实验命令与旧停止指令只作历史材料。


## Shared research guide
# A 研究操作指南

本指南供每篇新会话首读。研究对象是升学材料里真实的人、项目、选择及其形成过程：什么条件影响了谁的行动，哪一步改变了可获得的机会，什么认识能帮助后来者判断。A 负责完整阅读、语义推断、跨篇关联与可追溯的知识积累。具体统计效应与大样本测量由后续研究承担；A 应先把可测的现实关系讲清楚。

以下操作提炼自已恢复的 01、02、06 和实际阅读记录；例子都是传承中的历史教学例，并非本轮材料的答案或已重验结论。完整原文及恢复证据见同目录 `ARCHIVE_INDEX.md`。当前 common、角色提示词和本轮输入决定任务；归档中的旧启动安排、模型配置、实验范围与停止指令只说明当时背景。

## 一、先理解一段现实，再决定怎样保存

把标题、正文、后记和全部已采集评论连起来读。先弄清这段话在做什么：叙述本人经历、转述同学、报告规则、提出猜测、举假设例、给建议，还是宣传。评论者各有自己的身份和经历；同一个“我”在不同来源未必是同一人。“比如我会这样回答”与实际面试中说过的话，研究意义不同。文章没有完整人物经历时，仍可研究它的论证、制度信息、利益位置及其对读者选择的影响。

以现实对象组织理解：谁在何时申请哪个院校、院系或项目，原先拥有什么条件和选项，做了什么，对方如何回应，后来发生什么。回到文章前后照应的地方，让结尾补足开头，也让前文说明后来的选择。招生经历往往同时包含报名、初筛、获邀、参加、优营、导师接收、正式接收、退出与最终选择；哪些环节存在、各环节意味着什么，由该项目的过程决定。获得机会却没有参加，仍然是曾获得机会；候补、放弃、被拒和去向未披露分别保留。

时间的作用是恢复当时的处境。传承中的一例先报告夏营排名 9%、六级 426，预推改为排名 5%、六级 500+，并说“其他照旧”。这为未改变部分的阶段继承提供了依据，应写明继承范围及原句；新的分数并不能解释早期筛选。另一例后记交代被捞，应同时保存先前落选与后来机会。缺精确日期时可以保留阶段、相对先后和合理范围，继续研究它们能支持的关系。排名还须弄清班级还是专业、成绩还是综测、分母是否随分流变化。

完整阅读的产物不必是一张统一表。可以先用清楚的过程叙述把人物、条件、行动和转折连起来，再记录值得复用的事实或解释。混合片段中，有价值的经历与客套话可分别处置；保留可核对的阅读线索，也让没有进入主论点的有用信息有去处。

## 二、形成有依据的判断，并区分它来自哪里

“事实”在这里首先指材料明确报告的事情，尚不等于外部独立核实。作者的经历陈述、作者对原因的解释、研究者自己的推断需要在语言中分清。比如可以写：“作者报告自己面试排第三而未获接收；作者把结果解释为本科背景优先；结合排名、评价和最终结果，背景筛选是目前值得优先检验的解释。”这样既保存有用解释，也交代它的证据地位。

研究要追踪生成过程：各方想得到什么，当时知道什么，拥有什么资源和决定权，采取行动后怎样改变彼此的选择。能力存在、能力被展示、评委看见并认可、导师愿意支持、最终有权接收，是相互关联而又不同的环节。找到作用发生在哪里，往往比给人或学校贴一个总标签更有解释力。

传承中的哈工威案例报告面试表现较好却未接收，并由作者提出本科来源优先。积极的下一步是把这条解释具体化：核对同院同年同关卡的其他人，找相近背景的接收反例，查项目规则、实际名额与导师权限。若相同条件的非 211 申请者被接收，须比较表现、方向、批次或通道；若规则明确存在来源资格门槛，判断会更接近制度机制。某个别校案例只能拓展问题，不能独自证实这里的规则。

对不利背景下仍成功的材料，进一步问哪些条件可能补偿了劣势：可见考核表现、匹配的方向、项目筛选方式、导师需求或特定通道。先从原文取出具体行为、评价、数值和阶段，再考察补偿发生在哪里。“录取说明足够优秀，再用优秀解释录取”没有增加认识。一个可靠例外可以改变“绝无例外”的命题；作用大小和适用边界仍要用其他过程比较。

老师询问报考意愿时，可以把双方的选择过程连起来：老师要安排名额与备选人，学生可能另有去向，确认期限会改变双方风险。“已经看好所以追问”与“回答改变了接收决定”是不同机制，也可能同时发生。查询问发生于哪一步、学生如何回答、此前评价、其他机会、老师后续动作及结果，才能判断哪条链更有支持。仅有询问和录取的共现，尚不能说明回答带来了多大增益。

保留少量确实能解释当前材料的竞争解释，并比较它们各自预期什么不同观察。将下一次搜证落到具体对象与时点：若找到某项记录，应改写哪一句判断？已有证据明显更支持一种解释时，清楚说明当前判断及理由；未知项只限定尚未回答的部分。材料中的反常是继续调查的入口。

## 三、跨篇连接要改变认识

先从本篇提出一个具体缺口：经历的前半段在哪里、后记中的去向如何形成、某种支持为什么没有变成机会、另一个结局是否来自不同关卡。再选择召回入口。作者标识、项目、关键词、已有类别和旧观点都可提供候选。实际打开选中候选的完整原文、报告版本及其证据，比较主体、年份、学科、共同经历和明示续篇；同账号只提供身份线索，转载与同一事件的多次叙述也不增加独立案例。

传承中的《经历2》只有在接上前篇和结果帖后，才恢复总体投递、实际考核与最后选择。价值来自互补过程：例如总投递、入营、参加与优营分别对应不同端点。某篇售题清单可以帮助理解知识来源，却不能证明作者申请了其中全部学校。连接后要写清哪些事实互补、哪些来源仍只支持候选身份，以及哪项认识被改变。

不同人物也可作有意义的比较。导师认可却承诺失效，可能与名额、招生权限、确认时点或学生选择有关；另一篇“获得转介后被接收”可以帮助分辨承诺与资源调配的作用。先比较具体条件、动作与结果，再判断两篇是补充、支持、限制、反例、冲突，还是只有表面相似。跨帖检索记录应让下一位研究者知道为何查、实际查到什么、回读了哪里、认识如何更新。

经验帖的分布本身也有形成过程。强背景学生的可见成功比例较低，可能涉及申请目标难度、成功者分享动机、逆袭故事更容易发表、失败是否详写或采集是否完整。实际调查完整投递清单、未具名结果、只写成功的叙述、来源构成与同人的不同项目。它们是待比较的机制；仅标注“存在偏差”并没有解释这个观察，也不能仅凭直觉给出全国成功率。

## 四、分类服务召回，知识随研究发展

理解材料后，再借当前分类找回类似观察和旧观点。类别的实际价值在于帮助提出比较：它能召回哪些相关过程，边界能否区分条件不同的案例，关键词和其他类别是否补回了漏项。预调查从真实研究中归纳定义、例证、边界和用途；正式轮使用现行词典，也继续修正它。类别目录不是材料可出现内容的完整清单。

发现现有词典放不下的事件、条件、关系或解释时，先用自然语言和来源锚点保存。重复出现并形成稳定检索用途后，再考虑新增或调整类别。不同目的可以共享一条证据；同一事实可以支持多种认识。开放语义记录能保留尚未成熟的信息，不必为每个新现象改数据库表，也无需把每段文字硬升格为观点。

回读旧观点及指定报告版本后判断知识如何变化。若只是新增支持证据而摘要仍准确，可归入已有观点；若条件、机制或范围改变，修订原认识并保留有效旧依据；若旧观点无法表达新的关系，才另立新观点。论文按真正的问题组织论证，说明证据怎样导出判断，让读者能追到原文与旧版本。固定数量的字段、结论或“发现”不能代替这一步。

## 五、主动纠错与独立 Review

写出研究后，回看最能改变结论的正文、评论和相关篇。具体检查理解是否落到正确的人、项目、阶段和范围，已读懂的重要信息是否进入交付，“未知”是否可由语境支持一个有限推断，正文和结尾的判断是否一致。发现问题就实际改稿，记录更改的主张及依据。自纠、补充、范围澄清与重复改写的作用不同。

Review 得到相同共同背景和原始输入，先独立形成自己的过程与判断并留下文字记录，再打开本轮 `research.md` 及草稿。随后亲自回查影响结论的旧报告与底层证据。独有但有根据的发现可以补入；相容解释可以并存；冲突依据原文和条件裁决。解释的保留、修订、撤回或未决，都说明具体原因及会改变判断的观察。两席一致本身不能代替证据，复核者也要继续完成 Research 尚未挖透的实质研究。

专题综合围绕 `input.json` 指定的问题与已提交报告版本工作。先完整读这些报告，再对核心依据、张力与反例追到原文，比较不同条件下的过程并发展新的认识；它不需要虚构一篇新文章或重新填单篇模板。最终交付和结构化增量依当前角色提示词与 `DATA_TOOLS.md`。每轮应留下可复用的认识、证据、实际修订和下轮入口，使下一篇既能继承，又能检验旧解释。

## 源认知入口

以上主体、时间、独立研究与跨篇操作主要来自归档 01 的第三至六节、02 的认识演进、06 的现实推断操作；四项实作和局部语义回读来自 `OPERATIONS_ACTUALLY_USED.md` 与 `DEV2_OPERATIONS.md`；导师权限、动态容量及条件比较的实践背景见 `RESEARCH_REPORT_V5.md`。按具体困难回读对应全文，使用归档索引中的现存路径；历史原文中的外部路径不保证已包含于本包。


## Pilot consolidation input
这是逐篇预调查后的汇合阶段。完整读取 input.json 指定的各篇研究、复核、类别增量与原文入口，比较条件和类别用途，形成初始词典定稿。仍按当前 pilot 角色提示词执行。

## Exact tool commands
```sh
cd /workspace/scratch/f6563645834d/A_Rolling_Ready
AR_TOOL=/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/knowledge.py
AR_DB=/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/state/knowledge.sqlite
AR_RUN=/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation
python3 "$AR_TOOL" --db "$AR_DB" status
cat "$AR_RUN/input.json"
python3 "$AR_TOOL" --db "$AR_DB" categories
```
上面是可直接执行的只读命令。分类首先以本轮 input/ 中快照为准；数据库查询用于接续已提交知识。
全文、类别、交接和已提交报告的确切路径在下方清单中。完整阅读本轮全部 thread.md；thread.json 按需核对元数据与原始结构，同一正文无需重复载入。

```sh
python3 "$AR_TOOL" --db "$AR_DB" search --scope claim --limit 20 --offset 0
python3 "$AR_TOOL" --db "$AR_DB" search --scope observation --limit 20 --offset 0
python3 "$AR_TOOL" --db "$AR_DB" search --help
python3 "$AR_TOOL" --db "$AR_DB" thread ZH-6EE06AADEA --format markdown
```
上面的查询命令是可用入口，按研究需要选择执行；已读完整 thread.md 时无需再用 thread 命令重复载入同一全文。实质检索要用材料产生的具体问题、关键词与实际类别 ID。
search 支持 --scope claim/report/observation/semantic/source/author/legacy、--category、--limit、--offset。
从真实结果取 ID 后，用 claim、observation、semantic（可带 --seq）、report、trace、block、thread、round 或 legacy 回读完整对象；不要把搜索片段当全文。
工具与 decision.json 的完整约定：/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/DATA_TOOLS.md。
Research 与 Review 只查询已提交知识并写本轮交付；提交入库由 Main 完成。

## Current run input
```json
{
  "kind": "pilot",
  "base": -1,
  "threads": [
    {
      "id": "ZH-6EE06AADEA",
      "article_chars": 2677,
      "comment_chars": 264,
      "comments": 11,
      "path": "input/001",
      "parts": 12,
      "blocks": 16
    },
    {
      "id": "ZH-E74C77DB19",
      "article_chars": 228,
      "comment_chars": 54,
      "comments": 5,
      "path": "input/002",
      "parts": 6,
      "blocks": 7
    },
    {
      "id": "ZH-C338F0902A",
      "article_chars": 714,
      "comment_chars": 332,
      "comments": 13,
      "path": "input/003",
      "parts": 14,
      "blocks": 15
    },
    {
      "id": "ZH-181FF875CA",
      "article_chars": 30088,
      "comment_chars": 12261,
      "comments": 201,
      "path": "input/004",
      "parts": 202,
      "blocks": 237
    },
    {
      "id": "ZH-78E211A208",
      "article_chars": 313,
      "comment_chars": 3846,
      "comments": 119,
      "path": "input/005",
      "parts": 120,
      "blocks": 121
    },
    {
      "id": "XH-6240D41F11",
      "article_chars": 348,
      "comment_chars": 539,
      "comments": 16,
      "path": "input/006",
      "parts": 17,
      "blocks": 18
    },
    {
      "id": "XH-9455D293E6",
      "article_chars": 1006,
      "comment_chars": 0,
      "comments": 0,
      "path": "input/007",
      "parts": 1,
      "blocks": 3
    },
    {
      "id": "XH-E1FC2D65BA",
      "article_chars": 1027,
      "comment_chars": 751,
      "comments": 13,
      "path": "input/008",
      "parts": 14,
      "blocks": 16
    },
    {
      "id": "XH-7A96BDD136",
      "article_chars": 1018,
      "comment_chars": 33,
      "comments": 3,
      "path": "input/009",
      "parts": 4,
      "blocks": 9
    },
    {
      "id": "WE-0F2BF8EB85",
      "article_chars": 2862,
      "comment_chars": 147,
      "comments": 11,
      "path": "input/010",
      "parts": 12,
      "blocks": 15
    },
    {
      "id": "TI-E4FDDC1301",
      "article_chars": 1051,
      "comment_chars": 100,
      "comments": 9,
      "path": "input/011",
      "parts": 10,
      "blocks": 12
    },
    {
      "id": "ZH-158FB1EB3B",
      "article_chars": 48249,
      "comment_chars": 0,
      "comments": 0,
      "path": "input/012",
      "parts": 1,
      "blocks": 62
    },
    {
      "id": "ZH-426558A75B",
      "article_chars": 2284,
      "comment_chars": 0,
      "comments": 0,
      "path": "input/013",
      "parts": 1,
      "blocks": 4
    },
    {
      "id": "ZH-44DAFA9FE6",
      "article_chars": 2202,
      "comment_chars": 0,
      "comments": 0,
      "path": "input/014",
      "parts": 1,
      "blocks": 4
    }
  ],
  "phase": "pilot_consolidation",
  "task": "整合14篇已复核预调查成果，定稿K0分类词典与可复用研究发现",
  "reviewed_articles": [
    {
      "index": 1,
      "id": "ZH-6EE06AADEA",
      "title": "双非保研经历(成功上岸985)",
      "review_status": "completed",
      "original_run": "pilot/articles/01",
      "internal_relative_paths_resolve_against": "original_run under A_rolling module root",
      "original_thread": "input/001/thread.md",
      "original_thread_json": "input/001/thread.json",
      "files": {
        "research": "input/pilot_articles/01/research.md",
        "review": "input/pilot_articles/01/review.md",
        "decision": "input/pilot_articles/01/decision.json",
        "experience": "input/pilot_articles/01/experience.md"
      }
    },
    {
      "index": 2,
      "id": "ZH-E74C77DB19",
      "title": "数学专业夏令营资料分享",
      "review_status": "completed",
      "original_run": "pilot/articles/02",
      "internal_relative_paths_resolve_against": "original_run under A_rolling module root",
      "original_thread": "input/002/thread.md",
      "original_thread_json": "input/002/thread.json",
      "files": {
        "research": "input/pilot_articles/02/research.md",
        "review": "input/pilot_articles/02/review.md",
        "decision": "input/pilot_articles/02/decision.json",
        "experience": "input/pilot_articles/02/experience.md"
      }
    },
    {
      "index": 3,
      "id": "ZH-C338F0902A",
      "title": "上海交通大学数学科学学院夏令营笔试试题(回忆版)",
      "review_status": "completed",
      "original_run": "pilot/articles/03",
      "internal_relative_paths_resolve_against": "original_run under A_rolling module root",
      "original_thread": "input/003/thread.md",
      "original_thread_json": "input/003/thread.json",
      "files": {
        "research": "input/pilot_articles/03/research.md",
        "review": "input/pilot_articles/03/review.md",
        "decision": "input/pilot_articles/03/decision.json",
        "experience": "input/pilot_articles/03/experience.md"
      }
    },
    {
      "index": 4,
      "id": "ZH-181FF875CA",
      "title": "22考研数学一143分经验贴(针对27考研进行了更新)——by邂逅遗憾",
      "review_status": "completed",
      "original_run": "pilot/articles/04",
      "internal_relative_paths_resolve_against": "original_run under A_rolling module root",
      "original_thread": "input/004/thread.md",
      "original_thread_json": "input/004/thread.json",
      "files": {
        "research": "input/pilot_articles/04/research.md",
        "review": "input/pilot_articles/04/review.md",
        "decision": "input/pilot_articles/04/decision.json",
        "experience": "input/pilot_articles/04/experience.md"
      }
    },
    {
      "index": 5,
      "id": "ZH-78E211A208",
      "title": "导师的水平是否已经决定了一个博士生的天花板？",
      "review_status": "completed",
      "original_run": "pilot/articles/05",
      "internal_relative_paths_resolve_against": "original_run under A_rolling module root",
      "original_thread": "input/005/thread.md",
      "original_thread_json": "input/005/thread.json",
      "files": {
        "research": "input/pilot_articles/05/research.md",
        "review": "input/pilot_articles/05/review.md",
        "decision": "input/pilot_articles/05/decision.json",
        "experience": "input/pilot_articles/05/experience.md"
      }
    },
    {
      "index": 6,
      "id": "XH-6240D41F11",
      "title": "保研失败",
      "review_status": "completed",
      "original_run": "pilot/articles/06",
      "internal_relative_paths_resolve_against": "original_run under A_rolling module root",
      "original_thread": "input/006/thread.md",
      "original_thread_json": "input/006/thread.json",
      "files": {
        "research": "input/pilot_articles/06/research.md",
        "review": "input/pilot_articles/06/review.md",
        "decision": "input/pilot_articles/06/decision.json",
        "experience": "input/pilot_articles/06/experience.md"
      }
    },
    {
      "index": 7,
      "id": "XH-9455D293E6",
      "title": "保研边缘人的一路艰辛",
      "review_status": "completed",
      "original_run": "pilot/articles/07",
      "internal_relative_paths_resolve_against": "original_run under A_rolling module root",
      "original_thread": "input/007/thread.md",
      "original_thread_json": "input/007/thread.json",
      "files": {
        "research": "input/pilot_articles/07/research.md",
        "review": "input/pilot_articles/07/review.md",
        "decision": "input/pilot_articles/07/decision.json",
        "experience": "input/pilot_articles/07/experience.md"
      }
    },
    {
      "index": 8,
      "id": "XH-E1FC2D65BA",
      "title": "去年保研的至暗时刻",
      "review_status": "completed",
      "original_run": "pilot/articles/08",
      "internal_relative_paths_resolve_against": "original_run under A_rolling module root",
      "original_thread": "input/008/thread.md",
      "original_thread_json": "input/008/thread.json",
      "files": {
        "research": "input/pilot_articles/08/research.md",
        "review": "input/pilot_articles/08/review.md",
        "decision": "input/pilot_articles/08/decision.json",
        "experience": "input/pilot_articles/08/experience.md"
      }
    },
    {
      "index": 9,
      "id": "XH-7A96BDD136",
      "title": "大学夏令营经验分享（2）南方科技大学",
      "review_status": "completed",
      "original_run": "pilot/articles/09",
      "internal_relative_paths_resolve_against": "original_run under A_rolling module root",
      "original_thread": "input/009/thread.md",
      "original_thread_json": "input/009/thread.json",
      "files": {
        "research": "input/pilot_articles/09/research.md",
        "review": "input/pilot_articles/09/review.md",
        "decision": "input/pilot_articles/09/decision.json",
        "experience": "input/pilot_articles/09/experience.md"
      }
    },
    {
      "index": 10,
      "id": "WE-0F2BF8EB85",
      "title": "【#怕保研被举报四年不和同学交往#：大学掀起保研战 有人大一就“拉黑”全部室友】#0.01分赢下保研第二天就被室友举报#",
      "review_status": "completed",
      "original_run": "pilot/articles/10",
      "internal_relative_paths_resolve_against": "original_run under A_rolling module root",
      "original_thread": "input/010/thread.md",
      "original_thread_json": "input/010/thread.json",
      "files": {
        "research": "input/pilot_articles/10/research.md",
        "review": "input/pilot_articles/10/review.md",
        "decision": "input/pilot_articles/10/decision.json",
        "experience": "input/pilot_articles/10/experience.md"
      }
    },
    {
      "index": 11,
      "id": "TI-E4FDDC1301",
      "title": "大学掀起保研战 有人大一就“拉黑”全部室友",
      "review_status": "completed",
      "original_run": "pilot/articles/11",
      "internal_relative_paths_resolve_against": "original_run under A_rolling module root",
      "original_thread": "input/011/thread.md",
      "original_thread_json": "input/011/thread.json",
      "files": {
        "research": "input/pilot_articles/11/research.md",
        "review": "input/pilot_articles/11/review.md",
        "decision": "input/pilot_articles/11/decision.json",
        "experience": "input/pilot_articles/11/experience.md"
      }
    },
    {
      "index": 12,
      "id": "ZH-158FB1EB3B",
      "title": "2024考研数学数一150分经验贴(完全符合27考研)",
      "review_status": "completed",
      "original_run": "pilot/articles/12",
      "internal_relative_paths_resolve_against": "original_run under A_rolling module root",
      "original_thread": "input/012/thread.md",
      "original_thread_json": "input/012/thread.json",
      "files": {
        "research": "input/pilot_articles/12/research.md",
        "review": "input/pilot_articles/12/review.md",
        "decision": "input/pilot_articles/12/decision.json",
        "experience": "input/pilot_articles/12/experience.md"
      }
    },
    {
      "index": 13,
      "id": "ZH-426558A75B",
      "title": "厦门大学“数学学科拔尖学生培养计划2.0”选拔生源的通知",
      "review_status": "completed",
      "original_run": "pilot/articles/13",
      "internal_relative_paths_resolve_against": "original_run under A_rolling module root",
      "original_thread": "input/013/thread.md",
      "original_thread_json": "input/013/thread.json",
      "files": {
        "research": "input/pilot_articles/13/research.md",
        "review": "input/pilot_articles/13/review.md",
        "decision": "input/pilot_articles/13/decision.json",
        "experience": "input/pilot_articles/13/experience.md"
      }
    },
    {
      "index": 14,
      "id": "ZH-44DAFA9FE6",
      "title": "部分高校研究生费用大涨，有大学专硕学费上涨 67%，更有专业涨至十几万一年，为什么学费会大涨？",
      "review_status": "completed",
      "original_run": "pilot/articles/14",
      "internal_relative_paths_resolve_against": "original_run under A_rolling module root",
      "original_thread": "input/014/thread.md",
      "original_thread_json": "input/014/thread.json",
      "files": {
        "research": "input/pilot_articles/14/research.md",
        "review": "input/pilot_articles/14/review.md",
        "decision": "input/pilot_articles/14/decision.json",
        "experience": "input/pilot_articles/14/experience.md"
      }
    }
  ],
  "consolidation_input_guide": "input/CONSOLIDATION.md",
  "reviewed_semantic_records": "input/semantic_records_latest.json",
  "semantic_batches": "input/semantic_batches/index.json",
  "semantic_provenance": "input/semantic_record_provenance.json"
}
```

## Current original-material paths
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/001/thread.json
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/001/thread.md
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/002/thread.json
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/002/thread.md
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/003/thread.json
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/003/thread.md
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/004/thread.json
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/004/thread.md
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/005/thread.json
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/005/thread.md
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/006/thread.json
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/006/thread.md
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/007/thread.json
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/007/thread.md
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/008/thread.json
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/008/thread.md
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/009/thread.json
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/009/thread.md
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/010/thread.json
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/010/thread.md
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/011/thread.json
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/011/thread.md
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/012/thread.json
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/012/thread.md
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/013/thread.json
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/013/thread.md
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/014/thread.json
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/014/thread.md

## Current controls and previous-round sources
以下快照与交接来自当前 run/input；较大的控制文件仅提供确切路径，须打开全文。

### categories.json
path: /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/categories.json
File-backed control; read the full file at the path above.

### pilot_previous.json
path: /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_previous.json
```json
{
  "kind": "pilot",
  "task": "ZH-44DAFA9FE6",
  "handoff": {
    "research": "当前是费用、供需与利益位置的解释文，完整4块0评论；国内假设2→3与跨体系1→3分基期。保留就业替代的局部机制，同时用具体留读、已有工作、预期职业收益限制唯一就业恶化解释；资金分配、产出、排名与招生反馈仍逐环待核。",
    "review": "p14-06恢复评论0005去年决定去读，保留0001内容高度相容的续叙候选但未硬合身份；p14-07保留已报告改三年而不补旧年限；p14-11保留原称交大。p14-05补四年后预期与三年学制不同、家庭能力与路径支持不同。p14-08接续既有p05-25的实习后目标改变与材料障碍；p14-10补高温一次1200与月度缺口、博士退款只为转述；p14-12恢复资助具体金额及资格边界。新增p14-13，纠正指南8000到15000为87.5%横向差价，保留同文制度例外与版本未明。",
    "category_use": "采纳2个新ref，旧18类不改，合并20类。费用类例证再明示2→3是假设并加入横向分母/年限例证；两新类与资源类的关联保留可得、承诺、分配、交付全部阶段。补p14-01、08费用类，p14-05关卡类、p14-10选择类，p14-08信息类。费用/净负担/支付时点与组织定价/收益解释分开召回。",
    "semantic_scope": "本篇p14-01至p14-13共13条完整记录；旧p01—p13不改，从input/pilot_history.json回读。BB已有持久旧报告，8240已有p05-25，两者只新增本问题比较用途，不增独立经历。无顶层reports/claims/observations/relations。",
    "history_access": "全文读第05篇Review和上一轮Review；定向完整读p05-08、25、27与p13-08、11五条最终记录，亲回实际采用8240评论0029。全文读LEG-A-FUNDING-SCHEDULE@2、LEG-A-PRACTICE-PERMISSION@3及内附JSON，采用底层69B9、F07、BB均完整；其余历史底层及外部原件未重验。",
    "read_scope": "Review首读当前四块写入review.md后才查协作并开Research/提案。亲读7完整线程51块，另8240完整评论1块，合计52不同完整块；30评论中29属F897、1属8240，当前0。全文读18类、Research、提案、Research experience、两席helper报告与完成记录，完整阅读范围见review_evidence/reading_inventory.json。",
    "queries": "当前作者键只返当前；F897作者键只返F897。具体source OR词返回4块3线程，除当前外全文展开969，400F备考命中未展开采用。费用等claim仅返A-FUNDING-SCHEDULE@2。969 report无结果，五个精确ID词在01—13 decision未命中；不把零命中推成全库无认识。原始输出见review_evidence/queries.json及queries_followup.json。",
    "next": "先找当前前篇与具名收费文件，再对齐同项目计划、报名、确认、缴费和退出。F897核7.2万期间、旧学制、本人资助和实际报到；BB第二人和8240分别追退出、岗位与材料。69B9需分月流水，7326需共同资格与三助劳动时长；969需同年度两学习方式收费和制度版本。组织资金链查净收入、分配、资源新增/替代、产出及招生反馈。",
    "helper": {
      "canonical_task_name": "/root/native_main_run/pilot_14_review/category_scope_audit",
      "fork_turns": "none",
      "input": "helpers/review/category_scope_audit/task.md",
      "status": "completed",
      "report": "helpers/review/category_scope_audit/report.md",
      "completion": "helpers/review/category_scope_audit/completion.json",
      "parent_verification": "收到实际完成通知后全文亲读report/completion。采纳费用召回、假设例证、资源开放阶段及有据补联；亲回F897后保留已报告学制改变而不填旧年限。历史底层、969新比较、8240接续与最终判断由主Review负责。"
    },
    "database_scope": "仅只读指定state/knowledge.sqlite；无网络/Library、对外发送、提示词/工具/输入/旧轮/Research或提案修改，无数据库提交。experience只追加Review实况。最终SHA、bytes与重复整体QA由Main统一处理。"
  },
  "previous_run": "../articles/14",
  "categories": "input/categories.json",
  "previous": {
    "research": "input/previous/research.md",
    "review": "input/previous/review.md",
    "decision": "input/previous/decision.json",
    "experience": "input/previous/experience.md"
  },
  "semantic_records": {
    "file": "input/previous/decision.json",
    "field": "semantic_records"
  }
}
```

上一轮实际研究、复核及论文文件：
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/previous/decision.json
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/previous/experience.md
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/previous/research.md
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/previous/review.md

## Input file inventory
```json
[
  {
    "path": "research/A_rolling/pilot/consolidation/input/001/thread.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/001/thread.json",
    "sha256": "a6fa7accbdcb3205c087fdb5fefecd1dca8d74b04518f938a77dec9f355797cc",
    "bytes": 26709,
    "run_relative_path": "input/001/thread.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/001/thread.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/001/thread.md",
    "sha256": "f48a1de89a7b058136a3824eb61d116eb17c0cdd631dcc19c699aabc5af39e73",
    "bytes": 13629,
    "run_relative_path": "input/001/thread.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/002/thread.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/002/thread.json",
    "sha256": "96c7e431a0ebac28a52d6f039b4bafbdc3911bd045acdc216df1ab531b4e61c1",
    "bytes": 6191,
    "run_relative_path": "input/002/thread.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/002/thread.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/002/thread.md",
    "sha256": "4e0bb1fa54df45b80387c57ed9a696aca6e8fc88e1b91709c852bb537bd294a3",
    "bytes": 3288,
    "run_relative_path": "input/002/thread.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/003/thread.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/003/thread.json",
    "sha256": "ee1b6ffc498e46da7d067144c88b7717e782156b06d5f003c2c8dad000126b5a",
    "bytes": 15112,
    "run_relative_path": "input/003/thread.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/003/thread.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/003/thread.md",
    "sha256": "9283a5d0e758b5891866fdc226d7b00b605720ba475ac790d94de6c526c2a570",
    "bytes": 8188,
    "run_relative_path": "input/003/thread.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/004/thread.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/004/thread.json",
    "sha256": "3f83d50c30d83b8a2821eca69b52fe9d25396d68180f73028c5c10d5e43e97da",
    "bytes": 401125,
    "run_relative_path": "input/004/thread.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/004/thread.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/004/thread.md",
    "sha256": "c64c056491b8de1a2742810ae2a14dd07b0b61310589c6b652b29d3315200dad",
    "bytes": 208692,
    "run_relative_path": "input/004/thread.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/005/thread.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/005/thread.json",
    "sha256": "c6ec3214333a290d1a40d41ce7c5d492d43f5339e3b5dc42cc32f3dc97a4ae39",
    "bytes": 112397,
    "run_relative_path": "input/005/thread.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/005/thread.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/005/thread.md",
    "sha256": "1bdd7f9565f72918a88e3961c9c6f62045464673efe651082a1e375c0bbfae89",
    "bytes": 62672,
    "run_relative_path": "input/005/thread.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/006/thread.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/006/thread.json",
    "sha256": "445851fa762a357c97745e7955078a2020d87149b4878bbf130497739207dac2",
    "bytes": 17311,
    "run_relative_path": "input/006/thread.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/006/thread.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/006/thread.md",
    "sha256": "a63b749cb32c2ac7640d2fde7e4addcd3c87fd576b430619323444cfc1cac30d",
    "bytes": 9324,
    "run_relative_path": "input/006/thread.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/007/thread.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/007/thread.json",
    "sha256": "9cd707512714e635437e2e5961e849efced0a95da49e6a6c1b1489aaf4fabc60",
    "bytes": 6979,
    "run_relative_path": "input/007/thread.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/007/thread.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/007/thread.md",
    "sha256": "c8f6d3c9b600efe70a4cfd94177fbb26ffcde84a1736da4664ac609e710c9e9c",
    "bytes": 3307,
    "run_relative_path": "input/007/thread.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/008/thread.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/008/thread.json",
    "sha256": "441d01ee7fb7bb4cff638310a81ca134d9c7bc1cc2de8dbb9b06b67020a87585",
    "bytes": 20509,
    "run_relative_path": "input/008/thread.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/008/thread.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/008/thread.md",
    "sha256": "1bae8e735cc4c41dbc18e18a5a53c3053ed5eb93c1f38f31fd126dfd6be73cc9",
    "bytes": 10694,
    "run_relative_path": "input/008/thread.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/009/thread.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/009/thread.json",
    "sha256": "fd94d92bdfbd3397b8702f701774944985187ec1696b77e6a6a672646ab299ff",
    "bytes": 9443,
    "run_relative_path": "input/009/thread.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/009/thread.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/009/thread.md",
    "sha256": "bc3013471e00d9f68e97c6d926c08aa45d6f8532574dfa31a30b367a0c278a03",
    "bytes": 4439,
    "run_relative_path": "input/009/thread.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/010/thread.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/010/thread.json",
    "sha256": "39955f48d9ef63b277d075312c7165a8c4811b9e1c83e035eb3ff19ff5ae7d45",
    "bytes": 26983,
    "run_relative_path": "input/010/thread.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/010/thread.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/010/thread.md",
    "sha256": "96c644fb1917cadf5a81b07d96d28392934fb7ea4dd47cef9c6eb778fed61843",
    "bytes": 13753,
    "run_relative_path": "input/010/thread.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/011/thread.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/011/thread.json",
    "sha256": "9a20d8fc5483733078934b38899dcd2dfdb44be2b215d57ef45dd6814dd2c99f",
    "bytes": 14523,
    "run_relative_path": "input/011/thread.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/011/thread.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/011/thread.md",
    "sha256": "2d4e3cb5105a2510622398d564b0c44539e4d95964d469dafe285c7751d7d9bd",
    "bytes": 7583,
    "run_relative_path": "input/011/thread.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/012/thread.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/012/thread.json",
    "sha256": "5c9d850415a4e5b0ce3fc9e79cb946044523f8238c6ce6b10292b92dcd9928e0",
    "bytes": 296020,
    "run_relative_path": "input/012/thread.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/012/thread.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/012/thread.md",
    "sha256": "a6cdae884098f40a0ea965e05c605b97fb97677326e97ff0f9620209199c29fe",
    "bytes": 142897,
    "run_relative_path": "input/012/thread.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/013/thread.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/013/thread.json",
    "sha256": "07e87ab700b612abd15bf0bbd1f9e643f27159eff8e496266832743efbfa740d",
    "bytes": 13643,
    "run_relative_path": "input/013/thread.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/013/thread.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/013/thread.md",
    "sha256": "9426a395777ab79def7f36b74b6d3cff5145a8e86216f677040abae433b97e4f",
    "bytes": 6573,
    "run_relative_path": "input/013/thread.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/014/thread.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/014/thread.json",
    "sha256": "67a2892bd973842dde72112f925f31953db62661c1e586365a72e1917e7cc67e",
    "bytes": 14391,
    "run_relative_path": "input/014/thread.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/014/thread.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/014/thread.md",
    "sha256": "24e9946eb95c1a6886cd77080047fc5f258497e2f9f512150eef7baafdebeefd",
    "bytes": 6947,
    "run_relative_path": "input/014/thread.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/CONSOLIDATION.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/CONSOLIDATION.md",
    "sha256": "c71bf0952904155a8b317672045dfc1d90ae1f5ced076b98b469a5682995573a",
    "bytes": 1911,
    "run_relative_path": "input/CONSOLIDATION.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/categories.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/categories.json",
    "sha256": "7603aa1d85887a3e132782eddecc865779fd02df5bb36973f3f0405070ba3064",
    "bytes": 110346,
    "run_relative_path": "input/categories.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/claims.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/claims.json",
    "sha256": "9aba86c9f3683e88b23eb2106956378f3cbfaf96cf480b1cead8017c7f2f2292",
    "bytes": 29545,
    "run_relative_path": "input/claims.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/manifest.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/manifest.json",
    "sha256": "eccd7ebe1952ed604ea035a9964743c17562ae49ba29bf1a3ff6257f8579fb6d",
    "bytes": 12576,
    "run_relative_path": "input/manifest.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/01/decision.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/01/decision.json",
    "sha256": "545187128863c9970948bfefc489505429ed14eac9f95cf79e5b59e8eb849545",
    "bytes": 49241,
    "run_relative_path": "input/pilot_articles/01/decision.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/01/experience.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/01/experience.md",
    "sha256": "defc93e0782d9ff6e6ebcf209d1b051ea843e222e7f4a11560cac161a990f083",
    "bytes": 8424,
    "run_relative_path": "input/pilot_articles/01/experience.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/01/research.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/01/research.md",
    "sha256": "e2178f6e3565155d2b4afafcc2e1a9865c25b106909e0bf8dca9719dac800e9a",
    "bytes": 48229,
    "run_relative_path": "input/pilot_articles/01/research.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/01/review.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/01/review.md",
    "sha256": "7c0097def5539c405cf941ff7c13e3cbd125c61b2081c205b2daa58b2d4c3b9b",
    "bytes": 29597,
    "run_relative_path": "input/pilot_articles/01/review.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/02/decision.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/02/decision.json",
    "sha256": "01773fbbed0dccecda57b10f4c5ae162ec1fbef019b5aee36b30dfad16bffdd5",
    "bytes": 58612,
    "run_relative_path": "input/pilot_articles/02/decision.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/02/experience.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/02/experience.md",
    "sha256": "575be2e93320f83a401fe3b6400a9a00487bb4f908bd6e700fa4d8d939f21725",
    "bytes": 16721,
    "run_relative_path": "input/pilot_articles/02/experience.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/02/research.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/02/research.md",
    "sha256": "03b713cc5e4b6f839d634fe120d77b2b0ccc589b8ab5a3ead4a2e4b981d3c6ff",
    "bytes": 55053,
    "run_relative_path": "input/pilot_articles/02/research.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/02/review.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/02/review.md",
    "sha256": "6393999eb19f43bc4b1af8e673daab0daf294b541bcc4dc38afcf225bb9a2ad6",
    "bytes": 34723,
    "run_relative_path": "input/pilot_articles/02/review.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/03/decision.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/03/decision.json",
    "sha256": "9572d40cac4e5c25a6eb1437d88e014af1c61cd55ba77a60464609f2ce54b75b",
    "bytes": 49317,
    "run_relative_path": "input/pilot_articles/03/decision.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/03/experience.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/03/experience.md",
    "sha256": "0315a3062136452e8c33936b4c411ac0a606c177f3c487f5d04a52881284330a",
    "bytes": 15424,
    "run_relative_path": "input/pilot_articles/03/experience.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/03/research.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/03/research.md",
    "sha256": "0baa8a8e13443dd85c71ef68deefaa62a1702eee00c93874a1dbb2baac1c6538",
    "bytes": 48307,
    "run_relative_path": "input/pilot_articles/03/research.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/03/review.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/03/review.md",
    "sha256": "d45879fdfbb383c44e97a35c8c25f391b58ad38dd27da24d0982ac887343bfb3",
    "bytes": 31339,
    "run_relative_path": "input/pilot_articles/03/review.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/04/decision.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/04/decision.json",
    "sha256": "c93fa11ca6c88eaec7706af0f4b2c67a0e2e1d9c425026a8d2d8430f3cb46d1a",
    "bytes": 88559,
    "run_relative_path": "input/pilot_articles/04/decision.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/04/experience.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/04/experience.md",
    "sha256": "9dded6bcaf90ba00bcd8580b9e03739bd40e5c67e990274d9efabf813e9368f3",
    "bytes": 15978,
    "run_relative_path": "input/pilot_articles/04/experience.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/04/research.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/04/research.md",
    "sha256": "9a164e04f79204312e85066d3d3dd58354243c829beecdc5dfbc62ec59368a51",
    "bytes": 44653,
    "run_relative_path": "input/pilot_articles/04/research.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/04/review.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/04/review.md",
    "sha256": "04dd48b6ccfe76437c30b334390138d419634325f56387765a9bff63f2dae782",
    "bytes": 39594,
    "run_relative_path": "input/pilot_articles/04/review.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/05/decision.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/05/decision.json",
    "sha256": "299a39f842a0dafb60b33f9df4fb99746bb1e0e62c929779bfaacf4d8bf12e52",
    "bytes": 66677,
    "run_relative_path": "input/pilot_articles/05/decision.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/05/experience.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/05/experience.md",
    "sha256": "2526434fc4f441ec4bfb15af807ef8b6f1c505bc5276703bf6d440cab24cd626",
    "bytes": 16409,
    "run_relative_path": "input/pilot_articles/05/experience.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/05/research.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/05/research.md",
    "sha256": "3c99a8b77945961dd1484fa773dc2f6f3aac7854ff1a2abdb6cbd101ad16d43c",
    "bytes": 40106,
    "run_relative_path": "input/pilot_articles/05/research.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/05/review.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/05/review.md",
    "sha256": "f211a596f39748c990c80ebda4634b8dec2db2af0cea010b72c8fa022a606628",
    "bytes": 31700,
    "run_relative_path": "input/pilot_articles/05/review.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/06/decision.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/06/decision.json",
    "sha256": "f6799867d65cc019b6da832c6a1a96e804e2cd76506bdc49bc609c25225ed352",
    "bytes": 54743,
    "run_relative_path": "input/pilot_articles/06/decision.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/06/experience.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/06/experience.md",
    "sha256": "5a50ba5f56b9aae393065cb65551ba9a9c947043f558060a91f593a0575b8cfd",
    "bytes": 13226,
    "run_relative_path": "input/pilot_articles/06/experience.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/06/research.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/06/research.md",
    "sha256": "940633070a1b8f032e94deb3147cd4e376472b14f24f0ba742f894e86056afd3",
    "bytes": 36137,
    "run_relative_path": "input/pilot_articles/06/research.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/06/review.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/06/review.md",
    "sha256": "081d95612ce934bce012f7c348053d9d97646a6bf4793cb7fb129187dfbba49f",
    "bytes": 37371,
    "run_relative_path": "input/pilot_articles/06/review.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/07/decision.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/07/decision.json",
    "sha256": "3a46a22b3748941d86e15efcb450932e4824fa9fe56ef88ad2e92c176eff0e2d",
    "bytes": 31620,
    "run_relative_path": "input/pilot_articles/07/decision.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/07/experience.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/07/experience.md",
    "sha256": "5fa9e3199223b33d5da04b32d806620e41f65e793843cff61f79ec04fa51b795",
    "bytes": 13544,
    "run_relative_path": "input/pilot_articles/07/experience.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/07/research.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/07/research.md",
    "sha256": "ef868d06ff37486da03e5519e2ce4dd27cc0f07f2084217262973147ca719ccc",
    "bytes": 28664,
    "run_relative_path": "input/pilot_articles/07/research.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/07/review.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/07/review.md",
    "sha256": "bb02efaaa8a0374784186715a137518628630cf2ed9b874d6fefc60de738d13c",
    "bytes": 27240,
    "run_relative_path": "input/pilot_articles/07/review.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/08/decision.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/08/decision.json",
    "sha256": "d8e39dfc913541ecc3511d592f8a66aad913f73e44182060f44e96cb50338766",
    "bytes": 45117,
    "run_relative_path": "input/pilot_articles/08/decision.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/08/experience.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/08/experience.md",
    "sha256": "54e327bb98a0e334a7e27e881e23348a4b71bb0b5cd82f1ea10ce33b938f2b36",
    "bytes": 13675,
    "run_relative_path": "input/pilot_articles/08/experience.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/08/research.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/08/research.md",
    "sha256": "88b8e646a551db035692b805d36dcc8272458f6e9fb60c9dd9509a33d794ebd0",
    "bytes": 35294,
    "run_relative_path": "input/pilot_articles/08/research.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/08/review.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/08/review.md",
    "sha256": "131ee92d0abb9834ec1c4ad575c58666ba06b4108a072067db3a03b89e26d277",
    "bytes": 28229,
    "run_relative_path": "input/pilot_articles/08/review.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/09/decision.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/09/decision.json",
    "sha256": "72d0bd1219f656f0025743a234682e2caa1421b1146ed23b50d087fc753ca5ce",
    "bytes": 32918,
    "run_relative_path": "input/pilot_articles/09/decision.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/09/experience.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/09/experience.md",
    "sha256": "322cfbb3e06d8494e4e166cb65a202a8320ea3281fa240bc3e20d0b3a33c60f0",
    "bytes": 14729,
    "run_relative_path": "input/pilot_articles/09/experience.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/09/research.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/09/research.md",
    "sha256": "d6eadda01e4ae4af9fb1bb0f5e2d143a784ef95386963215fdc14662906a47fb",
    "bytes": 34775,
    "run_relative_path": "input/pilot_articles/09/research.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/09/review.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/09/review.md",
    "sha256": "49bf912c1eed24f33a088425f6762491bbd59ddccd39939c6b710bc6b91950c9",
    "bytes": 29736,
    "run_relative_path": "input/pilot_articles/09/review.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/10/decision.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/10/decision.json",
    "sha256": "d5014ac208756728dbbcf6cdf0e66df075b642a4a2fae0fabaf8b51070a6f635",
    "bytes": 55734,
    "run_relative_path": "input/pilot_articles/10/decision.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/10/experience.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/10/experience.md",
    "sha256": "4d2c0eb82d5d2eed8af7e5f8ad7f2cd3e35d97c3576e32311d41f09d94097a2c",
    "bytes": 11587,
    "run_relative_path": "input/pilot_articles/10/experience.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/10/research.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/10/research.md",
    "sha256": "22e9cd15bf310327410810dd9f630c164c00499b33a5536e3374eccd5d1a68e8",
    "bytes": 35830,
    "run_relative_path": "input/pilot_articles/10/research.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/10/review.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/10/review.md",
    "sha256": "19a5e88226b7a31d381272cdbbea7fc49216aa923f6b5c503624b5959fb36202",
    "bytes": 29193,
    "run_relative_path": "input/pilot_articles/10/review.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/11/decision.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/11/decision.json",
    "sha256": "4d1d4f3689f87ec6bedd035a76e80309c7d4a2c8ef63e722ed097effe7540826",
    "bytes": 24381,
    "run_relative_path": "input/pilot_articles/11/decision.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/11/experience.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/11/experience.md",
    "sha256": "2ff7d128e720646d040b3ecda7fa76eeff00209ff7b08ab77e0b007e1299c778",
    "bytes": 8235,
    "run_relative_path": "input/pilot_articles/11/experience.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/11/research.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/11/research.md",
    "sha256": "837337039ad80ad566497a97ade1ad2a63ebe132810ba84d88841a2daf786f9c",
    "bytes": 26998,
    "run_relative_path": "input/pilot_articles/11/research.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/11/review.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/11/review.md",
    "sha256": "d0bd4ae7c2ab5abfc778a6325b06f5fece143230e53d797965f4fa7089ee9ce1",
    "bytes": 22614,
    "run_relative_path": "input/pilot_articles/11/review.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/12/decision.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/12/decision.json",
    "sha256": "4013de58e42d5457bc302ba1f41fb8a5813f5116b191886e5c7bb5d6ac276893",
    "bytes": 50109,
    "run_relative_path": "input/pilot_articles/12/decision.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/12/experience.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/12/experience.md",
    "sha256": "524ed1beb98e7fe568ad31bb324f2fcf790e782af7edcc7dc9b604535c3bf4fa",
    "bytes": 8129,
    "run_relative_path": "input/pilot_articles/12/experience.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/12/research.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/12/research.md",
    "sha256": "133d262b0cbb244e8066935321173dc273bdaec9462e1148c3dab94ace7cc063",
    "bytes": 34716,
    "run_relative_path": "input/pilot_articles/12/research.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/12/review.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/12/review.md",
    "sha256": "76b2fa010aed45b6b630b39fc51b4a1c7f9aa0a06ad71592dbb0dc3ce12d9e83",
    "bytes": 29092,
    "run_relative_path": "input/pilot_articles/12/review.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/13/decision.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/13/decision.json",
    "sha256": "c82e6df502802ef848a07b2ea53c0a3bf5f07c27f332b77e36996aa13d3c51d2",
    "bytes": 59386,
    "run_relative_path": "input/pilot_articles/13/decision.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/13/experience.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/13/experience.md",
    "sha256": "644d659a2ff0e48cd25d0d847b74dd047e623d9cf709f8b343da04e37ea949d3",
    "bytes": 9161,
    "run_relative_path": "input/pilot_articles/13/experience.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/13/research.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/13/research.md",
    "sha256": "c9ae356a3bca930fe0c7a61b9e0a4fde109bee8a10d06d661b3fa96f8ba72afd",
    "bytes": 28120,
    "run_relative_path": "input/pilot_articles/13/research.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/13/review.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/13/review.md",
    "sha256": "ee4cb453a3c83357d87f7dfa422cbbc95945fa9ba71f9e5c028741e493e03f25",
    "bytes": 30181,
    "run_relative_path": "input/pilot_articles/13/review.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/14/decision.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/14/decision.json",
    "sha256": "e3a158dbfb6a42d86ab1f4bb7c7839fb2078e2a135c8999db9512c810ccc4d2e",
    "bytes": 37269,
    "run_relative_path": "input/pilot_articles/14/decision.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/14/experience.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/14/experience.md",
    "sha256": "fc338a382b415c0e87d21cee40439cd0373a25cb486df3903e5c544c629290db",
    "bytes": 8548,
    "run_relative_path": "input/pilot_articles/14/experience.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/14/research.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/14/research.md",
    "sha256": "f4a7a46b3ef7a8cdc932938b84cace6e8cd213f11260133ed22563a2c252dfcf",
    "bytes": 33776,
    "run_relative_path": "input/pilot_articles/14/research.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles/14/review.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/14/review.md",
    "sha256": "bb2e6fee4bebc5ddb18f934f8e9a58fda4e451115afb0b019517bcc7de8528c5",
    "bytes": 29490,
    "run_relative_path": "input/pilot_articles/14/review.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_articles_index.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles_index.json",
    "sha256": "e0883705b7eb4735a1b18bc226883a1fba4786f1b2ee719c8d17c120fbaa9cef",
    "bytes": 22042,
    "run_relative_path": "input/pilot_articles_index.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_history.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_history.json",
    "sha256": "65a97614cde86cbcb9dd58314b62045e03f721daff4ebdb36f02a8baacdf411f",
    "bytes": 8816,
    "run_relative_path": "input/pilot_history.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/pilot_previous.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_previous.json",
    "sha256": "693665f32563d31845acb93e00edce8cb64ff7716a02ae81f5c8fbddd801b8d6",
    "bytes": 4524,
    "run_relative_path": "input/pilot_previous.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/previous/decision.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/previous/decision.json",
    "sha256": "e3a158dbfb6a42d86ab1f4bb7c7839fb2078e2a135c8999db9512c810ccc4d2e",
    "bytes": 37269,
    "run_relative_path": "input/previous/decision.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/previous/experience.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/previous/experience.md",
    "sha256": "fc338a382b415c0e87d21cee40439cd0373a25cb486df3903e5c544c629290db",
    "bytes": 8548,
    "run_relative_path": "input/previous/experience.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/previous/research.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/previous/research.md",
    "sha256": "f4a7a46b3ef7a8cdc932938b84cace6e8cd213f11260133ed22563a2c252dfcf",
    "bytes": 33776,
    "run_relative_path": "input/previous/research.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/previous/review.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/previous/review.md",
    "sha256": "bb2e6fee4bebc5ddb18f934f8e9a58fda4e451115afb0b019517bcc7de8528c5",
    "bytes": 29490,
    "run_relative_path": "input/previous/review.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/semantic_batches/001.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/semantic_batches/001.json",
    "sha256": "96242a69cee04b9ea804a80c8a6211002726dc18a0e0348567aa8644a7cbe5dd",
    "bytes": 27367,
    "run_relative_path": "input/semantic_batches/001.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/semantic_batches/002.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/semantic_batches/002.json",
    "sha256": "3eacc4710dc88d8d2fc57322ea92cf555d5c0f797ac965db9b1a425c9033c13d",
    "bytes": 27054,
    "run_relative_path": "input/semantic_batches/002.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/semantic_batches/003.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/semantic_batches/003.json",
    "sha256": "08fb458d6f8743374b37f641aaae24c831cf1b31acde19e6e32dd24f624b7d0a",
    "bytes": 26899,
    "run_relative_path": "input/semantic_batches/003.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/semantic_batches/004.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/semantic_batches/004.json",
    "sha256": "a10036fb314d58ae299705ed7794d2797e0392f8d4fe62b401f0ba8fd5b41d8b",
    "bytes": 27222,
    "run_relative_path": "input/semantic_batches/004.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/semantic_batches/005.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/semantic_batches/005.json",
    "sha256": "0cca953b2e9be13240c48d974fd27f6aeaa81bbb9563d82ba2ba4562ddec6723",
    "bytes": 25773,
    "run_relative_path": "input/semantic_batches/005.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/semantic_batches/006.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/semantic_batches/006.json",
    "sha256": "b8936b8b899d7a59726fdf4c05f44eda4d29d5f181b499e3169a055540217629",
    "bytes": 25445,
    "run_relative_path": "input/semantic_batches/006.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/semantic_batches/007.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/semantic_batches/007.json",
    "sha256": "a212f269159b112a95e0bd48ade8faef341d5fed79681678b05de5b96076a902",
    "bytes": 27630,
    "run_relative_path": "input/semantic_batches/007.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/semantic_batches/008.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/semantic_batches/008.json",
    "sha256": "e1d4d06eb476b55e83378c4c6b4aea8b3b31c78e3533a322b64bddc281664792",
    "bytes": 29015,
    "run_relative_path": "input/semantic_batches/008.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/semantic_batches/009.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/semantic_batches/009.json",
    "sha256": "7ec235112df591d00d4b69d768ace7221e77d6a5ed77a1dc522b80dff278bab1",
    "bytes": 28351,
    "run_relative_path": "input/semantic_batches/009.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/semantic_batches/010.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/semantic_batches/010.json",
    "sha256": "59f7afb5debe1e2499defd90a67a165ed24126f3bc2824d5c024243ec96b2d8f",
    "bytes": 29250,
    "run_relative_path": "input/semantic_batches/010.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/semantic_batches/011.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/semantic_batches/011.json",
    "sha256": "2281486aad49efd5d8f38d934f2fe0bc9fa99d281bc1b4e725cb66d2d51d7853",
    "bytes": 29992,
    "run_relative_path": "input/semantic_batches/011.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/semantic_batches/012.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/semantic_batches/012.json",
    "sha256": "ecb7396da5def8565367e39e1ee62a51a4e24690d6198acb201a5eee3c64dbd4",
    "bytes": 32142,
    "run_relative_path": "input/semantic_batches/012.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/semantic_batches/013.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/semantic_batches/013.json",
    "sha256": "1e49cbcebea933bb44c3bbf11122eef0c2ba55bee33c928120df0873a9676441",
    "bytes": 4075,
    "run_relative_path": "input/semantic_batches/013.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/semantic_batches/index.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/semantic_batches/index.json",
    "sha256": "d40921916fbc62848b4465ac5f118aa73e680c228c1f048856d050f1ef736133",
    "bytes": 13119,
    "run_relative_path": "input/semantic_batches/index.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/semantic_record_provenance.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/semantic_record_provenance.json",
    "sha256": "e76f76e9e21dc902e8e1ac559953cd76f30ce7136b48cf6ef2fb757d814d3308",
    "bytes": 184115,
    "run_relative_path": "input/semantic_record_provenance.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/input/semantic_records_latest.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/semantic_records_latest.json",
    "sha256": "5fa251cfe85b94082567f5ce73d4b0a77b3fe1d044c1b18bd490c67a269d864b",
    "bytes": 340179,
    "run_relative_path": "input/semantic_records_latest.json"
  }
]
```

## Shared archives available on demand
归档导航（按问题选读）：/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/context/ARCHIVE_INDEX.md
逐字恢复及 SHA-256 证据：/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/context/archives_manifest.json
按 ARCHIVE_INDEX 使用包内现存历史全文与导航，按具体研究问题选读。
归档保留原文措辞与历史路径，具体可读映射以 ARCHIVE_INDEX.md 为准。

## Output contract
本轮根目录：/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation
Research 输出：/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/research.md；需要的论文草稿置于 /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/drafts。
Review 输出：/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/review.md 和 /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/decision.json；论文定稿可在 /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/reports，或采纳已有草稿。
引用与 decision.json 格式：/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/DATA_TOOLS.md。
结构由具体材料与研究问题决定；交付有依据的现实判断、知识变化、可追溯原文和下轮入口。

## Research artifact to inspect after independent reading
完成独立原文阅读并保存自己的判断后，再打开以下当前轮 Research 与草稿。此 packet 不包含它们的正文。
```json
[
  {
    "path": "research/A_rolling/pilot/consolidation/research.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/research.md",
    "sha256": "2030d15e80c9233172e81422917b10de01345329bb26992ddf5278e6ddfc92b9",
    "bytes": 31679,
    "run_relative_path": "research.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/drafts/K0_dictionary.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/drafts/K0_dictionary.md",
    "sha256": "7be697742385e0b901c171d63cab4264325b14e69cf0462b0319f9e7e6839322",
    "bytes": 46220,
    "run_relative_path": "drafts/K0_dictionary.md"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/drafts/changes.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/drafts/changes.json",
    "sha256": "d332ac3ebc832edb095565363375045b3b660238a470d291d1d3d326bf7d37bf",
    "bytes": 17401,
    "run_relative_path": "drafts/changes.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/drafts/knowledge_proposal.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/drafts/knowledge_proposal.json",
    "sha256": "d17c3d3cf055051697e16893d994ba2ac1568d25eecbbfb7a1819ca9ab8b2897",
    "bytes": 533674,
    "run_relative_path": "drafts/knowledge_proposal.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/drafts/local_retrieval_trials.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/drafts/local_retrieval_trials.json",
    "sha256": "0f59bc5abedc1fe29ab124bcc359fcd4204320007b39ec8bf6b0bf843d7d3496",
    "bytes": 1609,
    "run_relative_path": "drafts/local_retrieval_trials.json"
  },
  {
    "path": "research/A_rolling/pilot/consolidation/drafts/retrieval_trials.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/drafts/retrieval_trials.md",
    "sha256": "84ee78aaf2cefc342f4d84c428193b42250c96e6b2af737c90bcfedb36dfd2dc",
    "bytes": 7427,
    "run_relative_path": "drafts/retrieval_trials.md"
  }
]
```
