# 工业实现边界与接口

## 1　V1 采用 C++20、薄 C ABI 和 pybind11

内存布局、回代和带宽决定大规模稀疏 QP 的成本。Python 负责建模、批任务、复核和绘表。当前验证版在 Python 调度，利用已编译的 QDLDL、SciPy 和 BLAS。V1 把整个停止循环、向量融合、时间预算和失败恢复移进 C++。数百次小规模数组分配、Python 到本地库的逐步往返及难以控制的 GIL 竞争会污染尾延迟。编译本身也不能消除因子填充和缓存失效，验收须回到整条业务路径。

首版不同时维护第二个 Rust 核心。选择 C++ 的理由是已有 C 稀疏分解库、稠密 BLAS、向量分析器和可选 GPU 运行时可以直接组合。接口保持与宿主语言解耦。CPU 默认 QDLDL 加填充约简排序，要求上三角 CSC、准定和完整对角结构。可替代直接后端需单独检验库版本、消元稳定性和分发许可，不将通用 Cholesky 直接用于不定 KKT。因子路径用薄矩阵加 LAPACK 对称特征分解、Cholesky 和三角解。原型的宽行路径对局部块用 SuperLU，V1 有 SPD 依据才允许 Cholesky。

## 2　仓库规划与可运行范围

下表按未来独立开源仓库的相对路径列出。右列定位这份交付中可执行或可检查的对应物。`规划` 行尚未实现。代码包里的实际文件以 SHA-256 清单为准。

| 目标路径 | 责任 | 本包对应 |
|---|---|---|
| `CMakeLists.txt`、`cmake/`、`include/mdph_qp.h` | 构建选项、稀疏索引 ABI、公开句柄 | 规划，当前原生构建见 `tools/build_profile.py` |
| `core/{model,workspace,solver,status}.cpp` | 规范化、内存所有权、计时与状态机 | `mdph_qp/solver.py` |
| `core/{admm,pdhg,stopping,certificates}.cpp` | 迭代、原单位终验与射线 | ADMM、`mdph_qp/checks.py`，PDHG 规划 |
| `linalg/{csc,ordering,qdldl,factor,bordered}.cpp` | 单一线性系统接口、预处理和填充预测 | `solver.py`、`factor.py`、`bordered.py` |
| `scaling/{ruiz,recover}.cpp` | 缩放、恢复、量纲检查 | `mdph_qp/scaling.py` |
| `mdph_controller/{bounds,trend,rollback}.cpp` | 证书与试探严格分流 | `controller.py` 与可单独编译的 `core/profile.cpp` |
| `nonconvex/{inertia,lift,dc}.cpp` | 等式切空间、原乘子恢复、局部实验 | `mdph_qp/inertia.py`、`benchmarks/dc.py` |
| `python/{bindings.cpp,mdph_qp/}` | pybind11、原生 API、CVXPY | 当前 Python 包位于根目录的 `mdph_qp/` |
| `benchmarks/{portfolio,maros,run,screen,external,flow,box_path,penalty}.py` | 数据、原生对照、限时与消融 | 同名文件，含独立汇总脚本 |
| `tests/{unit,integration,regression,fuzz}/` | 单元、差分、回归和模糊 | `tests/test_*.py`，长时模糊为规划 |
| `docs/`、`results/`、`tools/` | 设计、原始证据、构建和复核 | 同名目录 |
| `.github/workflows/`、`packaging/` | 拉取请求验收、夜测、签名与分发 | 仅提供 CI 模板，正式发行为规划 |
| `README.md`、`pyproject.toml`、`LICENSE`、`NOTICE`、`CHANGELOG.md` | 使用入口、打包、许可和变更记录 | 提供入口和开发打包设置。许可和分发待作者确认 |

### 数据所有权和热路径

- 规范输入为零基 CSC、列内递增。模式键由维度、索引宽度、列指针和行号决定。可选 32/64 位构建须与排序及三角求解共享整数 ABI。检查维度乘积、分配字节、三角填充及后端索引上限。逻辑对称 P 只存上三角时，矩阵乘须补另一半，主对角只计一次。
- 计划分为不可变的 Pattern、只读的数值分解及每线程独立 Workspace。输入默认规范化后拷贝，零拷贝仅限显式不可变缓冲。数值键包括 P/A 值、缩放、罚参数、近端正则、置换和精度。结构命中不能代替数值命中。矩阵新值先在备用工作区验证，再一次切换。出现失败保留旧句柄并标记新请求失败。
- 64 字节对齐的 SoA 分开原变量、约束、影子、乘子与残差，保留当前、候选、回退三个缓冲。每个双精度状态需要 $8(n+m)$ 字节，三个状态至少 $24(n+m)$ 字节，另计稀疏矩阵、转置、置换、临时向量、因子和外部库工作区。CSC 回代受不规则访存限制，不承诺按 SIMD 宽度线性加速。
- 稠密因子列主序。多右端共享分解时优先 BLAS-3。投影、加权平方和、掩码和状态更新按连续块融合，累加用双精度分块或补偿归约，禁用会吞掉 NaN 的 fast-math。可复现档固定归约顺序、线程与指令集。pybind11 在计算期间释放 GIL，禁止并发写同一工作区。批任务外层并行时默认 BLAS 单线程，避免过度订阅。
- 线性残差在原系统计算，计划记录归一化后向误差 $\|Kt-b\|_\infty/(1+\|K\|_\infty\|t\|_\infty+\|b\|_\infty)$。异常时先用同一分解迭代精化至多两次，再重新缩放或切后端。若更改 $\sigma$，这会改变迭代映射，不能沿用上一步的证书。原系统仍需达到 KKT 阈值。数值失败不得自动移位原始 P 后返回最优。
- 记录读入、排序、数值分解、回代、投影、控制器、终验与总耗时。按实例保存峰值 RSS、因子非零元、超 2 步数、经证书支持的步数、拒绝数、重分解数及失败原因。生产 telemetry 默认不记录收益预测、资产标识或原始仓位。传输和日志队列必须限流。

## 3　Python 调用

标准三行调用。输入为已构建的 P、q、A、l、u。

```python
from mdph_qp import Solver
model = Solver().setup(P, q, A, l, u)
result = model.solve()
```

若 PSD 来自已知的因子分块但对角占优测试不通过，显式给出 `assume_psd=True`。项目内可复现实例为

```python
from benchmarks.portfolio import build
from mdph_qp import Solver

p = build(n=5000, k=20, seed=42)
s = Solver().setup(p.P, p.q, p.A, p.l, p.u, assume_psd=True,
                   backend="bordered", policy="cert",
                   eps_abs=1e-6, eps_rel=1e-6)
for t in range(250):
    if t:
        q, lo, hi = p.day(t)
        s.update(q=q, l=lo, u=hi)
    result = s.solve()
    if result.info.status != "solved":
        raise RuntimeError((t, result.info.status))
    weights = p.weights(result.x)
    # 交易前另做业务限额、舍入和执行检查。
```

直接因子接口只接受 $A=[I;B]$ 的结构，见第 02 章。用 `Solver().setup_factor(d,F,Sigma,B,q,l,u,policy="fixed")` 可复用反复线性求解。可调用 `warm_start(x=x0,y=y0)` 传入原单位原对偶状态。`trace=True` 会留存每个调用的标量诊断，批量生产默认关闭。一般对称 P 和 OSQP 使用相同的 QP 约定，但选项、状态码和异常不保证逐项兼容。

CVXPY 通过 `from mdph_qp.cvxpy_adapter import MDPH` 后调用 `problem.solve(solver=MDPH(), warm_start=True)`。详见接口附录。矩阵比较本身耗时，吞吐量基准区分原生 API 和建模层。部署时由服务层接管限时、重试、拒单和可审计的状态，不允许静默把前一日解当成当前解。

## 4　三项最可能使项目失败的风险

| 风险 | 可见征兆 | 应对与停用条件 |
|---|---|---|
| 把局部速度估计当成几何保证 | 两步残差近乎相同，斜率估计失稳，慢模态减小而快模态放大 | 默认保守曲率取零。斜率下界只来自有证明的矩阵序。试探有限次、缓存安全状态、监测非有限和回退成本。若未改善墙钟则禁用 |
| 活跃约束切换或不定方向 | 大量进出盒端点，KKT 很小仍有可行下降，乘子漂移 | 掩码触发冷却。先对等式切空间检查负曲率。驻点与全局状态分离。病态时在原单位复算、精化和复核交易限额 |
| 填充、重分解和内存流量抵消迭代节省 | 符号填充膨胀、频繁改 R、更新比求解慢、尾时延跳变 | 控制器和 R 分时切换。限制缓存、比较机会成本。固定结构时优先复用，峰值超限改结构化或矩阵自由路径。以每个合格解的总成本做上线门槛 |

## 5　成本如何落到账上

记录 $T_{250}=T_{setup}+T_{solve,0}+\sum_{j=1}^{249}(T_{update,j}+T_{solve,j})+T_{retry}$，另报外检和模型生成。若连续 10,000 天分成多个版本区间，应向每个区间收取首次构建成本。令实际计费 vCPU 秒为 C，GPU 秒为 G，内存 GiB 秒为 B，单价取合同费率。每个通过验收的解的计算成本为 $(p_c C+p_g G+p_b B+\text{固定费用})/N_{accepted}$。整机计费时只用实例费率，不能再重复计资源。实际市场收益、跟踪误差和成交质量不由 KKT 误差直接推出。本包没有云账单或真实资金组合，不能报美元收益。
