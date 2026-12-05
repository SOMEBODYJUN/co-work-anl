# 用自己选的模型跑采购调查

先启动 Shop Search HTTP 服务，并按[部署说明](deployment.md)配好一个可查询的搜索源。模型通过 Shop Search 的工具搜索、读网页和保存调查。模型 API 收到的是任务与工具结果，搜索请求由 Shop Search 发给你配置的搜索服务。

```sh
shop-search-agent status
```

该命令检查 Shop Search 的搜索配置，不调用模型。指定的模型需支持 Chat Completions 自定义函数调用。以下以 DeepSeek 的官方接口为例。先在当前进程环境设置你自己的 `DEEPSEEK_API_KEY`。

```sh
export SHOP_SEARCH_MODEL_BASE_URL=https://api.deepseek.com
export SHOP_SEARCH_MODEL=deepseek-flash

shop-search-agent start '我想买质量好的杯子清洁泡腾片' --market cn --depth standard
```

服务默认地址是 `http://127.0.0.1:8787`，可用 `--shop-url` 或 `SHOP_SEARCH_API_URL` 覆盖。启用服务令牌时，把相同的 `SHOP_SEARCH_API_TOKEN` 传给客户端。另一台机器接入 Shop Search 时，使用 HTTPS 反向代理并设置服务令牌。

使用其他 Chat Completions 兼容服务时，按其文档填写 `SHOP_SEARCH_MODEL_BASE_URL` 和 `SHOP_SEARCH_MODEL`，通过 `SHOP_SEARCH_MODEL_API_KEY` 传密钥。客户端会在基础 URL 后加 `/chat/completions`，服务需要 `/v1` 前缀时把它写在基础 URL 中。模型 URL 支持 HTTPS 或本机回环。在 DeepSeek 官方地址，客户端按其函数调用文档用非思考模式，并在没有单独配置模型密钥时读取 `DEEPSEEK_API_KEY`。[DeepSeek 函数调用文档](https://api-docs.deepseek.com/guides/tool_calls/)

## 恢复和核对

任务启动时会显示保存的运行编号。中止或遇到模型 API 错误时，可换模型继续同一个任务。

```sh
shop-search-agent resume RUN_ID
shop-search-agent report RUN_ID
```

开始和续接会消耗你配置的模型 API 用量。可把 `--max-steps`、`--max-tool-calls` 和 `--timeout` 放在子命令前，分别限制模型请求次数、工具调用次数和单次 HTTP 超时。开始新任务时，可在 `start` 后附 `--max-queries`、`--max-http-requests` 和 `--max-reads`，限制搜索查询数量、搜索供应商的请求数量和网页读取次数。达到客户端预算时，已保存的内容仍可用 `resume` 接续。 `report` 直接从 Shop Search 读取原记录。

结果中的 `decision` 是调查模型通过工具保存的当前判断。 `driver_status=awaiting_model_assessment` 表示模型结束时还没有当前判断。核对 `report` 中的查询、证据链接、来源读取状态和采购条件。

自动测试使用本机 HTTP 测试服务，检验模型函数调用如何走到 Shop Search 工具、如何保存结论，以及模型 API 失败后如何取回运行编号。官方 DeepSeek 账户的模型调用需要用户凭据。
