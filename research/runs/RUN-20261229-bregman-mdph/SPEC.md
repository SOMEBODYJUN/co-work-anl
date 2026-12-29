# RUN-20261229-bregman-mdph

主问题：在保留原 1D MDPH 定义和归一化的前提下，研究对偶直线左 Bregman 剖面 B 与原直线右剖面 R 的精确微积分、双支收缩、静态曲率和原生算法收益。作者指定三席 gpt-6.3-astra/max 独立推导并交叉反驳。

## 对象与任务

有限维 Legendre 核 h，D_h(a,b)=h(a)−h(b)−〈∇h(b),a−b〉。
x(t)=∇h*(∇h(y)+tη)，B(t)=inf_{z∈S}[D_h(z,y)−t〈η,z−y〉]。
R(t)=inf_{z∈S}[D_h(y,z)−t〈∇h(z)−∇h(y),v〉]。
必须核成立域、有限性、投影存在与单侧导数。二次核的归一化映射须逐式相同。

A：基础微积分、投影漂移、凸/相对 prox-regular 集的前向静态曲率、非欧 energy/root 双支和超松弛。
B：逐式核对 Lee–Kim arXiv:2105.15042v3、Laude–Patrinos arXiv:2312.09834v4、Themelis–Patrinos2020 DRS/ADMM、非凸 BADMM，以及 arXiv:2610.18560v1 harmonic games 的算法、假设、参数、残差和量词。同条件先恢复，再核实能否严格改善。
C：Shannon 单纯形、Burg 正象限、径向四次核 h=||x||⁴/4+||x||²/2；精确符号与高精度复算，核心恒等式误差<1e-14。检验单点、曲面法向、对偶域、普通 MWU 与乐观法的区别。

## 允许假设与验收

HYP-001：每个算法独立证明预解存在、域内可行性与局部不变窗。
HYP-002：正曲率只能由模型数据、核 Hessian、可行切向/曲率或原图统一条件预先验证；不能把沿未知轨迹的余项非负当结论。
HYP-003：任何比较保持同一算法、oracle、初始化、假设类与残差。额外假设、局部而非全局、显示公式改进而非全球最优均明示。

排除方向：KL、AMR_p、静态常数矩阵K、固定锚平均类、Asplund–Fitzpatrick零点切片、原直线左剖面。原理论文件和旧任务仅为来源，不自动提升新结论。

旧轮资产：[原 1D 规范入口](../../topics/common_structure/ppa_distance_profile.md)、[前轮母体裁决](../RUN-20261227-mdph-mother-object/DECISION.md)、[定义保真第二轮](../RUN-20261227-mdph-mother-object/round2/DECISION.md)。

输出：完整证明、同量词表、三核实际数据、可复现程序、失败反例和未闭义务。若某项全面恢复或全面超越为假，必须给反例/明确断点，不虚报任务完成。三个独立报告形成后再交叉复核；主代理统一提交推送。
