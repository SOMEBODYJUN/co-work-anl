# DD1 接入原生 QPALM 内层的工作量对照

把 [C455](../topics/dd2/inexact.md#dd1-observable-margin) 的内层误差门接进了 QPALM 1.3.0 的 C 求解程序。两个版本都解原始二次规划，都使用 QPALM 的半光滑 Newton 更新和同一最终 KKT 门槛。结果的强弱随负载而变。三个公开 QPLIB 模型中，一例从 39 次 Newton 更新降到 26 次，两例持平。公开 OSQP MPC 的逐步重放中，新增验收为零。162 个控制量盒约束平滑问题中，迭代计数小幅改善，单进程计时没有给出稳健的端到端收益。[QPALM 论文，§3–5 与 Algorithm 7](https://arxiv.org/abs/2010.02653) · [QPALM 1.3.0](https://kul-optec.github.io/QPALM/)

<a id="qpalm-true-graph"></a>
## 原 KKT 图到现成程序缓存

对凸 QP \(\frac12x^\top Qx+q^\top x\)，约束 \(Ax\in C\) 且 \(C\) 是盒，原 KKT 算子为
\[
 T(x,y)=(Qx+q+A^\top y,\ \partial\sigma_C(y)-Ax).
\]
给定外层中心 \((x^0,y^0)\) 及内层试探 \(x\)，程序已有
\[
 z=\Pi_C(Ax+\Sigma^{-1}y^0),\qquad y^+=y^0+\Sigma(Ax-z).
\]
投影恒等式给 \(z\in\partial\sigma_C(y^+)\)。因此 \(Y=(x,y^+)\) 的原真图值是 \(w=(Qx+q+A^\top y^+,z-Ax)\)。令 \(X=(x^0,y^0)\)、\(M=\mathrm{diag}(\gamma^{-1}I,\Sigma^{-1})\)。有
\[
 M(Y-X)+w=(\texttt{dphi},0).
\]
对固定的正定 \(M\)，同时以 \(M^{1/2}\) 作用于状态、\(M^{-1/2}\) 作用于图值，即得到单位步长的单调图。程序已有 \(\texttt{dphi}\)、\(\texttt{pri\_res}=Ax-z\) 和中心差。计算
\[
 E=\|M^{-1/2}(M(Y-X)+w)\|,\qquad s=\|M^{-1/2}w\|
\]
只需现有向量和范数，无需额外矩阵乘、投影或分解。由同一归一化图的真残差误差界 \(\ell\)，以 \(\delta=\sqrt{1+\ell^2}-\ell/\kappa>0\) 判定 \(E\le\delta s\)。每个通过者在当前度量有 C455 的 \(\kappa\) 距离因子。凸 QP 的零缺陷公式也可由旧 C283 恢复。本报告验证的是软件接入、证书开销和迭代数。[固定源码的残差函数](https://github.com/kul-optec/QPALM/blob/e373a44912b41c673f7c8b6597e6fae794e29406/QPALM/src/iteration.c#L19) · [内层退出判断](https://github.com/kul-optec/QPALM/blob/e373a44912b41c673f7c8b6597e6fae794e29406/QPALM/src/qpalm.c#L555) · [C283 的兼容条件](../canonical/unified_ppa_inexact_interfaces.md#uic-cohypo)

对公开 MPC 使用的全图界，\(Q\succ0\)、\(A\) 满行秩时，代入 \(x=Q^{-1}(w_1-q-A^\top y^+)\) 得
\[
 (AQ^{-1}A^\top)y^++z=AQ^{-1}(w_1-q)+w_2 .
\]
左侧是强单调关系。故乘子的误差由 \(\|(AQ^{-1}A^\top)^{-1}\|(\|AQ^{-1}\|\|w_1\|+\|w_2\|)\) 控制，再代回原站立性式控制 \(x\)。代码缩放这两条不等式，取非负 \(2\times2\) 系数矩阵的算子范数上界。公开 MPC 的 Hessian 下界由控制代价 \(0.1I\) 给出，上界用绝对行和。

对平滑与 QPLIB 两组 \(A=I\) 的模型，令 \(mI\preceq Q\preceq LI\)，用 \(z=x+w_2\) 修复原图点。由 \(y^+\in N_C(z),\ y_*\in N_C(x_*)\)，在 \(z\) 的站立性残差为 \(g=w_1+Qw_2\)，且 \(\|z-x_*\|_Q\le\|g\|_{Q^{-1}}\)。这给出
\[
 \|x-x_*\|\le \|w_1\|/m+(1+L/m)\|w_2\|,
 \qquad
 \|y^+-y_*\|\le (1+\sqrt{L/m})(\|w_1\|+L\|w_2\|).
\]
QPLIB 分支缩放后用该系数矩阵的 Frobenius 上界。平滑组可用更简单的同款界，将乘子行的 \(\sqrt{L/m}\) 放宽为 \(L/m\)。正式求解器若启用了默认的活动集捷径、动态度量、非凸模式或失败回退，须按实际接受关系核对。本报告的固定度量替换实验统一关闭活动集捷径，记录到的超时回退为零。MPC 的加装实验保留全部原门，故只对新接受的当步认证。

<a id="qplib-native-results"></a>
## 三个公开 QPLIB 问题

使用 QPLIB 的三个原始 CCB 文件。转换程序核验所有非对角项恰为方格图边的 \(-1\)，对每个边界点额外对角至少为缺失邻边数的一半。对边长 \(N\)，沿每条横线可写 \(u_i=u_1+\sum_{j<i}(u_{j+1}-u_j)\)。加权 Cauchy–Schwarz 得 \(|u_i|^2\le(i+1)(u_1^2/2+\sum_{j<i}(u_{j+1}-u_j)^2)\)。横线求和给一份下界 \(1/[N(N+1)]\)，竖线给另一份。故 \(m\ge 2/[N(N+1)]\)，绝对行和给 \(L\le8\)。证书使用结构上下界，未用浮点最小特征值估计。

两组锁定 \(\gamma=10^7\)、实际罚参数 \(\sigma_i=10^4\)，目标因子 \(\kappa=0.9\)，零初值、同一缩放和迭代配置。QPALM 会按初始不可行度调低罚参数，因此同时对两组补偿这个初始化比例，并验证实际参数。若在 8792 保留未经补偿的初始化，最小实际罚参数约为 5.57，当前证书无法启用，Newton 更新均为 24 次。这里的收益依赖可核的谱结构和参数。

| 公开模型 | 变量数 | Newton 更新，原规则 → DD | 外层更新，原规则 → DD | 独立 KKT 残差，原规则 → DD |
| --- | ---: | ---: | ---: | ---: |
| QPLIB_8790 | 39,204 | 53 → 53 | 5 → 1 | \(1.30\times10^{-9}\) → \(1.30\times10^{-9}\) |
| QPLIB_8792 | 15,129 | **39 → 26** | 3 → 1 | \(1.27\times10^{-9}\) → \(9.48\times10^{-11}\) |
| QPLIB_8991 | 14,400 | 78 → 78 | 5 → 1 | \(1.05\times10^{-10}\) → \(1.05\times10^{-10}\) |
| 合计 | | **170 → 157** | **13 → 3** | 三组均达到 \(10^{-8}\) |

独立 KKT 判据取站立性和盒投影互补残差的无穷范数。目标值在打印精度内相同。只测到这一类已验结构的三个模型。DD 对 8792 的单组 Newton 更新减少三分之一。整体耗时会随矩阵分解、缓存和参数变化，当前计数不足以证明普遍提速。[QPLIB 8790](https://qplib.zib.de/QPLIB_8790.html) · [QPLIB 8792](https://qplib.zib.de/QPLIB_8792.html) · [QPLIB 8991](https://qplib.zib.de/QPLIB_8991.html)

## 公开控制样例和批量筛选

OSQP 文档的 MPC 样例取原时间跨度 10 个步长，在 15 个相同输入状态上重放。消去等式动力学，保留控制量盒约束，最后重建并验证原状态约束。每个返回点离原状态边界至少 0.5235988，故当批凝聚解满足原约束。两组均为 58 次主循环、32 次外更新、26 次 Newton 更新，输出的控制量一致，最大独立 KKT 残差约为 \(8.0\times10^{-8}\)。DD 在原流程未接受的地方共做 26 次检查，11 次有正预算，最小实际缺陷比约为 1，而最大允许值为 0.23045，因而没有新增验收。这个公开算例不支持给短时域 MPC 默认启用额外检测。[OSQP MPC 原模型](https://osqp.org/docs/examples/mpc.html) · [固定输入文件](https://github.com/osqp/osqp/blob/1572ae068e9ce9ca723cf8223548ade1ff7acc29/docs/examples/mpc.rst)

可控平滑组是盒约束的轨迹平滑，\(Q=I+\beta D^\top D\)，\(D\) 为一阶差分。扫维数 64、256、1024，平滑权重 0.2、1、5，罚参数 20、100，另有 3 个参考幅度与 3 个种子。固定 \(\gamma=100,\ \kappa=0.9\)。每个案例用新进程按 AB/BA 交替运行七次。全 162 组的 Newton 更新为 2796 → 2752，外更新 1656 → 1441。108 组有正证书余量，Newton 更新 1665 → 1621，55 组减少、40 组持平、13 组增加。54 组的谱界太粗，按原门运行。全批最大 KKT 残差约 \(9.953\times10^{-9}\)，配对求解时间中位比接近 1。这里的收益主要来自减少过早外更新，两个内层门都未新增原规则拒绝的候选。最合适的工程后续是公开模型中确有多次内层更新、谱界可廉价核验的子类，同时保留 MPC 这个无收益对照。

## 复算

基于 QPALM e373a44912b41c673f7c8b6597e6fae794e29406、LADEL ba37f56684ff916c3a70ac0df925c0a6e6d11150、GCC 14.2.0 和 SuiteSparse AMD，在 Linux/AMD EPYC 9V74 用 binary64 运行。Python 3.12.16，公开 MPC 另用 NumPy 2.3.5、SciPy 1.17.0。QPLIB 三份数据取各官网页面的 qplib 格式，脚本核 SHA-256。公开模型无随机种子。源文件补丁、构建、输入转换及检查均在此分支。[复算目录](../code/qpalm_dd)

~~~sh
bash research/code/qpalm_dd/build.sh "$qpalm_checkout" "$build_dir"
OPENBLAS_NUM_THREADS=1 python3 research/code/qpalm_dd/replay.py "$osqp_mpc_file" "$build_dir"
python3 research/code/qpalm_dd/qplib.py "$build_dir" "$qplib_8790" "$qplib_8792" "$qplib_8991"
python3 research/code/qpalm_dd/sweep.py --binary "$build_dir/sweep_probe" --output "$build_dir/sweep-results.json"
~~~
