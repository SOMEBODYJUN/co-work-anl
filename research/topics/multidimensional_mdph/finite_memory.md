# 有限记忆的距离势、临界速率与原生PDHG

C548-v1。正权任意滞后、临界阶、PDHG原始近端桥和共同证书由反驳席、四维席和主代理独立重构；符号核验已执行。半正定组合是充分证书，不宣称完整算子图插值；已核先例与尚未取得的近例全文均在比较节明列。

令 \(D(x)=d_S(x)^2\)，其中 \(S\) 是有限维实欧氏空间中的非空闭集。以下先处理一个能显式解出常数的算法族，再给出有限方向的一般证书。本文的证明与外部发表优先性分开；所列先例不等于完整全球查新。

<a id="lags"></a>
## 1　任意多滞后统一界

固定 \(m\ge1,\ \beta_i\ge0\ (1\le i\le m)\)，允许任意零系数。记
\[
 B=\sum_i i\beta_i<1,\quad M_2=\sum_i i^2\beta_i,\quad C=M_2+B^2,\quad
 T=\frac C{(1-B)^2},\qquad b_l=\sum_{i=l}^m\beta_i .
\]
在时刻 \(j\)，简写 \(x=x_j,\ x_{-i}=x_{j-i}\)。定义
\[
 u_l=x_{-(l-1)}-x_{-l},\quad d_i=x-x_{-i}=\sum_{l\le i}u_l,\quad
 z=\sum_i\beta_i d_i=\sum_l b_lu_l,\quad x^+=x+z-G . \tag{1}
\]
\(G\) 是算法给出的修正向量。取同一个最近点 \(p\in P_S(x)\)，只要求该步满足
\[
 2\langle G,x+z-p\rangle\ \ge\ (1+a)\|G\|^2,\qquad a\in\mathbb R . \tag{2}
\]
用 \(V=[d_1,\ldots,d_m,G],\ h=(\beta_1,\ldots,\beta_m,-1)^\top\)，在
\(\operatorname{conv}\{0,-e_1,\ldots,-e_m,h\}\) 上要求
\(D(x+Vt)-\|Vt\|^2+t^\top Kt\) 凹，\(K\succeq0\)。零权对应的旧顶点可以去掉。允许 \(K=K_j\) 随步变化，零矩阵永远可行。定义
\[
 A_l=\sum_{i\ge l}(i+B)\beta_i,\quad c_*=\frac C{1-B},\quad
 c_l=\sum_{r=l}^m (A_r+c_* b_r),\qquad
 W=hh^\top+\sum_{i=1}^m\beta_i e_i e_i^\top .
\]
由 \(\sum_l b_l=B,\ \sum_l A_l=C\)，有 \(c_1=c_*\)。

**定理 1。** 对所有初始历史，以下同一势函数非负，且每个符合上述条件的更新满足
\[
 E=D(x)-\sum_l b_lD(x_{-l})+\sum_l c_l\|u_l\|^2,\qquad
 \boxed{\quad E^+-E\le -(a-T)\|G\|^2-\operatorname{tr}(WK).\quad} \tag{3}
\]
此处 \(E^+\) 使用平移一步后的历史。允许 \(a\le0\)，此时是否下降仍需检验整个右端。\(m=1,2,3\) 分别给二、三、四列；只有各 \(\beta_i>0\) 时 \(W\) 才满秩，实际方向数还受 \(V\) 的秩限制。

**证明。** 在 \(0\) 处以同一 \(p\) 对 \(h,-e_i\) 使用单侧支撑
\[
 D(x+Vt)-D(x)\le 2\langle x-p,Vt\rangle+\|Vt\|^2-t^\top Kt .
\]
这来自固定 \(p\) 在 \(\epsilon t\) 处估距后令凹函数的割线参数 \(\epsilon\downarrow0\)，不需唯一投影。按 \(1,\beta_i\) 加权，合成一次项为 \(-2\langle x-p,G\rangle\)。令 \(D_b=D(x)-\sum_l b_lD(x_{-l})\)，则
\[
 \Delta D_b
 = D(x^+)-D(x)+\sum_i\beta_i[D(x_{-i})-D(x)]
 \le \sum_i\beta_i\|d_i\|^2+\|z\|^2-a\|G\|^2-\operatorname{tr}(WK). \tag{4}
\]
这里用 (2) 消去了 \(-2\langle z,G\rangle\)。两次加权平方估计给出
\[
 \begin{aligned}
 \sum_i\beta_i\|d_i\|^2+\|z\|^2&\le \sum_l A_l\|u_l\|^2,\\
 \|u_1^+\|^2=\left\|\sum_l b_lu_l+(1-B)\frac{-G}{1-B}\right\|^2
 &\le \sum_l b_l\|u_l\|^2+\frac{\|G\|^2}{1-B}.
 \end{aligned}
\]
第一行分别用 \(\|d_i\|^2\le i\sum_{l\le i}\|u_l\|^2\) 和
\(\|z\|^2\le B\sum_l b_l\|u_l\|^2\)，后者在 \(B=0\) 时直接成立。记 \(c_{m+1}=0\)，平方记忆的差是
\(c_1\|u_1^+\|^2-\sum_l(c_l-c_{l+1})\|u_l\|^2\)。由 \(c_l-c_{l+1}=A_l+c_1b_l\) 即得 (3)。

非负性可以独立于实际算法证明。从任意历史出发，人为反复取 \(G=0,\ K=0\)。这条辅助序列自动满足 (2)，故 (3) 已证部分给出 \(E\) 非增。每步新速度为 \(\sum_l b_l u_l\)，其范数至多为前 \(m\) 个速度最大范数的 \(B\) 倍。每 \(m\) 步最大范数不超过原来的 \(B\) 倍，故速度可和，所有历史点趋于同一点 \(\bar x\)，从而 \(E\to(1-B)D(\bar x)\ge0\)。这证明了任意历史的非负性，完全不要求辅助序列由算子生成。证毕。

**真残差与量词。** 给定任意算子 \(F:\mathbb R^n\rightrightarrows\mathbb R^n\)，取 \(S\subseteq\operatorname{zer}F,\ \lambda>0,\ \rho\ge0\)。调用
\[
 y=x^+\in (I+\lambda F)^{-1}(x+z),\quad
 g=(x+z-y)/\lambda\in F(y),\quad G=\lambda g.
\]
若某个 \(p\in P_S(x)\) 满足 \(\langle g,y-p\rangle\ge-\rho\|g\|^2\)，则 (2) 中 \(a=1-2\rho/\lambda\)。单个固定零锚 \(x_*\) 的条件允许 \(S=\{x_*\}\) 及 \(K=0\)。对非单点 \(S\) 需另证上述同锚条件，全解条件是充分条件。设有一个与步数及前缀长度无关的常数 \(\eta>0\)，使每个实际有限前缀上有
\((a-T)\|G\|^2+\operatorname{tr}(WK)\ge\eta\|G\|^2,\ \eta>0\)。则
\[
 \min_{0\le j<N}d(0,F(y_j))^2\le \frac1N\sum_{j<N}\|g_j\|^2
 \le\frac{E_0}{\eta\lambda^2N}. \tag{5}
\]
常历史初值得 \(E_0=(1-B)D(x_0)\)。无限轨道上 \(g_j\to0\)，全图闭时 \(y_j\) 的聚点为零点。若要覆盖某个初态域上全部允许轨道，必须保证其中每个可达状态有允许输出、每个允许输出均满足各步假设并保持状态域。完整预解式的全部分支结论还须把允许输出取为完整纤维。此定理对任何有限前缀有效，本身不保证预解式存在。

**四列算例。** 取 \(\beta=(1/10,1/30,1/60)\)。则 \(B=13/60,\ M_2=23/60,\ T=1549/2209\)。若 \(\rho/\lambda=1/10\)，零曲率已给 \(a-T=1091/11045>0\)。相应四维单纯形用到四条由当前点出发的弦，每条有正权。曲率项按 (3) 继续扣减，单独查询每条实际弦的最优一维常数也可逐项支配它。


<a id="sharp-lags"></a>
## 2　常历史下的临界值与最优平方和常数

**定理 2。** 固定定理 1 的 \(m,\beta_i\) 与 \(\lambda,\rho\)，令 \(a=1-2\rho/\lambda\)。在单零锚、常历史 \(x_{-m}=\cdots=x_0\) 的类别中，下列边界已由二维全域单值线性算子实现或逼近。这些算子的预解式对每个输入均单值存在，且满足全图两点下界
\(\langle g-g',y-y'\rangle\ge-\rho\|g-g'\|^2\)。

* \(a>T\) 时，\(\sum_{j\ge0}\|G_j\|^2\le (1-B)D(x_0)/(a-T)\)，其右端常数不可一致减小。
* \(a<T\) 时，存在轨道发散且残差不趋于零。
* \(a=T\) 时，不能以任何只依赖这些固定参数的有限常数 \(L_0\) 保证
\(N\min_{j<N}\|G_j\|^2\le L_0 D(x_0)\)。此下界本身不推出某一固定轨道发散。

因此正区间内的最优性针对平方和界。此处没有把 (5) 的最佳迭代常数也宣布为最优。

**证明。** 将 \(\mathbb R^2\) 写成 \(\mathbb C\)。置 \(\nu=\rho/\lambda\)，取充分小的 \(\omega>0\)，令
\[
 \lambda F(y)=\delta y,\qquad \delta=-\nu\omega^2+\mathrm i\omega .
\]
零点只有 \(0\)，\(1+\delta\ne0\) 且
\(\operatorname{Re}\delta+\nu|\delta|^2=\nu^3\omega^4\ge0\)，故上述全部算子条件成立。递推为
\[
 (1+\delta)x_{j+1}=(1+\textstyle\sum_i\beta_i)x_j-\sum_i\beta_i x_{j-i} .
\]
特征根 \(r=\exp(v)\) 在 \(1\) 附近满足
\[
 \delta=\left[1+\sum_{i=1}^m\beta_i(1-e^{-iv})\right]e^{-v}-1
 =-(1-B)v+\tfrac12(1-2B-M_2)v^2+O(v^3), \tag{6}
\]
其中指数中的 \(i\) 是正整数下标，虚数单位写作 \(\mathrm i\)。局部解析反函数给
\[
 v=-\frac{\delta}{1-B}+\frac{1-2B-M_2}{2(1-B)^3}\delta^2+O(\delta^3),\quad
 \log|r|=\frac{T-a}{2(1-B)}\omega^2+O(\omega^4). \tag{7}
\]
最后余项为四阶是因为换 \(\omega\) 的符号只使 \(v\) 取复共轭。

需核实常历史确实激活该根。取 \(x_{-m}=\cdots=x_0=1\)，以 \(L_\delta\) 表示上式的伴随矩阵，状态次序为当前点至最旧点。在 \(\delta=0\) 时，用当前点和 \(m\) 个相邻速度作坐标，速度子矩阵的 \(m\) 次方在最大范数下至多为 \(B<1\)，其余一个根为单根 \(1\)。取固定圆 \(|\zeta|=\theta<1\) 包住全部速度根。小 \(\delta\) 时仅 \(r\) 在圆外。由矩阵预解式的围道积分，有
\[
 x_j=\gamma(\delta)r^j+O(|\delta|\theta^j),\qquad \gamma(\delta)=1+O(|\delta|),\qquad j\ge0. \tag{8}
\]
具体地，圆内部分为 \((2\pi\mathrm i)^{-1}\oint\zeta^j(\zeta I-L_\delta)^{-1}{\bf1}\,d\zeta\) 的第一分量。它在 \(\delta=0\) 为零，且圆上预解式之差一致为 \(O(|\delta|)\)。圆外简单极点的贡献在 \(j=0\) 由余量确定，故 (8) 的常数与 \(j\) 无关。取 \(|r|>\theta\)，于是 \(|x_j|=(1+O(\omega))|r|^j\) 对全时一致。

当 \(a<T\)，(7) 使 \(|r|>1\)。当 \(a=T\)，取 \(N=\lfloor\omega^{-3}\rfloor\)，前 \(N\) 步 \(|x_{j+1}|\to1\) 一致，而 \(\|G_j\|^2=|\delta x_{j+1}|^2\)，故 \(N\min_{j<N}\|G_j\|^2\to\infty\)。当 \(a>T\)，
\[
 \sum_{j\ge0}\|G_j\|^2=(1+O(\omega))|\delta|^2\frac{|r|^2}{1-|r|^2}
 \longrightarrow\frac{1-B}{a-T}.
\]
上界由 (3) 已得。证毕。

<a id="pdhg"></a>
## 3　原生多滞后 PDHG 与非凸两近端反例

在 \(\operatorname{dom}f\times\operatorname{dom}g\) 上考虑鞍函数 \(f(u)+\langle Lu,v\rangle-g(v)\)。假设 \(f,g\) 真、下半连续，分别在加上 \(\ell_f\|\cdot\|^2/2,\ell_g\|\cdot\|^2/2\) 后凸，\(\ell_f,\ell_g\ge0\)。将 \(\partial f\) 定义为加二次项后的凸次梯度减去 \(\ell_f I\)，\(\partial g\) 同理。目标是完整驻点图
\[
 \mathcal A(u,v)=(\partial f(u)+L^\top v,\ \partial g(v)-Lu)
\]
的零点。非凸时不把驻点称作全局鞍点。选 \(\tau,\sigma>0\)，满足
\[
 \tau\ell_f<1,\quad\sigma\ell_g<1,\quad\tau\sigma\|L\|^2<1,\qquad
 P=\begin{pmatrix}\tau^{-1}I&-L^\top\\-L&\sigma^{-1}I\end{pmatrix}\succ0.
\]
最后的正定性由 Schur 补得到。令 \(X=(u,v)\)，在**两次近端之前**取
\(\bar X=(\bar u,\bar v)=X+\sum_i\beta_i(X-X_{-i})\)，再依次求
\[
 u^+=\operatorname{prox}_{\tau f}(\bar u-\tau L^\top\bar v),\qquad
 v^+=\operatorname{prox}_{\sigma g}(\bar v+\sigma L(2u^+-\bar u)). \tag{9}
\]
每个近端均按原欧氏距离极小化。加二次项后的凸函数有仿射下界，故各个近端目标强凸且强制，对每一输入都有唯一全局极小点。逐行展开最优性条件恰得
\[
 R=P(\bar X-X^+)\in\mathcal A(X^+). \tag{10}
\]
反向从 (10) 的第一行再第二行可恢复两个强凸极小点，故没有额外的代数预解分支。常历史固定点恰是上述零点。

**推论 3。** 取非空闭 \(Z\subseteq\operatorname{zer}\mathcal A\)。若在实际图点有同一个 \(P\) 度量下的旧点最近锚 \(Q\in P_Z^P(X)\) 满足
\[
 \langle R,X^+-Q\rangle\ge-\nu\langle R,P^{-1}R\rangle,\qquad\nu\ge0, \tag{11}
\]
则定理 1 可取 \(a=1-2\nu,\ x=P^{1/2}X,\ S=P^{1/2}Z,\ G=P^{-1/2}R\)。确实，(10) 给 \(x^+=x+z-G\)，(11) 给 (2)。若
\(\eta=1-2\nu-T>0\)，则
\[
 \sum_{j<N}\langle R_j,P^{-1}R_j\rangle
 \le\frac{E_0-\sum_{j<N}\operatorname{tr}(WK_j)}{\eta},\qquad
 \min_{j<N}d(0,\mathcal A(X_{j+1}))^2
 \le\frac{\lambda_{\max}(P)E_0}{N\eta}. \tag{12}
\]
若 \(\eta\le0\)，仍可直接检验 (3) 的整项。如仅有一个固定零锚满足 (11)，取单点 \(Z\) 即可。凸 \(f,g\) 时由两凸次梯度的单调性和交叉项相消，(11) 对全部零锚取 \(\nu=0\)。一般弱凸性本身不保证 (11)。这一步证明用的是选出图值对真残差的上界，不把原位置移当作真残差。

**同一算法族中的锐性。** 固定 \(\nu\ge0\)，取实一维的两个变量，\(\tau=\sigma=1,\ L=\omega\in(0,1)\)，
\[
 f(u)=\mu u^2/2,\quad g(v)=\mu v^2/2,\qquad
 \mu=-\frac{\nu\omega^2}{1+\omega},\qquad
 A=\begin{pmatrix}\mu&\omega\\-\omega&\mu\end{pmatrix}.
\]
对充分小的 \(\omega>0\)，\(1+\mu>0\)，(9) 的两次近端都是输入除以 \(1+\mu\)，\(P\) 的特征值为 \(1\pm\omega\)。零点只有原点。对任意 \(X\) 有
\[
 \langle AX,X\rangle+\nu\langle AX,P^{-1}AX\rangle
 \ge\left(\mu+\nu\frac{\mu^2+\omega^2}{1+\omega}\right)\|X\|^2\ge0 .
\]
故 (11) 全图成立。若 \(\nu>0\)，两项都非凸，图不单调。若 \(\nu=0\)，这是非零耦合的双线性鞍问题。

白化矩阵 \(H=P^{-1/2}AP^{-1/2}\) 的迹和行列式分别为 \(2\mu/(1-\omega^2)\) 和 \((\mu^2+\omega^2)/(1-\omega^2)\)。其正虚部特征值为
\[
 \delta=\frac{\mu+\mathrm i\omega\sqrt{1-\omega^2-\mu^2}}{1-\omega^2}
 =-\nu\omega^2+\mathrm i\omega+O(\omega^3).
\]
令 \(a_0=\operatorname{Re}\delta,\ b_0=\operatorname{Im}\delta\)。以
\(e_1,(H-a_0I)e_1/b_0\) 为实基，Cayley–Hamilton 等式将 \(H\) 化为复乘 \(\delta\)。此基趋于正交基 \(e_1,-e_2\)，范数失真一致为 \(1+O(\omega)\)。取白化后常初值 \(e_1\)，则 (6)–(8) 原样适用，只须将 (7) 最后的余项改为 \(O(\omega^3)\)。当 \(a=T\) 取 \(N=\lfloor\omega^{-5/2}\rfloor\)。由于 \(P\to I\)，真实残差 \(\|AX^+\|=\|R\|\) 与 \(\|G\|\) 也只差一致因子 \(1+O(\omega)\)。因此 \(a<T\) 的发散、\(a=T\) 无统一 \(O(1/N)\) 最佳迭代平方残差常数，以及 \(a>T\) 时 (12) 第一式的最优平方和常数均在原生 PDHG 类中成立。这里固定的是 \(\nu,\beta_i,\tau=\sigma=1\)，允许问题数据 \(L,f,g\) 变化。没有断言每个给定的 \(L\) 都有同一必要条件。


<a id="critical"></a>
## 4　正惯性的临界速率

**定理 4。** 在定理 1 中假设 \(0<B<1,\ a\ge T\)，并对一个固定 \(p\in S\) 在每步都成立 (2)。以下用单点集 \(\{p\}\) 构造 \(E\)，不要求 \(p\) 是原集合的最近锚。令
\[
 M^2=\max\big\{\max_{-m\le i\le0}\|x_i-p\|^2,\ E_0/(1-B)\big\},\qquad U_j=x_j-x_{j-1}.
\]
则
\[
 \begin{aligned}
 \sup_{j\ge0}\|x_j-p\|&\le M,\qquad
 c_1 b_1\sum_{j\ge0}\|U_{j+1}-U_j\|^2\le E_0,\\
 \sum_{j<N}\|G_j\|^2
 &\le(1+B)^2\left[\sum_{i=1-m}^0\|U_i\|^2+4M^2+
 M\sqrt{\frac{(N-1)E_0}{c_1 b_1}}\right] . \tag{13}
 \end{aligned}
\]
无限轨道还满足 \(G_j\to0\) 和 \(N^{-1}\sum_{j<N}\|G_j\|^2=o(N^{-1/2})\)。若为第 1 节的近端法且全图闭，(2) 对**所有零锚**都成立，则轨道收敛到某个零点。第 3 节的 PDHG 也可在白化后应用此结论，其两个弱凸次梯度图闭，因为凸次梯度图闭，减去连续线性项保持图闭。

特别地，\(a=T\) 且常历史时，(13) 给出
\[
 \min_{j<N}\|G_j\|^2
 \le \frac1N\sum_{j<N}\|G_j\|^2
 \le (1+B)^2\left(\frac4N+\sqrt{\frac{1-B}{c_1 b_1 N}}\right)\|x_0-p\|^2 .
\]
在定理 2 的全图两点类中，对每个充分大的 \(N\) 都有二维问题使最佳平方残差达到 \(N^{-1/2}\) 量级。对第 3 节的凸双线性 PDHG，\(T=1,\nu=0\) 时同阶下界也成立。这个下界跨问题取最坏值，不能用来否定每条固定轨道上的小 \(o\)。

**证明。** 因 \(E_j\le E_0\)，有
\(\|x_j-p\|^2\le E_0+\sum_l b_l\|x_{j-l}-p\|^2\)，归纳得第一项。保留定理 1 第二个加权平方估计的余量
\[
 c_1\left(\sum_l b_l\|u_l-u_1^+\|^2+
 (1-B)\left\|-\frac{G}{1-B}-u_1^+\right\|^2\right),
\]
其中 \(l=1\) 项恰为 \(c_1 b_1\|U_{j+1}-U_j\|^2\)，两因子均为正。累加 (3) 的含余量版本即得第二项。分部求和给
\[
 \sum_{n=1}^N\|U_n\|^2
 =\langle x_N-p,U_N\rangle-\langle x_0-p,U_1\rangle+
 \sum_{n=1}^{N-1}\langle x_n-p,U_n-U_{n+1}\rangle
 \le 4M^2+M\sum_{n=1}^{N-1}\|U_n-U_{n+1}\|.
\]
由 \(G_j=\sum_l b_l U_{j-l+1}-U_{j+1}\)，对有限向量列使用三角不等式得
\(\sum_{j<N}\|G_j\|^2\le(1+B)^2\sum_{n=1-m}^N\|U_n\|^2\)。用 Cauchy–Schwarz 即得 (13)。将差分和先切去固定前缀，再令尾部平方和趋于零，得到小 \(o\)。

对每个固定 \(k\ge1\)，\(U_n\) 与 \((x_{n+k}-x_n)/k\) 的差趋于零，因为有限个相邻速度差均趋于零。故 \(\limsup_n\|U_n\|\le2M/k\)，令 \(k\to\infty\) 即得 \(U_n\to0,\ G_n\to0\)。全图闭时任取聚点 \(p_\infty\) 都是零点。若所有零锚都可用，则 \(E_j\) 换取锚 \(p_\infty\) 后仍单调且非负，又因历史速度趋零而等于 \((1-B)\|x_j-p_\infty\|^2+o(1)\)。沿收敛子列该势趋零，故全序列收敛。严格侧 \(a>T\) 上的点收敛也由同一证明得到。

最后，取定理 2 中 \(\omega=N^{-1/4}\)，(7) 给 \(|\log|r||\le C_0\omega^4\)。由 (8)，前 \(N\) 步 \(\|G_j\|^2\ge \tfrac14 e^{-2C_0}\omega^2\) 对充分大的 \(N\) 一致成立。本例 \(F\) 本身单值，故 \(\|G\|^2=\lambda^2d(0,F(y))^2\)。凸 PDHG 在 \(\nu=0\) 时 \(\delta=\mathrm i\omega/\sqrt{1-\omega^2}\)，同样保留四阶余项，并可由范数等价传回原变量。对于 \(\nu>0\) 的 PDHG 例，第 3 节只证等号处不可能统一达到 \(O(1/N)\)，尚未用它证明 \(N^{-1/2}\) 最优。证毕。

**无惯性例外。** 若 \(B=0\)，(1) 即普通近端修正。严格侧由 (3) 直接得残差平方可和，取单锚时距离不增，闭图加全零锚同样给点收敛。临界 \(a=T=0\) 则可取 \(F=-2I/\lambda\)，唯一预解为 \(-I\)，全图两点下界取等，除零点外轨道在两点间反复。因此 (13) 的正惯性条件不可删。


<a id="finite"></a>
## 5　有限方向、有限记忆的共同计算

固定一步的方向矩阵 \(V\)，其列为这一步用到的物理向量，不强求独立。记 \(C_V=V^\top V,\ [v,w]=\langle Vv,Vw\rangle,\ |v|^2=[v,v]\)。图点 \(y_l=x-Vw_l,\ g_l=Vr_l\in F_l(y_l)\) 可属于不同算子。同一个 \(p\in P_S(x)\) 须满足
\(\langle g_l,y_l-p\rangle\ge-\rho_l\|g_l\|^2\)，这里 \(\rho_l\) 可为有符号上界。取旧点 \(x_i^-=x-Vv_i\)、外锚 \(u_b=x+Vt_b\)，以及非负数 \(\beta_i,\kappa_b,s_l\)。约定
\[
 h=\sum_i\beta_i v_i+\sum_b\kappa_b t_b-\sum_l s_l r_l,\qquad x^+=x+Vh,\qquad
 W=hh^\top+\sum_i\beta_i v_iv_i^\top . \tag{14}
\]
对下述含距离的情形，在 \(0,h,-v_i\) 的凸包上取同一曲率矩阵 \(K\)。求值点 \(y_l\) 和外锚若不对其求距，无须在此凸包内，算子假设仍需逐一在求值点成立。

**定理 5。** 若非负势 \(E_j\) 的一步差恰为
\[
 \Delta E=\alpha\big[D(x^+)-D(x)+\sum_i\beta_i(D(x_i^-)-D(x))\big]
       +\alpha\sum_b\kappa_b D(x)+\Delta M,\qquad \alpha\ge0 ,
\]
其中 \(\Delta M\) 可为有限历史的二次型差。若 \(\alpha=0\)，只用记忆差，无须距离、曲率及单锚前提。则
\[
 \Delta E\le\alpha\sum_b\kappa_b\|u_b-p\|^2-\alpha\operatorname{tr}(WK)+\mathcal Q,
 \quad
 \mathcal Q=\Delta M+\alpha\left[
 \langle W,C_V\rangle_{\rm tr}-\sum_b\kappa_b|t_b|^2
 +2\sum_l s_l(\rho_l|r_l|^2-[w_l,r_l])\right]. \tag{15}
\]
因而若对候选参数能验证
\[
 -\mathcal Q-\sum_l\eta_l|r_l|^2=\langle H,C_V\rangle_{\rm tr}+\sum_t\mu_t L_t,\qquad
 H\succeq0,\quad \mu_t\ge0,\quad L_t\ge0, \tag{16}
\]
其中 \(\eta_l\) 可先作为实系数核验恒等式；只有非负系数对应有效的残差平方扣减；负系数项须保留或移至右侧，不能直接删去。这里 \(L_t\) 取自已证的图条件或记忆更新，如
\(L^2\|y_i-y_j\|^2-\|g_i-g_j\|^2\) 或 \(2\langle g_i-g_j,y_i-y_j\rangle+2\rho\|g_i-g_j\|^2\)。同算子、同尺度及实际可用的点对均须写明。线性关系可先消元。给定步长、节点和 \(\alpha\) 时，若记忆矩阵与各乘子线性进入，(16) 就是半正定可行性问题。非负势另核，不能由一步差自动推断。允许以一个可证的下界 \(E_N\ge-L_N\) 代替非负性，在求和上界中加 \(L_N\)。

**证明。** 对 \(h,-v_i\) 以 \(1,\beta_i\) 作同锚支撑加权。一次项中旧点各方向相消，外锚使用
\(2\langle x-p,u_b-x\rangle=\|u_b-p\|^2-D(x)-\|u_b-x\|^2\)，图方向使用
\(-\langle x-p,g_l\rangle\le \rho_l\|g_l\|^2-[w_l,r_l]\)，得 (15)。(16) 的各项非负，逐步相加即得所述结论。由各列间欧氏内积组成的任意二次型都可写成 \(\langle H,C_V\rangle_{\rm tr}\)，所以同一计算允许新旧记忆混合。这里只给可核的充分证书，图值、原始近端、绝对高度及不同步之间的联合可实现性并未自动获得。

下表中 \(z=\sum_i\beta_i d_i\)，\(w=x-y\) 为物理向量。除最后一行外均取 \(\alpha=1\)，每步只用一个图方向。

| 更新 | 实际方向 \(x^+-x\) | \(w\) | 记忆 \(M\) 与需核的额外数据 |
|---|---|---|---|
| 约束或无约束 EG+ | \(-s g\) | \(\gamma d\) | \(M=0,\ \|g-d\|\le\gamma L\|d\|\) |
| OGDA+ | \(-s g\) | \(a d\) | \(M=a\|g-d\|^2,\ d^+=g,\ \|g^+-g\|\le\|s g+a(g-d)\|\) |
| 多滞后近端法 | \(z-\lambda g\) | \(\lambda g-z\) | \(M=\sum c_l\|u_l\|^2\)，历史距离按 (4) |
| 多滞后 PDHG | \(z-G\) | \(G-z\) | 同上，(9)–(11) 给白化图值 \(G\) |
| Halpern 松弛近端法 | \(\kappa(u-x)-(1-\kappa)t g\) | \(\lambda g\) | \(M=0,\ \kappa=1/(j+2),\ \alpha=j+2,\ E_j=(j+1)D(x_j)\) |

### 5.1　两种预测步只换一条 Lipschitz 不等式

**约束 EG+。** 令 \(A\) 为极大单调，\(F\) 为全域 \(L\)-Lipschitz，\(L>0\)，取
\[
 y=J_{\gamma A}(x-\gamma F(x)),\quad d=(x-y)/\gamma,\quad
 g=d-F(x)+F(y)\in(A+F)(y),\quad a=\gamma L\in(0,1].
\]
极大单调预解式全域单值。\(A=0\) 时 \(d=F(x),g=F(y)\)。取 \(\rho\) 为 \(A+F\) 的同锚亏损。由一条非负图约束和一个平方，
\[
 2a\langle d,g\rangle-\frac{2a}{1+a}\|g\|^2
 =a^2\|d\|^2-\|g-d\|^2+\frac{1-a}{1+a}\|g-(1+a)d\|^2 .
\]
因为 \(a>0\)，除以 \(a\) 再代入 (15) 得
\[
 -\Delta D\ge s[2\gamma/(1+\gamma L)-2\rho-s]\|g\|^2+h^\top Kh . \tag{17}
\]
该式直接保留一个合法的图值，可取非光滑约束，且 \(d(0,(A+F)(y))\le\|g\|\)。若在同一图点改用自适应步长，并有 \(\|g\|>0\)，取 \(s=\theta(\gamma\langle d,g\rangle/\|g\|^2-\rho)>0,\ 0<\theta<2\)，不放缩内积时即得下降量 \((2/\theta-1)s^2\|g\|^2+h^\top Kh\)；\(g=0\) 已是零点。

**OGDA+。** 此处全域单值算子 \(F\) 已除以其原 Lipschitz 界 \(L>0\)，故常数至多为 \(1\)，亏损参数乘 \(L\)。令 \(g=F(y),\ d\) 为上一次图值，\(y=x-a d,\ x^+=x-sg\)，\(0<a<1,\ s>0\)。由 \(y^+-y=-sg-a(g-d)\)，(16) 的右端恰为
\[
 a\big(\|s g+a(g-d)\|^2-\|g^+-g\|^2\big)
 +a(1-a^2)\left\|g-d-\frac{s}{1-a}g\right\|^2 .
\]
在 (16) 左端取 \(\eta=s[2(a-\rho)-s(1+a)/(1-a)]\)，无须再次选 Young 参数。若以 \(d_0=F(y_0),\ x_0=y_0+a d_0\) 开始，初始记忆为零。\(s=a\gamma\) 时，任意 \(\Lambda\ge0\) 满足
\[
 a\le\frac{2-\Lambda\gamma-\gamma}{2-\Lambda\gamma+\gamma},\qquad
 0\le\Lambda\le2/\gamma,\quad 0<\gamma\le1
 \quad\Longrightarrow\quad
 \eta\ge a\gamma(a\Lambda\gamma-2\rho). \tag{18}
\]
只在最后系数为正时换算速率。以 \(S=\{x_*\}\) 并乘回 \(L^2\)，便是原尺度上的均方界。(17)–(18) 的当前距离只读最终图方向的一维曲率；两列形式本身没有给出新的混合曲率收益。

### 5.2　Halpern 的两个不同前提

设 \(x_0=u,\ y_j\in J_{\lambda F}(x_j),\ g_j=(x_j-y_j)/\lambda,\ t>0\)，按表中最后一行更新。令 \(\rho\ge0\) 为单步同锚亏损。由 (15) 对 \(u-x,g\) 配方得
\[
 \Delta E\le \|u-p\|^2-\frac{j+1}{j+2}\|u-x+t g\|^2
 -(j+1)t[2(\lambda-\rho)-t]\|g\|^2-(j+2)h^\top Kh . \tag{19}
\]
若 \(\|u-p\|\le R_0,\ 0<t<2(\lambda-\rho)\)，则
\(\min_{j<N}d(0,F(y_j))^2\le 2R_0^2/[Nt(2(\lambda-\rho)-t)]\)。固定零锚可取 \(R_0=\|u-x_*\|\)。

要得到下面的末点界，再假定存在一个固定零锚 \(p\) 满足每步的单锚条件，并且连续两次调用满足两点条件
\(\langle g_{j+1}-g_j,y_{j+1}-y_j\rangle\ge-\rho\|g_{j+1}-g_j\|^2\)。记 \(r_j=t g_j,\ \Delta r=r_{j+1}-r_j,\ \Delta x=x_{j+1}-x_j\)，允许
\[
 x_{j+1}-u=\frac{j+1}{j+2}(x_j-u-r_j+e_j).
\]
\(e_j\) 是实际更新误差，精确法为零。此处在 (15) 取 \(\alpha=0\)，记忆势在终点允许为负。令
\(P_j=j(j+1)\|r_j\|^2+2(j+1)\langle r_j,x_j-u\rangle\)，代入更新消去 \(x_{j+1}-u\) 得恒等式
\[
 \Delta P=(j+1)(j+2)
 \left(\|\Delta r\|^2-2\langle\Delta r,\Delta x\rangle+2\langle\Delta r,e_j\rangle\right)
 +2(j+1)\langle r_j,e_j\rangle. \tag{20}
\]
两点条件给 \(\langle\Delta r,\Delta x\rangle\ge(\lambda-\rho)\|\Delta r\|^2/t\)，固定零锚 \(p\) 的单锚条件给 \(\langle r_j,x_j-p\rangle\ge(\lambda-\rho)\|r_j\|^2/t\)。精确时 \(t\le2(\lambda-\rho)\) 即有 \(P_j\le P_0=0\)，故
\(\|g_j\|\le2\|u-p\|/[t(j+1)]\)。

在近似预解的情形，取整数 \(N\ge1\)，令 \(t=\alpha_0\lambda=\lambda-\rho>0,\ \|e_j\|\le\alpha_0\epsilon_j\)，记 \(R_j=x_j-y_j\)。沿用 (16) 的配方法，将下列已知误差项移至左侧
\[
 B_j=(j+1)(j+2)\|e_j\|^2+2(j+1)\langle r_j,e_j\rangle .
\]
具体地，(20) 使余项成为一个平方与一条两点不等式之和，
\[
 B_j-\Delta P=(j+1)(j+2)
 \left[\|\Delta r-e_j\|^2+2(\langle\Delta r,\Delta x\rangle-\|\Delta r\|^2)\right]\ge0 .
\]
终点由固定零锚另行估计，得到
\[
 P_N\ge(N+1)\big((N+2)\|r_N\|^2-2\|r_N\|\|u-p\|\big)
 \ge \tfrac12 N(N+1)\|r_N\|^2-\frac{2(N+1)}{N+4}\|u-p\|^2 .
\]
于是
\[
 \frac{N(N+1)}4\|R_N\|^2-\frac{N+1}{(N+4)\alpha_0^2}\|u-p\|^2
 \le\sum_{j<N}\left(\frac{(j+1)(j+2)}2\epsilon_j^2+(j+1)\|R_j\|\epsilon_j\right). \tag{21}
\]
另有 \(\|x_N-p\|\le\|u-p\|+\alpha_0\sum_{j<N}(j+1)\epsilon_j/(N+1)\)，因为 \(\|x_j-p-r_j\|\le\|x_j-p\|\)，对更新用三角不等式后累加即可。(21) 中 \(R_N\) 以精确 \(y_N\) 定义，不把近似点的位移冒充真实图残差。恒等式 (20) 的增益来自另加两点信息，单锚与曲率支撑都不能直接给出这一步。


<a id="sources"></a>
## 6　按同一输出比较原证明

以下只比较原文中可逐项映射的部分。覆盖同一递推、推出同一个残差常数以及得到全部原结论，是三个不同的问题。

**CEG+。** [Pethick、Latafat、Patrinos、Fercoq、Cevher，ICLR 2022，Assumption I，Corollary 3.2，式 (3.3)、(B.1)、(B.6)](https://ftp.esat.kuleuven.be/pub/sista/platafat/22-66.pdf)。原文的 \(\rho_{\rm p}>-1/(2L)\) 是下界的有符号系数。对任一原文容许的固定零锚，令 \(\rho=-\delta,\ -\gamma/2<\delta\le\rho_{\rm p},\ s=\gamma\bar\alpha,\ 0<\bar\alpha<1+2\delta/\gamma\)。原文 \(H=I-\gamma F,\ Hx-Hy=\gamma g\)。用 \(2/(1+\gamma L)\ge1\)，(17) 即给 \(\bar\alpha(1+2\delta/\gamma-\bar\alpha)\|Hx-Hy\|^2\)，故恢复整个约束 (3.3)。固定锚时 \(x\) 有界，\(y=J_{\gamma A}(x-\gamma F(x))\) 有界，图闭与 \(g\to0\) 给出 \(y\) 的聚点结论。若 \(\gamma L<1\)，则 \((1-\gamma L)\|d\|\le\|g\|\) 使 \(x-y\to0\)，再对所有零锚用距离不增即得原文的附加收敛结论。原文 (B.6) 后本已直接平方展开，单独看定步长证明，节省很少。相对其自适应步的 (B.2)–(B.5)，(15) 可省半空间投影的构造，但参数下界和有界性仍需证明。未使用变步长极限下界来替换任意有限前缀的最小系数。

**OGDA+。** [Böhm，arXiv:2201.12247v3，Assumption 1，Algorithm 1，Theorem 3.1，Appendix A.1，Lemma A.1、Theorem A.1，式 (9)–(16)](https://arxiv.org/pdf/2201.12247)。令 \(a=L a_{\rm p},\ 2\rho=L\rho_{\rm p},\ \Lambda=\lambda_{\rm p}\)。原文 Assumption 1 的锚 \(x_*\) 未明定为零点。这里 \(a_{\rm p}\Lambda\gamma>\rho_{\rm p}\)、\(a=L a_{\rm p}<1\) 和 \(\Lambda\gamma\le2\) 给出 \(\rho_{\rm p}/2<1/L\)。任选 \(\tau\in(\rho_{\rm p}/2,1/L)\)，压缩映射 \(v\mapsto x_*-\tau F_{\rm orig}(v)\) 有不动点 \(v\)。代入原文弱 Minty 条件得
\(-\tau\|F_{\rm orig}(v)\|^2\ge-(\rho_{\rm p}/2)\|F_{\rm orig}(v)\|^2\)，故 \(v=x_*\) 且 \(F_{\rm orig}(x_*)=0\)。初始 \(y_{-1}=y_0\)，故 \(x_0=y_0+a_{\rm p}F_{\rm orig}(y_0)\)。初始记忆为零，末端非负。因此 (18) 给原文 Theorem A.1 的
\[
 \frac1N\sum_{j<N}\|F_{\rm orig}(y_j)\|^2\le
 \frac{\|y_0+a_{\rm p}F_{\rm orig}(y_0)-x_*\|^2}
 {N a_{\rm p}\gamma(a_{\rm p}\Lambda\gamma-\rho_{\rm p})}.
\]
取 \(\Lambda=1/\gamma\) 恢复 Theorem 3.1。原文 (9) 对辅助点平方展开，与本方法相同。实质压缩是让一条 Lipschitz 约束直接支付下一步记忆，在 (16) 把余项写成一个平方，不再需要 (10) 的混合项重排、(12)–(15) 的附参数估计及 (16) 的二次根判断。调节 \(\Lambda\) 所得的参数区间已在原文，不作新范围主张。

**惯性近端法。** [Maulén、Fierro、Peypouquet，arXiv:2210.03791v4，式 (1)、(8)–(18)，Hypotheses A、B 与 Theorem 4](https://arxiv.org/pdf/2210.03791)。以其常参数 \(\beta,\theta\) 和准非扩张映射 \(U\) 为输入，令 \(q=x+\beta d,\ G=\theta(q-Uq)\)。则 (2) 对每个固定点成立，\(a=(1-\theta)/\theta\)。反向，对全域单值 \(J\) 且 (2) 在每个输入对所有零锚成立时，\(U=I+(J-I)/\theta\) 准非扩张。\(m=1\) 下的严格门正是其 (18)。令 \(\epsilon=a(1-\beta)^2-\beta(1+\beta)>0\)，其 (17) 后对 \(\sum\|G\|^2\) 的显式系数是 \((1+\beta)^2/\epsilon\)，(3) 对常历史给 \((1-\beta)^3/\epsilon\)。原文 (8) 与本式 (4) 其实相同，区别在直接为真实修正配权，省去先控速度和再由速度反估残差的损失。原文 (16) 也保留了二阶差，单滞后等号下可把它接到第 4 节的分部求和。其变参数结论并未在此重做。

**原生惯性 PDHG。** [Chan、Ma、Yang，Optimization Online 版本，Algorithm 10，Theorem 3.3，式 (3.8)、(3.11)–(3.12)](https://optimization-online.org/wp-content/uploads/2014/09/4533.pdf)。在凸问题中以此处 \(g=g_{\rm p}^*\)，取常历史、常参数 \(\beta\) 且 \(m=1,\ 0\le\beta<1/3\)。其 \(G\) 度量即此处 \(P\)，原文 \(\|w^{j+1}-\widehat w^j\|_G^2\) 恰为 \(\langle R_j,P^{-1}R_j\rangle\)。对同一初始距离和同一输出，(3.11) 的 \(1+2/(1-3\beta)\) 可由 (12) 改为 \((1-\beta)^3/(1-3\beta)\)。后者还是平方和问题的最优统一系数。平方可和给尾半段最佳值 \(o(1/N)\)，正惯性时定理4给出点收敛，零惯性用其末尾“无惯性例外”的严格侧。原文已通过预条件 PPA 导入结论，桥本身无明显压缩，新增的是常参数定量界、临界阶和非凸原生例。未重复其非降变惯性结论。

**两个更近的分支。** [Iyiola、Shehu，arXiv:2207.09668v1，式 (16)–(17)、(43)、(59)–(60)，Algorithms 1、4 与 Theorems 3.2、3.4](https://arxiv.org/pdf/2207.09668) 已有二滞后近端法与 PDHG。其相邻速度权为 \((\theta,\delta)=(\beta_1+\beta_2,\beta_2)\)，且 \(\delta\le0\)。在此处非负权族内仅 \(\delta=0\) 重叠，完整的有符号比较另见[频率判据](signed_memory.md#signed)。[Evens、Latafat、Patrinos，arXiv:2312.06540v3，Assumption I、Theorem 2.1、Lemma 3.2](https://arxiv.org/pdf/2312.06540) 已给非单调 CPA 与预条件近端法的连接。无惯性时若原文要求的固定零锚集满足 (11) 的全图条件，取其 \(V=-\nu P^{-1},\ \bar\eta=-\nu\)，原文松弛 \(1<2(1-\nu)\) 正是本文 \(a>0\)。本节的图闭和完整输入覆盖由两近端保证。这里没有导入其半正定预条件、一般矩阵亏损或变松弛全部结论，也没有把 \(V\) 与轮廓曲率 \(K\) 混为一物。

**Halpern。** [Alacaoglu、Kim、Wright，arXiv:2402.05071v3，Assumptions 1–3，Algorithms 1、3，Lemma 2.5 与式 (A.3)–(A.10)](https://arxiv.org/pdf/2402.05071)。原文的全域 Lipschitz 映射与极大单调算子的和作此处 \(F\)，\(\lambda=\eta_{\rm p}>\rho\)，原文 \(\alpha=\alpha_0\)。其 Assumption 2 是极大 \(\rho\)-共次单调性，供给所需两点条件及精确预解。原文 Algorithm 1 的近似误差取
\(e_j=\alpha_0(J_{\lambda F}^{\rm approx}(x_j)-J_{\lambda F}(x_j))\)，原文 \(R(x_j)=R_j\)。在相同的误差假设下，(21) 右端与 Lemma 2.5 相同，左端扣减由 \((N+1)/(N\alpha_0^2)\) 减为 \((N+1)/((N+4)\alpha_0^2)\)。原文 (A.5a)–(A.8) 用两种更新表示分别处理交叉项，(20) 一次消去，其后的误差配方与原文相近。保留固定零锚内积得到有限步常数差别，未证明该差别最优。原文用 FBF 实现近似预解的代价、误差日程与总调用复杂度另有证明，此处没有替代。原文在单锚 Assumption 3 下采用 KM（Algorithm 3）。仅凭 (19) 不能推出 Algorithm 1 的 Halpern 末点界。

**方法范围。** [Taylor、Hendrickx、Glineur，arXiv:1512.07516v4，§§2.2–2.3，Proposition 2.6、Definition 2.11](https://arxiv.org/pdf/1512.07516) 已用 Gram 表示处理固定步线性一阶方法。[Bousselmi、Hendrickx、Glineur，arXiv:2302.08781v3，Theorem 3.1 与 §4.2](https://arxiv.org/pdf/2302.08781) 还处理线性算子插值和凸 Chambolle–Pock 的原对偶间隙。(16) 的半正定证书机制不主张新颖。不同处在于同一非单点集上各个距离的联合支撑、可付出的曲率以及 (3) 的闭式记忆系数。固定单锚时这些曲率项全为零。另有 [Dong 等，MiKM，2019](https://doi.org/10.1007/s10898-018-0727-x) 及 [Combettes、Glaudin 的仿射轨道方法](https://arxiv.org/abs/1704.03563) 需要进一步核对所有参数条款，与这些文献的完整参数比较留待后续，不能据此声称排除它们。


<a id="example"></a>
## 7　从算法输入到四列对偶证书

取第 1 节四列算例的 \(\beta=(1/10,1/30,1/60)\)、\(a=4/5\)、\(\lambda=1\)。指定
\[
 V^\top V=I_4,\quad q=(1,1,1,-1)^\top,\quad
 K=\tfrac25 I_4+qq^\top/10,\qquad h=(\beta_1,\beta_2,\beta_3,-1)^\top .
\]
把节点 \(0,-e_1,-e_2,-e_3,h\) 输入有限距离规划。目标系数
\((-23/20,1/10,1/30,1/60,1)\) 给 (4) 的左端。由于末列 \(G\) 与前三列正交且长为一，(2) 仅需原点斜率满足 \(-g_{0,4}\le-9/5\)，其中 \(g_0=2V^\top(x-p)\)。选从 \(0\) 到其余四点的流 \((1/10,1/30,1/60,1)\)，再以乘子 \(1\) 加这条斜率约束。精确对偶值为
\[
 \langle W,I-K\rangle_{\rm tr}-9/5=-3001/2400,\qquad
 \langle W,K\rangle_{\rm tr}=881/1440 .
\]
这给出单步距离部分的精确最优值，未包括记忆差。若只输入 \(K=0\)，同样的对偶给 \(-2299/3600\)。

**距离与完整近端的同时实现。** 在 \(\mathbb R^8\) 中取 \(V=(I_4,0)^\top\) 表示上四维的等距嵌入。令 \(M=I-K,\ U=\binom{M^{1/2}}{K^{1/2}}\)，则 \(U^\top U=I\)。置
\[
 S=\ker U^\top,\qquad x=\tfrac9{10} U M^{-1/2}e_4 .
\]
于是 \(p=0,\ D(x+Vt)=81/40+(9/5)t_4+t^\top Mt\)，整窗曲率和斜率均取等。以 \(x_{-i}=x-Ve_i,\ y=x+Vh\) 初始化这一步。记
\[
 v=M^{-1/2}U^\top y=(-13/20,-43/60,-11/15,5/4)^\top,\qquad
 J=\frac{e_4e_4^\top}{v_4}+I-\frac{vv^\top}{\|v\|^2},\quad
 F=VJ M^{-1/2}U^\top.
\]
因 \(v_4>0\)，\(J\succ0,\ Jv=e_4\)。故 \(\operatorname{zer}F=S,\ F(y)=Ve_4=G\)。若 \((I+F)w=0\)，则 \(w\in\operatorname{ran}V\)，由 \(FV=VJ\) 得 \(w=0\)。因此完整近端 \(J_F\) 全域唯一且该步确有 \(y=J_F(x+z)\)。单锚斜率条件在此边取等。此处只证明这条边满足给定条件，未声称整个算子对所有锚或所有后继都满足同样的弱 Minty 下界。该例的作用是核对距离规划与实际近端的接口，平坦子空间不承担弯曲解集上的新颖性结论。

**复算。** 仓库根运行以下命令。前两条不依赖数值优化。最后一条可重新搜索证书，最优解不唯一，所得原始向量可与保存的物理距离数据相差常数或采用其他活动斜率。

~~~sh
p=research/code/multidimensional_mdph
python3 "$p/unified_calculus/verify.py"
python3 "$p/certifier/mdph_certify.py" verify "$p/unified_calculus/lag4.json" "$p/unified_calculus/lag4.certificate.json"
python3 "$p/certifier/mdph_certify.py" solve "$p/unified_calculus/lag4.json"
~~~

Python 3.12.16、SymPy 1.14.0 下，验证器用有理数和精确根式重构平方记忆恒等式、预测两行和含误差 Halpern 配方、上述八维近端及存档原始向量。另对第 3 节的非凸例从 (9) 两次近端独立得到转移矩阵，作 Schur–Cohn 递推判根，稳定时解离散 Lyapunov 方程并回代核验无限和。取上述三滞后权、\(\nu=1/10\)，在 \(\omega=1/20,1/100,1/1000\) 时，常历史 \((1,0)\) 下的加权平方和与 (12) 零曲率上界之比分别为 \(0.884822002828,0.979048190443,0.997967885183\)（十二位有效数字）。\(\nu=1/5,\ \omega=1/1000\) 有单位圆外根。另取 \(\beta=(1/9,1/24,1/45)\) 时 \(T=1\)，凸例 \(\nu=0,\ \omega=1/1000\) 的特征根均在圆内。无随机抽样，小数只用于显示。有限参数核算不替代第 2–4 节的全类与极限证明。
