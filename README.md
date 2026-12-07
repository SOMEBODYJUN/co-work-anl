# College Analyses · 数学保研语料分析

本分支包含保研文章与评论语料、六个上游项目的分析集成，以及已经完成的试点实验和报告。

- [项目说明与运行步骤](integrations/README.md)
- [完整中文报告](integrations/reports/research-pilot.md)
- [接手说明和验收入口](integrations/method/next_stage_handoff.md)

用对话附带的 `work.py` 打开本分支。为不同项目指定各自的本地目录，Token 放在仓库外。

```sh
python3 /path/to/work.py --repo ./college-analyses open --branch college-analyses --path integrations --token-file /path/to/token.txt
```

打开后先读 [AGENTS.md](AGENTS.md)。需要执行六个上游工具时，再从仓库根目录初始化子模块和安装锁定依赖。
