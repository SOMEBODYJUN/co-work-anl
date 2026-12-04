# PPA 超边只读适配原型

`ppa_hyperedge_adapter.py` 把 PPA 的一条边转换为工作室可读取的最小记录。它保留全部合取输入、目标、关系、scope、PPA status 和正文锚点。

```sh
python3 research/runs/RUN-20261204-ppa-integration-applications/artifacts/ppa_hyperedge_adapter.py \
  --edge E03 --expected-relation implies
python3 research/runs/RUN-20261204-ppa-integration-applications/test_ppa_hyperedge_adapter.py
```

输出明确标为 `navigation-only`，并阻止正式提升。PPA 图没有通用 runtime 所需的对象版本 pin、证据 SHA、联合 closing proof、未付义务和 review verdict。删除 `scope`、删除 `status` 或把 E05 的 `conditional` 改为 `implies` 时，测试会拒绝该记录。

这是一条只读适配边界。`research/graph.json` 仍是 PPA 唯一数学关系来源，正式 Claim 和超边不会由适配器自动生成。
