# Shop Search 0.3 架构

Shop Search 从同一个运行记录提供查询、网页读取、追加证据和恢复能力。外部 AI 可经本地 CLI、stdio MCP 或受控的 HTTP JSON 接口驱动这套流程。模型客户端调用外部模型 API，向模型提供 Shop Search 工具，并把模型的检索与读取请求转给本地服务。调查可在 AI 宿主的原生联网功能关闭时执行。

| 工作 | 执行者 | 运行中的记录 |
| --- | --- | --- |
| 解释原始需求、划定商品范围、设计查询 | AI | `plan`、带方向和目的的实际查询 |
| 搜索请求、逐源回执、缓存和退避 | Shop Search 与已配置的搜索供应商 | `queries`、`leads`、`pending_queries`、`retry_at` |
| 读取公开原文、保留访问和截断状态 | Shop Search 网页读取器 | `read_events`、带 `source_id` 的 `source` 条目 |
| 确认规格、购买条件、性能和反证 | AI | `candidate`、`evidence`、`review` |
| 推荐、暂缓、修订、停止 | AI | `assessment`、`checkpoint` |
| 检查 JSON、引用和额度，保存后恢复 | Shop Search 服务 | `revision`、`budget_used`、`audit` |

## 查询、读取和恢复

模型提交具体查询，可给每条标注 `axis` 和 `purpose`。运行保留计划中的待执行查询、调用实际成功的来源、各路响应和线索。自动路由仅使用操作者配置的来源。冷却的搜索源遵从提供商的退避时间。当前配置没有可立即执行的搜索源时，回执保留队列和恢复信息，后续在原运行继续。

默认 `auto` 在首个非空结果处停止。AI 可在查询对象里用 `provider` 指定当前启用的一条路由，单独查遗漏的材料。选源复用现有实例、缓存、冷却和预算，保存在待执行队列中。该路由冷却或暂未启用时，后面的可执行查询仍能继续。见[查询选源示例](external-api.md#为不同查询选择搜索源)。

搜索结果记录 URL、标题和摘要。网页读取器另行获取公开内容，记录读取时间、最终 URL、访问结果、可用正文和截断情况。读取结果返回 `source_id`，并与已有的搜索线索关联。AI 依据可见原文解释主张和范围。它需要检查登录页、通用目录、重复转载和商家利益关系。相同 URL 可以在检索或缓存过程中去重，来源是否独立仍依据原件和归属判断。

`budget` 可为单次运行设置查询、页面读取及搜索 HTTP 请求上限。搜索和读取用量分开记录。一份报告可包含工具回执及 AI 实质判断。每条判断有稳定 ID、`kind`、`author`、`content` 和 `references`。文件锁、阶段保存和原子替换用于允许另一个客户端重读或续接。新记录追加时，旧 `assessment` 作为历史保留，有需要时由 AI 重评。0.2 AI 记录沿用原运行，0.1 规则报告需由 AI 重新核查后建档。

读取和保存时，`decision` 由当前修订对应的 `assessment` 条目生成。摘要、状态和候选列表取自该条目的 `content.summary`、`content.status` 和 `content.recommended`。作者、条目 ID 和引用只认条目本身的 `author`、`id` 和 `references`。扩展字段 `content.content`、`content.references`、`content.author` 或 `content.entry_id` 原样留在日志中，不能改变报告的正式结论或引用。只读旧版记录时不会改写文件。

## 接入范围

本地 stdio MCP、CLI 和版本化 HTTP JSON 使用同一套运行记录。内置 JSON 服务绑定回环地址，支持单一操作者的 Bearer 令牌。模型在外部云端时，也可由本地模型客户端转发工具调用。将 JSON API 提供给其他机器，需要由管理员在受控 HTTPS 代理下配置访问和授权。部署方法及接口合同见[搜索服务部署](deployment.md)和[外部接入](external-api.md)。

具体任务的回执和效果以[实跑记录](../evaluation/product-v0.3/README.md)为准。结构审计用于核实持久化与引用，采购结论需回到原文和购买条件审查。
