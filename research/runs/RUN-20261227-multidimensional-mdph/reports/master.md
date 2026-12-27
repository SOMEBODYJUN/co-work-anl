# 单纯形势差、可实现性与弯曲解集上的 EG+ 分离

**M1–M5 v1，candidate。** 下文用欧氏距离，有限维，所有最近锚来自同一非空闭集 \(S\)。M1 给通用单侧式，M2 确定它对哪些势差已经最优，M3 刻画满维障碍，M4–M5 区分标量信息的强弱并给出同一算法的参数分离。最接近的一维内部基线为 [C529](../../../topics/common_structure/ppa_distance_profile.md)。

<a id="m1"></a>
## M1　单纯形与带有历史项的下降

令 \(x_t=y+Vt,\ q(t)=d_S(x_t)^2,\ G=V^\top V,\ H(t)=q(t)-t^\top Gt\)。给定非空凸窗 \(\Omega\subset\mathbb R^k\)，只要求 \(K\succeq0\) 且
\[
 f(t)=H(t)+t^\top Kt=q(t)-t^\top Mt\quad\text{在 }\Omega\text{ 上凹},\qquad M=G-K.
\]
\(M\) 可以不定。\(H(t)=\inf_{p\in S}(\|y-p\|^2+2\langle Vt,y-p\rangle)\)，故 \(K=0\) 总可用。下文统一记 \(Q_D(v)=v^\top Dv\)。

**定理。** 对 \(a,b\in\Omega,\ p_a\in P_S(x_a),\ g_a=2V^\top(x_a-p_a)\)，有
\[
 q(b)-q(a)\le g_a^\top(b-a)+Q_M(b-a). \tag{1}
\]
对 \(0\le i\le k\)，设 \(t_i\in\Omega,\ \theta_i\ge0,\ \sum_i\theta_i=1,\ \bar t=\sum_i\theta_i t_i\)，则
\[
 \sum_i\theta_iq(t_i)-q(\bar t)\le
 \sum_{i<j}\theta_i\theta_j Q_M(t_i-t_j). \tag{2}
\]
在 \(k=2,3\) 时右侧分别有三条、六条边，无需点仿射独立。若要上界一个顶点，用 \(\theta_j>0\) 解出 \(q(t_j)\)，保留其余顶点的负系数。例如 \(w=u+\sum_i\gamma_i(u-v_i),\ \gamma_i\ge0\)，在 \(u,w,v_i\) 都在窗内时
\[
 q(w)\le (1+\textstyle\sum_i\gamma_i)q(u)-\sum_i\gamma_iq(v_i)
       +Q_M(w-u)+\sum_i\gamma_i Q_M(v_i-u). \tag{3}
\]
内部点在 (2) 中得到下界。仅取 \(S=\{-1,1\}\)，两端距离为零，中点距离为一，已经排除把这个下界反向照用。任意符号重心也不能套用 (2)。

**证明。** 将 \(p_a\) 固定，得 \(q(a+sd)\le q(a)+s g_a^\top d+s^2Q_G(d)\)，其中 \(d=b-a,\ 0<s<1\)。用凹性把 \(f(b)-f(a)\) 放到 \((f(a+sd)-f(a))/s\) 下，再令 \(s\downarrow0\)，得 (1)。所以边界、非唯一投影任选锚均成立。若 \(x_a\in S\)，取 \(g_a=0\)，仍有 \(0\le q(b)\le Q_M(d)\)。对 \(f\) 用 Jensen 并展开二阶矩即 (2)。在 \(u\) 用 (1) 分别乘权重 \(1,\gamma_i\) 后相加，一次项消去即 (3)。

**通用势定理。** 允许每一步重新选 \(y,V,\Omega,K\)，把该步所有物理点写成 \(x_{t_i}\)。令
\[
 E^+-E=\sum_i\lambda_i q(t_i)+B,\qquad \sum_i\lambda_i=0,
\]
其中 \(B\) 是其余已知项，正负权都可用。取任意 \(\pi_{ij}\ge0\) 满足 \(\sum_j(\pi_{ji}-\pi_{ij})=\lambda_i\)，记 \(d_{ij}=t_j-t_i,\ D_i=\sum_j\pi_{ij}d_{ij}\)。则
\[
 E^+-E\le B+\sum_i g_i^\top D_i
    +\sum_{ij}\pi_{ij}Q_G(d_{ij})
    -\left\langle K,\sum_{ij}\pi_{ij}d_{ij}d_{ij}^\top\right\rangle_{\rm tr}. \tag{4}
\]
这只需逐边加 (1)。当 \(D_i=0\) 时连这个节点的锚也不用求。当 \(D_i\ne0\) 时，同一行合并后只需一个所选最近锚在一个方向上的上界。可以针对该行择最有利的最近锚，不能拿窗外固定解的条件代入。若 \(E_j\ge0\)，逐步有右端 \(\le-\eta_j R_j^2,\ \eta_j>0\)，则 \(\min_{j<N}R_j^2\le E_0/\sum_{j<N}\eta_j\)。若另有 \(\eta_jR_j^2\ge c E_j,\ 0<c\le1\)，则 \(E_j\le(1-c)^j E_0\)。这里 \(R_j\) 的身份须由具体算法给出，完整算子残差为 \(d(0,F(x))\)。若某一步用单个 \(v\in F(x)\)，只有 \(d(0,F(x))\le\|v\|\) 自动成立。留域、输入覆盖和分支选择仍须逐算法证明。

<a id="m2"></a>
## M2　有限势差的最优界及实际距离实现

先约去退化。只在 \(L=\operatorname{span}(\Omega-\Omega)\) 上比较二次型。对 \(d\in L\cap\ker V\)，在相对内点沿 \(\pm d\) 取短线，凹性给 \(Q_K(d)=0\)，故 \(Kd=0\)。于是 \(K|_L\) 唯一降到 \(VL\) 上的物理二次型。改用该切片正交坐标并平移基点，以下 \(t\in\mathbb R^r,\ r=\dim VL,\ G=I_r,\ M=I_r-K\)，\(x_t=(t,0)\)。原 \(f\) 与新 \(f\) 只差仿射函数。\(r=0\) 时 \(q\) 常数。

**定理。** 设 \(0<r<n\)，窗有界，有限节点 \(t_i\in\Omega\)。取每点一个最近锚，允许给出联合线性信息 \(Ag\le b\)，其中 \(g=(g_i)_i\)。例如不规定某行，或规定 \(\langle g_i,v_i\rangle\) 的上下界。对 \(\sum_i\lambda_i=0\)，在所有满足这些条件的闭集和所选锚上，
\[
\begin{aligned}
 \sup\sum_i\lambda_i q_i
 &=\sum_i\lambda_iQ_M(t_i)+\sup_{f_i,g_i}\sum_i\lambda_i f_i,\\
 f_j-f_i&\le (g_i-2Mt_i)^\top(t_j-t_i)\quad(\forall i,j),\qquad Ag\le b. \tag{5}
\end{aligned}
\]
两个可行性问题等价。右侧可行且有有限上界时，左侧由一个紧集达到。也可对同一点复制行，要求多个指定的活动锚。这种规定允许选锚，不强制全部活动锚满足同一限制。

**证明。** 必要性即 (1)。反过来，写 \(h_i=g_i-2Mt_i\)，设
\[
 F_0(t)=\min_i\{f_i+h_i^\top(t-t_i)\},\qquad Q(t)=C+Q_M(t)+F_0(t).
\]
(5) 给 \(F_0(t_i)=f_i\) 且第 \(i\) 支活动。对 \(\overline\Omega\) 上任意 \(t\) 和活动支 \(i\)，令 \(v=2Mt+h_i\)。对 \(u\in\overline\Omega\)，
\[
 Q(u)\le Q(t)+v^\top(u-t)+\|u-t\|^2.
\]
窗有界，取同一 \(C\) 使所有 \(Q(t)\ge\|v\|^2/4\)。将
\[
 (t-v/2,\ \sqrt{Q(t)-\|v\|^2/4},\ 0,\ldots,0)
 \tag{6}
\]
对所有这样的 \(t,i\) 收集成 \(S\)。每支的活动域闭且有界，故 \(S\) 紧。到 (6) 的平方距离正是上式右端，在 \(u=t\) 取等。故 \(q=Q\) 且所有指定斜率由真实最近锚给出。常数 \(C\) 在势差中抵消。有限线性规划的有限最优值可达，证毕。这个构造允许 \(K\succ I_r\)，没有全轴延拓要求。

**对偶及无斜率的充要条件。** 设 (5) 可行。其最优值也等于
\[
 \inf_{\pi,\mu\ge0}\left\{\sum_{ij}\pi_{ij}Q_M(d_{ij})+b^\top\mu:
 \sum_j(\pi_{ji}-\pi_{ij})=\lambda_i,\quad (D_i)_i=A^\top\mu\right\}. \tag{7}
\]
将 (1) 对应的线性约束与 \(Ag\le b\) 分别乘 \(\pi,\mu\)，消去 \(q,g\) 即给出对偶，由有限维线性规划强对偶取等。不可行的对偶记作 \(+\infty\)。因此 (4) 在这个几何信息模型上穷尽一切线性势差的有限上界，绝对高度约束或附加算子结构须另处理。

若不给斜率，令 \(\alpha_i=(-\lambda_i)_+,\ \beta_i=(\lambda_i)_+\)。有限上界存在当且仅当存在非负矩阵 \(\Gamma\)，行和 \(\alpha_i\)，列和 \(\beta_j\)，且
\[
 \sum_j\Gamma_{ij}t_j=\alpha_i t_i .
\]
此时最坏值恰为 \(\sum_i\lambda_iQ_M(t_i)\)。充分性按行用 Jensen，取 \(F_0=0\) 达到。若不存在这样的矩阵，有限 Farkas 分离给出 \(a_i,c_j,h_i\)，满足
\(a_i+c_j+h_i^\top(t_j-t_i)\ge0\) 及 \(\sum_i\alpha_i a_i+\sum_j\beta_j c_j<0\)（仅取正质量行列）。故凹多面函数 \(F_0(t)=\min_i[a_i+h_i^\top(t-t_i)]\) 在列节点至少为 \(-c_j\)，在行节点至多为 \(a_i\)，从而 \(\sum_i\lambda_i F_0(t_i)>0\)。任意正倍数均可由 (6) 实现，上界为无穷。相同重心本身不足以通过这个检验。

**全域的绝对高度。** 仍设 \(r<n\)，现改为 \(\Omega=\mathbb R^r\)。给定 \(q_i,g_i\) 的非空有限表存在真实闭集实现，当且仅当 (1) 对每对数据成立，且
\[
 M\succeq0,\qquad g_i\in\operatorname{ran}M,\qquad 4q_i\ge g_i^\top M^\dagger g_i.
\]
必要性由任一支撑二次函数全域非负得出。反向令 \(Q(u)=\min_i[q_i+g_i^\top(u-t_i)+Q_M(u-t_i)]\)。各支全域非负且 \(Q(t_i)=q_i\)。在任意活动点，其曲率为 \(I\) 的上支撑也全域非负，所以 (6) 的根号有意义，直接对全域收集并取闭包即可。局部窗不能直接采用这组全域高度条件。

<a id="m3"></a>
## M3　满维窗口的全部可行曲率及低维限制

**定理。** 在上面的物理坐标下设 \(r=n\)。令 \(U=\operatorname{int}\Omega\)，
\[
 W=\left(\operatorname{span}\{x-p:x\in U,\ p\in P_S(x)\}\right)^\perp .
\]
则全部可行矩阵恰为
\[
                  0\preceq K\preceq P_W. \tag{8}
\]
并且只要 \(x,x+w\in U,\ w\in W\)，就有 \(P_S(x+w)=P_S(x)+w\)。

**证明。** 对 \(p\in P_S(x)\)，记 \(n_x=x-p\)。沿 \(x-sn_x,\ 0\le s<1\)，到 \(S\) 的距离等于 \((1-s)\|n_x\|\)，因为三角不等式给下界，\(p\) 达到上界。故 \(H\) 在这条线段上仿射，短线凹性给 \(Kn_x=0\)。因此 \(\operatorname{ran}K\subset W\)。

若两点差 \(w\in W\)，固定两端各自的最近锚，得 \(|q(x+w)-q(x)|\le\|w\|^2\)。沿该段等分 \(N\) 次，右侧变为 \(\|w\|^2/N\)，故 \(q\) 沿段常数。在 \(U\) 内沿任一 \(W\) 方向考察 \(f\) 得 \(K|_W\preceq I\)。反向在 \(U\) 的任意足够小球内，对其中两点 \(x,x+d\) 还可保证 \(x+P_{W^\perp}d\in U\)，于是
\[
 q(x+d)=q(x+P_{W^\perp}d)
 \le q(x)+2\langle n_x,d\rangle+\|P_{W^\perp}d\|^2.
\]
因此 \(q(x)-\|P_{W^\perp}x\|^2\) 在每个这样的小球内有逐点上支撑，故凹。连续函数在凸域上局部凹蕴含凹，例如限制到任一闭线段，充分细等分后相邻割线斜率递减，再以连续性取极限。边界由内点逼近。较小 \(K\) 由再减凸二次型得出。

为证明投影集合平移，取足够小的 \(s>0\) 令 \(z=x-sn_x,\ z+w\in U\)。任取 \(p'\in P_S(z+w)\)，有
\[
 d_S(x+w)\le\|x+w-p'\|\le s\|n_x\|+d_S(z+w)=\|n_x\|=d_S(x+w).
\]
若 \(n_x\ne0\)，三角取等给 \(p'=p+w\)。零距离时结论直接成立。交换两端即得集合等式。

**推论。** 满维窗上 \(K\succ0\) 当且仅当 \(\Omega\subset S\) 时才可能，此时 \(q\equiv0\)。若活动法向张成环境空间，则 \(K=0\)。因此平面弯曲曲线或三维曲面在满维窗上只要没有上述局部平移方向，就没有非零统一矩阵。特别地，球面上的任意满维开窗都只有 \(K=0\)。在圆柱面上可能保留轴向曲率。结论不要求唯一投影或光滑性。

对给定 \(K\) 以及 \(U\) 中有限样本，令 \(W_0=\operatorname{ran}K\)。满维数据 \(q_i,g_i\) 的精确可实现条件为 \(0\preceq K\preceq I,\ g_i\perp W_0,\ 4q_i=\|g_i\|^2\)，并且
\[
 q_j\le q_i+g_i^\top(t_j-t_i)+\|P_{W_0^\perp}(t_j-t_i)\|^2 .
\]
必要性来自 (8) 和 (1)，因为 \(P_{W_0}\preceq P_W\)。充分性取 \(S=\bigcup_i(t_i-g_i/2+W_0)\)，逐支展开即得。这里必须限定内点。例如 \(S=\{(-1,0),(1,0)\}\) 时，跨到分界线会增加活动锚。更直接地，令 \(S=(\mathbb R\times\{0\})\cup\{(0,2)\},\ \Omega=\mathbb R\times[0,1]\)，水平曲率 \(1\) 可用；将窗改为水平线上方、到抛物线 \(4y=x^2+4\) 下方的切半平面 \(4y\le 2a x-a^2+4\)，\(a\ne0\)。切点处额外的最近锚 \((0,2)\) 给出非零水平斜率，故边界锚不能全用内点正交条件。

**低维窗。** 在一般有效维数 \(r\) 下，\(m=\operatorname{rank}K\le\dim_H S\)。事实上两向相加 (1) 给
\[
 \langle p_t-p_u,x_t-x_u\rangle\ge Q_K(t-u).
\]
在内点通过 \(\operatorname{ran}K\) 作 \(m\) 维小球，任选投影的逆映射都是 Lipschitz 的，常数至多为最小正特征值的倒数。因此其像的 Hausdorff 维数至少 \(m\)（Lipschitz 映射对每个覆盖直径至多乘同一常数）。当 \(m=0\) 结论直接成立。若 \(P_S\) 在物理窗邻域 \(C^1\) 单值，则 \(K\) 可行等价于在所有内点 \(K\preceq V^\top DP_S(x_t)V\)，这里再取原坐标且只在 \(L\) 上比较。它由 \(\nabla d_S^2(x)=2(x-P_S(x))\) 和沿线二阶导数得出。对 \(C^2\) 流形，这个导数在管内含形算子的逆因子，不能把它一概换成切空间投影。若 \(S\) 有界，\(H\) 的活动仿射函数斜率一致有界，故 \(H\) 是 Lipschitz 的。任何包含无限射线的窗上，(1) 对应的 \(H\) 上支撑会沿 \(Q_K(d)>0\) 的射线二次下降，矛盾。全域时故 \(K=0\)。单点集在任意窗上 \(H\) 仿射，亦只有有效零曲率。

<a id="m4"></a>
## M4　任意方向与固定坐标的分界

对 \(0\ne v\in L\)，令 \(a(v)\) 是使每条窗内平行线上的 \(s\mapsto H(t+sv)+a(v)s^2\) 凹的最大系数。它由所有相应非退化三点的 Jensen 差商取下确界给出。由逐线检验，
\[
 K\text{ 可行}\quad\Longleftrightarrow\quad
 K\succeq0,\qquad Q_K(v)\le a(v)\quad(0\ne v\in L).
\]
因此允许任意方向最优标量查询的基线可以恢复整套矩阵证书。在 (4) 的每一条弦上，甚至还可以用该弦单独的最大系数代替 \(Q_K(d_{ij})\)，结果只会加强。一般 Jensen 式同样可在重心向顶点的各弦上用 (1)。矩阵从这些推演中不可能严格胜过所有方向的最强标量信息。若只知道坐标轴上的模数，不能把它们放到对角线上直接认作可行矩阵。下面给出在这一明确受限信息下的严格分离。

<a id="m5"></a>
## M5　同轴剖面与相反 EG+ 行为

**模型。** 令 \(\sigma\in\{+1,-1\},\ \epsilon=1/300\)，定义
\[
 T_\sigma=\begin{pmatrix}1/2&\sigma/4\\\sigma/4&1/2\end{pmatrix},\quad
 B_\sigma=T_\sigma^{-1}-I,\quad
 C=\begin{pmatrix}2&1\\1&1\end{pmatrix},\quad
 \psi(u)=\sqrt{1+\|u\|^2}-1,
\]
\[
 \phi_\sigma(u)=\sqrt{u^\top B_\sigma u+\epsilon\psi(u)^2},
 \qquad S_\sigma=\{(u,z)\in\mathbb R^2\times\mathbb R:z\ge\phi_\sigma(u)\}.
\]
\(B_\sigma\) 的特征值为 \(1/3,3\)。\(\phi_\sigma\) 是非负凸函数 \(\|B_\sigma^{1/2}u\|,\sqrt\epsilon\,\psi(u)\) 的二范数，所以闭凸。沿每条非零射线，第二分量严格凸且在正半轴为正，故边界有真实弯曲，顶点 \(0\) 处不光滑。两例均用同一规则，记 \(w=(t,z),\ r=w-P_{S_\sigma}w\)，取单值全空间场
\[
 F_\sigma(w)=(C r_{1:2},\ \max(-|z|,\min(r_3,|z|))).
\]
投影及剩余投影均非扩张（将两点投影最优性不等式相加即得），截断也 Lipschitz，故 \(F_\sigma\) 全域 Lipschitz。且 \(\langle F_\sigma(w),r\rangle\ge0\)，即全域最近锚条件。若 \(z\ne0\)，零点要求 \(r=0\)。当 \(z=0\) 时，下文投影方程给 \(r_{1:2}=0\) 仅在 \(t=0\) 成立。故完整零集就是 \(S_\sigma\)。

给定任意 \(t_0\in\mathbb R^2,\ w_0=(t_0,0)\)。对固定 \(\alpha>0,\ 0<\beta\le1\)，每步两次点值。下文 \(t_1,t_2\) 表示当前向量的两个坐标，迭代编号另用 \(j\)。
\[
 w'=w-\alpha F_\sigma(w),\qquad w^+=w-\beta\alpha F_\sigma(w'). \tag{9}
\]
整个输入平面不变。结论仅对这些初值，测量 \(q(t)=d_{S_\sigma}(t,0)^2\) 及原场真残差 \(\|F_\sigma(t,0)\|\)。

**定理。** 在窗 \(\Omega=\mathbb R^2,\ y=0,\ V=[e_1,e_2]\) 上，记
\[
 K_*=(T_\sigma^{-1}+\epsilon I)^{-1},\quad
 A_\infty=C^{1/2}(I-K_*)C^{1/2},\quad L_*=\lambda_{\max}(A_\infty).
\]
则 \(K_*\) 是最大可行矩阵。沿两坐标轴的完整 \(q\) 函数、每条坐标平行直线上的最佳标量模数及 \(K_*\) 的谱都与符号无关。混合项符号可改变以下精确阈值。

1. \(0<\alpha<1/L_*\) 时，对所有平面初值有
   \[
    q(t^+)\le[1-\beta\alpha m(1-\alpha^2L_*^2)]q(t),
    \qquad m=\lambda_{\min}\!\left(C^{1/2}(I-T_\sigma)C^{1/2}\right)>0. \tag{10}
   \]
2. \(\alpha=1/L_*\) 时，每个平面初值仍有线性收敛，但没有对所有初值一致的严格收缩因子。两种收敛情形均有 \(w_j\to0\) 且真残差线性趋零。
3. \(\alpha>1/L_*\) 时存在平面初值使距离和真残差趋于无穷。
4. 特别地，\(\alpha=13/10\) 适用于正号模型的 (10)，而在负号模型上，从任意 \(t_1\ge t_2\ge0,\ t_1>0\) 出发，第一坐标每步至少乘 \(1+39\beta/100\)。两例可以取相同的任意小初值。

**投影与全窗证书。** 暂略符号下标。点 \((t,0)\) 的投影为 \((p,\phi(p))\)，其中 \(p\) 唯一最小化 \(\|t-p\|^2+\phi(p)^2\)。故
\[
 t=T^{-1}p+\epsilon a(p)p,\quad a(p)=1-(1+\|p\|^2)^{-1/2},\qquad
 DP_{xy}(t)=(T^{-1}+\epsilon D(p))^{-1},
\]
\[
 D(p)=a(p)I+(1+\|p\|^2)^{-3/2}pp^\top .
\]
这里 \(P_{xy}(t)=p\)，上式由强凸最优性及隐函数定理得出。径向与垂直特征值为 \(1-(1+\|p\|^2)^{-3/2}\) 及 \(a(p)\)，故 \(0\preceq D(p)\prec I\)。由最优性微分，
\[
 \nabla(q/2)=t-p,\qquad K_*\prec DP_{xy}(t)\preceq T,\qquad
 I-T\preceq\nabla^2(q/2)\prec I-K_* .
\]
由投影方程，\(\|t\|\to\infty\) 必有 \(\|p\|\to\infty\)，于是 \(DP_{xy}(t)\to K_*\)。这既证最大性，也给出任一直线方向 \(v\) 上的最佳统一模数 \(Q_{K_*}(v)\)。两模型经任一坐标反射互换，所以每根坐标轴上 \(q\) 完全相同，且两种 \(K_*\) 对角相同、交叉项异号。距离平方是非二次的，因为投影导数在原点与无穷远不同。特别地，
\(\|t\|^2/4\le q(t)\le\|t\|^2\)。

**单侧下降。** 取 \(s=C^{-1/2}t,\ J(s)=q(C^{1/2}s)/2,\ U=\nabla J\)，则 \(mI\preceq\nabla^2J\prec A_\infty\)，(9) 转为
\(s'=s-\alpha U(s),\ s^+=s-\beta\alpha U(s')\)。写 \(u=U(s),\ v=U(s')\)，(1) 直接给
\[
\begin{aligned}
 q(t^+)-q(t)
 &\le-2\beta\alpha\langle u,v\rangle+\beta^2\alpha^2 v^\top A_\infty v\\
 &\le-\beta\alpha\big[(1-\alpha^2L_*^2)\|u\|^2+(1-\beta\alpha L_*)\|v\|^2\big].
\end{aligned}
\]
第二行用 \(\|u-v\|\le\alpha L_*\|u\|\)。由 \(J(0)=0\) 和 \(m\)-强凸性有 \(\|u\|^2\ge2mJ(s)\)，即 (10)。条件 \(\alpha=1/L_*\) 时，先由同式得 \(q\) 不增，故 \(s\) 有界。\(U(0)=0\) 和连续性使预测点、输出点及两条连线也在同一有限球内。在此球上 Hessian 最大特征值有严格小于 \(L_*\) 的统一上界，重用上式即得依赖初值的线性率。由 \(m\|s\|\le\|U(s)\|\le L_*\|s\|\) 以及 \(F_\sigma(t,0)=(C^{1/2}U(s),0)\)，真残差和距离等价到正常数。

**锐性。** 由 \(p=K_*t+\epsilon K_*p/\sqrt{1+\|p\|^2}\) 得 \(U(s)=A_\infty s+O(1)\)，余项全域一致有界。沿半径积分得
\(q(C^{1/2}s)=s^\top A_\infty s+O(\|s\|)\)。故
\[
 s^+=(I-\beta\alpha A_\infty+\beta\alpha^2 A_\infty^2)s+O(1).
\]
在单位最高特征向量 \(e\) 上，乘子 \(\xi=1+\beta\alpha L_*(\alpha L_*-1)\)。当 \(\xi>1\)，有 \(e^\top s^+\ge\xi e^\top s-B\)，取 \(e^\top s_0>B/(\xi-1)\) 即指数发散。当 \(\xi=1\)，从 \(s_0=Re\) 出发，任意固定步数 \(N\) 后 \(s_N=Re+O_N(1)\)，故 \(q(t_N)/q(t_0)\to1\)。这也排除带统一前因子的统一几何率。

**同一参数的直接检验。** 正号时 \(C(I-T_+)=\left(\begin{smallmatrix}3/4&0\\1/4&1/4\end{smallmatrix}\right)\) 与 \(C^{1/2}(I-T_+)C^{1/2}\) 相似。由 \(0\preceq T_+-K_*\preceq\epsilon I,\ \|C\|<3\)，有 \(m=1/4,\ L_*<3/4+3/300=19/25<10/13\)。负号时
\[
 t-p=D_t t,\quad
 D_t=I-(T_-^{-1}+\epsilon a(p) I)^{-1}
   =\begin{pmatrix}d&b\\b&d\end{pmatrix},\qquad d\ge1/2,\ b\ge0 .
\]
这是因为 \(D_t\succeq I-T_-\)，且 \(T_-^{-1}\) 的非对角元为正。若 \(t_1\ge t_2\ge0\)，则 \((CD_t t)_1\ge t_1+t_2/2,\ (CD_t t)_2\ge(t_1+t_2)/2\)。因此 \(-t'_1,-t'_2\ge3t_1/10\)。校正增量为 \(\beta\alpha C D_{t'}(-t')\)，两分量非负，第一分量至少为 \(39\beta t_1/100\) 且不小于第二分量。因此扇区不变，得到第 4 项。

**比较范围。** 两个模型的算法、参数、初始化、坐标剖面、逐坐标最佳统一模数、谱和全域最近锚条件相同。仅靠这些信息无法同时保证正号实例允许的步长。它们的向量点值、非坐标方向曲率和变换后的 Lipschitz 常数可区分。正号实例中即使只在平面，欧氏 Lipschitz 常数也至少是原点导数第一列的范数 \(\sqrt{10}/4>10/13\)。不过，变换 \(t=C^{1/2}s\) 已给出单调 \(L_*\)-Lipschitz 的标准 EG 场。故 (10) 的开步长窗能由既有度量下的 EG 分析恢复。此例确证坐标信息缺失会改变真实阈值，并给出边界行为，不能据此声称优于最强变度量方法，亦不覆盖任意初值的原三维问题。

## 一手基线与结论边界

| 对照 | 原文定理及对象 | 与本文的关系 |
|---|---|---|
| [Rajba–Wąsowicz，Opuscula Math. 31 (2011)](https://opuscula.agh.edu.pl/vol31/1/art/opuscula_math_3107.pdf) | Theorem 2.1、Corollary 2.3，区间上强凸函数的方差修正与加权 Jensen | 逐线改号并减二次型即可得到 (2) 的基础机制。 |
| [Taylor–Hendrickx–Glineur，2016 年 11 月 2 日稿](https://arxiv.org/pdf/1502.05666) | Theorem 1，式 (3)，有限凸函数值及次梯度表的插值充要条件 | 以 \((-f_i,-h_i)\) 代入即 (5) 的凹函数插值部分。 |
| [Chazal–Cohen-Steiner–Mérigot，FoCM 11 (2011)](https://geometrica.saclay.inria.fr/team/Fred.Chazal/papers/ccsm-gipm-11/ccsm-gipm-11.pdf) | Proposition 3.1，平方全域 1-半凹的函数可在高一维表示为闭集距离的平方 | (6) 使用相同升维机制。M2 的局部有限表另检查共同平移、紧性、指定最近锚及势差不变性。 |
| [Leskelä–Vihola，arXiv:1404.0999v3](https://arxiv.org/pdf/1404.0999v3) | Theorem 1.3(i) 给出有限一阶矩概率核的逐点凸序与逐点鞅耦合等价，参数空间取单点即 Theorem 1.1(i) 引述的 Strassen 结果 | 同质量归一化后的 \(\Gamma\) 正是有限情形。这里另用实际紧集实现违反凸序时的无界势差。 |
| [Leobacher–Steinicke，2020 年 2 月稿](https://arxiv.org/pdf/1811.10578) | Theorem C，\(C^2\) 流形在唯一投影开域上的导数，含离流形距离与形算子 | 适用于 M3 的光滑管内比较。满维 (8) 直接处理任意非空闭集。 |
| [Gorbunov 等，ICML 2023](https://proceedings.mlr.press/v202/gorbunov23a/gorbunov23a.pdf) | Theorem 4.2 首项 (10)、附录 Theorem C.2，\(L\)-Lipschitz 且 \(\rho\)-star-negative comonotone，\(2\rho<\gamma_1<1/L,\ 0<\gamma_2\le\gamma_1-2\rho\) | M5 的变换场 \(U\) 满足 \(\rho=0,\ L=L_*,\ \gamma_1=\alpha,\ \gamma_2=\beta\alpha\)，原定理已给同一开窗的均方残差界。本文另直接估计原距离。 |

**仍待核查。** 尚未建立这些结果相对全部先例的原创性。M2 的最坏集可以随斜率表改变，它没有构造固定算子上的最坏轨道。M5 确认两个固定坐标模数不充分，更强对照应允许任意方向标量证书与已知变度量方法。

**复算。** 在仓库根用 Python 3.12.16 运行 `python3 research/code/multidimensional_mdph/master/check.py`。[脚本](../../../code/multidimensional_mdph/master/check.py) 仅用有理数，复核 M5 的两个矩阵、阈值两侧及发散系数，统一窗和轨道证明见正文。

```text
sign=+1, K11=240300/481601, K12=120000/481601, det(C^-1-alpha*M)=631879/48160100
sign=-1, K11=240300/481601, K12=-120000/481601, det(C^-1-alpha*M)=-61768121/48160100
```

<a id="inertia"></a>
## M1 的惯性 PPA 实例与量词检查

固定 \(0\le\beta<1,\ \lambda>0\)，令 \(d=x-x^-,\ g\in F(x^+),\ b=\lambda g\)，实际更新为 \(x^+=x+\beta d-b\)，\(S\subseteq F^{-1}(0)\) 非空闭。每步只对实际根作下列假设，若要求任意选支均可用，须对每个可达根逐一满足。假设存在 \(p\in P_S(x)\) 使
\(\langle x^+-p,g\rangle\ge-\rho\|g\|^2\)。取 \(V=[d,b]\)，基点 \(x\)，窗含 \(0,-e_1,h=(\beta,-1)^\top\)，记 \(a=1-2\rho/\lambda\)。势取
\[
 E(x,x^-)=d_S(x)^2-\beta d_S(x^-)^2+c\|d\|^2.
\]
由 (4) 从 \(0\) 到 \(h,-e_1\) 分别送质量 \(1,\beta\)。一次项为
\(-2\langle x-p,b\rangle=-2\langle x^+-p,b\rangle+2\beta\langle d,b\rangle-2\|b\|^2\)。加上两条边的 Gram 项，交叉项消去，得
\[
 E(x^+,x)-E(x,x^-)
 \le-\left\langle\binom d b,
 \left[\begin{pmatrix}
 (1-\beta^2)c-\beta(1+\beta)&c\beta\\
 c\beta&a-c
 \end{pmatrix}\otimes I\right]\binom d b\right\rangle
 -\beta K_{11}-h^\top Kh. \tag{11}
\]
这使用的是旧点 \(x\) 的同一个最近锚。若仅要求输出最近锚则可能失败。取完整图
\(\{(-1,0),(1,0),(4/5,-8/5)\}\)，\(S=\{-1,1\},\ \lambda=1,\ \rho=0,\ x^-=x=-4/5\)。唯一输出 \(x^+=4/5\) 满足输出最近锚条件。两端距离都是 \(1/5\)，(11) 在 \(K=0\) 却会要求 \(0\le-\|b\|^2\)。这是单步反例，无全域输入覆盖主张。

三角不等式给 \(E\ge(1-\beta)d_S(x)^2-2\beta d_S(x)\|d\|+(c-\beta)\|d\|^2\)，右侧正定当且仅当 \(c>\beta/(1-\beta)\)。若 \(0<\beta<1\) 且 \(K=0\)，(11) 中的消耗矩阵正定等价于此条件和
\[
 a>c+\frac{c^2\beta^2}{(1-\beta^2)c-\beta(1+\beta)}.
\]
记 \(c=c_0(1+u),\ c_0=\beta/(1-\beta),\ u>0\)。右侧减去 \(a_*=\beta(1+\beta)/(1-\beta)^2\) 后等于 \(c_0(u-\beta)^2/[(1-\beta^2)u]\)。最优 \(c_*=c_0(1+\beta)\)。对 \(\beta=0\) 单取 \(0<c<a\)。因此 \(a>a_*\) 时，按上述方式选择 \(c\)，设消耗矩阵的最小特征值为 \(\delta>0\)，沿有定义且条件持续成立的轨道，
\[
 \sum_{j\ge0}\bigl(\|d_j\|^2+\lambda^2 r_F(x_{j+1})^2\bigr)
 \le\sum_{j\ge0}\bigl(\|d_j\|^2+\|b_j\|^2\bigr)\le E_0/\delta.
\]
若有额外曲率，只有在 (11) 的总消耗统一支配相应项后才能给出相同结论。势非负本身不保证近端根存在或轨道留域。

当 \(0<\beta<1,\ a=a_*,\ c=c_*\) 时，矩阵二次型恰为
\(\beta c_* \|d_{j+1}-d_j\|^2/(1-\beta)\)。若轨道另有界，令 \(\|x_j\|\le B\)。对每个固定 \(N\)，由相邻速度差趋零，\(d_j-N^{-1}\sum_{i=1}^N d_{j+i}\to0\)，故 \(\limsup\|d_j\|\le 2B/N\)。再令 \(N\to\infty\)，得到 \(d_j\to0,\ b_j=\beta d_j-d_{j+1}\to0\)，从而真残差趋零。若 \(S\) 有界，势的正定下界即给轨道有界。若所有解锚成立，可改用任意固定解的单点势在 \(K=0\) 下得有界。上述临界结论不含残差平方可和或一般点收敛。

<a id="pl3-independent"></a>
## C546-v1 球面例的独立复核

**结论。** [PL-3](../../../topics/multidimensional_mdph/plane_algorithms.md#pl3) 在指定六维开初态集上成立。以下沿用该页归一化 \(l,d,G,P,Q,H_c,\Gamma\) 及公式编号。[PL-1](../../../topics/multidimensional_mdph/plane_algorithms.md#pl1) 表中两条显式更新均有 \(w=ad,\ b=0\)，只直接读 \(K_{22}\)。惯性行用 \(w=\lambda g-\beta d\)，锚定行用 \(w=\lambda g\)。四行的 (W) 均要求同一旧点 \(x\) 的最近锚。单锚推论限于对应单点集，Halpern 末点加速还需调用点对条件。

**根与轨道。** 直接代入 \(T^{-1}\)，两块列范数分别小于 \(.73,.066\)，得 \(\operatorname{Lip}F\le.9826\)，故 \(y\mapsto w-F(y)\) 对任意 \(w\) 都有唯一不动点。\(M_{33}<-10^{-6}\)，耦合后的模态却都在单位圆内。由 (9) 和 \(j+1\ge0\)，
\[
 |Z_j|/q^j\le e q(1.229/.89+.0014/.63)<.015.
\]
这对所给 \(A',B'\) 同样成立，法向扰动归一后小于 \(3\cdot10^{-10}\)，所以两截断全时不激活。两对不同的递推根使模态系数到初态对的实仿射映射可逆。开集性仅用于初态，无需假定全部轨道满足 (W)。取原文 \(v,p,y_\epsilon\)，由 \(F(y_\epsilon)=\epsilon m(q)v\) 得商的分子含 \(1-\|v\|<0\)，排除任意有限的全图两点共单调下界及全零锚统一条件，不据此排除其他特定单锚。

**曲率与比较。** 代入扰动后两切分量误差上界 \(.0015,.00027\)，可将 \(H_c\) 上下界分别取成 \((\operatorname{Re}R-\beta)1.229^2+.0021\) 与 \((\operatorname{Re}R-\beta)1.228^2-.0021\)，均在 (10) 范围内。结合 (10)，整三角窗上的投影导数在两列张成空间内下界为 \([1-(.002+.0000041)^2]/1.000002>.999\)。用 \(p_j=x_j/\|x_j\|\) 得 \(-1.12<a_{\rm act}<-1.06\)，取 \(\rho=1.06\) 后 (7) 左端除以 \(l^2Q\) 至多
\[
 c_0+1.12-.999-
 \frac{.999\beta(1+\beta)1.50+2\beta(.999-c_0).223}{1.002}<-.0728.
\]
首步 \(\|d^+\|>\|d\|\)，故任何 \(c\ge0\) 都无法补偿同列对角证书的 \(.06Q\) 缺口。单个共同秩一证书相对满扣至少损失
\[
 \frac{\beta(1.50\cdot.998-.230^2)}
 {\beta(1+\beta)1.52+1.002+2\beta\cdot.230}>.295.
\]
满扣后 (6) 右端仍大于 \(-.15\)，故秩一比较严格。此判断限于 (6) 的首步证书。允许对 \(-e_1,h\) 两弦各取最优一维证书仍可覆盖矩阵收益。已复跑 [有理数检验](../../../code/multidimensional_mdph/plane/check_plane.py)，三项输出均通过。
