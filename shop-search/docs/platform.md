# Shop Search 接入方式

## 本地模型客户端

用 `shop-search serve --host 127.0.0.1 --port 8787` 启动本地工具服务。用 `shop-search-agent` 调用支持函数工具的模型 API。客户端把模型提交的查询与读取请求发给本地 Shop Search。外部模型可以从同一个运行 ID 继续，搜索与网页读取经过 Shop Search 的供应商。模型接口配置和恢复示例见[模型客户端](model-client.md)。

## 本地 MCP

```sh
python -m pip install '.[mcp]'
shop-search-mcp --state-dir /absolute/path/to/runs
```

配置宿主从本地虚拟环境启动该命令，并传入部署使用的搜索环境变量。接入示例见[外部接入](external-api.md)。

| 工具 | 用途 |
| --- | --- |
| `get_research_workflow` | 读取随包的完整调查流程 |
| `get_research_schema` | 查询 request、entry 和 report 的 JSON Schema |
| `get_search_status` | 查看本进程配置的搜索路由 |
| `research_product` | 以用户原话创建运行 |
| `get_research_report` | 读取指定运行的查询、来源和已有证据 |
| `resume_research` | 提交查询，或保存 AI 对证据的判断与新结论 |
| `read_research_source` | 读取公开 URL，在同一运行中保存原文和读取状态 |

完整 MCP 工具集通过本地 stdio 使用。旧 transport `shop-search-mcp --transport streamable-http` 保留配置、结构和建档能力。需要通过 HTTP 完成续接、读取和证据提交时，使用下面的 JSON 接口。

## HTTP JSON

通过 `shop-search serve` 运行版本化的 JSON API。支持从 `/v1/workflow` 获取流程，用 `/v1/runs` 创建运行，再按同一个运行 ID 提交查询、读取原文和追加结论。调用字段和最小客户端见[外部接入](external-api.md)。

模型的工具宿主和 Shop Search 在同一台机器时可用回环地址。管理员向另一台可信主机提供接口时，应使用 HTTPS 反向代理、Bearer 令牌和访问控制，后端保留在回环地址。状态目录供单一操作者使用。

## CLI 和插件包

支持执行命令的 AI 可用 `shop-search doctor`、`search`、`resume`、`read` 和 `report` 走完同一套流程。通过 `SHOP_SEARCH_STATE_DIR` 或 `--state-dir` 指定保存位置。遇到限流，通过回执确认真实尝试和恢复时间，继续用原运行 ID。

发行包提供本地插件开发文件和流程，可由支持本地 MCP 的宿主加载。不同模型供应商是否支持函数工具、客户端是否允许注册 MCP 与安装方式以相应宿主为准。当前验证的接口和产品试跑见[0.3 实跑记录](../evaluation/product-v0.3/README.md)。
