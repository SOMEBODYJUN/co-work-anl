# Minty 下界、公开源码与本论文的精确边界

<a id="wm-prior-comparison"></a>

本节给出固定版本一手来源的逐项比较。检索覆盖下表所列来源，未声称穷尽所有公开与未公开材料。比较对象为 [C541](explicit_phase.md#wm-span-phase) 与 [C542](resolvent_budget.md#wm-resolvent-budget) 在 `90245cb` 的陈述。记 \(t=-\rho\ge0,\ \tau=tL,\ \delta=1-\tau,\ T=LR/\epsilon\)。本节 \(\epsilon\) 一律是**范数**容差，\(N\) 是实际调用数。下界若给出期望范数门槛，则任何可测且满足 \(\mathbb E\|F(\widehat x)\|^2\le\epsilon^2\) 的输出都会由 Cauchy–Schwarz 达到该门槛。因此失败也排除期望平方保证。反向换算不成立。

**结论。** 公开源码已经给出普通 Minty 的任意点随机下界、全亚临界区间的单调用负项记忆势，以及更强的 \(O(1/(\delta N))\) 点值上界。固定参数下的平方残差阶、普通 Minty 无法普遍加速、星余强制下界的阶和大步近似预解的二次代价阶均不可声称首创。下表把逐字对应的定理、可直接推得的结果与需要另作构造的部分分开。没有检索命中不能证明全球优先性。

| 锁定结果 | 最接近的公开证明及准确资源 | 可支持的差异 |
|---|---|---|
| C541，全域点查询、最佳已查或自由跨度输出，固定 \(0\le\tau<1\) 的 \(\Theta_\tau(L^2R^2/N)\) | LT1、LT2 下界允许随机任意点和任意额外输出，实例满足 \(t=0\)。上界可配 Böhm、Pethick 等或 LT3。 | 已有下界对每个更大 \(\tau\) 都适用。向该参数的算法硬编码公开参数即可。对某个最佳已查点的下界通过输出该点获得。随机算法的期望下界不等于所有样本路径同时失败。 |
| C541，唯一零点、\(\langle F,x-x_*\rangle\ge \|F\|^2/L\) 的全域截断链，跨度 \(d=N\) 或 \(N+1\)，平方常数 \(1/4\) | LT1 的投影链已隐含星余强制。LT2 的满维球面族还给唯一零点，改取等中心就有 \(4/\pi^2>1/4\) 的跨度常数，角度平滑仍成立。 | C541 的门宽截断、仿射区每列只出现一次和卷积证明是不同实现。星条件、唯一零、光滑变体及 \(1/N\) 阶都不能据此单列为全新障碍。 |
| C541，\(\tau\ge\cos(\pi/d)\) 的精确平台 \(L^2R^2\)，特别是 \(\tau\ge1\) | LT1、LT2 下界不随 \(\tau\) 增强。方法失败例没有全跨度量词。 | GMRES 完全停滞的经典伴随矩阵已直接给出同一移位；取适当相位、计算最小实部并用初点上界，即得有限预算平台。未见原文用 WMVI minimax 语言陈述该式。 |
| C541 的 WM-U2，\(27/(4\delta^2N)\) | LT3 同为 OGDA 型、初始记忆零、势含上一残差负项，归一化均值界 \(8/(\delta^2 N)\)。LT4 仅点值即达 \(O(1/(\delta N))\)。 | 参数和数值系数不同，\(27/4<8\)；比较仅限指定记忆法及证书，不能把 \(\delta^{-2}\) 称为目前最优联合上界。 |
| C542，自适应 \(\lambda_i\ge0,\ \sum_i\lambda_i^2\le B\)，任意确定性混合查询，\(h\in\{0,1\}\)，\(d\ge2(N+h)\) | LT2 已有球面前缀遮蔽。该先例只返回 \(F(x)\)，没有按历史选 \(\lambda_i\) 后请求完整预解的接口。 | 值得区分的部分是按步长在线选择饱和区、三角求逆及单值满定义、全部历史一致和半径结算。这些步骤给 \(R^2/[(\sqrt B+c\sqrt N)^2+hc^2]\)，\(c=\pi/(2L)\)，从而固定 \(\tau<1\) 时有 \(\Theta_\tau(R^2/(B+N/L^2))\) 及大预算主常数 1。已核来源未提供这个完整预算定理。 |
| C542，大步近似方程 \(\|y+\lambda F(y)-x_0\|\le\alpha R\) 的点查询必要成本 | 对任何普通 Minty 实例，该条件蕴含 \(\|F(y)\|\le (1+\alpha)R/\sqrt{L^{-2}+\lambda^2}\)。将此容差代入 LT1 或 LT2，已得固定 \(\alpha\) 下 \(\Omega((\lambda L)^2)\)。 | 同阶为直接推论。C542 给出明确维数、\(N+1\ge 4(1+(\lambda L)^2)/[\pi^2(1+\alpha)^2]\) 与光滑单支见证。点查询这一推论不能反推混合查询下界。 |

### LongTails 的固定版本与计算范围

[Tyurin、Pham、Khrulkov、Oseledets，arXiv:2611.13872v1](https://arxiv.org/pdf/2611.13872v1) 的日期为 2026-11-10，表 53 和表 67 涉及非欧与二阶上界。以下四项应引用**后来的源码**。[固定树](https://github.com/k3nfalt/longtails/tree/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a) 对应提交时间 2026-12-25 13:38:29 UTC。[取证记录](../../runs/RUN-20261226-weak-minty-acceleration/artifacts/longtails-v2.json) 给出归档 SHA-256、Git 树、核心 blob、导入闭包摘要与按路径查得的历史。两份下界核心由 GitHub Contents API 与该归档交叉核过。核心入口 LT1–LT4 递归覆盖 58 个仓内模块及 51 个直接外部 Mathlib 导入。再计两个配套上界和三项有关下界，共 158 个仓内模块及 86 个外部导入。仓内闭包的文本扫描未命中 axiom、sorry、admit、native_decide 等词，扫描本身不验证类型或传递公理。

[执行模板](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/TemplateLowerBound.lean) 使用严格 \(N<\text{budget}\)。[12 月 16 日的接口变更](https://github.com/k3nfalt/longtails/commit/441214c6b8fa37c681810e1523758554d50408c3) 保留原失败区间。以下两份下界的算法可依赖 \(d,L,\rho_{\rm LT},x_0,R,\epsilon\)，按全部历史和随机种子选择任意点，返回任意点。每次返回精确向量。实例可依算法和预算选择，必须独立于实际种子。失败为残差范数不可积或其期望大于 \(\epsilon\)。输入上都规定 \(0\le\rho_{\rm LT}L\le1/20\)，锚系数为 \(-\rho_{\rm LT}\)。

| 标识与核心源码 | 定理范围及整数预算 |
|---|---|
| LT1，[11 月 17 日](https://github.com/k3nfalt/longtails/commit/98684e93f90740c6e22f46041ffb3d08aebe18d1)，[MintyChainLowerBound.exists_failure](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/MintyChainLowerBound.lean#L84) | \(T\ge28,\ d\ge257\)。失败范围 \(0\le N<\lfloor\min\{(T/28)^2,(d/257)^{1/3}\}\rfloor\)。[配套 EG](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Theorems/EuclideanWeakMintyExtragradient.lean) 上界 \(2+2\lceil200T^2\rceil\)。 |
| LT2，[11 月 21 日](https://github.com/k3nfalt/longtails/commit/dbb83b0dc6af6c99b665a2186378336842511366)，[MintyDimensionLowerBound.failure](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/MintyDimensionLowerBound.lean#L66) | \(T>1,\ d\ge1\)。置 \(H=d\log(1+T^2/d)\)，失败范围 \(0\le N\le\lfloor H/2^{22}\rfloor\)。[配套确定性上界](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Theorems/DimensionAdaptiveMinty.lean) 为 \(2\lceil1024H\rceil\) 次，适用任意点模型。 |
| LT3，[11 月 25 日](https://github.com/k3nfalt/longtails/commit/2ebc3c38d1d9a0b160137883c0d6142456ac845c)，[value_execute_accurate](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/FullRangeWeakMintyFirstOrder.lean#L54) | \(0\le\tau=\rho_{\rm LT}L/2<1\)，任意有限维。仅点值，至多 \(\lfloor8T^2/\delta^2\rfloor+1\) 次。达到范数容差后保持该已查点。 |
| LT4，[11 月 26 日](https://github.com/k3nfalt/longtails/commit/220a4a718e0d030371dc96c6da975aa17f563009)，[value_accurate](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/FullRangeWeakMintyHalpernExecution.lean#L128)、[value_margin_bound](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/FullRangeWeakMintyHalpernBudget.lean#L16) | 同 LT3 的 \(\tau\)、维数、点值和输出。\(K=\lceil2+32/\sqrt\delta\rceil\)，充分预算 \((2K+3)(1+\lfloor256T^2/\sqrt\delta\rfloor)\le73/\sqrt\delta+18688T^2/\delta\)。预算引理中的自变量取本节的 \(T^2\)。 |


**实际 Lean 检查。** 使用官方 Lean 4.35.0-rc2（11acb17ec6b07a8f9e9173e6845197929540936b）、固定 Mathlib（7a751b750301cb7ae12b59be70b5fb38b0e2d39a）及其主线二进制缓存，按依赖次序从原样源码逐个编译 LT1–LT4 的全部 58 个 LongTails 模块，四个定理入口及六个核心引理均通过。十次 `#print axioms` 只列出 `propext`、`Classical.choice`、`Quot.sound`。原命令类型、检查文件全文与逐项输出在[同一记录](../../runs/RUN-20261226-weak-minty-acceleration/artifacts/longtails-v2.json)的 `lean_check` 中。检查范围不含其余五入口的完整编译、从源码重建 Mathlib、独立内核重放或本节中文推论的形式化。原始定理表达什么以及怎样迁移到 C541–C542 仍需数学核对。

### LT1 的构造和直接推论

记 \(K=N+1,\ \kappa=L/6,\ r=28\epsilon/L,\ B_0=2r\sqrt K\)。令 \(u=x-x_0\)，\(p\) 为 \(u\) 到半径 \(B_0\) 的中心球的投影，\(z\) 在 \(K\) 个隐藏有序坐标上为 \(r\)，其余为零。按隐藏顺序记坐标，令 \(a_1=\kappa,\ a_i=\kappa[4p_{i-1}/r-1]_0^1\)，\(g_i=a_i[p_i-r]_{-r}^r\)，非活动坐标的 \(g_i=0\)。[几何文件](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/MintyChainGeometry.lean#L193) 的算子为
\[
 F(x)=g+\kappa(u-p).
\]
门和截断量的增量给 \(g\) 的 Lipschitz 常数 \(5\kappa\)，投影及投影余量均非扩张，合得 \(6\kappa=L\)。只要某个隐藏投影坐标 \(\le r/2\)，首个此类坐标给 \(\|g\|\ge\kappa r/2\)。令 \(u-p=\beta p\)，其中 \(\beta\ge0\)。由 \(\langle g,p\rangle\ge-r\sqrt K\|g\|\) 和 \(\beta^2\|p\|^2=4Kr^2\beta^2\)，有
\[
 \|F(x)\|^2\ge\tfrac34\|g\|^2\ge3\kappa^2 r^2/16\ge4\epsilon^2.
\]
[遮蔽证明](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/MintyChainHiding.lean#L85) 对固定种子模拟只公开前缀的 \(N\) 次查询及一次任意输出。每次投影中绝对值大于 \(r/4\) 的坐标至多 \(64K\)。均匀不放回的隐藏坐标中，余下任一坐标进入该集合的概率合计至多 \(K^2(64K)/(d-K)\le1/4\)。未命中时模拟与真实历史吻合，末坐标未见。先对坐标平均，再对种子积分，可积时有实例的期望范数至少 \(3\epsilon/2\)。取 \(\epsilon=LR/(28\sqrt{N+1})\) 和 \(d\ge257(N+1)^3\) 已足以排除整个 \(\tau\ge0\) 的统一加速。

**本次从算子公式读出的加强。** 因 \(\langle g,p-z\rangle\ge\|g\|^2/\kappa\)、\(\langle u-p,p-z\rangle\ge0\)，展开即有
\[
 \langle F(x),u-z\rangle
 \ge\frac{\|F(x)\|^2+\|g\|^2+\kappa^2\|u-p\|^2}{2\kappa}
 \ge\frac1L\|F(x)\|^2 .
\]
故星余强制已经隐含在 LT1 中。隐藏坐标之外在球内可以自由变化，LT1 这里并无唯一零点。

### LT2 的球面前缀与星余强制

记 \(n\) 为活动坐标数，\(m\) 为字母表大小。[MintyDimensionBudget.packing](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/MintyDimensionBudget.lean#L20) 对 \(N>0\) 取 \(n=\min\{d,\lfloor(T/256)^2\rfloor\},\ m=\lfloor T/(32\sqrt n)\rfloor\)，得 \(m\ge8,\ 32m\sqrt n\le T,\ 2\cdot4^N2^n\le m^n\)。\(N=0\) 用两点 \(x_0\pm Re_1\) 和平移的 \(LI\)。令 \(A=4\epsilon,\ s=8\epsilon/L\)，平移初点为零。对 \(w\in\{0,\ldots,m-1\}^n\) 取 \(z_i=4sw_i\)。[球面递推](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/MintyPrefixSphere.lean#L32) 和[算子定义](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/MintyPrefixField.lean#L14) 为
\[
 \phi_i=[(x_i-z_i)/s]_{-\pi/2}^{\pi/2},\qquad
 F_i(x)=A\sin\phi_i\prod_{j<i}\cos\phi_j .
\]
非活动分量置零。补末项 \(\prod_j\cos\phi_j\) 后归一化向量为单位向量，一项饱和就有 \(\|F(x)\|=A\)，此后坐标不影响回答。每个坐标至多有一个字母处于未饱和区。令 \(C(N,k)\) 表示已知共同前缀后尚有 \(k\) 位、可用 \(N\) 次查询时能在输出处全部不饱和的字数上界。两类饱和回答各消耗一次查询，未饱和分支再看一位。[计数引理](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/MintyPrefixSearch.lean#L21) 即
\[
 C(N,k)\le 2 C(N-1,k)+C(N,k-1)\le4^N2^k,
 \qquad C(0,k),C(N,0)\le1 .
\]
至少半数字输出饱和，平均范数至少 \(2\epsilon\)。[some_failure](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/MintyPrefixLower.lean#L110) 再对随机种子积分。这里的失败范围是对所有算法分别给出固定实例。

**直接比较的三个层次。**

1. 取 \(n=d=N+1,\ m=8,\ \epsilon=LR/(256\sqrt d)\) 直接满足 some_failure 的半径和计数条件，无须使用较松的熵预算。逐坐标有 \(F_i(x)(x_i-z_i)\ge(s/A)|F_i(x)|^2\)，且从首坐标归纳知零点唯一。故任意点随机算法在该满维唯一零的星余强制族上也已有同阶下界。这里 \(F\) 被 \(A\) 一致控制，可测算法的范数自动可积。
2. 对角向量的单位球面递推，首项分解的平方弦长精确为 \(4\sin^2((\phi_1-\psi_1)/2)+\cos\phi_1\cos\psi_1\|W_{\rm tail}(\phi)-W_{\rm tail}(\psi)\|^2\)。递推即得 Lipschitz 常数 1，细化了源码给的常数。**固定中心的跨度变体**取 \(s=A/L,\ z_i=\pi s/2,\ A=2LR/(\pi\sqrt d)\)，放弃字母表计数。首个零坐标即饱和，之前的坐标可任意。因此 \(F(E_j)\subset E_{j+1}\)，所有 \(x_d=0\) 的残差平方恰为 \(4L^2R^2/(\pi^2d)\)。\(d=N\) 控制全部已查点，\(d=N+1\) 控制额外跨度输出。此式是基于 LT2 函数形式的短推导，不是其随机预算原文的数值常数。
3. 用支撑于 \([-\eta,\eta]\) 的非负光滑偶概率核对一维角度截断函数作卷积。只要 \(0<\eta<2-\pi/2\)，新角度奇、单调、1-Lipschitz，仅原点为零，在 \(\pi/2+\eta\) 之外饱和。第一项的字母区间仍不相交，计数沿用。第二项改取 \(z_i=(\pi/2+\eta)s\)，相应 \(A=LR/[(\pi/2+\eta)\sqrt d]\)，再令 \(\eta\downarrow0\)。两种变体都保留唯一零与星余强制。由此得到光滑最坏上确界；未声称非光滑端点常数必为某个光滑算子取到。


### LT3、LT4 的值分支为何适用于原模型

两项总定理都在 [WeakMintySecondOrder](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Setups/WeakMintySecondOrder.lean) 下，允许查询精确 Jacobian，要求其 \(L_2\)-Lipschitz。上表指向的**独立引理**没有 \(L_2\) 或可微假设，也没有混合算法的选择条件。取虚设 \(J=0\)，左标签回答 \((F(x),0)\)，右标签恒答 \((0,0)\)，满足引理签名。两个值分支的每次查询都只取左标签，右标签一次也未用。这不声称虚设 \(J\) 满足二阶总定理的假设。

**LT3。** 写 \(G=F/L,\ b=\delta/4,\ a=1-b,\ u=y-x_*,\ g=G(y)\)。[算法](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Algorithms/FullRangeWeakMintyFirstOrder.lean) 从 \(y=x_0,h=0\) 出发，未过精度测试时
\[
 (y^+,h^+)=(y-g+ah,g).
\]
这就是 [C541 公共递推](explicit_phase.md#wm-ogda-correction)取 \(s=b,\ a+s=1\)。令 \(C=1+a^2-2ab\)，将源码的势 \(P=\|u+ah\|^2+\|g-h\|^2-2ab\|h\|^2\) 展开得
\[
 CP=\|Ch+au-g\|^2+(1-2ab)(\|u\|^2-\|g\|^2)
       +2a(\langle g,u\rangle+\tau\|g\|^2)+(b^2+4ab)\|g\|^2\ge0 .
\]
若不提前停止，设 \(v=G(y^+)\)，则
\[
 P^+-P+\tfrac{\delta^2}4\|g\|^2+b^2\|g-h\|^2
 =\|v-g\|^2-\|ah-g\|^2-2b(\langle g,u\rangle+\tau\|g\|^2)\le0 .
\]
\(P_0\le2R^2\) 即给出表中的均值推论。C541 使用不同的权重消去 \(\|g-h\|^2\) 项；两个势与两组参数并非逐式相同。

**LT4。** 设 \(q=\delta^{1/4}\)。在外点 \(w\) 查 \(b=G(w)\)，内循环从 \(u_0=c\) 开始，做 \(u_{j+1}=c-(j+1)G(u_j)/(j+2)\) 至 \(K\)，另查端点。第一次中心 \(c=w-b/2\)，端点记 \(y\)，\(v=G(y)\)。当 \(\|b\|<q\|v\|\) 时再以 \((w+2y)/3\) 为中心做一次内循环。对于选中端点 \(u\) 及 \(f=G(u)\)，更新为
\[
 D=\langle f,w-u\rangle/\|f\|-\tau\|f\|,\qquad w^+=w-Df/\|f\|.
\]
外点或所查端点一旦达标即返回，故除法安全。中心、试探点和更新只使用已查向量的仿射跨度。[内步](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/FullRangeWeakMintyHalpernResidual.lean) 令 \(h_j=u_j-c,\ r_j=h_j+G(u_j),\ P_j=j\|r_j\|^2/2+\langle r_j,h_j\rangle\)，相邻 Lipschitz 给 \((j+2)P_{j+1}\le(j+1)P_j,\ P_0=0\)。因此 \(K\|r_K\|\le2\|h_K\|\)，有 \(\|r_K\|\le q^2\|G(u_K)\|/16\)。[两种端点估计](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Proofs/FullRangeWeakMintyHalpernGeometry.lean) 分别使用 \((y,w)\) 和 \((u,w),(u,y)\) 的 Lipschitz 不等式，均得 \(D\ge q\|b\|/16\)。锚点不等式给 \(\langle f,w-x_*\rangle\ge D\|f\|\)，每个未停止块的平方距离降幅超过 \(\sqrt\delta(\epsilon/L)^2/256\)。一个块至多 \(1+2(K+1)\) 次点查询，这就还原 LT4 预算。原文是容差测试出点的保证，不能解释为不带停止测试的每个原始末点都满足相同速率。

### GMRES 完全停滞与 \(\tau=1\) 平台

[Duintjer Tebbens、Meurant、Sadok、Strakoš，On investigating GMRES convergence using unitary matrices，作者稿第 18–19 页命题 10 及其证明](https://www.gerard-meurant.fr/DTMSS_2013.pdf#page=18) 已给酉伴随矩阵 \(Qe_j=e_{j+1},\ Qe_d=e^{i\phi}e_1\) 与右端 \(e_1\)，在 \(k<d\) 时有 \(e_1\perp Q\mathcal K_k(Q,e_1)\)。该文注明同一完全停滞谱结论追溯至 Zavorin、O’Leary、Elman（2003）。[Meurant，定理 5.1–5.2](https://gerard-meurant.fr/stag_gmres_2011.pdf#page=7) 也描述了实正交移位。这里不需假设算法真的运行 GMRES。取 \(e^{i\phi}=(-1)^{d+1}\)，令 \(F(x)=LQ(x-Re_d),\ x_0=0\)。所有 \(N\) 次跨度查询后的额外输出都在 \(\mathcal K_N(Q,e_1)\)。于 \(d=N+1\) 时上面的正交性给下界 \(L^2R^2\)；已查点取 \(d=N\)。又因谱为该相位的 \(d\) 次根，最小实部恰为 \(-\cos(\pi/d)\)。故对 \(\tau\ge\cos(\pi/d)\) 的 WMVI，配合返回初点即得精确 minimax 值。这一步是旧线性系统构造的直接应用。该先例未决定门以下的非线性全类，也未给出任意点随机 WMVI 的平台。

### 混合预解与大步实现的区别

令 \(A\) 表示 C542 的困难残差，取 \(z_i=\langle U_i,x\rangle,\ s=A/L,\ b_i=\lambda_iA+\pi s/2\)。在 LT2 的球面式中把角度改为
\(\phi_i=[(z_i-b_i)/s]_{-\pi/2}^{0}\)，即 \(\phi_i=\theta_i-\pi/2\)。于是 \(\sin\phi_i=-\cos\theta_i\) 且 \(\cos\phi_i=\sin\theta_i\)，精确得到 C542 的球面分量。单侧截断允许每个 \(z_i\ge b_i\) 成为零坐标，故该族一般没有唯一零点。球面递推和对后缀的遮蔽已有直接先例。

LT2 以固定字母间距计数点回答。请求 \(p=y+\lambda F(y)\) 时，未知的 \(y\) 由全部方程决定，点查询下界本身没有限制这类回答。C542 中各标量方程的映射 \(z\mapsto z+\lambda A P_i\sin\phi_i(z)\) 递增且满射，\(P_i\) 是已解前缀的非负余弦积。当 \(U_i\perp p_i\) 时，解坐标满足 \(z_i\le\lambda_i A\)，由此选 \(b_i\) 保证该项饱和并冻结后缀。再由 \(\sum_i(\lambda_i+c)^2\le(\sqrt B+c\sqrt N)^2\) 对实际查询结算半径，额外输出另占 \(c^2\)。这解释了从同一几何构造到自适应全纤维下界所需的额外论证。

另一方面，**仅用显式查询**近似解单次预解时，取 \(S=\sqrt{1+(\lambda L)^2}/(1+\alpha)\)。若 \(S\ge28\) 且 \(d\ge257\lfloor(S/28)^2\rfloor^3\)，LT1 立刻要求 \(N\ge\lfloor(S/28)^2\rfloor\)。若 \(S>1\)，LT2 要求 \(N\ge1+\lfloor d\log(1+S^2/d)/2^{22}\rfloor\)。两者来自把近似方程的输出直接交给点查询任务，均允许自由输出。LT2 的球面场还具有三角单值满定义预解，原因同上。C542 的较强常数来自具体饱和宽度与方向选择，二次增长这个指数本身已经可由先例得到。


### 相邻一手文献的量词与计费

[前沿表](../../LITERATURE.md#lit-weak-minty-complexity)中的基本上界继续按各自的假设使用。这里专门区分会影响优先性判断的模型。同一行内的 \(k,K\) 指原文迭代数，只有说明每步的实际接口后才可与 \(N\) 对比。

| 文献与命题 | 精确适用范围及结论 | 与本题的边界 |
|---|---|---|
| [Gorbunov–Loizou–Gidel，2022，定理 2.1 式 (5)](https://arxiv.org/pdf/2110.04261v2) | 任意有限维，\(\|F\|^2\le\ell\langle F,x-x_*\rangle\)，GD 取 \(0<\gamma\le1/\ell\)，前 \(K+1\) 个点均匀随机输出，期望平方残差至多 \(\ell R^2/[\gamma(K+1)]\)。 | \(\ell=L,\gamma=1/L\) 给 C541 星余强制子类的单点值上界。此定理未给全算法下界。 |
| [Park–Ryu，ICML 2022，定理 4.1、4.6 及推论 4.2](https://proceedings.mlr.press/v162/park22c/park22c.pdf) | 固定非扩张 \(T\)，在 \(d\ge N+1\) 的跨度类、\(d\ge2N\) 的一般确定性类，\(N\) 次后输出的固定点残差平方下界 \(4R^2/(N+1)^2\)。推论取 \(\mu=0,d\ge N\)，固定 \(J_A=(I+A)^{-1}\) 的跨度迭代，第 \(N\) 个预解点所返图向量平方下界 \(R^2/N^2\)。 | 全点对非扩张或极大单调，预解步长固定。不能将 \(T\) 逐步换成按历史选出的 \(J_{\lambda_iF}\)。 |
| [Pethick 等，ICLR 2022，定理 3.4](https://arxiv.org/pdf/2302.09831v1) 与 [ICLR 2025，定理 8.1](https://proceedings.iclr.cc/paper_files/paper/2025/file/7f44f98e5e70dea605d0c5baca231c58-Paper-Conference.pdf) | 前者为 CEG+ 在 \(A=0\) 的 EG+ 特例，\(d>1,\gamma=1/L,\ 0<\bar\alpha<1,\ \tau\ge(1-\bar\alpha)/2\) 可不收敛。后者为精确松弛 PPA，\(d>1\)、固定 \(\gamma>0\) 与预设 \(\bar\alpha_k>0\)，若每步 \(\rho\le-(1-\bar\alpha_k/2)\gamma\)，则存在满足其假设 3.1(iii) 的不收敛例。 | 均限制给定递推的序列。无法推出任意有限预算、任意算法或自适应预解步长下最佳点的下界。后者也未在该命题指定额外的 \(L\) 上限。 |
| [Gorbunov 等，ICML 2023，定理 3.1–3.3、4.3、4.5](https://proceedings.mlr.press/v202/gorbunov23a/gorbunov23a.pdf) | 原文 \(\rho=t>0\)。固定 PP 步长 \(\gamma>2t\)，\(N\ge\max\{1,t^2/[\gamma(\gamma-2t)]\}\)。二维缩放旋转给 \(\|F(x^{N+1})\|^2\ge R^2/[\gamma(\gamma-2t)N(1+1/N)^{N+1}]\)，其中 \(R\) 取实际初距。其 Lipschitz 常数为 \(1/\sqrt{N\gamma(\gamma-2t)}\)，移用时还需它不超过 \(L\)。定理 4.3 的 \(\tau\ge1/2\) 反例针对固定两步长 EG。 | 定理 4.5 的 OG 声明也只涉及特定递推。附录 C.10 由块矩阵算子范数大于 1 推断幂迭代不收敛的步骤须另审，本表不采用该命题。未将此疑点推广至其他定理。 |
| [Choudhury–Gorbunov–Loizou，NeurIPS 2023，定理 4.5、推论 4.6](https://papers.nips.cc/paper_files/paper/2023/file/ccf02786d28730e8311676ffa842e216-Paper-Conference.pdf) | 确定性 PEG，\(\max\{2t,1/(2L)\}<\gamma<1/L,\ 0<\omega<\min\{\gamma-2t,(1/L-\gamma)/4\}\)，预测点最小平方残差至多 \(48R^2/[\omega\gamma(1-L(\gamma+4\omega))(K-1)]\)。 | 覆盖 \(\tau<1/2\) 的特定算法上界，未给全跨度下界。 |
| [Tran-Dinh–Nguyen-Trung，2025，定理 4.1(i) 式 (35)](https://arxiv.org/pdf/2501.04585v2) | 在其 \(T=0,\ \kappa=\hat\kappa=0\) 的取值下，\(2t\le\beta<\eta\le1/L\)，全图点对共次单调，末次平方残差至多 \(R_0^2/(k+\nu-1)^2\)。 | 固定一个零点的单锚条件无法提供两个移动点之间的负内积控制。 |
| [Alacaoglu–Kim–Wright，2026 修订，定理 3.1、推论 3.2](https://arxiv.org/pdf/2402.05071v3) | \(t<\eta<1/L\)，\(K\) 个外点的 \(\eta^{-1}(I-J_{\eta(F+G)})\) 平均平方范数至多 \(11R^2/[(\eta-t)^2 K]\)，点值等一阶调用数为 \(\widetilde O((1+\eta L)R^2/[\epsilon^2(\eta-t)^2(1-\eta L)])\)。 | \(G=0\) 时外点的 \(\|F(x)\|\) 至多是该预解残差的 \(1+\eta L\) 倍。内步需计费，不能外推到 \(\eta L\gg1\)。 |
| [Lin–Jordan，2024 修订，定理 3.7、3.11](https://arxiv.org/pdf/2205.03202v7) | 有界约束集直径 \(D\) 上，Minty 强解间隙的高阶算法需 \(O((LD^{p+1}/\epsilon)^{2/p})\) 轮。下界取 \(p\ge2,\ d\ge4K+1\) 每侧、凸凹鞍点及指定高阶子问题跨度，鞍点间隙阶 \(K^{-(p+1)/2}\)。 | 上下界的函数类与输出准则不同，均未给原模型中根残差的联合阶。 |
| [Anagnostides 等，2026 修订，定理 4.7](https://arxiv.org/pdf/2504.03432v4) | 有界凸集、弱分离接口、可高效计算且受 \(B_F\) 控制的 Lipschitz 场，Minty 下用 \(\operatorname{poly}(d,\log(B_F/\epsilon),\log L)\) 时间找到 \(\max_{x\in X}\langle F(y),y-x\rangle\le\epsilon\)。 | 这里是约束 SVI 间隙，边界可有非零法向。显式依赖维数，允许利用集合几何。 |
| [Soleymani–Farina–Jaillet，2026，假设 4、定理 9、13、命题 21](https://arxiv.org/pdf/2611.11691v1) | \(X\subset B_R\) 紧凸，给线性优化及固定 \(\eta\) 的精确受约束图选择 \(a=x+\eta(u+n)\)，\(u\in A(x),n\in N_X(x)\)。弱锚误差按间隙平方，\(\eta>4\kappa R^2,\ \epsilon\le R^2/\eta\) 时 \(O(d^2\log(R^2/[(\eta-4\kappa R^2)\epsilon]))\) 轮给 \(\epsilon\)-SVI。普通 Minty 下若任意尺度可用，\(\eta\ge2R^2/\epsilon\) 时一次足够。 | 大步一次给间隙已有直接先例。法锥、图值、维数代价及 \(\kappa\) 的量纲均须保留。命题未给 \(\sum\lambda_i^2\) 的全算法下界。 |
| [Zhang 等，Colombo，2026，§3.3 与第 31 页表 (d)](https://arxiv.org/pdf/2611.23080v3) | 原文参数 \(\rho L\le1/4\)，高维、每次取新样本、条件无偏、方差有界，按期望范数与期望样本量报告 \(\Theta(\epsilon^{-4})\)，允许随机停止。该报告将证明指向单独的未发表项目稿。 | 仅登记公开报告的陈述。正方差噪声构造不能直接充当精确点值的困难实例。 |

**同一固定树的其他入口。** 以下只核规格、入口和静态闭包。形式化实际编译范围仍为 LT1–LT4。[广义 Minty](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Theorems/GeneralizedMintyLowerBound.lean) 在 \(L_0=L,L_1=0,\ T\ge1024,\ d\ge8192(1+\lfloor(T/1024)^2\rfloor)^3\) 时也排除 \(N\le\lfloor(T/1024)^2\rfloor\) 的任意点随机算法。[二阶](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Theorems/SecondOrderWeakMintyLowerBound.lean) 每次查值或 Jacobian，\(\tau\le1/2,\ M=\min\{L_2R^2/\epsilon,L_1^2R^2/\epsilon^2\}\ge2^{15},\ d\ge M^3\) 时排除 \(N\le\lfloor M/2^{15}\rfloor\)。[随机](https://github.com/k3nfalt/longtails/blob/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails/Theorems/StochasticWeakMintyLowerBound.lean) 采用独立无偏带噪回答，\(\tau\le1/20,\ T\ge1024,\ d\ge T^6(1+\sigma^2/\epsilon^2)\)，排除 \(N\le\lfloor T^2(1+\sigma^2/\epsilon^2)/2^{19}\rfloor\)。三项均以期望范数计。后二者的门槛也没有 \(\delta\downarrow0\) 的增强。

另逐一核过固定树中的 CappedProximalBudget、ConvexBallProximal、FullRangeResolvent、DiscreteRittResolvent 和 FiniteSumWeakMintyInclusion。其资源依次为凸分量的客户数限制、凸函数固定半径球内极小化、全点对条件下 \(\eta L<1\) 的预解、线性算子的复预解估计、分量点值加辅助单调项的预解。没有一个接口同时提供本题全场预解、可自适应非负步长和步长平方总预算。

### 联合阶下界与线性先例的关系

[C543 全域分块定理](joint_regime.md#wm-joint-minimax)的比较须把上下两侧分开。上侧 \(O(L^2R^2\min\{1,1/(\delta N)\})\) 从 LT4 逐次调用计数和初点保底即可得到。下侧的全域分块构造同时要求 \(N,\delta\) 一致的正数下界常数，首个非饱和块可在整个可达空间上识别。LT1、LT2 的普通 Minty 界没有这个参数增强。移位的精确平台只覆盖 \(\delta\le1-\cos(\pi/d)=O(d^{-2})\)，并不能给出 \(N\asymp1/\delta\) 处的正常数。

命题 10 的准确前提是给定一对完全停滞到末步的矩阵和右端，刻画能产生同一残差史的酉矩阵谱。逆向证明对旋转单位根谱**选择相配的右端**，并未断言该谱对任意右端都停滞。[Carpentieri，2026，推论 4.4、定理 6.1、注 6.3](https://arxiv.org/pdf/2612.14097v1) 进一步以 \(\chi_k=\sqrt{1-(r_k/r_{k-1})^2}\) 从 GMRES 残差范数史刻画酉代表的最大谱隙和前缀可补全范围。这里的酉代表满足 \(I-U^*U=0\)。即使已有某一残差史的线性实现，也不能据该实现调用 (14) 所需的 \(D^{-1/2}\) 估计。

有理映射消极点、最大模原理、多项式评价泛函的有限凸组合和 Krylov 正交条件都是已有方法。需单独证明的组合是选弧使每个节点同时满足弱锚点条件与严格收缩，获得沿 \(D=I-A^\top A\) 加权且不随 \(\delta\) 发散的证书，再以跨块的截断宽度延迟每个新块的首次非零回答。该非线性拼接还须在**所有输入对**上保持 Lipschitz 常数，在整个域上保持同一个锚点，并经 \(J\) 个块的半径缩放产生 \(1/(1+\delta N)\) 的平方残差。单个线性系统的多项式残差下界没有包含这些结论。已核集合中未找到这套完整联合下界或由上述酉矩阵定理直接推出它的依据。此判断限定于列出的先例，不承担全球首次性证明。

### 光滑任意点升级的引用范围

[C543-v2](blackbox_joint.md#wm-blackbox-joint)不把原零链直接旋转当作完整黑盒证明。CDHS (2020) 的稳健零链定义、条件旋转和无界查询改造，以及近期正规矩阵的重复谱/Krylov模拟和门控延迟均有先例；[确切原文位置与边界](../../runs/RUN-20261226-weak-minty-acceleration/reports/translator.md#wm-blackbox-smoothing-v3)单列。v2 的证明独立核全域光滑向量门、同一 WMVI 系数、加权Lipschitz余量、全部非零线性信息的精确揭示，以及固定实例上任意种子算法的高概率联合残差界。这些基础机制不单独主张原创；本轮仅闭合该算子类与联合参数定理的更强量词，未重做全球优先性认证。
