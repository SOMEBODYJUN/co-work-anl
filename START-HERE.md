# College Analysis 工作入口

Boss1 可恢复 [Work A](research/A/20261212_language_study/RESUME.md) 的阶段研究报告、阅读对照和全库工具。Boss2 正执行 [Work B](research/B/20261213_quant_study/RESUME.md) 的量化研究。每个 Boss 使用独立本地检出；下一次由该轮任务决定由哪个编号接手。

## 接手 Boss1

使用本对话附带的 work.py 或仓库根 work.py；Token 文件放在仓库外：

```sh
python3 /path/to/work.py --repo ./college-boss1 start \
  --branch college-analyses --save college-analysis --actor Boss1 \
  --role boss --resume --token-file /path/to/token.txt
```

Boss2 将目录改成 `./college-boss2`，身份改成 `Boss2`。`--resume` 接续已准备的编号档案；新编号 Boss3 可以不用该参数，新任务仍需明确。

启动返回当前身份、分支、存档、个人目录、研究提示词和恢复入口。进入返回的仓库目录，使用其根 work.py。先读 AGENTS、认知原文和当前修正，再读本人 TASK.md；任务范围已由用户给出时写入本人任务文件并推进。任务未给出时保持待分配，不把旧任务启动语句当新实验。

## 已准备的身份

| 身份 | 个人目录 | 当前状态 |
| --- | --- | --- |
| Boss1 | `archives/college-analysis/workspaces/Boss1/` | A 本轮阶段验收完成，保存 TASK、日志与恢复入口。 |
| Boss2 | `archives/college-analysis/workspaces/Boss2/` | 已接 Work B，按 B 当前断点恢复。 |

## 日常保存与互查

```sh
python3 work.py checkpoint archives/college-analysis/workspaces/Boss1 \
  -m 'Boss1：当前发现、证据与下一步'
python3 work.py sync
python3 work.py visit Boss2 --path TASK.md
```

未完成推导、失败和候选结果都可以及时保存。checkpoint 只在返回 `status=pushed` 后表示远端可接手；发生并发分歧时保留工作并按实际冲突处理。提交研究正文、脚本或 RUN 时将其准确路径也传给 checkpoint。

个人 TASK、journal 和后续 RUN 是持续变化的研究记录，用 Git、RUN 的版本/哈希保存，不塞入冻结交接包的文件清单。源数据库及原研究包继续只读。

具体 RUN、独立通道与复核用法见 [运行说明](research/agent-design/README.md)。这些工具保存身份和研究记录，不会自动启动模型；真正的派工由当前 Work 会话按任务需要执行。
