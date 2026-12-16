# 入口修订后，换题复验

[首次理解](first.md) → [三次回读和修订](evidence.md) → [申请者可填写的核对表](decision.md)。主张变化是从“先查是否限第一”落实到“按首轮、补录、费用和考核资格分别核实”。七校均未具名，不能把本次补录经历用来证明原作者的具体遭遇。

## 实际入口与独立范围

- /root/a_cold_resume，延续主控指定 gpt-6.3-astra / xhigh，本席无独立模型回执。与首题是同一执行者，复用了先前已读的共同背景、教学、README_TOOLS 和自己的查询包装。新题从 [entry_v2.md](../../cold_start/entry_v2.md) 和其指向的原入口开始。种子此前仅作为禁止追加的 ID 出现，未读过其全文或本题其他回答。首次打开的 Git HEAD 为 6e6d6fd7282a641ec83638cdb7b8dc76722f9e38，新增入口当时尚未提交，按文件 SHA 固定。
- 新入口的 mktemp 命令正常建立 ../a-g00-cache.G4gBDvdb，前席缓存未受影响。用题内五个 ID 加同平台作者键、非空正文去空白相等的传递闭包过滤，实际无排除族命中。未询问主控新路径或答案，无安装、缓存、语义或检索救援，未见执行报错。主控派发新入口并收到首稿锁定通知，选问与回读均由本席自行完成。
- 2026-12-16 01:06:16 UTC 核首稿 SHA。首查返回 01:06:37 UTC，单查原位次和命令在 [search.jsonl](search.jsonl)。Q01 同平台作者键仅此一篇。首轮 Q01–Q20 后读 Q02 与 Q18 命中，补查 Q21–Q34 再回读 Q13 命中。Q10、Q11 只有种子。Q06 首位长 10,091 字，单串已超额，未读。查到的数量和已读原文分别记。此次有内容增量，无须据此认定全库通过。

## 直接成本与复核

[原件和计数](read_manifest.json)保留文件 SHA、逐串 SHA、长度、位次、输出字符与计时。Python 3.12.16、SQLite 3.55.0，FTS 校验正常。种子 1,180 字，另外 3 串 6,266 字，题名、正文均完整计入，含重复题名，不计作独立证据。四串无采集评论。四份 thread 输出 JSON 合计 8,833 字符。检索 34 查、79 次来源命中、37 个不同串，含种子。检索程序接收原始 JSON 共 106,902 字符，给读者的候选列表只显示编号、年度、长度、词位置等信息，没有先展示标题和截句。初次建库 8.257407 秒、查询合计 0.796337 秒、thread 合计 0.009407 秒，均为程序内计时，不含启动与研究思考。额外整组查询重放另计，未重读正文。平台 token 和费用不可见。

执行时先用 20 项的脚本从 1 起跑，追加 14 项后从 21 续跑，首轮与补查分别写入和续写 search.jsonl。筛第三串时另用 sqlite3 只读缓存，程序按 `SELECT text FROM docs where source_id=?` 在未排除、余量可容的来源中取“第二名”“前两名”“只要.{0,10}第一”等命中起点，再对 ZH-8B75F9CD9C、ZH-2322D73F80、ZH-D4230782B2 的对应词前后 180 字取“专业、卡、夏令营、学院”等词位置。只有第一篇进入此次第三串全文，原因是“专业”“学院”“夏令营”与“只要……第一”靠近，适合核具体项目适用范围。

以下从仓库根复跑全部查询，除缓存路径和计时外，可比较原始名次、总数、查询条件、筛选字段。首读理解与实际锁定顺序由原日志保留，不用重放替代。验核覆盖 18 处关键短引与 4 个文档，不自动评判语义。

```sh
O=research/next_stage/G00_A/first_outputs/retest
A_CACHE_DIR=$(mktemp -d ../a-g00-cache.XXXXXXXX)
A_CACHE="$A_CACHE_DIR/corpus.sqlite"
A_TOOLS=research/A/20261212_language_study/tools
python3 -B "$A_TOOLS/corpus.py" --db "$A_CACHE" build | tee "$A_CACHE_DIR/build.json"
python3 -B "$A_TOOLS/corpus.py" --db "$A_CACHE" thread ZH-C2FAAF586E --mask none | tee "$A_CACHE_DIR/seed.json"
(cd "$O" && sha256sum -c first.sha256)
python3 -B "$O/search.py" "$A_CACHE" 1 > "$A_CACHE_DIR/replay.jsonl"
for ID in XH-A65F0F8AB9 ZH-34B9D13131 ZH-8B75F9CD9C; do
  python3 -B "$A_TOOLS/corpus.py" --db "$A_CACHE" thread "$ID" --mask none | tee "$A_CACHE_DIR/$ID.json"
done
python3 -B "$O/verify.py" "$A_CACHE_DIR/replay.jsonl"
```
