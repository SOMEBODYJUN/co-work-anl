# 启动独立搜索服务

在 Linux 或 macOS 准备 Python 3.11 以上版本和 Git。以下命令在发行包解压目录执行。服务器可与 AI 客户端同机运行，所用模型本身可以在外部服务上。

## 安装与启动

创建项目虚拟环境，然后安装发行包内的 wheel。

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install ./shop_search-*.whl
```

源码目录可执行 `python -m pip install .`。如果要使用 stdio MCP，需安装当前 wheel 声明的 MCP 依赖。可以从源码执行 `python -m pip install '.[mcp]'`。

另开终端启动自托管 SearXNG。首次安装需要访问 GitHub 和配置的 Python 包仓库，自动下载固定提交 `44427d4a87d6d3d78170cc57b713df1766f08cba` 以及该提交声明的依赖。安装使用独立虚拟环境。

```sh
python deployment/searxng.py serve --install
```

如果希望配置一组引擎各自不同的本地备用路由，启动时加上 `--backup-port 8081`。默认主路由配置 Yahoo、360 搜索，备用路由配置百度和 Yandex。固定版本的搜狗适配器在 2026-12-21 实跑中抛出 `SXNG_Response.next_request` 属性错误，因此不再默认启用；显式选择前需另行验证。按部署地区实际可用性用 `--engines` 和 `--backup-engines` 替换名单。两个服务都只监听本机回环，停止前台进程也会停止相应服务。预先拥有已配置的 SearXNG 实例时，可以直接使用其地址。实例须开启 `/search` 的 JSON 格式。默认设置参考 [SearXNG 安装文档](https://docs.searxng.org/admin/installation-searxng.html) 和 [Search API](https://docs.searxng.org/dev/search_api.html)。

部署网络要求通过指定出口时，设置 `SHOP_SEARCH_SEARXNG_PROXY` 为允许使用的单个代理，`SHOP_SEARCH_SEARXNG_CA_FILE` 为平台 CA 证书路径。启动器在每个实例的私有目录中写入设置。换机器时可通过 `--data-dir` 选择数据位置，保持目录仅由该用户访问。

某些执行平台给每次命令独立的网络命名空间；这时另一次命令中的 `127.0.0.1` 无法连接前一命令启动的服务。让服务与客户端处于同一命名空间，例如在同一次任务进程中启动服务、等待就绪、执行客户端并关闭子进程。不能用修改研究记录、把连接错误算作有效覆盖来替代连接验证。

在 Shop Search 所在的虚拟环境中选择自动路由并设置地址。启用了 8081 备用路由时再配置相应环境变量。

```sh
export SHOP_SEARCH_PROVIDER=auto
export SHOP_SEARCH_SEARXNG_URL=http://127.0.0.1:8080
# export SHOP_SEARCH_SEARXNG_SECONDARY_URL=http://127.0.0.1:8081
shop-search doctor
shop-search serve --host 127.0.0.1 --port 8787
```

`SHOP_SEARCH_ROUTE` 可显式排序，默认按 `searxng,searxng_secondary,tavily` 使用已配置的路由。两个地址指向同一个实例时只使用一次。拥有授权 Tavily 密钥时可由进程环境提供 `TAVILY_API_KEY`。选择 `auto` 会在主路由无法回答时按配置发送查询到后续服务，这些服务各自有可用性、费用和数据处理条款。请根据许可和隐私要求配置路由。付费账户应先在供应商设置配额上限。另见 [Tavily Search 文档](https://docs.tavily.com/documentation/api-reference/endpoint/search)。

## 验证工具链

启动另一个终端运行以下示例。一次搜索可能需要几秒，返回记录可用来区分空结果、可用线索和上游暂时不可用。后续由调用方 AI 打开原文、寻找反证并记录判断。

```sh
python deployment/http_client.py '找清洁杯子的泡腾片，质量优先' \
  --query '杯具 茶垢 清洁泡腾片 京东 规格' \
  --query '饮具 洗涤剂 B类 GB 14930.1 site:samr.gov.cn'
```

限流时读取请求回执。可用的其他路由继续查，暂不可用的查询保留记录和恢复条件。上游全部停用、返回低相关结果或存在地区访问限制时，可等待已记录的冷却时间，补充一个已授权的服务，或者使用已知公开商品链接继续核验。对出现验证码或登录要求的商品页记录访问状态，并用可获取的卖家 SKU、厂商资料、监管原文等核实。国内商品库存、发货及到手价仍需合法可访问的商品或结算数据。

- [HTTP / MCP 接入](external-api.md)
- [独立模型配置与运行](model-client.md)
