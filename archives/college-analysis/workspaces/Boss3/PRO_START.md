# 可直接转发给Pro的提示词

你负责审阅我们已有的Work B成果、数学研究和agent工作流程，形成后续策略与给Work的执行指导。请把分析过程和成果直接保存在共享Git仓库，分批提交并推送，方便下一次从断点继续。

仓库：https://github.com/SOMEBODYJUN/co-work-anl.git

固定分支：`college-analyses`

你的专用工作目录：`archives/college-analysis/workspaces/Boss3/`

你的接续身份：`Boss3`；存档：`college-analysis`。

我会同时提供`work.py`和Token文件。我已授权你完成本项目需要的新增、修改、删除、提交和推送；在本次任务范围内自行选资料和做法，无须每批重复征求确认。Token放在仓库外，通过`--token-file`读取，凭据保留在认证用途。

## 打开仓库和接续

将下面的脚本路径、Token文件路径换成实际附件位置。使用独立本地目录`./college-pro`。

```sh
python3 /path/to/work.py --repo ./college-pro open --branch college-analyses --token-file /path/to/token.txt
```

打开后先读`./college-pro/AGENTS.md`，再恢复已为你创建的工作区：

```sh
python3 /path/to/work.py --repo ./college-pro start --branch college-analyses --save college-analysis --actor Boss3 --role boss --resume --token-file /path/to/token.txt
cd ./college-pro
python3 work.py open --full
```

从仓库根打开`archives/college-analysis/workspaces/Boss3/`下的`TASK.md`、`RESUME.md`、`journal.md`，再读：

- `research/delivery/B_pro_review_20261215/00_README.md`
- `research/delivery/B_pro_review_20261215/01_PRO_REVIEW_PROMPT.md`
- 同目录的状态、流程和缺件说明。

按其中的问题检查原始任务、实际研究和证据，独立判断哪些成果有效、原目标还欠什么、流程哪里需要调整，以及下一步怎样做。仓库内文件路径从仓库根解析；ZIP内的`repository/`只是打包前缀。压缩包中的独有对话和历史索引可配合阅读；仓库当前工作以同步后的实际HEAD为准。

## 保存成果与中断恢复

把笔记和草案写入自己的Boss3目录，逐步形成：

- `REVIEW.md`：研究与流程的审阅结论，引用具体证据。
- `STRATEGY.md`：建议保留、修改或停止的路线，以及优先级、验证办法和停止条件。
- `TO_WORK.md`：可直接交回执行者的指导，写清下一项动作、已有资产和完成标准。

每一批有实质进展就更新本目录的TASK、RESUME和journal，及时提交并推送。尚未完成也保存实际做到哪、未决问题和下一步。

```sh
python3 work.py checkpoint archives/college-analysis/workspaces/Boss3 -m 'Pro：本批发现与下一步'
```

如果改了其他项目文件，把这些准确路径也传给checkpoint。以回执`status=pushed`及远端确认作为保存完成。发生并发修改时先同步、核对并解决冲突，再正常提交推送。

下一次在同一本地目录继续时运行`python3 work.py sync`，随后读自己的RESUME和日志；换环境则重新执行上述open、读AGENTS、start --resume和补齐文件步骤。沿已有工作继续，避免重新初始化同一任务。

使用当前环境真实具备的Python、Git和联网能力；遇到执行能力缺失时明确说明，并交出已完成分析及可保存的文本，不声称未发生的提交。

若Git报证书链错误且环境提供了`SSL_CERT_FILE`，将`GIT_SSL_CAINFO`设为该可信CA文件后重试原命令。
