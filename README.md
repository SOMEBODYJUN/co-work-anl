# 个人 AI 全自动工作站

仓库：`SOMEBODYJUN/co-work-anl`；工作分支：`work/ai-workstation`。

这里是个人 AI 全自动工作站的空白工作室。接手者按用户目标自行选择方案、初始化项目和组织文件，技术栈与目录结构由实际工作决定。

## 打开与接续

用对话附带的 `work.py` 打开本分支，Token 文件放在仓库外：

```sh
python3 /path/to/work.py --repo ./ai-workstation open --branch work/ai-workstation --full --token-file /path/to/token.txt
```

先读 [AGENTS.md](AGENTS.md)，再看本说明、最近日志和 Git 状态，从已有断点接着做。已有本地检出沿用原目录；需要同步远端时，在同一条 `open` 命令后加 `--sync`。

在检出目录中用 Git 提交，并使用仓库外的 Token 认证，推送到 `origin/work/ai-workstation`。

## 当前断点

- 已完成：建立工作站专用分支，清理无关的继承文件与工作流，留下入口、工作规则和忽略规则。
- 尚未开始：工作站的方案选择、功能实现和运行部署。
- 下一步：接手者根据用户目标自行初始化，直接开始搭建；有实质进展就提交并推送，持续更新这里或自行建立的工作日志。
