# DD1/DD2 去掉实际有限长度的复算

运行 `python3 research/code/dd_checkable_convergence/verify.py`。

标准库 Fraction 检查交叉平面完整关系的误差界、最近锚、原三段中支和两步投影跳变；对有理输出点检查 m=3 多项式算子的真实残差和零缺陷；精确消元检查六个矩阵的秩条件，包括非正规耦合和非平凡零核。另以 binary64 复算两个完整原 PPA 的 100,000 步，记录法向半径、切向模、旋转相位与实际累计长度。

环境、精度、脚本哈希和实际输出见 [results.json](results.json)。无随机。矩阵/初值全称、完整覆盖、临界反例和无限长度由 [C518](../../topics/dd2/polyhedral_point_convergence.md#dd1-polyhedral-vanishing-margin)、[C519](../../topics/dd2/matrix_point_convergence.md#dd2-matrix-rank-point-convergence) 的解析证明承担。有限复算不认证这些一般结论及公开优先性。
