# 报告范围与因子结果的数值复核

原程序在新目录完整重跑，13 张 CSV 和输入指纹与保存产物逐字节一致。另用本目录的校验器，不导入拟合脚本，按保存概率重算二项对数损失、人物等权与事件加权增益、逐人删除后的区间。由载荷的 QR 正交基和奇异值独算折间主角，并检查保存的固定参数与重训归因差。原五折 58 个开发组没有出现在外部评价行。

`verification.json` 包含 28,644 条预测、594 个评分单元、120 个折对子空间角及 2,604 条归因差的核对。最大损失误差约 8.6×10⁻¹²，主角差约 8.5×10⁻¹¹ 度，来自保存小数的精度。首次校验代码把已含 `fold_` 的折号再次加前缀，断言失败。直接使用原字符串后重跑通过。复核由 Main 完成；这份对照验证公式和产物，并非另一研究者盲读原文或首次迁移。

在仓库根执行。拟合需另用空目录，锁定版本见 [原计算](../closure_20261215/results/input_manifest.json)。

```sh
D=research/next_stage/B05
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -B "$D/closure_20261215/run.py" ../b05-whole-replay
diff -qr "$D/closure_20261215/results" ../b05-whole-replay
OPENBLAS_NUM_THREADS=1 python -B "$D/closure_verification/check.py" > ../b05-check.json
cmp "$D/closure_verification/verification.json" ../b05-check.json
```

两处失败补测的可用结果仍是报告范围会改变模型评价。未观察到可稳定复用的科研能力因子，保留单项变量和报告类信号的局部用途。模型和重评分按不同研究单位使用。
