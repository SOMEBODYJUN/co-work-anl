## 例 4　严格步长条件下的非单调 PDHG

原变量和对偶变量各取一维。令 \(K=1/2,\ \tau=\sigma=1\)，考虑双线性耦合的极小极大问题
\[
 \min_{u\in\mathbb R}\max_{p\in\mathbb R}\ \mathcal L(u,p),\qquad
 \mathcal L(u,p)=f(u)+pKu-g^*(p),\qquad
 f(u)=-u^2/8,\qquad g^*(p)=p^2/2 .
\]
这里 \(\mathcal L(u,p)=-(p-u/2)^2/2\)。每个 \(u\) 都使外层目标最小，内层最优反应为 \(p=u/2\)。固定 \(p\) 时，\(\mathcal L(\cdot,p)\) 严格凹且下无界，故不存在满足双侧鞍点不等式的点。下文证明原始—对偶驻点收敛，本例的驻点恰好也是顺序极小极大问题的最优对。

记 \(R(u,p)=p-u/2\)。原始—对偶算子、完整零集和预条件矩阵分别为
\[
 \mathcal A(u,p)=
 \binom{\nabla f(u)+K^*p}{\nabla g^*(p)-Ku}
 =\binom{1/2}{1}R(u,p),\qquad
 S=\{(a,a/2):a\in\mathbb R\},
 \qquad M=\begin{pmatrix}\tau^{-1}&-K^*\\-K&\sigma^{-1}\end{pmatrix}
 =\begin{pmatrix}1&-1/2\\-1/2&1\end{pmatrix}.
\]
因为 \(\langle e_1,\mathcal A e_1\rangle=-1/4\)，\(\mathcal A\) 非单调。步长积 \(\tau\sigma\|K\|^2=1/4<1\)，且 \(M\) 的特征值为 \(1/2,3/2\)。

**从两个近端子步计算剖面。** 对任意输入 \(x=(u,p)\)，按先原始后对偶的次序计算 \(y=(\bar u,\bar p)\)，再对整个更新松弛，
\[
 \bar u=\operatorname{prox}_{f}(u-p/2)=\frac43(u-p/2),\qquad
 \bar p=\operatorname{prox}_{g^*}\big(p+(2\bar u-u)/2\big)
       =\frac12\big(p+\bar u-u/2\big),\qquad
 x^+=x+\alpha(y-x).
\]
两个近端目标的二阶导数分别为 \(3/4,2\)，故全域唯一可解。两式依次等价于 \((M+\mathcal A)y=Mx\) 的两行。令 \(v=x-y\)、\(r=R(y)\) 及 \(h=(4/3,5/3)^\top\)。于是
\[
 Mv=\mathcal A(y),\qquad v=rh,\qquad R(h)=1,\qquad R(x)=2r,\qquad
 E=\|v\|_M^2=\frac73r^2 .
\]
原算子的欧氏真残差为 \(\|\mathcal A(y)\|=\sqrt5\,|r|/2\)，在对偶度量中才有 \(\|\mathcal A(y)\|_{M^{-1}}=\|v\|_M\)。

由 \(\|(u,p)\|_M^2=3u^2/4+R(u,p)^2\)，可得
\[
 P_S^M(u,p)=(u,u/2),\qquad d_{S,M}(u,p)=|R(u,p)|.
\]
若 \(r=0\)，则 \(x=y=x^+\)。若 \(r\ne0\)，则对所有实数 \(t\)，
\[
 q^M(t)=\frac{d_{S,M}(y+tv)^2}{E}=\frac37(1+t)^2,\qquad
 H^M(t)=\frac{3+6t-4t^2}{7},\qquad
 \kappa=-\frac12(H^M)''=\frac47 .
\]

**锚的选择改变斜率。** 对任意非零步，取 \(p_x=P_S^M x,\ p_y=P_S^M y\)。相对于输入投影和输出投影的最优统一常数分别为
\[
 \eta_{\rm in}=\frac{\langle\mathcal A(y),y-p_x\rangle}{E}
 =\frac12(H^M)'(1)=\frac m2=-\frac17,\qquad
 \eta_{\rm out}=\frac{\langle\mathcal A(y),y-p_y\rangle}{E}
 =\frac12(H^M)'(0)=\frac37 .
\]
两锚之差为 \(P_S^M v\)，故 \(\eta_{\rm out}-\eta_{\rm in}=\|P_S^M v\|_M^2/E=\kappa\)。松弛不等式从输入 \(t=1\) 出发，必须用 \(\eta_{\rm in}\)。若舍去曲率项，它只能保证 \(0<\alpha<2(1+\eta_{\rm in})=12/7\)。保留曲率项则有精确等式
\[
 d_{S,M}(x)^2-d_{S,M}(x^+)^2
 =\alpha\big[2(1+\eta_{\rm in})-\alpha(1-\kappa)\big]E
 =\frac{3\alpha(4-\alpha)}7E.
\]
因此
\[
 \boxed{\quad 0<\alpha<\frac{2(1+\eta_{\rm in})}{1-\kappa}=4.\quad}
\]
取 \(\alpha=3\)，每个非零步使距离平方下降 \(9E/7\)，距离恰好减半。若误用 \(\eta_{\rm out}\)，将得到错误上界 \(20/3\)，甚至会放行发散的 \(\alpha=5\)。

**点收敛与端点。** 令 \(c=1-\alpha/2\)。一步更新为 \(x^+=x-\alpha R(x)h/2\)。由 \(R(h)=1\) 逐次代入得
\[
 R(x^k)=c^k R(x^0),\qquad
 x^k=x^\infty+c^k R(x^0)h,\qquad
 x^\infty=x^0-R(x^0)h\in S .
\]
所以对所有初值，\(0<\alpha<4\) 保证原始和对偶变量同时收敛，近端输出也趋于同一点。对 \(x^0\notin S\)，\(\alpha=4\) 给出非平凡二周期，\(\alpha>4\) 发散。例如 \(x^0=(0,2),\alpha=3\) 时，\(y^0=(-4/3,1/3),\ x^1=(-4,-3),\ x^\infty=(-8/3,-4/3)\)。

**固定零点的弱 Minty 条件。** 若先给定 \(s=(a,a/2)\in S\)，再对全图求下界，则
\[
 \eta_{\rm fix}(s)
 =\inf_{y\notin S}\frac{\langle\mathcal A(y),y-s\rangle}
 {\|\mathcal A(y)\|_{M^{-1}}^2}=-\infty.
\]
事实上取 \(y=(b,b/2+1)\)，则 \(\mathcal A(y)=(1/2,1)^\top\) 固定，左侧内积为 \(b-a+1\)，随 \(b\to-\infty\) 无下界。对任意有限对称矩阵 \(V\)，右侧二次型 \(\langle\mathcal A(y),V\mathcal A(y)\rangle\) 始终不变。因此连单个固定零点都不能满足全图斜弱 Minty 条件，更不能要求对全部零点或全部图点对成立。上述 \(-1/7\) 是逐步选取输入投影锚时的常数。

[Bredies 等，§3，式 (3.1)–(3.4)](https://arxiv.org/pdf/2109.11481#page=12) 给出相同的预条件表示，其 CP 收敛论证使用极大单调性。[Evens、Latafat 与 Patrinos，定义 1.1 式 (2)、引理 3.1、假设 II.A3 和定理 3.1](https://ftp.esat.kuleuven.be/pub/stadius/ida/reports/25-126.pdf) 以固定非空零点子集上的斜弱 Minty 条件处理非单调 CP。本文取其 \(L=K,\ \gamma=\tau_{\rm paper}=1,\ A=\nabla f,\ B^{-1}=\nabla g^*,\ P=M,\ \lambda_k=\alpha\)。本例 \(M\) 与 \(M+\mathcal A\) 均可逆，故其定理 2.1 后允许的受限集合 \(\operatorname{ran}((M+\mathcal A)^{-1}M)\times\operatorname{ran}M\) 仍为全空间，II.A3 仍不成立。这里严格比较的是相同输入投影斜率下保留与舍去曲率所得的充分区间。直接求解线性迭代也能得到同一精确区间。

### 例 4 补充　非恒定原始目标与不变初值集

加一个原变量 \(w\)，取 \(K(u,w)=u/2\)，\(f(u,w)=-u^2/8+w^2/2\)，其余参数不变。此时消元目标为 \(w^2/2\)，完整零集为 \(S=\{(a,0,a/2):a\in\mathbb R\}\)。新增子步为 \(\bar w=w/2\)，预条件度量平方增加 \(w^2\)。令 \(r=\bar p-\bar u/2,\ s=\bar w\)。对每个非零步，
\[
 E=\tfrac73r^2+s^2,\quad
 q^M(t)=\frac{r^2+s^2}{E}(1+t)^2,\quad
 \kappa=\frac{4r^2}{3E},\qquad
 \eta_{\rm in}=\frac{s^2-r^2/3}{E}.
\]
逐步联合计算始终有 \(2(1+\eta_{\rm in})/(1-\kappa)=4\)。输入误差对 \((p-u/2,w)\) 每步同乘 \(1-\alpha/2\)，故 \(0<\alpha<4\) 时所有初值仍给出点收敛。

取 \(\alpha=3\)。在非空开集 \(|w|<|p-u/2|/2\) 中，初始条件沿全轨道保持，且 \(|s|<|r|/2\)。于是
\[
 \kappa\ge\frac{16}{31},\qquad
 -\frac17\le\eta_{\rm in}\le-\frac1{31},\qquad
 \frac{2(1-1/7)}{1-16/31}=\frac{124}{35}>3.
\]
即使用分开取的统一常数也可认证 \(\alpha=3\)。在全图上 \(r=0,\ s\ne0\) 时曲率为零而 \(\eta_{\rm in}=1\)，这说明全图逐步联合估计与全图统一正曲率的要求有实质区别。
