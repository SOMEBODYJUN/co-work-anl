# 完备度量下的内禀单调化与指定负曲率

令 \(U\subset\mathbb R^n\) 是非空连通开集，\(n\ge2\)，\(F\in C^\infty(U,\mathbb R^n)\)。全篇使用同一切向量场，记
\[
 S_g(F)(v,v)=g(\nabla_vF,v)=\tfrac12(\mathcal L_Fg)(v,v).
\]
度量均为光滑正定黎曼度量。完备指内禀距离完备。GAS 指 \(-F\) 的每条正向解在 \(U\) 内存在到无穷、收敛到同一个 Lyapunov 稳定的零点 \(p\)。无须 \(F\) 正向完备。不预设 \(U\) 单连通，也不要求度量与原欧氏度量全域一致可比。

<a id="complete-negative-curvature"></a>

## 全域强单调的充要条件

给定 \(c>0\) 和 \(\kappa>0\)，下列条件等价。

1. 存在完备度量使 \(S_g(F)\succeq cg\)。
2. \(-F\) 有 GAS 平衡点 \(p\)，且 \(A=DF(p)\) 满足 \(\Re\sigma(A)\ge c\)，实部恰为 \(c\) 的特征值全部半单。
3. 在 \(U\) 上存在与整个实双曲空间 \(\mathbb H^n_{-\kappa^2}\) 等距的度量使 \(S_g(F)\succeq cg\)。

因此，若已知存在双曲零点 \(p\)，则**某个完备度量下的普通单调性**也与 \(-F\) 在 \(U\) 上以 \(p\) 为 GAS 平衡点等价。可取任意 \(0<c<\min\Re\sigma(A)\)，上端点的判据见条件 2。若只要严格负曲率，证明到第三步即可，第四步给出指定常曲率。两种构造的度量在每个紧子集上一致可比于原欧氏度量。

### 第一步　必要性与普通单调的双曲情形

设 \(S_g(F)\succeq cg\)，此步允许 \(c=0\)。每条 \(-F\) 轨道的速度平方满足
\[
 \frac d{dt}|F(x(t))|_g^2=-2 S_g(F)(F,F)\le-2c|F|_g^2.
\]
有限时间内的路长有限，故完备性和局部延拓给出正向完备。令 \(\Phi_t\) 为此流，微分 \(\Phi_t^*g\) 得 \(\Phi_t^*g\preceq e^{-2ct}g\)。对连点曲线取长度下确界即得 \(d_g(\Phi_t x,\Phi_t y)\le e^{-ct}d_g(x,y)\)。若 \(c>0\)，\(\Phi_1\) 有唯一不动点，流的交换性使其为公共不动点，距离估计给出 GAS。在零点处 \(P=g_p\) 满足 \(A^TP+PA\succeq 2cP\)，故 \(e^{-t(A-cI)}\) 在 \(P\) 范数下有界，得到谱条件。

若 \(c=0\) 且存在双曲零点，谱条件给出 \(\min\Re\sigma(A)>0\)，故它局部渐近稳定（可直接使用下步的严格二次型）。其吸引域开且在 \(U\) 内闭。确实，若 \(x_j\to x\) 且 \(\Phi_t x_j\to p\)，则 \(\limsup_{t\to\infty}d_g(\Phi_t x,p)\le d_g(x,x_j)\)，再令 \(j\to\infty\)。由连通性得到 GAS。

### 第二步　局部坐标与全域延拓

假设条件 2。取线性坐标将 \(p\) 移至原点并写 \(A=B\oplus C\)。慢块满足 \(\operatorname{sym} B=cI\)，快块满足 \(\operatorname{sym} C\succeq(c+\epsilon)I\)；这里 \(\operatorname{sym}D=(D+D^T)/2\)。前者由边界半单，后者取 \(D=C-(c+\epsilon)I\) 正稳定并用 \(\int_0^\infty e^{-tD^T}e^{-tD}dt\) 作内积即可。任一空块直接删去。

设慢块输出的二次齐次项为 \(Q\)。作局部坐标变换 \(y=x+(H(x),0)\)，其中
\[
 H(x)=-\int_0^\infty e^{tB}Q(e^{-tA}x)\,dt .
\]
系数按 \(O(e^{-ct})\) 可积，且 \(DH(x)Ax-BH(x)=-Q(x)\)，后一式由对 \(e^{tB}Q(e^{-tA}x)\) 积分求导得到。新场 \(Y\) 的慢块输出二次项消失。记 \(s=|y|\)，则 \(\operatorname{sym}DY-cI\) 的慢块为 \(O(s^2)\)、交叉块为 \(O(s)\)、快块下界为 \((\epsilon/2)I\)。配方得某 \(L,M<\infty\) 及充分小的闭球上
\[
 \operatorname{sym}DY\succeq(c-Ls^2)I,\qquad
 y\cdot Y\ge (c/2)s^2,\qquad |Y|\le Ms . \tag{1}
\]
第二式通过沿射线积分得到。

在 \(0\le s<D\) 上用 Poincaré 度量
\[
 h_D=e^{2u}I,\quad e^u=\frac{2D}{\kappa(D^2-s^2)}.
\]
对任意场 \(Z\)，有 \(e^{-2u}S_{h_D}(Z)=\operatorname{sym}DZ+ Z(u)I\)。取 \(c/D^2>L\)，则在 (1) 范围且 \(s<D\) 时
\[
 e^{-2u}S_{h_D}(Y)\succeq [c+(c/D^2-L)s^2]I. \tag{2}
\]
\(D\) 可取得使整球位于局部坐标中。

取充分小的 \(\delta>0\)，\(3\delta<D\)。令 \(\chi(s)\) 平滑非降，在 \(s\le\delta\) 等于零，在 \(s\ge2\delta\) 等于一。在整个 \(\mathbb R^n\) 构造
\[
 Z=(1-\chi)Y+\chi\lambda y,
\]
外部直接使用 \(\lambda y\)。取 \(\lambda\ge2c\)，有 \(y\cdot Z\ge(c/2)s^2\)。在过渡环带上，\(e^{-2u}S_{h_D}(Z)\) 除凸组合外，沿单位向量 \(v\) 的附加量为
\[
 \chi'[\lambda s (\theta\cdot v)^2-(Y\cdot v)(\theta\cdot v)]
 \ge -\frac{\chi' M^2s}{4\lambda},\qquad \theta=y/s.
\]
由 (2) 的环带严格余量和 \(\lambda I\succeq2cI\)，固定 \(\delta\) 后可取充分大的有限 \(\lambda\)，保证 \(S_{h_D}(Z)\succeq c h_D\) 直至 \(3\delta\)。

接下来把局部坐标延至 \(U\to\mathbb R^n\)。取光滑 \(0<\beta\le1\)，使 \(\beta=1\) 于原点某固定邻域且 \(X=\beta F\) 双向完备。例如取光滑非负真耗尽函数 \(\rho\)（可对紧耗尽 \(K_j\subset\operatorname{int} K_{j+1}\) 的外部截断作局部有限求和），在固定紧集外令 \(\beta=(1+(F\rho)^2)^{-1}\)，内侧平滑拼接。于是 \(|X\rho|\) 全域有界，轨道在任一有限时间窗留在紧集。\(-X\) 仍以 \(p\) 吸引全域，因为每条 \(-F\) 轨道连同极限点是 \(U\) 内的紧集，\(\beta\) 在其上有正下界。\(Z\) 双向完备，由径向下界知 \(-Z\) 吸引全域。

以上两场的外部轨道均恰穿过 \(s=\delta\) 一次。存在性来自负时间吸引，唯一性来自截面处严格外指。用球面点和离开截面的正时间分别写出 \(X,Z\) 的外部坐标。横截性及隐函数定理保证逆映射光滑。以相同截面点、相同时间配对，在球内保留局部坐标，得到微分同胚 \(\Psi:U\to\mathbb R^n\)。两场的截面坐标还可延至小负时间，那里与球内坐标完全一致，故拼接光滑。取 \(\delta\) 足够小使 \(\delta\exp(2M\log(3)/c)\) 仍在 (1) 和 \(\beta=1\) 的固定邻域。\(Z\) 从截面到 \(3\delta\) 用时至多 \(2\log(3)/c\)，这段时间内 \(X\) 都在该邻域，与后选的 \(\lambda\) 无关。故**原场**的全域表达为
\[
 \Psi_* F=aZ,\qquad a=1/(\beta\circ\Psi^{-1})\ge1,\qquad a=1\quad(s\le3\delta). \tag{3}
\]
尤其在 \(s\ge2\delta\) 时为 \(\lambda s a(s,\theta)\partial_s\)。以下检验均保留 \(a\) 及它的导数。

### 第三步　严格负曲率的直接构造

令 \(V=aZ\)。取光滑非降函数 \(q:[0,\infty)\to[1,\infty)\)，满足 \(s>0\) 时
\[
 q(s^2)\ge\sup_{|y|=s}
 \frac{[c-\lambda_{\min}(\operatorname{sym}DV(y))]_+}{2y\cdot V(y)} .
\]
由 (1) 原点附近右端有界，别处由径向下界在紧环带有界。逐个单位区间取累积上界，再在前一个区间以光滑非降截断函数提前升至下一上界即可。设 \(u_0(y)=\int_0^{|y|^2}q(z)\,dz\)。则
\[
 h=e^{2u_0}I,\qquad S_h(V)\succeq c h,\qquad \operatorname{Hess} u_0\succeq 2I.
\]
\(h\succeq I\) 给出完备性。对欧氏正交单位向量 \(e,f\)，由共形曲率公式
\[
 K_h(e\wedge f)=-e^{-2u_0}
 \big[D^2u_0(e,e)+D^2u_0(f,f)+|\operatorname{proj}_{\{e,f\}^\perp}\nabla u_0|^2\big]<0.
\]
故 \(g=\Psi^*h\) 是全域完备、严格负曲率、强单调的度量。此步独立于下步的常曲率加强。

### 第四步　任意指定常负曲率

仍用 (3) 的坐标。令 \(W(R)=\sinh(\kappa R)/\kappa\)，\(\gamma\) 为单位球面标准度量，取
\[
 h=R'(s)^2ds^2+W(R(s))^2\gamma .
\]
在 \(s\le 2\delta\) 取 \(R(s)=R_D(s)=2\operatorname{artanh}(s/D)/\kappa\)，正好给出 \(h_D\)。外部要构造 \(R'>0,R''\ge0\)，且 \(R\) 在所有有限 \(s\) 有限。

在 \(s\ge2\delta\)，\(V=H\partial_R\)，其中 \(H=\lambda s a R'\)。沿单位径向与 \(h\) 正交归一球面方向，直接微分度量给出
\[
 S_h(V)=
 \begin{pmatrix}
 H_R & \frac{H}{2W}(\nabla_\gamma\log a)^T\\
 \frac{H}{2W}\nabla_\gamma\log a & H\frac{W'}W I
 \end{pmatrix},
\quad H_R=\lambda a(1+s\partial_s\log a+sR''/R').
\]
此处 \(W'\) 对 \(R\) 求导。由凸性 \(sR'\ge R\) 且 \(RW'/W\ge1\)，右下块不小于 \(\lambda I\succeq 2cI\)。因此 Schur 补只须
\[
 H_R-c\ge\frac{H|\nabla_\gamma\log a|^2}{2WW'} . \tag{4}
\]
取光滑 \(b(s)\ge0\) 在 \(s\le 5\delta/2\) 为零，且逐球面满足 \(b\ge|\partial_s\log a|\) 和 \(b\ge|\nabla_\gamma\log a|^2/2\)。由 (3) 和紧环带逐段取上界可行。用平滑非负 \(d(s)\) 在 \(2\delta\) 附近等于 \(R_D''/R_D'\)，在 \(s\ge5\delta/2\) 为零。以 \(R_D,R_D'\) 在 \(2\delta\) 的值为初值求解
\[
 R''=(d+b)R'+b\frac{(R')^2}{W(R)W'(R)} . \tag{5}
\]
局部唯一性保证在拼接处与 \(R_D\) 光滑相接。解保持 \(R'>0,R''\ge0\)，代回 \(H_R\) 即得 (4)。

若极大右端点 \(S\) 有限，取 \(B=\sup_{[2\delta,S]}(d+b)\)。积分 (5) 得
\[
 \log\frac{R'(s)}{R'(2\delta)}
 \le B(S-2\delta)+B\int_{R(2\delta)}^\infty\frac{du}{W(u)W'(u)}<\infty .
\]
因此 \(R,R'\) 均有界且 \(R\) 远离零，常微分方程可延拓，矛盾。由凸性 \(R(s)\to\infty\)。该极径覆盖整个双曲空间，径向截面曲率 \(-W''/W\) 与纯球面截面曲率 \((1-(W')^2)/W^2\) 均为 \(-\kappa^2\)。球心由 \(h_D\) 保证光滑，径向无穷距离保证完备。拉回 \(g=\Psi^*h\) 保持截面曲率和完备性，且 \(S_g(F)=\Psi^*S_h(V)\succeq cg\)。故 2 推出 3，3 显然推出 1。证毕。


## 低维检验与边界

**线性判别。** 对 \(F(x)=Ax\) 和 \(U=\mathbb R^n\)，在原点的某个邻域上存在单调度量、某个完备严格负曲率单调度量存在、\(\Re\sigma(A)\ge0\) 且虚轴特征值全半单三者等价。必要性用第一步；充分性取 \(P\succ0\) 使 \(A^TP+PA\succeq0\)，构造同第二步的线性分块，取边界实部零。写 \(q=x^TPx\)，则 \(g=(1+q)P\) 完备，且
\[
  S_g(F)=(1+q)\operatorname{sym}(PA)+(x^TPAx)P\succeq0 .
\]
在 \(P\) 正交坐标中 \(u_0=\log(1+q)/2\) 的径向、球面 Hessian 特征值为 \((1-q)/(1+q)^2\)、\(1/(1+q)\)。任意二维截面上 Hessian 迹至少为 \(2/(1+q)^2\)，第三步的曲率公式给出处处严格负曲率。此度量无全局统一上界；若仅要求某处非零曲率，换成 \(\exp(2(1-e^{-q}))P\) 保持单调且全域一致可比，原点截面曲率为 \(-4\)。

**旋转、非正规、双线性加排斥。** 取
\[
 A_0=\begin{pmatrix}-1&2\\-2&1\end{pmatrix},\quad
 P=\begin{pmatrix}2&-1\\-1&2\end{pmatrix},\quad A_\eta=A_0+\eta I,\qquad 0\le\eta<1 .
\]
这是收益 \((\eta-1)x^2/2+2xy-(1+\eta)y^2/2\) 的 \((\partial_x,-\partial_y)\) 场。它非正规，欧氏最小对称特征值为 \(\eta-1<0\)，故为 \((1-\eta)\)-hypomonotone。又 \(A_0^2=-3I\)，\(PA_0\) 反对称。对 \(u=A_0 v\)，\(\langle v,u\rangle=(u_1^2-u_2^2)/3\)，故以零为锚、以 \(\|u\|^2\) 为分母的 Weak Minty 最佳下界为 \(-1/3\)。上述 \(g\) 给出
\[
 K_g=-2(1+q)^{-3},\qquad S_g(A_\eta x)=\eta(1+2q)P\succeq\eta g .
\]
\(\eta=0\) 时为 Killing 场，有非平凡周期轨道，说明 GAS 不能作为普通单调性的无条件必要条件。标准旋转 \(Jx\) 取 \(P=I\) 同样适用。三维取 \(T(x,y,z)=(x+z,y,z)\)、\(P_3=T^T(P\oplus1)T\)、\(A_3=T^{-1}(A_0\oplus0)T+\eta I\)，将 \(P,q\) 相应替换，完全相同的应变公式和线性判别给出所有截面的严格负曲率。若 \(\eta=0\)，零集为 \(\{(-z,0,z)\}\)；若 \(\eta>0\)，零点唯一且 C533-v1 在谱端点适用。反之，将 \(A_0\) 中的耦合 \(2,-2\) 改为 \(1/2,-1/2\) 得实谱 \(\pm\sqrt3/2\) 的鞍点，原点附近任意度量均不行。若取 \(\left(\begin{smallmatrix}1&4\\0&1\end{smallmatrix}\right)\)，则 \(-F\) 全域渐近稳定，但 \(c=1\) 被 Jordan 块排除。

**Hopf 圆盘与极限环。** 取 \(F=(1-r^2)x+\omega Jx\)，\(\omega\ne0\)。\(F\) 的单位圆周期 \(T=2\pi/|\omega|\)，径向导数乘子 \(e^{-2T}<1\)，在包含该圆的邻域上与 \(F\) 流的微分不缩短矛盾，即使度量不完备也不行。在开单位圆盘上显式取
\[
 R=\frac r{\sqrt{1-r^2}},\qquad g=dR^2+W(R)^2d\theta^2 .
\]
奇光滑极径在原点导数为 1，给出与整张双曲平面等距的完备度量，边界附近不与欧氏度量一致可比。原场为 \(R\partial_R+\omega\partial_\theta\)，应变相对度量的特征值为 \(1,RW'/W\ge1\)，故强单调率为 1，欧氏径向应变 \(1-3r^2\) 却会变负。

**Van der Pol 的符号和区域。** 取 \(F(u,v)=(v,\mu(1-u^2)v-u)\)，\(\mu>0\)，此处振子是 \(F\)。开单位圆盘上，\(-F\) 沿 \(u^2+v^2\) 的导数为 \(-2\mu(1-u^2)v^2\)。每条轨道留在较小闭圆盘，任一极限点的后续轨道保持同一能量，故 \(v=0\) 并进而 \(u=0\)。C533-v1 适用，谱根满足 \(z^2-\mu z+1=0\)，最小实部端点仅在 \(\mu=2\) 不能取得。在全平面上甚至可不用极限环定理直接排除完备单调度量。令 \(w=-v\)，则 \(-F\) 下 \(\dot u=w,\ \dot w=\mu(u^2-1)w-u\)。对充分大的 \(L\)，区域 \(u\ge L,\ w\ge\mu u^3/6\) 正向不变，因为下边界上 \(\dot w-(\mu/2)u^2\dot u=\mu(u^2/2-1)w-u>0\)。故 \(\dot u\ge\mu u^3/6\) 导致有限时逃逸，与第一步矛盾。若把振子定义为 \(-F\)，则 \(DF(0)\) 的迹为 \(-\mu\)，已局部排除单调性。

## 算法后果与已有结果的交界

C533-v1 给出的 Hadamard 度量使每个 \(\lambda>0\) 的完整方程 \(x=\exp_y^g(\lambda F(y))\) 处处唯一可解，解映射 Lipschitz 常数至多 \((1+\lambda c)^{-1}\)。确实，两条分别以 \(y,z\) 为起点、以 \(F(y),F(z)\) 为初速度的测地线间距是时间的凸函数，初导数为两点间单位速短程线上 \(S_g(F)(\dot\gamma,\dot\gamma)\) 的积分，至少 \(c d_g(y,z)\)。故端点映射至少扩距 \(1+\lambda c\) 倍，像因完备而闭，因区域不变性而开。以唯一零点为参照可得每步距离按该系数收缩，从任意初值、\(\inf_k\lambda_k>0\) 得到几何收敛。真残差为 \(\|F(y)\|_{g_y}=d_g(x,y)/\lambda\)。构造使用平衡点、局部导数、全域吸引与截面流、环带导数上界。它没有给出仅从有限次原始场查询恢复度量、判定 GAS 或求解隐式方程的代价，也没有证明优于所有平坦算法。

- [da Cruz Neto 等，2003 年 7 月稿](https://optimization-online.org/wp-content/uploads/2003/08/709.pdf)，§4.1 Problem 4.4 与式 (12) 后的计算，已在全平面以 \(\operatorname{diag}(1,e^{2p_1})\) 的完备 \(K=-1\) 度量单调化指定场 \((e^{p_1}(\cosh p_2-1),e^{-p_1}\sinh p_2)\)。其零集为一条线。真正曲率非零的例子已有先例。
- [Simpson-Porco 与 Bullo，2014](https://www.control.utoronto.ca/~jwsimpson/papers/2012za/)，定理 2.3 在正向完备、正向不变和指定连点曲线长度控制下给出收缩，取其 \(X=-F\)。本文第一步还直接用了度量完备加沿轨道速度不增来保证正向完备。
- [Giesl、Hafstein、Mehrabinezhad，arXiv:1909.10334v1](https://arxiv.org/pdf/1909.10334)，定理 2.8 及式 (2.3) 明载其所引 Giesl–Wendland 定理。对全空间上 \(C^s,\ s\ge2\) 场、指数稳定平衡和吸引域上的 \(C^{s-1}\) 正定矩阵右端，给出吸引域上正定解，即取 \(f=-F\) 时 \(2S_g(F)=C(x)\)。这一陈述本身没有指定常截面曲率、完备性或 \(C(x)\succeq2cg_x\)。[Giesl 2015](https://www.sciencedirect.com/science/article/pii/S0022247X14011196) 的期刊页此处只核到摘要，未以其正文定理作推导依据。
- [Kvalheim 与 Sontag，arXiv:2502.07708v3](https://arxiv.org/pdf/2502.07708)，定理 2、注 3 及定理 2 的证明，已用横截面和流时间在完整流的吸引域上构造全局拓扑线性化。在其可微情形，微分同胚结论取在去掉平衡点后，双曲情形没有维数例外。本文保留中心局部非线性场，拼接到径向场，处理 \(F\) 可正向有限时逃逸的情形。

可比对的增量是把全域强单调率及谱端点和**指定完备常负曲率**同时放入充要条件。一般收缩度量存在性、横截面法、给定单调场的近端收敛和孤立曲几何例子均不主张原创。上述文献核对尚不能裁决 C533-v1 的外部新颖性。

**复算。** 在仓库根目录运行 `python3 research/code/intrinsic_monotonization/verify_geometry.py`。Python 3.12.16、SymPy 1.14.0，以精确符号代数核对式 (3) 外部一般角向系数下的三维应变和三个坐标截面曲率、非正规二维及混合三维应变和二维曲率、Weak Minty 恒等式、Hopf 圆盘应变和曲率及平面旋转一般矩阵。三组均通过，无浮点容差和随机种子。存在性、全域拼接及极限命题使用上述解析证明。
