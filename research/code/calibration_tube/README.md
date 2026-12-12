# Covertype 盒校准复算

使用 [UCI Covertype](https://archive.ics.uci.edu/dataset/31/covertype) 全部 581,012 行。原压缩文件的 SHA-256 为 `614360d0257557dd1792834a85a1cdebfadc3c4f30b011d56afee7ffb5b15771`。模型有 14 项校准量。包括常数、十列总体标准化的连续特征和前三个荒野区指标。盒为 \([0.5,2]\)，基准权重为 1。没有岭项或松弛等式。标签未使用。

固定随机种子生成参考方向。对偶中构造 \(y_0+tv+\epsilon u\)，\(t\) 在 \([-0.25,0.25]\) 均匀排点，\(u\) 为正交单位扰动。离线用完整图生成可行边际，在线求解器只看到边际。轴向、窄管、中等宽度、宽管及打乱顺序分别测试。该设计使用真实行数据和构造的查询序列。

共同的热启动 Newton 代码复用上次的图与矩阵，所有方法使用同一回溯和 \(10^{-10}\) 等式目标。返回后独立计算完整的等式残差、投影驻点残差和盒违反量。计时分别保留索引准备、求解和给每目标生成全数组权重的耗时。源文件读取、特征标准化、目标制作及独立审计属于共同准备或复核，不计入三项之和。权重在内存完整物化，文件 I/O 未计。事件读取次数可重复计同行，对部分方法还需全量扫描标量到期元数据。它们不是内存带宽或总计算次数的替代。

可用 UCI 原始文件复算。下列命令在此目录运行。

~~~sh
curl -fL https://archive.ics.uci.edu/ml/machine-learning-databases/covtype/covtype.data.gz -o covtype.data.gz
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python verify_boundaries.py
python benchmark.py covtype.data.gz --count 64 --repeat 3 --output results.json
python benchmark.py covtype.data.gz --count 192 --repeat 3 \
  --cases thin-ordered thin-shuffled wide-ordered --methods active flat_expiry guarded_tube \
  --output guarded_results.json
g++ -O3 -march=native -fopenmp-simd -fPIC -std=c++17 -shared calibration_scan.cpp -o calibration_scan.so
python benchmark_compiled.py covtype.data.gz > compiled_runs.json
CALIBRATION_CPU=$(python -c 'import os; print(max(os.sched_getaffinity(0)))')
python benchmark.py covtype.data.gz --cpu "$CALIBRATION_CPU" --count 192 --repeat 3 \
  --cases thin-ordered thin-shuffled --methods guarded_tube compiled_active compiled_expiry \
  --output compiled_matched_results.json
python benchmark.py covtype.data.gz --cpu "$CALIBRATION_CPU" --count 768 --repeat 3 \
  --cases thin-ordered --methods guarded_tube compiled_expiry \
  --output amortization_results.json
python tube_regularity.py covtype.data.gz > tube_regularity.json
python threshold_exact.py covtype.data.gz > threshold_exact.json
~~~

依赖 Python 3.12、NumPy、可选的 g++ 和 threadpoolctl。C++ 内核固定 14 列，根据编译平台启用 SIMD。浮点护栏按本实验尺度选定。整数和有理数证书对归一化后的 binary64 输入定值进行验算，分别记录秩证和临界半径。解析证明、时耗裁决和先例见 [RUN 裁决](../../runs/RUN-20261212-calibration-tube/DECISION.md) 和 [规范正文](../../topics/calibration/directional_reuse.md)。
