# V5使用入口（延续V4，不增加框架）
解压完整包，工作目录为 `Agent_Reading_System_V5/`（若ZIP直接为根目录，就在解压目录）。使用 Python 3。
- `python runtime/runner.py --db state/knowledge.sqlite status`
- `python runtime/runner.py --db state/knowledge.sqlite next --source ZH-6EE06AADEA --out handoff/input.json`
- `python runtime/runner.py --db state/knowledge.sqlite find '{"groups":[["双选","导师容量"],["培养机会","可接受","名额"],["优营","录取"]],"limit":15}'`
- `python runtime/runner.py --db state/knowledge.sqlite lookup ZH-2515DC369B`
- `python runtime/runner.py --db state/knowledge.sqlite ground handoff/new_packet.json --out handoff/grounded.json`
- `python runtime/runner.py --db state/knowledge.sqlite commit handoff/grounded.json --expected-revision 4` （示例针对当前2515修订；新篇及其他版本先查询真实revision，不能照抄4）
- `python runtime/v4_view.py --db state/knowledge.sqlite subject R02P00038`
- `python runtime/v4_view.py --db state/knowledge.sqlite export analysis`

`research/mechanism_cards.jsonl` 是可直接注入关联Agent的阅读上下文；它们也已作为现行研究记录写入数据库。`research/active_context_reuse.json` 为实际检索与后续阅读、再更新的案例。`history/activated_inheritance.jsonl` 含本轮激活的历史内容与操作。V4旧指令仍有效；机制关系不同于身份合并，避免统计误用。该版本仅修复现有find排序遇历史空thread_id时的错误，不另建工程。


## V5.0-p1交接修复
读取旧说明时以`agent/QUANT_HANDOFF.md`顶部的现行交接约定为准。冻结包内`runner.py`默认打开已有`knowledge.sqlite`；显式错误路径不再静默创建空库（只有init可创建）。实际验收：
- `python runtime/test_handoff_projection.py --frozen`
- `python runtime/test_handoff_cli.py`
- `python runtime/v4_view.py --db state/knowledge.sqlite export analysis`
测试中的提交和重建索引在临时副本上运行。不要把评估用的`quality/reading_regression_case.json`提前提供给独立阅读Agent。


## p2现行状态
源语义修复后，使用上述相同运行程序及入口。冻结验收使用p2 `test_handoff_projection.py --frozen`、`test_handoff_cli.py`，旧版本仍在SQLite packet表。不要将评估用例答案注入独立Agent。
