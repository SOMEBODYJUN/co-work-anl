# 安装 Shop Search

1. 在 Linux 或 macOS 上准备 Python 3.11 以上版本和 Git。用虚拟环境安装同目录下的 Shop Search wheel。
2. 如果没有自己的搜索服务，运行 `python deployment/searxng.py serve --install`。保留该终端。首次启动从官方仓库和软件包仓库下载依赖。
3. 在运行 Shop Search 的终端将 `SHOP_SEARCH_SEARXNG_URL` 设为 `http://127.0.0.1:8080`，将 `SHOP_SEARCH_PROVIDER` 设为 `auto`。运行 `shop-search doctor` 检查配置。
4. 用 `shop-search serve --host 127.0.0.1 --port 8787` 启动 HTTP 工具服务，再从支持工具调用的模型或宿主使用它。也可安装 MCP 依赖后使用 `shop-search-mcp`。

- [本地启动、备用上游与限流](docs/deployment.md)
- [HTTP 与 MCP 接入方式](docs/external-api.md)
- [独立模型客户端](docs/model-client.md)
