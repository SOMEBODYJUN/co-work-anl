# 从已验证的保研语料试点接手

接手后先校验开发试点归档。当前交付是六项目原生集成和真实小批验证。下轮是否扩大样本、开始全量研究，以那一轮的目标为准。用户自报背景、研究问题和证据规则见 [project.json](../workbench/project.json)。

## 1. 打开分支，先验原档

使用对话附带的 `work.py`，把示例路径换成附件的实际路径。进入输出 JSON 的 `repo` 目录，先读根 `AGENTS.md`。

```bash
python3 /path/to/work.py --repo ./college-analyses open --branch college-analyses --path integrations --token-file /path/to/token.txt
```

以下命令均在返回的仓库根目录执行。环境锁适用于 Linux x86_64 和 CPython 3.12。记录 `git rev-parse HEAD`，使验收结果能找回本次提交。

```bash
cat AGENTS.md
git rev-parse HEAD
git submodule update --init --recursive
python3.12 -m integrations.native.bootstrap --venv .venv
.venv/bin/python -m integrations.workbench.runner verify --run-dir integrations/experiments/pilot-v3
.venv/bin/python -m pytest -q integrations/tests/test_heldout_review.py
```

开发档 `verify` 应返回 `status=verified`、74 个源单元、390 行结果、486 个分组输入位置。它在临时目录重建投影，核对源文、评论母文、原生源码、收据、精确 Work 请求与结果。独立留出批次只运行 DocETL 和 LangExtract，使用上面的专项检查和 [两阶段重放命令](heldout_review.md)。若归档校验失败，记录首个报错、当前提交及子模块版本，在新输出目录复现，保留原档供比对。

如需确认本机确实能执行六个上游项目，在新目录重放已发表的 Work 答案。下面的入口在当前 Python 进程阻断网络连接，依赖安装已在前一步完成。

```bash
replay_dir=$(mktemp -d)
.venv/bin/python -m integrations.workbench.offline run \
  --run-dir "$replay_dir" --answers-from integrations/experiments/pilot-v3/exchange
.venv/bin/python -m integrations.workbench.runner verify --run-dir "$replay_dir"
```

这一步重算原生流程，语义作者、请求 ID 和答复内容沿用原记录。相同请求在多个工具或多次重跑中出现，语义判断次数和独立来源数均按原记录计算。

## 2. 新材料先落到可验的源记录

现有2,234篇文章和6,254条独立评论均已做格式核对。下一小批若取自现有原始库，只需写一份新的母文选择清单并生成独立的批次输入。若收到新增采集文件，先保留原件和哈希，在新的数据版本或工作树中对接下列字段。当前统一校验器通过固定的 `integrations/source/corpus_v3.jsonl` 和四张评论 CSV 回查字节。向这些源文件追加记录会改变整份文件的哈希，因此旧批次要在旧提交上验证。支持并存的另一套原始路径需要先扩展 `runner.check_sources`。

| 输入 | 应保存的字段及关联 |
|---|---|
| 文章原始 JSONL | 每个物理 LF 分隔一个 UTF-8 JSON 对象。沿用 `doc_id`、`platform`、`native_id`、`title`、`url`、`year`、`kw`、`author`、`likes`、`n_comment`、`body`、`chars`。完整 `body` 保留 U+2028、表情、空白和原换行。用原平台 ID 和已发文号去重核对；已发文号保持稳定。 |
| 评论原始 CSV | 保留现有表头和元数据。四平台均有 `comment_id`、`content`、`like_count`、`sub_comment_count`。知乎用 `content_id` 关联母文，其他三个平台用 `note_id`。小红书另有 `nickname`、`create_time`。各原生 ID 按字符串处理。 |
| 新批单位 JSONL | 文章和其已采评论一并带入。每行有 `source_id`、`document_id`、`record_type`、`parent_document_id`、`source`、`text`、`segments`、`provenance`。评论另有 `comment_id`、`parent_comment_id`、`parent_context`。后者包含 `document_id`、`title`、完整母文 `text` 和 `text_sha256`。评论自己的证据以其 `text[start:end]` 回切。 |

按 [语料重建说明](../corpus/README.md) 从原件生成规范文章和评论。已发评论沿用 `published_comment_ids.json`，新增评论使用 `母文ID:comment-native-原生ID`。同一平台、同一原生 ID 且字段相同的多行保留全部 `provenance.csv_records`；不同 ID 即使同文也各有独立记录。只有母文 ID 时保留 `parent_comment_id=null`。空正文、缺图、身份不明或未采到评论各自单列。

从**既有快照**生成一批新输入时，下例的 `selection.json` 由接手者先创建，`documents` 为“原文章 ID → 选入理由”的对象，可对照 [现有格式](../corpus/pilot/selection.json)。输出使用独立目录，构建器会同时写该目录下的 `pilot/units.jsonl`、`heldout/units.jsonl` 和材料清单。开发选择若与既有留出母文重叠，构建会报错。

```bash
.venv/bin/python -m integrations.corpus.build \
  --selection integrations/experiments/next-batch/selection.json \
  --output integrations/experiments/next-batch/material
```

## 3. 由本次 Work 回答新问题

从 [study.json](../workbench/study.json) 另存新 study。把 `study_id`、`units`、`native_selection`、`qualitative_selection` 指到这一批，路径按仓库根目录解析。沿用 `sampling` 说明抽样口径，只保留新批实际存在的 `case_units` 和每个研究问题的 `question_id`、`question`、母文 `parents`。历史的 `semantic_revisions` 是对特定文章的复核要求，须按实际来源选用。六项目各自的选样可参照 [原生选择](../experiments/pilot-v3/native-scope.json) 与 [定性选择](../qualitative/pilot_selection.json)。

DocETL 设为 `"all"`，读入本批全部文章和评论，其他方法按问题选源。Plugin 和 SocialSciKit 使用同一有序单元列表，后者消费前者两份判断。AICoE 读取各单元的非空正文，未把评论母文作为其研究访谈文本。Plugin 的现有编码校验需要从本单元摘出非空原句。真正的空文、空评留在 DocETL 的材料处置中。案例表取有本单元逐字证据的单元。综合只接收选定母文组内已经定位的证据。

统一入口按六个工具、案例和综合共八个阶段验收。遇到只包含空材料等无法满足这套验收条件的小批，可沿用 [单阶段入口](../native/README.md) 执行适用步骤，在覆盖表记录实际处理范围。留出集就是按单阶段运行的实证例子。扩大到全部材料时按母文组分批，逐批记录待读、已读、材料缺失及重叠来源；跨批结果另用运行 ID、原文 ID 与证据 ID 联合核对。仓库当前只验过小批，尚无整体语义完成或跨批一致性的实测结果。

```bash
study=integrations/experiments/next-batch/study.json
run_dir=integrations/experiments/next-batch/run
.venv/bin/python -m integrations.workbench.runner run --study "$study" --run-dir "$run_dir"
.venv/bin/python -m integrations.workbench.runner status --run-dir "$run_dir"
```

统一入口退出 **75** 表示已生成真实原生请求，等待 Work 作答。`status` 列出每条待答的 `request_id`、`task_type` 和文件路径。读取对应 `exchange/requests/<request_id>.json` 的全部 `messages`、`context`、`response_format`、`metadata`。原生提示给了全文时通读全文；对评论同时读母文，对归纳逐条读证据及其所属组。按该条要求准备正文答案。有些任务要求 JSON，有些要求特定文本格式。由实际作者填写自己的标识和本次实际声明的模型、推理档位。

```bash
.venv/bin/python -m integrations.workbench.exchange --exchange "$run_dir/exchange" submit \
  "$request_id" --content-file "$answer_file" --author "$author" --model "$model" --reasoning "$reasoning"
.venv/bin/python -m integrations.workbench.runner run --study "$study" --run-dir "$run_dir"
.venv/bin/python -m integrations.workbench.runner verify --study "$study" --run-dir "$run_dir"
```

其中 `request_id` 取当前待答清单的完整 64 位 ID，`answer_file` 指向这次作者实际撰写的答复。每批可能分几轮产生下一阶段请求；继续在同一运行目录回填、重跑，八个阶段均完成后再执行最后一行。读取历史答复来定位旧结果时在本次记录中注明重放。需要修改一个已发布的语义判断时，保留旧答，明确给出新研究问题或修订说明，产生新请求，记录新旧请求的关联和改判理由。仅交换文件哈希、校验成功或输出同字节不能充当新阅读凭据。

## 4. 抽样、盲编和验收分开计数

- 冻结研究问题、码本、示例和留出 ID 后，再给新上下文评审者派发留出全文。先让其记录独立初读及原文依据，再查看开发答案。两名初始编码者分别收到 `blind-A`、`blind-B` 请求，提交前互不看对方判断；解封后记入复核或裁决。三路协作可分别负责原生执行、两份盲编或留出阅读，主对话负责合并、原文复查和报告。实际派工、角色和先后顺序按本次记录。
- LLMCode 使用真实教学材料 `TI-0CAE94499E` 和 `TI-CA3046B62E`；LangExtract 也使用第一则的逐字问句。定性码本的开发来源见 [development_examples.json](../qualitative/development_examples.json)。分组时一起检查母文及其评论、同正文的不同 ID、可识别的转载和同一事件。已作教学、调参、修订或开发复查的材料留在开发侧。当前 LLMCode 会挡住与其两个示例同 ID 或完全同文的目标，其他交叉污染仍须在选样时核查。
- `heldout-v1` 已被阅读并发布。它可作固定回归基准。需要新盲测时，从未阅读、未用作教学的其它母文组中另选，记录选择时点和来源。两名同模型编码者一致、逐字跨度正确及程序可复算，是三种不同的结果。人类金标准、校方公告和独立结果查证均须另列来源。

## 5. 回流和待核

| 上次已经取得 | 交付定位 |
|---|---|
| 四平台开发批13篇61评全部经 Work 阅读。六个项目覆盖范围不同。390行结果中378行有逐字跨度，486个分组位置映射到4组原生 Reduce。 | [开发覆盖](../experiments/pilot-v3/coverage.json)、[原生综合](../experiments/pilot-v3/synthesis/findings.jsonl) |
| 5个人物记录、26个属性记录、34条申请事件。每条属性与事件可经本单元的 evidence ID 回到原文。 | [案例收据](../experiments/pilot-v3/cases/receipt.json)、[逐项复核](synthesis_claim_audit.md) |
| 独立留出3篇10评，含1篇空文章、2条空评论。DocETL 产生44条有引文的结果和3个空文处置；LangExtract 在1篇2评产生15条精确抽取。 | [独立初读](../experiments/heldout-v1/prereading.md)、[留出复核](heldout_review.md) |
| 12个双编码单元标签集合相同；24对判码中12对摘录边界不同、5对复核标志不同。原始判断、差异与严格双票共识均已保存。 | [方法和边界](../qualitative/README.md)、[差异表](../experiments/pilot-v3/socialscikit/differences.json) |

未决问题包括各年院系公告和证书效力、是否实际报到、导师长期培养、毕业去向与企业薪酬口径。各组 `next_checks` 记录下一份应找的证据。学校规则、个人录取概率和总体频率均超出这批目的抽样所能验证的范围。每批提交选样、固定版本、当前请求、实际作答、收据、覆盖和局限，迭代更新 [进度记录](../workbench/PROGRESS.md)。
