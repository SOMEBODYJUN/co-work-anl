> 历史记录：以下是 0.1 阶段的技术调查，不是 0.2 的当前选型或实时效果成绩。0.2 已改为宿主 AI 驱动的研究流程，可选 Python 只记录与执行显式搜索。

# Shop Search 开源技术调查

首版采购引擎使用 Python 标准库执行采购约束、证据审计和决策，通过 REST 接入 SearXNG 做在线候选发现，并以固定数据验证无密钥工作流。通用研究 Agent 可以在引擎外收集资料和整理结构化证据。采购流程保留商品型号与版本、证据出处与归属、硬约束状态，以及证据不足时的弃权结果。

## 工作流与检索组件

下表的源码及许可证按链接中的提交核查。表内关于中文表现的定量结论来自后文的组件实验。

| 项目 | 核查内容 | 选型与成本 |
| --- | --- | --- |
| [GPT Researcher](https://github.com/assafelovic/gpt-researcher/tree/38bfe6814ef48dd9b8787b5f851a3c18236848ef) | `actions/retriever.py` 支持替换检索器，`skills/researcher.py` 并行检索子问题，`skills/deep_research.py` 递归拓展研究。仓库根 [LICENSE](https://github.com/assafelovic/gpt-researcher/blob/38bfe6814ef48dd9b8787b5f851a3c18236848ef/LICENSE) 为 Apache-2.0，[包元数据](https://github.com/assafelovic/gpt-researcher/blob/38bfe6814ef48dd9b8787b5f851a3c18236848ef/pyproject.toml) 标 MIT。 | 作为通用研究对照。运行需要 Python 3.12 和模型、检索配置，本次下载及静态审查。中文覆盖取决于检索器。评估再分发前应向上游核实许可差异。 |
| [Jina Node DeepResearch](https://github.com/jina-ai/node-DeepResearch/tree/5ece300e77c84c871f4f46a5ab13414ab53aae9f) | Apache-2.0。`src/agent.ts` 依 token 用量循环搜索、阅读和评估，`src/tools` 有 query 改写、重排及多个搜索接口。 | 参考按预算循环与补查，Node 运行时与外部模型、检索服务会增加部署和调用成本。获取源码并审查循环，中文电商召回及供应商费用未实测。 |
| [Local Deep Research](https://github.com/LearningCircuit/local-deep-research/tree/2005548fcedbda78124d618ea848b4f4d18bc89c) | MIT。`langgraph_agent_strategy.py` 把多路检索器暴露给模型，`search_engine_searxng.py` 支持 HTML 和 JSON 结果，默认英文参数，依赖 LangChain 抽象。 | SearXNG 本身已提供稳定的 API 合同，采用该服务作为独立组件。Local Deep Research 留作带本地模型的通用研究候选，完成源码审查，未运行模型。 |
| [LangChain Open Deep Research](https://github.com/langchain-ai/open_deep_research/tree/1b7d2e80db9faa586165c60e09096dbbfd483a64) | MIT。`deep_researcher.py` 用 LangGraph 明确表达澄清、研究简报、主管并发调度、证据压缩和报告。官方仓库显示 2026 年 8 月归档。 | 参考状态边界。完整引入会增加模型、检索、工具和 Python 依赖，维护依赖归档源码，未执行。 |
| [Aria](https://github.com/caprion/agentic-shopping/tree/af0328980e67c7c52c0c4dfda2a7b74fc159686b) | Apache-2.0。`demo/app/retrieval.py` 以 SQL、FTS5、向量与图扩展做 RRF 融合，可选 cross-encoder。`guardrails.py` 对照本地目录核查价格、库存和引文。目录以印度卢比记账，解析器偏英语和 Hinglish。 | 实际运行检索契约与小型中英测试。现有词法切分和回退排序无法直接承担中文发现，向量与重排需另装模型。购物车和模拟订单不属于首版采购研究流程。 |
| [避雷选品团](https://github.com/zhashushu/bilei-team-skill/tree/02a83278dcb60e3766b5a6771fea7261d07ce9b4) | MIT。中文指南覆盖规格口径、厂商审计、认证和召回、分场景比价。`scripts/premium_decision.py` 用标准库做 TCO、等额年成本及临界故障率。 | 实测 TCO 自测通过。作为品类调查和敏感性分析参考。落地时需要有来源的维修成本、故障率和持有期限，采购门槛在效用评分之前评估。未运行更新或价格脚本。 |
| [Firecrawl](https://github.com/firecrawl/firecrawl/tree/dcff96984f9784971f61b99c3e39064e890ed80a) | 根许可证为 AGPL-3.0。官方 [Scrape API](https://docs.firecrawl.dev/api-reference/endpoint/scrape) 支持抽取 Markdown 和页面元数据，API 路由源码与 OpenAPI 文件公开。 | 后续可作独立网页读取服务。托管使用 API key 和积分，自托管增加服务与浏览器部署。中文页面可读性和电商权限未实测。首版没有打包其源码。 |

## 中文市场数据

| 数据路径 | 适用范围 | 当前验证 |
| --- | --- | --- |
| [SearXNG Search API](https://docs.searxng.org/dev/search_api.html) | 官方 `/search` 接收 `q`、`language` 和 `format=json`。建议以启用 JSON 的授权实例运行，用中文和目标域名查询补足覆盖。实例需要承担部署和上游查询成本，索引范围取决于启用的引擎。 | 核对官方 HTTP 参数及返回 403 的格式限制。公共实例常禁用 JSON，实际部署应单独测量可用率及召回。SearXNG 项目按 [AGPL-3.0-or-later](https://github.com/searxng/searxng/tree/44427d4a87d6d3d78170cc57b713df1766f08cba) 发布，首版通过 REST 调用独立服务。 |
| [Brave Search](https://api-dashboard.search.brave.com/api-reference/web/search/get) 与 [Tavily](https://docs.tavily.com/documentation/api-reference/endpoint/search) | 都提供语言或地区控制与域名定向。Brave Search [标价](https://brave.com/search/api/)为每千次 5 美元，Tavily [按积分计费](https://docs.tavily.com/documentation/api-credits)，基础搜索和高级搜索的消耗不同。 | 已核对公开接口和计价，未使用收费资源。使用同一组中文问题测量商品详情的可点击率、SKU 匹配率、重复转载比例和单位有效证据成本后再接入。 |
| [淘宝开放平台](https://developer.alibaba.com/docs/api.htm?apiId=24625&source=search)、京东等平台 | 商品详情需要针对具体 API 核对授权。淘宝单商品卖家详情接口标注需授权，调用需要应用凭证和签名。实际购买渠道、发货地、到手价、规格与库存应来源于获授权的商品数据或用户提供的购买页面。 | 未接入平台账号或直接商品接口。搜索标题和摘要可用于发现，缺失的当前库存与地区价格保留为未知。 |
| [国家市场监督管理总局缺陷产品召回技术中心](https://www.samrdprc.org.cn/) | 主管机构通报可以核实召回适用的型号、批次、日期和处理措施，再与候选的销售版本比对。 | 可纳入反向查询。召回检索范围及证据缺口应随结果保留。 |

如需引入本地检索，先在相同索引和候选集上比较中文分词 BM25、字符子串或 n-gram。目录规模增大后再评估双语向量和 RRF，分别测量召回、重排收益和耗时。采购约束和证据等级应保持可直接检查，便于定位检索与决策各自的错误。

## 公开基准

| 基准 | 用于评估 | 许可与本次验证 |
| --- | --- | --- |
| [ShoppingComp](https://arxiv.org/abs/2511.22978) | 开放市场中多约束商品发现、报告与安全陷阱，提供中英双语。可用于检验准确找到具体型号、证据不足时弃权。场景会受市场变化影响。 | [数据卡](https://huggingface.co/datasets/huaixiao/ShoppingComp/tree/201dd305bba00801df730934e833e6fa546876cc)标 MIT。直接下载并逐行解析固定修订的两份中文 JSONL，商品任务 97 条，安全陷阱 48 条。仓库自带的预览转换存在跨文件 schema 冲突，分文件读取可复现。本次未运行模型判分。 |
| [SafeGEO](https://github.com/QianfengWen/SafeGEO/tree/7356da2deee31d024656eac25af42a9bb798cce2) | 在候选与来源选择固定时，比较正常与商家改写资料的推荐。论文覆盖 600 个情境和 22 种改写，适合配对检验评分时恶意素材能否改变结论。 | 代码 Apache-2.0，数据 CC BY 4.0。检查了公开源码与标注结构，验证了服务配置辅助函数。作者的全量评测依赖 PyArrow 及配置好的模型端点，未复跑。评估生成阶段的抗操纵时记录其固定检索前提。[论文](https://arxiv.org/abs/2606.28356) |
| [EComAgentBench](https://github.com/Morizeyao/EComAgentBench_/tree/6bf0aeff339c64e6dfba1dcdce35daf1ba3e9953) | 662 个以 Amazon Reviews 2023 为背景的多轮任务，要求主动获取分散于首问、用户资料和追问的约束。源码的 `ProductDB` 可用于 SQLite/BM25 组件对照。 | 代码 MIT。商品和评价语料按数据方说明另行下载及供研究使用。已运行 `ProductDB.search` 的小型测试，未复现需要语料索引与模型判分的完整基准。其提交答案选项适合评估选中指定商品，采购弃权另行计量。[数据声明](https://github.com/Morizeyao/EComAgentBench_/blob/6bf0aeff339c64e6dfba1dcdce35daf1ba3e9953/DATA.md) |
| [WebShop](https://github.com/princeton-nlp/WebShop/tree/64fa2a5c15c7daa698b9ac93f5bb5437b634c9bd) | 模拟商品浏览、配置和购买，原论文包含约 118 万商品和 12,087 条指令。适合分解搜索和导航基线。 | 代码 MIT。读过环境入口和 `goal.get_reward`，安装脚本包含独立商品数据下载、Java、FAISS、Pyserini 和英语 spaCy 模型。未运行原安装脚本或复现实验，目录数据不随首版打包。[论文](https://arxiv.org/abs/2207.01206) |
| [DeepResearchGym](https://arxiv.org/abs/2505.19253) | 用可复现的索引、固定输入及相同判分条件比较通用研究 Agent，用来设计 GPT Researcher 与单轮搜索的公平对照。 | 核查论文做法。原始 ClueWeb22 与 FineWeb 检索任务和标注针对通用研究，中文商品适配与真实现货需要自建验证集。 |

## 已执行实验

公开代码仓库通过匿名浅克隆落到临时目录。运行前阅读所选脚本和导入路径，隔离环境变量，未启动外部模型、交易、批量抓取或第三方安装脚本。核心项目没有引入这些仓库代码或数据。

- Aria 原作者 `demo/tests/test_retrieval_contract.py` 输出 19 个接口存在且 0 项缺失，空目录检索返回 0 个结果。测试用桩禁用向量搜索和 cross-encoder。原脚本缺失依赖仍可能退出 0，因此以逐项输出核实通过。
- 避雷选品团 `python scripts/premium_decision.py selftest` 输出 `SELFTEST PASS`。SafeGEO `src/safegeo/serving.py` 的四项本地断言通过，覆盖 localhost provider 识别、vLLM 默认配置、OpenAI JSON 模式和响应格式参数。
- 从 ShoppingComp 修订 `201dd305bba00801df730934e833e6fa546876cc` 下载 `ShoppingComp_97_20260127.zh.jsonl` 和 `ShoppingComp_traps_48_20260127.zh.jsonl`，用 Python `json.loads` 逐行读取。SHA-256 分别为 `8786f01051d8dd63edcdf2d105985b5198e570f3fc39fdc2af76909301a23e96` 和 `85b97fd9afff92585115eddec876b1de5e76e35fa4f673d61f1d61e583eebca8`。

在同一固定目录中对照 Aria 离线检索、EComAgentBench 的 `ProductDB.search` 与 SQLite `LIKE`。使用 SQLite 3.53.1，按下表顺序写入数据。Aria 使用原项目 `db.init_schema` 和 `db.rebuild_fts`，禁用向量与 cross-encoder。EComAgentBench 使用与原目录一致的 `fts5(title,content='products')`，写入后执行 `rebuild`。每路返回至多五个候选。

| ID | 标题 | 价格字段 | 热度字段 |
| --- | --- | ---: | ---: |
| p1 | 机械键盘红轴 | 259 | 10 |
| p2 | 机械键盘青轴 | 659 | 20 |
| p3 | 键盘腕托 | 39 | 100 |
| p4 | mechanical keyboard red switch | 259 | 10 |
| p5 | mechanical keyboard blue switch | 659 | 20 |

| 查询 | Aria 离线结果 | EComAgentBench BM25 | SQLite 标题子串 |
| --- | --- | --- | --- |
| 机械键盘 | p3、p2、p5、p1、p4 | 无结果 | p1、p2 |
| mechanical keyboard | p4、p5 | p4、p5 | p4、p5 |

Aria 对 `300元以内的机械键盘` 未提取价格上限，对 `mechanical keyboard under $300` 提取了 300。源码中的词法路径只保留 ASCII 字母数字，中文无命中时允许 SQL 候选补齐并引入热度。EComAgentBench 依赖空白切分及默认 FTS5，默认分词下未匹配连续汉字词的子串。这是两个真实实现的组件反例，样本量为五条，支持首版将中文线上发现交给可替换 Provider 并明确验证商品约束。扩大中文、型号混排及同义词样本后再决定本地检索器。

## 完整对照的复现条件

固定公开数据实验应锁定数据修订、样本划分、模型版本、Provider、预算和盲评口径。对比单轮搜索、GPT Researcher 和本项目时，共用搜索结果或可回放索引，分别记录精确 SKU 召回、硬约束满足、证据引用与独立性、负面线索、应弃权案例的错误推荐率和调用成本。实时实验另记查询和观察日期，比较国内平台可购买性与价格核实率。

本报告已完成源码核查、公开中文数据下载、离线组件测试及小样本检索对照。GPT Researcher 同预算完整运行、公开基准模型判分、经过授权的国内电商实测和现场部署仍需配置相应的模型端点、数据访问权限及可复现检索环境。
