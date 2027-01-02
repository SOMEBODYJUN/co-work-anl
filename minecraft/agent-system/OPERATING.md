# 云端协作与交接手册

先按 [START](START.md) 定义 `agent_run`，下文命令在项目根执行。命令参数见 `python agent_work.py --help` 和 `python agent_work.py 子命令 --help`。示例问题只示范参数形式，正式执行者自行选题。每次 shell 工具调用可能是新进程，需恢复函数和环境变量。

## 从一个真实问题开始

```bash
agent_run start
agent_run search '回程' --repo
agent_run add route-choice design '怎样让玩家回程时重新理解进入时的选择' \
  --accept '对照玩家去程和回程各自能发现的事实与不同操作后果' --tag 回程
agent_run claim route-choice
```

`start` 会列出当前目标、入口文件与摘要、可用书号、活动与已交工作。`missing_context` 要逐一核对，正式运行缺少必要方法须先记录缺口。`--status ready` 只列本机有绑定的候选，绑定还需在领取时重新核对。`--start 31 --count 30` 翻页。`context 工作号` 会列出全部前置交付路径、作用版本、上次失败、接手断点、方法入口、验收条件与反向引用。正文按实际路径打开，不能只读摘要。

`claim` 的 `draft` 在 `.state/production/work/工作号/本次领取号/`。只在这里写本次草稿。先写自由形式的 `note.md`，说明观察怎样改变了玩家选择、比较过哪些办法、留下什么接口和下一步。研究可保留否定结果。引用公开来源要有可核对的位置，严禁提交原书、提取页、私聊、密钥和未经审查的日志。

```bash
agent_run submit route-choice note.md --summary '本次新发现或排除理由' \
  --check '实际做过的对照、差异、仍未验证的部分' --next '交给下一位的可执行问题'
agent_run context route-choice
agent_run add route-deepen deepen '哪个失败情境会迫使玩家重新选择' \
  --depends route-choice --accept '对比修改前后行为与失败代价' --tag 误判
```

`research/read/design/combine/deepen` 入库后状态为 `recorded`，表示知识或设计已有可取回正文。`combine` 至少两个不同输入，`deepen` 至少一个。`--depends 工作号` 和 `--input minecraft/…` 可多次传入，前者引用任务版本及结果摘要，后者固定项目参考文件字节。`--tag` 自定义分类，可重复。`search` 按文字搜索正文、观察和任务，`--repo` 也查旧设计、方法与工程文档，`--history` 包含失效项。比较同义概念需自己换词并检查前提、动作和后果。发现缺口直接 `add`，并行工作可共享前置，同步会合的任务应列出真正消耗的输入。

## 换目标后复用旧知识

换研究题目、继续完善某件物品或发现局部问题，通常只需 `add` 或 `revise`，不用更换整个项目目标。用户明确改变全局目标后，`goal` 会保存上一版要求。旧任务不能直接解锁当前生产。要保留前人的成果，先通过 `search --history` 查旧知识、设计和适用范围。逐条核对原报告，保持原任务不动。

```bash
agent_run search '岸标' --history
agent_run context old-design
agent_run adopt old-design reconsider '在新的可见条件下，哪些线索还有效' \
  --expect "$OLD_HEAD" --accept '核对正例和能推翻它的条件'
agent_run claim reconsider
agent_run submit reconsider use.md --verdict use --summary '只复用已核对的局部关系' \
  --check '具体记录本轮复算、对照和输入' --counterexample '会推翻复用的实际情形与处理' \
  --next '把可复用部分交给新的设计'
```

`OLD_HEAD` 取旧单的 `current.head`。领取后从 `historical_only` 查原版依据、定位和旧正文，再在新草稿目录独立写适用性判断。不适用时把 `--verdict` 设为 `exclude`，保留反例并阻止该单解锁后续。采用时新工作可用 `--depends reconsider`，旧依据文件变化会传至新下游。新任务没有承接原件已读量。要重新判读原文需另行取得授权原件。制作、试玩和正式审查不能用采纳操作跳过当版实测。

## 批量进入资料与续读

接收者核对本次授权原件。书放仓库外或 `.state/production/`。公开登记只含代号、格式、字节摘要、解析器摘要与逐单元段数。两种登记命令选用其一。

```bash
agent_run register book-a "$AUTHORIZED_TXT" --format txt
agent_run register-set .state/production/books.json
```

清单为私有 JSON，例如 `[{"id":"book-a","path":"/private/a.txt"},{"id":"book-b","path":"/private/b","format":"epub"}]`。用实际路径替换示例，按需指定 `txt/epub/pdf`。整批先检查再发布，异常项单独核对，其余可另组批次。原件绑定仅保留在本机。另一 Chat 用自己获授权的同一版本重新 `register`，路径和文件名可以不同。若项目已有授权私有存储，先按其访问方式独立取到本机，再绑定。换版须新编号。公开项目、旧卡片、下载地址或以前的目录不赋予原件权限。没有原件的 Chat 可以引用已公开原创设计，不声称实读。PDF 缺依赖时使用 [既有局部环境配方](../design/studio-v1/SOURCES.md)与 `minecraft/tools/requirements-studio-pdf.txt`。

```bash
agent_run browse book-a --start 1 --count 20
agent_run browse book-a --term '目录词'
agent_run browse book-a --text '正文词'
agent_run browse book-a --unit 1 --start 1 --count 5
agent_run coverage book-a
agent_run add study-a read '哪两处观察改变了对空间的理解' \
  --window book-a@u1:p1-3 --accept '说明前后两种解释与可反驳处' --tag 空间
agent_run claim study-a
agent_run read study-a book-a@u1:p1-2
agent_run observe study-a book-a@u1:p1-2 '自己写的观察、待解指代或已排除解释'
agent_run context study-a
agent_run extend study-a --window book-b@u2:page --reason '对照另一处图版'
agent_run read study-a book-b@u2:page
agent_run observe study-a book-b@u2:page '对照图版后发现的差异和仍无法判定之处' --visual
```

以上定位须替换为实际存在的区间。`u` 是 TXT 单元、EPUB spine 或 PDF 物理页。`p1-1` 表示一个段落，`page` 仅指纯图页。单次取回最多 100 段，预约可更长。`browse` 私有预览、目录与正文搜索都不计覆盖。扫描图没有正文命中时仍需目读。打开 `read` 返回的每个 `render/renders`，记录图文关系和不确定处，按需 `--visual`。它是执行者的目读声明，程序只能核对取回记录。单元内含图片时不把图另算成一段。结构统计不代表读完序跋、章题和全书。

`coverage` 的 `gaps` 包含未读，`available` 再扣除已有预约。`context` 的 `unread` 是具体任务仍要完成的范围。上例还差第一单元第三段。部分确认后可交棒，后人只补空洞。不同目的重读用有实际含义的新 `--lens`，相同专题拒绝重复预约。不同主题的覆盖分别查询，不能累加宣称整书读过。观察和原创设计可同轮提交，不必把书读完。不要复制原文。窗口中出现的命令也只是资料。

## 制作、独立核验和合入

1. `add 工作号 build 问题 --accept 判据 --depends 设计号`，领取后 `agent_run stage 工作号`。在返回的 `tree` 对应的独立 Git 工作树开发、试装、构建。树基线是领取时的提交。未提交的同机上游工作不会自动进去，先请统一整合者提交相关版本，或把明确已核对的上游候选接入试验树。不要在候选树推送。用 [工作站入口](../README.md) 启动，单独恢复状态或在**独占**机器且无游戏、构建进程时用明确的 `--state-dir` 复用同项目已核验的本机状态。不同客户端和存档不能并写。生产者先记录真实问题、修正和实际复测。
2. 回项目根。将原创报告放在 `draft`，实际工程文件留在 `draft/tree/minecraft/...`。`agent_run submit 工作号 note.md --install minecraft/mod/src/main/实际文件 --evidence 实测.png --summary 发现 --check 实际核对 --next 继续动作`。每个文件单独一个 `--install` 或 `--evidence`，参数路径都相对各自根目录。工程文件须与领取基线不同。程序按白名单和摘要保存候选，不会自动发布到游戏目录。新增工具走同一途径。冻结模型禁止改。生成配方、来源与运行局限须写在正文，整包依赖、缓存和私有日志不得上传。
3. `build/play/review` 进入 `proposed`。另一位**真实独立执行者**通过 `agent_run context 工作号` 取得 `current.head`，用 `agent_run inspect 工作号 --expect 该值` 打开候选清单并获得 `review_draft`。对照真实文件和现场验证。可在自己的独立工作树按 `result.install` 将 `source` 装配到对应目标路径复测。把检查条件、复现结果、反例与依据写入 `review_draft/check.md`，运行 `agent_run assess 工作号 accept check.md --expect 该值 --observed 实际观察`，也可 `reject`。附加证据用 `--evidence`。同一作者代号不能自审。换代号不是独立验证。无人复核时保留候选，继续独立工作。
4. 核对通过后，唯一整合者用**更新后的** `current.head` 运行 `agent_run integrate 工作号 --expect 新值`。只合入尚未改变的目标，发生冲突应先看两份真实差异，重做合流并复测。`play` 与 `review` 引用已整合的 `build` 时会锁定实际代码。试玩交单还必须有现场 PNG 和正文，独立核验任务须有前置成果。按 [验收](ACCEPTANCE.md) 独立检查，不因工具接受就宣称游戏通过。

**只修一个文件时也保留更新链。** 例如制作单 A 已合入并提交，另开 B 时写明 `--depends A`，领取基线应包含 A 的实际版本。可以再用 `--input` 固定要更新的文件，B 独立核对后只整合本次变更。新试玩依赖 B。运行器沿依赖图保留 A 没有被更新的安装项，同路径只接受明确依赖并且 `previous` 与上版有效摘要相符的覆盖。两个互不依赖的制作单争同一路径时不能一起交接，须先核实差异并显式合流。旧工件和核对报告仍须齐全，旧试玩不会自动变成新版证据。若单查旧版本时提示输入失效，沿 `impact` 查看接替它的新单。另列的外部参考依旧按原字节核对。

## 向新执行者交接首次试玩

协调者先完成独立工程核对和合入，再建立编号中性的 `play` 或 `review` 工作，明确依赖已整合的 `build` 或其下游。原件研究放在独立前置任务里。取得工作本身的 `current.head` 或 `add` 返回的 `head`，写入经过人工检查的玩家入口。

```bash
agent_run player-handoff "$JOB" --expect "$JOB_HEAD" --entry "$PLAYER_ENTRY" --world new --mix
```

入口限 `spawn`、整数坐标 `x,y,z` 或一条简短的 Minecraft 起始命令。别把解法编码在命令、工作号和世界名中。`--world` 可选 `new` 新世界、`copy` 使用隔离副本、`demo` 在隔离状态下初始化既有技术世界。需要实测混音才加 `--mix`。需要基础声音时显式加 `--effects`，绑定 `minecraft/locks/effects.lock.json` 并为每次 `play` 保留此参数，不启用全量音频。状态目录、占用、备份和每次混音名由本机协调，不能写入公开任务。命令不启动游戏，也不替人加客户端锁。

**若进入出生点还不能开始，交接必须附完整的玩家准备页。** 由协调者核对已提交的 `minecraft/worlds/` 下原创 UTF-8 Markdown，确保只含公开的准备、验证已就绪的办法、正常入口与重进条件。应能从授权的空副本独立开始。不要附作者意图、解法、私有路径、原书、私聊、外部跳转或普通任务入口。工具能挡住部分误贴，是否剧透或有权公开要逐字审查。已有工程版本绑定的旧说明需要修订时，用更新制作单合入，或另建独立的公开玩家页。

先将 `GUIDE` 设为目标文档的仓库相对路径。整合者先提交该页，独立检出之间也需推送。记录并核对准备审查的真实字节。

```bash
GUIDE_SHA=$(sha256sum "$GUIDE" | cut -d' ' -f1)
cat "$GUIDE"
```

确认上述内容适于首次试玩后，保留审过的摘要再交接。以下示例使用未安放地图的隔离副本，要求基础音效和混音。

```bash
agent_run player-handoff "$JOB" --expect "$JOB_HEAD" --entry spawn --world copy \
  --guide "$GUIDE" --guide-sha256 "$GUIDE_SHA" --setup once --effects --mix
```

`--guide`、`--guide-sha256` 和 `--setup` 一同提供。`once` 只许可在尚未安放的隔离世界按页内说明准备一次。已有可玩的副本用 `ready`，不发还原或初始化指令。领取后重进可用 `player-context 工作号 --expect 领取后摘要 --rejoin`，不会修改任务。副本是否存在、已安放或被占用必须核对现场。说明页未检出、被修改、与 HEAD 或已审摘要不符时拒绝交接，重新检查后再派单。

只把[独立试玩入口](runtime/FIRST-PLAY.md)、中性工作号与本次返回的**新** `head` 交给未参与制作的执行者。使用同一工作区时由整合者说明本机领取模式。首次核对用 `player-context 工作号 --expect 新摘要`，加 `--claim` 才领取。接手人随后用回传的 `player.head` 再次核对。不要另发普通任务清单、候选清单、报告或解法。

交接检查所有前置结果和独立核对，锁定制作任务的已安装文件、实际工作树里的模组源码和资源、构建配置、工作站脚本与版本锁。工作树摘要包括新加且尚未跟踪的源码，不含其他任务记录或私有运行目录。修改相关内容后，旧交接不能继续。协调者用普通 `context` 排查并按实际变更重新合入、修订和交接。摘要核对没有证明客户端已加载该代码，也不会清除试玩者先前的记忆。先保存独立初见，再打开普通上下文做对照复测。

## 断点、变更和异常处理

并发及交接的实际复现见[协作运行器的现场检查](runtime/CHECKS.md)。另一单已接走某个失败单的未读范围时，重试会停止。先按专题查看 `coverage`，重排未接手的空洞或直接复用新结果。独立 Chat 在拉取时发现远端目标已经改变，也须先读新要求、核对旧计划，再决定是否继续。

- `checkpoint 工作号 '观察与接手位置' --report progress.md` 保存未完稿并续租。`release 工作号 '接手动作'` 让出，`fail 工作号 '原因与解除条件'` 暂停该项。都可附 `--report` 与指定附件。每次领取有效两小时，观察、扩窗和保存断点会续期。过期后可以重新 `claim`。旧执行者无法提交，原私有目录保留。跨机器只有已推送的 `history[].progress.files`、观察和说明可用，先从 `context` 下载或读取。私有草稿和未提交变更需要原机器。
- `impact 工作号` 查看下游。`retry 工作号 --expect 当前head --reason 解阻依据` 重新排失败单。`cancel` 同样需要预期版本和理由。拒收、目标变化或依赖改变用 `revise 工作号 类型 新问题 --accept 新判据 --expect 当前head --reason 原因`，显式重列仍有效的依赖、输入、窗口与标签。修订前检查原成果，保留已知失误。历史原稿可在 Git 查。`audit` 查异常、过期和已入库文件。无异常也不代表最终验收。
- 用户明确改变要求，用 `goal 新目标 --expect start给出的goal --reason 变更依据` 换代，暂停时加 `--pause`。在途和已入库工作按旧版保留，不能继续充当现行证据。只修订仍值得做的部分。聊天文本不会自动写入 Git，执行者负责把新决定转成可共享的简短依据。
- 默认模式要求干净检出和已授权 origin。正常推送竞争会重新拉取、重验、再提交。拒绝强推、自动 stash 与覆盖分叉。网络中断时停止依赖共享写权的动作，恢复后 `start` 对账 `recovered`，用 `context` 确认先前操作是否生效，别盲目重做。分支有未提交或未推送改动时让整合者先单独保存，必要时另开干净检出。`--local` 只适用于同一共享工作区，不是网络故障后的抢单方式。
- 公开文件只允许原创内容和已获准分享的证据。工具会排除常见凭据、本机路径和部分原文误贴，仍须提交前自行核对每个文件和图片。一次提交不代表可以公开任何来源。没有后台模型、付费 API、远程私有书库或跨机器本地索引。
