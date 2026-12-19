# College Analysis · A 滚雪球研究系统

面向升学研究的连续知识生产流程。以文章及评论为研究单元，按篇继承知识，经过 Research 和 Review 后形成可回溯的观点、论文和证据。预调查建立初始分类，正式阶段持续滚动并开展专题综合。

## 入口

- `WORKER_A.md`：Worker A 的执行任务。
- `START_WORK.md`：安装、数据库初始化、研究和恢复操作。
- `DESIGN.md`：研究机制、分类用途、知识更新和论文综合。
- `GRAPH.md` / `graph.json`：Main Agent 原生图编排及节点交接。
- `DATA_TOOLS.md`：实际数据库查询、写入和导出接口。
- `knowledge.py` / `schema.sql`：SQLite 数据工具，Python 3.10+ 标准库。
- `packet.py` / `cognition_packet.md`：每轮 Research/Review 的分层认知上下文包。它注入01+02+05+WORK_A_DRAFT核心正文、06现实推断补充、03的101项导航索引路径、04的历史入口和A实际运行资产，不调用模型；03/04大原文及索引按需从文件回读。主机原生 Agent 读取生成的 `packets/<role>/context.md`。
- `prompts/`：完整的七份角色提示词。
- `WORKSPACE.md` / `WORKER_B_PAUSE.md`：项目接续和资产保留。
- `TEST_REPORT.md` / `tests/`：工程验证与运行方法。

`PROMPT_REVIEW.md` 是全套提示词合订本，供独立审阅。Main 在宿主原生子 Agent 工具上执行图；Python 负责资料准备、packet 组装、检索、知识持久化及导出。`semantic_records` 是开放语义的最小保存口，保留暂时不能归入稳定类别的事件、条件、关系和推断。
