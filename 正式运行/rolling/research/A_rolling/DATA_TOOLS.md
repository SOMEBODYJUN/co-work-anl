# 数据工具与语义增量

`knowledge.py` 负责资料准备、查询、提交、SQLite 快照和阅读导出。`packet.py` 负责确定性组装上下文。语义研究由 Research 与 Review 完成；Main 负责准备和提交。

## 复读与索引

生产 status.reading_progress.next_revisit 存在时，prepare-round 自动取原轮完整串，input.kind 为 revisit、revisit_of 为原 K 序号，使用 formal packet。原文、旧决定与旧版本不改。正式文章计数不增，复读与新文章均计入Main每三个工作单元的知识刷新节奏。生产两席不读取旧包、旧轮原稿、旧决定或审计。round、legacy 用于维护归档。同源材料只算一次，新的记录写清更正或净增量。

例子中的 ID 应按本轮替换。单条语义用 `{"id":"发现一","kind":"过程","text":"…","categories":["CAT-000002"],"source_blocks":["实际块ID"]}`。顶层 categories 用于词典增修。若仅逐条审查里明确给了单一 semantic_id 对应的 categories，提交也会保留该分类。观察行与开放语义分开，只有写了 observations 才用 observation。类别检索使用 links，历史更正另见 index_annotation。editorial_question 为当前版本的查证问题，不能引用作证据。

## 调用与数据库

在包根目录设置路径：

```sh
AR_REPO="$(pwd -P)"
AR_DIR="$AR_REPO/research/A_rolling"
AR_DB="$AR_DIR/state/knowledge.sqlite"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status
```

`--db` 是 `knowledge.py` 的全局参数，放在子命令之前。所有运行命令均显式传入真实数据库，尤其要区分生产 `state/knowledge.sqlite` 与验证 `validation/knowledge.sqlite`。

除 `packet` 可默认选择指定包内 `state/knowledge.sqlite` 外，其余命令均要求 `--db`。正式入口始终显式传入。`init` 创建新库；`pilot-commit` 和 `round-commit` 事务写入已有库。查询、prepare、export 和 backup 以只读方式连接源库，后几者把相应产物写入输出目录。

正式提交使用的Review packet须输出到本轮标准`packets/review/`，提交程序从该目录的manifest.json核验Research稿未被Review改写。重派或搬迁时先完整归档旧包再生成，不覆盖历史清单；Research可另选版本输出路径。具体断点见RUN_A.md。

## 命令总览

下表是接在 `python3 "$AR_DIR/knowledge.py" --db "$AR_DB"` 后的命令。

| 命令与参数 | 用途与约定 |
|---|---|
| `status` | 来源、知识对象、最后K、正式文章数及coverage；全量停止以coverage.done为准，复读和新篇均耗尽才完成 |
| `categories` | 现行分类词典及完整定义字段 |
| `search [关键词] --scope 范围 --category 类别ID --limit 20 --offset 0` | 检索候选；关键词、类别与分页按需要填写 |
| `claim ID` / `claim ID@版本` | 观点全文、所指报告版本、关联观察、关系及版本链 |
| `observation 数字ID` | 观察全文、类别、观点和原文块 |
| `semantic ID --seq N` | 指定轮开放语义的全文、原始 JSON 与持久引用 links |
| `report ID` / `report ID@版本` | 完整报告、直接依赖及原文引用；默认 JSON |
| `report ID@版本 --format markdown` | 完整可读报告、确切版本及直接引用索引 |
| `trace ID@版本` | 递归报告依赖与去重底层原文块 |
| `block 块ID` | 原文块、所属来源、字段及字符范围 |
| `thread 文章ID` | 完整标题、正文、全部已采集评论及来源元数据；默认 JSON |
| `thread 文章ID --format markdown` | 完整可读原文与评论，每个块展示一次 |
| `round N` | 指定 K 轮的输入、Research/Review、增量及交接 |
| `legacy ID` | 导入旧研究原件及其原始版本标签 |
| `prepare-round --out 目录` | 按队列准备下一正式文章 |
| `prepare-round --out 目录 --question 问题 --reports ID@版本 ...` | 准备具体专题与选定报告版本 |
| `bootstrap-research --run 目录` | 在正式轮根目录建立可恢复的 Research in-progress checkpoint，恢复已有准备目录时使用 |
| `prepare-pilot --n 0 --include 文章ID --out 目录` | 精确准备指定样本；`--include` 可重复 |
| `prepare-pilot --n 0 --include 文章ID --previous-run 前篇目录 --out 目录` | 准备下一单篇，并自动接续前篇已复核的类别增量和成果 |
| `prepare-pilot --from-plan input.json --include 文章ID --out 新目录` | 继承原计划并追加指定样本 |
| `pilot-commit --run 目录` | 提交最终汇合成果为 K0 |
| `round-commit --run 目录` | 提交正式文章或综合轮 |
| `packet --repo 包根 --run 目录 --role research或review --stage pilot或formal或synthesis或promotion --out 目录` | 组装本轮对应角色的 packet；首次研究提供完整06/07共同认知正文 |
| `backup --out 新文件.sqlite` | SQLite 在线一致快照，拒绝覆盖已有文件 |
| `export --out 目录` | 导出阅读用 Markdown、JSON、历史轮及所引原文 |
| `init --repo 包根` | 从包内当前语料与历史记录建立新数据库 |
| `init --snapshot 包文件.zip` | 从包含唯一语料根目录的 ZIP 建立新数据库 |

`init` 的两个来源参数互斥，且目标数据库必须不存在。日常生产接续从 `status` 开始，不需要初始化。命令参数可用各子命令的 `--help` 核对。

## 搜索与回读

全局参数 `--read-log 本席路径.jsonl` 放在子命令前，从包内 read_ar 调用。只记成功返回的检索请求、定位信息与库轮次，不保存全文，不推断是否读懂。检索可反复使用 `--also '动作甲|动作乙'`，要求同一命中对象同时包含各组的至少一个词。source 按块检索，若叙述分散在不同块，拆开查再按 thread 回读。input/semantic_index.json 是全库语义定位表，含未分类记录及校注标识。report_manifest.json 的 current 保存观点绑定的精确版本，unbound 保存未被当前观点绑定的现行报告。status.semantic_open 只统计原始 data.status 明记 open 的记录，semantic_after_pilot 单列 K0 后记录数。

`search` 采用字面子串匹配，竖线 `|` 分隔 OR 词项；它不是正则表达式搜索。无关键词时返回所选范围的候选列表。`--limit` 默认 20、最多 500；`--offset` 用于继续分页。正式 Research 先保存根目录检查点，再检索。semantic 的宽泛词项不要直接用 500 条导出文件，先结合类别、项目、人物或事件收窄，必要时按页读取；500 条适合明确的作者键或其他已知定位查询。结果包含定位 ID、版本或轮次及片段，实质研究继续回读完整对象。

| scope | 检索对象 | 类别筛选 |
|---|---|---|
| `claim` | 现行观点标题和摘要，包括导入旧观点 | 支持；包括直接类别和关联观察类别 |
| `observation` | 已提交观察文本 | 支持 |
| `semantic` | 开放记录的 kind、text 及保留 JSON | 支持，使用持久类别引用 |
| `report` | 报告标题及全文 | 支持，依据现行观点及其关联观察 |
| `source` | 原文块 | 不使用类别筛选 |
| `author` | 来源原始元数据 | 不使用类别筛选 |
| `legacy` | 旧研究原始 JSON | 不使用类别筛选 |

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" search '四非|双非' --scope claim
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" search '笔试|面试' --scope report
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" search '优营' --scope source
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" search --scope semantic --limit 20 --offset 0
```

类别 ID 从 `categories` 读取。将 `AR_CATEGORY` 设置为实际选定 ID 后，可依次查询：

```sh
: "${AR_CATEGORY:?先从 categories 选择实际类别ID}"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" search --category "$AR_CATEGORY" --scope claim
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" search --category "$AR_CATEGORY" --scope observation
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" search --category "$AR_CATEGORY" --scope semantic
```

K0 的预调查开放发现保存在 semantic_records，因此正式首轮按类别查询时应包含 `semantic`。旧观点尚未关联新分类时，以关键词、旧原件和报告补充检索。某类当前没有 claim 或 observation 时，继续看开放记录及词典例证。

从实际 semantic 结果取 `record_id` 和 `seq`，分别设为 `AR_SEMANTIC_ID`、`AR_SEMANTIC_SEQ`，回读全文：

```sh
: "${AR_SEMANTIC_ID:?先选择实际record_id}"
: "${AR_SEMANTIC_SEQ:?先选择该记录的seq}"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" semantic "$AR_SEMANTIC_ID" --seq "$AR_SEMANTIC_SEQ"
```

K0 记录的 seq 为 0。semantic ID 在一轮内唯一，跨轮可以重复；同名记录有多轮时必须传 `--seq`。返回的 `data` 保留提交时原始 JSON 和其中别名，`links` 给出提交时解析、校验后的持久目标。按实际引用回读 `block`、`claim` 或 `report`。

同作者检索使用原始 meta 中实际的 `author_key_hash`；meta 可能是 JSON 字符串。搜索结果只提供候选，须打开 `thread` 并结合人物、时间、项目和事件确认关系。`trace` 去重的是原文块，真实人物或事件是否独立仍由研究判断。

### 共同知识查询（正式工作区，独立首读之后）

包内 `read_ar` 保持本席检索日志。共同目录实时查询各滚雪球队与研究台的已提交成果，完整来源版本号避免各队本地编号冲突。

```sh
read_ar common-index --limit 60 --offset 0
read_ar common-search 补偿 --scope claim
read_ar common-search 导师 --scope report --history
read_ar common-show report "$COMMON_REPORT"
read_ar report "$COMMON_REPORT" --format markdown
read_ar trace "$COMMON_REPORT"
```

`common-index` 是相对 K280 的现行更新索引，可分页；Main 周期刷新另外保存相对上次刷新位置的增量。共同目录默认检索现行分支，历史版使用 `--history` 或准确 ID 回读。在工作区顶层也可用 `python3 run.py catalog lineage claim 来源:ID@版本` 比较分支，用 `catalog trace` 回查跨库报告依赖。

## 完整可读原文与返回结构

当前轮首先完整读取准备好的 `thread.md`。按检索结果回读其他原文或报告时，使用 Markdown 输出可直接阅读完整内容：

```sh
: "${AR_THREAD:?先选择实际文章ID}"
: "${AR_REPORT_REF:?先选择实际报告ID和版本}"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" thread "$AR_THREAD" --format markdown
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" report "$AR_REPORT_REF" --format markdown
```

线程 Markdown 保留来源元数据、标题、正文、全部评论和块 ID，每个原文块展示一次。报告 Markdown 保留确切版本、完整正文、直接报告依赖和原文引用索引。材料超过终端输出上限时，保存到当前轮的文件中并按连续范围读完。

需要程序处理或核对原始结构时，使用默认 JSON 或显式 `--format json`：

| 入口 | JSON 顶层结构 |
|---|---|
| `thread ID` | 数组 `[{"source": {...}, "blocks": [...]}, ...]`，每项是一份文章或评论来源 |
| 准备文件 `input/thread.json`，或预调查 `input/001/thread.json` | 对象 `{"thread": "文章ID", "parts": [...]}`，parts 对应上述数组 |
| `report ID@版本` | 对象，包含 id、version、title、body、seq、dependencies、evidence |

JSON 中 source 保留原始标题和正文，blocks 也保存分块文本；阅读同一正文时选择 Markdown 即可，JSON 用于需要核对的结构或元数据。已完整读过当前 `thread.md` 后，按研究需要查询其他对象，无需再次载入同一篇的全部 JSON 文本。

## packet

准备输入后，为即将执行的角色生成 packet。以下使用已设置的本轮 `AR_RUN`：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" packet \
  --repo "$AR_REPO" --run "$AR_RUN" --role research --stage formal \
  --out "$AR_RUN/packets/research"
```

Research 完成后再生成 Review packet：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" packet \
  --repo "$AR_REPO" --run "$AR_RUN" --role review --stage formal \
  --out "$AR_RUN/packets/review"
```

`pilot` 加载预调查角色；`formal` 加载正式角色；`synthesis` 在正式角色基础上额外加载 `synthesis.md`。每个新研究会话获得完整的共同研究方法、06/07、角色任务和研究指南。正式文章与复读的同一席续派，在已完成首读的基础上获得当前知识和后续研究任务。专题综合及其他独立阶段按对应角色提供完整研究背景。原文、控制文件、上一轮交接和按需历史归档具有确切路径；控制文件按对应阶段的阅读政策内联或提供完整文件入口。

Review组装要求Research完整交付。packet延后提供研究稿及草稿路径，首读不内联其正文。组装器不调用模型、不执行语义研究或写库；Review派发前会只读连接数据库核原文和已提交报告引用。搬迁包或切换数据库后重新生成即将派发的packet，原packet保留真实版本。

## 历史参考：预调查增量与 K0（日常正式轮不适用）

逐篇预调查的 Review 在 `decision.json.categories` 只写本篇新增或修订的类别，并保留本篇开放发现和交接。下一篇使用 `prepare-pilot --previous-run 前篇目录` 自动接续：把前篇 `input/categories.json` 与前篇 `decision.json.categories` 按 ref 合并，写成当前 `input/categories.json` 的完整草案。首篇输入快照为空，首篇或既有成果提供完整 categories 也可正常接续。

每个分类使用唯一的 @alias ref。修订沿用原 ref，只写改变的字段；新增类别提供 name、definition。合并是字段级浅合并，未列出的类别和字段继承，明确提供的数组或对象整体替换，因而 examples 等字段须包含完整有效内容。该操作不删除类别，预调查链中的 ref 保持连续，最终 K0 提交时再解析为持久 ID。

`--previous-run` 需要前篇目录及有效的 `decision.json` 对象。工具将存在的 `research.md`、`review.md`、`decision.json`、`experience.md` 逐字节复制到当前 `input/previous/`，并生成 `input/pilot_previous.json`，提供任务、handoff、类别快照、角色文件和 semantic_records 的入口。前篇、源数据库保持只读；两席完成状态和顺序由 Main 管理。

逐篇 semantic_records 记录新增内容和确实更新的旧条目；更新沿用 id，提供该条完整记录。Main 的 input/pilot_history.json 索引所有更早已复核成果，供两席查回未变记录。汇合时由 Review 按 id 核对历次修订、统一类别关联，保存最终有效记录。

`--from-plan` 决定本次样本集合，`--previous-run` 决定接续哪篇已复核草案，两者可以同时使用。完成所有样本后，汇合输入接入最后草案及各篇成果；汇合 Review 输出**完整最终词典**，Main 仅对该目录执行一次 `pilot-commit`。

以下是结构示例，示例文字和块 ID 须由真实研究交付替换：

```json
{
  "categories": [
    {
      "ref": "@category",
      "name": "类别名称",
      "definition": "依据样本确定的完整定义",
      "boundaries": "纳入与排除边界",
      "examples": ["真实例证与原文入口"],
      "logic_use": "后续召回和比较的用途",
      "retrieval_terms": ["实际检索词"]
    }
  ],
  "semantic_records": [
    {
      "id": "open-1",
      "kind": "事件或条件",
      "text": "值得接续的具体发现 [src:SOURCE_ID#text:0001]",
      "categories": ["@category"],
      "source_blocks": ["SOURCE_ID#text:0001"],
      "status": "open"
    }
  ],
  "handoff": {
    "research": "可接续的实际发现",
    "review": "复核后的实质修订",
    "next": "首轮研究入口与分类用法"
  }
}
```

K0 必须包含非空 categories，可以包含 semantic_records 和 handoff。预调查提交不接受非空 reports、claims、observations 或 relations；真实研究过程和解释保存在两席原稿以及开放记录中。已有导入历史观点保留其原有身份。

逐篇增量及汇合词典保留明确的 @alias ref，使父子类别、开放记录和前后篇定义保持对应。正式阶段使用 K0 收据中的持久类别 ID 接续。

## 正式轮的最小语义增量

完整研究保存在 `research.md`、`review.md` 和论文文件中。Research提出实际研究认识和知识更新建议，Review根据最终研究成果完成decision.json。Review 在 `decision.json` 只写本轮确实发生的变化；没有变化的数组可以省略。下例展示格式，实际内容及来源由两席研究产生：

```json
{
  "categories": [
    {"ref": "@newcat", "name": "新类别", "definition": "实际定义"}
  ],
  "reports": [
    {"ref": "@paper", "title": "实际研究题目", "file": "reports/paper.md"}
  ],
  "claims": [
    {
      "ref": "@claim",
      "title": "核心认识",
      "summary": "清楚、完整且有条件边界的观点摘要",
      "report": "@paper",
      "categories": ["@newcat"]
    }
  ],
  "observations": [
    {
      "ref": "@fact",
      "text": "具体事实、观察或推断 [src:SOURCE_ID#text:0001]",
      "categories": ["@newcat"],
      "claims": ["@claim"]
    }
  ],
  "semantic_records": [
    {
      "id": "open-1",
      "kind": "尚待发展的问题",
      "text": "保留新事件、条件或解释 [src:SOURCE_ID#text:0001]",
      "categories": ["@newcat"],
      "reports": ["@paper"],
      "status": "open"
    }
  ],
  "promotion_audit": [
    {
      "semantic_ids": ["open-1"],
      "disposition": "keep_semantic",
      "rationale": "本条仍是待发展的有来源问题，不提高结论强度",
      "evidence": ["[src:SOURCE_ID#text:0001]"]
    }
  ],
  "handoff": {
    "research": "本轮净增认识与相关旧知识",
    "review": "实际纠偏及采用结果",
    "next": "后续线索，或具体综合问题及报告版本"
  }
}
```

### 类别、报告与观点

`categories`、`reports` 和 `claims` 每项使用 ref。真实旧 ID 表示修订，本轮唯一的 `@alias` 表示新建。代码分配真实 ID，并在 `receipt.json` 的 aliases 中返回映射；别名只用于当前轮。

新类别需要 name 和 definition，其他解释字段按实际用途保留。修订旧类只写改变的字段，其余内容继承。`parent` 可以是实际类别 ID、本轮类别别名或 null；父类须存在，不能形成循环。

报告提供本轮内的相对 `file`，或直接提供字符串 `body`。文件可以位于 `reports/`，也可以采用 Review 确认的 `drafts/`。修订旧报告使用其已有 ID，提交生成新版本。引用已提交报告用 `[report:ID@数字版本]`；引用同轮新报告用 `[report:@alias]`，提交时解析为其持久 ID 和版本。

新观点至少有非空 summary 并绑定 report。旧观点只写修改项，未写字段继承。报告修订后，若观点应采用该新版本，在该观点增量中明确写 `report` 为对应报告 ID；需要指定历史版本时用 `ID@版本`。仅增加支持材料且摘要仍准确时，新增观察并关联旧观点即可。

每个观点的报告按问题组织，用实际证据说明判断、条件、替代解释、改判依据与边界；确有证据时再给行动和解释排序。遇到新佐证，可在原观点下连观察。若新实例改变了论证或用法，沿用报告 ID 写新版并让观点明确指向新版。summary 要直接写出带方向的判断，不能只写“不能证明”“待核实”或核查清单。这些是写作与复核的指引。两席和 Main 通过原件审读内容，程序不以小标题、固定前缀或字段判定研究判断优劣。

### 观察、开放记录与关系

observations 保存可复用事实、数值、陈述、条件、行为和有关推断；text 内用 `[src:块ID]` 保留来源。categories 关联类别，claims 可以关联零个或多个既有/本轮观点。观察 ID 由数据库分配，`observation` 查询使用实际数字 ID。

观察可选本轮唯一ref:"@别名"供处置对应，不能与类别、报告、观点别名冲突。收据observation_ids给实际数字ID，observation_refs给别名映射，提交后据此读回。仅在报告里写“保留观察”不会创建观察行。

### 新正式轮的逐条处置对应

article、revisit和synthesis的新提交都必须有promotion_audit，不按数据库大小决定。semantic_ids精确覆盖本轮semantic_records的id，每项只出现一次，同一行也不重复。没有新增语义时交[]，仍可单独增观察、报告或改观点。纯重复在review/handoff注明已有ID和去重理由，不必凑新语义。

每行需要semantic_ids、disposition、非空rationale与非空字符串数组evidence。显式src/report引用必须存在，本轮报告别名须在reports中声明。对应字段如下：

| disposition | 对应字段 |
|---|---|
| new_claim | claim_refs数组，指向本轮claims中的新@别名 |
| revise_claim | claim_refs数组，指向本轮claims中实际更新的旧ID |
| observation | observation_refs指向本轮观察ref；或observation_indices指向observations的0起位置。两者只选一，不能空、负数或用布尔值 |
| keep_semantic | 本条实际保存于semantic_records，不强造其他产物 |
| duplicate | 若还保存本条新语义，duplicate_of数组指向已存在的seq:record_id，并说明重复范围 |

允许多条语义支持一条观察或Claim，不要求来源块一一相等。程序只核对象对应，证据是否支持、来源是否独立由两席判断。旧已提交轮按原digest幂等返回，不套新规则改历史。历史promotion专轮沿用scoped格式，日常运行不重启晋升。

semantic_records 每项需要本轮唯一非空 id、非空 kind 和自然语言 text。其余字段按原始 JSON 保留。可选 `source_blocks`、`categories`、`claims`、`reports` 应为引用数组；这些字段和 text 中的引用会在提交时解析、校验并建立持久 links。类别和观点可引用本轮别名；报告引用会保存具体版本。新增正式语义须有真实source/report/claim引用之一，或显式evidence_urls（HTTP(S)来源数组）。URL仅作回查入口，不表示程序已读取或验证内容。未适用类别保留未归类理由，不从关键词自动猜类。处置的claim_refs不自动成为语义链接，适用claims/reports须另写在该语义中。其他开放字段不强制统一枚举或新增数据库表。

开放记录先让发现可检索、可回读。后续有充分材料和稳定用途时，再在新轮将相应认识发展为观察、类别或观点，保留原记录和来源。

relations 只在观点间确有实际关系时写入，每项包含 `from`、`to`、`type` 和可选 note。from/to 使用真实观点 ID 或本轮别名，type 由真实研究关系决定，例如支持、限定、反驳或互补。

handoff 可以是自然语言或小对象，说明净增认识、实质纠偏、后续入口和分类用法。已提交 handoff 中的本轮别名会解析为持久 ID；原始 decision 文件仍按原样保存。

## 引用、提交与版本

原文引用使用准备文件或真实查询中出现的 `[src:块ID]`。报告引用使用确切 `[report:报告ID@数字版本]`。跨来源用 `[report:rolling-2:报告ID@版本]` 或 `[report:research:R1@1]`，基线来源用 `base:`。支持 `[claim:来源:ID@版本]` 与 `[semantic:来源:轮号:记录号]`。语义的 claims / reports 字段也支持来源限定的精确版本。外部依赖由程序校验并单独登记，Claim 自身仍绑定本队报告，跨队依据写入本队报告正文。涉及共同观点的联合修订交研究台接续。程序校验已提交报告、观察和开放记录的引用并建立索引；具体事实归属、解释质量与证据强度由两席研究和复核负责。

提交读取本轮 `input.json`、`research.md`、`review.md`、`decision.json`，以及 decision 引用的论文文件。已有 `drafts/*.md`、`experience.md` 和 `run_log.md` 也会保存到本轮归档。论文文件路径须位于本轮目录内。

`pilot-commit` 与 `round-commit` 在同一 SQLite 事务中检查基础知识状态，分配 ID、保存版本、登记引用并发布一轮成果。准备后若基础状态已改变，提交会拒绝覆盖。相同输入和归档内容的重复提交返回原收据；同一轮不同内容不能覆盖已经提交的成果。

文章提交还检查其为队列中下一篇，成功后增加一次 completed_articles。综合提交检查实际问题和选定报告版本，保持文章计数不变。K0 始终为 seq 0；正式轮 seq 等于其 base + 1。

## 快照与阅读导出

`backup --out` 使用 SQLite 在线备份生成一致数据库，包含已提交 WAL 内容，执行完整性检查后返回路径、SHA-256 和状态。目标文件必须不存在，适合保存已提交知识与交接起点。

`export --out` 输出 `CLAIMS.md`、`OBSERVATIONS.md`、`SEMANTIC.md`、对应 JSON、分类词典、全部报告版本、所引原文及 `rounds/Kxxxxxx.json`。阅读导出便于审阅，数据库快照保留完整持久状态；未提交节点的现有文件还需连同工作区保存。
