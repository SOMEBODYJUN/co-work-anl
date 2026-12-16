# 未给答案的独立接手 · 英文介绍之后还考什么

[首稿](first.md) → [回读与修订](findings.md) → [申请者说明](preparation.md)。本席只交本题，另题迁移与整体验收留给主控。没有修改原件、前席输出或 A01。

## 入口、隔离与实际介入

- 执行者 /root/a_cold_resume。主控告知配置 gpt-6.3-astra / xhigh，启动回执由主控留存。接到本题时仓库 HEAD 为 4038e38fa5ca67d4bc95934fcdb35ec82f54d50a。主控派发路径、角色、题面和 5 个避开来源，告知前席未留首稿，未给本题答案、问题或候选。无须语义、检索或路径救援。没有用前席留在仓库外的 seed.json 或 SQLite。
- 阅读根入口、AGENTS、认知主文（初次展示中部截断，补读第 125–216 行）、回读更正、交接与决策、当前接续和活动表相关行、包入口与路线、共同说明、10_COLD_START、九例、A 工具说明、A01 README 和本题 entry。未打开本题其他稿。锁稿后另看 corpus.py 相关实现、选种程序、派工和验收条目及完整 A 提示。教学 T07 已提及 ZH-4807042AA2 的候补对照，但未给本题英语证据，不能当作该来源从未曝光。
- 原题建议的 ../a-g00-cache/corpus.sqlite 已存在，build 采用排他创建，故直接改用新子目录，未运行会覆盖旧件的命令，未遇程序报错。建议入口把缓存改为每席独立的临时目录，注明查询返回截句与实际整串阅读分开计，提前给出排除族。此修订是否帮助别人，仍待另一题实测。
- 第一稿在 2026-12-16 01:00:33 UTC 核 SHA 后通报主控。首查输出 01:01:10 UTC；新证据来自锁稿后的 30 次查询。完整时间戳在 [逐查原位次](search.jsonl)。主控没有介入选词、选读或改判。候选已达三串上限，未扩读。接手中断的上一席成本另记。

## 核算

建库输出 2,234 篇、6,254 条采集评论，SQLite 3.55.0，FTS 校验正常，缓存 40,071,168 字节，Python 3.12.16。建库 5.685049 秒，首次 30 次查询工具内计时合计 0.242903 秒，四次 thread 合计 0.009359 秒。均未计进程启动与研究思考。计时和字符不折成算力，平台 token、费用不可见。另做一遍整组查询重放，核原排名与筛选字段，未再次读候选全文。

检索共 271 次来源命中、82 个不同串，包含种子本身，未据此计为阅读。未分榜截断或融合。程序接收的原始检索 JSON 共 233,516 字符，仅取编号、名次、年份、长度、题名模式、词距等供筛选，不向读者返回检索截句或候选标题。5 个排除源按同平台同作者键或非空正文去空白相同求闭包，没有排除族命中。Q01、Q12、Q25、Q26 等没有命中，不推成没有这种情况。Q21 第 2 是种子自身，不能自证。种子 1,250 字，三串另 9,210 字，含题名、正文和采集评论，四次 thread 展示的 JSON 共 13,926 字符。原件、逐串与输出计数见 [清单](read_manifest.json)。

## 运行与复查

从仓库根运行。以下为实际工具命令，复跑时请用空目录替换 C 的值。最初搜索先跑 Q01–Q16（当时脚本只含前 16 查，调用不带起始编号），补入 Q17–Q30 后从 17 续跑。现在的脚本从 1 复跑整组，输出到仓库外；核验忽略浮动秒数、时间戳和缓存路径。首稿另用 sha256sum 核验。

```sh
O=research/next_stage/G00_A/first_outputs/resumed
A_TOOLS=research/A/20261212_language_study/tools
C=../a-g00-cache/resumed
mkdir -p "$C"
python3 -B "$A_TOOLS/corpus.py" --db "$C/corpus.sqlite" build
python3 -B "$A_TOOLS/corpus.py" --db "$C/corpus.sqlite" thread ZH-DCD3A8A8A4 --mask none | tee "$C/seed.json"
(cd "$O" && sha256sum -c first.sha256)
python3 -B "$O/search.py" "$C/corpus.sqlite" 1 > "$C/replay.jsonl"
for ID in XH-2863D3ADEC ZH-4FFB2EF183 ZH-4807042AA2; do
  python3 -B "$A_TOOLS/corpus.py" --db "$C/corpus.sqlite" thread "$ID" --mask none | tee "$C/$ID.json"
done
python3 -B "$O/verify.py" "$C/replay.jsonl"
```

另在选读第三篇前，用标准库 sqlite3 在只读缓存按 source_id 取 ZH-4807042AA2、ZH-355EA29434、ZH-BC82B0150B，程序以 re.finditer 返回以下词的全部起点来补第一命中间距，仅展示位置。实际语句为 `select text from docs where source_id=?`，词为英文自我介绍、英语自我介绍、翻译、就没、只有、没有问、不再、要求、英语问题、英文提问、通知、准备。另两篇未回读。检索时使用的入口都来自研究仓库，无外部数据。核验脚本检查原件、读入范围和 13 处关键短引，不能评判语义或迁移。
