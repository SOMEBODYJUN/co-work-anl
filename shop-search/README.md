# Shop Search 0.3

Shop Search 提供独立的采购搜索、网页读取和可续接的研究记录。支持自定义 MCP 或 HTTP 工具的 AI 宿主可以接入。AI 理解需求、设计查询、核对证据并写购买结论。Shop Search 执行查询、管理搜索源和限流、读取公开原文并记录过程。整个调查可以在宿主原生搜索关闭时运行。

## 本地启动

需要 Python 3.11 或更新版本。以下命令使用 Linux 或 macOS 的 shell。解压发行包中的源码 ZIP，进入包含 `pyproject.toml` 的项目目录。安装 Shop Search 后，在第一个终端启动随包提供的 SearXNG 部署脚本。SearXNG 使用公开上游引擎时无需搜索 API 密钥。

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install .
python deployment/searxng.py serve --install
```

在项目目录打开第二个终端，启用搜索路由并检查配置。

```sh
. .venv/bin/activate
export SHOP_SEARCH_PROVIDER=auto
export SHOP_SEARCH_SEARXNG_URL=http://127.0.0.1:8080
shop-search doctor
```

`doctor` 检查本进程的配置。要确认能实际检索，可以运行以下小例子。取第一次的 `run_id` 和第二次结果中的线索 URL，打开一条与题目相关的原文。

```sh
shop-search search '办公室用有线 USB 鼠标，不装电池，100 元以内' --market cn
printf '%s\n' '[{"query":"有线 USB 鼠标 办公 官方 规格 国内 100元","axis":"market","purpose":"发现可查型号和购买渠道"}]' \
  | shop-search resume RUN_ID --queries -
shop-search read RUN_ID '从搜索回执复制的原文 URL'
shop-search report RUN_ID --format markdown
```

有授权的第二台独立 SearXNG 时，设置 `SHOP_SEARCH_SEARXNG_SECONDARY_URL`。有 Tavily 凭据时，将 `TAVILY_API_KEY` 传入服务进程。默认自动路由按主 SearXNG、次 SearXNG、Tavily 的顺序使用已配置的来源。限流时遵照提供商的等待时间，切换到仍可用的授权来源。若暂时无可用路由，保留待执行查询和恢复信息。只配置一个来源也能运行。该来源处于冷却时，从已保存的记录继续调查。部署方式、上游引擎设置和故障排查见[搜索服务部署](docs/deployment.md)。

需要主动对照来源时，查询对象可带 `"provider":"searxng_secondary"`（或当前已配置的 `searxng`、`tavily`）。例如用 `[{"query":"同一待核问题","provider":"searxng_secondary","purpose":"核对另一来源的覆盖"}]` 交给 `resume`。省略时继续自动路由。自动路由在首个非空结果后返回，结果的相关性与充分性由 AI 审查；主动选源不会调用配置外的服务。

网页读取使用 Jina Reader。可以读取公开网页，并记录返回的访问状态与截断情况。可选的 `JINA_API_KEY` 由服务进程读取。地区库存、配送和结算价需要用户所在区域可访问的销售页面或授权接口。

## 接入 AI

先给 AI [随包的研究流程](plugins/shop-search/skills/shop-search/SKILL.md) 和购物需求。AI 自己在同一次运行中完成建档、首轮搜索、读取原文、追查证据缺口和提交推荐。

| 现有环境 | 接法 |
| --- | --- |
| 支持本地 stdio MCP 的 AI 客户端 | 安装 `python -m pip install '.[mcp]'`，配置命令为虚拟环境中的 `shop-search-mcp`，传入与 CLI 相同的搜索环境变量。让客户端先调用 `get_research_workflow` 与 `get_search_status`。 |
| 可以做 HTTP 工具调用的 AI 宿主 | 启动 `shop-search serve --host 127.0.0.1 --port 8787`。用 `GET /v1/workflow` 取流程，`GET /v1/search/status` 看配置，随后调用运行和读取接口。远程访问通过具备 TLS 的代理和 `SHOP_SEARCH_API_TOKEN`，每个服务实例供单一操作者使用。 |
| 只有可调用的模型 API | 先启动 Shop Search HTTP 服务。设置模型厂商的基础 URL、模型 ID、API 密钥，再用 `shop-search-agent start '购物需求'` 运行自带客户端。具体环境变量、恢复方式及兼容范围见[模型客户端](docs/model-client.md)。 |

HTTP 的请求体、返回结构和工具映射见[外部接入](docs/external-api.md)。有自定义逻辑时，可以在一个宿主建档，在另一个宿主用同一服务的运行 ID 续接。插件源码与独立开发包也随发行包提供。

## 调查记录

用 `shop-search workflow` 查看完整流程，用 `shop-search schema request` 和 `shop-search schema entry` 查看入参。运行文件默认保存在 `.shop-search/`，使用 `SHOP_SEARCH_STATE_DIR` 或全局 `--state-dir` 指向固定目录。

一轮调查通常包含 `plan`、搜索回执、原文读取、`candidate`、`evidence` 和 `review`。需要暂停时提交 `checkpoint`。每条 AI 条目带有作者、内容和引用 ID。提交 `assessment` 时写明 `status`（recommended、options、insufficient、no_match）、`summary` 和 `recommended`（候选 ID 列表，可为空）。新增来源或搜索后，AI 按当前证据提交更新。用 `report` 查看报告，用 `audit` 检查 ID 引用和存储结构。购物判断以原文及其适用条件为依据。

`report RUN_ID --format markdown` 显示逐轮复核、查询目的、原文读取状态及对应回执。逐轮说明由调用方 AI 根据实际搜索和阅读写入 `review`。

0.2 的 AI 调查记录可继续读取。0.1 的旧记录可保留为历史材料，由 AI 在新运行中重新核实和判断。部署或迁移前，保留原有状态目录。

## 开发与验收

```sh
PYTHONPATH=src python -m unittest discover -s tests -v
python scripts/build_release.py dist
```

- [0.3 的泡腾片实跑与故障恢复](evaluation/product-v0.3/README.md)
- [0.2 的独立搜索 API 实跑和同预算对照](evaluation/live-2026-12-03/cup-tablets-api-test.md)
- [评测方法和历次验证范围](docs/evaluation.md)
- [设计与记录结构](docs/architecture.md)
- [开源技术调查](docs/open-source-review.md)

本轮研究审查与跨领域试题见[数学本科转向金融研究](evaluation/finance-research-review/README.md)。工程修复、真实搜索回执与研究质量边界分别记录，不能由测试数量推出推荐质量。
