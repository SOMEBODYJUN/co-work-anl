# 第三方组件

核心仅使用 Python 标准库。SearXNG 通过公开 JSON 接口使用，无随包分发的 SearXNG 源码。MCP 服务使用可选依赖 `mcp==1.29.0`。Linux / Python 3.12 的测试依赖版本记录在 `requirements-mcp-linux-py312.lock`。可先用 `python -m pip install -r requirements-mcp-linux-py312.lock`，再正常安装项目。其他平台可按 MCP 包元数据解析传递依赖。

- [Python 标准库和许可](https://docs.python.org/3/license.html)
- [SearXNG API](https://docs.searxng.org/dev/search_api.html)
- [MCP SDK 1.29.0 发行页](https://pypi.org/project/mcp/1.29.0/)
- [setuptools 84.2.1 构建依赖](https://pypi.org/project/setuptools/84.2.1/)

0.1 的虚构回归夹具已从当前发行中移除。本项目不分发开源调研对象的代码或基准数据。实时研究记录保留原始链接与简短摘录，不分发完整第三方网页。
