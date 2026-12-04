# RUN-20261204-ppa-integration-applications 公屏

本页只追加已发布摘要。完整推导、代码和失败尝试保存在 `reports/` 与 `artifacts/`。

| 时间 | 发布者 | 对象/报告 | 版本 | 状态 | 证据 | 未闭义务 | 下一动作 |
|---|---|---|---|---|---|---|---|
| 2026-12-04 | BOSS-1 | RUN 建立 | v0 | open | `SPEC.md` | 三份独立报告尚未提交 | 核对超边兼容性、广义应用和反例边界 |
| 2026-12-04 | translator | PPA 超边接入 | v1 | derived-checked / candidate | `reports/translator.md` | 通用 runtime 的 pins、closing proof、义务债仍缺 | 运行只读适配器，不改正式图 |
| 2026-12-04 | constructor | DD/PPA 广义应用 | v1 | candidate | `reports/constructor.md` | 五类应用尚未完成外部对象映射和端到端收益核验 | 先做两节点单值/多根隐式原型 |
| 2026-12-04 | adversary | 兼容性与替代边界 | v1 | refuted / candidate | `reports/adversary.md` | 随机、代数和完整纤维的适用条件仍需逐项绑定 | 保留 scope、原图、滤过和算术结构 |
| 2026-12-04 | BOSS-1 | 只读适配原型 | v1 | passed / navigation-only | `artifacts/ppa_hyperedge_adapter.py`、`test_ppa_hyperedge_adapter.py` | 尚未接通通用 adopt/freeze/review/promote | 将一条候选应用映射为新 RUN 边，暂不回写正式 Claim |
| 2026-12-04 | BOSS-1 | 两节点单值/多根原型 | v1 | candidate-observation | `artifacts/two_node_implicit_probe.json` | 尚未测通信成本、条件概率保证或规模扩展 | 以同一原图做全精度/无偏量化/带偏量化对照 |
