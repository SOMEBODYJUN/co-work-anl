## 例 5　两个非单调算子的 Douglas–Rachford 分裂

在 \(\mathbb R^2\) 上求解 \(0\in A_1z+A_2z\)，取
\[
 A_1=\begin{pmatrix}-1&1\\-1&3\end{pmatrix},\qquad
 A_2=\begin{pmatrix}0&3\\1&-3\end{pmatrix},\qquad
 A_1+A_2=\begin{pmatrix}-1&4\\0&0\end{pmatrix}.
\]
两矩阵均可逆且不交换。沿 \(e_1,e_2,e_1\) 考察这三个矩阵的二次型，分别得到 \(-1,-3,-1\)，故三者都非单调。原解集为 \(Z=\{(4p,p):p\in\mathbb R\}\)。虽然 \(I+A_1+A_2\) 奇异，步长 \(\gamma=1\) 下的两个预解式却都处处单值，
\[
 J_1=(I+A_1)^{-1}=\begin{pmatrix}4&-1\\1&0\end{pmatrix},
 \qquad J_2=(I+A_2)^{-1}=\frac15\begin{pmatrix}2&3\\1&-1\end{pmatrix}.
\]

**从两个子步到一条剖面。** 对输入 \(x=(s,n)\)，依次计算
\[
 u=J_1x=(4s-n,s),\qquad
 w=J_2(2u-x)=(4s-7n/5,s-n/5).
\]
故 \(y=Tx=x-u+w\)，且
\[
 T=I-J_1+J_2(2J_1-I)=\begin{pmatrix}1&-2/5\\0&4/5\end{pmatrix},
 \qquad S=\operatorname{Fix}T=\mathbb R\times\{0\},\qquad J_1S=Z .
\]
在 DRS 坐标中取 \(M=I,\ \lambda=1\)。因为 \(T\) 可逆，有
\[
 F_{\rm DR}=T^{-1}-I=\begin{pmatrix}0&1/2\\0&1/4\end{pmatrix},
 \qquad v=F_{\rm DR}(y)=x-y=u-w=\tfrac n5(2,1).
\]
这里 \(v\) 是固定点残差。原包含在同一点 \(u\) 处的真残差为 \(\|(A_1+A_2)u\|=|n|\)，且 \(d_Z(u)=|n|/\sqrt{17}\)。

若 \(n=0\)，迭代保持不动。若 \(n\ne0\)，则 \(\|v\|^2=n^2/5\)，而 \(y+tv\) 的第二坐标为 \((4+t)n/5\)。于是对所有实数 \(t\) 有
\[
 q(t)=\frac{(4+t)^2}{5},\qquad
 H(t)=4-\frac45(t-1)^2,\qquad m=H'(1)=0,\qquad
 \kappa=-\frac12H''(t)=\frac45 .
\]
对任意 \(p\in\mathbb R\)，
\[
 \langle v,y-(p,0)\rangle=\tfrac25 n(s-p).
\]
输入点的最近锚 \(P_Sx=(s,0)\) 恰使此式为零，故对这个随输入变化的锚，最优下界 \(\eta=m/2=0\)。若固定任一零点，令 \(n=1,\ s\to-\infty\)，则 \(v\) 不变而内积趋于负无穷。因而 \(F_{\rm DR}\) 对任何固定零点都没有有限的全图弱 Minty 下界，更无法对所有零点或所有图点对统一取下界。

**松弛区间与原解恢复。** 对 \(x^+=x+\alpha(Tx-x)=y+(1-\alpha)v\)，代入剖面可得
\[
 d_S(x^+)^2=d_S(x)^2-\alpha(2-\alpha/5)\|v\|^2 .
\]
在同一欧氏度量下保留精确斜率 \(m=0\)，若仅用凹性，下降系数为 \(\alpha(2-\alpha)\)，只能保证 \(0<\alpha<2\)。保留二阶项后，非固定点严格降距的范围恰为 \(0<\alpha<10\)。例如 \(\alpha=3\) 时，两个系数分别为 \(-3\) 和 \(21/5\)，实际距离每步缩为原来的 \(2/5\)。

直接展开迭代也可核对这个界。对任意初值 \(x^0=(s_0,n_0)\)，令 \(c=s_0-2n_0\)，则
\[
 n_k=(1-\alpha/5)^k n_0,\qquad s_k-2n_k=c,\qquad
 \|x^k-(c,0)\|=\sqrt5\,|n_k|.
\]
所以在上述开区间内 \(x^k\to(c,0)\)，两个子步 \(u^k,w^k\) 都收敛到原解 \((4c,c)\)。若 \(n_0\ne0\)，则 \(\alpha=10\) 时形成二周期，\(\alpha>10\) 时距离发散。

**与标准退化提升的关系。** 采用 Bredies 等 [式 (1.5)–(1.7)](https://arxiv.org/pdf/2109.11481v1#page=2) 和 Evens 等 [引理 3.1](https://arxiv.org/pdf/2305.03605v2#page=15) 在单位步长下的表示。对 \(\zeta=(a,b)\) 置
\[
 Q\zeta=a-b=x,\qquad P=Q^*Q,\qquad
 G\zeta=(A_1a+b,A_2^{-1}b-a),\qquad
 \Phi(x)=(u,2u-x-w).
\]
由两个子步分别得到 \(A_1u=x-u,\ A_2w=2u-x-w\)，故
\[
 G\Phi(x)=(v,-v)=P(\zeta-\Phi(x)),\qquad Q\Phi(x)=Tx .
\]
\(P+G\) 为块下三角矩阵，对角块 \(I+A_1\) 与 \(I+A_2^{-1}\) 均可逆，故 \(\Phi(x)\) 是唯一的提升近端点。由 \(\operatorname{zer}G=\{((4p,p),(3p,p)):p\in\mathbb R\}\) 得 \(Q(\operatorname{zer}G)=S\)。因此 \(d_{\operatorname{zer}G,P}(\zeta)=d_S(x)\)，提升步的半范数等于 \(\|v\|\)，在商空间上得到同一条剖面。完整提升变量无此收敛保证。若两初值之差在 \(\ker Q\) 中，按 \(\zeta^+=(1-\alpha)\zeta+\alpha\Phi(Q\zeta)\) 更新后，差值每步乘以 \(1-\alpha\)，当 \(\alpha=3\) 时会放大。

对任一固定 \(\zeta_*\in\operatorname{zer}G\)，写 \(Q\zeta_*=(p,0)\)，则
\[
 \langle G\Phi(x),\Phi(x)-\zeta_*\rangle
 =\langle v,Tx-(p,0)\rangle=\tfrac25 n(s-p).
\]
仍取 \(n=1,\ s\to-\infty\)，右端无下界，任何固定对称矩阵 \(V\) 的二次型 \(\langle G\Phi(x),VG\Phi(x)\rangle\) 却恒定。这里 \(\Phi(x)\in\operatorname{ran}((P+G)^{-1}P)\) 且 \(G\Phi(x)\in\operatorname{ran}P\)。故在这一表示上，即便采用 Evens 等[定义 2.1 后的受限图条件](https://arxiv.org/pdf/2305.03605v2#page=5)，仍无固定的斜弱 Minty 解，不能直接应用该文假设 II.a3 下的定理 3.3。

比较依赖于度量和表示。若在 DRS 坐标中改用正定矩阵 \(W=\left(\begin{smallmatrix}1&-2\\-2&5\end{smallmatrix}\right)\) 衡量同一迭代，则 \(\|(s,n)\|_W^2=(s-2n)^2+n^2\)，\(Wv=(0,n/5)\)。于是对所有 \(p\) 都有 \(\langle v,y-(p,0)\rangle_W=4\|v\|_W^2\)。此时切向分量为零，仅用一阶界也能得到 \(0<\alpha<10\)。本例中二阶项的增益针对固定欧氏度量下的同一斜率估计，直接分析法向递推或变换度量同样可以得到精确区间。
