# Shop Search

Shop Search（Consumer Research Engine）把购物需求、商品版本、证据来源和推荐理由保存在同一份可审查的记录里。可独立安装，也可供 Agent 通过 CLI 或 MCP 调用。默认市场是中国，默认使用本地证据。

## 开始使用

在本目录用 Python 3.11 或更新版本安装。

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install .
shop-search doctor
shop-search search '国内发货的无氯饮水杯清洁泡腾片' --offline
shop-search search --offline --request src/shop_search/data/fixtures/bottle-biofilm.json --format markdown
shop-search eval --suite regression
```

第一条调查从自然语言建立发现任务和待澄清项。要评估商品，由研究人员或外部 Agent 将可测的硬性约束、候选型号和实际证据填入结构化请求。样例里的品牌、商品、报告和链接均为虚构。CLI 可用 `shop-search schema request` 和 `shop-search schema report` 查看接口。

## 接入商品发现

配置自己有权使用、已开启 JSON 搜索格式的 SearXNG 实例，然后运行以下命令。

```sh
export SHOP_SEARCH_SEARXNG_URL=https://your-search.example.com
shop-search search '能放进行李舱的国内折叠收纳箱' --depth standard
```

中国市场查询使用简体中文搜索区域。搜索任务覆盖行业标准、销售渠道、独立横评、品牌目录、长期反馈和专业替代品。有型号时补充反向调查，为缺少硬约束证据的型号安排核验查询。搜索结果可以追溯至查询，但当前版本需要研究人员或外部 Agent 读原文、填写精确型号、出处、利益关系和核验值。价格、发货、库存和功效按各自的证据审核。

```sh
shop-search resume RUN_ID --add-candidates candidates.json --add-evidence evidence.json --extra-queries 8
shop-search report RUN_ID
shop-search audit RUN_ID
```

`--update-request` 支持补充结构化要求。请求里的 `constraints` 表示仍需转成可核验条件的自然语言约束。运行记录写入 `.shop-search/`，可用全局参数 `--state-dir` 修改。预算按逻辑查询计数，`max_seconds` 在开始下一条查询前检查。在途 HTTP 请求和有限重试有各自的超时。CLI 退出码 0 表示成功生成报告（包括暂缓推荐），2 表示输入、文件或使用错误，1 表示回归未通过。

## 证据和决策

- `offer` 可用明确绑定型号或 SKU 的渠道证据。报价以观测日期为准，显式过期报价不参与判断。同一候选的价格和渠道必须由调查者核对到同一 SKU 和销售条件。
- `specification` 可用型号对应的官方规格。`performance` 和标为 `independent` 的要求必须有符合规则的独立证据。企业范围的负面信息作为背景保留，具体型号的风险冲突会阻止确认推荐。
- 硬性要求优先，随后用可核验的偏好做 Pareto 比较。偏好不足或标准风险商品缺少具体型号反查时，可以输出有条件选项。高风险商品缺少型号专项审查时保留待核实状态。
- 出处和利益关系是调查者提供的字段。请从原始材料核对。报告保留旧证据和冲突，重复转载不会增加独立支持数。

在有能力访问现场数据的环境中，外部 Agent 可以补充公开电商可买性、独立测试和监管原件。此版本无登录态电商、实时评论采集、自动网页证据提取或指定 LLM；现场还未配置真实搜索实例。固定数据结果用于回归验证。

## 开发和集成

```sh
PYTHONPATH=src python -m unittest discover -s tests -v
```

安装 `pyproject.toml` 固定的构建依赖后，运行 `python scripts/build_release.py dist` 从当前 Git 提交生成源码包、插件开发包和核心 wheel。

- [架构说明](docs/architecture.md)
- [开源调研与实测](docs/open-source-review.md)
- [回归评测](docs/evaluation.md)
- [MCP、Codex 和 ChatGPT Work](docs/platform.md)
