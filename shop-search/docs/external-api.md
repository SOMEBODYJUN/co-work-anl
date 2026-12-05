# 让外部模型调用 Shop Search

不论模型在哪里运行，工具调用由能够访问 Shop Search 的宿主执行。可以在同一台机器上运行模型客户端和 Shop Search HTTP 服务。宿主调用外部模型 API 时，模型只收到工具描述、调用结果和任务上下文。网络查询与原文抓取从 Shop Search 所在环境发出。

## 使用独立模型客户端

如使用本项目的模型胶水，先完成 [部署](deployment.md)，再按照 [模型客户端文档](model-client.md) 选择模型并运行 `shop-search-agent`。工具调用由客户端接收并转发至本机 Shop Search。API 密钥交给各自的进程环境或密钥管理工具。

## 使用 MCP stdio

将下面结构配置到支持本地 MCP stdio 的宿主。`command` 指向虚拟环境中的可执行文件，环境值由每个宿主传入。

```json
{
  "mcpServers": {
    "shop-search": {
      "command": "/path/to/.venv/bin/shop-search-mcp",
      "args": ["--state-dir", "/path/to/private/shop-search-state"],
      "env": {
        "SHOP_SEARCH_PROVIDER": "auto",
        "SHOP_SEARCH_SEARXNG_URL": "http://127.0.0.1:8080"
      }
    }
  }
}
```

让模型先调用 `get_research_workflow` 和 `get_search_status`。按流程建档、持续搜索和读取，在同一运行写入证据与结论。宿主自行加载和执行 stdio MCP，需要联网的搜索由本地 Shop Search 发出。

## 使用 HTTP JSON

运行 `shop-search serve --host 127.0.0.1 --port 8787`。在需要鉴权时从环境配置 `SHOP_SEARCH_API_TOKEN`，调用端使用 `Authorization: Bearer <token>`。此服务面向受信的单个操作者。如果模型的工具宿主在另一台机器，由管理员部署 HTTPS 反向代理并强制启用此令牌，同时按部署环境加上访问权限和请求限额。将原始监听端口留在回环接口。反向代理应向后端发送本机 `Host`，例如 `127.0.0.1:8787`，并转发 `Authorization`。该接口供宿主服务直接调用。

| HTTP 接口 | 用法 |
| --- | --- |
| `GET /v1/workflow` | 获取模型必须执行的组织和复核流程 |
| `GET /v1/search/status` | 查看实际配置的搜索供应商 |
| `GET /v1/schemas/request`、`.../entry`、`.../report` | 获取请求、证据条目和报告的结构 |
| `POST /v1/runs` | 传 `{"request":{"need":"用户原话","market":"cn","depth":"standard"}}` 建档 |
| `GET /v1/runs/{id}` | 读取当前记录、查询回执和待办 |
| `POST /v1/runs/{id}/resume` | 传 `queries`、`entries` 或 `extra_queries` 推进同一运行 |
| `POST /v1/runs/{id}/read` | 传 `{"url":"https://..."}`，读取公开原文并记录来源 |

宿主可以把这些操作注册为模型的函数工具。先向模型提供 `/v1/workflow`，保存创建时返回的 `run_id`，将它作为后续工具调用的作用域。查询可以是字符串，也可传 `{"query":"搜索词","axis":"发现候选","purpose":"确认准确型号"}`。读取后使用返回的来源标识写入证据引用。通过 `resume` 回收未完成调研并追加模型自己的判断。收到 `batch_limit` 且还有 `pending_queries` 时，向同一个 `resume` 接口发送 `{}` 续查。遇到预算上限或供应商冷却时按回执保留待办。保存失败后先读取同一个运行再决定是否重试写操作。

[Python 标准库客户端](../deployment/http_client.py) 可以直接运行，也可以导入 `ShopSearchClient` 复用。不使用模型时，该脚本适合联调建档、搜索和读取。
