# 第四窗个人机会边界筛查

本窗排除前三窗已筛查来源，按招生语境和结果标记召回未使用正文。选取 6 篇材料，完整保存正文、评论和证据锚点。它们记录投递汇总、资格变化、offer 接收或放弃，缺少一个可同时定位的单关题目和个人单关结果，因此进入 B04 的决策边界处置，不进入 B03 的单关题型矩阵。

本窗只有主控首读。它可以交付边界和负结果，不能扩大独立复核范围。

```sh
D=research/next_stage/G01_B/batch_reports/fourth_gate_window_20261217
python3 -B "$D/screen.py" > "$D/candidates.replayed.csv"
cmp "$D/candidates.csv" "$D/candidates.replayed.csv"
python3 -B "$D/verify.py"
```
