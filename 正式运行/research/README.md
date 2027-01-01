# 研究者 · 从原件到跨篇判断

在“正式运行”目录执行命令。研究者读[研究任务](prompts/researcher.md)，协调席读[协调任务](prompts/coordinator.md)，独立复核席读[复核任务](prompts/reviewer.md)。工具提供材料、记录判断、执行指定的本地计算、接续版本。宿主与协调席负责实际派工、隔离上下文和实质裁决。

独立 Chat 先按[研究Project入口](../研究Project.md)执行 `prepare --role 研究者N`。以下研究、复核与发表命令操作本人分库；本位 Main 组织真实独立的相应席。专任研究协调者另读各位已推送的公屏并提出跨位建议，具体任务仍回所属研究位完成。其他研究者与滚雪球队的成果经 Git 同步进入本地共同目录。

## 认领或接回手头工作

```sh
python3 run.py enter 研究者1
python3 run.py research status --slot 1
python3 run.py research sync
python3 run.py research board --limit 20 --offset 0
```

如果 `active` 有任务，原会话仍在就用它的任务号和会话 ID 继续取包。若已退出，按文末交班办法接手。空位时按公屏选题认领。下文以研究者 1 举例。用实际模型名、会话 ID 和返回的任务号给 shell 变量赋值。每席只接自己的命令和材料。示例文件名指该席自行准备的文件，运行时传入实际路径。

```sh
python3 run.py research take --role author --slot 1 --session "$AUTHOR" --model "$MODEL"
python3 run.py research packet "$TASK" --session "$AUTHOR" --markdown
```

可在 take 时加 `--task 本人任务号`，从自己的已有课题接续。研究者编号为任意正整数，各自在 `research/workspaces/researcher-N/` 保存尝试，复核另用独立目录。新加入时不会预领整库；没有本人待领课题时，take 从共同材料入口选一个小组开始调查，也可以先 propose 自主选题。重复认领本人手里的任务会返回现有阶段。

首读包带 06、07、研究指南、共同研究方法、当席任务和原串入口。同会话续派仅传当前阶段材料；会话丢失或需要完整接续时加 `--resume`。按 `originals` 从头读到末尾。长串可以保存到该席的新文件，按人物和段落分批读。下面按每段约 6000 字切出连续范围。将最后的参数 0 改成上一次输出的结束位置读下一段。

```sh
python3 run.py catalog show thread "$THREAD" > "$RAW"
python3 - "$RAW" 0 <<'END'
import json, sys
with open(sys.argv[1], encoding="utf-8") as f:
    parts = json.load(f)
text = "\n".join(json.dumps({k:v for k,v in p.items() if k not in ("title","text","blocks")}, ensure_ascii=False)
                 + "\n" + "\n".join("[src:"+b["id"]+"] "+b["text"] for b in p["blocks"]) for p in parts)
start = int(sys.argv[2])
print(start, min(len(text), start+6000), len(text))
print(text[start:start+6000])
END
python3 run.py catalog search source 补录
python3 run.py research first "$TASK" --session "$AUTHOR" --file first.md
python3 run.py research packet "$TASK" --session "$AUTHOR" --markdown
```

`first.md` 写独立理解、比较和会使你改判的事实，直接在原话或推导旁用 `[src:块ID]`。先从本组原件出发，也可以搜全库原件。提交首读后再看本组完整语义、此前研究和已发表论文。原件入口为空时，从材料主题出发查全库相关原件；续派再回查实际依据。

## 回查推断与公屏协作

```sh
python3 run.py catalog search semantic 意愿 --limit 15 --offset 0
python3 run.py catalog search semantic CAT-000007
python3 run.py catalog search author "$AUTHOR_KEY"
python3 run.py catalog search claim 名额
python3 run.py catalog search report 递补
python3 run.py catalog search round 接收 --origin rolling-1
python3 run.py catalog show semantic base:0:p01-01-profile
python3 run.py catalog show round base:149
python3 run.py catalog show claim base:C-000002@3
python3 run.py catalog show report base:R-000003@3
python3 run.py research published 意愿
python3 run.py research post "$TASK" --session "$AUTHOR" --file message.md
python3 run.py research board
python3 run.py research say --session "$AUTHOR" --topic "$QUESTION" --file public-message.md
python3 run.py research say --session "$AUTHOR" --topic "$QUESTION" --reply-to "$MESSAGE" --file reply.md
python3 run.py research propose --session "$AUTHOR" --topic "$QUESTION" --refs "$REF1" "$REF2"
python3 run.py research focus "$TASK" --session "$AUTHOR" --topic "$QUESTION" --refs "$REF1" "$REF2"
python3 run.py catalog lineage claim "$CLAIM_VERSION"
python3 run.py catalog trace "$REPORT_VERSION"
python3 run.py catalog index --limit 60 --offset 0
```

`show round` 可读该轮已提交的推导、复核、交接和决策。从本组找到关键问题，再追文章、评论、同作者线索、相反和未知的结果。公屏留言写明要比较的具体过程、依据和分工。新提的跨篇问题进入任务池，`--refs` 取已有语义号或补充入口。专题可以反复使用同一证据，覆盖统计只算主分派。自动生成的是 intake 材料入口；研究者首读后用 focus 定题与选择材料，可引入全库证据。被移出的主分派材料在同一事务退回新 intake，原任务的选题记录保留。已有正式专题也可调整问题。无需另行批准。

| 对象 | 查找方式 |
| --- | --- |
| 原串和原块 | `catalog show thread 原串ID`、`catalog show source 原块ID` 在共同原件库定位。 |
| 语义 | `来源:轮号:完整记录号`。原记录号中出现的冒号也保留。`data` 保存原判断，`raw_links` 是原链接，`links` 解析来源和版本，`index_annotation` 保留后补索引。原 Claim 链接版本为 0 时按所在轮当时的最新版本解析。 |
| 各队观点和报告 | `来源:ID@版本`。来源可为 base 或 rolling-1 等队号。共同历史用 base，队内新观点关联旧报告时取返回的 report 键。不同队同名同版分别保留。 |
| 研究台发表成果 | `catalog show claim 研究台版本号`、`catalog show report 研究台版本号`（原 research show 兼容），例如 `research:R1@1`。具体编号以发表返回为准。 |

## 检验解释

选择能让不同解释给出不同预期的比较。过程证据可以直接写入报告。值得计算时，先把分析单位、取数依据、未知与分母处理、比较方法和预期变化写清。准备候选 JSON、观测数据 JSON 和一个经过检查的本地评价程序。程序收到两个路径参数，按顺序为 `candidate.json` 和 `data.json`。标准输出写一个 JSON 对象，例如 `{"metrics":{"eligible":12,"observed":7,"unknown":5}}`。这里的数字只示范接口。按问题自定指标，可以加分组和个案明细。标准错误留给执行日志。

```sh
python3 run.py research experiment "$TASK" --session "$AUTHOR" --hypothesis "$H1" \
  --candidate candidate.json --dataset data.json --evaluator evaluate.py --timeout 60
python3 run.py research trial "$TRIAL"
python3 run.py research feedback "$TASK" --session "$AUTHOR" --id "$TRIAL" --file feedback.md
python3 run.py research experiment "$TASK" --session "$AUTHOR" --previous "$TRIAL" \
  --hypothesis "$H2" --candidate revised.json
python3 run.py research experiment "$TASK" --session "$AUTHOR" --replay "$TRIAL"
python3 run.py research trial "$TRIAL" --out "$NEW_DIRECTORY"
```

作者在首读后、复核者在独立对照后可以执行这些计算。把第一轮返回的 id 作为 `TRIAL`。评价在临时目录用当前 Python 的 `-I evaluate.py candidate.json data.json` 运行，默认 60 秒，可设 1 至 600 秒。脚本以当前用户权限执行，主控先读程序再决定运行。用可复算的本地代码，把随机种子和必要参数放进冻结输入。跨机复算时还要核对 Python 与依赖版本。

每次运行先归档输入字节、命令和环境，再保存退出码、原始输出、终态和有效的有限数值。`feedback` 单独保存对过程、分歧和异常个案的语言判断。程序量到了什么取决于评价方法，人的印象分或模型自评仍是主观判断。回查会改变方向的原件，按反馈修订。用 `--previous` 改假设与候选，同组数据和评价代码按原字节继承。改变样本或评价方法就新开一组，交代哪些量已经不能直接比较。

`--replay` 复用原输入再跑并产生新记录。失败、超时、格式错误都会留下记录。若宿主在执行中退出，`started` 只表示启动过。确认进程已退出后可复跑。`trial --out` 把归档材料、原始日志和 result.json 导到新目录，便于独立复算。

## 交研究稿、独立复核、定稿

`draft.json` 的形状如下。标题和内容都换成本轮研究结果。报告可有多段，保留完整论证。开放研究把 `claims` 写成空数组。每条 Claim 绑定本次报告。修订时在对应的 report 或 claim 对象里加 `"parent":"准确的来源:ID@版本"`，各自指定。仅作历史依据的旧版本在正文引用。

```json
{
  "question": "正在研究的现实问题",
  "hypothesis": "如已有明确假设，说明它预期的变化（可省略）",
  "report": {
    "title": "报告题目",
    "body": "从有依据的判断写起，把支持和反例放回各自过程 [src:块ID]。说明为何改判、仍未解决什么。"
  },
  "claims": [
    {"title": "观点题目", "summary": "有范围的判断、机制、依据和会使它改变的观察"}
  ]
}
```

正文以 `[src:块ID]` 指向原件。逐字引文可写 `[src:块ID]「原文」`。语义、观点、报告、可复算结果分别用 `[semantic:来源:轮号:记录号]`、`[claim:来源:ID@版本]`、`[report:来源:ID@版本]`、`[trial:编号]`。论文围绕问题展开，不要求拼接每项分派材料。正文至少有一个原件锚点。尚未研究的材料用 focus 退回；发表时没有关联原串或知识引用的主分派材料自动回到材料池。关联只表示有研究入口，不等于每条推断已证实。工具校验位置和版本，论据是否真能支持判断由研究者、复核和协调席回看原文决定。

```sh
python3 run.py research draft "$TASK" --session "$AUTHOR" --file draft.json
```

协调席另派全新独立会话，让复核者先拿自己的包。先读原件，写首读，再独立对照现有知识，最后取含作者稿的包。

```sh
python3 run.py research take --role reviewer --task "$TASK" --session "$REVIEWER" --model "$REVIEW_MODEL"
python3 run.py research packet "$TASK" --session "$REVIEWER" --markdown
python3 run.py research first "$TASK" --session "$REVIEWER" --file review-first.md
python3 run.py research packet "$TASK" --session "$REVIEWER" --markdown
python3 run.py research compare "$TASK" --session "$REVIEWER" --file compare.md
python3 run.py research packet "$TASK" --session "$REVIEWER" --markdown
python3 run.py research review "$TASK" --session "$REVIEWER" --file review.json
```

退回研究时写 `{"verdict":"revise","feedback":"需要重查的证据、分歧与改变判断的条件"}`。原作者接回时能看到此前稿件及复核意见。接受时 `review.json` 含 `"verdict":"accept"`、`"feedback":"实质复核与深化"` 以及 `"final"`。final 的值是与 draft.json 同结构的完整定稿对象。

协调席亲自核查后发布。若仍有实质分歧，把 publish 换成 return，写明应继续研究什么。并发修订同一版本时，后来者回到已发表的新版核对依据，更新判断再复核。

```sh
python3 run.py research dossier "$TASK" --session "$MAIN"
python3 run.py research publish "$TASK" --session "$MAIN" --file decision.md
python3 run.py research show report "$REPORT_VERSION"
python3 run.py research show claim "$CLAIM_VERSION"
```

首次修订外部版本，在研究台分配独立编号并保留 parent。不同队的分支可用 catalog lineage 查看，比较时在报告中引用各分支及关键原件。共同目录默认检索现行分支，加 --history 查看历史版本。接续研究台已有版本时沿用编号，版本加一。按返回的 report 和 claims 逐项读回。仅有报告时就读报告。各队的原库保持只读。

## 进度与交接

同席可随时保存阶段性理解、读到的具体位置、未完稿件和下一项能改变判断的比较。恢复时重新取包加 `--resume`，看 `own_notes` 与接续历史。日常续派保留最新相关稿件与反馈，完整历史仍在 dossier。主动交班用 release。若会话已终止，协调席核对原认领者后用 reassign。后两种操作二选一。

```sh
python3 run.py research checkpoint "$TASK" --session "$AUTHOR" --file progress.md
python3 run.py research release "$TASK" --session "$AUTHOR" --file handoff.md
python3 run.py research reassign "$TASK" --owner "$OLD_SESSION" --session "$MAIN" --file handoff.md
```

新会话用原任务号重新认领，先独立读原件，再按阶段接回存档。复核席换人时也保留旧判断，新席独立完成复核。所有交稿、退回、接手和发表记录保存在 `research/state.sqlite`。宿主需要保证独立会话实际只接触该阶段的材料。会话 ID 只能帮助发现明显冲突，文件系统由宿主管理。

认领新任务时自动 sync，也可随时手动执行。独立Chat共享完整材料池，sync 不预分或抢占整库。研究者可以先从公屏和共同目录自主提题；自动入口沿用原材料组，并优先选择已同步公屏中较少涉及的材料，不把材料划为某人的独占范围。不同问题可复用同一原件，公屏用具体问题、证据与分工协调。新材料不干扰已有课题。补充入口继续检查报告、观点及观察的独立知识变化，历史重复轮保留原库供回查。

协调席核对已有研究成果后，确实不需要另立论文的材料入口可关闭；理由文件写清具体已有认识、实际证据和对应原件引用。未涉及的材料回到材料池。

```sh
python3 run.py research close "$TASK" --session "$MAIN" --file decision.md
python3 run.py research backup --out ../research-state-backup.sqlite
```

`status` 分列可用、已入队、已发表关联、已关闭和待同步语义，`additional` 单列补充入口。独立研究位的计数及 `done` 只描述本位；它们是输入覆盖数，不能直接当作独立案例数。`done` 表示本位当前材料及另提专题均已发表或有实际研究依据地关闭。滚雪球各队仍有剩余时，后续已推送并同步的成果会继续带来研究任务。本检出的备份与恢复见根目录 README；研究台单库备份保存的是本人分库。
