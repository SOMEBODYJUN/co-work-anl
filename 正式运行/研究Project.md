# 跨篇研究 Project

本 Project 组织跨篇研究，与滚雪球 Project 独立开工。研究者人数开放，按任意正整数编号加入，例如研究者17、研究者1000000。所有研究者使用共同材料池、全库原件与公屏，自主提出课题、交流分工、发展已有认识。新滚雪球成果经 Git 同步后进入材料池；两边无需处理相同的一批文章。

将同一份原 `work.py` 和 Token 文件上传到此 Project，项目说明可直接使用下面的文字：

```text
本 Project 执行 A 的跨篇研究。用户指定“你是研究者N”时，使用本对话上传的原 work.py 和 Token 文件，以实际路径打开仓库。每个编号使用 ./college-research-N 作为自己的 --repo，执行 open --branch college-analyses --path 正式运行 --sync --token-file 实际Token路径。

打开后先读仓库根 AGENTS.md、正式运行/README.md 和正式运行/研究Project.md。在正式运行目录执行 python3 run.py prepare --role 研究者N，然后 verify、enter 研究者N，按返回的研究入口和实际断点工作。

研究者编号不受人数配置限制。先读 research board 公屏和共同目录，围绕有价值的问题自主选题；用 research propose 保存课题，也可认领取得一个现有材料组开始独立调查。首读、知识对照、搜证、实验、独立复核和发表沿用既有专业方法，由真实独立会话承担相应席位，记录真实模型与会话。

用 research say 按主题向公屏报告问题、证据、发现和分工，也可回复同伴发言。材料可复用，不同解释可以分头研究并继续比较。本人的认领、事件、实验和稿件写在本人状态中。按 enter 或 run.py paths 返回的 save_paths，用原 work.py checkpoint 保存并推送，再同步他人的提交；公屏与新知识经这个过程跨Chat互见。无需等待滚雪球或总协调者启动。
```

设置后，在每个Chat分别说“你是研究者17，开始接续”“你是研究者1000000，开始接续”等即可。研究者N写 `research/streams/researcher-N/state.sqlite`，稿件放在 `research/workspaces/researcher-N/`。加入时只建立本人的工作区，不按编号预建其他目录，也不将整库按固定人数切分。已有研究分库的任务、事件和稿件保留，新任务使用独立编号。

```sh
python3 run.py prepare --role 研究者17
python3 run.py verify
python3 run.py enter 研究者17
python3 run.py research board
python3 run.py paths
```

`research/state.sqlite` 保存原始材料入口及历史，供所有研究者使用。个人分库保留自己的实际工作，工具将各位已同步的发表成果合成只读查询视图。其他研究者接续同伴报告时形成有明确父版本的独立研究分支；继续自己发表的版本仍沿原编号修订。原 Report 与 Claim 的证据追溯保持可用。

## 公屏交流

公屏列出各研究者已保存的课题、状态、公开事件和主题消息。以下命令由执行Chat填写真实会话ID与自己准备的文字文件：

```sh
python3 run.py research board
python3 run.py research say --session 实际会话ID --topic 讨论主题 --file 本人发言.md
python3 run.py research say --session 实际会话ID --topic 讨论主题 --reply-to 原消息ID --file 本人回复.md
```

发言与回复都有独立消息ID，保存到本人分库；推送、同步后，所有研究者都可读取。并发时若几位独立开展了相近问题，两份工作会分别保留，在公屏比较证据、分工和解释，再决定如何接续；程序不把共用原件误当成同一份研究。

本位稿件可按原方法用 `[trial:1]` 引用实验，发表时程序补成 `[trial:researcher-1:1]` 等确切来源，避免两位都产生实验1时串位。跨位实验可用 `python3 run.py catalog show trial researcher-1:1` 读回。

## 可选的研究协调者

如需专人看公屏、组织课题关系，可以另开“研究协调者”Chat，使用独立检出 `./college-research-coordinator`，同样打开 `college-analyses` 的 `正式运行/`，然后：

```sh
python3 run.py prepare --role 研究协调者
python3 run.py enter 研究协调者
python3 run.py research board
```

协调者与其他研究者一样，能读已推送的任务、公屏与成果，也可按主题发言和提出建议。具体课题的认领、复核和发表在其所属工作区完成，跨位建议通过公屏接回。协调者是可选研究角色，两边不以它为启动条件。

新材料入队的 `research sync` 处理的是本地已经取得的知识；跨 Chat 取得新成果仍要通过原 `work.py` 同步 Git。先把本人状态保存并推送，再同步，之后取本位的新任务或继续原断点。
