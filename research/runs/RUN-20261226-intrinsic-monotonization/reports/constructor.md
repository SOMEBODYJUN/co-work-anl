# 构造席　双曲平衡点的全域判别与指定负曲率

令 \(U\subset\mathbb R^n\) 是非空连通开集，\(n\ge2\)，\(F\in C^\infty(U,\mathbb R^n)\)。全篇使用同一切向量场，记
\[
 S_g(F)(v,v)=g(\nabla_vF,v)=\tfrac12(\mathcal L_Fg)(v,v).
\]
度量均为光滑正定黎曼度量。完备指内禀距离完备。GAS 指 \(-F\) 的每条正向解在 \(U\) 内存在到无穷、收敛到同一个 Lyapunov 稳定的零点 \(p\)。无须 \(F\) 正向完备。不预设 \(U\) 单连通，也不要求度量与原欧氏度量全域一致可比。

## C1-v1　全域强单调的充要条件（candidate）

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


## C-Lin-v1　低维检验与边界（candidate）

**线性判别。** 对 \(F(x)=Ax\) 和 \(U=\mathbb R^n\)，原点某邻域存在单调度量、某个完备严格负曲率单调度量存在、\(\Re\sigma(A)\ge0\) 且虚轴特征值全半单三者等价。必要性用第一步；充分性取 \(P\succ0\) 使 \(A^TP+PA\succeq0\)，构造同第二步的线性分块，取边界实部零。写 \(q=x^TPx\)，则 \(g=(1+q)P\) 完备，且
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
\(\eta=0\) 时为 Killing 场，有非平凡周期轨道，说明 GAS 不能作为普通单调性的无条件必要条件。标准旋转 \(Jx\) 取 \(P=I\) 同样适用。三维取 \(T(x,y,z)=(x+z,y,z)\)、\(P_3=T^T(P\oplus1)T\)、\(A_3=T^{-1}(A_0\oplus0)T+\eta I\)，将 \(P,q\) 相应替换，完全相同的应变公式和线性判别给出所有截面的严格负曲率。若 \(\eta=0\)，零集为 \(\{(-z,0,z)\}\)；若 \(\eta>0\)，零点唯一且 C1-v1 在谱端点适用。反之，将 \(A_0\) 中的耦合 \(2,-2\) 改为 \(1/2,-1/2\) 得实谱 \(\pm\sqrt3/2\) 的鞍点，原点附近任意度量均不行。若取 \(\left(\begin{smallmatrix}1&4\\0&1\end{smallmatrix}\right)\)，则 \(-F\) 全域渐近稳定，但 \(c=1\) 被 Jordan 块排除。

**Hopf 圆盘与极限环。** 取 \(F=(1-r^2)x+\omega Jx\)，\(\omega\ne0\)。\(F\) 的单位圆周期 \(T=2\pi/|\omega|\)，径向导数乘子 \(e^{-2T}<1\)，在包含该圆的邻域上与 \(F\) 流的微分不缩短矛盾，即使度量不完备也不行。在开单位圆盘上显式取
\[
 R=\frac r{\sqrt{1-r^2}},\qquad g=dR^2+W(R)^2d\theta^2 .
\]
奇光滑极径在原点导数为 1，给出与整张双曲平面等距的完备度量，边界附近不与欧氏度量一致可比。原场为 \(R\partial_R+\omega\partial_\theta\)，应变相对度量的特征值为 \(1,RW'/W\ge1\)，故强单调率为 1，欧氏径向应变 \(1-3r^2\) 却会变负。

**Van der Pol 的符号和区域。** 取 \(F(u,v)=(v,\mu(1-u^2)v-u)\)，\(\mu>0\)，此处振子是 \(F\)。开单位圆盘上，\(-F\) 沿 \(u^2+v^2\) 的导数为 \(-2\mu(1-u^2)v^2\)。每条轨道留在较小闭圆盘，任一极限点的后续轨道保持同一能量，故 \(v=0\) 并进而 \(u=0\)。C1-v1 适用，谱根满足 \(z^2-\mu z+1=0\)，最小实部端点仅在 \(\mu=2\) 不能取得。在全平面上甚至可不用极限环定理直接排除完备单调度量。令 \(w=-v\)，则 \(-F\) 下 \(\dot u=w,\ \dot w=\mu(u^2-1)w-u\)。对充分大的 \(L\)，区域 \(u\ge L,\ w\ge\mu u^3/6\) 正向不变，因为下边界上 \(\dot w-(\mu/2)u^2\dot u=\mu(u^2/2-1)w-u>0\)。故 \(\dot u\ge\mu u^3/6\) 导致有限时逃逸，与第一步矛盾。若把振子定义为 \(-F\)，则 \(DF(0)\) 的迹为 \(-\mu\)，已局部排除单调性。

## 算法后果与已有结果的交界

C1-v1 给出的 Hadamard 度量使每个 \(\lambda>0\) 的完整方程 \(x=\exp_y^g(\lambda F(y))\) 处处唯一可解，解映射 Lipschitz 常数至多 \((1+\lambda c)^{-1}\)。确实，两条分别以 \(y,z\) 为起点、以 \(F(y),F(z)\) 为初速度的测地线间距是时间的凸函数，初导数为两点间单位速短程线上 \(S_g(F)(\dot\gamma,\dot\gamma)\) 的积分，至少 \(c d_g(y,z)\)。故端点映射至少扩距 \(1+\lambda c\) 倍，像因完备而闭，因区域不变性而开。以唯一零点为参照可得每步距离按该系数收缩，从任意初值、\(\inf_k\lambda_k>0\) 得到几何收敛。真残差为 \(\|F(y)\|_{g_y}=d_g(x,y)/\lambda\)。构造使用平衡点、局部导数、全域吸引与截面流、环带导数上界。它没有给出仅从有限次原始场查询恢复度量、判定 GAS 或求解隐式方程的代价，也没有证明优于所有平坦算法。

- [da Cruz Neto 等，2003 年 7 月稿](https://optimization-online.org/wp-content/uploads/2003/08/709.pdf)，§4.1 Problem 4.4 与式 (12) 后的计算，已在全平面以 \(\operatorname{diag}(1,e^{2p_1})\) 的完备 \(K=-1\) 度量单调化指定场 \((e^{p_1}(\cosh p_2-1),e^{-p_1}\sinh p_2)\)。其零集为一条线。真正曲率非零的例子已有先例。
- [Simpson-Porco 与 Bullo，2014](https://www.control.utoronto.ca/~jwsimpson/papers/2012za/)，定理 2.3 在正向完备、正向不变和指定连点曲线长度控制下给出收缩，取其 \(X=-F\)。本文第一步还直接用了度量完备加沿轨道速度不增来保证正向完备。
- [Giesl、Hafstein、Mehrabinezhad，arXiv:1909.10334v1](https://arxiv.org/pdf/1909.10334)，定理 2.8 及式 (2.3) 明载其所引 Giesl–Wendland 定理。对全空间上 \(C^s,\ s\ge2\) 场、指数稳定平衡和吸引域上的 \(C^{s-1}\) 正定矩阵右端，给出吸引域上正定解，即取 \(f=-F\) 时 \(2S_g(F)=C(x)\)。这一陈述本身没有指定常截面曲率、完备性或 \(C(x)\succeq2cg_x\)。[Giesl 2015](https://www.sciencedirect.com/science/article/pii/S0022247X14011196) 的期刊页此处只核到摘要，未以其正文定理作推导依据。
- [Kvalheim 与 Sontag，arXiv:2502.07708v3](https://arxiv.org/pdf/2502.07708)，定理 2、注 3 及定理 2 的证明，已用横截面和流时间在完整流的吸引域上构造全局拓扑线性化。在其可微情形，微分同胚结论取在去掉平衡点后，双曲情形没有维数例外。本文保留中心局部非线性场，拼接到径向场，处理 \(F\) 可正向有限时逃逸的情形。

可比对的增量是把全域强单调率及谱端点和**指定完备常负曲率**同时放入充要条件。一般收缩度量存在性、横截面法、给定单调场的近端收敛和孤立曲几何例子均不主张原创。上述文献核对尚不能裁决 C1-v1 的外部新颖性。

**复算。** 在仓库根目录运行 `python3 research/code/intrinsic_monotonization/verify_geometry.py`。Python 3.12.16、SymPy 1.14.0，以精确符号代数核对式 (3) 外部一般角向系数下的三维应变和三个坐标截面曲率、非正规二维及混合三维应变和二维曲率、Weak Minty 恒等式、Hopf 圆盘应变和曲率及平面旋转一般矩阵。三组均通过，无浮点容差和随机种子。存在性、全域拼接及极限命题使用上述解析证明。

## 对迁移席 T1–T3 的独立重算

核对 [迁移席首稿](translator.md) 的完整输入、全选支与边界。以下编号指该稿。未发现影响结论的缺口。

**T1。** 上述距离凸性和开闭论证取 \(c=0\) 即给正向结论，无需预设零点。逆向只在固定两点上取趋零正步长的差商，再沿短测地线缩短两点间距，得到点态二次型非负。有零点时式 (1) 的交叉项非负，残差平方求和与 Hopf–Rinow 的有界闭球紧性足以推出有限维全列收敛。该逆向不适用于任意单个固定步长。

**T2。** 局部指数映射在零截面处对底点和纤维变量的导数都是恒等，在原点的平方距离二阶项由 \(P=g_0\) 给出。所以局部严格降距推出 \(M^TPM\succeq P\)，对非零核向量的小倍数直接违反严格性。\(M^{-1}\) 幂有界正好排除模小于 1 的谱和单位圆非半单块。反向中，稳定块的离散 Gram 矩阵满足 \(P_+-B^TP_+B=I\)，临界块经实基变换正交。径向构造有 \(1\le h'\le 1+9c/8\)，\(1\le s(h)/r\le(1+8c)(1+c)\)，原点两个截面曲率极限均为 \(-16c\)。由 \(s(h)\ge rh'\) 可把 \(h'^2\|w\|_P^2\) 完整保留在三角形比较中，配方后余项正是 \(h'(h'-h/r)\|w\|_P^2\)，对非零输出严格正。

将参数连续缩到零保持球面 \(r=R>\|x\|_P\) 的全部像避开目标 \(x\)，故度为 \(\operatorname{sgn}\det M\)，即使方向反转也不为零。闭性及有界性给出紧纤维，未隐含选支连续性。对 \(R=\|x_0\|_P>0,\ \lambda_k\ge\lambda_0>0\)，令 \(\sigma=\inf_{\|u\|_P=1}\|Au\|_P>0\)，则在原稿递推中可取
\[
 C=\frac{2c\lambda_0^2\sigma^2}{(1+R^2)^2(1+c)^4}.
\]
取倒数并按相邻值比是否小于 \(1/2\) 分情形，确得 \(a_k=O(k^{-1})\) 及真残差 \(O(k^{-1/2})\)。非线性推广的局部度也成立，因为式 (4) 的线性化确保端点导数可逆，严格降距排除了远端零原像。若推广时 \(DF(0)\) 可逆，应将 \(\sigma\) 换为初值球上 \(\|F(y)\|_P/\|y\|_P\) 的正下界，正性由局部可逆线性化和其余紧环带上唯一零点条件给出。

**T3。** 设 \(q=c^2+d^2\)。当 \(c<0,m\ge1,L<t\)，有 \(q\ge2|c|\) 且 \(\tanh L/\tanh t>L/t\)，故 \(z\le L/(2t)\) 控制两个偏导。\(L\ge t\) 时利用 \(L/t\) 严增和 \((1-z)\sinh t\sinh L\) 严增，等号过渡处导数仍正。故正半径唯一，圆上的旋转等变性再给出唯一角度。由余弦式，\(\cosh D\) 的四次项乘 24 为
\[
  1+q^2+6q+4d^2+4c(1+q)=m^4+8d^2 .
\]
故 \(D^2\) 的四次系数为 \(2d^2/3\)，临界时相邻半径平方倒数之差趋于 \(2\kappa^2d^2/3\)，残差常数同原稿。当 \(m<1\)，半径像从局部小于输入过渡到无穷远大于输入，中间不变圆确实存在，且非零轨道不可能先落到零。两个平坦对照也成立，尤其对 \(a=-1,\ b=\lambda=1\)，角度剪切使角速度增加 \(r^2/(1+r^2)\)，足以改变临界迭代。T2、T3 均未证明严格负曲率不可替代。


## C2-v1　非双曲平面旋转场的精确判别（独立 candidate，未纳入 C1-v1）

令 \(J(x_1,x_2)=(-x_2,x_1)\)，本节 \(s=|x|^2\)，\(F=A(s)x+B(s)Jx\)，\(U=\mathbb R^2\)。取整数 \(m\ge1\)，\(A(s)=s^m a(s)\)，\(a,B\) 光滑于 \([0,\infty)\)，且 \(a(s)>0\) 处处成立。则下列三者等价。

1. 原点邻域上存在光滑正定的普通单调度量，不要求完备或曲率条件。
2. 存在光滑 \(b\) 使 \(B(s)=B(0)+s^m b(s)\)，且
   \[
     m^2 b(0)^2\le(2m+1)a(0)^2 . \tag{6}
   \]
3. 对任意 \(\kappa>0\)，存在与整张 \(\mathbb H^2_{-\kappa^2}\) 等距的全域度量使原场普通单调。

**必要性。** 在小圆盘上将任一可行度量沿旋转群拉回并平均。旋转保持 \(F\)，\(S_g(F)\) 对 \(g\) 线性，故平均度量仍可行。以常数归一化后 \(\bar g(0)=I\)，由半转对称性 \(\bar g=I+O(s)\)，\(D\bar g=O(\sqrt s)\)。常角速度 \(B(0)Jx\) 是 \(\bar g\) 的 Killing 场。若去掉该常角速度后所得场 \(V\) 满足 \(|V|=O(s^{k+1/2})\)、\(|DV|=O(s^k)\)，则
\[
 S_{\bar g}(F)=S_I(V)+O(s^{k+1}),\qquad
 S_I(V)=
 \begin{pmatrix}A+2s A'&s B'\\s B'& A\end{pmatrix}
\]
在欧氏单位径向、正角向标架下成立。若 \(B-B(0)\) 有阶 \(k<m\) 的首个非零项 \(\beta s^k\)，按 \(s^k\) 除后极限的两条对角为零，非对角为 \(k\beta\ne0\)，矛盾。故可光滑除以 \(s^m\)。取 \(k=m\)，极限矩阵对角为 \(((2m+1)a(0),a(0))\)，非对角为 \(mb(0)\)。半正定恰给出 (6)。

**充分性。** 由 (6)，即使等号成立也有 \(S_I(F)\succeq -L s^{m+1}I\) 于原点附近。使用 C1-v1 的 Poincaré 度量 \(h_D\) 时，\(F(u)=2s^{m+1}a(s)/(D^2-s)\)。故取 \(D\) 充分小，可得 \(S_{h_D}(F)\succ0\) 于 \(0<|x|<D\)，中心为零。以下说明非双曲时的全域延拓细节，避免误用 C1-v1 的指数衰减。\(-F\) 的半径满足 \(\dot r=-rA(r^2)<0\)，因而全域正向完备且趋零。

取 \(0<\delta<D/3\)，令 \(\beta\) 如 C1-v1 第二步，且在 \(|x|\le 3\delta\) 等于一。构造 \(Z=(1-\chi)F+\chi\lambda x\)，其中 \(\chi\) 在 \([\delta,2\delta]\) 内从零升到一，\(\lambda>\max_{[\delta,3\delta]} A(r^2)\)。由前述环带严格正余量和 C1-v1 的配方不等式，再取大 \(\lambda\) 可使 \(S_{h_D}(Z)\succeq0\) 至 \(3\delta\)。直至半径 \(3\delta\)，两场的径向速度均只依赖半径，且 \(Z\) 的径向速度不小于 \(F\)。故从同一截面出发，\(Z\) 到 \(3\delta\) 以前 \(\beta F\) 仍在 \(\beta=1\) 区域。\(Z\) 外部线性且处处径向外指，双向完备，其负流趋零。于是相同截面拼接得到 (3)，那里 \(a=1/(\beta\circ\Psi^{-1})\) 是新坐标下的速度系数，与本节的径向系数 \(a(s)\) 无关。C1-v1 第四步以半径为自变量、取 \(c=0\)，式 (4) 仍然充分，式 (5) 仍全域可解，得到所需的完备常负曲率度量。反向 3 推出 1 直接成立。证毕。

例如 \(F=|x|^2x+(1+b|x|^2)Jx\) 对每个 \(b\in\mathbb R\) 都有 \(-F\) 的 GAS 平衡点，且 \(DF(0)=J\) 均半单。其单调化的充要条件为 \(|b|\le\sqrt3\)。故仅靠 GAS 和虚轴谱半单，不能处理一般非双曲情形。该判别尚未覆盖平坦到无穷阶的径向系数、角向依赖的一般扰动、多值图或度量全域一致可比要求。下一复核点为临界等号处的高阶余量、截面拼接的无减速范围及先例中是否已有相同判别。


**下一义务（open）。** 对不具旋转对称性的平面场，研究有限阶焦点正规形中哪些项约束局部单调度量，核对平均、余项及全域延拓是否仍成立。此处未对该类场作出判定。

<a id="flat-curved-separation"></a>

## CF1-v1　同一全平面光滑场可在完备曲度量下单调，却不容任何完备平坦度量（candidate）

平坦指截面曲率恒为零。所有度量光滑正定，单调指 \(S_g(F)=\tfrac12\mathcal L_Fg\succeq0\)。保持原切向量场及其时间参数。令 \(U=\mathbb R^2\)，坐标为 \((s,t)\)，取 \(0<|\varepsilon|<2/3\)，记
\[
 D=1+t^2,\qquad E=1+2t^2,\qquad
 H(s,t)=t\left(1+\frac{\varepsilon\sin s}{D}\right),\qquad
 F=H\partial_t .
\]
该场全域 Lipschitz，欧氏不单调。它同时容许下列两种完备单调度量，且**不存在任何完备平坦单调度量**。
\[
 g_1=dt^2+\frac{E}{D}ds^2,\qquad
 g_2=dt^2+\cosh^2(t)\,ds^2 .
\]
\(g_1\) 与欧氏度量全域一致可比，零线上高斯曲率为 \(-1\)。\(g_2\) 为全平面完备常曲率 \(-1\) 度量，无全局欧氏一致上界。此断言不排除不完备平坦度量。

**曲度量的直接验证。** 令 \(e=|\varepsilon|\)，则
\[
 H_s=\frac{\varepsilon t\cos s}{D},\qquad
 H_t=1+\frac{\varepsilon(1-t^2)\sin s}{D^2}\ge1-e.
\]
二者有界，故场全域 Lipschitz。欧氏应变的行列式为 \(-H_s^2/4\)，在 \(s=0,\ t\ne0\) 时严格负。对 \(g=dt^2+W(t)^2ds^2\)，按 \((s,t)\) 的坐标顺序，
\[
 S_g(F)=\begin{pmatrix} H W W' &H_s/2\\ H_s/2&H_t\end{pmatrix},\qquad
 \det S_g(F)= t\!\left(1+\frac{\varepsilon\sin s}{D}\right)WW'
 \left(1+\frac{\varepsilon(1-t^2)\sin s}{D^2}\right)
 -\frac{\varepsilon^2 t^2\cos^2 s}{4D^2}.
\]
两种选择分别给 \(WW'=t/D^2\) 和 \(WW'=\sinh t\cosh t\)，均有 \(tWW'\ge t^2/D^2\)。因此
\[
 \det S_g(F)\ge \frac{t^2}{D^2}\left[(1-e)^2-e^2/4\right]\ge0.
\]
结合 \(H_t>0\) 得到全部方向单调，离开零线后严格正定。两度量均不小于欧氏度量，故完备，且 \(g_1\le 2I\)。由 \(K=-W''/W\) 得
\[
 K_{g_1}=\frac{6t^4+2t^2-1}{D^2 E^2},\qquad K_{g_2}=-1.
\]

**排除每一种完备平坦几何。** 反设存在完备平坦单调度量 \(g\)。由单连通、完备及零曲率，存在到整个欧氏平面的光滑等距微分同胚 \(\Phi\)。具体地，取一点的正交标架，以该点指数映射作全域参数，Cartan–Hadamard 给其为微分同胚，零曲率 Jacobi 场公式给其微分为平行移动。故 \(Y=\Phi_*F\) 在整个欧氏平面上满足 \(\operatorname{sym}DY\succeq0\)，沿直线积分得两点单调。

\(Y\) 的零集恰为 \(\Phi(\mathbb R\times\{0\})\)。它是闭的一维无边界嵌入子流形且凸。为证凸性，对任意两零点的凸组合 \(z\)，将单调性不等式作同一凸组合可得 \(\langle Y(x),x-z\rangle\ge0\) 对所有 \(x\) 成立。代入 \(x=z\pm h v\)，令 \(h\downarrow0\) 即得 \(Y(z)=0\)。该零集若含三个不共线点就包含实心三角形，违背维数，故在一直线内。又在该直线内既开又闭，因而是整条直线。作欧氏刚体变换将之写为 \(\{(u,0)\}\)。

任取 \((u,v)\)，与任意零点 \((a,0)\) 比较得
\[
 (u-a)Y_1(u,v)+vY_2(u,v)\ge0\qquad(\forall a\in\mathbb R).
\]
令 \(a\) 趋向两个无穷端，知 \(Y_1\equiv0\)。此时 \(\det(\operatorname{sym}DY)=-(\partial_uY_2)^2/4\ge0\)，故 \(Y=(0,h(v))\)。因此零线上 \(DY\) 的特征值恒为 \(0,h'(0)\)。然而在每个原零点 \(p=(s,0)\)，
\[
 DY(\Phi(p))=D\Phi(p)\,DF(p)\,D\Phi(p)^{-1},
 \qquad \sigma(DF(s,0))=\{0,1+\varepsilon\sin s\}.
\]
相似关系来自求导时含 \(D^2\Phi\) 的一项被 \(F(p)=0\) 消去。横向特征值非常数，矛盾。证毕。

此例的全域、完备性与同一切向量场均已固定。零集有正维，故无法要求强单调。原场对每一零点 \(p=(a,0)\) 甚至满足 \(\langle F(x),x-p\rangle\ge\|F(x)\|_2^2/(1+e)\)。上述分离只涉及单调化，不蕴含所有平坦算法失败。


<a id="vertical-flat-boundary"></a>

## CF2-v1　单一法向纤维上的全域充要边界（candidate）

令 \(d\ge1\)，\(U=\mathbb R^d_s\times\mathbb R_t\)，\(F=H(s,t)\partial_t\)。假设 \(H\) 光滑，\(H(s,t)=0\) 当且仅当 \(t=0\)，\(\lambda(s)=\partial_t H(s,0)>0\)，且 \(F\) 的双向流完备。全域 Lipschitz 是最后一项的充分条件。则

1. 每一个这样的场都容许完备的常截面曲率 \(-1\) 单调度量。
2. 存在完备平坦单调度量，当且仅当 \(\lambda\) 为常数。

两者均在整个原空间上检验 \(S_g(F)\succeq0\)，不要求全域欧氏一致可比。不主张对有限时间逃逸场也有同一判据。

**横向坐标。** 由 \(H(s,t)=tA(s,t)\)，\(A(s,t)=\int_0^1\partial_t H(s,ut)\,du\)，得 \(A\) 光滑且处处正。设
\[
 v(s,t)=t\exp\!\left[\int_0^t \left(\frac{\lambda(s)}{H(s,\tau)}-\frac1{\tau}\right)d\tau\right].
\]
被积函数为 \((\lambda(s)-A(s,\tau))/(\tau A(s,\tau))\)，在 \(\tau=0\) 有光滑延拓。因而 \(v_t(s,0)=1\)，其他点 \(v_t=\lambda(s)v/H>0\)。沿原场 \(Fv=\lambda(s)v\)。对每个固定 \(s\)，从正、负两个半轴各取一点，随原场正时间趋于无穷，\(v\) 分别趋于正、负无穷。正时间完备性保证两段都存在。于是 \((s,t)\mapsto(s,v)\) 为全域光滑微分同胚，原场在此坐标下是 \(\lambda(s)v\partial_v\)。若 \(\lambda\) 恒定，直接拉回欧氏度量 \(dv^2+|ds|^2\)，即得完备平坦单调度量。

**曲度量。** 先在底空间 \(\mathbb R^d\) 上取标准双曲空间的指数坐标度量
\[
 h_0=dr^2+\sinh^2 r\,d\Omega^2
\]
（\(d=1\) 时取欧氏直线），故 \(h_0\succeq I\)。取光滑非降 \(\alpha:[0,\infty)\to[1,\infty)\) 使 \(2\alpha(|s|^2)\ge|\nabla\log\lambda(s)|_2\)，由紧球上取累积上界并提前一段平滑升阶即可。映射 \(P(s)=\alpha(|s|^2)s\) 的最小奇异值至少为 \(\alpha(|s|^2)\)，沿射线严格递增并覆盖全径，故为全域微分同胚。于是 \(h=P^*h_0\) 满足 \(|d\log\lambda|_h\le2\)，这里微分用对偶范数。取
\[
 g=dv^2+\cosh^2 v\,h .
\]
该度量与整张 \(\mathbb H^{d+1}_{-1}\) 等距。在双曲面模型中将底面点记为 \(p\in\mathbb H^d_{-1}\)，映射 \((p,v)\mapsto(\cosh v\,p,\sinh v)\) 是到整张上叶的微分同胚，拉回 Lorentz 内积正是上式。这同时给出完备性与常负曲率。

在 \((\xi,b)\in T_s\mathbb R^d\times\mathbb R\) 上的应变为
\[
 S_g(F)((\xi,b),(\xi,b))=
 \lambda v\sinh v\cosh v\,|\xi|_h^2+
 vb\,d\lambda(\xi)+\lambda b^2
 \ge \lambda(|v|\,|\xi|_h-|b|)^2 .
\]
最后一步使用 \(v\sinh v\cosh v\ge v^2\) 和 \(|d\lambda|_h\le2\lambda\)。通过上述横向坐标拉回，得到原场的全域完备负曲率单调度量。

**平坦必要性。** 由 CF1-v1 的全平坦坐标和凸性论证，零集的像为闭凸无边界嵌入超曲面。它的仿射包维数至少为 \(d\)，否则无法包含其 \(d\) 维切空间的平移。若维数为 \(d+1\)，由凸性将含满维单形，矛盾。故像在某仿射超平面中，且相对该超平面开闭，于是等于整个超平面。将其写为 \(\{(u,0)\}\)。逐一与 \((u+a,0)\) 比较，任意 \(a\in\mathbb R^d\) 迫使场的水平分量恒为零。应变矩阵的各水平对角元均为零，正半定性使对应的整行均零。因此竖向分量只依赖高度。沿整个超平面法向特征值为常数，零点处导数的相似不变性即要求 \(\lambda(s)\) 恒定。证毕。

<a id="single-zero-rotation-separation"></a>

## CF3-v1　三维唯一零点的完备曲度量与完备平坦度量分离（candidate）

在 \(U=\mathbb R^2_y\times\mathbb R_z\) 上取 \(J(y_1,y_2)=(-y_2,y_1)\)，令
\[
 0<\varepsilon\le\tfrac12,\qquad
 f(y)=\frac{|y|^2}{1+|y|^2},\qquad
 H(y,z)=z\left(1+\frac{\varepsilon f(y)}{1+z^2}\right),\qquad
 F(y,z)=(Jy,H(y,z)).
\]
该场光滑、全局 Lipschitz 且仅有原点一个零点。它在整张三维双曲空间度量下单调，却在 \(\mathbb R^3\) 上的任何完备平坦度量下都不能单调化。

**正向构造。** 写 \(r=|y|\)，取
\[
 h=dr^2+\sinh^2r\,d\theta^2,\qquad
 g=dz^2+\cosh^2 z\,h .
\]
\(h\) 的球心按指数坐标光滑延拓，\(h\succeq I\)。由 CF2-v1 中的双曲面等距映射，\(g\) 完备且所有截面曲率均为 \(-1\)，无欧氏全域一致上界。平面旋转是该度量的等距群，故 \((Jy,0)\) 应变恒零。令 \(D=1+z^2\)，直接求导有
\[
  |df|_h\le|\nabla f|_2=\frac{2r}{(1+r^2)^2}\le1,\qquad
 d_y H=\frac{\varepsilon z}{D}\,df,\qquad
 H_z=1+\frac{\varepsilon f(y)(1-z^2)}{D^2}\ge1-\varepsilon.
\]
这些导数有界，给出场的欧氏全局 Lipschitz 性及双向完备性。对任意水平向量 \(\xi\) 和竖直速度 \(b\)，
\[
 \begin{aligned}
 S_g(F)((\xi,b),(\xi,b))
   &=H\sinh z\cosh z\,|\xi|_h^2+b\,d_yH(\xi)+H_z b^2\\
   &\ge z^2|\xi|_h^2-\varepsilon |z|\,|\xi|_h |b|+(1-\varepsilon)b^2\ge0 .
 \end{aligned}
\]
最后一个二元二次型的行列式为 \(1-\varepsilon-\varepsilon^2/4>0\)。欧氏应变的水平块为零，混合块在 \(r>0,z\ne0\) 时非零，因此欧氏不单调。

**任意完备平坦度量的障碍。** 设 \(Q\) 为 \(-F\) 流的时间 \(T=2\pi\) 映射。水平分量整圈回到原位，若 \(z\ne0\)，则 \(|z|\) 严格下降，故
\[
 \operatorname{Fix}Q=\mathbb R^2\times\{0\},\qquad
 DQ(y,0)=\operatorname{diag}\!\left(I_2,e^{-T(1+\varepsilon f(y))}\right).
\]
导数公式来自沿零高度轨道的竖向变分方程，因 \(d_yH(y,0)=0\) 且 \(f\) 在旋转下恒定。特别地，横向乘子随半径变化。

若有完备平坦单调度量，以其全域欧氏等距坐标 \(\Phi\) 表示，则 \(N=\Phi Q\Phi^{-1}\) 在整个欧氏三维空间非扩张。确实 \(-F\) 的流微分不增长，取连接曲线长度下确界即可。欧氏非扩张映射的固定集闭且凸。两个固定点间线段上的任一点，其像到两端的距离均不增加，三角不等式只能取等，故像等于该点。由 CF2-v1 的维数论证，\(\Phi(\operatorname{Fix}Q)\) 为整张仿射平面。作刚体变换把它写为 \(\{(u,0):u\in\mathbb R^2\}\)。

记 \(N(u,w)=(B(u,w),C(u,w))\)。与任意固定点 \((a,0)\) 比较有
\[
 |B(u,w)-a|^2+|C(u,w)|^2\le |u-a|^2+w^2
 \qquad(\forall a\in\mathbb R^2).
\]
一次项迫使 \(B(u,w)=u\)。再比较任意两个同高点 \((u,w),(u',w)\)，水平方向已经用尽原距离，因此 \(C(u,w)=C(u',w)\)。于是 \(N=(u,c(w))\) 的导数在整个固定平面上恒为 \(\operatorname{diag}(I_2,c'(0))\)。固定点处 \(DN(\Phi(p))=D\Phi(p)DQ(p)D\Phi(p)^{-1}\)，与原横向乘子变化矛盾。证毕。

CF3-v1 的原点线性化为 \(J\oplus1\)，满足半单虚轴谱条件。这里用的是整周期固定点集的全域结构，原场零点没有正维分支。该证明不适用于所有不完备平坦度量，也没有推出所有平坦算法失败。


<a id="flat-controls"></a>

## CF4-v1　哪些已有类不能用作曲率分离（candidate）

**双向流完备的 C533-v1。** 沿用 [C533-v1 的对象与记号](../../../topics/intrinsic_monotonization/complete_curved_metrics.md#complete-negative-curvature)。额外假设 \(+F\) 也正向完备。则对给定 \(c>0\)，C533-v1 的三个条件还等价于存在完备平坦度量满足 \(S_g(F)\succeq cg\)。有双曲零点时，普通单调性的同一推论也成立。不要求一致欧氏可比。

只证由条件 2 构造平坦度量。先按 C533-v1 第二步消去慢块二次项。写当前局部坐标为 \(x=(x_s,x_f)\)，\(r=|x|\)，慢块输出的三次齐次项为 \(Q_3\)。若有慢块，给定 \(K>0\)，再作 \(y=x+(H_3(x),0)\)，其中
\[
 H_3(x)=-\int_0^\infty e^{tB}\big[Q_3(e^{-tA}x)-
        K|e^{-tA}x|^2(e^{-tA}x)_s\big]\,dt .
\]
系数为 \(O(e^{-2ct})\) 可积。与原二次消去同样微分，得到 \(DH_3(x)Ax-BH_3(x)=-Q_3(x)+K|x|^2x_s\)。坐标变化不改变二次项，故新场 \(Y\) 的慢块输出为 \(B y_s+K|y|^2y_s+O_K(|y|^4)\)。令 \(r=|y|\)。慢块的对称导数至少为 \((c+Kr^2-O_K(r^3))I\)，快块至少为 \((c+\epsilon/2)I\)，交叉块范数至多 \(Lr+O_K(r^2)\)，其中 \(L\) 只依赖不变的二次项。取 \(K>4(L+1)^2/\epsilon+2\)，再缩小球使交叉块范数不超过 \((L+1)r\)。由
\[
 2(L+1)r |v_s||v_f|
 \le \tfrac{\epsilon}4|v_f|^2+\tfrac{4(L+1)^2}{\epsilon}r^2|v_s|^2
\]
得某 \(\eta>0\) 使 \(\operatorname{sym}DY\succeq(c+\eta r^2)I\)。纯慢块取任意 \(K>0\) 后缩球，纯快块直接用严格谱余量。

在此球内以 \([\delta,2\delta]\) 为过渡环带，构造 \(Z=(1-\chi)Y+\chi\lambda y\)，球外取 \(\lambda y\)。由慢快块下界，环带上原场有至少 \(\eta\delta^2\) 的严格余量。取 \(|Y|\le Mr\)，则截断额外的应变下界为 \(-\chi'M^2r/(4\lambda)\)，故选 \(\lambda\) 充分大得到全域 \(\operatorname{sym}DZ\succeq cI\)。\(Z\) 双向完备且负流趋零。原场双向完备，故 C533-v1 的截面拼接直接取 \(\beta\equiv1\)，得到全域微分同胚 \(\Psi:U\to\mathbb R^n\) 使 \(\Psi_*F=Z\)。拉回欧氏度量即证。若 \(+F\) 可有限时逃逸，这个证明在双向流配对处中断，此处不作平坦判定。

**C536-v1 的整个有限阶旋转类。** 沿用 [C536-v1](../../../topics/intrinsic_monotonization/degenerate_rotation.md#degenerate-rotation) 的 \(A(s)=s^m a(s),\ s=r^2,\ m\ge1,\ a(s)>0\)，旋转速度为 \(B(s)\)。其判据
\[
 B(s)=B(0)+s^m b(s),\qquad
 |m b(0)|\le \sqrt{2m+1}\,a(0)
\]
也等价于全域完备平坦单调度量存在。这里不需双向流完备。必要性直接用该定理的局部条件。

为证充分性，设 \(P(r)=rA(r^2)\)，则 \(\dot r=P(r)\)，\(\dot\theta=B(r^2)\)。记 \(C(s)=(1+2m)a(s)+2sa'(s)\)，有 \(P'(r)=s^m C(s)\)。取 \(0\le\chi(s)\le1\) 光滑，原点附近恒为 1，支撑在 \(C>0\) 的充分小区间中。令
\[
 q=\frac{m b(0)}{\sqrt{2m+1}\,a(0)},\qquad
 \widehat B(0)=B(0),\qquad
 \widehat B'(s)=q\chi(s)s^{m-1}\sqrt{a(s)C(s)}
\]
并在支撑外令该导数为零。于是 \(\widehat B(s)-B(s)=O(s^{m+1})\)。取
\[
 \psi(s)=\int_0^s\frac{\widehat B(u)-B(u)}{2u A(u)}\,du .
\]
分子光滑且消失到 \(m+1\) 阶，故被积函数光滑。令 \(\phi=\theta+\psi(r^2)\)，沿原场 \(\dot\phi=\widehat B(r^2)\)。

再选光滑 \(k(r)\ge0\)，在包含整个角速度变化区间的原点邻域恒零，其他地方使 \(P'+kP\ge0\)。这可令 \(k\) 在 \(P'>0\) 的小区间内从零过渡到 \(1+(P'/P)^2\)，以后保持后者。取
\[
 R(r)=\int_0^r \exp\!\left(\int_0^u k(v)\,dv\right)du .
\]
则 \(R=r\) 于角速度变化区间，\(R'\ge1\)，所以 \((r,\theta)\mapsto(R,\phi)\) 给出整个平面的光滑微分同胚，中心由光滑旋转矩阵 \(e^{\psi(|x|^2)J}\) 保证正则。拉回 \(dR^2+R^2d\phi^2\) 得完备平坦度量。在 \(R=r\) 且 \(C>0\) 的内区，欧氏正交极标架下应变为
\[
 \begin{pmatrix}s^m C(s)&s\widehat B'(s)\\s\widehat B'(s)&s^m a(s)\end{pmatrix},
 \qquad\det=s^{2m}a(s)C(s)(1-q^2\chi(s)^2)\ge0 .
\]
外区角速度为常数，故应变的两个特征值为 \(\partial_R(R'P)=P'+kP\ge0\) 和 \(R'P/R>0\)。中心连续延拓即可。该构造包括临界等号，未断言全域一致可比。

**其他检验。** 非正规线性剪切及虚轴半单的旋转场由 C533-v1 的线性判别直接取常内积；真鞍点在原点的负谱已排除所有度量。Hopf 开单位圆盘 \(F=(1-r^2)x+\omega Jx\) 在 \(R=r/\sqrt{1-r^2}\) 下为 \(R\partial_R+\omega\partial_\theta\)，直接拉回 \(dR^2+R^2d\theta^2\) 即给完备平坦强单调度量。若包含整个吸引周期圈，横向收缩乘子排除一切单调度量。一般非单连通开域即使允许完备平坦度量，也未必有一个覆盖整张欧氏空间的单张等距坐标，CF1–CF3 的反证均在单连通全空间内进行。此处没有对平面环带上 C534-v1 的一般回归芽作平坦分类。

### CF1–CF4 的已知边界及先例

- [da Cruz Neto、Ferreira、Lucambio Pérez、Németh，2003 年稿](https://optimization-online.org/wp-content/uploads/2003/08/709.pdf)，§4.1 Problem 4.4、式 (12) 及其后，已在完备 \(K=-1\) 度量下单调化场 \(X=(e^{p_1}(\cosh p_2-1),e^{-p_1}\sinh p_2)\)。直接求导可见 \(X\) 零线上横向特征值为 \(e^{-p_1}\)，故 CF1 的平坦障碍也适用于这个已有例子。CF1 给出全域 Lipschitz 的显式场及另一张一致欧氏可比的非平坦度量。不能把在曲度量下允许变化的横向特征值本身当作首次发现。
- [Li、López、Martín-Márquez、Wang，推论 3](https://www.researchgate.net/publication/227033665_Resolvents_of_Set-Valued_Monotone_Vector_Fields_in_Hadamard_Manifolds) 已在 Hadamard 流形上对单调场、在其定义域与某个正步长的预解定义域交集闭凸时，给出零集闭凸性。[Bauschke、Ouyang、Wang，2020 年稿，Fact 2.13(i)](https://cmps-people.ok.ubc.ca/bauschke/Research/126.pdf) 明载对闭仿射子空间 Fejér 单调的序列在该空间上的投影恒定。CF3 的水平投影保留也是这一初等事实的应用。本文已直接证明所需部分。
- [Duvall、Sontag，CDC 2024](https://sontaglab.org/FTPDIR/2024_cdc_nonexpansive_final.pdf)，引理 8、定理 1，研究严格凸范数下、存在有界轨道的非扩张系统，分析不变凸集上的等距作用与极限集的线性描述。CF3 检验整周期固定平面的**横向导数**，平面内动力学本来就是线性等距旋转。
- [Eldering、Kvalheim、Revzen，2018 年稿](https://arxiv.org/pdf/1711.03646)，定理 2 以紧致无边界的正规吸引不变流形、稳定丛正则性及局部可线性化为假设，给出全域纤维线性化。CF2 底空间非紧，标量横向坐标直接由积分得到，不依赖该定理。CF4 的截面法先例见前文 Kvalheim–Sontag 定理 2。

以上为范围比对。零集凸性、仿射投影不变性和纤维线性化均有先例。CF1–CF4 的组合命题尚未核定外部优先性。这些结论比较的是原向量场的单调度量存在性，未涉及任何欧氏预解式的共轭判据。


**分离例复算。** 在仓库根目录运行 `python3 research/code/intrinsic_monotonization/verify_separation.py`。Python 3.12.16、SymPy 1.14.0，两组精确恒等式均通过，无浮点容差或随机种子。CF1 从度量和原场直接求李导数、行列式、两种高斯曲率及零线上的 Jacobian。CF3 核对旋转的 Killing 性、应变分块、径向梯度上界的平方和分解及横向速率。完备性、全域固定集与排除所有完备平坦度量均由解析论证承担。

<a id="focus-reconstruction"></a>

## 对反驳席定理 2 的独立重算

复核 [平面焦点首个非零齐次项与临界等号](adversary.md#focus-first-jet) 的式 (8)–(16)，含非旋转对称及无限阶反例。以下 \(d,m,a,b,Q,\Lambda_Q\) 均按该节。未发现影响结论的缺口。

**任意度量下的上界。** 先取 \(Q=I\)。由 \(\phi_t\phi_T=\phi_T\phi_t\) 和 \(D\phi_T(0)=I\)，两次 Taylor 展开保留 \(d\) 阶项给 \(e^{tA}H_d(x)=H_d(e^{tA}x)\)，半圈旋转排除偶数阶，单位圆等变性给出 (8)。对 \(g_0=I\)，\(\phi_T^*g-g=DH_d+DH_d^\top+O(r^d)\)。基点改变量为 \(O(r^d)\)，度量非恒定项乘导数扰动为 \(O(r^d)\)，后者的平方为 \(O(r^{2d-2})\)。将任意严格小于归一化下极限的 \(c\) 作为局部应变下界系数时，沿 \(0\le t\le T\) 的距离为 \(r+O(r^2)\)，拉回的度量为 \(I+O(r)\)，均一致。因此除以 \(Tr^{2m}\) 后的积分下界趋于 \(cI\)，对负 \(c\) 也成立。左侧极限即矩阵 \(M\)，其半迹为 \((m+1)a\)，半谱差为 \(m\sqrt{a^2+b^2}\)。若下极限为负无穷则上界自动成立。任意可行度量在中心的对称导数相对度量迹为零，故二次型为零，中心内积只剩常数倍。缩放 \(Q\mapsto\rho Q\) 使首项系数与归一化上界同时乘 \(\rho^{-m}\)。

**可达性和临界核。** 对 \(e^{-tA}\phi_t(x)\) 求时间导数积分，边界项恰为 \(\phi_T(x)-x\)，所得平均坐标的一阶导数在中心为恒等。令 \(V_t=e^{-tA}U(e^{tA}y)\)，因 \(U\) 为偶数次齐次，有 \(V_{t+T/2}=-V_t\)。故 \(-T^{-1}\int_0^Tt\,\partial_t V_t\,dt=-U(y)\)，给出消项符号。共形因子 \(u=-\log(1-\kappa^2r^2/4)\) 满足 \(-e^{-2u}\Delta u=-\kappa^2\)，且 \(Y(u)=(\kappa^2/2)a r^{2m+2}+O(r^{2m+4})\)。在所有指定的 \(\kappa\ge0\) 下，距离与 \(r\) 之比趋于 1，最小相对应变的首项都达到 \(\Lambda_Q\)。

临界时扭转 \(w=e^{\ell r^2J}z\) 附加角速度 \(2\ell z\cdot Y\)。按 \(s=r^2\)，该项首项为 \(2\ell a s^{m+1}\)，故新增的对称混合项为 \(2(m+1)\ell a s^{m+1}\)。以 \(n=(1,-mb/a)\) 代入，式 (15) 的可调核向系数为 \(-4m(m+1)\ell b\ne0\)（取 \(\ell\ne0\)）。固定符号和大小后，单位核向上的正余量为二阶，正交补保持固定正下界，故交叉项的 Schur 补损失至多四阶。\(O(r^3)\) 的余项也不影响充分小去心邻域上的正定性。该论证只给出局部度量。

**压力检验。** 非对称例在正横轴上，五次项的导数除以 \(r^4\) 等于 \(\left(\begin{smallmatrix}5/2&-1\\5&-1/2\end{smallmatrix}\right)\)，在 \((1,-\sqrt3)\) 上的二次型正是 \(1-4\sqrt3\)。对无限阶例，\(sE_q'=q E_q/s\) 在 \(s>0\) 有界。全阶导数在零点一致，逐阶变分方程即给固定时间映射的全阶一致。\(j=0\) 的径向、角向应变分别由径向速度导数和扭曲因子对数导数乘径向速度得到，均非负。\(j=1\) 的可行度量若存在，旋转平均仍可行。归一化后的误差为 \(O(s\|DV\|+r|V|)\)，因 \(\|DV\|=O(E_{1/2}/s)\)、\(|V|=O(rE_{1/2})\)，除以 \(E_{1/2}/s\) 后为 \(O(s)\)。对角项趋零而非对角项趋 \(1/2\)，出现负特征值 \(-1/2\)，矛盾。
