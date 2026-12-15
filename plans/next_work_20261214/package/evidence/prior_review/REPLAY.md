# 复核文件怎样使用和恢复

## 先用已有输出

本包保存的是已经做过的复核。当前最重要的输出在各 `reviews/batch*/report.md`、`findings.json`、测量表和 `diagnostics/root_replay/replay_summary.json`。新执行者先读最终综合报告，按具体疑点回查对应原文，避免反复重放全部任务。

本包包含原评审过程记录；早期误判由最终报告裁决，不能把早期稿当成最新规则。

## 环境与输入

原仓库根必须含 `data/`、`research/`，且本轮冻结输入与清单吻合。Python标准库足以运行原B的 `final_joint`、`final_decision`、`final_conditions`，以及本包的第二批A和数学诊断。测量模型重训另需原 `joint_followup/structure/requirements.txt` 中的环境；本次使用Python3.12、scikit-learn1.8.0。条件似然诊断使用本包的 `review_exact.py`，没有声称在本环境重跑了不存在的statsmodels安装。

诊断会把新结果写到脚本同目录。为保留收到的证据版本，先复制本包到另一目录。以下为Linux/macOS示例，路径按实际替换：

```sh
review_package=/absolute/path/to/unpacked_review
source_repository=/absolute/path/to/original/repository
review_run=$(mktemp -d)
cp -R "$review_package/." "$review_run/"
ln -s "$source_repository" "$review_run/input/repository"
```

这只在新副本中增加指向原件的入口。原件应保持只读。若原件目录已存在，不再创建同名链接。其他系统可复制原 `repository/` 至新副本的 `input/repository/`，勿修改原上传件。

### A复核计数和定位

```sh
python3 -B "$review_run/reviews/batch2_a_challenge/diagnostic.py"
```

入口依赖本包的共同背景、第一批记录和原快照；会重建诊断JSON及覆盖清单，不执行新盲测或重新生成读稿。

### B末轮数学与J17单行复算

```sh
python3 -B "$review_run/reviews/batch2_math_use/diagnose.py" &&
python3 -B "$review_run/reviews/batch2_math_use/patch_replay.py"
```

第一步独算多个现有表及事后情景。第二步调用原 `final_joint/replay.py` 的函数，只替换J17，核原矩阵并保留所有原窗口；J09连同J17的22条共同可判计数来自第一步，未冒充单行重放的输出。

### 重复、序数、跨消费者及独立算法

在满足原依赖的Python3.12环境中运行：

```sh
OPENBLAS_NUM_THREADS=1 python -B "$review_run/reviews/batch2_measurement/consumer_rebuild.py" "$source_repository" &&
OPENBLAS_NUM_THREADS=1 python -B "$review_run/reviews/batch2_measurement/diagnose.py" "$source_repository"
```

先重建副本链，再独立诊断；前一步失败时停止，不拿复制来的旧输出冒充本次成功。脚本使用临时子树，不改原仓库。`temporary_changes.diff` 是诊断步骤记录，不能直接当成已经裁决所有学校/方向字段的生产补丁。

### 原B末轮输出

从原仓库根运行以下任一具体入口，输出设为新的绝对目录，再与原对应 `results/` 比较：

```sh
python3 -B research/B/20261213_quant_study/final_joint/replay.py /absolute/path/to/new_joint
python3 -B research/B/20261213_quant_study/final_decision/evaluate.py /absolute/path/to/new_decision
python3 -B research/B/20261213_quant_study/final_conditions/evaluate.py /absolute/path/to/new_conditions
python3 -B research/B/20261213_quant_study/final_conditions/check.py /absolute/path/to/new_conditions
```

本评审已完成这些重放。重放一致证明保存输入上的计算可重建，原文解释与未知状态仍按最终报告逐项裁定。学校原始名册另需原仓库的 `fetch.py` 和 `derive.py` 以及网络和Poppler；本评审不宣称重新下载并人工复核了所有名册。
