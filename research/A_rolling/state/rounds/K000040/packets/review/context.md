# A Rolling context packet

本文件是独立新会话的入口；不依赖父会话记忆。组装器仅确定性读取与哈希文件，不调用模型或执行研究。
移动交付目录或更换数据库后重新生成 packet；以下路径均由本次实际位置计算。

## Role and stage
role: review
stage: formal
phase: standard
repo: /workspace/scratch/62ceebf04f1f/co-work-college
run: /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040
database: /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/knowledge.sqlite
input.json: /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input.json
packet output: /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/packets/review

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
AR_RUN=/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040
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
python3 "$AR_TOOL" --db "$AR_DB" thread TI-B756865CCD --format markdown
python3 "$AR_TOOL" --db "$AR_DB" round 39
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
  "base": 39,
  "seq": 40,
  "thread": "TI-B756865CCD",
  "question": null,
  "reports": [],
  "task": "TI-B756865CCD",
  "promotion_audit_required": true
}
```

## Current original-material paths
- /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input/thread.json
- /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input/thread.md

## Current controls and previous-round sources
以下快照与交接来自当前 run/input；较大的控制文件仅提供确切路径，须打开全文。

### categories.json
path: /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input/categories.json
File-backed control; read the full file at the path above.

### categories_index.json
path: /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input/categories_index.json
File-backed control; read the full file at the path above.

### last_article.json
path: /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input/last_article.json
```json
{
  "seq": 39,
  "thread": "TI-ADD487FC07",
  "handoff": {
    "research": "本篇 7 个原文块已逐块读取。新增五条范围受限观察，分别保留竞赛训练和省级奖自报、竞赛保研不加分的政策理解、教务处长口头留名额转述、考虑后放弃线索以及学院与政策范围追问。主帖正文和评论 0001 无可解释载荷，未建记录。",
    "review": "Review 先独立通读标题、空主帖和全部五条评论并写入基线，再核对 Research、完整类别词典、K000012-math-competition-preliminary-award-recommendation-credit-open@12、TI-6FE6314D3B、LEG-A-AWARD-RECOGNITION@3、LEG-A-AWARD@4 及相关旧语义。逐条挑战五项 promotion disposition 后，五条均保留 observation。没有新增或修订 Claim、Report、Category、Observation 或 relation。",
    "next": "取得目标学校、学院、届次、竞赛全称、奖级和适用推免细则后，分别核对资格门槛、排序加分、综测项目、材料和面试用途。对口头留名额核明承诺权限、名额性质、条件、书面凭据、公示及最终状态。若仍只有匿名转述，继续保留 observation，不把‘保研不加分’推广为通行政策。"
  },
  "changes": {
    "seq": 39,
    "kind": "article",
    "aliases": {},
    "categories": [],
    "reports": [],
    "claims": [],
    "observations": 0,
    "promotion_audit": [
      {
        "semantic_ids": [
          "K000039-math-competition-training-process-and-provincial-award"
        ],
        "disposition": "observation",
        "rationale": "Research 将这条记录置于 observation。Review 挑战了将它降为无可复用开放线索的可能，因为评论 0004 直接报告两个月培训、每周末听讲和做题、课下解题、看答案、隔几天重做、整理“两尺高”题目以及最后自报省级奖，保留这些行为和结果声称有明确研究用途。它与 K000012-math-competition-preliminary-award-recommendation-credit-open@12 的待核提问不同，也与 K000015-math-competition-lecture-support-reviewed 的组织方报道不同，不能 duplicate。Review 也挑战了晋升 Claim 的可能。赛事全称可能是全国大学生数学竞赛、数学建模、校内选拔或培训机构评奖，个人/团队归属、奖级、证书、年份和正式认定均未知，没有前后可比表现、课程成绩、评委反馈或外部核验。故只能保存为匿名评论者的训练过程与自报奖项 observation，不能推出能力提升、推免资格或竞赛计分规则。",
        "evidence": [
          "[src:TI-ADD487FC07:comment-0004#text:0001]"
        ],
        "categories": [
          "CAT-000001",
          "CAT-000011",
          "CAT-000014",
          "CAT-000012"
        ]
      },
      {
        "semantic_ids": [
          "K000039-math-competition-recommendation-policy-belief"
        ],
        "disposition": "observation",
        "rationale": "Research 将这条记录置于 observation。Review 挑战了把标题、评论 0002 与评论 0004 的重复陈述升级为条件性 Claim 的可能。三处仍来自匿名讨论链，没有学校、学院、届次、赛事名称、奖级、适用细则、计分公式、排序或结果。旧记录 TI-6FE6314D3B:comment-0004#text:0001 反而提供另一匿名发言者称其学校对数学建模国二加分，LEG-A-AWARD-RECOGNITION@3 也显示不同单位存在计分差异，说明当前“没有数学竞赛一项”不能跨单位推广。Review 同时挑战了把它降成无信息短评的可能。长评论者明确把政策缺项与投入失望联系起来，评论 0002 据此劝阻参加，构成可回查的规则理解和行动线索。故保留 observation，不 new_claim、revise_claim 或 duplicate。",
        "evidence": [
          "[src:TI-ADD487FC07#title:0001]",
          "[src:TI-ADD487FC07:comment-0002#text:0001]",
          "[src:TI-ADD487FC07:comment-0004#text:0001]"
        ],
        "categories": [
          "CAT-000006",
          "CAT-000010",
          "CAT-000012"
        ]
      },
      {
        "semantic_ids": [
          "K000039-verbal-reserved-recommendation-seat-claim"
        ],
        "disposition": "observation",
        "rationale": "Research 将这条记录置于 observation。Review 挑战了因说话者被称为教务处长就将口头表态升级为正式名额事实的可能。评论是回忆性转述，评论者与刘丛志的关系、说话场景、时间、名额类型、附带条件、决定权限、书面记录、公示和最终状态均未知。可能是推荐端资格、校内名额、接收端名额、条件性鼓励或记忆误差，不能 new_claim 或 revise_claim。Review 也挑战了把它当纯噪声的可能。评论者明确把表态与省级奖投入和保研失望相连，并质问承诺真假。该线索可用于核查承诺内容、授权边界和是否兑现，但与既有 p01-14-support-and-authority 机制相容不等于本篇个案已被补证。故保留 observation，不把转述写成资格、接收或结果。",
        "evidence": [
          "[src:TI-ADD487FC07:comment-0004#text:0001]"
        ],
        "categories": [
          "CAT-000003",
          "CAT-000002",
          "CAT-000006",
          "CAT-000012"
        ]
      },
      {
        "semantic_ids": [
          "K000039-considered-and-abandoned-competition"
        ],
        "disposition": "observation",
        "rationale": "Research 将这条记录置于 observation。Review 挑战了把“本来打算去”自动补成参加数学竞赛、已报名后退出或因保研不加分而放弃。评论没有明说活动对象，原因、决定时点、报名状态、训练状态和替代选择均未知。Review 也挑战了将其降为 keep_semantic 的可能。语境虽弱，但评论者确实报告了从打算前往到想后放弃的行为转折，保存为带明确不确定性标注的 observation 可支持后续核查，且与 K000012 的信息询问及其他竞赛案例均非同一事件。故维持 observation，不推出政策导致退出、竞赛不值得或已参加事实。",
        "evidence": [
          "[src:TI-ADD487FC07:comment-0003#text:0001]"
        ],
        "categories": [
          "CAT-000008",
          "CAT-000014",
          "CAT-000012"
        ]
      },
      {
        "semantic_ids": [
          "K000039-college-and-policy-scope-question"
        ],
        "disposition": "observation",
        "rationale": "Research 将这条记录置于 observation。Review 挑战了把评论 0005 的追问当成学院政策异质性证据。问句没有答案，不能证明各学院政策不同或相同，也不能证明全校规则。Review 同时挑战了将它删掉或只留 keep_semantic 的可能。它直接记录读者要求补充学院归属并核对跨学院适用范围，显示当前泛化不被材料支持，具有明确的后续信息确认用途。故保留 observation，不 new_claim、revise_claim 或 duplicate。",
        "evidence": [
          "[src:TI-ADD487FC07:comment-0005#text:0001]"
        ],
        "categories": [
          "CAT-000010",
          "CAT-000006",
          "CAT-000012"
        ]
      }
    ],
    "semantic_records": [
      "K000039-math-competition-training-process-and-provincial-award",
      "K000039-math-competition-recommendation-policy-belief",
      "K000039-verbal-reserved-recommendation-seat-claim",
      "K000039-considered-and-abandoned-competition",
      "K000039-college-and-policy-scope-question"
    ]
  }
}
```

### previous.json
path: /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input/previous.json
```json
{
  "seq": 39,
  "kind": "article",
  "task": "TI-ADD487FC07",
  "handoff": {
    "research": "本篇 7 个原文块已逐块读取。新增五条范围受限观察，分别保留竞赛训练和省级奖自报、竞赛保研不加分的政策理解、教务处长口头留名额转述、考虑后放弃线索以及学院与政策范围追问。主帖正文和评论 0001 无可解释载荷，未建记录。",
    "review": "Review 先独立通读标题、空主帖和全部五条评论并写入基线，再核对 Research、完整类别词典、K000012-math-competition-preliminary-award-recommendation-credit-open@12、TI-6FE6314D3B、LEG-A-AWARD-RECOGNITION@3、LEG-A-AWARD@4 及相关旧语义。逐条挑战五项 promotion disposition 后，五条均保留 observation。没有新增或修订 Claim、Report、Category、Observation 或 relation。",
    "next": "取得目标学校、学院、届次、竞赛全称、奖级和适用推免细则后，分别核对资格门槛、排序加分、综测项目、材料和面试用途。对口头留名额核明承诺权限、名额性质、条件、书面凭据、公示及最终状态。若仍只有匿名转述，继续保留 observation，不把‘保研不加分’推广为通行政策。"
  },
  "changes": {
    "seq": 39,
    "kind": "article",
    "aliases": {},
    "categories": [],
    "reports": [],
    "claims": [],
    "observations": 0,
    "promotion_audit": [
      {
        "semantic_ids": [
          "K000039-math-competition-training-process-and-provincial-award"
        ],
        "disposition": "observation",
        "rationale": "Research 将这条记录置于 observation。Review 挑战了将它降为无可复用开放线索的可能，因为评论 0004 直接报告两个月培训、每周末听讲和做题、课下解题、看答案、隔几天重做、整理“两尺高”题目以及最后自报省级奖，保留这些行为和结果声称有明确研究用途。它与 K000012-math-competition-preliminary-award-recommendation-credit-open@12 的待核提问不同，也与 K000015-math-competition-lecture-support-reviewed 的组织方报道不同，不能 duplicate。Review 也挑战了晋升 Claim 的可能。赛事全称可能是全国大学生数学竞赛、数学建模、校内选拔或培训机构评奖，个人/团队归属、奖级、证书、年份和正式认定均未知，没有前后可比表现、课程成绩、评委反馈或外部核验。故只能保存为匿名评论者的训练过程与自报奖项 observation，不能推出能力提升、推免资格或竞赛计分规则。",
        "evidence": [
          "[src:TI-ADD487FC07:comment-0004#text:0001]"
        ],
        "categories": [
          "CAT-000001",
          "CAT-000011",
          "CAT-000014",
          "CAT-000012"
        ]
      },
      {
        "semantic_ids": [
          "K000039-math-competition-recommendation-policy-belief"
        ],
        "disposition": "observation",
        "rationale": "Research 将这条记录置于 observation。Review 挑战了把标题、评论 0002 与评论 0004 的重复陈述升级为条件性 Claim 的可能。三处仍来自匿名讨论链，没有学校、学院、届次、赛事名称、奖级、适用细则、计分公式、排序或结果。旧记录 TI-6FE6314D3B:comment-0004#text:0001 反而提供另一匿名发言者称其学校对数学建模国二加分，LEG-A-AWARD-RECOGNITION@3 也显示不同单位存在计分差异，说明当前“没有数学竞赛一项”不能跨单位推广。Review 同时挑战了把它降成无信息短评的可能。长评论者明确把政策缺项与投入失望联系起来，评论 0002 据此劝阻参加，构成可回查的规则理解和行动线索。故保留 observation，不 new_claim、revise_claim 或 duplicate。",
        "evidence": [
          "[src:TI-ADD487FC07#title:0001]",
          "[src:TI-ADD487FC07:comment-0002#text:0001]",
          "[src:TI-ADD487FC07:comment-0004#text:0001]"
        ],
        "categories": [
          "CAT-000006",
          "CAT-000010",
          "CAT-000012"
        ]
      },
      {
        "semantic_ids": [
          "K000039-verbal-reserved-recommendation-seat-claim"
        ],
        "disposition": "observation",
        "rationale": "Research 将这条记录置于 observation。Review 挑战了因说话者被称为教务处长就将口头表态升级为正式名额事实的可能。评论是回忆性转述，评论者与刘丛志的关系、说话场景、时间、名额类型、附带条件、决定权限、书面记录、公示和最终状态均未知。可能是推荐端资格、校内名额、接收端名额、条件性鼓励或记忆误差，不能 new_claim 或 revise_claim。Review 也挑战了把它当纯噪声的可能。评论者明确把表态与省级奖投入和保研失望相连，并质问承诺真假。该线索可用于核查承诺内容、授权边界和是否兑现，但与既有 p01-14-support-and-authority 机制相容不等于本篇个案已被补证。故保留 observation，不把转述写成资格、接收或结果。",
        "evidence": [
          "[src:TI-ADD487FC07:comment-0004#text:0001]"
        ],
        "categories": [
          "CAT-000003",
          "CAT-000002",
          "CAT-000006",
          "CAT-000012"
        ]
      },
      {
        "semantic_ids": [
          "K000039-considered-and-abandoned-competition"
        ],
        "disposition": "observation",
        "rationale": "Research 将这条记录置于 observation。Review 挑战了把“本来打算去”自动补成参加数学竞赛、已报名后退出或因保研不加分而放弃。评论没有明说活动对象，原因、决定时点、报名状态、训练状态和替代选择均未知。Review 也挑战了将其降为 keep_semantic 的可能。语境虽弱，但评论者确实报告了从打算前往到想后放弃的行为转折，保存为带明确不确定性标注的 observation 可支持后续核查，且与 K000012 的信息询问及其他竞赛案例均非同一事件。故维持 observation，不推出政策导致退出、竞赛不值得或已参加事实。",
        "evidence": [
          "[src:TI-ADD487FC07:comment-0003#text:0001]"
        ],
        "categories": [
          "CAT-000008",
          "CAT-000014",
          "CAT-000012"
        ]
      },
      {
        "semantic_ids": [
          "K000039-college-and-policy-scope-question"
        ],
        "disposition": "observation",
        "rationale": "Research 将这条记录置于 observation。Review 挑战了把评论 0005 的追问当成学院政策异质性证据。问句没有答案，不能证明各学院政策不同或相同，也不能证明全校规则。Review 同时挑战了将它删掉或只留 keep_semantic 的可能。它直接记录读者要求补充学院归属并核对跨学院适用范围，显示当前泛化不被材料支持，具有明确的后续信息确认用途。故保留 observation，不 new_claim、revise_claim 或 duplicate。",
        "evidence": [
          "[src:TI-ADD487FC07:comment-0005#text:0001]"
        ],
        "categories": [
          "CAT-000010",
          "CAT-000006",
          "CAT-000012"
        ]
      }
    ],
    "semantic_records": [
      "K000039-math-competition-training-process-and-provincial-award",
      "K000039-math-competition-recommendation-policy-belief",
      "K000039-verbal-reserved-recommendation-seat-claim",
      "K000039-considered-and-abandoned-competition",
      "K000039-college-and-policy-scope-question"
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
- /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input/previous/decision.json
- /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input/previous/research.md
- /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input/previous/review.md

## Input file inventory
```json
[
  {
    "path": "research/A_rolling/state/rounds/K000040/input/categories.json",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input/categories.json",
    "sha256": "64f6a516aca04cb1fc45a08d4cc6ba0f52caaad848fc8087b34cacd1a33cdd25",
    "bytes": 125409,
    "run_relative_path": "input/categories.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000040/input/categories_index.json",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input/categories_index.json",
    "sha256": "9f98539eeb6a76a3c3aff0f87aba435d0c612ed2366b1d1ef52008c108f64392",
    "bytes": 13353,
    "run_relative_path": "input/categories_index.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000040/input/last_article.json",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input/last_article.json",
    "sha256": "36d24c4040953471ac0571a4f89e4963b7d0526208d6286d0ebc037629b90700",
    "bytes": 7573,
    "run_relative_path": "input/last_article.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000040/input/previous/decision.json",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input/previous/decision.json",
    "sha256": "f0d53e559a69c0cb0eeca20c6e3cffdf82c880c0dcc34547032b0de56889d25d",
    "bytes": 11251,
    "run_relative_path": "input/previous/decision.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000040/input/previous/research.md",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input/previous/research.md",
    "sha256": "6e8f3ea067d9ec6a3d57ca24023ff8a3efa41009efa45f0dfb524447533a5b51",
    "bytes": 24553,
    "run_relative_path": "input/previous/research.md"
  },
  {
    "path": "research/A_rolling/state/rounds/K000040/input/previous/review.md",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input/previous/review.md",
    "sha256": "3c037d0f113680cd7f252c278511360c499bb18f65aaf78daeceab5f74942371",
    "bytes": 12950,
    "run_relative_path": "input/previous/review.md"
  },
  {
    "path": "research/A_rolling/state/rounds/K000040/input/previous.json",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input/previous.json",
    "sha256": "84a68aac3e38c34fdbbd00c0abb24326330851ec9099116b797f577f29bcf8d1",
    "bytes": 7670,
    "run_relative_path": "input/previous.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000040/input/thread.json",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input/thread.json",
    "sha256": "8ee197d7eb6338120df9f5c5b051d80f4ef7fa3c628354691053780b246fdcb8",
    "bytes": 16608,
    "run_relative_path": "input/thread.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000040/input/thread.md",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/input/thread.md",
    "sha256": "47b4fa118e2041900c9f49bacff9bb1b8393ef8155904d6e17db28e9e1a83dfa",
    "bytes": 9147,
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
本轮根目录：/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040
Research 输出：/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/research.md；需要的论文草稿置于 /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/drafts。
Review 输出：/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/review.md 和 /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/decision.json；论文定稿可在 /workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/reports，或采纳已有草稿。
引用与 decision.json 格式：/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/DATA_TOOLS.md。
结构由具体材料与研究问题决定；交付有依据的现实判断、知识变化、可追溯原文和下轮入口。decision.json 的 kind/phase 若填写必须与本轮 input.json 一致，不能沿用上一轮或另一阶段的元数据。

## Research artifact to inspect after independent reading
完成独立原文阅读并保存自己的判断后，再打开以下当前轮 Research 与草稿。此 packet 不包含它们的正文。
```json
[
  {
    "path": "research/A_rolling/state/rounds/K000040/research.md",
    "absolute_path": "/workspace/scratch/62ceebf04f1f/co-work-college/research/A_rolling/state/rounds/K000040/research.md",
    "sha256": "a1408aee86028cbf632cc192b6c321ecb28deee7125b648d72467b7cac477e12",
    "bytes": 24157,
    "run_relative_path": "research.md"
  }
]
```
