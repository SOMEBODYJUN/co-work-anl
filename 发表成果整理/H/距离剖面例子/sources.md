## 与已有定理对照

下列编号按链接所指版本给出。各文中表示松弛的符号不统一。本节用 \(\alpha\) 表示例中的外松弛，例中归一化的近端尺度为 \(1\)。

### 交替度量与近端乘子法

1. R. Tyrrell Rockafellar, [Generic linear convergence through metric subregularity in a variable-metric extension of the proximal point algorithm](https://doi.org/10.1007/s10589-023-00494-z), *Computational Optimization and Applications* **86** (2023), 1327–1346。[作者稿，2023 年 5 月 5 日](https://sites.math.washington.edu/~rtr/papers/rtr261-VariablePPA.pdf) 的定理 2.1 要求有限维、全局极大单调、零集非空、\(1\le c_k\to c_\infty\le\infty\)、正定自伴 \(B_k\)，并要求式 (2.2)–(2.3) 的相邻范数双向比较因子 \(a_k\ge1\) 满足 \(\prod a_k<\infty\)。在 (1.15a) 或 (1.16a) 的可和误差下，迭代收敛到一个零点。定理 2.2 改用 (1.15b) 或 (1.16b)，并假设极限点处度量次正则，得到极限度量下到零集距离的 Q 线性收敛。例 2 的算子非单调，交替取 \(B_k=\operatorname{diag}(1,1)\) 和 \(\operatorname{diag}(1,3)\) 时每次切换都需 \(a_k\ge\sqrt3\)，故不满足上述条件。原文 (1.9) 为近似求解预解式，未给出例中固定外松弛 \(3\) 的规则。卷号以[出版记录](https://link.springer.com/article/10.1007/s10589-023-00494-z)为准，作者稿首页误列 85。

2. Teemu Pennanen, [Local Convergence of the Proximal Point Algorithm and Multiplier Methods Without Monotonicity](https://doi.org/10.1287/moor.27.1.170.331), *Mathematics of Operations Research* **27**(1) (2002), 170–191。[作者主页第 62 项](https://sites.google.com/view/pennanen/home)链接[期刊版全文](https://drive.google.com/file/d/1BoDGArQwUJ_VTBuwQDwCEU6mAslHfFDr/view?usp=drive_link)。第 184 页引理 15 和算法 2 将近端乘子法写成原始—对偶算子 \(L\) 的近端步。定理 16 要求 \(L^{-1}\) 在 \(((0,0),(\bar x,\bar y))\) 附近有单值 \(a\)-Lipschitz 局部化，\(\inf c_k>2a\)、\(c_k\nearrow\bar c\le\infty\)，初值充分近。结论针对局部选择的迭代，原始和对偶变量线性且 Fejér 单调地收敛。第 187–188 页算法 4 与定理 19 的非线性规划情形要求强二阶充分条件、集合 \(I_1\) 的约束梯度线性无关、\(c_k\) 充分大且趋增至 \(\bar c\le\infty\)、初值充分近。例 3 的等式梯度非零，但非孤立 KKT 直线排除了逆的单值局部化，沿可行方向 \((1,0)\) 的拉格朗日 Hessian 二次型为零，强二阶充分条件也不成立。例中对两块同时作外松弛，系数 \(3\) 与该文的 \(c_k\) 作用不同。

### 预条件表示与弱 Minty 条件

3. Kristian Bredies, Enis Chenchene, Dirk A. Lorenz, Emanuele Naldi, [Degenerate Preconditioned Proximal Point Algorithms](https://doi.org/10.1137/21M1448112), *SIAM Journal on Optimization* **32**(3) (2022), 2376–2401。按 [arXiv:2109.11481v1，2021 年 9 月 23 日](https://arxiv.org/pdf/2109.11481v1)，式 (1.5)–(1.7) 和第 3 节式 (3.1)–(3.4) 分别给出 DRS 降维和 CP 预条件表示。定义 2.1 要求 \(M\succeq0\) 有界自伴且 \(T=(M+A)^{-1}M\) 全域单值。式 (2.2) 取 \(\lambda_k\in[0,2]\)、\(\sum_k\lambda_k(2-\lambda_k)=\infty\)。推论 2.10 在 \(A\) 极大单调、零集非空、\(M\) 满足上述定义、\((M+A)^{-1}\) Lipschitz 时给出 \(Tu^k\) 弱收敛，若再有 \(0<\inf\lambda_k\le\sup\lambda_k<2\)，则 \(u^k\) 也弱收敛。定理 2.14 在 \(M\) 值域闭、满足定义 2.1、\(M^{-1}A\) 为 \(M\)-单调且有解时，处理 \(M=CC^*\) 的降维变量 \(C^*u^k\)。例 4、5 直接验证了代数表示，外松弛 \(3\) 超出 (2.2) 的区间。

4. Brecht Evens, Puya Latafat, Panagiotis Patrinos, [Convergence of the Chambolle–Pock Algorithm in the Absence of Monotonicity](https://doi.org/10.1007/s10957-025-02680-x), *Journal of Optimization Theory and Applications* **206** (2025), article 7。[期刊版全文](https://ftp.esat.kuleuven.be/pub/stadius/ida/reports/25-126.pdf)，定义 1.1 式 (2)、第 2 节定理 2.1 后的受限图说明、引理 3.1、假设 II 和定理 3.1。令 \(L=K,\ \gamma=\tau_{\rm paper}=1,\ P=M,\ A=\nabla f,\ B^{-1}=\nabla g^*,\ \lambda_k=\alpha\)。假设 II 要求 \(A,B\) 外半连续、两预解式全域可解，以及固定非空集合 \(S^\star\subseteq\operatorname{zer}T_{\rm PD}\) 上、式 (8)–(10) 指定矩阵的斜弱 Minty 条件。定理 3.1 还要求步长规则 I 和松弛规则 I，后者为 \(0<\lambda_k<2(1+\bar\eta)\) 且 \(\liminf_k\lambda_k[2(1+\bar\eta)-\lambda_k]>0\)。在例 4 的可逆标量 \(L=1/2\) 和单位步长下，若有 \(V=\operatorname{diag}(\beta_P,\beta_D)\) 满足要求，则 (12)–(13) 给出
\[
 \bar\eta=\tfrac12\left(\beta_P+\beta_D-\sqrt{(\beta_P-\beta_D)^2+\beta_P\beta_D}\right).
\]
该量与本例逐步选锚的 \(\eta_{\rm in}\) 不同。本例在任何单个固定零点上都不满足假设 II.A3 的不等式。由于 \(P\) 和 \(P+T_{\rm PD}\) 均可逆，受限图仍是全图。故无从代入这个松弛规则。此结论没有排除其他度量、表示或分析。

5. Brecht Evens, Pieter Pas, Puya Latafat, Panagiotis Patrinos, [Convergence of the preconditioned proximal point method and Douglas–Rachford splitting in the absence of monotonicity](https://doi.org/10.1007/s10107-024-02182-0), *Mathematical Programming* **214** (2025), 247–301。按 [arXiv:2305.03605v2，2024 年 5 月 6 日](https://arxiv.org/pdf/2305.03605v2)，定义 2.1 要求对所有 \(s\in S^\star\) 和被检图点 \((z,r)\)，有 \(\langle r,z-s\rangle\ge r^\top Vr\)，其中 \(S^\star\) 固定非空。定义后的说明允许将图限制到 \(\operatorname{ran}((P+T)^{-1}P)\times\operatorname{ran}P\)。定理 2.4 的假设 I 另要求 \(T\) 外半连续、预解式全域、\(P\succeq0\)、\(1+\lambda_{\min}(U^\top VPU)>0\)，其中 \(U\) 为 \(\operatorname{ran}P\) 的正交基矩阵。非终止步令 \(d_k=z^k-\bar z^k\)，取 \(a_k=1+(Pd_k)^\top V(Pd_k)/(d_k^\top Pd_k)\)，要求 \(0<\lambda_k<2a_k\) 且 \(\liminf_k\lambda_k(2a_k-\lambda_k)>0\)。解集投影相同等附加条件见定理 2.4(v)，一般残差趋零不自动给出完整提升列收敛。

   引理 3.1 给出 DRS 表示。定理 3.3 要求假设 II，即 \(A,B\) 外半连续、\(J_{\gamma A},J_{\gamma B}\) 全域、原始—对偶算子在固定 \(S^\star\) 上满足 \(V=\operatorname{diag}(\beta_P I,\beta_D I)\) 的斜弱 Minty 条件、\([\beta_D]_- [\beta_P]_-<1/4\)。还要求步长 \(\gamma\) 落在式 (3.3) 的区间及上述松弛内点条件，其中 \(a=1+\beta_P/\gamma+\gamma\beta_D\)。例 5 取 \(\gamma=1,\ A=A_1,\ B=A_2\)。沿可达图点 \(\Phi(s,1)\)，残差固定而每个固定零点对应的内积都可任意负，因此假设 II.a3 失败，受限图也无济于事。仅就这一标准提升和规定的算子对作比较。

这些论文已包含变度量、近端乘子、分裂的预条件表示或大于 \(2\) 的松弛范围。例中可验证的比较是固定表示和度量时，保留同一输入投影斜率所对应的二阶项使单步估计改善。既有充分条件不适用，不代表这些迭代无法由其他方法分析。
