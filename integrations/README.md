# 数学保研语料研究工作流

本分支当前执行第二阶段：建设研究系统、用真实材料试运行并验证。主入口是 `integrations.workbench.runner`。`bridge.runner --plan` 是上一轮的静态准备工具，不是本轮分析入口，也不代表完成研究。

语义判断由当前 Work GPT 和三个并行 subagent 完成；程序执行六个固定版本项目的原生代码、证据定位、校验、统计和导出。原生模型接口遇到新任务时写出完整请求并返回待答状态；当前 Work 作答后，工具继续原流程。不存在自动伪造模型输出的后备实现，不依赖外部付费模型服务，也没有另行部署 Agent 或虚拟机。

先查看 [真实案例与证据浏览页](reports/research-pilot.html) 或 [完整中文报告](reports/research-pilot.md)。两者展示原文、可读清洗、多标签判断、人物过程和四组跨文综合。新工作环境的实际接手步骤见 [交接说明](method/next_stage_handoff.md)。开发试点之外，另有3篇文章、10条评论的独立验收，不能与开发编码混称新盲测。

## 已经实际运行的能力

开发试点包括13篇文章和61条独立评论；四平台均有材料。所有74个单元都已全文语义阅读。各工具按研究用途选取不同范围，不能把每列数量相加成独立文章数。

| 项目 | 本轮实际调用 | 真实产物 |
| --- | --- | --- |
| DocETL | `DSLRunner` → `MapOperation`，再用 `ReduceOperation` 汇合六项目的证据 | 全部74单元的主题、处置与独立陈述；按四个研究问题综合发现、冲突、局限和核查任务 |
| LangExtract | `extract`、`UnicodeTokenizer`、原生 resolver | 7篇文章、13条评论，59条逐字匹配的抽取及字符坐标 |
| Content Analysis Plugin | 实读完整内容分析 skill；原生 `validate_coding.py` | 冻结9类多标签码本；12单元各由两位 Work 编码者独立判读；原生校验器均 PASS |
| AICoE | 原生 `pipeline.run` 五阶段、原生研究导出 | 6个单元的开放编码、整合、应用、模式和主题综合；精确摘录另存；QDPX保持原生单元级高亮 |
| LLMCode | 原生 `coding.code_texts` 和 `string_to_codes` | 13条评论、17条带精确摘录的开放代码；使用真实开发例句，未用验收材料教模型 |
| SocialSciKit | `ICRCalculator`、`ConsensusCoder`、`Exporter`、`project_io` | 消费两份独立编码；多标签一致性、分歧保留、严格双票共识、共现表、研究备忘与可回读工程 |

原生源码仍在 `upstream/` 六个 submodule 中，提交由 `manifest.json` 固定。适配代码位于 `native/` 和 `qualitative/`，源码补丁在 `patches/`。运行收据记录真实入口、加载源码摘要、输入文本摘要、精确 Work 请求和输出摘要。禁用或替换的只是模型传输、计费分词下载和不适合本环境的界面边界；未运行的训练、图形界面和额外聚类能力不算完成。

## 在新的工作环境恢复

先按根 `AGENTS.md` 使用用户提供的 `work.py open --branch college-analyses --token-file <仓库外Token文件> --full` 恢复完整工作区，再初始化固定子模块。本例保留 `--full`，以免默认稀疏检出遗漏研究代码与材料；若使用显式路径检出，须包含完整 `integrations` 和根协作文件。

```bash
git submodule update --init --recursive
python3 -m integrations.native.bootstrap --venv .venv
```

当前依赖锁针对 Linux x86_64、Python 3.12。bootstrap 创建不继承系统包的虚拟环境，按锁安装依赖，并把**当前 checkout**的 DocETL 注册为可编辑包，防止不知不觉导入旧工作区。

重放本轮真实答复并再次执行六项目原生流程：

```bash
LITELLM_LOCAL_MODEL_COST_MAP=True .venv/bin/python -m integrations.workbench.runner run \
  --run-dir integrations/experiments/replay-local \
  --answers-from integrations/experiments/pilot-v3/exchange

.venv/bin/python -m integrations.workbench.runner verify \
  --run-dir integrations/experiments/replay-local

.venv/bin/python -m pytest integrations/tests -q
```

重放是用本轮已经真实完成的 Work 答案重新执行原生代码，**不是再次调用GPT，也不是独立语义验证**。新源文、母文、提示词或码本发生变化会产生新请求；不能拿旧响应覆盖，也不能用重放记录冒充新分析。

如果退出码为75，读取本次 `exchange/requests/` 中待答任务，由当前 Work GPT或独立subagent完整阅读并作答，调用 `integrations.workbench.exchange.submit` 绑定原请求，然后重跑同一命令。`WorkPending` 会中止原生模型重试，不会填入假答案。首次独立编码必须在互相看不到对方结果时完成；重绑修正后的来源不再叫新盲编。

## 真实材料及数据格式

原始文章共2,234篇，评论CSV共6,834行。按平台原生评论ID核对后是6,254条独立评论，其中6,234条有文字、20条为空；580行是同一评论的重复采集。406篇文章有已采集评论，1,828篇没有已采集评论。这些是本批次覆盖情况，不能解释成其余文章在原平台没有评论。

`corpus/build.py`把独立评论接回母文，并保留每次CSV出现位置。四个平台均有文章父ID，但没有足够的回复评论ID；不能重建不存在的多层对话链。`published_comment_ids.json`冻结已发布ID，后续插入或重新排序不会给旧评论改号。

原文、可读视图和语义结果分开保存：

- `normalized/corpus.jsonl`：文章原文、原始来源和原文坐标；不截断正文。
- `corpus/comments.jsonl`：独立评论及全部采集来源；空文本明确保留。
- `corpus/pilot/units.jsonl`：开发试点，评论携带完整母文上下文及哈希。
- `corpus/heldout/units.jsonl`：未用于开发示例的验收材料。
- 每个原生阶段的 `results.jsonl`：源单元、上游提交、语义判断、逐字证据及坐标；`ok`只表示约定的证据/处理状态，**不等于外部事实已被证实**。
- `readable-views.jsonl`：HTML实体等传输字符的可读视图和逐段映射，所有证据坐标仍指向不可改写的原文。
- `evidence.jsonl` → `synthesis-input.jsonl` → `synthesis/findings.jsonl`：六工具结果到四组真实 DocETL reduce 的证据链；每条综合结论只能引用本组存在的证据ID。

清洗不按关键词、字数或点赞数筛掉尚未语义阅读的材料。广告、提问、传闻、缺图、含糊指代及攻击性话语由GPT逐条判读并留处置说明；没有证据的内容不被补成事实。

## 本轮发现并改正的旧问题

原始 `corpus_v3.jsonl` 其实是2,234条合法JSON记录。上一版使用`str.splitlines()`，把字符串里的U+2028误当成记录换行，随后错误“修复”了两篇文章，并造成后续原始行号错误。本轮改用物理LF读取，2,234篇正文已逐条与原始JSON完全相同；所有JSONL读取端也同步修正。详见 `method/source_integrity_correction.md`。

`experiments/pilot-v2/`保留修复前输入和真实判断；`pilot-v3/`使用正确原文。受影响的文章、评论母文、抽取和整批编码请求重新生成并复核；未变化的请求只能在内容哈希完全相同时复用。v3的编码复核不是又一次独立盲编。

旧 `source/profile.md` 中混合了用户自报背景和以前模型的学校判断、方向建议、权重等。当前 `workbench/project.json` 分开记录，后者不作为已确认事实。旧v2语料、旧派生统计和模板结果也不作为本轮实证结论。

## 验收边界

试点标签一致，仍有摘录边界和复核标志分歧；模型之间一致不能证明准确。没有独立核验的招生公告或人类金标准，就不声称校方规则已证实、编码已校准或准确率达到某个数字。文章、评论、多工具行、重复文本与申请事件有不同计数口径。

本轮保存工程、真实案例和复现证据，后续才按已验证的方法扩展到全量语料。进度、已完成检查、真实提交和下一步见 `workbench/PROGRESS.md`；材料研究方法见 `method/research_scope.md`；各工具边界见 `native/README.md` 与 `qualitative/README.md`。
