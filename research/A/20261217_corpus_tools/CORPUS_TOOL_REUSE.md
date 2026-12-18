# College Analysis 的语料工具接入

2026-12-17补充：[从原文产生有用结论](../20261217_red_nodes/RED_NODE_METHOD.md)。本页的批处理、主题和检索接入没有验证机制结论的生产能力。当前优先补上从现实差异提出解释、区分竞争解释、A/B反馈改判的操作；聚类作为候选发现入口，是否扩用须看它对实际判断的增益。

## 选择

先接入 DocETL 的逐串批处理和断点。用 BERTopic 对原文片段及已核对的语义记录分别做候选聚类，用 LLooM 的方法把高价值候选写成带纳入、排除和反例的概念卡。把现有词法、作者和相似候选工具交给定向搜索子代理，用来找续篇、补条件和反例。B 可以借用 discern 的发现与测量隔离，先按人和来源族重新定义观测与抽样。A 的既有整串双读与裁决提供首读对照。

| 已核实源码 | 重点复用 | 本项目需改的地方 |
| --- | --- | --- |
| [DocETL 及官方例子](https://ucbepic.github.io/docetl/examples/presidential-debate-themes/) | YAML 的 map、resolve、reduce，Jinja 提示词、输出 schema、分工序缓存 | map 的单元用完整一串。resolve 用于归并标签候选，人、项目和结果按既有规则复核。程序独立核对输入输出串 ID、原件字段和引用 |
| [Thematic-LM 论文](https://openreview.net/pdf?id=jiv0Gl6sto) 和 [neubig 的开放实现](https://github.com/neubig/thematic-analysis) | 多个独立编码员、码本汇聚、复核、主题归纳，源码中有逐角色提示词 | 这是受论文启发的实现。原版按文本段编码，代码包含并行编码和多阶段汇聚。我们保留整串、证据坐标和两路首读锁稿 |
| [LLooM](https://github.com/michelle123lam/lloom) 和 [TopicGPT](https://github.com/chtmp223/topicGPT) | LLooM 的摘录、概念归纳、重打标签。TopicGPT 的主题生成、合并和带引文的分配提示词 | LLooM 原版评分的部分解析问题会与否定一起落到 0。TopicGPT 配置可删除低频主题。申请失败、少见反例和未判状态应单独保留 |
| [BERTopic](https://maartengr.github.io/BERTopic/) 和 [fastText 语言识别](https://fasttext.cc/docs/en/language-identification) | 前者做多视角聚类，后者给语种候选。现有字符检索负责保留中文简称和精确词项 | 语种和语用分别打标。正文、评论可分别做语种标签，保留中英混写或文本太短。亲历、转述、政策引用、归因和建议按片段多标签。任何簇都允许跨出去搜 |
| [Deep Agents](https://github.com/langchain-ai/deepagents/tree/main/examples/deep_research) | 抄主控给研究子代理独立上下文和查询范围的方式，把网页检索工具换成库内检索 | 按待回答的证据问题派工。续篇搜索优先按作者线索，反例可以跨主题，关键引文回到原文。两个首读席先各自锁稿，再独立裁决 |
| [discern](https://github.com/LLMAnnotationResearch/discern) | 先找候选变量，再在独立样本复测。借用分半复测、对照标签和全体假设的多重检验设计 | 原实现按文本行拆分和置换。重复申请、同人多帖、转载、报告偏差和未知入选状态要按问题重设分组、端点及抽样限制 |
| [LLM Tracker](https://github.com/childmindresearch/llm_tracker) | 概念发现、正反例、引文、与独立标签的比对 | 原版匹配重复引文可返回第一处。本原型要求给出原件 ID 和唯一逐字引文，由程序绑定正确字符坐标 |

如用实体图和社区报告做全库导航，可参考 [GraphRAG 的 Parquet 子表及原文回链](https://microsoft.github.io/graphrag/index/outputs/)。目前先复用现有 SQLite FTS 和兼容的主题层，主题增益用实测决定。

## 数据和代理的交界

| 层 | 数据单位与存放 |
| --- | --- |
| 原件 | 沿用 `data/sources/articles.jsonl`、`comments.jsonl` 与只读 SQLite。通过 `thread_id` 拼整串，每段保有 `source_id`、类型、原文和 SHA |
| 批量首读 | 试验目录中的 `threads.json`、`checkpoints/`、`candidates.json`。有新版本就另开目录，记录输入 SHA、Git 版本、模型和提示词版本 |
| 证据与知识 | 经程序绑定的候选继续进入现有独立复核。字符偏移用 Python 切片 `[start,end)`。确认后走 A01 的现行主张和证据更新入口 |
| 聚类与标签 | 后续可生成独立的 Parquet 投影，作为检索索引。按文本主题、叙事行为、申请过程或机制分别产生派生归属，支持一条证据参与多个主题 |
| 量化观察 | B 按人、项目、关卡、该时点可见的信息构建一条观察，保留明确无、没报告、含混和正观察。附可回溯证据、分母资格和来源族 |

例如「已准备 PINNs、没有用贪心、面试追问贪心时没有答出、后来获得优营」分别是准备行动、方法事实、当场反馈与后续结果。可优先研究准备与追问的错位，并把优营作为对应阶段的另一个端点。留下单场结果未知，避免把同一篇叙述压成一个「面试通过」标签。原文 `ZH-CF7E89645F`。

主控只为具体悬案启动额外搜索。给一个子代理找同人续篇，另一个按可区分的条件找相反结果。各自回传 `query_id`、证据坐标和它会改变的判断。现成入口是 [corpus.py](../20261212_language_study/tools/corpus.py)、[thread_query.py](../20261212_language_study/tools/thread_query.py) 和 [已有专项检索](../../next_stage/A02/same_work_continuation/retrieve.py)。量化同一含义前先保留原句和语用功能，例如「我过了」「我听说会过」「过了也不去」对同一关键词提出不同的观察。

[OpenAI Swarm](https://github.com/openai/swarm) 的原仓库将其定位为教学原型，后续开发转入 Agents SDK。本项目可以沿用现有执行者与检索入口，参考 Deep Agents 的独立检索任务结构。

## 下载和运行

下面在 `college-analyses` 仓库根目录执行。仓库外建立运行目录，通过已经配好的模型供应商环境变量接入。示例模型是可替换的试点配置，换模型或提示词时使用新的运行目录。

```bash
repo="$(pwd)"
prototype="$repo/research/A/20261217_corpus_tools"
run_dir="$(mktemp -d)"
git clone https://github.com/ucbepic/docetl.git "$run_dir/docetl"
git -C "$run_dir/docetl" checkout --detach 3313079b9dbd40dd49e0afbe4b9c204b12614f00
python3 -m venv "$run_dir/venv"
"$run_dir/venv/bin/python" -m pip install "$run_dir/docetl"

cd "$run_dir"
"$run_dir/venv/bin/python" "$prototype/replay.py"
python3 "$prototype/bridge.py" export ZH-F7ADA917BB ZH-6EE06AADEA > threads.json

# 使用环境中已配置的模型 API，此命令会调用模型。
DOCETL_HOME_DIR="$run_dir" "$run_dir/venv/bin/docetl" run "$prototype/extract.yaml" --max-threads 2
python3 "$prototype/bridge.py" bind threads.json candidates.json > bound_candidates.json
```

用现成冻结窗口可跳过 export，将 [prepare_packs.py](../../next_stage/G01_A/prepare_packs.py) 导出的某个 `pack<N>.json` 复制为新运行目录的 `threads.json`。长串需在调用前预先核定输入及输出预算，必要时分段并保留相邻语境，再回整串合并。

| 已下载源码 | 固定提交 | 许可证及入口 |
| --- | --- | --- |
| [DocETL](https://github.com/ucbepic/docetl) | `3313079b9dbd40dd49e0afbe4b9c204b12614f00` | MIT，`docs/examples/presidential-debate-themes.md` |
| [Thematic Analysis](https://github.com/neubig/thematic-analysis) | `1ed626102c0546cf051678c6c5af9d9a0a7c35d3` | 项目元数据声明 MIT，该提交没有单独 LICENSE，`src/thematic_analysis/prompts.py` |
| [LLooM](https://github.com/michelle123lam/lloom) | `8252533ab6018bea89c1e33e31c0f8fb6a07a707` | BSD-3-Clause，`text_lloom/src/text_lloom/prompts.py` |
| [TopicGPT](https://github.com/chtmp223/topicGPT) | `e6499ef7f3db8bba2bcff30e4d636b11d2acc97d` | MIT，`prompt/`、`config.yml`、`data/input/sample.jsonl` |
| [Deep Agents](https://github.com/langchain-ai/deepagents) | `e81a51f7c3e016c5f7adc62bc1dfd0d246e2f126` | MIT，`examples/deep_research/agent.py`、`examples/deep_research/research_agent/prompts.py` |
| [discern](https://github.com/LLMAnnotationResearch/discern) | `0fd4c201429ffb63f4bf4f9fde5c5e40b0b9a9d2` | MIT，`src/discern/prompts.py`、`examples/campaignview/verify_unique_results.py` |
| [LLM Tracker](https://github.com/childmindresearch/llm_tracker) | `48bc2ad4042fa1d7a13c0a96886a8b3bf3569dcb` | MIT，README 的 Discovery 及 Coding 教程 |

## 已跑结果与下一次对照

- DocETL 0.3.0 已从固定提交装入独立 Python 3.12 环境。全库导出 2,234 串、6,254 评论、8,488 个唯一原件 ID。全库导出 SHA-256 为 `ddd98237381fc720356381b1c2c41174f81c9b044243aa4aebe8c0c39d57d7f0`，两串演示输入为 `7dd1274383303cffb3d6d21d3bc7721618e06fa7aa54de10d6e4da91cfadf2ea`。
- [离线回放](replay.py) 通过了真实两串、11 条评论和三条精确引文定位。伪造引文、漏掉整串、错误类型的空集合、重复锚点均被拒绝。模型响应由固定样例替换，调用数为 0。已验证导出、提示词渲染、结构验证、批次保存和引文绑定。真实模型的中文提取质量留待实跑。
- 以现有 `corpus.py` 重建了完整 FTS 缓存。正文及评论中同一来源同时出现「方向」「追问」返回 36 串候选。这是现有检索入口的复验，语义相关性留待回读。
- 在 discern 原版上用 `PYTHONPATH="$PWD/src" python examples/campaignview/verify_unique_results.py` 重放了作者保存的 3,961 份传记数据和分类。真实分组的 72 个候选有 50 个达到其事先设置的 5% FDR 阈值，置换分组 53 个候选有 0 个达到。保存统计逐项复现，API 调用 0。这个结果验证了作者公开样例的统计重放。
- 独立复核会话 `/root/independent_method_review` 用 `gpt-6.3-astra / xhigh` 检查了上游实现，并独立调用本项目回放、检查全库导出与异常输入。方案据此保留整串批次记录、用唯一引文绑定证据，并要求 B 按主体族留出。绑定入口补上了集合类型检查和同一发现内的引文去重校验。
- 在版本 `398ea071`，旧冻结清单对 `prompts/CURRENT_DECISIONS.md` 的长度与散列已落后于该文件。全库正文/评论与 SQLite 原件一致，项目清单检查仍报告这条既存差异。

首个质量对照用相同模型、相同回读条数和按来源族封存的未见串，对比「现有全文/作者/检索排序」与「增加概念聚类、定向子代理」。以新增且经裁决成立的续篇、补证和反例为主指标，同时计漏检、错误主体合并、阶段误判、重复证据以及每项有效增量的成本。将已知的用词、主体、时点和退选例用于回归。若加聚类没有提高有效增量，或导致关键误归因增加，保留聚类作浏览入口，跨篇检索继续从全库召回。实质增量应能修订一条可行动判断，或给 B 增加一个定义明确且能回原文复测的观察。
