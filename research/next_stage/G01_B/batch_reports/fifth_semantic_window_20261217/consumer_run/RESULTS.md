# 第五窗 B03 gate_joint 实际消费

命令从仓库根运行：

```sh
python3 -B research/next_stage/B03/gate_joint/run.py \
  research/next_stage/G01_B/batch_reports/fifth_semantic_window_20261217/consumer_run \
  --heldout research/next_stage/G01_B/batch_reports/fifth_semantic_window_20261217/consumer_input
```

`gate_joint` 读取开发集和本窗四条 heldout 记录，按既有 family 分组和 O+C 基线复算。

| 连接口径 | heldout 记录 | 固定基线覆盖 | 方法清单覆盖 | 差值 |
| --- | ---: | ---: | ---: | ---: |
| exact | 2 | 1/2 | 2/2 | +1/2 |
| supported | 4 | 1/4 | 4/4 | +3/4 |

exact heldout 的两条记录均有题型和阶段结果，分别是 novel view synthesis 的必要性追问和 Agent 的项目介绍要求。`pairs.csv` 没有新增跨场同作对。supported 口径包含两条 context 记录，benchmark/贡献与两篇稿件状态的题型或结果归因仍有保留，敏感性范围见 `sensitivity.csv`。

这些数字只表示现有开发集选择的清单在这 2 或 4 条新记录上的题型覆盖。它们没有作答质量、录取概率或跨场泛化验证，不能写成方法普遍优于基线。下一步应先找第二场同作题和独立结果，再决定是否扩展 pairs 或重算下游消费者。
