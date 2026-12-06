# 第二轮独立检出复现

在候选提交 `3f71152b2afcc1d2e2aaed6b2d3c3f9990b9c814` 上，六个项目阶段、四个研究问题的原生 DocETL 归约、五份人物案例全部重跑，统一 `verify` 通过。74 个来源单元产生 390 行结果，其中 378 行有可逐字核对的原文跨度。同一证据可以进入多个研究问题，共占 486 个分组输入位置。人物、属性、事件分别为 5、26、34 行。

| 核查 | 结果 |
|---|---|
| 代码独立性 | 父仓用 `git clone --no-local` 独立复制，六个子模块分别从本地固定源码经 `file://` 取 Git 对象。七个对象库均无 alternates。检出固定 SHA 后只保留本次运行需要的完整 integrations 树和根文件。 |
| 运行环境 | Linux x86_64，CPython 3.12.16。144 个发行包逐项符合锁，关闭系统 site-packages，DocETL 的 editable 和实际源码指向本次检出。 |
| 语义输入 | 八阶段实际消费 140 个已答请求，本轮新作答 0 个。交换目录另有 18 个已答的历史请求和 4 个明确被替代的历史待答请求，当前待办为 0。 |
| 网络 | 先安装依赖，再用空词表缓存运行。Python 审计钩子在本体和子 Python 进程拦截并记录地址解析和 socket 连接。分析、verify 和测试均未记录尝试。 |
| 结果一致性 | 比对 29 个文件，26 个原始字节相同，包含六工具结果、综合证据、归约输入和结论、人物属性事件三表及其 CSV。 |
| 原生测试 | 工程 pytest 21 项及 3 个子测试通过。DocETL 的图计划往返和类型检查 29 项通过。LangExtract 的分词及原文定位 158 项和 11 个子测试通过。 |

最初的严格字节检查标出三个差异。人物案例的 `receipt.json` 和总体 `run.json` 都是 JSON 对象键的输出顺序变化，解析后的全部字段相等。AICoE 的 `receipt.json` 记录原生输出哈希，其 manifest 正常记录新的创建时刻，QDPX 压缩包保存新的 ZIP 成员时间。解压后七个成员的名称、次序和内容均相同，逐成员 SHA256 见同目录 JSON。

本轮核对的是同一套历史 Work 答复在新代码副本、独立 Python 环境里的可复算性。它验证了输出文件、证据区间和来源关系，语义提取是否遗漏重要事实另由全文复核与留出组审查。

## 重跑

先用 `python -m integrations.native.bootstrap --venv /path/to/isolated-venv` 安装依赖，在候选检出内使用该解释器。输出目录使用新的空路径。

```bash
python -m integrations.workbench.runner run --run-dir /path/to/replay \
  --answers-from integrations/experiments/pilot-v3/exchange
python -m integrations.workbench.runner verify --run-dir /path/to/replay
python -m pytest -q integrations/tests
```
