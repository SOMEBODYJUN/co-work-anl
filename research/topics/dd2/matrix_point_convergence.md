# DD2 的方向结构：无限长轨道的有限矩阵判定

<a id="dd2-matrix-rank-point-convergence"></a>
**状态：derived-checked。** 固定原 PPA 的单位参数 λ=1，真实残差为 r_F(y)=inf{‖f‖:f∈F(y)}。下文每条边记 x−y∈F(y)、s=‖x−y‖、ρ=r_F(y)、t=d(x,S)、a=d(y,S)。算子处处单值，因而仅在本模型中 ρ=s。以下是明确原算子族的精确分类，不是所有 DD2 算子的充分必要定理。

## C519-v1 · 零缺陷幂模下的点收敛判定

最简单的多项式版本取 \(m=3\)，令 \(R_0(v_1,v_2)=(-v_2,v_1)\)，\(a=\|v\|\)。在 \(\mathbb R^d\times\mathbb R^2\) 上取
\[
 F(u,v)=\bigl(a^4 A u,\ a^2R_0 v+c a^4 v\bigr).
\]
其切向矩阵 \(A\) 决定迭代点会不会收敛。以下证明同时覆盖所有实数 \(m\ge2\)，包括半阶端点 \(m=2\)。

**命题。** 固定 \(M>0,\ \lambda=1,\ m\ge2\)，整数 \(d\ge1\)，实 \(d\times d\) 矩阵 \(A\) 满足 \(A+A^\top\succeq0\)，常数 \(c\ge M^2\|A\|^2\)，其中矩阵范数为欧氏算子范数。设
\[
 \begin{split}
 F(u,v)&=\bigl(a^{2m-2}Au,\ a^{m-1}R_0v+c a^{2m-2}v\bigr),\\
 S&=\mathbb R^d\times\{0\},\qquad U=\{(b,z):\|b\|<M\},\qquad
 t=\|z\|\le1 .
 \end{split}
 \tag{4}
\]
对整个输入窗，完整原 PPA 根唯一且留域。可取 \(\Phi=0,\ \psi(\rho)=\rho^{1/m}\)。每个 \(t_0>0\) 的轨道实际长度无限。下列三项等价。

1. 窗内所有初值的原 PPA 轨道都点收敛。
2. \(\operatorname{spec}_{\mathbb C}(A)\cap i\mathbb R\subseteq\{0\}\)。
3. 令 \(D_A=A+A^\top\)，将 \(D_A,D_AA,\ldots,D_AA^{d-1}\) 竖向拼接成矩阵 \(\mathcal O_A\)，则 \(\operatorname{rank}\mathcal O_A=\operatorname{rank}A\)。

条件成立时，任意 \(t_0>0\) 的极限恰为 \((P_{\ker A}u_0,0)\)。\(t_0=0\) 时初值本身驻定，切坐标不要求在 \(\ker A\)。

**原图、真残差与一步门。** 给定任意 \(x=(b,z)\)，写完整根为 \(y=(u,v)\)。由 \(x=y+F(y)\)，
\[
 t^2=a^2+(1+2c)a^{2m}+c^2a^{4m-2},\qquad
 v=\frac{(1+c h)I-a^{m-1}R_0}{(1+c h)^2+h}\,z,\qquad
 u=(I+h A)^{-1}b,\qquad h=a^{2m-2}.
 \tag{5}
\]
首式右端在 \(a\ge0\) 严格递增，由零到无穷，因 \(c\ge0\)。反解出的 \(v\) 长度恰为 \(a\)。另有
\(\|(I+hA)w\|^2\ge\|w\|^2+h^2\|Aw\|^2\)，故 \(I+hA\) 可逆，\(\|u\|\le\|b\|\)。这给出全域完整唯一根。法向分量对正 \(a\) 非零，故精确零集为 \(S\)。当 \(t=0\) 时 \(a=h=0\)，原根驻定。正尺度 \(a<t\)，联同切向不增已保证每个有限前缀留在 \(U\) 和同一距离窗内，极限若存在亦满足 \(\|u_\infty\|\le\|u_0\|<M\)。

因原算子单值，真残差和锚积精确为
\[
 \begin{split}
 \rho^2=s^2&=a^{2m}+c^2a^{4m-2}+a^{4m-4}\|Au\|^2,\\
 \langle x-y,y-(b,0)\rangle
 &=c a^{2m}-a^{4m-4}\|Au\|^2\ge0 .
 \end{split}
 \tag{6}
\]
末式用 \(a\le1,\ 4m-4\ge2m,\ c\ge M^2\|A\|^2\)。因此 \(\psi(\rho)=\rho^{1/m}\) 可用，且沿 \(u=0,\ a\downarrow0\) 有 \(\rho\sim a^m\)，无法换用任何更高的统一幂指数。取 \(\varphi(t)=Q(t)=w\)，其中 \(w^2+w^{2m}=t^2,\ w\ge0\)。该曲线连续严格递增，正处 \(a\le w<t\)。归一化 \(r=w/t,\ \zeta=w^m/t\) 满足 \(r^2+\zeta^2=1\)，故 \(1-r\le\zeta\le1+r\)，[DD2 的中支](core.md#dd2-main-theorem) 给 \(\Sigma=0\)。没有替换原 PPA 或删除原三段门。\(Q\) 在 \(c>0\) 时可严格高于实际输出距。

**实际长度与切向迭代。** 设 \(x^k=(u_k,v_k),\ t_k=\|v_k\|,\ t_0>0\)。由 (5) 递推可知 \(t_k\downarrow0\)。记 \(p=2m-2,\ h_k=t_k^p\)。由 \(t_{k-1}^2=t_k^2(1+(1+2c)h_k+c^2h_k^2)\)，有
\[
 t_k^{-p}-t_{k-1}^{-p}
 =\frac{1-(1+(1+2c)h_k+c^2h_k^2)^{-p/2}}{h_k}
 \longrightarrow (m-1)(1+2c).
\]
求平均得 \(h_k\sim[(m-1)(1+2c)k]^{-1}\)，故 \(\sum h_k=\infty,\ \sum h_k^2<\infty\)。这些都是由原模型推出的结论。由 (6)，
\(\sum\|x^k-x^{k-1}\|\ge\sum t_k^m=\infty\)，因为 \(m/(2m-2)\le1\)。切坐标满足
\[
 u_k=\prod_{j=1}^k(I+h_j A)^{-1}u_0 .
 \tag{7}
\]

**谱条件充分。** 对复特征向量取内积可知所有特征值实部非负。若 \(Aw=0\)，半正定性给 \((A+A^\top)w=0\)，故 \(A^\top w=0\)。两核等维，所以 \(\ker A=\ker A^\top\)。于是 \(\operatorname{ran}A=(\ker A)^\perp\)，直和分解两侧均不变，值域上 \(A\) 可逆，零特征值若存在即半单。式 (7) 在核上恒等。

在值域上记 \(B=A|_{\operatorname{ran}A}\)。若没有非零纯虚谱，\(B\) 的特征值均有正实部。为核验 (7) 的衰减，令 \(T_k=\sum_{j\le k}h_j\)，则
\[
 \prod_{j\le k}(I+h_j B)^{-1}
 =e^{-T_k B}\prod_{j\le k}\bigl[e^{h_jB}(I+h_jB)^{-1}\bigr].
\]
各因子均交换，括号为 \(I+O(h_j^2)\)，故右侧第二个乘积范数有界。每个复 Jordan 块的指数由 \(e^{-T_k\lambda_i}\) 乘矩阵值多项式给出，\(\Re\lambda_i>0\) 和 \(T_k\to\infty\) 保证 \(e^{-T_k B}\to0\)。值域分量趋零，核分量保持初值，得所述极限。若 \(A=0\) 则值域为 \(\{0\}\)，直接由 (7) 得结论，特别覆盖 \(c=0\) 强制 \(A=0\) 的端点。

**谱条件必要。** 若有 \(i\omega,\ \omega\ne0\)，取相应复特征向量 \(\xi\)。由
\(\xi^*(A+A^\top)\xi=0\) 得 \((A+A^\top)\xi=0\)。其实部与虚部张成二维实不变平面，\(A\) 在该平面上斜对称，在适当正交基下等于 \(\omega R_0\)。取此平面内 \(0<\|u_0\|<M\) 以及 \(0<t_0\le1\)。切半径趋于
\[
 \|u_0\|\prod_{k\ge1}(1+\omega^2 h_k^2)^{-1/2}>0,
\]
切相位每步改变 \(-\arctan(\omega h_k)\)。这些变化同号，绝对和无穷，单项趋零。取累计相位首次越过相应方向的整圈与半圈的子列，余量趋零，得到相反的两个非零切向极限。故存在有界不点收敛轨道。

**只算实矩阵秩。** 记 \(N=\ker\mathcal O_A\)。由 \(\ker A=\ker A^\top\) 得 \(\ker A\subseteq N\)。由 Cayley–Hamilton 恒等式，\(N\) 在 \(A\) 下不变。\(D_A\) 在 \(N\) 上为零，故 \(A|_N\) 斜对称。若 \(N\) 严格大于 \(\ker A\)，此限制非零，具有非零纯虚特征值。反之，非零纯虚特征值对应的复特征向量满足 \(D_A\xi=0\)，继而 \(D_AA^j\xi=0\)。其实、虚部在 \(N\) 中张成的平面与核的交只有零。因此无非零纯虚谱等价于 \(N=\ker A\)，亦即第三项的秩等式。

**同一组 DD2 函数的对照。** 取 \(d=2,\ M=c=1,\ m=3\)。\(A=I\) 给所有正初距轨道收敛到原点，\(A=R_0\) 给任意非零切初值、正初距轨道不收敛。两者都有 \(\Phi=0,\ \psi(\rho)=\rho^{1/3},\ Q^2+Q^6=t^2\)，实际法向递推相同，在相同输出点处也有相同的真残差公式。但切半径因子分别为 \((1+h_k)^{-1}\) 和 \((1+h_k^2)^{-1/2}\)，同初值迭代的真残差序列一般不同。保持 \(M,c,A\) 改为 \(m=2\) 给出同类的 \(q=1/2\) 对照，法向项含 \(\|v\|R_0v\)，此时不再称多项式。

**判定成本与边界。** 在 (4) 结构内，只需对常矩阵检查对称部半正定、\(M^2A^\top A\preceq c I\) 和两矩阵的秩。对精确有理或实代数系数，也可在 \(\det(i\omega I-A)\) 的实、虚部多项式上查非零实公共根。数值近似谱靠近虚轴时不能据舍入值判定等号。零缺陷和幂模在该范围单独不能保证收敛，见[RUN 的参数比较](../../runs/RUN-20261212-dd-checkable-convergence/reports/translator.md)和 [先前的三维多项式例](../../runs/RUN-20261212-dd-checkable-convergence/reports/lookup.md)。此处用 (5) 精确分离法向与切向，再以常矩阵乘积计算切向长期行为。它只适用于给定结构，不能外推至位置相关或不交换矩阵。这是一类补充充分条件，未给出一般 DD 假设的逻辑包含。

**与线性系统先例的对应。** Achleitner、Arnold、Mehrmann 在 [Electronic Journal of Linear Algebra 39 (2023), 33–61，第 36 页 Lemma 7 与 Remark 8](https://journals.uwyo.edu/index.php/ela/article/download/7531/6103/14859#page=4) 给出实部半正定矩阵的秩条件与特征向量条件。对非零空间 \(\operatorname{ran} A\) 取上文 \(B=A|_{\operatorname{ran}A}\)，则其 Hermitian 部 \(B_H=D_A|_{\operatorname{ran}A}/2\succeq0\)。该文 Remark 8 的 (B2″) 在此为某个 \(n\) 满足 \(\sum_{j=0}^n (B^*)^j B_H B^j\succ0\)，即 \(\bigcap_{j=0}^n\ker(B_H B^j)=\{0\}\)。由 Cayley–Hamilton 可取 \(n=d-1\)，这就是本节秩条件去掉零核后的表述。其 (B3′) 排除 \(B_H\) 的核中的 \(B\) 特征向量，恰好排除 \(B\) 的纯虚谱。矩阵等价已有先例。本节另由固定步长非线性 PPA 推出 (5)–(7) 的变系数乘积与实际无穷长度，并直接证明谱条件在该模型中的充分性和必要性。

## 复核与范围

BOSS 与反驳席独立核对完整唯一根、全窗不变性、真实残差、原三段中支、零核半单性、Jordan 块乘积、纯虚平面反例与实矩阵秩等式，见[独立复核](../../runs/RUN-20261212-dd-checkable-convergence/reports/adversary.md)。[有限复算](../../code/dd_checkable_convergence/README.md)不替代任意矩阵、全初值与无限轨道的解析证明。矩阵稳定性、可观测性核与交换乘积是经典工具；本页记录它们在保留 DD2 原图合同的指定族中的结论，不宣称这些工具或判据的公开首创性，也未证明困难优化问题上的总成本优势。
