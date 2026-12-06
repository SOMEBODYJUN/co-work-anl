# College analyses：六仓库接通层

本目录把用户指定的六个开源项目以 Git submodule 固定到可复核的提交，并把它们接到同一份规范化语料。桥接层只负责输入/输出转换、原文证据坐标、运行记录和错误恢复；分析算法仍由上游项目自己的代码、CLI、skill 或 API 执行。

## 六条原生流程

| 阶段 | 上游项目 | 原生能力 | 规范化交接 |
|---|---|---|---|
| 1 | DocETL | YAML/Python map、reduce、resolve、split、gather、extract | `integrations/normalized/corpus.jsonl` → `runs/<run>/docetl/` |
| 2 | LangExtract | `langextract.extract` 的结构化抽取和精确字符区间 grounding | → `runs/<run>/langextract/results.jsonl` |
| 3 | Content Analysis Plugin | Codex/ChatGPT skill 的八步 codebook/ICR 流程及官方 validator | → `runs/<run>/content-analysis/` |
| 4 | AICoE | CLI 五阶段：open coding、consolidation、application、patterns、synthesis | → `runs/<run>/aicoe/` |
| 5 | LLMCode | 原生 `llmcode.coding.code_texts`、主题分组和缓存 | → `runs/<run>/llmcode/` |
| 6 | SocialSciKit | QuantiKit、QualiKit、Toolbox、ICR 和可视化 UI | → `runs/<run>/socialscikit/` |

各仓库的远端、许可证、提交 SHA 和入口都在 [`manifest.json`](manifest.json)。首次在新 clone 中取出本分支后运行 `git submodule update --init --recursive`。

## 运行顺序

```bash
# 1. 先验证六个 submodule 和许可证/入口
python3 -m integrations.bridge.runner --doctor

# 2. 先看完整交接计划；默认不触发模型调用
python3 -m integrations.bridge.runner --plan

# 3. 原始 v3 JSONL 有两处物理换行破坏 JSON；生成可追溯规范化视图
python3 -m integrations.bridge.normalize \
  --input integrations/source/corpus_v3.jsonl \
  --manifest integrations/source/corpus_v3_manifest.csv \
  --markdown-root integrations/source/corpus_md \
  --output integrations/normalized/corpus.jsonl
python3 -m integrations.bridge.validate integrations/normalized/corpus.jsonl
```

真正运行某个需要模型的上游工具时，必须先检查它自己的 provider、额度和许可，再显式传 `--allow-llm`。例如 LangExtract 的 native API 入口是：

```bash
python3 -m integrations.bridge.runner --execute langextract --allow-llm \
  --model gpt-4o-mini --run-dir integrations/runs/college-analyses
```

没有 `--allow-llm` 时 runner 只输出计划，不会把任何模型返回伪装成研究结果。Content Analysis Plugin 不是 Python 包；它的 skill 按自己的八步流程运行，完成后用其仓库内的 `scripts/validate_coding.py` 校验来源、excerpt、覆盖率和频数。

## 规范化资料格式

规范化 JSONL 的每行都保留完整原文，并至少包含：

- `document_id`：沿用原始 `doc_id`，永不重新编号；
- `source`：平台、原生 ID、标题、URL、作者和年份；
- `text`：不截断的正文；
- `segments`：稳定的 `segment_id`、精确 `char_start`/`char_end` 和原文片段；
- `comments`、`evidence`、`labels`：后续阶段追加的结构化槽位；
- `provenance`：原始文件 SHA、物理行号、解析方式和字符数；
- `status`：`ready`、`review` 或 `quarantined`。

每个上游结果必须通过 [`result.schema.json`](protocol/result.schema.json) 回写 `run_id`、工具名、源文档/段落 ID、证据 ID、原文区间、上游 commit 和状态。没有精确原文支撑的模型输出只能标为 `review` 或 `incomplete`。

## 已识别的资料问题

原始资料中 `corpus_v3.jsonl` 有 2,234 个文档 ID，但 13 个物理行属于两条记录的未转义换行。规范化器已实测修复 `XH-319B724CE5` 和 `ZH-29BBE68815`，输出 2,234 条唯一记录、无隔离项，详见 `normalized/normalization_report.json`。旧的 v2、CSV、site 统计和 Windows 硬编码脚本均保留在 `source/` 作为历史输入，不能与 v3 主表混算；正式分析前应以规范化报告和 `source_registry.csv` 的版本为准。

## 当前边界

这一分支已经完成：六个真实仓库的克隆和提交固定、submodule 接线、规范化输入、统一 ID/证据合同、原生入口适配器、运行计划和静态 doctor。它还没有在没有用户模型授权的情况下运行外部 LLM，也没有把任何未经审核的分析结论登记进数学研究 registry。下一步是为每个项目创建隔离环境，按上游 README 跑其原生 smoke/test，再用小样本中文数据做端到端联调。
