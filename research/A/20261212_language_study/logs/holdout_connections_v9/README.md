# 留出问题后验证 v9 操作实录

执行席位 `/root/holdout_connections_v9`，从 d6b7e83 接续。任务指定 gpt-6.3-astra / xhigh，当前席位不能自行核验调度元数据。无价格、token 读数，两项均为 null。未自行提交，由 Main 依次保存精确路径。

## 读取和成本

先读根 AGENTS、READER_ENTRY、CONTEXT、认知传承 01（输出截断处以第 118–223 行另读补全）、READING_REVIEW、第一轮四项操作、READING_CONTRACT、EXPERIMENT、RESUMPTION_AND_PUBLICATION、HOLDOUT_METHOD_v3、DEV2_OPERATIONS、README_TOOLS。读取 corpus、corpus_extra、thread_query 代码、依赖清单。v8 无独立同名 logs 目录，核读其专项 RESULTS、plan、readback 与 queries 中的索引、候选和锁摘要。未打开 plan 中所列的其他臂。仅留出原文 ZH-33446EB3F6 全文 3,073 字、0 条评论。新查询与全文均用 holdout 遮罩，工具建索引使用全库无监督信息。

本席最早记下 UTC 05:22:18（共同背景已读，不能当作任务起点）。05:23:26 锁两题，05:23:51 开始建库，先查 12 条，再按具体缺口改写。A、B 的逐串命令、时间、原件 SHA、引文和首屏未读清单见输出对应 JSON。2026-12-13 UTC 05:28:16–05:28:31 完成重放，05:29:19 完成现行判读。其后汇总结果。查询子进程用时合计约 8.69 秒，取回 16 串另约 3.05 秒，均不含阅读、建库和重放。参考 [原始索引记录](index.json) 与 [重放](check.json)。

24 条检索含 4 次 union。7 条空，前五共 62 个位置、52 串，六串也曾进入 v8 首屏。全文 16 篇正文 50,288 字、63 条评论 1,879 字，按原始 Python text 长度，不含标题；其中 XH-E59A5A9DDE 进过 v8 首屏，没有重复 v8 那七篇全文。先以只读 SQL 按 11 个已返回的 B 候选 ID 分组看评论数与文本长度，未额外读取未选全文。旧教学中的 ZH-9997A81FDE、ZH-5326252E3F 已见相关背景。空结果及误召回保留，不推及未读串。

## 重放

在研究目录执行。原环境有科学计算包，缺两只 wheel，pip 缓存列表未命中，按固定版本下载并安装到仓库外，散列与版本见 index.json。下例用新缓存替代实际的仓库外 connections-v9。重放只写临时目录与标准输出，不覆盖已保存结果。

```sh
V=$(mktemp -d ../../../../v9.XXXXXXXX)
python3 -m pip download --no-deps --only-binary=:all: --disable-pip-version-check --no-input --retries 1 --timeout 5 --dest "$V" recordlinkage==0.16 jellyfish==1.2.1
python3 -m pip install --no-index --no-deps --target "$V/deps" "$V"/*.whl
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$V/deps" A_SEARCH_DB="$V/all.sqlite"
python3 tools/corpus.py build
python3 tools/corpus.py enrich
python3 logs/holdout_connections_v9/check.py
```

原始 `run.py init` 在查前锁已写而初始文件尚不存在时调用一次，建库并查首轮。后续调用形式为 `run.py q A1 AE L 金融专硕 面试`、`run.py q AU1 A1 U ZH-4807042AA2`、`run.py read ZH-4807042AA2 ZH-9997A81FDE` 等。记录中的 argv 保存每条实际 CLI，整串命令用 $A_SEARCH_DB 代替缓存路径。A1–A3 从宽泛宏观和跨保转向学位与考试，A4 追复旦共卷。B1–B2 查不招与本科要求，B3–B4 测卡专业、科班只收。两题各两次种子 union。B1、B2 早于 A 全文回读，未用于 A 结论。

重放程序逐项比对查询输出（去耗时）、来源串、阅读来源长度与 SHA、锁 3 条及候选 82 条证据切片，并用临时取回的正文复跑全文对照。第一次组装 A 时，“统计学硕博连读 优营”命中多处，唯一性校验报错；延长至包含复旦管院博思营名称后才写出 A。回读二次检查了关键判断前后文；随后 current.json 补充的 5 个切片另用只读 SQLite 按 source_id、sha 与 text[start:end] 核对通过，未倒计入 check.json。复查和重放均为同一执行者，不能冒充另一席独立验证。
