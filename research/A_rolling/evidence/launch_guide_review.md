# A 交付入口聚焦审查

## 结论

**本次限定范围内未发现确凿的文档与代码不一致问题；无需提出修正。** 现有入口能够指导新 Main 在完整包根目录设置当前路径，从已提交 K0 接续正式文章，并以 `status.completed_articles` 达到 2000 作为停止条件。

本次只做静态阅读与对照，没有执行 CLI、数据库变更、测试、预调查、正式研究、外网或 Library 操作，没有读取凭据，也没有重做全包哈希检查。生产 K0 和 validation 的当前完成状态按委派范围排除，未据此登记问题。

## 核对结果与定位

| 项目 | 文档入口 | 代码依据与结论 |
|---|---|---|
| 正式启动命令与参数 | `RUN_A.md:16`、`:48`、`:63`、`:77`；`START_WORK.md:16` | `knowledge.py:874` 定义全局 `--db`，`:879` 定义 `prepare-round` 参数，`:887` 定义提交命令，`:891` 定义 packet 必需参数及 role/stage 取值。入口均把 `--db` 放在子命令前，必需参数齐全；`research/review` 和 `pilot/formal/synthesis` 与实现一致。 |
| 从 K0 接续并按文章数停止 | `RUN_A.md:23`、`:32`、`:38`；`prompts/main_orchestrator.md:7`、`:27` | `knowledge.py:187` 用最大已提交 seq 计算知识轮；`:272` 的 `completed_articles` 只统计 `kind='article'`；`:363` 只从尚未提交文章中按导入顺序选下一篇；`:366` 要求 K0 已存在。预调查和综合不增加正式文章数。2000 是 Main 的任务停止条件，文档没有声称工具会自行循环到该目标。 |
| Research → Review 参数与交付 | `RUN_A.md:56`、`:68`、`:70`；`GRAPH.md:54`；`graph.json:140`、`:167` | `packet.py:147` 要求 Review 的 `research.md` 已存在且非空；`:67` 选择角色提示词，`:155` 为 synthesis 加载综合提示词；`:257` 只列当前 Research/草稿的路径与元信息，未内联正文。读取次序与宿主调度由文档约定，代码行为与说明一致。 |
| 断点、重复提交及收据恢复 | `RUN_A.md:45`、`:82`、`:94`；`START_WORK.md:76`、`:78` | `knowledge.py:368` 拒绝覆写已准备目录；`:645` 从现有 `input.json` 和成果提交；`:663` 以输入和成果内容计算摘要；`:689` 对相同已提交内容返回原 changes；`:696` 在事务后写收据，支持原样重试重建。现有断点说明与这些行为一致。 |
| 综合完成后回到下一篇文章 | `START_WORK.md:48`、`:52`、`:60`、`:72`；`prompts/main_orchestrator.md:26` | `knowledge.py:371` 生成 `kind='synthesis'`、`thread=None`，选定报告被固化为具体版本；`:389` 使用 `base+1`；`:398` 继续保存最近文章线索；`:363` 仅排除已提交文章。综合提交后重新计算序号并无 `--question` 地准备下一轮，得到的仍是正确的下一篇文章。 |
| 搬迁后绝对路径与上一轮原稿 | `RUN_A.md:13`、`:102`；`README.md:33`；`START_WORK.md:93` | `knowledge.py:898` 将本次 CLI 路径解析为绝对路径；`packet.py:131`、`:134`、`:136` 从当前 repo/run/db 重建 packet。`knowledge.py:382` 从数据库保存的 artifacts 恢复上轮正文，`:612` 规范化相对文件名，`:405` 写入当前轮 `input/previous/`。历史 folder 字段无需改写，当前准备流程不依赖旧目录仍然存在。 |
| 生产与 validation 分离 | `RUN_A.md:18`、`:34`；`README.md:26`、`:29`；`START_WORK.md:18` | 根入口固定显式传入生产 `state/knowledge.sqlite`；`packet.py:135`、`:136` 接收显式 db，缺省值也指向当前包生产库；`knowledge.py:899` 使用该 db 连接。正式入口没有切换到 validation 库的命令。独立重建步骤另用 `AR_BUILD_DB`，不覆盖 `AR_DB`。 |
| 快照与导出命令 | `RUN_A.md:107`；`START_WORK.md:91` | `knowledge.py:789` 的 backup 使用 SQLite 在线备份、完整性检查和不覆盖目标的写法；`:810` 的 export 从已提交数据库生成阅读导出。文档关于快照含已提交 WAL 内容、目标文件不得已存在的说明与实现一致。 |

## 曾核对的疑点

- `graph.json:20`、`:39`、`:144`、`:171` 的 `context_command` 是参数摘要，formal 项包含 `(or synthesis)`，并非可直接粘贴的完整 shell 命令。`GRAPH.md:63` 明确把可执行 shell 命令指向根入口和 `START_WORK.md`；这些入口的实际命令完整且正确。因此本次不将图内摘要当作文档 bug。
- `knowledge.py:385` 仍接收数据库历史 `folder`，但用途是规范化保存的 artifact 名称；正文来自数据库，随后写入当前输入目录。未发现搬迁后必须访问旧机器路径的启动依赖。

没有遗留的确凿问题或必须由本审查追加的新流程。

## 实际读取范围

- 全文读取：包根 `RUN_A.md`、`README.md`；模块 `START_WORK.md`、`GRAPH.md`、`graph.json`、`prompts/main_orchestrator.md`、`packet.py`。
- 对应代码阅读：`knowledge.py` 的连接与初始化、`latest/version`、状态统计、预调查准备与接续、正式/综合轮准备、成果路径规范化与收集、提交/重试、快照/导出、CLI 解析与分派。语义检索和引用索引等与本次入口判断无关的实现未作扩展审查。

以上路径除包根两份入口外，均相对 `A_Rolling_Ready/research/A_rolling/`；表中位置对应本次实际读取版本。
