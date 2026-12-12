# College Analysis｜升学研究方法与证据库

目标仓库：`SOMEBODYJUN/co-work-anl`，分支：`college-analyses`。本目录是新版本根提交的候选工作树，不是旧 `integrations/` 的补丁。本次只完成整理、恢复和校验；尚未创建或推送 Git 提交。

项目目标：利用大规模中文升学经历与相关材料，发展能够稳定阅读、恢复、关联、量化并解释实际申请机会的 AI 研究方法。最终服务升学选择，而不是研究数学学科知识、生产摘要、刷记录数或独立开发通用工程框架。

## 开始工作：只需先读四份文件
1. `HANDOFF.md`：当前断点、结论、未完成事项和恢复顺序。
2. `AGENTS.md`：当前有效研究和入库规则。
3. `prompts/CURRENT_DECISIONS.md`：最新任务边界，历史指令不自动生效。
4. A 打开 `prompts/WORK_A_DRAFT.md`，B 打开 `prompts/WORK_B_DRAFT.md`。两者是待用户启动的研究任务草案；不是已执行的实验。M 暂不启动，接口见 `prompts/WORK_M_INTERFACE.md`。

## 目录

| 路径 | 内容与作用 |
| --- | --- |
| `data/current/` | 2026-12-11冻结融合库、派生CSV、原查询及原SHA清单，当前量化读取入口。 |
| `data/sources/` | 从现行库原样导出的2234条正文与6254条采集评论，保留数据库字段，A可直接按ID定位。不是新抓取。 |
| `research/A/v5_p2/` | 阅读系统V5.0-p2原始运行时、SQLite、提示词、研究和质量文件。 |
| `research/A/round01/` 至 `round03/` | 三轮阅读实验原始资料、初读/修订、检索、交接、研究记录。拆解嵌套压缩包以便直接读取；历史包不可直接叠加。 |
| `research/B/v0.9_recovered/` | B-v0.9残存包恢复的62个文件，非完整原包；包含5个数值实验脚本、数据和留存输出。 |
| `research/B/v0.9_report.md` | 第二轮量化报告全文。 |
| `research/synthesis/` | 12月11日综合报告全文、101项历史处置、来源/输入清单、待核问题、归档映射。 |
| `prompts/` | 当前边界、下一轮两条任务草案、历史完整任务稿、用户要求、原阅读提示词导航。 |
| `scripts/` | 本次只读校验和原文查询入口；不是新研发的语义或统计方法。 |
| `verification/` | 本次校验、重放记录与过去研究状态的区分。 |
| `FILE_MANIFEST.csv` | 逐文件路径、字节数、SHA256、来源、用途、入库状态；清单本身不自哈希。 |
| `MISSING.md` | 缺失原件、历史路径、恢复件的限制。 |

## 快速验证
从本目录执行（Python 3.9+，标准库）：
```bash
python scripts/verify_package.py
python scripts/inspect_source.py ZH-6EE06AADEA
python scripts/inspect_source.py ZH-52B17682D8 --thread
```
当前数据使用请读 `data/current/README_先读这里.md`。现成SQL：
```bash
cd data/current
sqlite3 -readonly -header -csv current_fusion.sqlite < queries.sql
```
详细的A/B重放操作、输出位置和依赖见 `verification/RECOVERY.md`。原始库和冻结实验不能直接写入；在临时工作目录复算并保存独立结果。

## 发布
本地文件整理完成后，由有仓库权限的 Work 核对远端 `college-analyses` 当前提交、权限及分支保护；目标是保留分支名，以无父提交新根整体替换（用户指定旧指针 `74a7978271adc5862f5ca1606db622619c108103`，本次未联网复核）。请按用户给定 `work.py` 入口和仓库外 Token 文件操作。不要提交任何凭据、运行缓存或无关聊天记录。文件中的网络个案可能含个人自述，先核验仓库访问范围、使用许可和隐私要求；必要时原文留受控存储，公开部分只保留获准衍生资料和证据ID。未核发布权限之前，清单“入库候选”不是公开发布授权。
