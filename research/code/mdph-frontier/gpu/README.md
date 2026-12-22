# 共享几何的批量刚性接触原型

本目录提供两个双精度 CUDA 求解器和独立 NumPy 参考实现。当前环境没有 CUDA 设备，已做离线编译、CPU 线程模拟和数值交叉检查。**GPU 吞吐量、收敛率和加速比均待实测。** 这里只实现一个刚性接触步，摩擦系数为 1。完整的周期 Anderson 方法 Safe 见相邻 contact 目录。

## 复现

在本目录运行。CPU 测试需要 Python 3.10+、NumPy 和支持 C++20 的 g++。若相邻目录已有 contact 可跳过编译。

```bash
g++ -std=c++17 -O3 ../contact/contact.cpp -o ../contact/contact
export OPENBLAS_NUM_THREADS=1
python -B test.py
for scene in grasp slip stack; do
    python -B bench.py --backend numpy --batch 4096 --scene "$scene"
done
```

从 `../contact/contact --export grasp 6` 等命令得到每个种子的 W 和 b。默认种子 6 至 29 共 24 个，按序循环填充 4096 个独立求解槽，每槽有 8 或 40 个接触。可用 `--cases 4096` 生成不同初速度，导出时间随种子数增加。代码核对每个 W 完全相同，检查对称性、半正定性、法向对角元和线性算子残差。变化的接触几何需要先按 W 分组或逐个分解。几何分组、碰撞检测和跨步热启动未计入本实验。

无驱动时可单独编译到 PTX，再汇编到临时 cubin。下面使用 Linux x86-64 的 CUDA 12 工具包，省略 PTXAS 变量可只检查 PTX。

```bash
tools=$(mktemp -d)
python -m pip install --target "$tools" nvidia-cuda-nvrtc-cu12==12.9.86 nvidia-cuda-nvcc-cu12==12.9.86
NVRTC="$tools/nvidia/cuda_nvrtc/lib/libnvrtc.so.12" \
PTXAS="$tools/nvidia/cuda_nvcc/bin/ptxas" python -B compile_ptx.py
```

在有兼容 NVIDIA 驱动、CUDA 12 和 CuPy 的机器上运行。指定 cuda 时驱动或编译失败会直接报错。安装 CUDA 12 版 CuPy 可用 `python -m pip install cupy-cuda12x`。

```bash
for scene in grasp slip stack; do
    python -B bench.py --backend cuda --scene "$scene" --batch 4096 --repeat 7
done
```

## 算法与成本

记 n 为接触分量数，B 为环境数。CPU 通过一次 Cholesky 分解构造 A = (I + τW)⁻¹，计算各槽 c = −τAb。W 可奇异，τ 只进入分裂步骤，最终速度按原始 W 和 b 恢复。每步取 y = Az + c，x = graph(2y − z)，r = x − y。graph 先截断负法向冲量，再将切向冲量裁剪到对应半径。与 contact.cpp 中 IDR 的广义速度求解在精确算术下等价。

- IDR 直接令 z ← z + r。
- IBBguard 首步取 α = 1。之后用 d = r旧 − r，令 α ← clip(α〈r旧,d〉/〈d,d〉, 0.5, 16)，分母为零时取 1。若上步 α > 1.8 且当前残差平方超过旧值四倍，则将上次尝试回退为单位步，保留原割线起点，计入重启。high 记录尝试 α > 2 的次数，包含后来回退的步。这是带经验保护的隐式变体，与 CPU 表中显式 BBguard 要分开比较，不能保证任意场景收敛。
- 每十步及预算结束时用 u = Wx + b 做物理检查。按各接触的 h = 1/Wₙₙ，计算 x − h(uₙ + ‖uₜ‖, uₜ) 到摩擦锥的欧氏投影，与 x 相减后取范数除以 h。所有接触的最大值为 natural。默认阈值 1e−5，预算 2000 步，超过 1e12 提前报失败。输出还列最大负法向速度、按总法向冲量归一化的互补与耗散误差、锥约束违反量。worst 含失败样本。

每个线程块解一槽，每接触一个线程，补齐至 32 或 64 个线程。单次启动内完成所有迭代，块间无同步。每步密集乘法约 2n² 个浮点运算，物理检查再加一次。IBBguard 每个非终止步还有一次三标量树归约。设备显式数组为 8(2n² + 3Bn + 4B) 字节，包括 A、W、c、b、冲量与统计。B = 4096 时，抓取占 2,499,584 字节，堆叠占 12,157,952 字节，未计运行时及内存池。CUDA 12.9 离线编译得到 19,031 字节 PTX，sm_80 汇编报告每块共享内存 3456 字节，每线程 96 个寄存器，无溢出读写。寄存器压力、短块的空闲线程、归约同步以及长尾迭代都可能限制性能。

基准分别记录分解及算子准备时间、输入复制、预热后的每次 CUDA 事件时长和一次输出复制。核时间不含编译、分配、输入导出和主机复核。运行前对前 9 个槽的前 5 步进行 NumPy 比对，结束后对全部槽重算物理残差。CPU 模式单次计时包含 NumPy 掩码及全部物理指标，不能直接作为 GPU 加速比的分母。

## 已执行的检查

test.py 将同一 CUDA 源码编为 C++20，用线程和屏障模拟单块执行，与 NumPy 逐项比较冲量、步数、大步与回退次数、自然残差。覆盖 32 和 64 线程、非整十预算、早停、回退、解析滑动与分离，并交叉检查 grasp 种子 6、τ = 25 的 C++ IDR 冲量。模拟不能检查 CUDA 设备调度和实机舍入差异。

下表为 NumPy 批量复核，B = 4096，默认循环使用 24 个种子，六组均通过自然残差门槛。总步数包含回退。保护步骤降低总迭代数时也可能增加运行时间。

| 场景 | τ | 方法 | 总步数 | high | 回退 | 最大 natural |
|---|---:|---|---:|---:|---:|---:|
| grasp | 1600 | IDR | 40960 | 0 | 0 | 3.9834e−9 |
| grasp | 1600 | IBBguard | 40960 | 1536 | 0 | 5.6327e−8 |
| slip | 4 | IDR | 1294820 | 0 | 0 | 9.9463e−6 |
| slip | 4 | IBBguard | 909510 | 227524 | 3755 | 9.9522e−6 |
| stack | 1600 | IDR | 3889860 | 0 | 0 | 9.9753e−6 |
| stack | 1600 | IBBguard | 2179610 | 115891 | 510 | 9.9537e−6 |

另用 `python -B bench.py --scene grasp --batch 4096 --cases 4096` 检查了 4096 个不同种子（6 至 4101）。同一阈值和预算下，NumPy 的 IDR 通过 4089 例，总计 63980 步，最差自然残差 1.592e−3。失败种子为 674、1424、1782、2316、2496、3078、3954，另用 C++ IDR 输出冲量复核，七例均超限。IBBguard 通过全部 4096 例，总计 56900 步，回退 6 次，最差 9.981e−6。这一扩展样本暴露了小样本漏掉的失败，仍只覆盖共享几何的合成抓取。
