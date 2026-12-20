# V5.0-p2｜现行源语义与交接修复

请以 `SOURCE_REPAIR_REPORT_P2.md`、`research/current_counts_p2.json` 和 `analysis/` 为当前状态。原V5及p1报告为历史，不代表当前计数。阅读方法冻结不变；实际源语义修订进入SQLite新版本，原版本保留。先运行以下两项验收：

```
python runtime/test_handoff_projection.py --frozen
python runtime/test_handoff_cli.py
```

B读取 `agent/QUANT_HANDOFF.md` 的最上方p2说明。评估用例不得注入待测Agent。

---

# V5.0-p1｜交接修复（不是V6）

阅读方法与现行研究库冻结。此次只修复申请状态导出、主体隔离、程序入口和验收测试。请首先阅读 `HANDOFF_PATCH_REPORT.md`。原V5研究报告及阅读操作说明保留为历史成果；其中关于导出和文件数量的叙述不代表本修复包现行状态。

B使用 `analysis/` 的新版表，务必同时读取 `agent/QUANT_HANDOFF.md`。申请对象仍是候选对象，不是独立提交样本或可直接建模的录取数据。`quality/reading_regression_case.json` 为独立阅读评估用例，不得注入待测Agent阅读提示。

## 本地验收
```
python runtime/test_handoff_projection.py --frozen
python runtime/test_handoff_cli.py
python runtime/runner.py --db state/knowledge.sqlite status
python runtime/v4_view.py --db state/knowledge.sqlite export analysis
```
后续批次可去掉第一条测试命令的 `--frozen`，检查一般投影不变量。第二条是冻结基线CLI测试，仅在原始冻结包上使用。

---

# Agent Reading System V5
先读 `RESEARCH_REPORT_V5.md` 获取本轮实际研究，再读 `agent/START_HERE_V5.md`、`agent/MECHANISM_OPERATIONS.md`、`agent/START_HERE_V4.md` 与 `agent/RUN_V5.md`。
本包继承V4完整状态；V5现行计数、检查见 `research/final_counts_v5.json` 和 `research/validation_v5.json`，未带V5后缀的旧统计/案例为V4继承资产。`analysis`现已重导出为V5。独立Agent测试留待本地真实执行。原始历史档案无需重写。
