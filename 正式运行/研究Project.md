# 跨篇研究 Project

本 Project 组织跨篇研究，与滚雪球 Project 独立开工。研究者使用已经保存的语义、推断、报告及全库原件，可以在滚雪球暂停时继续研究。新滚雪球成果经 Git 同步后进入研究材料池；两边无需处理相同的一批文章。

将同一份原 `work.py` 和 Token 文件上传到此 Project，项目说明可直接使用下面的文字：

```text
本 Project 执行 A 的跨篇研究。用户指定“你是研究者N”时，使用本对话上传的原 work.py 和 Token 文件，以实际路径打开仓库。每个编号使用 ./college-research-N 作为自己的 --repo，执行 open --branch college-analyses --path 正式运行 --sync --token-file 实际Token路径。

打开后先读仓库根 AGENTS.md、正式运行/README.md 和正式运行/研究Project.md。在正式运行目录执行 python3 run.py prepare --role 研究者N，然后 verify、enter 研究者N，按返回的研究入口和实际断点工作。

本位保留自己的材料分派、认领、事件、实验和稿件。全库证据与其他队已发表成果可共同检索，按实际研究问题自主定题与调整材料，使用既有首读、知识对照、调查、独立复核与发表流程。由真实独立会话承担相应研究及裁决席，记录真实模型与会话。按 enter 或 run.py paths 返回的 save_paths 用原 work.py checkpoint 保存并推送；之后同步同一分支，继续读取其他研究者及滚雪球队已提交的成果。无需等待滚雪球或总协调者启动。
```

设置后，可以分别开“你是研究者1，开始接续”至“你是研究者4，开始接续”的 Chat。第1位写 `research/streams/researcher-1/state.sqlite`，第2位写 `research/streams/researcher-2/state.sqlite`，各自稿件放在对应的 `research/workspaces/researcher-N/`。程序将原任务按编号分区，保留原任务 ID；新增材料也固定归入一位的主材料池。研究者仍可使用全库材料发展自己的课题。

```sh
python3 run.py prepare --role 研究者1
python3 run.py verify
python3 run.py enter 研究者1
python3 run.py research board
python3 run.py paths
```

`research/state.sqlite` 保存原始任务基线。独立研究位使用自己的分库，工具将各位已同步的发表成果合成只读查询视图。其他研究者接续同伴报告时形成有明确父版本的独立研究分支；继续自己发表的版本仍沿原编号修订。原 Report 与 Claim 的证据追溯保持可用。

本位稿件可按原方法用 `[trial:1]` 引用实验，发表时程序补成 `[trial:researcher-1:1]` 等确切来源，避免两位都产生实验1时串位。跨位实验可用 `python3 run.py catalog show trial researcher-1:1` 读回。

## 可选的研究协调者

如需专人看公屏、组织课题关系，可以另开“研究协调者”Chat，使用独立检出 `./college-research-coordinator`，同样打开 `college-analyses` 的 `正式运行/`，然后：

```sh
python3 run.py prepare --role 研究协调者
python3 run.py enter 研究协调者
python3 run.py research board
```

协调者能读各研究位已推送的任务、公屏与成果，也可保存自己的选题与建议。公屏列出的 `research` 基线是初始快照，不与各位进度相加。具体任务的认领、复核和发表仍在其所属研究位完成；协调者的跨位建议由相应研究位接回。协调者是可选研究角色，两边不以它为启动条件。

新材料入队的 `research sync` 处理的是本地已经取得的知识；跨 Chat 取得新成果仍要通过原 `work.py` 同步 Git。先把本人状态保存并推送，再同步，之后取本位的新任务或继续原断点。
