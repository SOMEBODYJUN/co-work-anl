# Weak Minty 精确预解的步长预算、覆盖与实现代价

<a id="wm-resolvent-budget"></a>

本页对应 C542。调用数与步长资源分开计量，全部保证明确完整预解纤维的覆盖和选支范围。

有限维实欧氏空间内，\(L,R>0\)，\(F\) 全域 \(L\)-Lipschitz，\(F(x^\star)=0\)，\(\|x_0-x^\star\|\le R\)，且每个 \(x\) 满足
\(\langle F(x),x-x^\star\rangle\ge-t\|F(x)\|^2\)，其中 \(t=-\rho\ge0,\ \tau=Lt\)。
一次隐式查询输入 \(p\in\mathbb R^d,\lambda>0\)，输出任意 \(y\in J_{\lambda F}(p)\) 及 \(f=F(y)=(p-y)/\lambda\)。\(\lambda=0\) 约定为一次显式查询 \(y=p,\ f=F(p)\)。两个资源分列为调用数 \(N\) 和步长平方和预算 \(B\)。本节不把一次隐式求解折算成一次显式运算。

<a id="wm-resolvent-coverage"></a>

## 全域覆盖与精确单次界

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

<a id="wm-exact-ppa"></a>

## 精确 PPA 的保证及极限

记 \(p_1=x_0,\ y_i\in J_{\lambda_iF}(p_i),\ f_i=F(y_i),\ p_{i+1}=p_i-s_i f_i,\ s_i>0\)。假定各次有输出，则
\[
 \|p_{i+1}-x^\star\|^2\le\|p_i-x^\star\|^2-
 s_i[2(\lambda_i-t)-s_i]\|f_i\|^2.
\]
这是展开平方并用全支界证明中的内积估计的结果。固定 \(\lambda,s>0\) 时，\(0<s<2(\lambda-t)\) 是此法统一保证 \(\|f_i\|\to0\) 的精确区间（以覆盖为前提）。区间外取 \(F(x)=a\,\mathrm{Rot}_\theta(x-x^\star)\)，其中 \(0<a\le L,\ at<1,\ \cos\theta=-at\)，每个 \(J_{\lambda F}\) 处处唯一，距离式取等，且 \(\|f_i\|=a\|p_i-x^\star\|/\sqrt{1+a^2(\lambda^2-2\lambda t)}\)。非零初始距离下残差不降。故无松弛 \(s=\lambda\) 要求 \(\lambda>2t\)，正松弛可至 \(\lambda>t\)。此障碍只针对该更新。

若 \(\lambda_i>t\)，取 \(s_i=\lambda_i-t\)。令 \(A=\sum_{i=1}^N(\lambda_i-t)^2\)，则
\[
 \min_{1\le i\le N}\|f_i\|^2\le R^2/A,\qquad
 \|f_N\|^2\le R^2/D(\lambda_N)^2 .
\]
前式由求和，后式由距离不增和全支界。这里末次指最后一个预解输出。可任选大步时，单次 \(p=x_0,\lambda=t+R/\epsilon\) 就保证 \(\|f\|\le\epsilon\)，前提为覆盖成立。一个步长随预算增长的例子是 \(\lambda_i=t+i/L\)，其末次平方残差至多 \(L^2R^2/N^2\)，且 \(B\) 为 \(N^3/L^2\) 阶。下节量化这项资源。

<a id="wm-budget-chain"></a>

## 任意确定性算法的混合查询下界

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

<a id="wm-budget-rate"></a>

## 资源结论

1. **固定精确步长** \(\lambda=\Lambda>t\) 且有覆盖时，最优确定性最佳查询平方残差介于
   \(R^2/[N(\Lambda+c)^2]\) 与 \(R^2/[N(\Lambda-t)^2]\) 之间。阶为 \(1/N\)。界对大步长的主常数趋于相同，未给固定 \(\Lambda\) 的精确 minimax 常数。若要求最后一次查询返回，可留一次重查预算。多支时重查未必重复同一支，此技巧只在单值预解或可另作一次显式查询时有效。
2. **可选择步长且有预算**。在 \(\tau<1\) 时，对任意 \(B\ge0\)，混合模型的最坏最佳平方残差为
   \(\Theta_\tau(R^2/(B+N/L^2))\)。下界用 (1)。若 \(\sqrt B>2t\)，单次 \(\lambda=\sqrt B\) 给 \(4R^2/B\)。另有下段独立的显式界，合用即得。具体地，若 \(\sqrt B\le2t\)，则 \(B\le4\tau^2N/L^2\)，显式界已经足够；若超过该门且大步预算支更有利，采用单次大步，否则采用显式界。若 \(BL^2/N\to\infty\) 且 \(\tau\) 固定，(1) 与全支单次界把归一化最坏值 \(B\|F\|^2/R^2\) 的 minimax 极限夹为 1，含额外输出。因此在该模型下达到 \(O(L^2R^2/N^2)\) 的预算门为 \(B=\Omega(N^2/L^2)\)，取同阶已足够。
3. **大步求解代价**。取 \(\alpha\ge0,\lambda\ge0\)。仅用 \(N\ge1\) 次点查询的确定性算法，即使可任意选查询点和额外输出，若保证 \(\|y+\lambda F(y)-x_0\|\le\alpha R\)，则在维数可取至少 \(2(N+1)\) 的最坏情形中必要地
   \[
    N+1\ge\frac{4[1+(\lambda L)^2]}{\pi^2(1+\alpha)^2}.
   \]
   证明只需取本节普通 Minty 困难子类，在其上令 \(t=0\)。全支界的同一代数计算对任意输出 \(y\) 给出 \(\|F(y)\|\le (1+\alpha)R/\sqrt{L^{-2}+\lambda^2}\)；再用混合下界的 \(B=0,h=1\) 即得。对固定 \(\alpha\) 和 \(\lambda L\to\infty\)，已需 \(\Omega((\lambda L)^2)\) 次点查询。光滑困难类取 \(c'>c\) 后令 \(c'\downarrow c\)，仍得该必要式。不声称它足以实现预解。

**显式界的独立证明。** 取 \(\gamma=(t+1/L)/2,\ q=L\gamma<1,\ d_0=\gamma-t>0\)。固定整数 \(n\ge1\) 使 \(\gamma q^n(1+q)/(1-q^{n+1})\le d_0/2\)。给定 \(p\)，从 \(z_0=p\) 做 \(z_{j+1}=p-\gamma F(z_j)\)，读出 \(f=F(z_n)\)。对 \(e=z_n+\gamma f-p\)，压缩性给 \(\|e\|\le q^n\gamma\|F(p)\|\)。又 \(\|F(p)\|\le(1+q)\|f\|+L\|e\|\)，故 \(\|e\|\le(d_0/2)\|f\|\)。于是 \(\langle p-x^\star,f\rangle\ge(d_0/2)\|f\|^2\)，更新 \(p^+=p-(d_0/2)f\) 可降距至少 \(d_0^2\|f\|^2/4\)（平方距离）。用 \(K=\lfloor N/(n+1)\rfloor\ge1\) 轮得到 \(4R^2/(Kd_0^2)\) 的最佳查询界，余下短预算直接返回 \(x_0\) 的残差至多 \(LR\)。此处固定 \(\tau\) 而非常数对 \(\tau\uparrow1\) 一致。

**范围。** 最坏情形允许维数随预算增长；没有任意点随机查询下界或固定维数渐近结论。显式线性跨度的边界平台另见[点查询相图](explicit_phase.md#wm-span-phase)。

## 独立复核与补充

[构造席](../../runs/RUN-20261226-weak-minty-acceleration/reports/constructor.md)和[反驳席](../../runs/RUN-20261226-weak-minty-acceleration/reports/adversary.md)分别重建覆盖、全支系数、球面映射、在线参数与完整三角预解，对上述原版本的维数与确定性量词完成复核。

大步求解代价的下界来自普通 Minty 困难子类。因此即使原问题参数 \(t\) 更大，在该困难族上仍可取 \(t=0\)，得到更直接的必要条件
\[
 N+1\ge\frac{L^{-2}+\lambda^2}{(\pi/(2L))^2(1+\alpha)^2}.
\]
不把这一必要条件反称为实现预解的充分算法。

[ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/file/7f44f98e5e70dea605d0c5baca231c58-Paper-Conference.pdf) 的松弛 PPA/误差校正半空间法已有收敛和方法特定的参数障碍。WMVI 平方距离展开和任意大精确步的初等单次界不单独主张新颖。本页比较的是完整 oracle、步长平方预算、全局困难族和显式实现代价的组合；外部优先性尚未确认。输入可任意选点的确定性下界，不是所有随机算法下界。

**先例核验更新。** [逐项对比](prior_comparison.md#wm-prior-comparison)确认球面前缀形式已有 LongTails 直接先例，(12) 的二次实现成本阶可由其点查询下界直接推出。自适应完整预解的平方预算、三角单值满定义、历史一致和半径结算仍需要本页的额外证明。已核来源未提供该完整两资源定理；这不证明全球优先性。本页原数学骨架未改。
