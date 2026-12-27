# 精确预解的步长预算、覆盖与查询下界

**迁移者 v1 · candidate**　以下推导使用 [SPEC v1](../SPEC.md)。有限维实欧氏空间内，\(L,R>0\)，\(F\) 全域 \(L\)-Lipschitz，\(F(x^\star)=0\)，\(\|x_0-x^\star\|\le R\)，且每个 \(x\) 满足
\(\langle F(x),x-x^\star\rangle\ge-t\|F(x)\|^2\)，其中 \(t=-\rho\ge0,\ \tau=Lt\)。
一次隐式查询输入 \(p,\lambda>0\)，输出任意 \(y\in J_{\lambda F}(p)\) 及 \(f=F(y)=(p-y)/\lambda\)。\(\lambda=0\) 约定为一次显式查询 \(y=p,\ f=F(p)\)。两个资源分列为调用数 \(N\) 和步长平方和预算 \(B\)。本节不把一次隐式求解折算成一次显式运算。

## I. 全域覆盖与精确单次界

设 \(H_\lambda=I+\lambda F\)。对下表中每个有全域覆盖保证的区间，每个 \(p\) 和每一支均有
\[
 D(\lambda)\|F(y)\|\le\|p-x^\star\|.
\]

| 类与步长 | 全域覆盖 | 最大统一系数 \(D(\lambda)\) |
|---|---|---|
| \(\tau<1,\ \lambda\ge0\) | 有 | \(\sqrt{L^{-2}+\lambda^2-2\lambda t}\) |
| \(\tau\ge1,\ 0\le\lambda<1/L\) | 有 | \(1/L-\lambda\) |
| \(\tau\ge1,\ 1/L\le\lambda\le t\) | 光滑类亦无统一保证 | 不能保证正系数 |
| \(\tau\ge1,\ \lambda>t\) | 在 \(x^\star\) 可微时有，一般 Lipschitz 类无保证 | \(\lambda-t\)，对存在的每一支成立 |

**证明。** 令 \(u=y-x^\star,\ f=F(y),\ h=u+\lambda f\)。展开得
\(\|h\|^2\ge \|u\|^2+(\lambda^2-2\lambda t)\|f\|^2\)，且 \(\|f\|\le L\|u\|\)。第一行还给
\(\|h\|^2\ge(1-\tau^2)\|u\|^2\)，对同伦 \(H_s,\ 0\le s\le\lambda\) 一致。在以 \(x^\star\) 为心、半径大于 \(\|p-x^\star\|/\sqrt{1-\tau^2}\) 的球上，\(H_s-p\) 的 Brouwer 度恒为 1，故有原像。平面 \(F(y)=L\,\mathrm{Rot}_\theta u\)，\(\cos\theta=-\tau\) 处处取等。第二行由反三角不等式和 \(y\mapsto p-\lambda F(y)\) 的压缩性得出，\(F=-Lu\) 取等。第三行取 \(F=-u/\lambda\)，则 \(H_\lambda\equiv x^\star\)。

第四行由 \(\langle h,f\rangle\ge(\lambda-t)\|f\|^2\) 得出，\(F=-u/t\) 取等。又
\(\|h\|\ge(\lambda-t)\|u\|/(2\lambda-t)\)。
故 \(H_\lambda^{-1}(x^\star)=\{x^\star\}\)，若在该点可微，则导数有同一下界，因而可逆。小球上与导数线性同伦给局部度 \(\pm1\)。扩大到半径大于 \((2\lambda-t)\|p-x^\star\|/(\lambda-t)\) 的球，边界像避开整条 \([x^\star,p]\)，由度的切除性和同伦不变性得覆盖。无可微性时，一维 \(F(x)=L|x|,\ x^\star=0\) 满足条件，所有 \(\lambda\ge1/L\) 均漏掉负输入。此处调用有限维 Brouwer 度的归一化、切除、同伦不变及非零度蕴含存在这四项标准性质。

全类统一单值门为 \(\lambda<1/L\)。反例取一维 \(F(x)=(1-|x-2|)_+/\lambda\) 与支撑在 \((-1/4,1/4)\) 的光滑非负偶概率密度卷积。所得 \(F\) 满足普通 Minty 条件，\(x^\star=0\)，\(\mathrm{Lip}(F)\le1/\lambda\)，而 \(H_\lambda=3\) 在 \([9/4,11/4]\) 上恒成立。以上锐性只指给定一次查询的全支不等式。

## II. 精确 PPA 的保证及极限

记 \(p_1=x_0,\ y_i\in J_{\lambda_iF}(p_i),\ f_i=F(y_i),\ p_{i+1}=p_i-s_i f_i,\ s_i>0\)。假定各次有输出，则
\[
 \|p_{i+1}-x^\star\|^2\le\|p_i-x^\star\|^2-
 s_i[2(\lambda_i-t)-s_i]\|f_i\|^2.
\]
这是展开平方并用 I 中内积界的结果。固定 \(\lambda,s>0\) 时，\(0<s<2(\lambda-t)\) 是此法统一保证 \(\|f_i\|\to0\) 的精确区间（以覆盖为前提）。区间外取 \(F(x)=a\,\mathrm{Rot}_\theta(x-x^\star)\)，其中 \(0<a\le L,\ at<1,\ \cos\theta=-at\)，每个 \(J_{\lambda F}\) 处处唯一，距离式取等，且 \(\|f_i\|=a\|p_i-x^\star\|/\sqrt{1+a^2(\lambda^2-2\lambda t)}\)。非零初始距离下残差不降。故无松弛 \(s=\lambda\) 要求 \(\lambda>2t\)，正松弛可至 \(\lambda>t\)。此障碍只针对该更新。

若 \(\lambda_i>t\)，取 \(s_i=\lambda_i-t\)。令 \(A=\sum_{i=1}^N(\lambda_i-t)^2\)，则
\[
 \min_{1\le i\le N}\|f_i\|^2\le R^2/A,\qquad
 \|f_N\|^2\le R^2/D(\lambda_N)^2 .
\]
前式由求和，后式由距离不增和 I。这里末次指最后一个预解输出。可任选大步时，单次 \(p=x_0,\lambda=t+R/\epsilon\) 就保证 \(\|f\|\le\epsilon\)，前提为覆盖成立。一个步长随预算增长的例子是 \(\lambda_i=t+i/L\)，其末次平方残差至多 \(L^2R^2/N^2\)，且 \(B\) 为 \(N^3/L^2\) 阶。下节量化这项资源。

## III. 任意确定性算法的混合查询下界

设至多 \(N\ge1\) 次查询，\(\lambda_i\ge0\) 可自适应，但 \(\sum_i\lambda_i^2\le B\)。若只规定 \(\lambda_i\le\Lambda\)，可置 \(B=N\Lambda^2\)。设 \(h=0\) 表示只考察每个查询输出 \(y_i\)，\(h=1\) 表示还考察一个完全任意的额外输出 \(\widehat x\)。令 \(m=N+h,\ c=\pi/(2L)\)。

**定理。** 维数 \(d\ge2m\) 时，每个确定性算法，即使可在任意点查询、可获得完整预解纤维，也存在全局 \(L\)-Lipschitz、普通 Minty 且所有正步长预解单值满定义的实例，使所有所考察点同时满足
\[
 \|F(\cdot)\|^2\ \ge\
 \frac{R^2}{(\sqrt B+c\sqrt N)^2+h c^2}.                       \tag{1}
\]
光滑类中任取 \(c'>c\) 替代 \(c\) 成立，因而最坏值上确界仍有 (1)。查询点与额外输出都服从线性张成限制时只需 \(d=m\)。这涵盖确定性的锚定、Halpern 与多步法，无随机算法断言。

**证明。** 平移使 \(x_0=0\)。置 \(\delta=R/\sqrt{(\sqrt B+c\sqrt N)^2+h c^2}\)，取 \(m\) 个正交单位方向组成列矩阵 \(U\)，角度函数的参数为 \(a_i=\lambda_i\delta,\ b_i=a_i+c\delta\)，额外坐标规定 \(\lambda_{N+1}=0\)。若提前停机，用零步长空位补足。于是
\[
 \|b\|^2=\delta^2\sum_{i=1}^m(\lambda_i+c)^2
 \le\delta^2[B+2c\sqrt{NB}+mc^2]=R^2.
\]
令 \(\theta_i(r)=\min(\pi/2,\max(0,L(r-a_i)/\delta))\)。光滑版改用 \(c'>c\)，将宽度为 \(c\delta\) 的同斜率折线平移到 \([a_i,b_i]\) 中央，再用支撑半径小于 \((c'-c)\delta/2\) 的光滑概率密度卷积。两版均从 0 单调升至 \(\pi/2\)，在 \(r\le a_i\) 与 \(r\ge b_i\) 恒定，Lipschitz 常数不超过 \(L/\delta\)。

写 \(z=U^\top x,\ q_i=\theta_i(z_i)\)，定义
\[
 w_i(q)=\cos q_i\prod_{j<i}\sin q_j,\qquad
 F(x)=-\delta U w(q),\qquad x^\star=Ub .
\]
\(F(x^\star)=0\)。因 \(w_i\ge0\) 且正权必有 \(z_i<b_i\)，锚定内积逐项非负。补一维 \(w_{m+1}=\prod_{j=1}^m\sin q_j\)。所得球面映射 \(W_m=(\cos q_1,\sin q_1 W_{m-1})\)，\(W_0=1\)，递推给 \(\|W_m\|=1\)。由 \(W_{m-1}\) 与自身每个偏导正交，归纳得 \(DW_m\) 各列正交，第 \(i\) 列长度为 \(\prod_{j<i}\sin q_j\le1\)。故删去末维后仍为 1-Lipschitz，复合坐标角度图与等距嵌入得 \(\mathrm{Lip}(F)\le L\)。一旦任意坐标 \(z_i\le a_i\)，末维为零，故 \(\|F(x)\|=\delta\)。

在任意查询 \((p,\lambda)\) 的预解方程中，\(U^\perp\) 分量照抄 \(p\)。依次解
\[
 z_j-\lambda\delta P_j\cos\theta_j(z_j)=(U^\top p)_j,\qquad
 P_j=\prod_{\ell<j}\sin\theta_\ell(z_\ell).
\]
给定前缀后左边严格递增且值域为实线，故完整纤维为单点。若第 \(i\) 次输入与 \(U\) 的第 \(i\) 列正交，则其第 \(i\) 个解坐标 \(z_i\le\lambda_i\delta=a_i\)，于是所有 \(j>i\) 的权重为零。返回值只依赖前 \(i\) 列及前 \(i\) 个角度函数，且残差恰为 \(\delta\)。

现在按算法给出的 \((p_i,\lambda_i)\) 依次确定第 \(i\) 列，选它与已定列和 \(p_1,\ldots,p_i\) 全部正交，至多 \(2i-1\) 个约束。只在此时确定 \(a_i,b_i\)，按上式回答。可把算法在每个历史上的步长截到未用预算，这不改变任何合法运行。若 \(h=1\)，最后再选一列与所有已定列、查询输入及 \(\widehat x\) 正交，至多 \(2N+1\) 个约束。早停时先把未用查询输入补零。所得一个固定 \(F\) 精确复现全过程。额外输出的末坐标为零，故也取等。在线性张成模型直接取标准基，归纳每次输入只含此前坐标即可。证毕。

该族能破坏任意有限的全点对共单调常数。\(m\ge2\) 时取前两坐标 \((a_1,-M)\) 与 \((b_1,0)\)，其余相同。两函数值分别为 \(-\delta U_1,-\delta U_2\)，差内积为 \(\delta(b_1-a_1-M)\)，平方范数差量 \(\|F(x)-F(y)\|^2=2\delta^2\)。令 \(M\to\infty\) 即得。

## IV. 资源结论

1. **固定精确步长** \(\lambda=\Lambda>t\) 且有覆盖时，最优确定性最佳查询平方残差介于
   \(R^2/[N(\Lambda+c)^2]\) 与 \(R^2/[N(\Lambda-t)^2]\) 之间。阶为 \(1/N\)。界对大步长的主常数趋于相同，未给固定 \(\Lambda\) 的精确 minimax 常数。若要求最后一次查询返回，可留一次重查预算。多支时重查未必重复同一支，此技巧只在单值预解或可另作一次显式查询时有效。
2. **可选择步长且有预算**。在 \(\tau<1\) 时，对任意 \(B\ge0\)，混合模型的最坏最佳平方残差为
   \(\Theta_\tau(R^2/(B+N/L^2))\)。下界用 (1)。若 \(\sqrt B>2t\)，单次 \(\lambda=\sqrt B\) 给 \(4R^2/B\)。另有下段独立的显式界，合用即得。若 \(BL^2/N\to\infty\) 且 \(\tau\) 固定，(1) 与 I 的单次界把归一化最坏值 \(B\|F\|^2/R^2\) 的 minimax 极限夹为 1，含额外输出。因此在该模型下达到 \(O(L^2R^2/N^2)\) 的预算门为 \(B=\Omega(N^2/L^2)\)，取同阶已足够。
3. **大步求解代价**。仅用 \(N\) 次点查询，若保证输出 \(y\) 满足 \(\|y+\lambda F(y)-x_0\|\le\alpha R\)，则由 I 和 (1) 的 \(B=0,h=1\) 情形必有
   \[
    N+1\ge \frac{D(\lambda)^2}{c^2(1+\alpha)^2}.
   \]
   对固定 \(\alpha,\tau\) 且 \(\lambda L\to\infty\) 已需 \(\Omega((\lambda L)^2)\) 次点查询。此必要条件只用光滑单支困难族，不声称它足以实现预解。

**显式界的独立证明。** 取 \(\gamma=(t+1/L)/2,\ q=L\gamma<1,\ d_0=\gamma-t>0\)。固定整数 \(n\ge1\) 使 \(\gamma q^n(1+q)/(1-q^{n+1})\le d_0/2\)。给定 \(p\)，从 \(z_0=p\) 做 \(z_{j+1}=p-\gamma F(z_j)\)，读出 \(f=F(z_n)\)。对 \(e=z_n+\gamma f-p\)，压缩性给 \(\|e\|\le q^n\gamma\|F(p)\|\)。又 \(\|F(p)\|\le(1+q)\|f\|+L\|e\|\)，故 \(\|e\|\le(d_0/2)\|f\|\)。于是 \(\langle p-x^\star,f\rangle\ge(d_0/2)\|f\|^2\)，更新 \(p^+=p-(d_0/2)f\) 可降距至少 \(d_0^2\|f\|^2/4\)（平方距离）。用 \(K=\lfloor N/(n+1)\rfloor\ge1\) 轮得到 \(4R^2/(Kd_0^2)\) 的最佳查询界，余下短预算直接返回 \(x_0\) 的残差至多 \(LR\)。此处固定 \(\tau\) 而非常数对 \(\tau\uparrow1\) 一致。

**边界与下一核验。** 结论按最坏情形允许维数随预算增长，未给随机查询下界、固定维数结论或点查询在 \(\tau\ge1\) 的门。下一步独立重构角度映射、三角纤维与预算自适应次序。

## V. 复算与独立复核补记

**IV.3 的统一写法。** 困难族本身满足 \(t=0\)。即使输入合同给了更大的 \(t\)，仍可只在该族上用 \(D_0(\lambda)=\sqrt{L^{-2}+\lambda^2}\)。故点查询实现式可加强为
\[
 N+1\ \ge\ \frac{4[1+(\lambda L)^2]}{\pi^2(1+\alpha)^2}
\]
且无须在一般 Lipschitz 类上预设每个大步都有覆盖。

**数值复算。** 从仓库根目录运行 `python3 research/code/weak_minty_acceleration/implicit/check_spherical.py`。使用[脚本](../../../code/weak_minty_acceleration/implicit/check_spherical.py)中的标准基、折线角度和 \(\lambda_i=\Lambda=1.6\)。\(\Lambda L=2.72>1\)，三角求解按坐标二分，在平坦段直接取端点。每次输入前 \(i-1\) 个坐标在各自角度过渡区间内，其余取零。输出向量和函数值均核对未暴露的尾部。下表每行依次报告调用数、额外输出标志、\(\delta\)、最大完整方程误差、最大范数与 \(\delta\) 的偏差、尾部误差、半径误差、预算误差、最小锚点内积、采样 Jacobian 最大谱范数、与中心差分的最大谱范数差。中心差分步长是过渡区间宽的 \(10^{-5}\)，舍去跨折点的差分。采样只检验有限实例，全局 Lipschitz 性来自 III 的解析证明。

```text
Python 3.12.16, NumPy 2.3.5, float64
L=1.7 R=1.25 cap=1.6 seed=20261226 samples/case=512
N h delta eq_err residual_err tail radius_err budget_err min_inner max_J fd_err
2 0 3.501919e-01 2.220446e-16 0.000000e+00 0.000000e+00 2.220446e-16 0.000000e+00 0.000000e+00 1.700000e+00 1.136891e-10
2 1 3.390174e-01 0.000000e+00 0.000000e+00 0.000000e+00 0.000000e+00 0.000000e+00 0.000000e+00 1.700000e+00 7.709366e-11
3 0 2.859304e-01 0.000000e+00 5.551115e-17 0.000000e+00 0.000000e+00 0.000000e+00 0.000000e+00 1.700000e+00 8.086067e-11
3 1 2.797501e-01 1.665335e-16 5.551115e-17 0.000000e+00 0.000000e+00 0.000000e+00 0.000000e+00 1.700000e+00 1.157992e-10
4 0 2.476230e-01 4.710277e-16 2.775558e-17 0.000000e+00 0.000000e+00 0.000000e+00 0.000000e+00 1.700000e+00 9.819247e-11
4 1 2.435762e-01 5.087681e-16 0.000000e+00 0.000000e+00 4.440892e-16 0.000000e+00 0.000000e+00 1.700000e+00 7.636203e-11
5 0 2.214808e-01 4.041273e-16 2.775558e-17 0.000000e+00 0.000000e+00 0.000000e+00 0.000000e+00 1.700000e+00 7.034937e-11
5 1 2.185709e-01 3.510833e-16 2.775558e-17 0.000000e+00 0.000000e+00 0.000000e+00 0.000000e+00 1.700000e+00 1.062685e-10
PASS, atol=2e-13, fd_atol=1e-08 (finite checks only)
```

**对构造席 v1.1 的复核。** [U1](constructor.md#wm-ogda-positive) 的配方中 \(e_k\) 的平方系数为 \(-(1-a^2)/a\)，消去混合项后 \(g_k\) 的平方系数为 \(-2s(a-\tau)+s^2(1+a)/(1-a)=-s(a-\tau)\)。[U2](constructor.md#wm-ogda-correction) 使用当步 \(w=y_k-x_*,g=g_k,h=g_{k-1}\)。消去 \(h\) 时二次项系数为 \((1-b)a^2+b-sa=a^2\)，由当前两条约束得余项至少 \(b[2(1-b)u-s]\|g\|^2/a=bu\|g\|^2/a\)。递降式中 \(2\langle g,g-h\rangle=\|g\|^2-\|h\|^2+\|g-h\|^2\)，所以差分系数 \(sa-bD=0\)，剩余 \(-2(1-b)su+s^2=-su\)。初值 \(V_0\le R^2\)，末端 \(g_N\) 只出现在证明中。参数 \(a=(2+\tau)/3\) 给 \(2ua/D=4a/(1+a)<2\)。由此确认修正版 \(27/4\) 的上界适用于均值与最佳已查点。原始末次速率不能从均值推出。

## VI. 一手文献的定义与结论范围

下表记录正文命题及变量换算，I–IV 的证明不依赖下表结论。

| 来源与定位 | 与本问题的对应 |
|---|---|
| [Lee–Kim，arXiv:2106.02326v3](https://arxiv.org/pdf/2106.02326v3)，定理 4.1 式 (3) | FEG 需要全点对 \(\rho\)-共单调，\(\rho>-1/(2L)\)。末次平方残差至多 \(4R^2/[(1/L+2\rho)^2k^2]\)。III 的锚定族不满足该全点对假设。 |
| [Diakonikolas–Daskalakis–Jordan，AISTATS 2021](https://proceedings.mlr.press/v130/diakonikolas21a/diakonikolas21a.pdf)，假设 1、定理 3.2 | 原文系数为 \(-\rho_D/2\)，故 \(\rho_D=2t\)。EG+ 所列参数给 \(\tau<1/8\)，\(k+1\) 个预测点的平均、最佳及均匀随机点期望平方残差上界 \(8L^2R^2/[(1-8\tau)(k+1)]\)。 |
| [Pethick 等，ICLR 2022，arXiv:2302.09831v1](https://arxiv.org/pdf/2302.09831v1)，推论 3.2 式 (3.3)、定理 3.4 | \(A=0\) 时 \(H\bar z^k-Hz^k=-\gamma F(\bar z^k)\)。取 \(\gamma=1/L,\delta=-t,\bar\alpha=(1-2\tau)/2\)，得到 \(\tau<1/2\) 时 \(4L^2R^2/[(1-2\tau)^2(m+1)]\) 的最佳预测点界。定理 3.4 约束固定参数 EG+。 |
| [Böhm，arXiv:2201.12247v3](https://arxiv.org/pdf/2201.12247v3)，第 4 页、算法 1、定理 A.1 式 (11) | 第 4 页明确提出弱 Minty 加速问题。其 \(\rho_B=2t\)，令算法步长 \(a_B=a/L\)，\(\lambda_B\gamma=(a+\tau)/a,\ \gamma=(a-\tau)(1-a)/[a(1+a)]\)，则式 (11) 取等，且 \(a_B\lambda_B\gamma>\rho_B\)，覆盖 \(0<\tau<a<1\)。普通 Minty 可放宽为任意小正 \(t\)。其初始化 \(u_{-1}=u_0\) 与 U1 的虚拟零不同。原文式 (12) 的差分项按算法 1 应为 \(-a_B(g_k-g_{k-1})\)，平方后乘 \(\lambda_B\) 即为式 (13)。 |
| [Pethick–Mavrothalassitis–Cevher，ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/file/7f44f98e5e70dea605d0c5baca231c58-Paper-Conference.pdf)，定理 6.1、推论 6.3、定理 8.1 | \(A=0\)，固定可行参数与常数松弛，\(\tau<1\) 时含内迭代的最佳平方残差为 \(O_\tau(L^2R^2/N)\)。式中精度指平方残差。定理 8.1 是精确松弛 PPA 特定递推的阈值，II 用平面线性场重构了固定步长的相应界。 |
| [Tran-Dinh–Nguyen-Trung，arXiv:2501.04585v2](https://arxiv.org/pdf/2501.04585v2)，§2.1(a)、定理 4.1(i) 式 (35) | co-hypomonotone 使用全图点对。取 \(T=0,\ \kappa=\hat\kappa=0\) 时需 \(2t\le\beta<\eta\le1/L\)，末次平方残差上界 \(R_0^2/(k+\nu-1)^2\)。第 7 页的开放问题是扩展至 past-extragradient 等方法。 |

**公开但未完整核证的下界。** LongTails 的 [EuclideanWeakMinty](https://github.com/k3nfalt/longtails/blob/main/LongTails/Setups/EuclideanWeakMinty.lean) 与 [FiniteDimensionalWeakMinty](https://github.com/k3nfalt/longtails/blob/main/LongTails/Setups/FiniteDimensionalWeakMinty.lean) 用任意点精确查询与期望范数误差 \(\epsilon\)，参数 \(0\le\tau\le1/20\)。记 \(T=LR/\epsilon\)。公开的 [EuclideanWeakMintyLowerBound](https://github.com/k3nfalt/longtails/blob/main/LongTails/Theorems/EuclideanWeakMintyLowerBound.lean) 定理入口写出预算 \(\lfloor\min\{(T/28)^2,(d/257)^{1/3}\}\rfloor\)，其中 \(T\ge28,d\ge257\)。[DimensionAdaptiveMintyLowerBound](https://github.com/k3nfalt/longtails/blob/main/LongTails/Theorems/DimensionAdaptiveMintyLowerBound.lean) 的预算为 \(\lfloor d\log(1+T^2/d)/2^{22}\rfloor+1\)，其中 \(T>1,d\ge1\)。这是动态分支上未发表的公开声明，仅核了规格和定理入口。未完整读取依赖证明、检查公理或重跑 Lean。既不导入为已证随机下界，也不据此主张本文结果首创。
