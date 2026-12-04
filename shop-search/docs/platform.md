# 平台使用方式和验证边界

## 只有联网对话工具时

把项目的 `plugins/shop-search/skills/shop-search/SKILL.md` 正文交给 AI，再给出采购需求。有宿主搜索和网页阅读能力时，AI 直接按流程研究，并保存 Markdown 或 JSON 断点。没有本项目运行时仍可使用；流程文件不会给没有联网能力的模型增加联网能力。

Claude、DeepSeek、ChatGPT Work 等名称不构成已经接入或验收的证据。本次只在当前执行环境完成流程实跑和本地接口测试；没有调用这些平台的实际账户 API。跨平台实际验收需在相应平台使用其真实工具完成一项任务，并核对来源与结论。

## 可执行 Python 的 Agent

在项目目录安装 `python -m pip install .`，执行 `shop-search doctor` 后让 AI 使用 CLI。创建运行只建档，后续查询和语义工作由 AI 主动推进。查看 README 的调用示例及 `shop-search schema entry`。

CLI 用全局 `--state-dir` 配置目录。宿主搜索无需配置 SearXNG，把实际搜索、页面读取和判断保存为条目即可。可选适配器仅执行 AI 传入的具体查询。

## 本地 MCP

```sh
python -m pip install '.[mcp]'
shop-search-mcp --state-dir /absolute/path/to/runs
```

把上述命令配置到支持 stdio MCP 的宿主。具体客户端配置遵循该客户端的官方说明；本项目没有实际验证客户端的安装市场、会话加载或上架。

| 工具 | 用途 |
| --- | --- |
| get_research_workflow | 读取随安装包提供的完整研究流程 |
| get_research_schema | 查询 request/entry/report 的 JSON Schema |
| research_product | 创建空研究记录，返回 AI 下一步说明 |
| get_research_report | 读取本地已保存的记录 |
| resume_research | 追加 AI 条目，执行明确传入的查询，继续原运行 |

内容通过 structuredContent 传回。所有结论由条目作者给出，服务不代替 AI 做语义判断。本地状态由单一操作者管理，进程应使用该操作者独有的目录。

## HTTP 和插件源目录

`shop-search-mcp --transport streamable-http` 仅绑定本机回环地址，提供 schema 与新建工具；不开放已有记录读取或续写，避免凭运行编号访问其他人的研究。它不是可直接用于多用户的完整远程部署。云端完整研究续接还需认证、用户隔离、配额和相应协议设计，当前不声称已完成。

`plugins/shop-search/` 保留本地插件开发源目录：plugin.json、mcp.json 和流程 Skill。需要预先安装 Python MCP 工具。打包通过不代表任何客户端已经安装，manifest 的现行客户端兼容性还需在目标平台验证。想直接使用研究流程，无需安装这个开发插件。
