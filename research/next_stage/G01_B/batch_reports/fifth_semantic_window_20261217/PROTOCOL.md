# 第五窗 A02 语义候选回读

本窗不再使用 G01_B 的宽词法筛查。候选由 A02 已完成的同作检索和回读中产生，四篇正文全部回到原文重新核对。研究单位是一人、一件作品、一次考核。作品、题型和结果分别取证，营级或导师团结果不倒填为题目分数。

本窗只有主控首读，没有独立第二路。它能增加单关候选和明确边界，不能增加同作跨场配对或独立复核范围。

```sh
python3 -B research/next_stage/G01_B/batch_reports/fifth_semantic_window_20261217/verify.py
(cd research/next_stage/G01_B/batch_reports/fifth_semantic_window_20261217 && sha256sum -c LOCK.sha256)
```
