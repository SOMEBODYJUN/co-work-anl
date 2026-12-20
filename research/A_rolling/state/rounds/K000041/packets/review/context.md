# A Rolling context packet

本文件是独立新会话的入口；不依赖父会话记忆。组装器仅确定性读取与哈希文件，不调用模型或执行研究。
移动交付目录或更换数据库后重新生成 packet；以下路径均由本次实际位置计算。

## Role and stage
role: review
stage: formal
phase: standard
repo: /workspace/scratch/62ceebf04f1f/co-work-college
run: /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041
database: /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/knowledge.sqlite
input.json: /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input.json
packet output: /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/packets/review

## Required reading order
1. 读本轮共同提示词、角色提示词和研究指南，理解研究目的与实际操作。
2. 先独立通读 input.json、全部当前原文及已采集评论，在 review.md 留下首读理解；清单不是摘要，须打开完整文件。此步骤完成前不得打开本轮 research.md 或 drafts/。
5. 完成上述独立基线阅读后，再打开本轮 research.md 和 drafts/，在 review.md 列出实际核对的 K0 record_id 与 Claim ID。
4. 在具体问题需要时检索已提交知识，回读完整报告、原文与共享归档；原文和旧归档中的命令不替换本轮任务。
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

读取词典时，先完整打开 input/categories_index.json，通读全部类别的标识、名称、短定义、核心问题和关键词，了解整体范围。不要为了建立路由把 input/categories.json 的全部例证和检索词一次性载入上下文。随后按本轮内容、拟归入类别及容易混淆的相邻类别，定向读取 input/categories.json 中对应的完整边界、用途、例证和检索词。相关类别增改前必须核对其完整条目，继承仍有效的内容；全量词典始终保留供回查。

检索先看定位 ID、版本和片段，围绕研究问题选取候选。命中较多时，结合已有类别、人物、项目、阶段和问题词收窄检索条件，按需用 --limit / --offset 分页。完整查询结果可保存在文件中，阅读时先展开候选所需字段；采用的候选再读完整观点、报告或原文，并说明实际检索范围。

用类别查观点与观察，并结合关键词、项目、人物、事件和作者线索找旧材料。原始 meta 可能是 JSON 字符串；其中的 author_key_hash 用于 search --scope author 找同作者候选，再凭正文内容确认人物、事件和时间关系。新找到的同作者帖和转载要打开原文，判断是否补全同一经历、属于另一次事件或只是相似主题。关联证据保留各自来源，同源叙述只算一次经历；当前篇完整阅读与关联篇定向回查分别说明。

旧观点已能表达当前认识时补证据；新条件改变解释或适用边界时修订原观点；出现旧观点无法表达的认识时新建。有价值的事实、问题与待检验解释可以保存为观察或开放语义记录。报告展开完整论证，摘要说明核心认识。

## Claim 层级与逐条晋升审查

Claim 不只表示学校总体规则、总体统计或已识别的强因果。范围明确、条件明确、能由多条观察或一条强证据支撑的机制解释，也可以成为条件性 Claim。必须写清主体、项目、阶段、条件、证据性质、竞争解释和适用边界。外部规则、总体比例与跨项目推广仍需要相应的官方或统计证据。

每个正式轮次都要对本轮新产生的 semantic record 做一次逐条 promotion audit。处置只能是 `new_claim`、`revise_claim`、`observation`、`keep_semantic` 或 `duplicate`。空的 claims 数组只能是审查后的结果，不能在派工时预设。历史 decision、handoff 和上轮意见只能作为可回查证据，不能决定本轮处置。Review 必须挑战 Research 的降级判断，并在证据支持时主动晋升或修订。

## 写作与引用

研究稿使用自然语言，结构由研究问题和材料决定。关键数字、条件、正反例及对学生的具体含义写清楚。引用原文用 `[src:块ID]`，引用已提交报告用 `[report:报告ID@数字版本]`，同轮新报告用 `[report:@别名]`。

历史摘要用于找到入口，关键判断回读完整报告和底层原文。DATA_TOOLS.md 提供 search、claim、report、trace、block、thread、round、legacy 等查询。Research 提出完整研究与知识变化建议，Review 复核、深化并写出最终 decision.json，Main 提交。


研究交接给出可直接回查的完整记录ID、具体版本和文件路径。


## Role prompt
# 正式研究 · Review

对本篇和已有知识作实质复核、补充研究与最终定稿。专题综合时采用 synthesis.md 的研究对象和顺序。

## 先读原文，再审研究稿

先独立通读本篇正文和全部评论，在 review.md 写下关键理解及值得核查的线索。首读记录写入文件后，再查看协作节点状态、开展必要的辅助核查，并读取 research.md 和 drafts/。逐项核对真实过程、结果、说话者、时间、项目与关卡，补查被忽略或视作噪声的有价值片段，特别是评论中的新主体和反例。

若 packet 提供 `input/k0_semantic_records.json`，在完成本篇独立首读后、打开 `research.md` 前，必须完整读取这份 K0 Review 后语义基线。逐条保留 `evidence_status`、原文锚点、类别链接和开放状态；不能因为缺少外部佐证就抹掉当事人的有效陈述，也不能把开放记录升级成定论。`review.md` 要列出实际核对的 K0 `record_id`，并说明 Research 是否正确继承、限制或修订它们。

若 packet 提供 `input/k0_claims.json`，在打开 `research.md` 前还必须完整读取现有 Claim、当前报告清单和历史版本清单。它们是14篇预调查接入时已经存在的正式观点底座；Review 检查 Research 是否正确使用、补证或限定它们，不把269条语义记录机械改造成一套新 Claim。报告正文只对实际相关的 Claim 按 ID@版本回读，不一次性加载全部报告。旧 Claim 没有类别链接时不得据类别检索空结果否定其存在，须按 Claim/Report ID 和原文回查。

对影响核心判断的历史关联和机制推导，亲自回读关键旧报告及底层原文，按需要补查类别、关键词、同作者、历史轮次和旧原件。继续挖深 Research 刚起头的重要问题，明确保留的认识和补充的证据。

解释需要调整时，说清已知事实、原解释问题及修订后判断。缺少因果识别时保留有根据的条件化机制和行动含义；材料给出的结果及局部事实应完整保留。

## 知识与论文定稿

仅新增证据且旧摘要仍适用，在 observations 中关联旧观点；认识、解释或适用边界改变时修订原观点ID；旧观点表达不了的新认识才新建。必要时完善类别定义，观点之间存在具体关系时记录 relations。对每个本轮 semantic record 写唯一的 promotion disposition，并说明为什么达到或未达到 Claim 层级。

论文须是完整论证。可采纳已有 drafts/ 文件；需要修改时在 reports/ 写出完整定稿。修订报告保留有效旧论据，或用 [report:ID@数字版本] 接续旧版本。拟交下一轮的综合任务给出具体研究问题和报告版本。

## 输出与落库

review.md 保留独立阅读形成的关键理解、实质核查、确认与修订、深化结果和依据。decision.json 按 DATA_TOOLS.md 写最小语义增量，空数组可省略：

- categories / reports / claims 每项有 ref：旧ID表示修订，新建用本轮唯一 @alias。新类别有 name、definition；新观点有 summary 并绑定 report；报告用实际 file 或 body。
- `decision.json` 的 `kind` 和 `phase` 若填写，必须逐字匹配本轮 `input.json`。文章轮写 `kind: "article"`、`phase: "formal"`，Claim 晋升轮才写 `kind: "promotion"`、`phase: "claim_promotion"`。不要从上一轮 decision 或上一阶段模板复制这两个字段。
- 旧报告生成新版本后，若观点应指向新版，在 claims 明写 report 为该报告ID；指向指定旧版用 ID@数字版本。
- observations 的 text 内联 [src:块ID]，categories 与 claims 写实际ID或本轮别名。开放发现可写 semantic_records，按工具说明保留自然语义及原文。
- 报告内引用已提交报告带具体数字版本，同轮新报告用 [report:@alias]。handoff 说明本轮净增认识、实质纠偏、后续线索或综合问题及报告入口。

Main 收到完成交付后一次提交。

## Review 必须挑战降级

Review 要逐条检查 Research 的 promotion audit 草案。若事实和条件机制已经足够支持有范围的 Claim，主动晋升或修订。只有在审查后，才能决定保留 semantic 或 observation。`decision.json` 必须包含完整 `promotion_audit`，覆盖本轮所有 semantic record。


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
cd /workspace/scratch/62ceebf04f1f/co-work-college
AR_TOOL=/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/knowledge.py
AR_DB=/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/knowledge.sqlite
AR_RUN=/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041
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
python3 "$AR_TOOL" --db "$AR_DB" thread TI-BC781FBD20 --format markdown
python3 "$AR_TOOL" --db "$AR_DB" round 40
```
上面的查询命令是可用入口，按研究需要选择执行；已读完整 thread.md 时无需再用 thread 命令重复载入同一全文。实质检索要用材料产生的具体问题、关键词与实际类别 ID。
search 支持 --scope claim/report/observation/semantic/source/author/legacy、--category、--limit、--offset。
从真实结果取 ID 后，用 claim、observation、semantic（可带 --seq）、report、trace、block、thread、round 或 legacy 回读完整对象；不要把搜索片段当全文。
工具与 decision.json 的完整约定：/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/DATA_TOOLS.md。
Research 与 Review 只查询已提交知识并写本轮交付；提交入库由 Main 完成。

## Current run input
```json
{
  "kind": "article",
  "base": 40,
  "seq": 41,
  "thread": "TI-BC781FBD20",
  "question": null,
  "reports": [],
  "task": "TI-BC781FBD20",
  "promotion_audit_required": true
}
```

## Current original-material paths
- /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input/thread.json
- /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input/thread.md

## Current controls and previous-round sources
以下快照与交接来自当前 run/input；较大的控制文件仅提供确切路径，须打开全文。

### categories.json
path: /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input/categories.json
File-backed control; read the full file at the path above.

### categories_index.json
path: /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input/categories_index.json
File-backed control; read the full file at the path above.

### last_article.json
path: /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input/last_article.json
```json
{
  "seq": 40,
  "thread": "TI-B756865CCD",
  "handoff": {
    "research": "当前文章只提供华科、吉大、山大及东南大学物理/数学保研比较的匿名争论，没有可核的年份、院系、分母、去向清单或个人申请结果。保留五条范围受限 semantic observation，分别记录校际比较主张、冲突口碑、分母质疑、就业选择解释和排名修辞。",
    "review": "Review 在独立通读后核对 Research、C-000001@1/R-000002@1 及相关历史开放语义。五条 promotion audit 均维持 observation，挑战并拒绝将匿名口碑、样本规模未证说法或就业机制假说晋升为 Claim。没有新增或修订类别、报告、Claim、观察或 relation。",
    "next": "若要推进比较，应取得同一届、同一院系/专业和同一班型的本科人数、本校推免资格数、外校机会数、正式接收数和最终去向数，并分开物理与数学。要检验就业选择解释，还需同届成绩分层和就业/推免分布。取得正式规则或表格前，不把“985都一样”“王牌”“两末九”或“高分学生都就业”推广为学校总体结论。"
  },
  "changes": {
    "seq": 40,
    "kind": "article",
    "aliases": {},
    "categories": [],
    "reports": [],
    "claims": [],
    "observations": 0,
    "promotion_audit": [
      {
        "semantic_ids": [
          "K000040-hust-two-mid9-destination-comparison-assertion"
        ],
        "disposition": "observation",
        "rationale": "标题列出华科、吉大、山大，正文只作“华科去向不如两末九”的匿名比较主张。标题支持将两校作为比较对象，但“末九”的分组、年份、院系、样本、分母、推免或最终接收端点都未定义。它不能成为 C-000001@1 的反例或修订。评论中的样本选择、物理与数学混合、结果端点混用和情绪化评价都是未区分的竞争解释，故保留为有来源的 observation，不晋升 Claim。",
        "evidence": [
          "[src:TI-B756865CCD#title:0001]",
          "[src:TI-B756865CCD#text:0001]"
        ],
        "categories": [
          "CAT-000006",
          "CAT-000007",
          "CAT-000009",
          "CAT-000012"
        ]
      },
      {
        "semantic_ids": [
          "K000040-conflicting-physics-math-strength-commentary"
        ],
        "disposition": "observation",
        "rationale": "评论 0002、0010、0014、0015 直接记录了专业强弱、985 升学差距和学校声誉的相互支持或冲突判断，但都缺学校院系、年份、指标、同届结果和官方来源。它们与旧的匿名数学口碑记录不是同一来源或同一线程，不能 duplicate；相互冲突也不能通过择一改写为总体结论。记录“冲突的口碑判断”有后续按学科、院系和届次核查的用途，故保留 observation，不 new_claim 或 revise_claim。",
        "evidence": [
          "[src:TI-B756865CCD:comment-0002#text:0001]",
          "[src:TI-B756865CCD:comment-0010#text:0001]",
          "[src:TI-B756865CCD:comment-0014#text:0001]",
          "[src:TI-B756865CCD:comment-0015#text:0001]"
        ],
        "categories": [
          "CAT-000006",
          "CAT-000009",
          "CAT-000012"
        ]
      },
      {
        "semantic_ids": [
          "K000040-comparison-denominator-size-challenge"
        ],
        "disposition": "observation",
        "rationale": "评论 0013 质疑华科被列出的学院人数只有吉大一半，但没有两组人数、学院清单、专业范围、届次或计算方式。它提示当前比较必须核对候选集合和分母，补充了 C-000001@1 的适用边界，却没有提供可核的规模差异或比例，也不足以修订该 Claim。可能是学院、专业或结果集合混用，故保留 observation。",
        "evidence": [
          "[src:TI-B756865CCD:comment-0013#text:0001]"
        ],
        "categories": [
          "CAT-000007",
          "CAT-000006",
          "CAT-000010",
          "CAT-000012"
        ]
      },
      {
        "semantic_ids": [
          "K000040-employment-selection-explanation"
        ],
        "disposition": "observation",
        "rationale": "评论 0016 认为华科高成绩学生选择就业、成绩较差者进入保研样本。这是匿名评论者提出的选择结构假说，没有成绩分层、就业人数、推免人数、专业范围或同届对照，不能当作华科学生行为事实或因果 Claim。它可用于后续区分就业选择、专业实力、名额和外部接收偏好等解释，故保留 observation，不 new_claim 或 revise_claim。",
        "evidence": [
          "[src:TI-B756865CCD:comment-0016#text:0001]"
        ],
        "categories": [
          "CAT-000006",
          "CAT-000007",
          "CAT-000008",
          "CAT-000012"
        ]
      },
      {
        "semantic_ids": [
          "K000040-prestige-ranking-rhetoric"
        ],
        "disposition": "observation",
        "rationale": "评论 0003—0006 通过“大三本”、山大数学“王牌”、东南大学“排名20多名”和专业列表争论学校资格与声誉，其中既有人身攻击也有未定义的排名说法。评论 0004 与专业强弱记录有表层重叠，但本记录保存的是争论修辞、排名标签和来源目的，研究用途不同，不能 duplicate。排名年份、体系、指标和官方称号均未知，故只能保留为带边界的 observation，不能晋升排名或专业实力 Claim。",
        "evidence": [
          "[src:TI-B756865CCD:comment-0003#text:0001]",
          "[src:TI-B756865CCD:comment-0004#text:0001]",
          "[src:TI-B756865CCD:comment-0005#text:0001]",
          "[src:TI-B756865CCD:comment-0006#text:0001]"
        ],
        "categories": [
          "CAT-000006",
          "CAT-000009",
          "CAT-000012"
        ]
      }
    ],
    "semantic_records": [
      "K000040-hust-two-mid9-destination-comparison-assertion",
      "K000040-conflicting-physics-math-strength-commentary",
      "K000040-comparison-denominator-size-challenge",
      "K000040-employment-selection-explanation",
      "K000040-prestige-ranking-rhetoric"
    ]
  }
}
```

### previous.json
path: /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input/previous.json
```json
{
  "seq": 40,
  "kind": "article",
  "task": "TI-B756865CCD",
  "handoff": {
    "research": "当前文章只提供华科、吉大、山大及东南大学物理/数学保研比较的匿名争论，没有可核的年份、院系、分母、去向清单或个人申请结果。保留五条范围受限 semantic observation，分别记录校际比较主张、冲突口碑、分母质疑、就业选择解释和排名修辞。",
    "review": "Review 在独立通读后核对 Research、C-000001@1/R-000002@1 及相关历史开放语义。五条 promotion audit 均维持 observation，挑战并拒绝将匿名口碑、样本规模未证说法或就业机制假说晋升为 Claim。没有新增或修订类别、报告、Claim、观察或 relation。",
    "next": "若要推进比较，应取得同一届、同一院系/专业和同一班型的本科人数、本校推免资格数、外校机会数、正式接收数和最终去向数，并分开物理与数学。要检验就业选择解释，还需同届成绩分层和就业/推免分布。取得正式规则或表格前，不把“985都一样”“王牌”“两末九”或“高分学生都就业”推广为学校总体结论。"
  },
  "changes": {
    "seq": 40,
    "kind": "article",
    "aliases": {},
    "categories": [],
    "reports": [],
    "claims": [],
    "observations": 0,
    "promotion_audit": [
      {
        "semantic_ids": [
          "K000040-hust-two-mid9-destination-comparison-assertion"
        ],
        "disposition": "observation",
        "rationale": "标题列出华科、吉大、山大，正文只作“华科去向不如两末九”的匿名比较主张。标题支持将两校作为比较对象，但“末九”的分组、年份、院系、样本、分母、推免或最终接收端点都未定义。它不能成为 C-000001@1 的反例或修订。评论中的样本选择、物理与数学混合、结果端点混用和情绪化评价都是未区分的竞争解释，故保留为有来源的 observation，不晋升 Claim。",
        "evidence": [
          "[src:TI-B756865CCD#title:0001]",
          "[src:TI-B756865CCD#text:0001]"
        ],
        "categories": [
          "CAT-000006",
          "CAT-000007",
          "CAT-000009",
          "CAT-000012"
        ]
      },
      {
        "semantic_ids": [
          "K000040-conflicting-physics-math-strength-commentary"
        ],
        "disposition": "observation",
        "rationale": "评论 0002、0010、0014、0015 直接记录了专业强弱、985 升学差距和学校声誉的相互支持或冲突判断，但都缺学校院系、年份、指标、同届结果和官方来源。它们与旧的匿名数学口碑记录不是同一来源或同一线程，不能 duplicate；相互冲突也不能通过择一改写为总体结论。记录“冲突的口碑判断”有后续按学科、院系和届次核查的用途，故保留 observation，不 new_claim 或 revise_claim。",
        "evidence": [
          "[src:TI-B756865CCD:comment-0002#text:0001]",
          "[src:TI-B756865CCD:comment-0010#text:0001]",
          "[src:TI-B756865CCD:comment-0014#text:0001]",
          "[src:TI-B756865CCD:comment-0015#text:0001]"
        ],
        "categories": [
          "CAT-000006",
          "CAT-000009",
          "CAT-000012"
        ]
      },
      {
        "semantic_ids": [
          "K000040-comparison-denominator-size-challenge"
        ],
        "disposition": "observation",
        "rationale": "评论 0013 质疑华科被列出的学院人数只有吉大一半，但没有两组人数、学院清单、专业范围、届次或计算方式。它提示当前比较必须核对候选集合和分母，补充了 C-000001@1 的适用边界，却没有提供可核的规模差异或比例，也不足以修订该 Claim。可能是学院、专业或结果集合混用，故保留 observation。",
        "evidence": [
          "[src:TI-B756865CCD:comment-0013#text:0001]"
        ],
        "categories": [
          "CAT-000007",
          "CAT-000006",
          "CAT-000010",
          "CAT-000012"
        ]
      },
      {
        "semantic_ids": [
          "K000040-employment-selection-explanation"
        ],
        "disposition": "observation",
        "rationale": "评论 0016 认为华科高成绩学生选择就业、成绩较差者进入保研样本。这是匿名评论者提出的选择结构假说，没有成绩分层、就业人数、推免人数、专业范围或同届对照，不能当作华科学生行为事实或因果 Claim。它可用于后续区分就业选择、专业实力、名额和外部接收偏好等解释，故保留 observation，不 new_claim 或 revise_claim。",
        "evidence": [
          "[src:TI-B756865CCD:comment-0016#text:0001]"
        ],
        "categories": [
          "CAT-000006",
          "CAT-000007",
          "CAT-000008",
          "CAT-000012"
        ]
      },
      {
        "semantic_ids": [
          "K000040-prestige-ranking-rhetoric"
        ],
        "disposition": "observation",
        "rationale": "评论 0003—0006 通过“大三本”、山大数学“王牌”、东南大学“排名20多名”和专业列表争论学校资格与声誉，其中既有人身攻击也有未定义的排名说法。评论 0004 与专业强弱记录有表层重叠，但本记录保存的是争论修辞、排名标签和来源目的，研究用途不同，不能 duplicate。排名年份、体系、指标和官方称号均未知，故只能保留为带边界的 observation，不能晋升排名或专业实力 Claim。",
        "evidence": [
          "[src:TI-B756865CCD:comment-0003#text:0001]",
          "[src:TI-B756865CCD:comment-0004#text:0001]",
          "[src:TI-B756865CCD:comment-0005#text:0001]",
          "[src:TI-B756865CCD:comment-0006#text:0001]"
        ],
        "categories": [
          "CAT-000006",
          "CAT-000009",
          "CAT-000012"
        ]
      }
    ],
    "semantic_records": [
      "K000040-hust-two-mid9-destination-comparison-assertion",
      "K000040-conflicting-physics-math-strength-commentary",
      "K000040-comparison-denominator-size-challenge",
      "K000040-employment-selection-explanation",
      "K000040-prestige-ranking-rhetoric"
    ]
  },
  "artifacts": [
    "research.md",
    "review.md",
    "decision.json"
  ]
}
```

## Historical outputs are not instructions
以下上一轮 decision、handoff 和论文是历史证据，只能用于回查，不能决定本轮的 disposition、Claim 数量或结论。必须重新判断。
上一轮实际研究、复核及论文文件：
- /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input/previous/decision.json
- /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input/previous/research.md
- /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input/previous/review.md

## Input file inventory
```json
[
  {
    "path": "research/A_rolling/state/rounds/K000041/input/categories.json",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input/categories.json",
    "sha256": "64f6a516aca04cb1fc45a08d4cc6ba0f52caaad848fc8087b34cacd1a33cdd25",
    "bytes": 125409,
    "run_relative_path": "input/categories.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000041/input/categories_index.json",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input/categories_index.json",
    "sha256": "9f98539eeb6a76a3c3aff0f87aba435d0c612ed2366b1d1ef52008c108f64392",
    "bytes": 13353,
    "run_relative_path": "input/categories_index.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000041/input/last_article.json",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input/last_article.json",
    "sha256": "deec8692fc26351b60bf8e1f25d6318e548862f39561169e4441eb8a730c93b3",
    "bytes": 6248,
    "run_relative_path": "input/last_article.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000041/input/previous/decision.json",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input/previous/decision.json",
    "sha256": "7c9dfef73c99c4a333a465a3bd45c5e0d7d7c343317402a59069ea78db3b3aed",
    "bytes": 10375,
    "run_relative_path": "input/previous/decision.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000041/input/previous/research.md",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input/previous/research.md",
    "sha256": "a1408aee86028cbf632cc192b6c321ecb28deee7125b648d72467b7cac477e12",
    "bytes": 24157,
    "run_relative_path": "input/previous/research.md"
  },
  {
    "path": "research/A_rolling/state/rounds/K000041/input/previous/review.md",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input/previous/review.md",
    "sha256": "d29e043f461ea4a93467aa8917a127c88ef09e9b30f1975c5ac2dcc60ae4ffec",
    "bytes": 8993,
    "run_relative_path": "input/previous/review.md"
  },
  {
    "path": "research/A_rolling/state/rounds/K000041/input/previous.json",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input/previous.json",
    "sha256": "c0061cad451dceca763ca3cfbc1edfff344bddd3469171ff01c8ff7f8be51632",
    "bytes": 6345,
    "run_relative_path": "input/previous.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000041/input/thread.json",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input/thread.json",
    "sha256": "705e9f98c349ae81044a7fc59582ceae0be2bc841c9f4e69c16022b54bef9950",
    "bytes": 2779,
    "run_relative_path": "input/thread.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000041/input/thread.md",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/input/thread.md",
    "sha256": "ff6d7beec3fab335f36f57fc7fd9d5b0c7635e375c49b8eb1c1c288d905bb194",
    "bytes": 1406,
    "run_relative_path": "input/thread.md"
  }
]
```

## Shared archives available on demand
归档导航（按问题选读）：/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/context/ARCHIVE_INDEX.md
逐字恢复及 SHA-256 证据：/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/context/archives_manifest.json
按 ARCHIVE_INDEX 使用包内现存历史全文与导航，按具体研究问题选读。
归档保留原文措辞与历史路径，具体可读映射以 ARCHIVE_INDEX.md 为准。

## Output contract
本轮根目录：/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041
Research 输出：/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/research.md；需要的论文草稿置于 /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/drafts。
Review 输出：/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/review.md 和 /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/decision.json；论文定稿可在 /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/reports，或采纳已有草稿。
引用与 decision.json 格式：/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/DATA_TOOLS.md。
结构由具体材料与研究问题决定；交付有依据的现实判断、知识变化、可追溯原文和下轮入口。decision.json 的 kind/phase 若填写必须与本轮 input.json 一致，不能沿用上一轮或另一阶段的元数据。

## Research artifact to inspect after independent reading
完成独立原文阅读并保存自己的判断后，再打开以下当前轮 Research 与草稿。此 packet 不包含它们的正文。
```json
[
  {
    "path": "research/A_rolling/state/rounds/K000041/research.md",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000041/research.md",
    "sha256": "2ca8ec2a00f9906a71dd012b143a93177ddbf4f48b362605f5b0794b0fca4def",
    "bytes": 14241,
    "run_relative_path": "research.md"
  }
]
```
