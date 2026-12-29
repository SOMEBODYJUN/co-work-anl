<a id="bregman-calculus"></a>

# A　两种 Bregman 剖面的微分、正向几何条件与精确单步界

本报告给出有限维证明。§1–§3 处理对象、取到和曲率，§4–§5 给出对偶松弛 Bregman PPA 的单步界、局部化和全图模型，§6 固定整条一维射线代价，证明两支的最坏因子和临界值。§6 的极值类允许改变维数、核和闭凸集。它不蕴含固定核、固定算子或整条轨道上的最优性。本文不作首创性判断。

## 1　定义域、投影和单侧微分

在有限维实仿射空间的平移坐标中取内积，梯度、对偶向量均取相对于此空间的代表。令 \(h\) 为闭真 Legendre 凸函数，\(U=\operatorname{int}\operatorname{dom}h\)，\(V=\operatorname{int}\operatorname{dom}h^*\)。使用有限维 Legendre 对偶性质，即两梯度在 \(U,V\) 间互为连续逆，且在对应点有 Fenchel 等式。记
\[
D_h(a,b)=h(a)-h(b)-\langle\nabla h(b),a-b\rangle,
\qquad a\in\operatorname{dom}h,\quad b\in U .
\]
在概率单纯形上先固定和为 1 的仿射空间。梯度可模去常数向量。令 \(S\) 为闭集，\(y\in U,\ p=\nabla h(y)\)。

* 左投影取 \(S\cap\operatorname{dom}h\ne\varnothing\)。对 \(t\in I_B=\{t:p+t\eta\in V\}\) 记 \(x(t)=\nabla h^*(p+t\eta)\)，\(Q(t)=\inf_{z\in S}D_h(z,x(t))\)，\(G(t)=D_h(y,x(t))=D_{h^*}(p+t\eta,p)\)，其中域外点代价为 \(+\infty\)。展开得
  \[
  B(t)=Q(t)-G(t)=\inf_{z\in S\cap\operatorname{dom}h}\{D_h(z,y)+t\langle\eta,y-z\rangle\}.
  \]
* 右投影须有 \(S\cap U\ne\varnothing\)。对 \(t\in I_R=\{t:y+tv\in U\}\) 有
  \[
  R(t)=\inf_{z\in S\cap U}D_h(y+tv,z)-D_h(y+tv,y)
  =\inf_{z\in S\cap U}\{D_h(y,z)+t\langle p-\nabla h(z),v\rangle\}.
  \]
  右式正是对核 \(h^*\)、基点 \(p\)、方向 \(v\)、集合 \(A=\nabla h(S\cap U)\) 的左剖面。第一个自变量在 \(\operatorname{dom}h\) 的有限边界时该展开仍可能成立。以下微分结论只在相应开区间内使用。

两式各自由一个有限候选点给出上界，由 Bregman 非负性给出有限下界，因而在相应开区间上有限、凹、连续。右边的仿射下包络可以另行延拓，但不能由此定义域外的 \(x(t)\)。例如 \(h(s)=-\log s, y=1,\eta=1\) 只有 \(t<1\) 可作左射线。单点集只要各项有定义，就给出仿射剖面，所有凹性余量均为零。

**对偶性质的依据。** 对 \(y\in U\)，令 \(p=\nabla h(y)\)。严格凸性使 \(h-\langle p,\cdot\rangle\) 在以 \(y\) 为心的足够小球面上严格大于中心值。紧性给正间隔，沿射线用凸性可将其延拓为球外的线性增长下界，故 \(p\in V\)。反之对 \(p\in V\)，下文的对偶球估计保证该倾斜函数取到最小值。最小点 \(z\) 不可能在边界。否则取 \(y\in U\)，\(z_s=z+s(y-z)\)，\(s\downarrow0\)，由次梯度单调性知 \(\langle\nabla h(z_s),y-z\rangle\ge\langle p,y-z\rangle\)。以 \(y\) 为心在域内取半径 \(r>0\) 的小闭球，代入 \(z_s\) 处支撑不等式，该球上 \(h\) 的上界至少为 \(h(z_s)+(1-s)\langle p,y-z\rangle+r\|\nabla h(z_s)\|\)，与陡峭性矛盾。因此最小点在内部且唯一，满足 \(p=\nabla h(z)\)。对偶球估计同时给出邻近极小点的一致有界性，取子列和唯一性即得逆映射连续。在共轭定义中交叉代入附近的两个极小点，夹逼即得 \(\nabla h^*(p)=z\)。逆映射严格单调，故 \(h^*\) 内部严格凸。若 \(p_j\in V\) 趋于 \(\partial V\) 的一个有限点且 \(\nabla h^*(p_j)\) 有界，取收敛子列并在 \(h\) 的次梯度不等式中取极限，得到该边界点也是某一 \(z\) 的次梯度，与以上内部性矛盾。这也说明对偶核的陡峭性。

**命题 A1（单侧导数）。** 对上述任一剖面 \(f(t)=\inf_i(a_i+t b_i)\)，设 \(E_\varepsilon(t)=\{i:a_i+t b_i\le f(t)+\varepsilon\}\)。则
\[
f'_-(t)=\lim_{\varepsilon\downarrow0}\sup_{i\in E_\varepsilon(t)} b_i,
\qquad
f'_+(t)=\lim_{\varepsilon\downarrow0}\inf_{i\in E_\varepsilon(t)} b_i .                 \tag{1}
\]
若邻近参数的近极小点一致相对紧，极限点可行、截距下半连续且斜率连续，则上式分别为活跃点的最大和最小斜率。可微当且仅当两极限相等。

证明。取区间内部 \(t\pm r\)。代入这两点给出 \(E_1(t)\) 中斜率的双侧界。同样界对足够靠近 \(t\) 的参数一致成立。取 \(E_\varepsilon(t)\) 中趋于上极限的斜率，在任一 \(s\) 代入并令 \(\varepsilon\downarrow0\)，得到过 \((t,f(t))\) 的上支撑线，故其斜率不超过左导数。反之，在 \(t-\delta\) 取误差 \(\delta^2\) 的近极小点。其斜率至少为 \((f(t)-f(t-\delta))/\delta-\delta\)，并由一致有界和连续性知它在 \(t\) 的误差趋零。左式得证。变换 \(t\mapsto-t\) 得右式。紧性情形取收敛子列即得活跃点公式。□

**取到的范围。** 左投影自动满足上述紧性。固定 \(p_t=p+t\eta\in V\)，取 \(\overline B(p_t,2r)\subset V\)。令 \(C\) 为该球上 \(h^*\) 的上界。对 \(\|p_s-p_t\|<r\)，Fenchel 不等式给
\[
h(z)-\langle p_s,z\rangle\ge r\|z\|-C.
\]
用一个固定可行点控制近极小值，再用闭性和下半连续性即可。记 \(P_t=\arg\min_{z\in S}D_h(z,x(t))\)，则
\[
 B'_-(t)=\max_{z\in P_t}\langle\eta,y-z\rangle,
 \qquad B'_+(t)=\min_{z\in P_t}\langle\eta,y-z\rangle.                 \tag{2}
\]
右投影若 \(A\) 在整个对偶空间闭，例如 \(S\subset U\) 紧，则在对偶坐标中同证，活跃斜率为 \(\langle p-\nabla h(z),v\rangle\)。仅相对闭于 \(V\) 不够。

**反例。** 取 \(h(s,w)=e^s+w^2/2,\ y=(0,0),\ v=(0,1)\)，
\[
 S_0=\{(-n,1/\sqrt n): n\in\mathbb N,\ n\ge5\}.
\]
这是闭集，各候选截距为 \(1+\delta_n\)，\(\delta_n=1/(2n)-(n+1)e^{-n}>0\) 且趋零。正号由 \(2n(n+1)e^{-n}\) 在 \(n\ge5\) 递减且首项小于 1 得出。故 \(R(0)=1\) 未取到。加入 \((0,\sqrt2)\) 后 \(R(t)=\min(1,1-\sqrt2 t)\)，零点处唯一活跃点的斜率为 \(-\sqrt2\)，左导却为 0。可见单点处仅有取到甚至唯一取到，均不足以替代 (1)。

**原一维定义。** 对 \(h(z)=\|z\|_M^2/2,\ M\succ0,\ \eta=Mv,\ \|v\|_M>0\)，全实轴上
\[
 \frac{2B(t)}{\|v\|_M^2}=\frac{2R(t)}{\|v\|_M^2}
 =\frac{d_{S,M}(y+tv)^2}{\|v\|_M^2}-t^2=H^M_{y,v}(t).
\]
在相应预解边上，图条件为 \(Mv\in F(y)\)。若 \(M\succeq0\) 奇异，在 \(\operatorname{ran} M^{1/2}\) 用欧氏二次核和 \(M^{1/2}S,M^{1/2}y,M^{1/2}v\) 得同一恒等式。取到与投影公式可假设像集闭。奇异二次核在原空间并非 Legendre。上述恢复不改变给定的集合、时间和锚点。

## 2　投影漂移和近端正则支撑

取任意 \(s,t\in I_B\) 及 \(z_i\in P_i\)（\(i=s,t\)）。由活跃仿射函数精确得到
\[
\begin{aligned}
 B(t)+(s-t)\langle\eta,y-z_t\rangle-B(s)
 &= D_h(z_t,x(s))-D_h(z_s,x(s))\\
 &=D_h(z_t,z_s)-\langle n_s,z_t-z_s\rangle,
 \qquad n_s=p_s-\nabla h(z_s).
\end{aligned}\tag{3}
\]
第二行才要求 \(z_s\in U\)。对 \(s=0<t\) 取实现左导的 \(z_t\)，首行即 \(B(t)-tB'_-(t)-B(0)\)。在右剖面取到且用活跃斜率时，首行相应为 \(D_h(y+sv,z_t)-D_h(y+sv,z_s)\)，第二行在对偶坐标应用。

若 \(S\) 凸，沿 \([z_s,z_t]\) 的最优性给 \(\langle n_s,z_t-z_s\rangle\le0\)。若 \(S\) 具有如下相对支撑界
\[
 \langle n_s,z-z_s\rangle\le\beta_sD_h(z,z_s),\qquad z\in S\cap\operatorname{dom}h,\quad \beta_s<1,
\]
则余量至少为 \((1-\beta_s)D_h(z_t,z_s)\)。此处明确使用该支撑不等式，不把各种同名近端正则定义视为等价。例如 \(h\) 在所涉线段上 \(m\)-强凸，且法向满足
\(\langle n_s,z-z_s\rangle\le\|n_s\|\|z-z_s\|^2/(2r)\)，则可取 \(\beta_s=\|n_s\|/(mr)\)，需 \(\|n_s\|<mr\)。在无边界光滑流形上，最优性使 \(n_s\) 正交于切空间。这里用的是对该法向成立的支撑界。正的端点余量不推出整段严格曲率，例如二次核对两个点的下包络可有折点而两侧均为直线。

## 3　由原始几何给出整段曲率

**命题 A2。** 设 \(h\in C^2(\mathbb R^n)\)，\(0<mI\preceq\nabla^2h\preceq MI\)，\(S=\operatorname{zer}F\ne\varnothing\) 闭。对所声明图块所有 \((y,\eta)\in\operatorname{gph} F\) 取 \(0<\|\eta\|\le\delta\)，假定
\[
 d_S(y)\le\ell r_F(y),\qquad r_F(y)=\inf_{w\in F(y)}\|w\|.
\]
给定 \(T>0\)，设 \(C_x=\sqrt{M/m}(\ell+T/m),\ C=C_x+T/m,\ N=MC_x\delta\)。对每个上述图点及每个 \(z\in S\) 满足 \(\|z-y\|\le C\|\eta\|\)，若有一条在 0 两侧可行的 \(C^2\) 曲线 \(\gamma\subset S\)，使
\[
 \gamma(0)=z,\quad \|\gamma'(0)\|=1,\quad
 \langle\eta,\gamma'(0)\rangle\ge\theta\|\eta\|,\quad
 \|\gamma''(0)\|\le K,
\]
其中 \(0<\theta\le1,\ K\ge0\) 一致，则
\[
 B+\kappa G\text{ 在 }[-T,T]\text{ 上凹},\qquad
 \kappa=\frac{m\theta^2}{M+NK}.                                    \tag{4}
\]
若 \(\theta=0\)，由下包络凹性直接取 \(\kappa=0\)，无需曲线。该判据只用图、真残差界、集合的局部可行方向和核常数。

证明。强凸性使每个线性倾斜的核有唯一全空间极小点，且梯度逆为 \(1/m\)-Lipschitz，故 \(\|x(t)-y\|\le T\|\eta\|/m\)。用 \(y\) 的一个欧氏最近解作候选，再用 \(r_F(y)\le\|\eta\|\)，得每个 \(z\in P_t\) 均有
\[
 m\|z-x(t)\|^2\le 2Q(t)\le M(\ell+T/m)^2\|\eta\|^2 .
\]
故 \(z\) 在静态邻域内，且 \(\|p_t-\nabla h(z)\|\le N\)。在 \(t\pm u\) 的下包络中分别代入 \(\gamma(\pm b u)\)，记 \(w=\gamma'(0)\)。二阶展开给
\[
 \limsup_{u\to0}\frac{B(t+u)+B(t-u)-2B(t)}{u^2}
 \le b^2\big(\langle w,\nabla^2 h(z)w\rangle-
 \langle p_t-\nabla h(z),\gamma''(0)\rangle\big)-2b\langle\eta,w\rangle.
\]
取 \(b=\theta\|\eta\|/(M+NK)\) 得上界 \(-\theta^2\|\eta\|^2/(M+NK)\)。又 \(G''(t)=\langle\eta,[\nabla^2 h(x(t))]^{-1}\eta\rangle\le\|\eta\|^2/m\)。于是 \(B+\kappa G\) 的对称二阶上导数处处非正。若某弦下方有严格低点，减去足够小的 \(\varepsilon t^2\) 后仍有此性质，再减新弦会在内部取极小值，与严格负的对称二阶上导数矛盾。证明允许投影切换。□

对含线性方向 \(W\) 的凸柱 \(S+W=S\)，取 \(K=0\)，只需 \(\|P_W\eta\|\ge\theta\|\eta\|\)。对无边界 \(C^2\) 流形，若每个单位法向及其反向都有半径 \(r\) 的上述支撑界，则 \(K=1/r\) 可用。确实，局部写成切平面上的法向图，沿单位切向直线提升的加速度为纯法向，对两向支撑界取二阶极限即得其范数至多 \(1/r\)。应再核验切向分量下界。纯法向射线即使面对球面也可有恒定投影和零曲率。

另一个必要区分是 \(Q\) 的凸性。取 \(h^*(p_1,p_2)=e^{p_1}+e^{p_2}\)，\(S=\{z:z_1+z_2=4\}\)，\(p=(0,0),\ \eta=(1,-1)\)。左投影为 \(4(e^t,e^{-t})/(2\cosh t)\)，
\[
 Q(t)=4\log\frac{4}{2\cosh t}-4+2\cosh t,\qquad Q''(0)=-2<0.
\]
因此一般闭凸集也不能保证 \(0\le -B''/G''\le1\)。下文的 \(\kappa<1\) 是选定的统一下界。

## 4　单步、精确根支与对偶超松弛

选定 \(\lambda>0\)。一次合法 Bregman PPA 边满足
\[
 \eta\in F(y),\qquad \nabla h(x)=\nabla h(y)+\lambda\eta,\qquad
 x^+=\nabla h^*(\nabla h(x)-\alpha\lambda\eta).
\]
需 \(x,y\in U\) 且更新的对偶坐标在 \(V\)。\(\alpha=1\) 时 \(x^+=y\)，一般 \(x^+\) 不是原坐标的线性插值。记 \(E(w)=\inf_{z\in S}D_h(z,w)\)。非零边有 \(G_\lambda=G(\lambda)>0\)。为避免改变原时间变量，仅在分析不等式时使用无量纲坐标
\[
 J=I_B/\lambda,\quad g(s)=G(\lambda s)/G_\lambda,\quad
 q(s)=Q(\lambda s)/G_\lambda,\quad f(s)=q(s)-g(s),\quad
 a=g'(1)=1+D_h(x,y)/G_\lambda>1 .
\]
其中 \(g\) 严格凸，\(g(0)=g'(0)=0,g(1)=1\)。最后一个等式由 \(G'(t)=\langle\eta,x(t)-y\rangle\) 和对称和恒等式得出。记 \(0\le\kappa<1,\ d=1-\kappa,\ c=d+\kappa a\)，令 \(q_1=q(1)\)。

**定理 A3。** 假定 \(L>0,\sigma\ge0\)，
\[
 q(0)\le L^2,\qquad f'_-(1)\ge-2\sigma q_1,
 \qquad q-dg=B(\lambda\,\cdot)/G_\lambda+\kappa g\text{ 在 }I\subset J\text{ 上凹},              \tag{5}
\]
其中区间 \(I\) 包含 \([0,1]\)。前两式分别等于 \(E(y)\le L^2 D_h(y,x)\)、\(\lambda\max_{z\in P_\lambda}\langle\eta,y-z\rangle\ge-2\sigma E(x)\)。它们是同一边上的误差界与端点条件。若命题 A2 的真残差界及核界成立，则 \(E(y)\le M\ell^2\|\eta\|^2/2\)，\(G_\lambda\ge\lambda^2\|\eta\|^2/(2M)\)，故可取 \(L=M\ell/\lambda\)。一条边的误差界本身不保证完整纤维的真残差界。

令
\[
 \Phi_\sigma(u)=\frac{\kappa a u+d(1-g(1-u))}{1+2\sigma u},\quad
 q_R=\sup_{u\ge0,\ 1-u\in I}\Phi_\sigma(u),\qquad
 q_E=\frac{L^2+c}{1+2\sigma}.
\]
则 \(q_1>0\)，且
\[
 E(y)+cG_\lambda\le(1+2\sigma)E(x),\quad q_1\ge q_R,\qquad
 \sqrt{\frac{E(y)}{E(x)}}\le
 \min\left\{L\sqrt{\frac{1+2\sigma}{L^2+c}},\frac{L}{\sqrt{q_R}}\right\}.       \tag{6}
\]
\(q_E\) 只是因子分母中的数，不一定是 \(q_1\) 的下界。\(\sqrt E\) 是本报告使用的误差量，未假设其满足三角不等式。

证明。对 \(s=1-u\in I, u\ge0\)，取 \(q-dg\) 在 1 处的左支撑斜率得
\[
 0\le q(1-u)\le q_1-u f'_-(1)-\kappa a u-d(1-g(1-u))
 \le(1+2\sigma u)q_1-\kappa a u-d(1-g(1-u)).                         \tag{7}
\]
取 \(u=1\) 得能量不等式及 \(q_1>0\)。由 \(q(0)\le L^2\)，有 \((1+c/L^2)q(0)\le(1+2\sigma)q_1\)。对全部允许的 \(u\) 取上确界得根支，且 \(q_R\ge c/(1+2\sigma)>0\)。□

**二次核核对。** \(g(s)=s^2, a=2,c=1+\kappa\)。令
\[
 b=\frac{\sqrt d+\sqrt{d+4\sigma}}2,\qquad u_*=(\sqrt d\, b)^{-1}.
\]
若 \(1-u_*\in I\)，则 \(q_R=b^{-2}\)，因为
\[
 1+2\sigma u-b^2(2u-du^2)=(1-\sqrt d\, b u)^2.
\]
由此得到原来的 \(\min\{L b,L\sqrt{(1+2\sigma)/(L^2+1+\kappa)}\}\)。这里的取样位置只用给定参数计算，原稿另一个依赖实际左导的顶点条件也可使用。当区间不足时，只取区间内的上确界。不能用 \(q''\ge0\) 补足域外信息。

**松弛。** 若 \(1-\alpha\in I,\alpha>0\)，(7) 的第一条上界直接给
\[
 E(x^+)\le E(x)-G_\lambda\big[\alpha f'_-(1)+\kappa a\alpha+d(1-g(1-\alpha))\big].           \tag{8}
\]
若另知 \(f'_-(1)\ge\beta\)，将括号内斜率换为 \(\beta\) 后严格为正即可。对 \(\alpha>2\) 也须验证全部定义域和整段曲率。二次核下 \(\beta=2\xi/\lambda\) 恰给 \(\alpha[2(1+\xi/\lambda)-\alpha(1-\kappa)]\)。例如 Burg 核 \(h=-\log\)，\(F(y)=1-1/y\)，输入 \(x=1/10\)，\(\lambda=1\) 有 \(y=2/11,\eta=-9/2\)。\(\alpha=5/2\) 的新对偶坐标为 \(5/4\)，已出 \((-\infty,0)\)。

**如何从单步得到整轨。** 对每个被允许的非零边若 (6) 给出统一因子 \(\rho<1\)，取 \(\alpha=1\) 即有 \(E(x^+)\le\rho^2E(x)\)，且 \(G_\lambda\le (1+2\sigma)E(x)/c\)。松弛情形若 (8) 括号统一至少为 \(\Delta>0\)，并有 \(E(x)\le C_0G_\lambda\)，则 \(\rho=\sqrt{1-\Delta/C_0}\) 可用，\(G_\lambda\le E(x)/\Delta\)。存在非零边时 \(C_0\ge\Delta\)。在命题 A2 的全局核界和同一真残差界下，用欧氏最近解与三角不等式即可取 \(C_0=M^2(\ell+\lambda/m)^2/\lambda^2\)。

更具体地，设固定步长、所有允许边满足上述同一收缩因子且有 \(G_\lambda\le C_1 E(x)\)、\(0<\alpha\le A\)，则
\[
 \|x^+-x\|\le A\lambda\|\eta\|/m
 \le A\sqrt{2MC_1 E(x)}/m=:b_0\sqrt{E(x)}.
\]
零边固定于解。若每个输入 \(x\in O\)（开集）至少有一个被允许的更新，并且每个允许更新均满足上述同一组估计及合法性，则
\(b_0\sqrt{E(x^0)}/(1-\rho)<\operatorname{dist}(x^0,O^c)\)
使每个有限前缀都留在 \(O\)。证明是归纳求和，包含刚算出的最后一步。由总长度有限及 \(E(x)\ge m d_S(x)^2/2\)，迭代收敛到闭集 \(S\) 内一点。\(r_F(y)\le\|\eta\|\le\sqrt{2MC_1E(x)}/\lambda\)。本段使用全局核界，若只在局部使用就须另证每条所需线段的核界。图块选择的结论只有在覆盖所有实际分支时才升级为完整预解结论。

## 5　静态可核的非二次全图模型

取 \(h^*(w,z)=\Psi(w)+\Phi(z)\)，两标量函数为偶 \(C^2\) 函数，在 0 取零，且 \(0<\mu\le\Psi'',\Phi''\le H\)。例如两者均可取 \(r^2/2+(1-\cos r)/4\)，此时 \(\mu=3/4,H=5/4\)。令 \(\phi=\Phi^*\)，原算子为
\[
 F(u,n)=(D\phi'(n),b\phi'(n)),\qquad D>0,\ b>0,\quad S=\mathbb R\times\{0\}.
\]
这是全空间单值算子。写 \(\nabla h(x)=(w,z)\)，\(\nabla h(y)=(w_y,r)\)，则每个输入的唯一解为
\[
 r=\frac{z}{1+\lambda b},\qquad w_y=w-\lambda Dr,
 \qquad y=(\Psi'(w_y),\Phi'(r)).
\]
因此完整预解覆盖成立。真残差为 \(\sqrt{D^2+b^2}|r|\)，而 \(d_S(y)=|\Phi'(r)|\le H|r|\)。算法不查询投影或距离。

左投影只保留第一坐标。于是 \(Q(t)=\Phi((1+tb)r)\)，
\[
 -B''(t)=D^2 r^2\Psi''(w_y+tDr),\qquad
 G''(t)=-B''(t)+b^2 r^2\Phi''((1+tb)r).
\]
可静态取 \(\kappa=\mu D^2/(\mu D^2+Hb^2)\)。同时
\[
 B'(\lambda)=br\Phi'(r)-Dr[\Psi'(w_y+\lambda Dr)-\Psi'(w_y)]
 \le(bH-\lambda\mu D^2)r^2.
\]
当 \(\lambda\mu D^2>bH\) 时每条非零边的端点斜率为负。固定任意解 \((u_*,0)\) 和 \(r\ne0\)，令 \(u\) 沿适当方向无界，\(\langle F(u,\Phi'(r)),(u-u_*,\Phi'(r))\rangle\) 无下界，故全图上任意有限固定系数的固定解弱 Minty 下界均失败。

保留整个 \(-B''\) 时，切向代价与 \(G\) 的切向部分完全抵消。实际更新为
\[
 z^+=\left(1-\frac{\alpha\lambda b}{1+\lambda b}\right)z,
 \qquad w^+=w-\frac{\alpha\lambda D}{1+\lambda b}z,\qquad E(x)=\Phi(z).
\]
严格单步下降和从任意非解初值收敛的精确区间均为
\(0<\alpha<2(1+1/(\lambda b))\)。确实，令括号内乘子为 \(j\)，则 \(|j|<1\) 时 \(E(x^+)\le |j|E(x)\)，又 \(w-Dz/b\) 不变。上端点产生非平凡二周期，再大则 \(|z|\) 发散。例中取 \(D=2,b=\lambda=1\) 得 \(0<\alpha<4\)，\(\kappa=12/17\)，\(B'(1)\le-7r^2/4\)。区间精确性使用全部剖面或直接的法向递推。仅保留统一 \(\kappa\) 未必达到同一区间。此例也可由对偶法向坐标直接解出，不能据它声称排除了所有已有算法分析。

## 6　固定射线代价时的精确极值

任一非零左射线的归一化 \(g\) 是一元闭真 Legendre 函数在 \(J=\operatorname{int}\operatorname{dom}g\supset[0,1]\) 的限制，且 \(g(0)=g'(0)=0,\ g(1)=1\)。为证这一点，用 \(h^*(p+s\lambda\eta)\) 减仿射项后除以 \(G_\lambda\)，所得函数闭、真，且在 \(J\) 内可微、严格凸。因 \(p\) 是内点，射线参数的有效域内部恰为 \(J\)。在任意有限端点，从内部趋近时 \(X_s=\nabla h^*(p+s\lambda\eta)\) 的范数发散。取 \(p+r\overline B\subset V\)，其中 \(\overline B\) 是闭单位球，记该闭球上 \(h^*\) 的上界为 \(C\)。用方向 \(X_s/\|X_s\|\) 上的球面点代入支撑不等式，得
\[
 s\langle X_s,\lambda\eta\rangle\ge h^*(p+s\lambda\eta)-C+r\|X_s\|\longrightarrow+\infty .
\]
这里 \(h^*\) 在该有限线段有仿射下界。故一元截面的导数在每个有限端点发散，满足 Legendre 条件。

令 \(g^*(P)=\sup_{s\in J}(Ps-g(s))\)，开区间和闭延拓给出同一共轭。以下固定 \(g,L,\sigma,\kappa\)，在所有实现此归一化代价与区间、满足 (5) 且 \(I=J\) 的有限维闭凸集左剖面中取上确界。允许 \(S\) 含核域外的点，只要求与 \(\operatorname{dom}h\) 相交，核域外候选不计入投影。取 \(\lambda=1,G_\lambda=1\) 做构造，对任意给定 \(\lambda>0\) 只需把构造方向除以 \(\lambda\)。

**定理 A4。** 记 \(q_*=\max(q_E,q_R)\)，\(q_R\) 用全 \(J\) 计算，允许 \(+\infty\)。若极值类非空且 \(q_*\ge L^2\)，则
\[
 \max\frac{E(y)}{E(x)}=\frac{L^2}{q_*}.                           \tag{9}
\]
若 \(q_E\ge q_R\) 且 \(q_E\ge L^2\)，该类自动非空。若 \(q_R>q_E\) 且 \(q_R\ge L^2\)，非空当且仅当 \(q_R<\infty\) 且 \(2\sigma q_R>\kappa a\)。对所有参数，保证整个类统一严格收缩的精确临界值为
\[
 T=\begin{cases}
 c/(2L^2),& L^2\ge d g^*(1),\\
 (\kappa a+dP_c)/(2L^2),& L^2<d g^*(1),
 \end{cases}                                                     \tag{10}
\]
下行 \(P_c\in(1,a)\) 由 \(d[1+g^*(P_c)-P_c]=L^2\) 唯一确定。对 \(\sigma<T\)，任何合格边都严格收缩且有统一因子。对每个 \(\sigma\ge T\)，存在不收缩的合格边。

**证明。** 上界已由 (6) 证明。为证取到，先给出通用的几何构造。在对偶空间取
\[
 h^*(w,z,r)=\kappa g(w)+d g(z)+r^2/2,\qquad
 y=0,\quad\eta=(1,1,0).
\]
\(\kappa=0\) 时连同方向的第一分量删掉第一维。令 \(h=(h^*)^*\)，则 \(\nabla h(0)=0\)，对偶射线代价正是 \(g\)。第一坐标在解集中自由，第三坐标固定为 \(\sqrt{2C}\)，其中 \(C\ge0\) 为实际横向法向距离平方的一半。第二坐标取 \(d\mathcal I\)，其中 \(\mathcal I\) 为单点或闭区间。逐坐标最小化得
\[
 q(s)=C+d\inf_{P\in\mathcal I}\{g(s)+g^*(P)-sP\}.                   \tag{11}
\]
所以 \(q-dg\) 在全 \(J\) 凹。式 (11) 只用于构造不同的取等实例，§1 恢复给定原剖面时没有添加坐标。

对任意标量 \(v\) 定义
\[
 A_v=(1+2\sigma)v-c,\quad P_v=(2\sigma v-\kappa a)/d,\quad
 U_v(s)=dg(s)+A_v-dP_v s .
\]
当 \(s\le1\) 时，
\(U_v(s)=(1+2\sigma(1-s))(v-\Phi_\sigma(1-s))\)。
因此 \(v\ge q_R\) 等价于 \(U_v\) 在 \(J\cap(-\infty,1]\) 非负。

1. 若 \(v=q_E\ge\max(q_R,L^2)\)，则 \(A_v=L^2\)，且 \(2\sigma v\le c\)，即 \(P_v\le1<a\)。故 \(U_v\) 在 \(s\ge1\) 增加，遂在全 \(J\) 非负。这等价于 \(d g^*(P_v)\le L^2\)。在 (11) 中取 \(\mathcal I=\{P_v\}, C=L^2-dg^*(P_v)\)，即有 \(q=U_v,\ q(0)=L^2,\ q(1)=v,\ f'_-(1)=-2\sigma v\)。
2. 若 \(v=q_R>q_E\)，任一可行边使 \(v\le q_1<\infty\)。此时 \(A_v>L^2\)。对 \(s\le0\)，由 \(q-dg\) 关于 0 与 1 的弦向左外推，得到
   \[
   0\le q(s)\le dg(s)+(1-s)L^2+s(v-d)=U_v(s)-(1-s)(A_v-L^2).
   \]
   故 \(v-\Phi_\sigma(1-s)\ge(A_v-L^2)/(1+2\sigma)>0\)。在 \([0,1]\) 上两端均不能取上确界，故存在 \(s_*\in(0,1)\) 使 \(U_v(s_*)=0\)。在该内点求导得 \(P_v=g'(s_*)\in(0,a)\)，且 \(A_v=d g^*(P_v)\)。反之，若仅知 \(v<\infty\) 及 \(2\sigma v>\kappa a\)，则 \(P_v>0\)，在 \(s\le0\) 有 \(U_v(s)\ge A_v+dP_v|s|\)，除以 \(1+2\sigma(1-s)\) 后仍一致正。同样得到内点 \(s_*\)。

   取唯一 \(P_0\in(0,P_v)\) 使 \(d g^*(P_0)=L^2\)。存在唯一性来自 \((g^*)'=(g')^{-1}>0\) 在正内点成立。在 (11) 中取 \(\mathcal I=[P_0,P_v], C=0\)。在 0 处取左端，1 附近取右端，故 \(q(0)=L^2, q(1)=v, f'_-(1)=-2\sigma v\)。这也证明第二种情形的非空判据。

最后证临界值。设 \(D(P)=d[1+g^*(P)-P]\)。在 \([1,a]\) 上该函数从 \(d g^*(1)>0\) 严格降到 0，因其导数在 \([1,a)\) 上为 \(d[(g')^{-1}(P)-1]<0\)。若 \(L^2\ge D(1)\)，在 \(\sigma=T\) 取 (11) 的 \(\mathcal I=\{1\}, C=L^2-D(1)\)，两端值均为 \(L^2\)，且 \(f'_-(1)=-2T L^2\)。当 \(\sigma<T\) 时能量支严格。

若 \(L^2<D(1)\)，有唯一的 \(P_c\)，且 \(dg^*(P_c)=L^2+d(P_c-1)>L^2\)。取 (11) 的 \(\mathcal I=[P_0,P_c]\)，其中 \(d g^*(P_0)=L^2\)，\(C=0\)。两端值仍为 \(L^2\)，斜率仍为 \(-2T L^2\)。在 \(s_*=(g')^{-1}(P_c)\in(0,1)\)，有 \(q(s_*)=0\) 且 (7) 取等，故 \(\Phi_T(1-s_*)=L^2\)。对 \(\sigma<T\)，同一位置给 \(\Phi_\sigma(1-s_*)>L^2\)，根支严格。两类临界实例对更大的 \(\sigma\) 仍合法。□

二次核 \(g(s)=s^2\) 时 \(g^*(P)=P^2/4\)，下行 \(P_c=2-2L/\sqrt d\)，(10) 正是
\[
 T_\kappa(L)=\begin{cases}
 (1-L\sqrt{1-\kappa})/L^2,& L<\sqrt{1-\kappa}/2,\\
 (1+\kappa)/(2L^2),&L\ge\sqrt{1-\kappa}/2 .
 \end{cases}
\]
分界描述失去严格收缩的临界参数，不决定每个固定 \(\sigma\) 下的优胜分支。

### 附证　非收缩区的精确一维极值

对 \(\sigma\ge T\)，令 \(m(P)=\max\{D(P),(\kappa a+dP)/(2\sigma)\}\)。同一极值类上的最大平方因子等于
\[
 \max_{P\ge1,\ m(P)\le L^2}
 \min\left\{\frac{L^2}{m(P)},1+\frac{d(P-1)}{m(P)}\right\}.          \tag{12}
\]
证明。临界实例使最大因子至少为 1，故只需分析 \(q(0)\ge q_1\) 的边。取 \(P=(-f'_-(1)-\kappa a)/d\)，在全 \(J\) 的支撑给
\[
 0\le q(s)\le dg(s)+q_1+d(P-1)-dPs.
\]
故 \(q(0)\le q_1+d(P-1)\)，\(P\ge1\)，\(q_1\ge D(P)\)。由斜率界得 \(L^2\ge q_1\ge m(P)>0\)。这证明上界。可行集由临界例非空，由下半连续性和线性下界知为紧集。目标上半连续，故有最大点。

对任一可行 \(P\)，记 \(v=m(P), C=v-D(P)\)。若 \(v+d(P-1)\le L^2\)，则 (11) 取 \(\mathcal I=\{P\}\) 即达其目标。若 \(v+d(P-1)>L^2\) 且 \(P\le a\)，取 \(\mathcal I=[P_0,P]\)，其中 \(dg^*(P_0)=L^2-C\)，\(0\le P_0<P\)，亦得目标。端点 \(P=a\) 时 1 处投影唯一，左导公式依然适用。余下 \(P>a\) 且 \(v+d(P-1)>L^2\) 时，\(m\) 在 \([a,P]\) 连续且严格递增，包括可能有限的右域端点（闭凸函数在有限一侧端点沿域连续）。将 \(P\) 向左移至 \(m(P)+d(P-1)=L^2\) 或 \(a\)，先到即止。目标 \(L^2/m(P)\) 不减，并已属前两种可实现情形。□

这些构造是闭凸集和核的一步极值。若要求给定的原始算子、特定核族、全图同常数、完整迭代轨道同时达到上界，还需新的实现论证。§5 仅证明所给模型自身的区间最优性。

## 7　复算说明与交叉核验

从仓库根目录运行 [calculus_verify.py](../../code/bregman_mdph/calculus_verify.py)，命令为 `python3 research/code/bregman_mdph/calculus_verify.py`。Python 3.12.16、mpmath 1.3.0、SymPy 1.14.0，100 位十进制精度，全为确定性样例。两种仿射展开、支撑式和二次根支共四条符号恒等式化简为零，1,175 个数值等式最大绝对误差为 \(1.920218817\times10^{-98}\)。除等式外另检查凸性符号、支撑上界、模型下降与失稳。下表展示 \(\kappa=0.28\) 下不同参数的 \(E(y)/E(x)\)。四行中一元函数均是归一化的对偶射线代价，并不指定原空间必须使用某一个核。

| 射线代价 | 能量取等 | 平局 | 根支取等 | 能量临界 | 根支临界 |
|---|---:|---:|---:|---:|---:|
| 二次 | 0.674796748 | 0.2899408284 | 0.25 | 1 | 1 |
| 指数 | 0.6849456543 | 0.336601192 | 0.3103287505 | 1 | 1 |
| Burg | 0.6877793968 | 0.3490417869 | 0.3337859993 | 1 | 1 |
| 四次 | 0.6982675168 | 0.3930298146 | 0.3786465421 | 1 | 1 |

### 对 [近端文献报告](ppa.md) 的独立复推

核对 [Lee–Kim v3](https://arxiv.org/html/2105.15042v3) 的 Assumptions 2–4 和 Theorems 4.3–4.4，及 [Laude–Patrinos v4](https://arxiv.org/pdf/2312.09834) 的 (2.1)、Definitions 3.6–3.7、Proposition 3.8、Corollary 3.10、Theorem 4.19。以下沿用被核报告的局部记号。两文均未被用作上文 A4 的证明。

* **LK-W。** 对 \(a=2\gamma/m\)，由同一全图的两种下界，末步可用的 \(d_k\) 系数为 \(1\)（\(a\le1\)）或 \(b+(1-b)/a\)（\(a>1\)），其中 \(b=1-\rho L\)。这给出正 \(\rho\) 时的修正。零 \(\rho\) 时，\(\langle w_{k-1},x_{k-1}-x_k\rangle\ge(m-\gamma)\|x_{k-1}-x_k\|^2\) 是末两步的要点。将末两步内积和用其非负界和上述界加权，令 \(c=(m-\gamma)/L\)，对 \(\sqrt{E_k}\) 配方，损失至多 \(2\theta^2(L/m)(d_{k-1}+d_k)\)，保留 \(2c\theta d_k\)。令 \(\theta=cm/(4L)\) 即得两项系数和 \(2+c^2m/(4L)\)。该补偿严格改善相同的显示界，但未改变 \(1/k\) 阶。\(k=1,\rho=0\) 的单点法锥只使步量界取等。
* **LK-S。** \(2L d_i\ge\|w_i\|^2\ge\mu^2\|x_i-p\|^2\ge2\mu^2E_i/L\)。加入原来舍去的步量后，恰得 \((1+\mu/L)^2\) 的单步分母。二次核和 \(F=\mu I\) 对同一有效锚每步取等。这是固定锚结果，\(\mu>0\) 时原零集单点。
* **LP-U。** 用 \(A=T^{-1}+\rho g\) 单调比较相邻原始图点，即得报告 (6)。若下一能量不降，\(-\langle g(v),w-v\rangle>0\)。沿弦首次回到等高点 \(u\ne v\) 时，梯度增量沿弦投影与初始负导数之比正好是 \(1+D_h(v,u)/D_h(u,v)\)。此比随弦参数严格增，故能量严格上升必要求 \(\lambda>(1-\rho)(1+\beta)\)。反向插值中 \(K\Delta=b\) 且对称部分 \(\xi I\succeq0\)，从而构造的 \(A\) 满域连续极大单调，代回两次预解分别得到指定的 \(v,w\)。故锐性成立于通用对偶能量非增。它不排除超过阈值后某个指定算子仍收敛。
* **LP-C。** 严格下降区间内，若相邻差不趋零，由有界性取相邻对极限，产生满足相邻不等式的等高异点，矛盾。沿原变量聚点子列固定向前平移任意 \(n\) 步，闭图性给出 \(\bar x-(n\lambda+1-\rho)g(v)\in A(v)\)。与任意 \((u,a)\in\operatorname{gph}A\) 比较再令 \(n\to\infty\)，得到 \(\langle g(v),u-v\rangle\ge0\)。取 \(u=v_i\)，可知 \(0\le D_h(v_i,v)\le U(v_i)-U(v)\to0\)。紧性和严格凸性给 \(v_i\to v\)，故 \(x_i/i\to-\lambda g(v)\)。已有有界子列，必有 \(v=0\)。这一版本不预设零点，仍保留原变量聚点存在或强制性的条件。

复跑 [ppa_verify.py](../../code/bregman_mdph/ppa_verify.py) 的 6 条符号式、789 个数值等式和 289 个严格符号检查，等式最大绝对误差 \(3.745341084\times10^{-96}\)。未将本次核验扩展到上述论文其余算法的全套结果，也未判定世界范围先行性。

### 对 [原生模型](models.md) 的独立复推

M1 取 \(z=q_1+1\)，M2 取 \(z=q_1\)，均有 \(z_y=z/2\)、\(z^+=(1-\alpha/2)z\) 且 \(q_2-bq_1\) 不变。M1 的 \(q_2\) 在 \([-36/25,-53/50]\)，\(-z-\log(1-z)\) 二阶导为 \((1-z)^{-2}\)，相应 \(\alpha=3\) 的能量比至多 \(9/16\)。M2 的原核 Hessian 在径向、切向分别为 \(1+3r^2,1+r^2\)，反演后在给定矩形积分得能量比至多 \((1+3r_{\max}^2)/4\)。两个 \(\kappa_h\) 下界均通过整段切向能量对比。两个固定锚反例均有负的一阶内积与正的二阶残差平方，作用域为全维邻域。\(\alpha=4\) 仅非解初值出现真二周期，解点固定。复跑 [models_verify.py](../../code/bregman_mdph/models_verify.py) 的预解等式，最大误差 \(4.9090935\times10^{-91}\)。数值复算未替代上述对整个窗口的证明。

### 对 [调和与反馈博弈报告](splitting_games.md) §1–§3 的独立复推

核对 [HG v1 的 Theorem 4.1 和第 3 节假设](https://arxiv.org/pdf/2610.18560v1)。对两个加权等式解相减即可推出所有合法对偶方向的斜率相同，故 G0 的曲率为零。G1 的紧集界可由可达对偶空间上的强制性及正则零点的逆微分获得。三点展开中的交叉项为 \(\eta\langle g-V(a),b'-a\rangle\)，所以 EGFTRL 有 \(1-d^2\) 的耗散系数。OFTRL 以 \(B_t^2\le2\phi_t\) 控制上一方向误差，在辅助势中得到 \(1-4d^2\)，再用 (G7) 得到原输出前因子。熵匹配硬币在零点的 EGFTRL 导数给平方模 \(1-\eta^2+\eta^4\)。\(\eta=1\) 处须排除有限命中才能否定正指数率，报告的解析零集论证完成了这一步。该端点结论限于 \(\kappa_M=1\) 的统一门，OFTRL 的 \(1/2\) 仅为充分界。

四人模型的每个损失系数对其他玩家分别仿射且与自身行动无关，故确实来自纯策略收益表。\(k(f)>0\) 迫使前两位的均衡均值为零，后两位此时无差异，故所用 \(S\) 是整个 NE 集。内部的真实残差按块消去常数后为 \(\sqrt{k(f)^2+c^2}\|r\|_2\)。由 \(\|f'-f\|\le\eta c\|r\|\) 和 \(\|r'-r\|\ge m\eta l\|r\|\) 得方向差界 \(H_0\)。在 (G12) 中换锚抵消的量为 \(D_f(f,f^+)\)，次序由起点斜率决定。仅保留 (G11) 标量版本时还须乘 \((c^2+l^2)/(c^2+b_0^2)\)，新版已分别写出 \(A_{\rm low}\) 与 \(A_{\rm uni}\)。复核静态窗时，由有理数 \((1-(28135/100000)^2/2)^2\) 下界 \(m\)，可得 \(H_0<1.434749,\ A>0.63047\)。取稍弱的 \(A>0.62\)，仍有 \(A_{\rm uni}>0.0516056\)，(G10) 的分式小于 \(0.073001\)，加上 \(1/24\) 仍小于 \(1/8\)。该模型超出 HG 的加权等式类，其固定最近锚增距反例不排除直接分析前两块。

运行 [games_verify.py](../../code/bregman_mdph/games_verify.py)，575 个等式的最大绝对误差为 \(3.214652\times10^{-101}\)，777 项不等式的最大正违反量为零，Taylor 系数验证误差至多 \(3.8146973\times10^{-34}\)。此处对照的是博弈部分，未以脚本结果认定分裂法的文献结论。
