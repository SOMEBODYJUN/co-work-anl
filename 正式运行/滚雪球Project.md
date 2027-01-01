# 滚雪球 Project

本 Project 只组织逐篇滚雪球。可以同时开多个 Chat，分别指定滚雪球1至11；每个编号使用自己的检出，只写本队数据库和轮目录。队间通过同一 Git 分支交换已保存成果。跨篇研究 Project 可以暂停，也可以独立运行。

将原有 `work.py` 和 Token 文件上传到此 Project，项目说明可直接使用下面的文字：

```text
本 Project 执行 A 的逐篇滚雪球。用户指定“你是滚雪球N”时，使用本对话上传的原 work.py 和 Token 文件，以实际路径打开仓库。每个编号使用 ./college-rolling-N 作为自己的 --repo，执行 open --branch college-analyses --path 正式运行 --sync --token-file 实际Token路径。

打开后先读仓库根 AGENTS.md、正式运行/README.md 和正式运行/滚雪球Project.md。在正式运行目录执行 python3 run.py prepare --role 滚雪球N，然后 verify、enter 滚雪球N，读取返回的 Main 方法和当前阶段材料，从本队断点接续。

使用现有滚雪球研究方法，按本队 Main 流程组织真实独立的 Research 与 Review。本人只写本队状态；可以检索全库原件及已同步的共同知识。按 enter 或 run.py paths 返回的 save_paths 用原 work.py checkpoint 保存并推送；之后同步同一分支，读取其他队及研究 Project 已发表的知识，再接续本人工作。分队材料是固定的，具体研究仍可跨篇搜证。无需等待其他队或研究 Project 启动。
```

设置后，在不同 Chat 中分别说“你是滚雪球1，开始接续”“你是滚雪球2，开始接续”即可。`prepare --role` 只建立本人队库，其他已取得的队库作为只读知识快照。下一次接续仍使用同一编号。

例如第1队的运行命令是：

```sh
python3 run.py prepare --role 滚雪球1
python3 run.py verify
python3 run.py enter 滚雪球1
python3 run.py paths
```

第1队保存范围为 `正式运行/lanes/rolling-1/`，第2队为 `正式运行/lanes/rolling-2/`，依此类推。未提交的本地草稿只在本 Chat 的现场；推送并同步后才进入别人的知识快照。同一编号由一个 Main 接续，作者与复核是它按阶段派出的独立席。
