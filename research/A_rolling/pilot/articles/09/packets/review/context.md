# A Rolling context packet

本文件是独立新会话的入口；不依赖父会话记忆。组装器仅确定性读取与哈希文件，不调用模型或执行研究。
移动交付目录或更换数据库后重新生成 packet；以下路径均由本次实际位置计算。

## Role and stage
role: review
stage: pilot
phase: standard
repo: /workspace/scratch/f6563645834d/A_Rolling_Ready
run: /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09
database: /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/state/knowledge.sqlite
input.json: /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input.json
packet output: /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/packets/review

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


## Exact tool commands
```sh
cd /workspace/scratch/f6563645834d/A_Rolling_Ready
AR_TOOL=/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/knowledge.py
AR_DB=/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/state/knowledge.sqlite
AR_RUN=/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09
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
python3 "$AR_TOOL" --db "$AR_DB" thread XH-7A96BDD136 --format markdown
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
      "id": "XH-7A96BDD136",
      "article_chars": 1018,
      "comment_chars": 33,
      "comments": 3,
      "path": "input/001",
      "parts": 4,
      "blocks": 9
    }
  ]
}
```

## Current original-material paths
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/001/thread.json
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/001/thread.md

## Current controls and previous-round sources
以下快照与交接来自当前 run/input；较大的控制文件仅提供确切路径，须打开全文。

### categories.json
path: /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/categories.json
File-backed control; read the full file at the path above.

### pilot_previous.json
path: /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/pilot_previous.json
```json
{
  "kind": "pilot",
  "task": "XH-E1FC2D65BA",
  "handoff": {
    "research": "采纳广投到实际参加、方向选择、项目待定与个人关卡分开、口头保底与赴陕西最终结果分项目，以及独立评论主体的主线。12条p08记录全部保留，沿Research原id定稿。",
    "review": "收紧p08-03及program例证的考过为赴考，不补通过考核；p08-04恢复两三天及作者应有去向的期待语气；p08-02改为主动提及交换代数。补p08-01抵达后200元车费及总成本边界，p08-05的9A组别人数/入围对照，p08-06真实支持仍受名额限制，p08-07纠正一项资格限制后仍有另一争议。首读获批简写也在review明确纠正。 p08-08把成绩变化收紧为在途考试引起的变化风险；program新增国画检索词，仍为评论者未来目标。",
    "category_use": "修订@advisor_authority、@study_conditions、@program_degree、@portfolio_exit，共4项旧类，新增0类，合并仍17类；旧数组有效内容完整保留。portfolio补保内词及个人选择/校方意向/资格附加条件边界；p08-07联selection，p08-06联capacity。官网自查沿information与capacity并用官网|公示词项，不另造类。",
    "semantic_scope": "新增12条p08完整id，未撤回或覆盖p01—p07。前07接续四条完整记录为p07-03-later-ranking-and-degree-choice、p07-04-support-at-different-steps、p07-05-backup-planning-status、p07-06-pressure-and-success-narrative，位于input/previous/decision.json；其他历史按input/pilot_history.json。旧人物和同源比较不计新增独立经历，status=open不取消明确结果。",
    "next": "核缺图与专业还没过所指程序/通知/最终状态；当前两三天仅相对回忆，核项目真实时段、改期与确认窗口；核未具名保底发言人和效力；核双方到场/评分/完整结果；评论0004核决定、通知、公示与外校窗口；按各自评论追资格和offer后续。预算比较补完整路段、住宿及费用实际承担，支持比较补具体行动和接收权限。",
    "history_access": "亲自全文读LEG-A-SCHEDULE@2、LEG-A-INTERVIEW-SCOPE@2、LEG-A-LOCAL-DESTINATION-CONDITION@1、LEG-A-OFFER-CHECK@1、LEG-LEGACY-MC04@3、LEG-LEGACY-MC05@2。前07Research/Review/experience全文与decision四条相关完整记录已读。未列报告成员和外部政策未重验。",
    "read_scope": "本席全文读11篇63块、当前13条已采评论；另定向全文读两条旧评论，不冒称其所属整帖。17类、39条claims、当前Research/proposal及当前experience全文已读；详review.md与review_evidence/reading_inventory.json。",
    "helper": {
      "canonical_task_name": "/root/native_main_run/pilot_08_review/source_category_audit",
      "fork_turns": "none",
      "input": "helpers/review/source_category_audit/task.md",
      "report": "helpers/review/source_category_audit/report.md",
      "completion": "helpers/review/source_category_audit/completion.json",
      "status": "completed",
      "parent_verification": "本席完整读report.md与completion.json，亲核当前原句和17类，采纳两三天/期待语气、赴考、资格风险精度、保内关联及检索词；跨篇、旧报告和新增比较均由本席亲读，helper明确未核。见review_evidence/helper_verification.json。",
      "final_sha_bytes": "Main统一计算"
    },
    "database_scope": "只读指定state/knowledge.sqlite，无网络或Library；未改提示词、数据工具、原始输入、旧轮、本轮Research或草案；不提交数据库。最终SHA与bytes由Main统一计算。"
  },
  "previous_run": "../08",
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
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/previous/decision.json
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/previous/experience.md
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/previous/research.md
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/previous/review.md

## Input file inventory
```json
[
  {
    "path": "research/A_rolling/pilot/articles/09/input/001/thread.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/001/thread.json",
    "sha256": "fd94d92bdfbd3397b8702f701774944985187ec1696b77e6a6a672646ab299ff",
    "bytes": 9443,
    "run_relative_path": "input/001/thread.json"
  },
  {
    "path": "research/A_rolling/pilot/articles/09/input/001/thread.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/001/thread.md",
    "sha256": "bc3013471e00d9f68e97c6d926c08aa45d6f8532574dfa31a30b367a0c278a03",
    "bytes": 4439,
    "run_relative_path": "input/001/thread.md"
  },
  {
    "path": "research/A_rolling/pilot/articles/09/input/categories.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/categories.json",
    "sha256": "bc668eb517b6450b0775b62f00f5c10c2d9cc473d706ba2395e104cf17ef5714",
    "bytes": 75076,
    "run_relative_path": "input/categories.json"
  },
  {
    "path": "research/A_rolling/pilot/articles/09/input/claims.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/claims.json",
    "sha256": "9aba86c9f3683e88b23eb2106956378f3cbfaf96cf480b1cead8017c7f2f2292",
    "bytes": 29545,
    "run_relative_path": "input/claims.json"
  },
  {
    "path": "research/A_rolling/pilot/articles/09/input/manifest.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/manifest.json",
    "sha256": "12643440fb0e81f7beff19a379198469593805d2178f888d8e4d26a83e0820e4",
    "bytes": 237,
    "run_relative_path": "input/manifest.json"
  },
  {
    "path": "research/A_rolling/pilot/articles/09/input/pilot_history.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/pilot_history.json",
    "sha256": "1e3eeda64e8ed6785c7d0d3b6f16c1c01f1886d53963c70b1c170b932dc5a583",
    "bytes": 4147,
    "run_relative_path": "input/pilot_history.json"
  },
  {
    "path": "research/A_rolling/pilot/articles/09/input/pilot_previous.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/pilot_previous.json",
    "sha256": "0a27577d69531f6bc43b1b6a668e87731e0584cf334651c04a0c91e862cad55e",
    "bytes": 4031,
    "run_relative_path": "input/pilot_previous.json"
  },
  {
    "path": "research/A_rolling/pilot/articles/09/input/previous/decision.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/previous/decision.json",
    "sha256": "d8e39dfc913541ecc3511d592f8a66aad913f73e44182060f44e96cb50338766",
    "bytes": 45117,
    "run_relative_path": "input/previous/decision.json"
  },
  {
    "path": "research/A_rolling/pilot/articles/09/input/previous/experience.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/previous/experience.md",
    "sha256": "54e327bb98a0e334a7e27e881e23348a4b71bb0b5cd82f1ea10ce33b938f2b36",
    "bytes": 13675,
    "run_relative_path": "input/previous/experience.md"
  },
  {
    "path": "research/A_rolling/pilot/articles/09/input/previous/research.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/previous/research.md",
    "sha256": "88b8e646a551db035692b805d36dcc8272458f6e9fb60c9dd9509a33d794ebd0",
    "bytes": 35294,
    "run_relative_path": "input/previous/research.md"
  },
  {
    "path": "research/A_rolling/pilot/articles/09/input/previous/review.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/previous/review.md",
    "sha256": "131ee92d0abb9834ec1c4ad575c58666ba06b4108a072067db3a03b89e26d277",
    "bytes": 28229,
    "run_relative_path": "input/previous/review.md"
  }
]
```

## Shared archives available on demand
归档导航（按问题选读）：/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/context/ARCHIVE_INDEX.md
逐字恢复及 SHA-256 证据：/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/context/archives_manifest.json
按 ARCHIVE_INDEX 使用包内现存历史全文与导航，按具体研究问题选读。
归档保留原文措辞与历史路径，具体可读映射以 ARCHIVE_INDEX.md 为准。

## Output contract
本轮根目录：/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09
Research 输出：/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/research.md；需要的论文草稿置于 /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/drafts。
Review 输出：/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/review.md 和 /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/decision.json；论文定稿可在 /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/reports，或采纳已有草稿。
引用与 decision.json 格式：/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/DATA_TOOLS.md。
结构由具体材料与研究问题决定；交付有依据的现实判断、知识变化、可追溯原文和下轮入口。

## Research artifact to inspect after independent reading
完成独立原文阅读并保存自己的判断后，再打开以下当前轮 Research 与草稿。此 packet 不包含它们的正文。
```json
[
  {
    "path": "research/A_rolling/pilot/articles/09/research.md",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/research.md",
    "sha256": "d6eadda01e4ae4af9fb1bb0f5e2d143a784ef95386963215fdc14662906a47fb",
    "bytes": 34775,
    "run_relative_path": "research.md"
  },
  {
    "path": "research/A_rolling/pilot/articles/09/drafts/knowledge_proposal.json",
    "absolute_path": "/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/drafts/knowledge_proposal.json",
    "sha256": "6f3089bea3834f24480a6aecb44fa03720e01036777c35f668c384a3a2d7aa9e",
    "bytes": 29238,
    "run_relative_path": "drafts/knowledge_proposal.json"
  }
]
```
