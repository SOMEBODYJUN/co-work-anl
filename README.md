# College Analysis

研究真实升学机会。把文章、评论、制度材料和可复查的量化证据连起来，回答申请者在什么项目、条件和阶段获得什么机会，以及新证据怎样改变申请选择。

## 接手顺序

1. 先读 [研究认知传承](research/knowledge_transfer/README.md)，再读 [HANDOFF](HANDOFF.md) 和 [AGENTS](AGENTS.md)。
2. 进入 [A 语言研究](studios/A/README.md)、[B 量化研究](studios/B/README.md) 或 [C 联合试验](studios/C/README.md)。
3. 从本线的证据、已跑命令和剩余问题接续。三条线用共享版本衔接，可以按研究问题交替推进。

## 打开工作区

使用对话提供的 `work.py`。Token 文件放在仓库外。三个工作室较小时可以直接完整检出。

```sh
python3 /path/to/work.py --repo ./college-analyses open \
  --branch college-analyses --token-file /path/to/token.txt --full
```

此分支从本次交接建立新根。GitHub 仓库公开。完整认知原件、原始语料、冻结数据库、历史对话和实验原件在两份受控交接附件中。下面的 SHA-256 用于取回材料后确认同一版本。研究脚本和工作室记录使用受控解包目录作为输入。

| 附件 | ZIP 的 SHA-256 |
| --- | --- |
| `College_Analysis_认知传承补充包.zip` | `d83a632fdb6b899b6a491564a26674525514b7ce42d93f1ea5ba404255ed2cc3` |
| `College_Analysis_Handoff_20261211.zip` | `b81fe099a3ab687436afab4f5c52217776826603e03ea5a41db238d84dfaa104` |

入库检查与数值复核见 [交接核验记录](verification/INTAKE.md)。完成实质阶段后及时提交，记录本阶段得到的结果、原件位置、适用范围和下一步。
