# MCP、Codex 与 ChatGPT Work

Shop Search 使用 MCP 官方 Python SDK 1.29.0。这是仍提供关键修复和安全补丁的 v1 维护线，本项目采用其 `FastMCP` 接口和 `stdio`、Streamable HTTP 传输。[PyPI 发行信息](https://pypi.org/project/mcp/1.29.0/)

| 工具 | 参数 | 可用传输 |
| --- | --- | --- |
| `get_research_schema` | 无，返回采购任务 JSON Schema | `stdio`、Streamable HTTP |
| `research_product` | `request` 是完整的采购任务 JSON 对象 | `stdio`、Streamable HTTP |
| `get_research_report` | `run_id` 是报告返回的 32 位运行 ID | `stdio` |
| `resume_research` | `run_id`，可传 `extra_queries`、`added_candidates`、`added_evidence` | `stdio` |

工具通过 MCP `structuredContent` 返回 JSON。操作者通过 `SHOP_SEARCH_STATE_DIR` 配置存储目录，通过 `SHOP_SEARCH_SEARXNG_URL` 配置搜索 Provider。HTTP 提供查询输入格式和发起新调查的工具。回看或继续已有调查使用同一操作者的 CLI 或本地 MCP。

## Codex 本地接入

在 `shop-search/` 下安装可选的 MCP 依赖并配置本地进程。下面的命令适用于 Linux 和 macOS 的常见 shell。配置后在新的 Codex 会话中用 `/mcp` 检查服务器。桌面也可以在 MCP 设置中添加同一个绝对路径命令。[OpenAI MCP 配置](https://learn.chatgpt.com/docs/extend/mcp?surface=cli)

```sh
python3 -m venv .venv
.venv/bin/python -m pip install '.[mcp]'
codex mcp add shop-search -- "$PWD/.venv/bin/shop-search-mcp" --state-dir "$PWD/.shop-search"
codex mcp get shop-search
```

启用在线检索时，将 `SHOP_SEARCH_SEARXNG_URL` 加入该 MCP 进程的环境。Codex 可以在 `[mcp_servers.shop-search]` 下用 `env_vars = ["SHOP_SEARCH_SEARXNG_URL"]` 转发已设置的变量。[OpenAI MCP 配置](https://learn.chatgpt.com/docs/extend/mcp?surface=cli)

先用以下任务检查工具连接。离线运行应返回调查报告，任何缺少证据的条件应保持未验证。

```json
{
  "request": {
    "need": "轻便手动螺丝刀",
    "category": "螺丝刀",
    "market": "cn",
    "depth": "quick",
    "budget": {"max_queries": 0},
    "requirements": []
  }
}
```

## 安装本地插件

`plugins/shop-search/` 是 Agent Plugins 目录，包含 `plugin.json`、`mcp.json` 和购物调查 Skill。安装 MCP 依赖后，确保启动 Codex 的进程能从 `PATH` 找到 `shop-search-mcp`。插件把报告保存到宿主分配的 `${PLUGIN_DATA}/runs`。直接配置 MCP 可以选择与 CLI 共享状态目录。[OpenAI 插件打包指南](https://developers.openai.com/plugins/build/plugins) · [Agent Plugins 规范](https://agent-plugins.org/specification)

```sh
export PATH="$PWD/.venv/bin:$PATH"
codex plugin marketplace add "$PWD"
codex plugin add shop-search@shop-search-local
```

从 `plugins/shop-search/` 打包时，把 `plugin.json`、`mcp.json`、`skills/` 放在 ZIP 根目录。该开发包需要预装 Python 工具，面向本地开发和测试。公开提交 Desktop only 插件另有资格及打包要求。[OpenAI 桌面插件提交指南](https://developers.openai.com/plugins/deploy/desktop-only)

## ChatGPT Work 接入

在开发环境试跑 HTTP 服务。该服务绑定 `127.0.0.1`，使用官方 SDK 的 `/mcp` 端点，供本地单操作者验证。

```sh
.venv/bin/shop-search-mcp --transport streamable-http --port 8000 --state-dir "$PWD/.shop-search"
```

如需从 Work 云端调用，先在单独的服务环境配置 HTTPS、客户端认证、调用配额及隔离的状态目录，再将已认证请求转发给 MCP 进程。使用受信任的单操作者部署。共享服务还需要按用户隔离状态和调用额度。将真正可从 Work 访问的 MCP URL 和认证参数填入 Plugins 的 **Add custom MCP server**，注册后在新会话检查工具列表，调用一次离线任务并验收引用和未验证状态。工作区可能要求管理员开启自定义 MCP 权限。[OpenAI 插件打包指南](https://developers.openai.com/plugins/build/plugins) · [ChatGPT 工作区插件权限](https://learn.chatgpt.com/docs/enterprise/apps-and-connectors)

本项目已验证 SDK 客户端能通过 `stdio` 和本机 Streamable HTTP 调用研究工具。在 Linux 的 Python 3.12 环境，把项目安装到使用本机已安装 MCP SDK 的虚拟环境后，`shop-search-mcp` 可正常载入打包后的 JSON Schema 并返回调查报告。Codex CLI 能解析入口配置，归档解包后插件目录可通过 marketplace 路径解析。Work 云端验收还有待部署和注册真实 MCP 服务。桌面插件安装和 Codex 会话内调用有待在相应客户端验证。[ChatGPT 与 Codex 插件支持范围](https://learn.chatgpt.com/docs/plugins)
