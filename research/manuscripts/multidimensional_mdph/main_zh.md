# 多维度量距离轮廓：单纯形势不等式、曲率障碍与分裂算法

*研究初稿 · 2026-12-27*

## 摘要

给定非空闭集与有限个算法方向，本文在共同仿射切片上保留距离轮廓的矩阵强凹性，建立任意维的单侧支撑、单纯形与历史势不等式，并给出有界正余维切片上零总质量势差的有限斜率精确距离实现。非负权多滞后近端法由同一势得到闭式最优平方和常数；正惯性临界点具有跨问题紧的最佳平方残差阶，有符号历史则由单位圆频率判据确定固定递推的最优统一常数。对非负滞后权，平方和界与阈值的统一锐性通过原始两近端方程转入多滞后PDHG，凸双线性例达到临界阶。有符号历史的最佳迭代最优性另在固定递推的单锚闭图类中证明。非凸分裂部分保留三维三算子模型，并构造四组坐标松弛的两变量ADMM：其局部参数盒半径为7/25，两组选参过程具有相同的任意三坐标全过程分布，却表现出逐路径收敛与正概率局部离管的分离。最后给出同假设原文推导对照，以及输出有理数证书的有限几何工具。严格增量限定于所列算法、窗口、锚与比较信息；不把共同符号、自动二次型组合或任意k的定义本身视为新算法保证。

**关键词：** 距离函数；非单调算子；单纯形；惯性近端法；三算子分裂；矩阵曲率。

## 1 引言与共同几何对象

一阶与分裂算法的更新通常由少数几个向量生成：当前残差、历史位移、预测残差或锚定方向。环境维数可以很大，一步及其记忆项涉及的几何仍落在这些向量张成的低维仿射空间中。若仅沿最终更新方向估计距离，就会把不同方向的交叉信息压缩为一个标量。本文保留整块切片，研究同一目标集合在多个方向上的联合距离信息。

设全篇空间为有限维实欧氏空间，目标集 \(S\subset\mathbb R^n\) 非空闭。给定 \(y\in\mathbb R^n\) 及列矩阵 \(V\in\mathbb R^{n\times k}\)，定义
\[
 q(t)=d_S(y+Vt)^2,\qquad G=V^\top V,\qquad
 H_{y,V}(t)=q(t)-t^\top Gt.
\]
展开距离平方可得
\[
 H_{y,V}(t)=\inf_{p\in S}\{\|y-p\|^2+2\langle Vt,y-p\rangle\}.
\]
因此 \(H_{y,V}\) 在全空间凹。该性质是距离平方与 Asplund 函数关系的直接形式；把方向数从一变为多，本身不产生额外的算法结论。

本文使用的附加信息是在明确凸窗口 \(\Omega\) 内存在 \(K\succeq0\)，使 \(H_{y,V}(t)+t^\top Kt\) 凹。这里的 \(K\) 是距离轮廓的矩阵强凹证书，不是目标流形的高斯曲率。曲率条件只在受检窗口上使用，同一步的距离节点和最近锚都相对于同一个 \(S\)。固定正定物理度量可先白化；半正定度量的像闭性和原变量恢复需要额外条件。

第2、3节建立共同几何与曲率障碍。第4、5节给出二维算法及三维三算子模型。第6节处理任意非负权历史、临界阶、原生PDHG、共同证书及逐篇原文比较；第7节给出有符号历史的频率判据；第8节处理真实四参数ADMM。第9节说明工具如何使用以及哪些条件仍须从算法提供。共同几何、算子条件与模型证书在各自接口处分别证明。

## 2 单纯形不等式与有限势差的精确实现

<a id="simplex-master"></a>

<a id="m1"></a>
### 单纯形与带有历史项的下降

令 \(x_t=y+Vt,\ q(t)=d_S(x_t)^2,\ G=V^\top V,\ H(t)=q(t)-t^\top Gt\)。给定非空凸窗 \(\Omega\subset\mathbb R^k\)，只要求 \(K\succeq0\) 且
\[
 f(t)=H(t)+t^\top Kt=q(t)-t^\top Mt\quad\text{在 }\Omega\text{ 上凹},\qquad M=G-K.
\]
\(M\) 可以不定。\(H(t)=\inf_{p\in S}(\|y-p\|^2+2\langle Vt,y-p\rangle)\)，故 \(K=0\) 总可用。下文统一记 \(Q_D(v)=v^\top Dv\)。

**定理。** 对 \(a,b\in\Omega,\ p_a\in P_S(x_a),\ g_a=2V^\top(x_a-p_a)\)，有
\[
 q(b)-q(a)\le g_a^\top(b-a)+Q_M(b-a). \tag{2.1}
\]
对 \(0\le i\le k\)，设 \(t_i\in\Omega,\ \theta_i\ge0,\ \sum_i\theta_i=1,\ \bar t=\sum_i\theta_i t_i\)，则
\[
 \sum_i\theta_iq(t_i)-q(\bar t)\le
 \sum_{i<j}\theta_i\theta_j Q_M(t_i-t_j). \tag{2.2}
\]
在 \(k=2,3\) 时右侧分别有三条、六条边，无需点仿射独立。若要上界一个顶点，用 \(\theta_j>0\) 解出 \(q(t_j)\)，保留其余顶点的负系数。例如 \(w=u+\sum_i\gamma_i(u-v_i),\ \gamma_i\ge0\)，在 \(u,w,v_i\) 都在窗内时
\[
 q(w)\le (1+\textstyle\sum_i\gamma_i)q(u)-\sum_i\gamma_iq(v_i)
       +Q_M(w-u)+\sum_i\gamma_i Q_M(v_i-u). \tag{2.3}
\]
内部点在 (2.2) 中得到下界。仅取 \(S=\{-1,1\}\)，两端距离为零，中点距离为一，已经排除把这个下界反向照用。任意符号重心也不能套用 (2.2)。

**证明。** 将 \(p_a\) 固定，得 \(q(a+sd)\le q(a)+s g_a^\top d+s^2Q_G(d)\)，其中 \(d=b-a,\ 0<s<1\)。用凹性把 \(f(b)-f(a)\) 放到 \((f(a+sd)-f(a))/s\) 下，再令 \(s\downarrow0\)，得 (2.1)。所以边界、非唯一投影任选锚均成立。若 \(x_a\in S\)，取 \(g_a=0\)，仍有 \(0\le q(b)\le Q_M(d)\)。对 \(f\) 用 Jensen 并展开二阶矩即 (2.2)。在 \(u\) 用 (2.1) 分别乘权重 \(1,\gamma_i\) 后相加，一次项消去即 (2.3)。

**通用势定理。** 允许每一步重新选 \(y,V,\Omega,K\)，把该步所有物理点写成 \(x_{t_i}\)，其中 \(t_i\in\Omega\)。对每个节点任选 \(p_i\in P_S(x_{t_i})\)，并如式 (2.1) 定义 \(g_i=2V^\top(x_{t_i}-p_i)\)。令
\[
 E^+-E=\sum_i\lambda_i q(t_i)+B,\qquad \sum_i\lambda_i=0,
\]
其中 \(B\) 是其余已知项，正负权都可用。取任意 \(\pi_{ij}\ge0\) 满足 \(\sum_j(\pi_{ji}-\pi_{ij})=\lambda_i\)，记 \(d_{ij}=t_j-t_i,\ D_i=\sum_j\pi_{ij}d_{ij}\)。则
\[
 E^+-E\le B+\sum_i g_i^\top D_i
    +\sum_{ij}\pi_{ij}Q_G(d_{ij})
    -\left\langle K,\sum_{ij}\pi_{ij}d_{ij}d_{ij}^\top\right\rangle_{\rm tr}. \tag{2.4}
\]
这只需逐边加 (2.1)。当 \(D_i=0\) 时连这个节点的锚也不用求。当 \(D_i\ne0\) 时，同一行合并后只需一个所选最近锚在一个方向上的上界。可以针对该行择最有利的最近锚。除非固定解也是该行的最近锚，或另有显式转接估计，否则不能直接代入固定解条件；锚本身可以位于切片之外。若 \(E_j\ge0\)，逐步有右端 \(\le-\eta_j R_j^2,\ \eta_j>0\)，则 \(\min_{j<N}R_j^2\le E_0/\sum_{j<N}\eta_j\)。若另有 \(\eta_jR_j^2\ge c E_j,\ 0<c\le1\)，则 \(E_j\le(1-c)^j E_0\)。这里 \(R_j\) 的身份须由具体算法给出，完整算子残差为 \(d(0,F(x))\)。若某一步用单个 \(v\in F(x)\)，只有 \(d(0,F(x))\le\|v\|\) 自动成立。留域、输入覆盖和分支选择仍须逐算法证明。

<a id="m2"></a>
### 有限势差的最优界及实际距离实现

先约去退化。只在 \(L=\operatorname{span}(\Omega-\Omega)\) 上比较二次型。对 \(d\in L\cap\ker V\)，在相对内点沿 \(\pm d\) 取短线，凹性给 \(Q_K(d)=0\)，故 \(Kd=0\)。于是 \(K|_L\) 唯一降到 \(VL\) 上的物理二次型。改用该切片正交坐标并平移基点，以下 \(t\in\mathbb R^r,\ r=\dim VL,\ G=I_r,\ M=I_r-K\)，\(x_t=(t,0)\)。原 \(f\) 与新 \(f\) 只差仿射函数。\(r=0\) 时 \(q\) 常数。

**定理。** 设 \(0<r<n\)，窗有界，有限节点 \(t_i\in\Omega\)。取每点一个最近锚，允许给出联合线性信息 \(Ag\le b\)，其中 \(g=(g_i)_i\)。例如不规定某行，或规定 \(\langle g_i,v_i\rangle\) 的上下界。对 \(\sum_i\lambda_i=0\)，在所有满足这些条件的闭集和所选锚上，
\[
\begin{aligned}
 \sup\sum_i\lambda_i q_i
 &=\sum_i\lambda_iQ_M(t_i)+\sup_{f_i,g_i}\sum_i\lambda_i f_i,\\
 f_j-f_i&\le (g_i-2Mt_i)^\top(t_j-t_i)\quad(\forall i,j),\qquad Ag\le b.
\end{aligned}\tag{2.5}
\]
两个可行性问题等价。右侧可行且有有限上界时，左侧由一个紧集达到。也可对同一点复制行，要求多个指定的活动锚。这种规定允许选锚，不强制全部活动锚满足同一限制。

**证明。** 必要性即 (2.1)。反过来，写 \(h_i=g_i-2Mt_i\)，设
\[
 F_0(t)=\min_i\{f_i+h_i^\top(t-t_i)\},\qquad Q(t)=C+Q_M(t)+F_0(t).
\]
(2.5) 给 \(F_0(t_i)=f_i\) 且第 \(i\) 支活动。对 \(\overline\Omega\) 上任意 \(t\) 和活动支 \(i\)，令 \(v=2Mt+h_i\)。对 \(u\in\overline\Omega\)，
\[
 Q(u)\le Q(t)+v^\top(u-t)+\|u-t\|^2.
\]
窗有界，取同一 \(C\) 使所有 \(Q(t)\ge\|v\|^2/4\)。将
\[
 (t-v/2,\ \sqrt{Q(t)-\|v\|^2/4},\ 0,\ldots,0)
 \tag{2.6}
\]
对所有这样的 \(t,i\) 收集成 \(S\)。每支的活动域闭且有界，故 \(S\) 紧。到 (2.6) 的平方距离正是上式右端，在 \(u=t\) 取等。故 \(q=Q\) 且所有指定斜率由真实最近锚给出。常数 \(C\) 在势差中抵消。有限线性规划的有限最优值可达，证毕。这个构造允许 \(K\succ I_r\)，没有全轴延拓要求。

**对偶及无斜率的充要条件。** 设 (2.5) 可行。其最优值也等于
\[
 \inf_{\pi,\mu\ge0}\left\{\sum_{ij}\pi_{ij}Q_M(d_{ij})+b^\top\mu:
 \sum_j(\pi_{ji}-\pi_{ij})=\lambda_i,\quad (D_i)_i=A^\top\mu\right\}. \tag{2.7}
\]
将 (2.1) 对应的线性约束与 \(Ag\le b\) 分别乘 \(\pi,\mu\)，消去 \(q,g\) 即给出对偶，由有限维线性规划强对偶取等。不可行的对偶记作 \(+\infty\)。因此 (2.4) 在这个几何信息模型上穷尽一切线性势差的有限上界，绝对高度约束或附加算子结构须另处理。

若不给斜率，令 \(\alpha_i=(-\lambda_i)_+,\ \beta_i=(\lambda_i)_+\)。有限上界存在当且仅当存在非负矩阵 \(\Gamma\)，行和 \(\alpha_i\)，列和 \(\beta_j\)，且
\[
 \sum_j\Gamma_{ij}t_j=\alpha_i t_i .
\]
此时最坏值恰为 \(\sum_i\lambda_iQ_M(t_i)\)。充分性按行用 Jensen，取 \(F_0=0\) 达到。若不存在这样的矩阵，有限 Farkas 分离给出 \(a_i,c_j,h_i\)，满足
\(a_i+c_j+h_i^\top(t_j-t_i)\ge0\) 及 \(\sum_i\alpha_i a_i+\sum_j\beta_j c_j<0\)（仅取正质量行列）。故凹多面函数 \(F_0(t)=\min_i[a_i+h_i^\top(t-t_i)]\) 在列节点至少为 \(-c_j\)，在行节点至多为 \(a_i\)，从而 \(\sum_i\lambda_i F_0(t_i)>0\)。任意正倍数均可由 (2.6) 实现，上界为无穷。相同重心本身不足以通过这个检验。

**全域的绝对高度。** 仍设 \(r<n\)，现改为 \(\Omega=\mathbb R^r\)。给定 \(q_i,g_i\) 的非空有限表存在真实闭集实现，当且仅当 (2.1) 对每对数据成立，且
\[
 M\succeq0,\qquad g_i\in\operatorname{ran}M,\qquad 4q_i\ge g_i^\top M^\dagger g_i.
\]
必要性由任一支撑二次函数全域非负得出。反向令 \(Q(u)=\min_i[q_i+g_i^\top(u-t_i)+Q_M(u-t_i)]\)。各支全域非负且 \(Q(t_i)=q_i\)。在任意活动点，其曲率为 \(I\) 的上支撑也全域非负，所以 (2.6) 的根号有意义，直接对全域收集并取闭包即可。局部窗不能直接采用这组全域高度条件。

## 3 曲率证书的维数障碍与方向信息

<a id="curvature-obstructions"></a>

<a id="m3"></a>
### 满维窗口的全部可行曲率及低维限制

**定理。** 在上面的物理坐标下设 \(r=n\)。令 \(U=\operatorname{int}\Omega\)，
\[
 W=\left(\operatorname{span}\{x-p:x\in U,\ p\in P_S(x)\}\right)^\perp .
\]
则全部可行矩阵恰为
\[
                  0\preceq K\preceq P_W. \tag{3.1}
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

**推论。** 满维窗上存在可行的 \(K\succ0\) 当且仅当 \(\Omega\subset S\)，此时 \(q\equiv0\)。若活动法向张成环境空间，则 \(K=0\)。因此平面弯曲曲线或三维曲面在满维窗上只要没有上述局部平移方向，就没有非零统一矩阵。特别地，球面上的任意满维开窗都只有 \(K=0\)。在圆柱面上可能保留轴向曲率。结论不要求唯一投影或光滑性。

对给定 \(K\) 以及 \(U\) 中有限样本，令 \(W_0=\operatorname{ran}K\)。满维数据 \(q_i,g_i\) 的精确可实现条件为 \(0\preceq K\preceq I,\ g_i\perp W_0,\ 4q_i=\|g_i\|^2\)，并且
\[
 q_j\le q_i+g_i^\top(t_j-t_i)+\|P_{W_0^\perp}(t_j-t_i)\|^2 .
\]
必要性来自 (3.1) 和 (2.1)，因为 \(P_{W_0}\preceq P_W\)。充分性取 \(S=\bigcup_i(t_i-g_i/2+W_0)\)，逐支展开即得。这里必须限定内点。例如 \(S=\{(-1,0),(1,0)\}\) 时，跨到分界线会增加活动锚。更直接地，令 \(S=(\mathbb R\times\{0\})\cup\{(0,2)\},\ \Omega=\mathbb R\times[0,1]\)，水平曲率 \(1\) 可用；将窗改为水平线上方、到抛物线 \(4y=x^2+4\) 下方的切半平面 \(4y\le 2a x-a^2+4\)，\(a\ne0\)。切点处额外的最近锚 \((0,2)\) 给出非零水平斜率，故边界锚不能全用内点正交条件。

**低维窗。** 在一般有效维数 \(r\) 下，\(m=\operatorname{rank}K\le\dim_H S\)。事实上两向相加 (2.1) 给
\[
 \langle p_t-p_u,x_t-x_u\rangle\ge Q_K(t-u).
\]
在内点通过 \(\operatorname{ran}K\) 作 \(m\) 维小球，任选投影的逆映射都是 Lipschitz 的，常数至多为最小正特征值的倒数。因此其像的 Hausdorff 维数至少 \(m\)（Lipschitz 映射对每个覆盖直径至多乘同一常数）。当 \(m=0\) 结论直接成立。若 \(P_S\) 在物理窗邻域 \(C^1\) 单值，则 \(K\) 可行等价于在所有相对内点 \(t\in\operatorname{ri}\Omega\) 满足 \(K\preceq V^\top DP_S(x_t)V\)，这里再取原坐标且只在 \(L\) 上比较。它由 \(\nabla d_S^2(x)=2(x-P_S(x))\) 和沿线二阶导数得出。对 \(C^2\) 流形，这个导数在管内含形算子的逆因子，不能把它一概换成切空间投影。若 \(S\) 有界，\(H\) 的活动仿射函数斜率一致有界，故 \(H\) 是 Lipschitz 的。任何包含无限射线的窗上，(2.1) 对应的 \(H\) 上支撑会沿 \(Q_K(d)>0\) 的射线二次下降，矛盾。全域时故 \(K=0\)。单点集在任意窗上 \(H\) 仿射，亦只有有效零曲率。

<a id="m4"></a>
### 任意方向与固定坐标的分界

对 \(0\ne v\in L\)，令 \(a(v)\) 是使每条窗内平行线上的 \(s\mapsto H(t+sv)+a(v)s^2\) 凹的最大系数。它由所有相应非退化三点的 Jensen 差商取下确界给出。由逐线检验，
\[
 K\text{ 可行}\quad\Longleftrightarrow\quad
 K\succeq0,\qquad Q_K(v)\le a(v)\quad(0\ne v\in L).
\]
因此允许任意方向最优标量查询的基线可以恢复整套矩阵证书。在 (2.4) 的每一条弦上，甚至还可以用该弦单独的最大系数代替 \(Q_K(d_{ij})\)，结果只会加强。一般 Jensen 式同样可在重心向顶点的各弦上用 (2.1)。矩阵从这些推演中不可能严格胜过所有方向的最强标量信息。若只知道坐标轴上的模数，不能把它们放到对角线上直接认作可行矩阵。下面给出在这一明确受限信息下的严格分离。

**可实现分离。** 两组弯曲目标的全部坐标轴剖面可以相同，而混合步一收一扩。第5节“维数和一维信息边界”给出 \(\mathbb R^5\) 中的显式球面截面构造；两组数据的 Gram 矩阵也相同。

## 4 二维切片与四类算法

<a id="plane-algorithms"></a>

<a id="pl1"></a>
### 一步与记忆项

取 \(\rho\ge0\)。设非空闭集 \(S\subseteq\operatorname{zer}F\)，\(D(x)=d_S^2(x)\)。记 \(p\in P_S(x)\)，\(g\in F(y)\)，\(w=x-y\)。每一步可以另选最近锚，但该步以下各式共用所选的同一个 \(p\)。在下述每一步中，须有**同一个** \(p\) 满足
\[
 \langle g,y-p\rangle\ge-\rho\|g\|^2.\tag{W}
\]
单锚条件只保证可取 \(S=\{x_*\}\)。若想用更大的零集，须另证 (W) 对某个当步最近锚成立，或对该集所有锚成立。一般的转接需付 \(\langle g,p-x_*\rangle\) 这项，直接由 \(y-p=(y-x_*)-(p-x_*)\) 看到。

取 \(V=[d,g],\ h=(b,-s)^\top,\ b\ge0,s>0,\ x^+=x+Vh\)。在包含 \(0,h\) 的凸窗上设
\[
 H(t)+t^\top Kt=D(x+Vt)-\|Vt\|^2+t^\top Kt
 \quad\text{凹},\qquad K\succeq0.
\]
则任何实值记忆项 \(B\) 都满足
\[
 \boxed{\ \Delta(D+B)\le bA-2s\langle w,g\rangle+2s\rho\|g\|^2
             +\|Vh\|^2-h^\top Kh+\Delta B.\ }\tag{4.1}
\]
这里 \(A=2\langle x-p,d\rangle\)。有两种可直接代入的读法。
\[
\begin{array}{ll}
 d=x-x^- & A\le D(x)-D(x^-)+\|d\|^2-K_{11}
          \quad(-e_1\text{ 也在窗内}),\\
 d=u-x   & A=\|u-p\|^2-D(x)-\|d\|^2 .
\end{array}\tag{4.2}
\]
证明只需用同一锚 \(p\) 在 \(x+\epsilon Vt\) 估距，利用凹函数的割线斜率随 \(\epsilon>0\) 非增，令 \(\epsilon\downarrow0\)，得到
\[
 D(x+Vt)\le D(x)+2\langle x-p,Vt\rangle+\|Vt\|^2-t^\top Kt.
\]
取 \(t=h,-e_1\) 并代入 (W) 即得。此证法允许多投影、秩亏、退化窗和零距离。只有窗内方向受控。下表中每行只切换 \((d,w,b,s,B)\) 和相应的记忆差估计。显式两行假设全域单值、原算子为 \(L\)-Lipschitz，预先把算子换为 \(F/L\)，其 Lipschitz 常数至多 1，(W) 的 \(\rho\) 同步乘 \(L>0\)。

| 更新 | \(d\) | \(w\) | \(b,s\) | \(B\) |
|---|---|---|---|---|
| EG+ | \(F(x)\) | \(a d\) | \(0,s\) | \(0\) |
| OGDA+ | 上次 \(g\) | \(a d\) | \(0,s\) | \(a\|g-d\|^2\) |
| 惯性 PPA | \(x-x^-\) | \(\lambda g-\beta d\) | \(\beta,\lambda\) | \(-\beta D(x^-)+c\|d\|^2\) |
| Halpern 锚定松弛 PPA | \(u-x\) | \(\lambda g\) | \(b,(1-b)\alpha\lambda\) | \(0\) |

假设每个被调用的图点存在，局部版本逐个前缀要求上述条件。若在某个状态域上每个状态都有合法输出，且每个允许输出均保持状态域，则可对全部初值及全部允许轨道归纳使用。设 \(E=D+B\ge0\)，(4.1) 的右端不超过 \(-\gamma\|g\|^2\)，\(\gamma>0\)，则
\[
 \min_{0\le j<N}r_F(y_j)^2\le \frac1N\sum_{j<N}\|g_j\|^2\le\frac{E_0}{N\gamma},
 \qquad r_F(y)=\inf_{v\in F(y)}\|v\|.
\]
显式归一化的结论还原到原算子时，残差平方乘 \(L^2\)。沿无限轨道 \(g_j\to0\)，若全图闭则 \(y_j\) 的聚点为零点。仅有均值估计不能换成同速率末点估计。

#### 显式两行

**EG+。** 取 \(0<a\le1\)。由 \(\|g-d\|\le a\|d\|\) 和 \(\|g\|\le(1+a)\|d\|\) 得
\(2\langle d,g\rangle\ge\|g\|^2+(1-a^2)\|d\|^2\ge 2\|g\|^2/(1+a)\)。
故 (4.1) 给出下降量至少
\[
 s[2a/(1+a)-2\rho-s]\|g\|^2+s^2 K_{22}.\tag{4.3}
\]
取 \(K=0,\ s=a\bar\alpha\)。用较弱的 \(2a/(1+a)\ge a\) 即得
\(a^2\bar\alpha(1-2\rho/a-\bar\alpha)\)。这对应 [Pethick 等，ICLR 2022，Corollary 3.2，式 (3.3)](https://openreview.net/pdf/2b1d67d765bf24cb72760db6f0bcaff4cefc8032.pdf) 的无约束 \(A=0\) 特例，原文 \(\gamma=a/L,\ \delta=\rho_{\rm paper}=-\rho/L\)，其残差为 \(\gamma\|F_{\rm orig}(y)\|\)。正系数允许 \(\rho<1/2\)。本小节只比较无约束定步长情形，约束及自适应步见第6.5节。

**OGDA+。** 写 \(h_0=g-d\)（这里 \(h_0\) 是向量），则 \(y^+-y=-s g-a h_0\)。在 (4.1) 代入
\(\Delta B\le a\|s g+a h_0\|^2-a\|h_0\|^2\)，配方得下降量至少
\[
 s\left[2(a-\rho)-s\frac{1+a}{1-a}\right]\|g\|^2
 +a(1-a^2)\left\|h_0-\frac{s}{1-a}g\right\|^2+s^2K_{22},\qquad 0<a<1.\tag{4.4}
\]
消去 \(x\) 得 \(y^+=y-(a+s)g+a d\)。取 \(d_0=F(y_0), x_0=y_0+a d_0\)，\(s=a\gamma\)，\(0<\gamma<1\)，\(2\rho<a\le(1-\gamma)/(1+\gamma)\)，(4.4) 第一项系数至少 \(s(a-2\rho)\)。故 \(K=0\) 恢复 [Böhm，TMLR 2023，Assumption 1、Algorithm 1、Theorem 3.1](https://openreview.net/pdf?id=Gp0pHyUyrb) 的初值和常数，原文步长为 \(a/L\)，原文 \(\rho_{\rm paper}=2\rho/L\)。此处及 (4.3) 单锚取 \(S=\{x_*\}\)。

同一行还允许零记忆初值 \(d_0=0\) 与更强的负项势。置 \(U=a-\rho>0,J=1-a^2,s=UJ/(J+2Ua),m=sa/J\)，改用
\[
 E=(1-m)D(x)+m\|g-d\|^2-sa\|d\|^2 .
\]
把 (4.1) 的距离项乘 \(1-m\)，记忆差用上式中的 Lipschitz 界。利用 \(mJ=sa,\ s=(1-2m)U\) 得
\(\Delta E\le -sU\|g\|^2-(1-m)s^2 K_{22}\)。
写 \(v=y-p\)，则 \(\|v\|\ge\|g\|\)，用 (W) 配方可得
\[
 E\ge \|a d+(1-m)v-(m/a)g\|^2+(mU/a)\|g\|^2.
\]
因此得到覆盖 \(\rho<1\) 全区间的零记忆 OGDA+ 残差估计，常数为 \((J+2Ua)/(JU^2)\)，且 \(E_0\le D(x_0)\)。此处 \(g^+\) 只用于分析，末尾可由全域函数定义。两条显式行中 \(h\) 只有第二个分量，当前距离势直接读到的曲率也只有 \(K_{22}\)。

#### Halpern 锚定松弛 PPA

令 \(\lambda,\alpha>0,\ x_0=u,\ y\in(I+\lambda F)^{-1}(x),\ g=(x-y)/\lambda\)，\(x^+=bu+(1-b)(x-\alpha\lambda g)\)，\(0\le b<1\)。
由 (4.1) 和 (4.2) 第二行，
\[
 D(x^+)\le(1-b)D(x)+b\|u-p\|^2-b(1-b)\|d+\alpha\lambda g\|^2
 -(1-b)C\|g\|^2-h^\top Kh,\quad
 C=\alpha\lambda[2(\lambda-\rho)-\alpha\lambda].\tag{4.5}
\]
若 \(C>0,\ \|u-p_j\|\le R,\ b_j=1/(j+2)\)，则乘 \(j+2\) 累加给
\[
 C\sum_{j<N}(j+1)\|g_j\|^2+\sum_{j<N}(j+2)h_j^\top K_jh_j
 \le (N+1)R^2.
\]
特别地最佳平方残差至多 \(2R^2/(NC)\)。单锚 \(K=0\) 可取 \(R=\|u-x_*\|\)。此界允许 \(\rho<\lambda\)，标准未松弛 \(\alpha=1\) 要求 \(\rho<\lambda/2\)。

**加强前提的边界。** [Alacaoglu、Kim、Wright，arXiv:2402.05071v3，式 (1.3)–(1.4)、§2、§3](https://arxiv.org/pdf/2402.05071v3) 的 Halpern 加速依赖两两条件，弱 Minty 部分使用 Krasnoselskii–Mann 平均迭代（KM）。对精确根，若所有调用对满足
\(\langle g-g',y-y'\rangle\ge-\rho\|g-g'\|^2\)，则 \(r_j=\alpha\lambda g_j\) 有
\(2\langle r_j-r_i,x_j-x_i\rangle\ge\|r_j-r_i\|^2\) 当 \(0<\alpha\lambda\le2(\lambda-\rho)\)。
置 \(P_j=j(j+1)\|r_j\|^2+2(j+1)\langle r_j,x_j-u\rangle\)。由锚定更新
\[
 P_{j+1}-P_j=(j+1)(j+2)\big[\|r_{j+1}-r_j\|^2-2\langle r_{j+1}-r_j,x_{j+1}-x_j\rangle\big]\le0 .
\]
结合 \(P_0=0\) 与固定零锚 (W)，得 \(\|g_j\|\le2R/[\alpha\lambda(j+1)]\)。这是另加相邻两点信息的推论，不从单锚 (W) 或 (4.5) 得出，也不包含近似根的调用复杂度。

<a id="pl2"></a>
### 惯性 PPA 的矩阵亏损门槛

设 \(0\le\beta<1,\ \lambda>0\)，\(d=x-x^-\)，
\[
 x^+=y\in(I+\lambda F)^{-1}(x+\beta d),\qquad
 G=\lambda g=x+\beta d-y,\quad d^+=\beta d-G .
\]
本节把第二列换成 \(G\)，故 \(V=[d,G]\)，\(h=(\beta,-1)^\top\)，\(K\) 按同一列缩放作合同变换。在 \(\operatorname{conv}\{0,-e_1,h\}\) 取曲率证书，(W) 仍以 \(x\) 的最近锚检验。定义
\[
 a=1-2\rho/\lambda,\quad c_0=\beta/(1-\beta),\quad
 E=D(x)-\beta D(x^-)+c\|d\|^2,\qquad c\ge c_0.
\]
由 \(d_S(x^-)\le d_S(x)+\|d\|\) 得
\[
 E\ge(1-\beta)(d_S(x)-c_0\|d\|)^2+(c-c_0)\|d\|^2\ge0.
\]
在 (4.1) 代入表中第三行，(4.2) 第一行消去 \(D(x^-)\)，\(2\beta\langle d,G\rangle\) 抵消，得
\[
 \boxed{\Delta E\le
 \beta(1+\beta)\|d\|^2-a\|G\|^2+c(\|d^+\|^2-\|d\|^2)
 -\beta K_{11}-h^\top Kh .}\tag{4.6}
\]
取 \(c=c_0\)，记 \(H_c=-\langle d,G\rangle,\ W=\beta e_1 e_1^\top+hh^\top\)。若
\[
 (c_0-a)\|G\|^2+2c_0\beta H_c-\operatorname{tr}(WK)
 \le-\eta\|G\|^2\qquad (\eta>0)\tag{4.7}
\]
在全部允许边上成立，则 \(\sum_{j<N}\|G_j\|^2\le E_0/\eta\)。这给出最佳真平方残差上界 \(E_0/(\lambda^2\eta N)\)。\(G=0\) 时仍直接用 (4.7)，无需方向比。\(\beta>0\) 时 \(W\succ0\)，收益为 \(\beta(1+\beta)K_{11}+K_{22}-2\beta K_{12}\)。

**零曲率基线。** 记 \(A=\beta(1+\beta),\ c_*=A/(1-\beta)\)。在 (4.6) 用 \(c=c_*\) 并令 \(K=0\)，得到
\[
 \Delta E\le -\left(a-\frac{A}{(1-\beta)^2}\right)\|G\|^2
             -A\beta\left\|d+\frac{G}{1-\beta}\right\|^2.
\]
对无附加约束的 \((d,G)\)，取 \(d=-G/(1-\beta)\) 即见此证书的门槛在全部常数 \(c\) 中已达最优。\(\rho=0\) 时为 \(\beta<1/3\)。
[Maulén、Fierro、Peypouquet，arXiv:2210.03791v4，Hypotheses A、B、Theorem 4 和原文式 (29)](https://arxiv.org/pdf/2210.03791v4) 的常参数条件中，原文式 (18) 是严格门，式 (29) 允许非严格侧；此处只比较严格侧。该映射仅用于 \(a>A/(1-\beta)^2\) 的严格侧。确切映射为原文惯性 \(\beta\)、松弛 \(\theta=1/(1+a)\)、映射 \(T=I+(J_{\lambda F}-I)/\theta\)。对全域单值 \(J\)，若 (W) 对所有零锚成立，则对每个 \(p\in\operatorname{Fix}T\)，展开
\(\|Tz-p\|^2=\|z-p-(1+a)G\|^2\le\|z-p\|^2\)，故 \(T\) 准非扩张，\((1-\theta)/\theta=a\)。原文假设全固定点准非扩张。这里的计算只用当步锚，没有导入其额外收敛结论。

**同方向的一维限制。** 每个共同 \(K\) 都能在方向 \(-e_1,h\) 分别给出一维下界 \(K_{11},h^\top Kh\)。允许在两条实际弦上**分别**求最强一维常数时，后者逐项支配 (4.6)。因此，下节所证是统一二次型相对零曲率、只读两列以及任意单个共同秩一证书的增量。不能据此宣称比任意多次一维查询更强，或把换基后可对角化本身算作数学差异。

<a id="pl3"></a>
### 球面上的严格分离与切法耦合

取 \(\mathbb R^3=\mathbb C\times\mathbb R\)，北极 \(o=(0,1)\)，单位球面 \(S\)。以下有限小数均为精确有理数。定
\[
 \beta=.45,\quad \lambda=1,\quad e=.01,\quad q=.99999,\quad
 r=.6+.8i,\quad R=qr,\quad s=\frac{\beta R}{(1+\beta)R-\beta},
 \qquad m(z)=\frac{(1-z)(z-\beta)}{z^2}.
\]
定义实线性同构和矩阵
\[
 T(z,n)=(z+.09i n,\ n+.0001\operatorname{Re}z),\qquad
 M=T\operatorname{diag}(m(R),m(q))T^{-1}.
\]
第一块为复乘法。令 \(\Pi_b\) 为投影到以零为心的半径 \(b\) 闭球（实坐标即截断）。对全空间的 \(x=o+(Z,N)\)，定义
\[
 F(x)=M\left(\Pi_{.12d_S(x)} Z,\ \Pi_{1.5d_S(x)} N\right).\tag{4.8}
\]
因 \(M\) 可逆，且两个半径同时为零恰在球面上，完整零集为 \(S\)。\(T^{-1}(Z,N)=(Z-.09i n,n)\)，\(n=N-.0001\operatorname{Re}Z\)。代入 \(|m(R)|<.729,\ 0<m(q)<.000006\) 得
\(\|M(Z,0)\|\le.73|Z|,\ \|M(0,N)\|\le.066|N|\)。
固定半径的球投影非扩张，固定向量时投影对半径 1-Lipschitz，故 (4.8) 的 Lipschitz 常数至多 \(.73(1+.12)+.066(1+1.5)=.9826<1\)。任意输入 \(w\) 下，\(y=w-F(y)\) 有唯一根。无截断区上的物理法向对角元
\[
 M_{33}=m(q)+.09\cdot.0001\operatorname{Im}m(R)<-10^{-6}.
\]
若只保留这一法向分量，特征多项式 \((1+M_{33})z^2-(1+\beta)z+\beta\) 在 1 处为负，故有根大于 1。全耦合线性递推的根却是 \(R,s,\bar R,\bar s,q,\beta q/((1+\beta)q-\beta)\)，最大模为 \(q<1\)。此比较说明切法耦合改变物理法向预测。后文的两组证书都在原欧氏度量、原算法和同一 \(F\) 上计算。

**全局两点条件失效。** 取 \(v=T(0,1)=(.09i,1)\)，固定零点 \(p=v/\|v\|\)，令 \(y_\epsilon=o+\epsilon v\)，\(\epsilon>0\)。因 \(d_S(y_\epsilon)\ge\epsilon\)，(4.8) 的两次截断均不激活，故 \(F(y_\epsilon)=\epsilon m(q)v\)。于是
\[
 \frac{\langle F(y_\epsilon)-F(p),y_\epsilon-p\rangle}
 {\|F(y_\epsilon)-F(p)\|^2}
 =\frac{1-\|v\|+\epsilon\|v\|^2}{\epsilon m(q)\|v\|^2}
 \longrightarrow-\infty\qquad(\epsilon\downarrow0).
\]
这排除了任意有限常数的全局两点共单调下界，也排除了对所有球面零锚统一成立的全图 (W)。下文只在实际输入的最近锚上验证 (W)。

#### 初值族、全时留域和图点

置 \(r_0=1.001r\)，
\[
 d_*=(\beta-r_0)^{-1},\quad
 A=\frac{(\beta-s)d_*-1}{R-s},\quad B=d_*-A,\qquad
 Z_j=e\left(\frac{A R^{j+1}}{R-1}+\frac{B s^{j+1}}{s-1}\right).
\]
对全部 \(0<t\le10^{-6}\)，以
\[
 x_j=o+tT(Z_j,q^j),\qquad j=-1,0,1,\ldots\tag{4.9}
\]
中 \(j=-1,0\) 两点初始化。下列数值界通过有理复数乘除、模平方比较直接验证，可用文末脚本复算。
\[
 |s|<.37,\quad |\beta-s|<.15,\quad
 1.228<|A|<1.229,\quad |B|<.0014,\quad
 .9998<|(\beta-R)A|<1.
\]
对 \(j\ge-1\)，由几何级数项得 \(|Z_j|/q^j<.015\)。于是 \((x_j-o)/(t q^j)=(z,n)\) 满足 \(|z|<.105,\ |n-1|<.0000015\)。有 \(d_S(x_j)\ge t q^j n\)，两截断均不激活。定义式给
\((1+m(R))z^2-(1+\beta)z+\beta=0\) 的两根为 \(R,s\)，实块同理。故 (4.9) 满足
\((I+M)(x_{j+1}-o)=(1+\beta)(x_j-o)-\beta(x_{j-1}-o)\)。
这正是原生惯性 PPA。全域唯一性保证 (4.9) 覆盖每个所列初值的全部后继。此例只在以下构造及本小节末“六维开初态集”所产生的状态族主张 (W) 和曲率界。

#### 统一窗口与亏损

以下对每个 \(j\ge0\) 用共同长度 \(l=e t q^j\) 归一化，暂记 \(d=(x_j-x_{j-1})/l,\ G=F(x_{j+1})/l\)。记 \(p_j=x_j/\|x_j\|\)，
\[
 P=\|d\|^2,\quad Q=\|G\|^2,\quad H_c=-\langle d,G\rangle,\qquad
 \Gamma=\langle G,(x_j-p_j)/l\rangle.
\]
有
\[
 1.50\le P\le1.52,\quad .998\le Q\le1.002,\quad
 .223\le H_c\le.230,\quad .044\le\Gamma\le.066.\tag{4.10}
\]
为核对这些全时界，直接差分 (4.9) 得
\[
 d=T\left(A r^j+B(s/q)^j,\ (1-q^{-1})/e\right),\quad
 G=T\left((\beta-R)A r^j+(\beta-s)B(s/q)^j,\ (1-q)(1-\beta/q)/e\right).
\]
两切分量相对 \(Ar^j,(\beta-R)Ar^j\) 的误差模分别小于 \(.0015,.00027\)。法分量满足 \(|d_3|<.0012,\ .000449<G_3<.000651\)。故
\(\big|H_c-(\operatorname{Re}R-\beta)|A|^2\big|<.0021\)，得到前三界。为得末界，写 \(x_j=o+\delta(z,n),\ \delta=tq^j\)。有
\[
 0\le \frac{d_S(x_j)}{\delta}-n
 =\frac{\delta |z|^2}{\|x_j\|+1+\delta n}<10^{-8},\qquad
 \|p_j-o\|\le 2\delta|z| .
\]
故 \(\|(x_j-p_j)/l-o/e\|<.0002\)，得末界。

以原物理列 \(V=l[d,G]\) 和整个三角窗 \(\operatorname{conv}\{0,-e_1,h\}\) 取
\[
 K=.999 V^\top V.
\]
由 (4.10) 归一化 Gram 的最小特征值至少 \(.998-.230=.768\)。每个非零 \(v\in\operatorname{range}V\) 有
\(|v_3|\le\sqrt{(.0012^2+.000651^2)/.768}\|v\|<.002\|v\|\)。
物理三角形为 \(x_{j-1},x_j,x_{j+1}\) 的凸包，整个位于 \(B(o,.000002)\)。对其中每个 \(z\)，令 \(p=z/\|z\|\)，则 \(\|p-o\|<.0000041\)，
\[
 v^\top DP_S(z)v=(\|v\|^2-\langle p,v\rangle^2)/\|z\|
 \ge.999\|v\|^2.
\]
由 \(\nabla^2(D/2)=I-DP_S\) 得整窗证书，且 \(K\succ0,\ K_{12}<0\)。

(W) 用 \(y=x_{j+1}\) 的实际最锐有符号读数为
\[
 a_{\rm act}=1+2\langle G,(y-p_j)/l\rangle/Q
 =-1+2(\Gamma-\beta H_c)/Q\in[-1.12,-1.06].
\]
因此可统一取 \(a=-1.12\)，即 \(\rho=1.06>\lambda\)。将 (4.7) 左端除以 \(l^2 Q\)，由 (4.10) 得
\[
 c_0-a-.999-.999\beta(1+\beta)P/Q-2\beta(.999-c_0)H_c/Q<-.07 .
\]
全族遂有 \(\sum_{j<N}\|F(x_{j+1})\|^2\le E_0/.07\)。特别地，对每个统一 \(1.06\le\rho<1.095\)，(W)与(4.7)同时成立且后者仍有严格余量。这里 \(\rho\) 是容许亏损上界，改变上界没有改变算法或实际轨道。轨道的显式表达还给出 \(x_j\to o\)，该专例的几何率来自 (4.9)，一般定理没有给任意算子相同的速率。

#### 同一实际 Gram 上的分离

在每个所列初值的首步，\(d\) 的复主坐标恰为 \(d_*\)，\(d^+\) 的复主坐标恰为 \(r_0d_*\)。二者的切向修正模均小于 \(.0001\)，法分量模均小于 \(.0012\)。因 \(.001|d_*|>.0012\)，故 \(\|d^+\|>\|d\|\)。下述比较都保留真实 \(P,Q,H_c\) 和最锐 \(a_{\rm act}\)，且允许任意 \(c\ge0\)。

1. 起点 \(x_j\) 处 \(DP_S(x_j)\preceq I\)。因此两个物理列分别作一维探测，包含起点的非退化方向窗上的最优二次常数至多为 \(P,Q\)（已除去 \(l^2\)）。把它们**乐观地**同时计入且省掉交叉，最多扣 \(\beta(1+\beta)P+Q\)，(4.6) 右端仍至少 \((-a_{\rm act}-1)Q\ge.06Q\)。这也排除任一同列对角半正定（PSD）证书以及 \(K=0\)。
2. 任一共同整窗证书 \(K'\) 都满足 \(K'/l^2\preceq C=[d,G]^\top[d,G]\)，因为可从三角形内部把 Hessian 界取极限至起点。若 \(\operatorname{rank}K'\le1\)，可扣至多 \(\lambda_{\max}(W^{1/2}CW^{1/2})\)。与 \(\operatorname{tr}(WC)\) 相比至少损失
\[
 \lambda_{\min}(W^{1/2}CW^{1/2})
 \ge\frac{\beta(PQ-H_c^2)}{\beta P+\|d^+\|^2}>.28 .
\]
即便扣足 \(\operatorname{tr}(WC)\)，首步右端仍至少为 \(.06Q-2\beta H_c>-.15\)。故每个共同秩一证书的右端均为正。秩与这项迹差在可逆换基后不变，单纯改变两列的坐标不能消除这一分离。

上述失败指 (4.6) 的逐步证书。允许分别估计 \(-e_1,h\) 两条弦时，式 (4.6) 后说明的一维支配仍然存在。有限初始过渡、其他势、重新设计物理度量或直接解特征方程均不在此排除范围内。

#### 六维开初态集

上述分离可同时保持在一整个开集上。记 \(q_2=\beta q/((1+\beta)q-\beta)\)。令 \(A',B'\) 为任意两个复数，\(\mu\) 为实数，满足
\[
 |A'-A|<10^{-8},\qquad |B'-B|<10^{-8},\qquad |\mu|<10^{-10}.
\]
在 (4.9) 把 \(Z_j\) 中的 \(A,B\) 换为 \(A',B'\)，把法向模态 \(q^j\) 换为 \(q^j+\mu q_2^j\)，仍用 \(l=e t q^j\) 归一。前述 \(|A|,|B|,|(\beta-R)A|\) 开区间界对新系数仍成立。由于 \(.44<q_2<.46<q\)，对 \(j\ge-1\) 有 \(|\mu|(q_2/q)^j<3\cdot10^{-10}\)。故上文 \(|n-1|\) 界放宽成 \(.0000016\) 即可，截断仍不激活，投影误差仍小于 \(.0002\)。新序列也是同一递推的解。

差分公式中，\(T\) 之前的实坐标分别多出
\[
 \frac{\mu}{e}(q_2/q)^j(1-1/q_2),\qquad
 \frac{\mu}{e}(q_2/q)^j(1-q_2)(1-\beta/q_2).
\]
对 \(j\ge0\) 绝对值均小于 \(2\cdot10^{-8}\)，故 (4.10) 和整窗界原样保留。首步 \(T\) 之前两复坐标相对 \(d_*,r_0d_*\) 的误差小于 \(2\cdot10^{-8}\)，仍有 \(\|d^+\|>\|d\|\)。因而同一亏损余量和两种失败结论适用于全部这些初态。取 \(0<t<10^{-6}\)，六个实系数 \((tA',tB',t,t\mu)\) 遍历开集。由 \(R\ne s,\ q\ne q_2\)，这些系数到 \((x_{-1},x_0)\) 的仿射变换可逆，故初态集在 \(\mathbb R^6\) 中开。没有假设球面每处或每个初态都满足 (W)。

验算脚本见 [check_plane.py](../../code/multidimensional_mdph/plane/check_plane.py)，在仓库根目录执行
`python3 research/code/multidimensional_mdph/plane/check_plane.py`。仅使用 Python 标准库和有理运算，无随机样本。

## 5 三维切片与非凸三算子模型

<a id="three-operator-profile"></a>

对下述同一原问题与两次精确近端，三个松弛量独立变化时，全环局部一致单步降距的锐立方半径是 \(0.3069417\ldots\)。相关变化可让每个分量偏离 \(1\) 达 \(0.65\)。两个同边际、同均值、满协方差的选参律，一个使充分薄环内出发的每条路径收敛，另一个使指定解附近的每条非驻定路径离开小管。三列是实际分块松弛自由度。等参时就是原 Davis–Yin（DY）迭代，单个等参更新只需一条方向。

### 原问题及完整近端

在 \(\mathbb R^6=\mathbb R^3\oplus\mathbb R^3\) 上，以下 \(2\times2\) 数表均张量乘 \(I_3\)。令
\[
 A=\begin{pmatrix}2&0\\0&1/2\end{pmatrix},\quad
 B=\begin{pmatrix}2&624/313\\624/313&1/2\end{pmatrix},\quad
 U=\begin{pmatrix}2&312/313\\0&25/313\end{pmatrix},\quad C=A+B=U^\top U.
\]
置 \(b=104/25,\ \kappa=9(1+b^2)/8\)。目标是带两个二次项的单次总能量拟合
\[
 f(x)=x^\top Ax/2,\quad g(x)=x^\top Bx/2,\quad
 h(x)=\varphi(\|Ux\|^2),\qquad
 \varphi(t)=\tfrac{\kappa}4(t-1-1/\kappa)^2\quad(0\le t\le2).
\]
在 \(t\ge2\) 按 \(2\) 处切线延拓，使 \(\nabla h\) 全域 Lipschitz（球内外分段 Hessian 有界，梯度跨界连续）。\(\Phi=f+g+h\) 在 \(\|Ux\|^2\le2\) 等于 \(\kappa(\|Ux\|^2-1)^2/4\) 加常数，在外沿能量严格线性增长。极小集 \(S_x=\{x:\|Ux\|=1\}\)，完整驻点集另含 \(0\)。\(A,B\) 不交换，\(B\) 有负特征值，而 \(I+B\succ0\)，因 \(9/2-(624/313)^2>0\)。两次近端的目标对每个输入强凸，故下式给出全部全局极小解，步长固定为 \(1\)。

令
\[
 H_0=\tfrac13\begin{pmatrix}2&-1&2\\2&2&-1\\-1&2&2\end{pmatrix},
 \quad R=\operatorname{diag}(H_0,I_3),\quad Q=RU(I+B)^{-1},
 \quad D=\operatorname{diag}(\lambda_1,\lambda_2,\lambda_3),\quad \Lambda=\operatorname{diag}(D,D).
\]
\(H_0\) 正交，\(\operatorname{sym}H_0\succeq I/2\)，下文 \(\operatorname{sym}M=(M+M^\top)/2\)。对任意输入 \(z\) 及 \(\lambda\in(0,2)^3\)，执行
\[
 x=(I+B)^{-1}z,\quad y=(I+A)^{-1}(2x-z-\nabla h(x)),\quad
 z^+=z+Q^{-1}\Lambda Q(y-x). \tag{5.1}
\]
仅最后一步使用三块松弛。两次近端始终在原欧氏度量计算。分析状态 \(w=Qz=RUx\) 用欧氏距离，对应 \(z\) 上固定度量 \(Q^\top Q\)。因 \((I+A)(x-y)=\nabla\Phi(x)\)，所有正松弛的固定集在 \(w\) 坐标恰为 \(S\cup\{0\}\)，\(S=\mathbb S^5\)。环内取 \(r=\|w\|>1/2,\ s=w/r,\ e=r-1,\ \rho=r(r+1)/2\)。到完整固定集的距离和到 \(S\) 的距离都为 \(|e|\)。

记 \(J_0=\left(\begin{smallmatrix}0&-I\\ I&0\end{smallmatrix}\right),\ J=RJ_0R^\top,\ t=(I+bJ)s\)。在 \(r^2<2\) 内
\[
 Q(x-y)=e\rho\,t,\qquad w^+=w-e\rho\Lambda t. \tag{5.2}
\]
事实上，\(U^{-\top}(I+A)(I+B)U^{-1}=(9/4)(I-bJ_0)\)，取逆并用 \(J_0^2=-I\) 即得。真实原变量残差是
\[
 r_{\nabla\Phi}(x)=2\kappa |e|\rho\|U^\top R^\top s\|,
\]
在环内与 \(|e|\) 同阶。算法步只用于控制位移。

### 三方向窗口及锐参数门

**命题。** 对任意非空紧集 \(L\subset(0,2)^3\)，存在 \(\epsilon>0,\ q<1\) 使每个 \(|e|\le\epsilon\) 的输入和每个 \(\lambda\in L\) 都满足 \(d_S(w^+)\le q|e|\)，当且仅当
\[
 q_*:=\max_{\lambda\in L}\|I-\operatorname{sym}[\Lambda(I+bJ)]\|_2<1. \tag{5.3}
\]
即对所有这些参数有 \(0\prec\operatorname{sym}[\Lambda(I+bJ)]\prec2I\)。任取 \(q_*<q<1\) 均可缩管实现，且任意历史依赖的切换都收敛到一个解。

**证明。** 令 \(P_i\) 投影到第 \(i,i+3\) 两个坐标，\(V_i=-e\rho P_i t,\ a_i=s^\top P_i t\)，\(V=[V_1,V_2,V_3]\)。沿整个立方窗 \(\Omega=[0,2]^3\)（故亦沿其中每个四面体），当 \(h_0=|e|\le10^{-3}\) 时可用
\[
 K=V^\top(I-ss^\top-34h_0 I)V. \tag{5.4}
\]
先证半正定。\(J_0t\perp\operatorname{ran}V\)，且 \(\langle J_0s,Js\rangle\ge1/2\)。因此 \(s\) 到列空间的距离至少为 \(b/(2\sqrt{1+b^2})\)。对每个列空间中的 \(v\)，
\[
 \|(I-ss^\top)v\|^2\ge\frac{b^2}{4(1+b^2)}\|v\|^2>\tfrac15\|v\|^2
\]
（末个严格号限 \(v\ne0\)）。故 \(K\succeq0\)，列满秩时正定，丢列或 \(e=0\) 时照用原式。

再证统一凹性。任取 \(u=w+V\tau,\ \tau\in\Omega\)，有 \(\|u-s\|\le h_0+2h_0\rho\sqrt{1+b^2}\le11h_0\)。令 \(\hat u=u/\|u\|\)，则
\[
 -\tfrac12\nabla_\tau^2 H_{w,V}(\tau)
 =V^\top\frac{I-\hat u\hat u^\top}{\|u\|}V\succeq K.
\]
这里两单位向量投影之差的范数至多为向量差范数，\(\|\hat u-s\|\le22h_0\)，且 \(|1/\|u\|-1|<12h_0\)（正 \(h_0\)）。零步直接成立。由 \(H+\tau^\top K\tau\) 在 \(0\) 处的支撑上界，
\[
 d_S(w^+)^2\le e^2\left[(1-\rho a^\top\lambda)^2+
 34h_0\rho^2\|\Lambda t\|^2\right]. \tag{5.5}
\]
这里用到 \(V^\top V-K=V^\top ss^\top V+34h_0V^\top V\)。右端括号在管缩小时一致趋于 \((1-a^\top\lambda)^2\)。反向由 (5.2) 对 \(e\) 在 \(0\) 处求导，\((\|w^+\|-1)/e\to1-a^\top\lambda\)，对单位 \(s\) 取绝对值上确界正是 (5.3) 中的矩阵范数。因此判据对指定距离的一致单步界精确。

先取使 (5.5) 括号至多为 \(q^2\) 的管。每一有限前缀从该管开始都满足 \(|e_n|\le q^n|e_0|\)，故下一步可继续用同一证书。由 \(\|w^+-w\|\le10|e|\) 得有限长度及 \(w_n\to w_*\in S\)。由 \(z=Q^{-1}w,\ x=U^{-1}R^\top w,\ y=x-e\rho Q^{-1}t\)，两原变量收敛到同一极小点，真实残差几何衰减。证毕。

**锐立方。** 令 \(|\lambda_i-1|\le\delta<1\)。由矩阵范数凸性只须查八顶点。写 \(\Lambda=I+\delta E\)，\(E\) 为重复两次的对角符号矩阵，\(N=(EJ-JE)/2\)。因 \(EN+NE=0\)，
\[
 \|E+bN\|^2=1+b^2\|N\|^2.
\]
同号时 \(N=0\)。异号时单独一块对其余两块，\(\|N\|\) 等于 \(J\) 跨块子矩阵的范数。单独一块的对角子矩阵为 \(2J_2/3\)，其中 \(J_2\) 是平面正向四分之一转，故由正交性 \(\|N\|=\sqrt5/3\)。因此
\[
 q_*=\delta\sqrt{1+5b^2/9},\qquad
 \delta_{\rm crit}=(1+5b^2/9)^{-1/2}=0.3069417126\ldots. \tag{5.6}
\]
阈值处没有严格一致线性单步界，未据此断言轨道发散。共标量 \(\lambda_i=\ell\) 时 \(q_*=|1-\ell|\)。特别地 \(\ell=1\) 下 (5.2) 还给出精确二次项
\[
 e^+=e^2\frac{(1-\rho)^2+b^2\rho^2-3-e}{r^++1}.
\]
这一步二次阶用到了径向等式，单用 (5.5) 只能保证 \(O(|e|^{3/2})\)。

### 交叉项的可检验差别

取 \(s_0=(1,0,0,0,-1,1)^\top/\sqrt3\)，有
\[
 a=(-237,179,283)^\top/225,\qquad {\bf1}^\top a=1,\qquad \|a\|^2=168299/50625>3.
\]
三个 \(P_it\) 均非零。在这个满秩窗，即使逐轴取最有利的二阶上限，任何对角 \(K_d\) 也必须满足
\[
 (K_d)_{ii}\le e^2\rho^2(\|P_i t\|^2-a_i^2)/r
\]
（取轴向右二阶导）。在 (5.5) 所用的同一支撑估计中以 \(K_d\) 代入、令 \(\lambda={\bf1}\)，则右端除以 \(e^2\) 的下极限至少为 \(\|a\|^2-1>1\)，失去降距保证。完整矩阵则给趋零的系数。这里证书 \(K\) 的交叉项改善的是同一算法的支撑估计；算法中的 \(bJ\) 耦合则影响式 (5.6) 的法向谱及参数半径。后者在 \(b=0\) 时退为半径 \(1\)，不能把两种交叉作用混同。

对标量 \(\ell\)，欧氏 \(K=0\) 最近锚上界的极限平方系数为 \((1-\ell)^2+b^2\ell^2\)，只在 \(0<\ell<2/(1+b^2)\) 严格小于 \(1\)。即使另选任意固定正定度量 \(M\)，全环也无法改善这条门。取 \(s\) 为 \(M\) 的最小特征值单位向量，则 \(w=(1+e)s\) 的最近锚恰为 \(s\)（欧氏距离下界取等），且 \(s^\top MJs=0\)，\((Js)^\top MJs\ge s^\top Ms\)。故同锚上界的极限比至少同上。这里比较的是固定度量最近锚支撑式。

**同边际而路径相反。** 取独立均匀符号 \(\sigma,\zeta_1,\zeta_2,\zeta_3\)，以 \(\theta=(1,1,1)\) 或 \((-1,1,1)\) 运行
\[
 \lambda_i=1+\tfrac35\theta_i\sigma+\tfrac1{20}\zeta_i.
\]
两律均值和各自一维边际相同，协方差为 \(9\theta\theta^\top/25+I/400\)。第一律的全部实现都在连续带 \(\lambda=(1+c){\bf1}+\xi,\ |c|\le3/5,\ \|\xi\|_\infty\le1/20\) 内。该带满足 \(q_*\le 3/5+\sqrt{1+b^2}/20<0.815\)，故 \(|e|\le10^{-5}\) 时 (5.5) 可取 \(q=0.84\)。

第二律在 \(s_0\) 处每种实现都满足 \(|1-a^\top\lambda|\ge(3/5)(233/75)-\sqrt{1+b^2}/20>1.64\)。由 (5.2) 光滑性及有限支持，存在 \(d>0,\eta>0\)，在 \(\|s-s_0\|<d,\ 0<|e|<\eta\) 内每步 \(|e^+|\ge1.5|e|\)。缩小 \(\eta\le10^{-3}\) 使 \(60\eta<d/2\)。从 \(\|s-s_0\|<d/2\) 开始，第一次到达径向边界前的任一前缀，已用输入的 \(|e|\) 总和至多为 \(3\eta\)。每步 \(\|s^+-s\|\le 2\|w^+-w\|/r\le20|e|\)（由 (5.2) 的 \(\rho/r=(r+1)/2\)）。故角向不可能先出界，径向必在有限步离开小管。未断言离管后行为。

在任意给定联合律下，\(\lim_{e\to0}\mathbb E[d_S(w^+)^2/e^2]=(1-a^\top\mathbb E\lambda)^2+a^\top\operatorname{Cov}(\lambda)a\)。这是单步等式，期望下降本身不保证留管。上述路径结论使用了逐实现论证。

### 维数和一维信息边界

三维椭球例取原来的一个 \(2\times2\) 数表，另加一维 \(A_3=0,\ B_3=(2\kappa-1)^{-1},\ U_3=\sqrt{B_3}\)，取 \(R=I\)。由 \(2\kappa B_3/(1+B_3)=1\)，(5.2) 中 \(J=J_2\oplus0\)。以第一轴、后两轴为两块，在 \(s=(1,1,1)/\sqrt3\) 得 \(a=((1-b)/3,(2+b)/3)\)。两列在切平面上的投影独立，因为 \(s\) 后两坐标与 \((1+b,1)\) 不成比例。故 (5.4) 在该点的小角邻域、足够薄的环窗成立（列空间到 \(s\) 的距离有正下界），同一对角障碍仍成立。若 \(|\lambda_i-1|\le1/10\)，则 \(|1-a^\top\lambda|\le\sqrt{1+b^2}/10<0.43\)，缩管可取 \(q=1/2\)。先取内角邻域，令 \(40|e_0|\) 小于到外角邻域的余量，用角位移级数逐前缀留管。第三维影响能量和法向更新。若在 \(\mathbb R^3\) 的单位球面上强要满秩三列和三维开窗，则 \(K\) 的核须含每个 \(V^{-1}u\)（球面投影导数的径向核），这些向量张成全空间，只能 \(K=0\)。

任意已知合成方向上，最优一维剖面可复得单步判断，逐实现求值再积分也能复得期望。这里给出同一矩阵对整个多参数窗的控制，以及相对逐轴资料的严格分离。一般闭集上甚至三个完整轴剖面也不能决定混合步。取 \(\mathbb R^5\) 标准基 \(e_0,\ldots,e_4\)，令
\[
 u_\pm=(0,1,1,\pm2,1)/\sqrt7,\quad S_\pm=\{z\perp u_\pm:\|z\|=1\},\quad
 w=(1+e)e_0,\quad V_i=e(e_i-e_0/3),\quad i=1,2,3.
\]
由 \(d_{S_\pm}^2(z)=\|z\|^2+1-2\sqrt{\|z\|^2-(u_\pm^\top z)^2}\)，所有轴剖面及 Gram 矩阵完全相同。在 \({\bf1}\) 处，负号集合的距离为 \(\sqrt{1+3e^2}-1\)，正号集合的距离至少为 \(4|e|/\sqrt7\)。两者投影在 \(e_0\) 处的切向 Gram 矩阵最小特征值均为 \(e^2/7\)，由连续性在固定有界窗上对充分小非零 \(e\) 均有正定证书。

### 先例和范围

- [Davis–Yin，Algorithm 1](https://ww3.math.ucla.edu/camreport/cam15-13.pdf) 的更新取 \(\gamma=1\)，\(A=\nabla f,B=\nabla g,C=\nabla h\) 时正是 (5.1) 的标量支。其单调和余强单调前提在此失效。三个松弛量各异的 (5.1) 是分块扩展。
- [Dao–Pham–Tung，Algorithm 1、Assumption 3.4、原文式 (5)、Theorem 3.8](https://arxiv.org/pdf/2405.08485) 取其 \(f=g_{\rm here},g=f_{\rm here}\)，光滑项为此处 \(h\)，减去的凸项为零，\(\theta=\eta=\gamma=1\)。光滑与强制性成立。其上界需 \(\phi(1)=2\kappa_D(\kappa_D+\ell_D)-\alpha_D+\ell_D-1<0\)，而 \(\kappa_D\ge2,\alpha_D<0,\ell_D\ge0\)。
- [Alcantara–Lee–Takeda，2025-03-21 稿，§3.1、Theorem 3.5、Remark 3.6 式 (3.37)、Proposition 3.15 与 Theorem 3.18](https://optimization-online.org/wp-content/uploads/2024/06/splitting.pdf) 取 \(p=0,\beta=\infty\)，同样交换前两项，松弛 \(\tau=1\)。其全局子列收敛步长须 \(\alpha<\bar\alpha\le1/(L_f+L_h)\le1/2\)，未覆盖本例的 \(\alpha=1\)。
- 以上是同一输入分裂的充分条件比较。本文是全环局部定理。法向线性化亦能得 (5.3)，矩阵松弛、法向稳定性和按实现积分本身均不作首创主张。非连通内步长窗是此原问题上的严格局部结论，也可由一维方向剖面获得；不把它单独当成多维信息必需性的证明。

### 固定原变量尺度下，内步长的可行窗不连通

沿用本节开头的六维模型及同一 \(\Phi,f,g,h,R,U\)。固定一个 \(\gamma>0\)，令三块松弛均为 \(1\)。从任意 \(x_0\) 置 \(z_0=(I+\gamma B)x_0\)，迭代
\[
 x=(I+\gamma B)^{-1}z,\qquad
 y=(I+\gamma A)^{-1}(2x-z-\gamma\nabla h(x)),\qquad z^+=z+y-x.
\]
所有 \(\gamma\) 统一比较 \(d(x)=d_S(RUx)=|\|Ux\|-1|\)，即原变量在固定度量 \(U^\top U\) 下到 \(S_x\) 的距离。下述阈值针对存在 \(\epsilon>0,\ q<1\)，使每个 \(d(x)\le\epsilon\) 的输入都有 \(d(x^+)\le qd(x)\)。不同步长可各取自己的管宽和 \(q\)。

定义 \(I_j=(j/10^8,(j+1)/10^8)\)。两次近端对每个输入都强凸且唯一的全部步长为 \((0,\gamma_B)\)，\(\gamma_B\in I_{113633886}\)。在此范围内，上述一致单步界成立当且仅当
\[
 \boxed{\quad\gamma\in(0,\gamma_1)\ \cup\ (\gamma_2,\gamma_3)\quad},
 \quad\gamma_1\in I_{1022335},\quad \gamma_2\in I_{99370403},\quad
 \gamma_3\in I_{100578257}. \tag{5.7}
\]
各端点由下方多项式的指定根精确定义。特别地，步长 \(1/2\) 在某一法向输入上的极限距比为 \(97969/5000>19\)，步长 \(1\) 时，到极小集的距离在全环局部二次衰减。

**证明。** 以下 \(A_2,B_2,U_2\) 指开头未张量化的数表。\(I+\gamma A_2\succ0\)，而 \(195938\det(I+\gamma B_2)=d_B(\gamma)=195938+489845\gamma-582814\gamma^2\)。首主子式为正，故全部允许步长由 \(d_B>0\) 给出，正根即 \(\gamma_B\)。在端点第一近端的二次项奇异，有输入使线性项在核上非零，超过端点则二次项有负方向。

在局部环 \(1/2<r=\|w\|,\ r^2<2\) 内，由 \((I+\gamma A)(x-y)=\gamma\nabla\Phi(x)\) 及 \(x^+=x+(I+\gamma B)^{-1}(y-x)\)，在同一物理坐标 \(w=RUx\) 中
\[
 w^+=w-e\rho\,\widetilde W_\gamma s,\quad
 \widetilde W_\gamma=R(W_\gamma\otimes I_3)R^\top,\quad
 W_\gamma=2\kappa\gamma\,U_2(I+\gamma B_2)^{-1}(I+\gamma A_2)^{-1}U_2^\top . \tag{5.8}
\]
令 \(S_\gamma=\operatorname{sym}W_\gamma\)。由 (5.8) 一致单步门为
\(0\prec S_\gamma\prec2I_2\)。具体地，设 \(v=-e\rho\widetilde W_\gamma s,\ c=1+2\|W_\gamma\|\)。当 \(c|e|<1/2,\ |e|<10^{-3}\) 时，整段 \(w+[0,1]v\) 到 \(s\) 不超过 \(c|e|\)。同 (5.4) 的投影导数估计给一维曲率下界
\[
 K_\gamma=\max\{0,\|(I-ss^\top)v\|^2-4c|e|\|v\|^2\}.
\]
用支撑式后距比平方的上界为 \((1-\rho s^\top\widetilde W_\gamma s)^2+4c|e|\rho^2\|\widetilde W_\gamma s\|^2\)。从 (5.8) 求导又得极限距比恰为 \(|1-s^\top\widetilde W_\gamma s|\)。对单位 \(s\) 取最坏即 \(\|I_2-S_\gamma\|\)。它小于 \(1\) 时沿用 (5.5) 后的有限前缀论证，位移界改为 \(2\|W_\gamma\||e|\)，\(z=(I+\gamma B)x,\ y=x-\gamma(I+\gamma A)^{-1}\nabla\Phi(x)\) 均有极限，原始两影子趋向同一极小点。步长 \(1/2\) 取 \(s=R(1,0,0,0,0,0)^\top\) 时 \((S_{1/2})_{11}=102969/5000\)。

令 \(D_\gamma=(\gamma+2)(2\gamma+1)d_B(\gamma)\)，\(N=934\gamma^2-317\gamma-626\)。消去正分母有
\[
 \begin{aligned}
 625D_\gamma^2\det S_\gamma&=-10602614961\gamma^2 N(2186\gamma^2+2813\gamma+626),\\
 P(\gamma)&=625D_\gamma^2\det(2I_2-S_\gamma).
 \end{aligned}
\]
\(P\) 的系数按八次至常数排列为

~~~text
3396721585960000, -104811739418655080, -213503744076374564,
238304988149998930, 392093975268047653, -98609447424962990,
-181025534272084964, -35692379427968360, 383916998440000
~~~

\(N\) 的唯一正根是 \(\gamma_3\)，\(P\) 前两正根是 \(\gamma_1,\gamma_2\)。下表给精确隔离。各行用 \(p,p'\) 起步，后项为前两项相除余式的相反数，终止于非零常数。记 \(V\) 为去零后的符号变化数。

| 多项式 | \(V(0),V(+\infty)\) | 依次列出的 \(j\) | 各 \(I_j\) 左、右端的 \(V\) |
|---|---|---|---|
| \(d_B\) | 1，0 | 113633886 | (1,0) |
| \(N\) | 1，0 | 100578257 | (1,0) |
| \(P\) | 4，0 | 1022335，99370403，106552659，3270952753 | (4,3)，(3,2)，(2,1)，(1,0) |

也可直接用各区间端点异号及 \(P\) 的四次系数变号排除其余正根。\(S_\gamma/\gamma\) 在零右侧趋于 \(2\kappa U_2U_2^\top\succ0\)，所以 \(S_\gamma\) 正定直至 \(\gamma_3\)，其后在允许区间内行列式为负。前一区间内，\(2I_2-S_\gamma\) 在零右侧和 \(1\) 处正定，在 \((\gamma_1,\gamma_2)\) 上行列式为负，故由连续性恰得 (5.7)。边界上不能推出一致严格降距，未断言其余步长全部发散。

### 复算

仓库根运行下列两条命令。两次均无随机抽样。Python 3.12.16、SymPy 1.14.0 的有理核对包括原近端消元、八个符号顶点、两张切向 Gram 矩阵、(5.7) 的分子和全部 Sturm 变化数。首个程序另用 mpmath 1.3.0、80 位十进制，独立求解原近端并以 \(10^{-65}\) 绝对容差核对 (5.2)。\(s_0,\ e=\pm10^{-6}\) 上每律穷举 16 个符号组合，第一律距比介于 \(0.44464\) 和 \(0.75536\)，第二律介于 \(1.70865\) 和 \(2.01935\)。有限数值只核算例。

~~~sh
python3 research/code/multidimensional_mdph/splitting/verify.py
python3 research/code/multidimensional_mdph/splitting/verify_gamma.py
~~~

## 6 任意有限记忆、原生PDHG与共同推导

<a id="lags"></a>
### 6.1 任意多滞后统一界

本节重新记 \(D(x)=d_S(x)^2\)，\(G\) 表示算法修正向量。

固定 \(m\ge1,\ \beta_i\ge0\ (1\le i\le m)\)，允许任意零系数。记
\[
 B=\sum_i i\beta_i<1,\quad M_2=\sum_i i^2\beta_i,\quad C=M_2+B^2,\quad
 T=\frac C{(1-B)^2},\qquad b_l=\sum_{i=l}^m\beta_i .
\]
在时刻 \(j\)，简写 \(x=x_j,\ x_{-i}=x_{j-i}\)。定义
\[
 u_l=x_{-(l-1)}-x_{-l},\quad d_i=x-x_{-i}=\sum_{l\le i}u_l,\quad
 z=\sum_i\beta_i d_i=\sum_l b_lu_l,\quad x^+=x+z-G . \tag{6.1}
\]
\(G\) 是算法给出的修正向量。取同一个最近点 \(p\in P_S(x)\)，只要求该步满足
\[
 2\langle G,x+z-p\rangle\ \ge\ (1+a)\|G\|^2,\qquad a\in\mathbb R . \tag{6.2}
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

**定理6.1。** 对所有初始历史，以下同一势函数非负，且每个符合上述条件的更新满足
\[
 E=D(x)-\sum_l b_lD(x_{-l})+\sum_l c_l\|u_l\|^2,\qquad
 \boxed{\quad E^+-E\le -(a-T)\|G\|^2-\operatorname{tr}(WK).\quad} \tag{6.3}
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
 \le \sum_i\beta_i\|d_i\|^2+\|z\|^2-a\|G\|^2-\operatorname{tr}(WK). \tag{6.4}
\]
这里用 (6.2) 消去了 \(-2\langle z,G\rangle\)。两次加权平方估计给出
\[
 \begin{aligned}
 \sum_i\beta_i\|d_i\|^2+\|z\|^2&\le \sum_l A_l\|u_l\|^2,\\
 \|u_1^+\|^2=\left\|\sum_l b_lu_l+(1-B)\frac{-G}{1-B}\right\|^2
 &\le \sum_l b_l\|u_l\|^2+\frac{\|G\|^2}{1-B}.
 \end{aligned}
\]
第一行分别用 \(\|d_i\|^2\le i\sum_{l\le i}\|u_l\|^2\) 和
\(\|z\|^2\le B\sum_l b_l\|u_l\|^2\)，后者在 \(B=0\) 时直接成立。记 \(c_{m+1}=0\)，平方记忆的差是
\(c_1\|u_1^+\|^2-\sum_l(c_l-c_{l+1})\|u_l\|^2\)。由 \(c_l-c_{l+1}=A_l+c_1b_l\) 即得 (6.3)。

非负性可以独立于实际算法证明。从任意历史出发，人为反复取 \(G=0,\ K=0\)。这条辅助序列自动满足 (6.2)，故 (6.3) 已证部分给出 \(E\) 非增。每步新速度为 \(\sum_l b_l u_l\)，其范数至多为前 \(m\) 个速度最大范数的 \(B\) 倍。每 \(m\) 步最大范数不超过原来的 \(B\) 倍，故速度可和，所有历史点趋于同一点 \(\bar x\)，从而 \(E\to(1-B)D(\bar x)\ge0\)。这证明了任意历史的非负性，完全不要求辅助序列由算子生成。证毕。

**真残差与量词。** 给定任意算子 \(F:\mathbb R^n\rightrightarrows\mathbb R^n\)，取 \(S\subseteq\operatorname{zer}F,\ \lambda>0,\ \rho\ge0\)。调用
\[
 y=x^+\in (I+\lambda F)^{-1}(x+z),\quad
 g=(x+z-y)/\lambda\in F(y),\quad G=\lambda g.
\]
若某个 \(p\in P_S(x)\) 满足 \(\langle g,y-p\rangle\ge-\rho\|g\|^2\)，则 (6.2) 中 \(a=1-2\rho/\lambda\)。单个固定零锚 \(x_*\) 的条件允许 \(S=\{x_*\}\) 及 \(K=0\)。对非单点 \(S\) 需另证上述同锚条件，全解条件是充分条件。设有一个与步数及前缀长度无关的常数 \(\eta>0\)，使每个实际有限前缀上有
\((a-T)\|G\|^2+\operatorname{tr}(WK)\ge\eta\|G\|^2,\ \eta>0\)。则
\[
 \min_{0\le j<N}d(0,F(y_j))^2\le \frac1N\sum_{j<N}\|g_j\|^2
 \le\frac{E_0}{\eta\lambda^2N}. \tag{6.5}
\]
常历史初值得 \(E_0=(1-B)D(x_0)\)。无限轨道上 \(g_j\to0\)，全图闭时 \(y_j\) 的聚点为零点。若要覆盖某个初态域上全部允许轨道，必须保证其中每个可达状态有允许输出、每个允许输出均满足各步假设并保持状态域。完整预解式的全部分支结论还须把允许输出取为完整纤维。此定理对任何有限前缀有效，本身不保证预解式存在。

**四列算例。** 取 \(\beta=(1/10,1/30,1/60)\)。则 \(B=13/60,\ M_2=23/60,\ T=1549/2209\)。若 \(\rho/\lambda=1/10\)，零曲率已给 \(a-T=1091/11045>0\)。相应四维单纯形用到四条由当前点出发的弦，每条有正权。曲率项按 (6.3) 继续扣减，单独查询每条实际弦的最优一维常数也可逐项支配它。


<a id="sharp-lags"></a>
### 6.2 常历史下的临界值与最优平方和常数

**定理6.2。** 固定定理6.1 的 \(m,\beta_i\) 与 \(\lambda,\rho\)，令 \(a=1-2\rho/\lambda\)。在单零锚、常历史 \(x_{-m}=\cdots=x_0\) 的类别中，下列边界已由二维全域单值线性算子实现或逼近。这些算子的预解式对每个输入均单值存在，且满足全图两点下界
\(\langle g-g',y-y'\rangle\ge-\rho\|g-g'\|^2\)。

* \(a>T\) 时，\(\sum_{j\ge0}\|G_j\|^2\le (1-B)D(x_0)/(a-T)\)，其右端常数不可一致减小。
* \(a<T\) 时，存在轨道发散且残差不趋于零。
* \(a=T\) 时，不能以任何只依赖这些固定参数的有限常数 \(L_0\) 保证
\(N\min_{j<N}\|G_j\|^2\le L_0 D(x_0)\)。此下界本身不推出某一固定轨道发散。

因此正区间内的最优性针对平方和界。本节二维线性例只证平方和最优；固定单锚闭图类的最佳迭代最优常数见定理7.1。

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
 =-(1-B)v+\tfrac12(1-2B-M_2)v^2+O(v^3), \tag{6.6}
\]
其中指数中的 \(i\) 是正整数下标，虚数单位写作 \(\mathrm i\)。局部解析反函数给
\[
 v=-\frac{\delta}{1-B}+\frac{1-2B-M_2}{2(1-B)^3}\delta^2+O(\delta^3),\quad
 \log|r|=\frac{T-a}{2(1-B)}\omega^2+O(\omega^4). \tag{6.7}
\]
最后余项为四阶是因为换 \(\omega\) 的符号只使 \(v\) 取复共轭。

需核实常历史确实激活该根。取 \(x_{-m}=\cdots=x_0=1\)，以 \(L_\delta\) 表示上式的伴随矩阵，状态次序为当前点至最旧点。在 \(\delta=0\) 时，用当前点和 \(m\) 个相邻速度作坐标，速度子矩阵的 \(m\) 次方在最大范数下至多为 \(B<1\)，其余一个根为单根 \(1\)。取固定圆 \(|\zeta|=\theta<1\) 包住全部速度根。小 \(\delta\) 时仅 \(r\) 在圆外。由矩阵预解式的围道积分，有
\[
 x_j=\gamma(\delta)r^j+O(|\delta|\theta^j),\qquad \gamma(\delta)=1+O(|\delta|),\qquad j\ge0. \tag{6.8}
\]
具体地，圆内部分为 \((2\pi\mathrm i)^{-1}\oint\zeta^j(\zeta I-L_\delta)^{-1}{\bf1}\,d\zeta\) 的第一分量。它在 \(\delta=0\) 为零，且圆上预解式之差一致为 \(O(|\delta|)\)。圆外简单极点的贡献在 \(j=0\) 由余量确定，故 (6.8) 的常数与 \(j\) 无关。取 \(|r|>\theta\)，于是 \(|x_j|=(1+O(\omega))|r|^j\) 对全时一致。

当 \(a<T\)，(6.7) 使 \(|r|>1\)。当 \(a=T\)，取 \(N=\lfloor\omega^{-3}\rfloor\)，前 \(N\) 步 \(|x_{j+1}|\to1\) 一致，而 \(\|G_j\|^2=|\delta x_{j+1}|^2\)，故 \(N\min_{j<N}\|G_j\|^2\to\infty\)。当 \(a>T\)，
\[
 \sum_{j\ge0}\|G_j\|^2=(1+O(\omega))|\delta|^2\frac{|r|^2}{1-|r|^2}
 \longrightarrow\frac{1-B}{a-T}.
\]
上界由 (6.3) 已得。证毕。

<a id="pdhg"></a>
### 6.3 原生多滞后 PDHG 与非凸两近端反例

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
 v^+=\operatorname{prox}_{\sigma g}(\bar v+\sigma L(2u^+-\bar u)). \tag{6.9}
\]
每个近端均按原欧氏距离极小化。加二次项后的凸函数有仿射下界，故各个近端目标强凸且强制，对每一输入都有唯一全局极小点。逐行展开最优性条件恰得
\[
 R=P(\bar X-X^+)\in\mathcal A(X^+). \tag{6.10}
\]
反向从 (6.10) 的第一行再第二行可恢复两个强凸极小点，故没有额外的代数预解分支。常历史固定点恰是上述零点。

**推论6.3。** 取非空闭 \(Z\subseteq\operatorname{zer}\mathcal A\)。若在实际图点有同一个 \(P\) 度量下的旧点最近锚 \(Q\in P_Z^P(X)\) 满足
\[
 \langle R,X^+-Q\rangle\ge-\nu\langle R,P^{-1}R\rangle,\qquad\nu\ge0, \tag{6.11}
\]
则定理6.1 可取 \(a=1-2\nu,\ x=P^{1/2}X,\ S=P^{1/2}Z,\ G=P^{-1/2}R\)。确实，(6.10) 给 \(x^+=x+z-G\)，(6.11) 给 (6.2)。若
\(\eta=1-2\nu-T>0\)，则
\[
 \sum_{j<N}\langle R_j,P^{-1}R_j\rangle
 \le\frac{E_0-\sum_{j<N}\operatorname{tr}(WK_j)}{\eta},\qquad
 \min_{j<N}d(0,\mathcal A(X_{j+1}))^2
 \le\frac{\lambda_{\max}(P)E_0}{N\eta}. \tag{6.12}
\]
若 \(\eta\le0\)，仍可直接检验 (6.3) 的整项。如仅有一个固定零锚满足 (6.11)，取单点 \(Z\) 即可。凸 \(f,g\) 时由两凸次梯度的单调性和交叉项相消，(6.11) 对全部零锚取 \(\nu=0\)。一般弱凸性本身不保证 (6.11)。这一步证明用的是选出图值对真残差的上界，不把原位置移当作真残差。

**同一算法族中的锐性。** 固定 \(\nu\ge0\)，取实一维的两个变量，\(\tau=\sigma=1,\ L=\omega\in(0,1)\)，
\[
 f(u)=\mu u^2/2,\quad g(v)=\mu v^2/2,\qquad
 \mu=-\frac{\nu\omega^2}{1+\omega},\qquad
 A=\begin{pmatrix}\mu&\omega\\-\omega&\mu\end{pmatrix}.
\]
对充分小的 \(\omega>0\)，\(1+\mu>0\)，(6.9) 的两次近端都是输入除以 \(1+\mu\)，\(P\) 的特征值为 \(1\pm\omega\)。零点只有原点。对任意 \(X\) 有
\[
 \langle AX,X\rangle+\nu\langle AX,P^{-1}AX\rangle
 \ge\left(\mu+\nu\frac{\mu^2+\omega^2}{1+\omega}\right)\|X\|^2\ge0 .
\]
故 (6.11) 全图成立。若 \(\nu>0\)，两项都非凸，图不单调。若 \(\nu=0\)，这是非零耦合的双线性鞍问题。

白化矩阵 \(H=P^{-1/2}AP^{-1/2}\) 的迹和行列式分别为 \(2\mu/(1-\omega^2)\) 和 \((\mu^2+\omega^2)/(1-\omega^2)\)。其正虚部特征值为
\[
 \delta=\frac{\mu+\mathrm i\omega\sqrt{1-\omega^2-\mu^2}}{1-\omega^2}
 =-\nu\omega^2+\mathrm i\omega+O(\omega^3).
\]
令 \(a_0=\operatorname{Re}\delta,\ b_0=\operatorname{Im}\delta\)。以
\(e_1,(H-a_0I)e_1/b_0\) 为实基，Cayley–Hamilton 等式将 \(H\) 化为复乘 \(\delta\)。此基趋于正交基 \(e_1,-e_2\)，范数失真一致为 \(1+O(\omega)\)。取白化后常初值 \(e_1\)，则 (6.6)–(6.8) 原样适用，只须将 (6.7) 最后的余项改为 \(O(\omega^3)\)。当 \(a=T\) 取 \(N=\lfloor\omega^{-5/2}\rfloor\)。由于 \(P\to I\)，真实残差 \(\|AX^+\|=\|R\|\) 与 \(\|G\|\) 也只差一致因子 \(1+O(\omega)\)。因此 \(a<T\) 的发散、\(a=T\) 无统一 \(O(1/N)\) 最佳迭代平方残差常数，以及 \(a>T\) 时 (6.12) 第一式的最优平方和常数均在原生 PDHG 类中成立。这里固定的是 \(\nu,\beta_i,\tau=\sigma=1\)，允许问题数据 \(L,f,g\) 变化。没有断言每个给定的 \(L\) 都有同一必要条件。


<a id="critical"></a>
### 6.4 正惯性的临界速率

**定理6.4。** 在定理6.1 中假设 \(0<B<1,\ a\ge T\)，并对一个固定 \(p\in S\) 在每步都成立 (6.2)。以下用单点集 \(\{p\}\) 构造 \(E\)，不要求 \(p\) 是原集合的最近锚。令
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
 M\sqrt{\frac{(N-1)E_0}{c_1 b_1}}\right] . \tag{6.13}
 \end{aligned}
\]
无限轨道还满足 \(G_j\to0\) 和 \(N^{-1}\sum_{j<N}\|G_j\|^2=o(N^{-1/2})\)。若为第6.1节的近端法、零集非空且全图闭，(6.2) 对**所有零锚**都成立，则轨道收敛到某个零点。第6.3节的 PDHG 也可在白化后应用此结论，其两个弱凸次梯度图闭，因为凸次梯度图闭，减去连续线性项保持图闭。

特别地，\(a=T\) 且常历史时，(6.13) 给出
\[
 \min_{j<N}\|G_j\|^2
 \le \frac1N\sum_{j<N}\|G_j\|^2
 \le (1+B)^2\left(\frac4N+\sqrt{\frac{1-B}{c_1 b_1 N}}\right)\|x_0-p\|^2 .
\]
在定理6.2 的全图两点类中，对每个充分大的 \(N\) 都有二维问题使最佳平方残差达到 \(N^{-1/2}\) 量级。对第6.3节的凸双线性 PDHG，\(T=1,\nu=0\) 时同阶下界也成立。这个下界跨问题取最坏值，不能用来否定每条固定轨道上的小 \(o\)。

**证明。** 因 \(E_j\le E_0\)，有
\(\|x_j-p\|^2\le E_0+\sum_l b_l\|x_{j-l}-p\|^2\)，归纳得第一项。保留定理6.1 第二个加权平方估计的余量
\[
 c_1\left(\sum_l b_l\|u_l-u_1^+\|^2+
 (1-B)\left\|-\frac{G}{1-B}-u_1^+\right\|^2\right),
\]
其中 \(l=1\) 项恰为 \(c_1 b_1\|U_{j+1}-U_j\|^2\)，两因子均为正。累加 (6.3) 的含余量版本即得第二项。分部求和给
\[
 \sum_{n=1}^N\|U_n\|^2
 =\langle x_N-p,U_N\rangle-\langle x_0-p,U_1\rangle+
 \sum_{n=1}^{N-1}\langle x_n-p,U_n-U_{n+1}\rangle
 \le 4M^2+M\sum_{n=1}^{N-1}\|U_n-U_{n+1}\|.
\]
由 \(G_j=\sum_l b_l U_{j-l+1}-U_{j+1}\)，对有限向量列使用三角不等式得
\(\sum_{j<N}\|G_j\|^2\le(1+B)^2\sum_{n=1-m}^N\|U_n\|^2\)。用 Cauchy–Schwarz 即得 (6.13)。将差分和先切去固定前缀，再令尾部平方和趋于零，得到小 \(o\)。

对每个固定 \(k\ge1\)，\(U_n\) 与 \((x_{n+k}-x_n)/k\) 的差趋于零，因为有限个相邻速度差均趋于零。故 \(\limsup_n\|U_n\|\le2M/k\)，令 \(k\to\infty\) 即得 \(U_n\to0,\ G_n\to0\)。全图闭时任取聚点 \(p_\infty\) 都是零点。若所有零锚都可用，则 \(E_j\) 换取锚 \(p_\infty\) 后仍单调且非负，又因历史速度趋零而等于 \((1-B)\|x_j-p_\infty\|^2+o(1)\)。沿收敛子列该势趋零，故全序列收敛。严格侧 \(a>T\) 上的点收敛也由同一证明得到。

最后，取定理6.2 中 \(\omega=N^{-1/4}\)，(6.7) 给 \(|\log|r||\le C_0\omega^4\)。由 (6.8)，前 \(N\) 步 \(\|G_j\|^2\ge \tfrac14 e^{-2C_0}\omega^2\) 对充分大的 \(N\) 一致成立。本例 \(F\) 本身单值，故 \(\|G\|^2=\lambda^2d(0,F(y))^2\)。凸 PDHG 在 \(\nu=0\) 时 \(\delta=\mathrm i\omega/\sqrt{1-\omega^2}\)，同样保留四阶余项，并可由范数等价传回原变量。对于 \(\nu>0\) 的 PDHG 例，第6.3节只证等号处不可能统一达到 \(O(1/N)\)，尚未用它证明 \(N^{-1/2}\) 最优。证毕。

**无惯性例外。** 若 \(B=0\)，(6.1) 即普通近端修正。严格侧由 (6.3) 直接得残差平方可和，取单锚时距离不增，闭图加全零锚同样给点收敛。临界 \(a=T=0\) 则可取 \(F=-2I/\lambda\)，唯一预解为 \(-I\)，全图两点下界取等，除零点外轨道在两点间反复。因此 (6.13) 的正惯性条件不可删。


<a id="finite"></a>
### 6.5 有限方向、有限记忆的共同计算

固定一步的方向矩阵 \(V\)，其列为这一步用到的物理向量，不强求独立。记 \(C_V=V^\top V,\ [v,w]=\langle Vv,Vw\rangle,\ |v|^2=[v,v]\)。图点 \(y_l=x-Vw_l,\ g_l=Vr_l\in F_l(y_l)\) 可属于不同算子。同一个 \(p\in P_S(x)\) 须满足
\(\langle g_l,y_l-p\rangle\ge-\rho_l\|g_l\|^2\)，这里 \(\rho_l\) 可为有符号上界。取旧点 \(x_i^-=x-Vv_i\)、外锚 \(u_b=x+Vt_b\)，以及非负数 \(\beta_i,\kappa_b,s_l\)。约定
\[
 h=\sum_i\beta_i v_i+\sum_b\kappa_b t_b-\sum_l s_l r_l,\qquad x^+=x+Vh,\qquad
 W=hh^\top+\sum_i\beta_i v_iv_i^\top . \tag{6.14}
\]
对下述含距离的情形，在 \(0,h,-v_i\) 的凸包上取同一曲率矩阵 \(K\)。求值点 \(y_l\) 和外锚若不对其求距，无须在此凸包内，算子假设仍需逐一在求值点成立。

**定理6.5。** 若非负势 \(E_j\) 的一步差恰为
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
 +2\sum_l s_l(\rho_l|r_l|^2-[w_l,r_l])\right]. \tag{6.15}
\]
因而若对候选参数能验证
\[
 -\mathcal Q-\sum_l\eta_l|r_l|^2=\langle H,C_V\rangle_{\rm tr}+\sum_t\mu_t L_t,\qquad
 H\succeq0,\quad \mu_t\ge0,\quad L_t\ge0, \tag{6.16}
\]
其中 \(\eta_l\) 可先作为实系数核验恒等式；只有非负系数对应有效的残差平方扣减；负系数项须保留或移至右侧，不能直接删去。这里 \(L_t\) 取自已证的图条件或记忆更新，如
\(L^2\|y_i-y_j\|^2-\|g_i-g_j\|^2\) 或 \(2\langle g_i-g_j,y_i-y_j\rangle+2\rho\|g_i-g_j\|^2\)。同算子、同尺度及实际可用的点对均须写明。线性关系可先消元。给定步长、节点和 \(\alpha\) 时，若记忆矩阵与各乘子线性进入，(6.16) 就是半正定可行性问题。非负势另核，不能由一步差自动推断。允许以一个可证的下界 \(E_N\ge-L_N\) 代替非负性，在求和上界中加 \(L_N\)。

**证明。** 对 \(h,-v_i\) 以 \(1,\beta_i\) 作同锚支撑加权。一次项中旧点各方向相消，外锚使用
\(2\langle x-p,u_b-x\rangle=\|u_b-p\|^2-D(x)-\|u_b-x\|^2\)，图方向使用
\(-\langle x-p,g_l\rangle\le \rho_l\|g_l\|^2-[w_l,r_l]\)，得 (6.15)。(6.16) 的各项非负，逐步相加即得所述结论。由各列间欧氏内积组成的任意二次型都可写成 \(\langle H,C_V\rangle_{\rm tr}\)，所以同一计算允许新旧记忆混合。这里只给可核的充分证书，图值、原始近端、绝对高度及不同步之间的联合可实现性并未自动获得。

下表中 \(z=\sum_i\beta_i d_i\)，\(w=x-y\) 为物理向量。除最后一行外均取 \(\alpha=1\)，每步只用一个图方向。

| 更新 | 实际方向 \(x^+-x\) | \(w\) | 记忆 \(M\) 与需核的额外数据 |
|---|---|---|---|
| 约束或无约束 EG+ | \(-s g\) | \(\gamma d\) | \(M=0,\ \|g-d\|\le\gamma L\|d\|\) |
| OGDA+ | \(-s g\) | \(a d\) | \(M=a\|g-d\|^2,\ d^+=g,\ \|g^+-g\|\le\|s g+a(g-d)\|\) |
| 多滞后近端法 | \(z-\lambda g\) | \(\lambda g-z\) | \(M=\sum c_l\|u_l\|^2\)，历史距离按 (6.4) |
| 多滞后 PDHG | \(z-G\) | \(G-z\) | 同上，(6.9)–(6.11) 给白化图值 \(G\) |
| Halpern 松弛近端法 | \(\kappa(u-x)-(1-\kappa)t g\) | \(\lambda g\) | \(M=0,\ \kappa=1/(j+2),\ \alpha=j+2,\ E_j=(j+1)D(x_j)\) |

#### 6.5.1　两种预测步只换一条 Lipschitz 不等式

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
因为 \(a>0\)，除以 \(a\) 再代入 (6.15) 得
\[
 -\Delta D\ge s[2\gamma/(1+\gamma L)-2\rho-s]\|g\|^2+h^\top Kh . \tag{6.17}
\]
该式直接保留一个合法的图值，可取非光滑约束，且 \(d(0,(A+F)(y))\le\|g\|\)。若在同一图点改用自适应步长，并有 \(\|g\|>0\)，取 \(s=\theta(\gamma\langle d,g\rangle/\|g\|^2-\rho)>0,\ 0<\theta<2\)，不放缩内积时即得下降量 \((2/\theta-1)s^2\|g\|^2+h^\top Kh\)；\(g=0\) 已是零点。

**OGDA+。** 此处全域单值算子 \(F\) 已除以其原 Lipschitz 界 \(L>0\)，故常数至多为 \(1\)，亏损参数乘 \(L\)。令 \(g=F(y),\ d\) 为上一次图值，\(y=x-a d,\ x^+=x-sg\)，\(0<a<1,\ s>0\)。由 \(y^+-y=-sg-a(g-d)\)，(6.16) 的右端恰为
\[
 a\big(\|s g+a(g-d)\|^2-\|g^+-g\|^2\big)
 +a(1-a^2)\left\|g-d-\frac{s}{1-a}g\right\|^2 .
\]
在 (6.16) 左端取 \(\eta=s[2(a-\rho)-s(1+a)/(1-a)]\)，无须再次选 Young 参数。若以 \(d_0=F(y_0),\ x_0=y_0+a d_0\) 开始，初始记忆为零。\(s=a\gamma\) 时，任意 \(\Lambda\ge0\) 满足
\[
 a\le\frac{2-\Lambda\gamma-\gamma}{2-\Lambda\gamma+\gamma},\qquad
 0\le\Lambda\le2/\gamma,\quad 0<\gamma\le1
 \quad\Longrightarrow\quad
 \eta\ge a\gamma(a\Lambda\gamma-2\rho). \tag{6.18}
\]
只在最后系数为正时换算速率。以 \(S=\{x_*\}\) 并乘回 \(L^2\)，便是原尺度上的均方界。(6.17)–(6.18) 的当前距离只读最终图方向的一维曲率；两列形式本身没有给出新的混合曲率收益。

#### 6.5.2　Halpern 的两个不同前提

设 \(x_0=u,\ y_j\in J_{\lambda F}(x_j),\ g_j=(x_j-y_j)/\lambda,\ t>0\)，按表中最后一行更新。令 \(\rho\ge0\) 为单步同锚亏损。由 (6.15) 对 \(u-x,g\) 配方得
\[
 \Delta E\le \|u-p\|^2-\frac{j+1}{j+2}\|u-x+t g\|^2
 -(j+1)t[2(\lambda-\rho)-t]\|g\|^2-(j+2)h^\top Kh . \tag{6.19}
\]
若 \(\|u-p\|\le R_0,\ 0<t<2(\lambda-\rho)\)，则
\(\min_{j<N}d(0,F(y_j))^2\le 2R_0^2/[Nt(2(\lambda-\rho)-t)]\)。固定零锚可取 \(R_0=\|u-x_*\|\)。

要得到下面的末点界，再假定存在一个固定零锚 \(p\) 满足每步的单锚条件，并且连续两次调用满足两点条件
\(\langle g_{j+1}-g_j,y_{j+1}-y_j\rangle\ge-\rho\|g_{j+1}-g_j\|^2\)。记 \(r_j=t g_j,\ \Delta r=r_{j+1}-r_j,\ \Delta x=x_{j+1}-x_j\)，允许
\[
 x_{j+1}-u=\frac{j+1}{j+2}(x_j-u-r_j+e_j).
\]
\(e_j\) 是实际更新误差，精确法为零。此处在 (6.15) 取 \(\alpha=0\)，记忆势在终点允许为负。令
\(P_j=j(j+1)\|r_j\|^2+2(j+1)\langle r_j,x_j-u\rangle\)，代入更新消去 \(x_{j+1}-u\) 得恒等式
\[
 \Delta P=(j+1)(j+2)
 \left(\|\Delta r\|^2-2\langle\Delta r,\Delta x\rangle+2\langle\Delta r,e_j\rangle\right)
 +2(j+1)\langle r_j,e_j\rangle. \tag{6.20}
\]
两点条件给 \(\langle\Delta r,\Delta x\rangle\ge(\lambda-\rho)\|\Delta r\|^2/t\)，固定零锚 \(p\) 的单锚条件给 \(\langle r_j,x_j-p\rangle\ge(\lambda-\rho)\|r_j\|^2/t\)。精确时 \(t\le2(\lambda-\rho)\) 即有 \(P_j\le P_0=0\)，故
\(\|g_j\|\le2\|u-p\|/[t(j+1)]\)。

在近似预解的情形，取整数 \(N\ge1\)，令 \(t=\alpha_0\lambda=\lambda-\rho>0,\ \|e_j\|\le\alpha_0\epsilon_j\)，记 \(R_j=x_j-y_j\)。沿用 (6.16) 的配方法，将下列已知误差项移至左侧
\[
 B_j=(j+1)(j+2)\|e_j\|^2+2(j+1)\langle r_j,e_j\rangle .
\]
具体地，(6.20) 使余项成为一个平方与一条两点不等式之和，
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
 \le\sum_{j<N}\left(\frac{(j+1)(j+2)}2\epsilon_j^2+(j+1)\|R_j\|\epsilon_j\right). \tag{6.21}
\]
另有 \(\|x_N-p\|\le\|u-p\|+\alpha_0\sum_{j<N}(j+1)\epsilon_j/(N+1)\)，因为 \(\|x_j-p-r_j\|\le\|x_j-p\|\)，对更新用三角不等式后累加即可。(6.21) 中 \(R_N\) 以精确 \(y_N\) 定义，不把近似点的位移冒充真实图残差。恒等式 (6.20) 的增益来自另加两点信息，单锚与曲率支撑都不能直接给出这一步。


<a id="sources"></a>
### 6.6 按同一输出比较原证明

以下只比较原文中可逐项映射的部分。覆盖同一递推、推出同一个残差常数以及得到全部原结论，是三个不同的问题。

**CEG+。** [Pethick、Latafat、Patrinos、Fercoq、Cevher，ICLR 2022，Assumption I，Corollary 3.2，式 (3.3)、(B.1)、(B.6)](https://ftp.esat.kuleuven.be/pub/sista/platafat/22-66.pdf)。原文的 \(\rho_{\rm p}>-1/(2L)\) 是下界的有符号系数。对任一原文容许的固定零锚，令 \(\rho=-\delta,\ -\gamma/2<\delta\le\rho_{\rm p},\ s=\gamma\bar\alpha,\ 0<\bar\alpha<1+2\delta/\gamma\)。原文 \(H=I-\gamma F,\ Hx-Hy=\gamma g\)。用 \(2/(1+\gamma L)\ge1\)，(6.17) 即给 \(\bar\alpha(1+2\delta/\gamma-\bar\alpha)\|Hx-Hy\|^2\)，故恢复整个约束 (3.3)。固定锚时 \(x\) 有界，\(y=J_{\gamma A}(x-\gamma F(x))\) 有界，图闭与 \(g\to0\) 给出 \(y\) 的聚点结论。若 \(\gamma L<1\)，则 \((1-\gamma L)\|d\|\le\|g\|\) 使 \(x-y\to0\)，再对所有零锚用距离不增即得原文的附加收敛结论。原文 (B.6) 后本已直接平方展开，单独看定步长证明，节省很少。相对其自适应步的 (B.2)–(B.5)，(6.15) 可省半空间投影的构造，但参数下界和有界性仍需证明。未使用变步长极限下界来替换任意有限前缀的最小系数。

**OGDA+。** [Böhm，arXiv:2201.12247v3，Assumption 1，Algorithm 1，Theorem 3.1，Appendix A.1，Lemma A.1、Theorem A.1，式 (9)–(16)](https://arxiv.org/pdf/2201.12247)。令 \(a=L a_{\rm p},\ 2\rho=L\rho_{\rm p},\ \Lambda=\lambda_{\rm p}\)。原文 Assumption 1 的锚 \(x_*\) 未明定为零点。这里 \(a_{\rm p}\Lambda\gamma>\rho_{\rm p}\)、\(a=L a_{\rm p}<1\) 和 \(\Lambda\gamma\le2\) 给出 \(\rho_{\rm p}/2<1/L\)。任选 \(\tau\in(\rho_{\rm p}/2,1/L)\)，压缩映射 \(v\mapsto x_*-\tau F_{\rm orig}(v)\) 有不动点 \(v\)。代入原文弱 Minty 条件得
\(-\tau\|F_{\rm orig}(v)\|^2\ge-(\rho_{\rm p}/2)\|F_{\rm orig}(v)\|^2\)，故 \(v=x_*\) 且 \(F_{\rm orig}(x_*)=0\)。初始 \(y_{-1}=y_0\)，故 \(x_0=y_0+a_{\rm p}F_{\rm orig}(y_0)\)。初始记忆为零，末端非负。因此 (6.18) 给原文 Theorem A.1 的
\[
 \frac1N\sum_{j<N}\|F_{\rm orig}(y_j)\|^2\le
 \frac{\|y_0+a_{\rm p}F_{\rm orig}(y_0)-x_*\|^2}
 {N a_{\rm p}\gamma(a_{\rm p}\Lambda\gamma-\rho_{\rm p})}.
\]
取 \(\Lambda=1/\gamma\) 恢复 Theorem 3.1。原文 (9) 对辅助点平方展开，与本方法相同。实质压缩是让一条 Lipschitz 约束直接支付下一步记忆，在 (6.16) 把余项写成一个平方，不再需要 (10) 的混合项重排、(12)–(15) 的附参数估计及原文 (16) 的二次根判断。调节 \(\Lambda\) 所得的参数区间已在原文，不作新范围主张。

**惯性近端法。** [Maulén、Fierro、Peypouquet，arXiv:2210.03791v4，式 (1)、(8)–(18)，Hypotheses A、B 与 Theorem 4](https://arxiv.org/pdf/2210.03791)。以其常参数 \(\beta,\theta\) 和准非扩张映射 \(U\) 为输入，令 \(q=x+\beta d,\ G=\theta(q-Uq)\)。则 (6.2) 对每个固定点成立，\(a=(1-\theta)/\theta\)。反向，对全域单值 \(J\) 且 (6.2) 在每个输入对所有零锚成立时，\(U=I+(J-I)/\theta\) 准非扩张。\(m=1\) 下的严格门正是其 (18)。令 \(\epsilon=a(1-\beta)^2-\beta(1+\beta)>0\)，其 (17) 后对 \(\sum\|G\|^2\) 的显式系数是 \((1+\beta)^2/\epsilon\)，(6.3) 对常历史给 \((1-\beta)^3/\epsilon\)。原文 (8) 与本式 (6.4) 其实相同，区别在直接为真实修正配权，省去先控速度和再由速度反估残差的损失。原文 (16) 也保留了二阶差，单滞后等号下可把它接到第6.4节的分部求和。其变参数结论并未在此重做。

**原生惯性 PDHG。** [Chan、Ma、Yang，Optimization Online 版本，Algorithm 10，Theorem 3.3，式 (3.8)、(3.11)–(3.12)](https://optimization-online.org/wp-content/uploads/2014/09/4533.pdf)。在凸问题中以此处 \(g=g_{\rm p}^*\)，取常历史、常参数 \(\beta\) 且 \(m=1,\ 0\le\beta<1/3\)。其 \(G\) 度量即此处 \(P\)，原文 \(\|w^{j+1}-\widehat w^j\|_G^2\) 恰为 \(\langle R_j,P^{-1}R_j\rangle\)。对同一初始距离和同一输出，(3.11) 的 \(1+2/(1-3\beta)\) 可由 (6.12) 改为 \((1-\beta)^3/(1-3\beta)\)。后者还是平方和问题的最优统一系数。平方可和给尾半段最佳值 \(o(1/N)\)，正惯性时定理6.4给出点收敛，零惯性用其末尾“无惯性例外”的严格侧。原文已通过预条件 PPA 导入结论，桥本身无明显压缩，新增的是常参数定量界、临界阶和非凸原生例。未重复其非降变惯性结论。

**两个更近的分支。** [Iyiola、Shehu，arXiv:2207.09668v1，式 (16)–(17)、(43)、(59)–(60)，Algorithms 1、4 与 Theorems 3.2、3.4](https://arxiv.org/pdf/2207.09668) 已有二滞后近端法与 PDHG。其相邻速度权为 \((\theta,\delta)=(\beta_1+\beta_2,\beta_2)\)，且 \(\delta\le0\)。在此处非负权族内仅 \(\delta=0\) 重叠，完整的有符号比较见第7节。[Evens、Latafat、Patrinos，arXiv:2312.06540v3，Assumption I、Theorem 2.1、Lemma 3.2](https://arxiv.org/pdf/2312.06540) 已给非单调 CPA 与预条件近端法的连接。无惯性时若原文要求的固定零锚集满足 (6.11) 的全图条件，取其 \(V=-\nu P^{-1},\ \bar\eta=-\nu\)，原文松弛 \(1<2(1-\nu)\) 正是本文 \(a>0\)。本节的图闭和完整输入覆盖由两近端保证。这里没有导入其半正定预条件、一般矩阵亏损或变松弛全部结论，也没有把 \(V\) 与轮廓曲率 \(K\) 混为一物。

**Halpern。** [Alacaoglu、Kim、Wright，arXiv:2402.05071v3，Assumptions 1–3，Algorithms 1、3，Lemma 2.5 与式 (A.3)–(A.10)](https://arxiv.org/pdf/2402.05071)。原文的全域 Lipschitz 映射与极大单调算子的和作此处 \(F\)，\(\lambda=\eta_{\rm p}>\rho\)，原文 \(\alpha=\alpha_0\)。其 Assumption 2 是极大 \(\rho\)-共次单调性，供给所需两点条件及精确预解。原文 Algorithm 1 的近似误差取
\(e_j=\alpha_0(J_{\lambda F}^{\rm approx}(x_j)-J_{\lambda F}(x_j))\)，原文 \(R(x_j)=R_j\)。在相同的误差假设下，(6.21) 右端与 Lemma 2.5 相同，左端扣减由 \((N+1)/(N\alpha_0^2)\) 减为 \((N+1)/((N+4)\alpha_0^2)\)。原文 (A.5a)–(A.8) 用两种更新表示分别处理交叉项，(6.20) 一次消去，其后的误差配方与原文相近。保留固定零锚内积得到有限步常数差别，未证明该差别最优。原文用 FBF 实现近似预解的代价、误差日程与总调用复杂度另有证明，此处没有替代。原文在单锚 Assumption 3 下采用 KM（Algorithm 3）。仅凭 (6.19) 不能推出 Algorithm 1 的 Halpern 末点界。

**方法范围。** [Taylor、Hendrickx、Glineur，arXiv:1512.07516v4，§§2.2–2.3，Proposition 2.6、Definition 2.11](https://arxiv.org/pdf/1512.07516) 已用 Gram 表示处理固定步线性一阶方法。[Bousselmi、Hendrickx、Glineur，arXiv:2302.08781v3，Theorem 3.1 与 §4.2](https://arxiv.org/pdf/2302.08781) 还处理线性算子插值和凸 Chambolle–Pock 的原对偶间隙。(6.16) 的半正定证书机制不主张新颖。不同处在于同一非单点集上各个距离的联合支撑、可付出的曲率以及 (6.3) 的闭式记忆系数。固定单锚时这些曲率项全为零。另有 [Dong 等，MiKM，2019](https://doi.org/10.1007/s10898-018-0727-x) 及 [Combettes、Glaudin 的仿射轨道方法](https://arxiv.org/abs/1704.03563) 需要进一步核对所有参数条款，与这些文献的完整参数比较留待后续，不能据此声称排除它们。


<a id="example"></a>
### 6.7 从算法输入到四列对偶证书

取第6.1节四列算例的 \(\beta=(1/10,1/30,1/60)\)、\(a=4/5\)、\(\lambda=1\)。指定
\[
 V^\top V=I_4,\quad q=(1,1,1,-1)^\top,\quad
 K=\tfrac25 I_4+qq^\top/10,\qquad h=(\beta_1,\beta_2,\beta_3,-1)^\top .
\]
把节点 \(0,-e_1,-e_2,-e_3,h\) 输入有限距离规划。目标系数
\((-23/20,1/10,1/30,1/60,1)\) 给 (6.4) 的左端。由于末列 \(G\) 与前三列正交且长为一，(6.2) 仅需原点斜率满足 \(-g_{0,4}\le-9/5\)，其中 \(g_0=2V^\top(x-p)\)。选从 \(0\) 到其余四点的流 \((1/10,1/30,1/60,1)\)，再以乘子 \(1\) 加这条斜率约束。精确对偶值为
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

Python 3.12.16、SymPy 1.14.0 下，验证器用有理数和精确根式重构平方记忆恒等式、预测两行和含误差 Halpern 配方、上述八维近端及存档原始向量。另对第6.3节的非凸例从 (6.9) 两次近端独立得到转移矩阵，作 Schur–Cohn 递推判根，稳定时解离散 Lyapunov 方程并回代核验无限和。取上述三滞后权、\(\nu=1/10\)，在 \(\omega=1/20,1/100,1/1000\) 时，常历史 \((1,0)\) 下的加权平方和与 (6.12) 零曲率上界之比分别为 \(0.884822002828,0.979048190443,0.997967885183\)（十二位有效数字）。\(\nu=1/5,\ \omega=1/1000\) 有单位圆外根。另取 \(\beta=(1/9,1/24,1/45)\) 时 \(T=1\)，凸例 \(\nu=0,\ \omega=1/1000\) 的特征根均在圆内。无随机抽样，小数只用于显示。有限参数核算不替代第6.2–6.4节的全类与极限证明。

## 7 有符号历史的精确频率判据

<a id="signed"></a>
### 7.1 任意有符号历史的频率判据

固定整数 \(m\ge1\)、实数 \(\beta_1,\ldots,\beta_m\)。写
\[
 u_l=x_{j+1-l}-x_{j-l},\quad d_i=x_j-x_{j-i}=\sum_{l\le i}u_l,\quad
 b_l=\sum_{i\ge l}\beta_i,\quad Z=\sum_i\beta_i d_i=\sum_l b_lu_l .
\]
实际调用为
\[
 p_j=x_j+Z,\qquad y_j=x_{j+1}\in (I+\lambda F)^{-1}(p_j),\qquad
 G_j=p_j-y_j\in\lambda F(y_j),\qquad \lambda>0.\tag{7.1}
\]
下文 \(p_j\) 表示预解输入，零锚另记为 \(s\)。令
\[
 B(z)=\sum_{l=1}^m b_lz^l,\quad H_i(z)=z+\cdots+z^i,\quad
 c=1-B(1),\quad
 R(z)=\frac{|B(z)|^2+\sum_i\beta_i|H_i(z)|^2}{|1-B(z)|^2},\quad
 T=\max_{|z|=1} R(z).
\]
假设 \(1-B\) 在闭单位盘无零点，故 \(c>0\)。这正是无修正速度递推 \(u_1^+=\sum b_lu_l\) 的伴随矩阵谱半径小于一。给定 \(\rho\ge0\)，置 \(a=1-2\rho/\lambda\)。每次调用只用
\[
 2\langle G_j,y_j-s\rangle\ge(a-1)\|G_j\|^2. \tag{7.2}
\]

**定理7.1。** 取固定 \(s\in\operatorname{zer}F\)，常历史 \(x_{-m}=\cdots=x_0\)。若 \(a>T\)，每个满足 (7.2) 的有限前缀均有
\[
 \lambda^2 N\min_{0\le j<N}d(0,F(y_j))^2
 \le\sum_{j<N}\|G_j\|^2\le \frac{c}{a-T}\|x_0-s\|^2 . \tag{7.3}
\]
两种左端相对于 \(\|x_0-s\|^2\) 的统一最小上界系数**都等于** \(c/(a-T)\)。若 \(a\le T\)，最佳迭代左端无有限统一系数。下界用维数三、全图在唯一零锚处满足 (7.2)、完整预解覆盖全空间的闭图算子实现或逼近。若 \(1+\sum\beta_i\ne0\)，下界还可要求完整预解单值且全局 Lipschitz。这里取遍所有正整数 \(N\) 和所有合格问题，问题可随 \(N\) 改变，预解的 Lipschitz 常数不固定。没有为单个固定 \(N\) 宣布等号。

对 \(\beta_i\ge0,\ B(1)<1\)，三角不等式给 \(T=R(1)=(\sum i^2\beta_i+B(1)^2)/c^2\)。这恢复第6.1节的常数。定理6.2的二维线性旋转算子在两点共单调类中还给出平方和的最优性。本节最佳迭代的下界只要求单锚条件。

#### 证明上界及非单点版本

记 \(w=x_{j+1}-x_j=Z-G_j\)，\(u=(u_1,\ldots,u_m),\ u^+=(w,u_1,\ldots,u_{m-1})\)。固定任意 \(s\)，置
\[
 L_s=\|x_j-s\|^2-\sum_l b_l\|x_{j-l}-s\|^2.
\]
把新旧平方差合并后，有恒等式
\[
 \Delta L_s=-2\langle G_j,y_j-s\rangle-\|G_j\|^2+\|Z\|^2+\sum_i\beta_i\|d_i\|^2. \tag{7.4}
\]
有符号的 \(\beta_i\) 在这里乘的是同一锚的恒等式，无需给负系数乘单侧不等式。

取二次式
\[
 Q(w,u)=T\|w-Z\|^2-\|Z\|^2-\sum_i\beta_i\|d_i\|^2.
\]
存在实系数多项式 \(l(z)=\sum_{k=0}^m l_kz^k\) 和实对称 \(m\times m\) 矩阵 \(P\)，使
\[
 Q(w,u)=\|l_0w+\textstyle\sum_{k=1}^m l_ku_k\|^2+
              \langle u^+,P u^+\rangle-\langle u,P u\rangle. \tag{7.5}
\]
其中 \(P\) 与单位矩阵作张量积作用于向量。为证此式，把 \(Q\) 的实对称系数矩阵在 \((1,z,\ldots,z^m)\) 上作 Hermite 二次型，所得为单位圆上的非负实对称 Laurent 多项式 \(q(z)=|1-B(z)|^2(T-R(z))\)。其平方分解可直接构造。若 \(q\equiv0\) 则取 \(l=0\)。否则取实际次数 \(d\)，\(z^dq(z)\) 的根按倒数、复共轭配对，单位圆根因非负而为偶重。取圆内根及一半圆上根，得到共轭封闭的 \(d\) 个根。对应的实多项式适当乘正数即有 \(q(z)=|l(z)|^2\)，因为两边乘 \(z^d\) 后同根同重，在任意非零值处比为正常数。常数多项式直接取平方根。

因此 \(Q\) 的系数矩阵减去 \(ll^\top\) 所得 \(C\) 每条对角线上的系数和都为零。用从零开始的下标，取
\(P_{ij}=\sum_{k=0}^{\min(i,j)} C_{i-k,j-k}\ (0\le i,j<m)\)。
相邻项相减还原 \(C\)，末行末列由对角线和为零得到，故 (7.5) 成立。

置 \(E_s=L_s+\langle u,Pu\rangle\)，\(r_l=l_0w+\sum l_ku_k\)。由 (7.2)、(7.4)、(7.5) 得
\[
 \Delta E_s\le -(a-T)\|G_j\|^2-\|r_l\|^2. \tag{7.6}
\]
为了核实非负性，对任意历史人为令后续 \(G=0\)。此时 (7.4)–(7.6) 自动成立，速度按稳定伴随矩阵几何衰减，各位置趋于同一点。定义
\[
 \xi_j=(x_j-\sum_l b_l x_{j-l})/c,\qquad
 \xi_{j+1}=\xi_j-G_j/c .
\]
故虚拟序列的极限恰为初始 \(\xi_j\)，从而 \(E_s\ge c\|\xi_j-s\|^2\)。展开可见 \(E_s-c\|\xi_j-s\|^2\) 与 \(s\) 无关，只是速度的非负二次型。对常历史，初值为 \(c\|x_0-s\|^2\)。累加 (7.6)，利用 \(G_j/\lambda\in F(y_j)\)，即得 (7.3) 的上界。

**最近锚的确切位置。** 对任意非空闭 \(S\subseteq\operatorname{zer}F\) 定义 \(E_S=\min_{s\in S}E_s\)。只要在每一步有一个 \(s_j\in P_S(\xi_j)\) 满足 (7.2)，同一估计给
\[
 \Delta E_S\le -(a-T)\|G_j\|^2-\|r_l\|^2
 -c\big(\|\xi_{j+1}-s_j\|^2-d_S(\xi_{j+1})^2\big).\tag{7.7}
\]
括号非负，在从 \(\xi_j\) 到 \(\xi_{j+1}\) 的实际弦上至少为该弦的单位参数强凹系数。这一式只读取一条合成弦。若只在 \(q_j\in P_S(x_j)\) 核实 (7.2)，仍可用 \(q_j\) 展开 \(E_{q_j}\)，但 (7.7) 要改成同锚 \(q_j\) 的新点扣减，再加
\(c(\|\xi_j-q_j\|^2-d_S(\xi_j)^2)\)。这给出可估计的转锚代价。正权法在原当前位置用支撑配权可免此项，并能读取多条弦。两种估计适用的最近锚不同。

#### 常历史下最佳迭代常数的下界

记 \(z\ne1,\ |z|=1,\ \delta=(z-1)(1-B(z))\)。复数视为平面向量。将 \(x_j=z^{-j}\) 代入 (7.4)，同锚取 \(s=0\)，各历史范数不变，\(G_j=\delta y_j\)。于是
\[
 R(z)=1+2\operatorname{Re}(1/\delta).\tag{7.8}
\]
先核实 \(T>-1\)，以便使用预解插值。函数
\[
 \frac1{(z-1)(1-B(z))}-\frac1{c(z-1)}
\]
在闭盘邻域内可去奇并解析。其圆周均值等于在零处的值 \(-1+1/c\)，而圆周上 \(\operatorname{Re}(1/(z-1))=-1/2\)（除去一点）。故 \(R\) 的均值为 \(-1+1/c>-1\)。

先取 \(T\le a\le1\)。固定 \(z\ne1\) 使 \(R(z)\) 任意接近 \(T\)，并固定 \(\varepsilon>0\)。设
\[
 D^2=(a-R(z)+\varepsilon)/c,\qquad D>0 .
\]
令 \(L\) 为足够大的正整数，独立于 \(N>m\)。在 \(\mathbb C\times\mathbb R\) 中规定常历史，随后设计
\[
 x_j=(z^{-j}/|\delta|,X_j)\quad (0\le j\le N),\qquad X_0=D\sqrt{N+L}.
\]
末个实坐标 \(X_j\) 通过 (7.1) 递推，给定修正的最后分量
\[
 G_j^{\rm r}=\begin{cases}
 2,&0\le j<m,\\
 cD/(2\sqrt{N+L-j-1}),&m\le j<N.
 \end{cases} \tag{7.9}
\]
前 \(m\) 步有 \(\|G_j\|\ge2\)，以后旋转分量为 \(\delta z^{-j-1}/|\delta|\)，故 \(\|G_j\|\ge1\)。

对所有 \(0\le n\le N\) 一致有
\[
 X_n=D\sqrt{N+L-n}+O(1),\tag{7.10}
\]
常数可依赖 \(\beta,z,a,\varepsilon,m\)，与 \(L,N,n\) 无关。事实上实速度以零开始，在稳定线性递推下受 (7.9) 一致有界的外力，故也一致有界。于是 \(X_n-\xi_n^{\rm r}=O(1)\)。又 \(\xi_n^{\rm r}=X_0-c^{-1}\sum_{j<n}G_j^{\rm r}\)。用单调函数 \(t^{-1/2}\) 在相邻整数间的积分上下界，和式中后段与 \(cD(\sqrt{N+L}-\sqrt{N+L-n})\) 相差有界量，前 \(m\) 项的修正也有界，得 (7.10)。

检验单锚条件 \(s=0\)。对 \(m\le j<N\)，旋转部分给
\(2\langle G_j^{\rm rot},y_j^{\rm rot}\rangle-(a-1)\|G_j^{\rm rot}\|^2=R(z)-a\)。
末个实坐标的贡献由 (7.9)–(7.10) 至少为 \(cD^2-O(L^{-1/2})\)，故合计严格为正。对 \(0\le j<m\)，旋转部分有固定界，末个实坐标的贡献至少为 \(4X_{j+1}\)，由增大 \(L\) 也使合计严格为正。这同时确保每个 \(\|G_j\|>1\)。

**实现为一个完整的闭图算子。** 保持历史及旋转分量不动，对 \(X_1,\ldots,X_N\) 作任意小扰动，按 (7.1) 重算 \(p_j,G_j\)。有限个严格不等式保留，可避开有限个真超平面使全部 \(X_j\ (j\ge1)\) 两两不同。所有 \(y_j\) 的旋转分量等模非零，故各位于不同正射线上。若 \(1+\sum_i\beta_i\ne0\)，还可使 \(p_j\) 两两不同，因为对 \(j>i\)，\(p_j-p_i\) 的实坐标中 \(X_j\) 的系数为 \(1+\sum\beta_i\)。输入不可能为零，否则 (7.2) 的严格形式与 \(a>-1\) 矛盾。

先设 \(1+\sum_i\beta_i\ne0\)。取 \(p_j\) 周围互不相交且避开零点的闭小球，使
\[
 \Psi(p,y)=2\langle p-y,p\rangle-(1+a)\|p-y\|^2
\]
在第 \(j\) 个小球满足 \(\Psi(p,y_j)>0\)。球内取 \(J(p)=(1-\|p-p_j\|/r_j)y_j\)，\(r_j\) 为球半径。球外取 \(J=0\)。函数 \(\Psi\) 对第二自变量凹，\(\Psi(p,0)=(1-a)\|p\|^2\ge0\)，故全域有 \(\Psi(p,J(p))\ge0\)，且 \(J(p)\ne0\) 时严格。有限个这样的截断锥函数之和全局 Lipschitz。令
\[
 \operatorname{gra} F=\{(J(p),(p-J(p))/\lambda):p\in\mathbb R^3\}.
\]
输入可由图点 \((y,g)\) 恢复为 \(p=y+\lambda g\)，故图闭且完整预解恰为 \(J\)。由严格性及 \(J(0)=0\)，唯一零点为零。每个 \(y_j\) 只有原输入 \(p_j\) 能产生，故 \(F(y_j)=\{G_j/\lambda\}\)。若 \(1+\sum_i\beta_i=0\)，不要求预解单值时，直接取图 \(\{0\}\times\mathbb R^3\) 与有限点 \((y_j,G_j/\lambda)\) 的并，亦满足全部所述条件。

以上给出合法的完整轨道前缀，其上
\[
 \frac{\lambda^2 N\min_{j<N}d(0,F(y_j))^2}{\|x_0\|^2}
 \ge\frac{N}{D^2(N+L)+|\delta|^{-2}}.
\]
先令 \(N\to\infty\)，再令 \(R(z)\to T,\ \varepsilon\downarrow0\)，得到正区间最优系数和 \(a=T\) 时的不可能性。当 \(a<T\le1\)，沿用 \(a'=T\) 的反例即可。若 \(T>1\)，取 \(R(z)>a\) 的频率，对以上构造改取任意 \(D>0\)，末个实坐标无须支付亏损，正性仍成立。此时若 \(a\le-1\)，改用任意 \(a'\in(-1,1]\) 且 \(a'\ge a\) 和 \(R(z)>a'\) 即可。令 \(D\downarrow0\) 得无界。证毕。

**有符号实例。** 取 \(\beta_1=3/4,\beta_2=-1/4\)，故 \(Z=\frac12 u_1-\frac14 u_2\)。\(1-B(z)=1-z/2+z^2/4\) 的两根模为 \(2\)。对 \(x=\operatorname{Re}z\)，
\[
 R=\frac{9-12x}{13-20x+16x^2},\quad
 x_*=(3-\sqrt7)/4,\qquad T=(1+2\sqrt7)/9.
\]
分母在 \([-1,1]\) 正，\(T(13-20x+16x^2)-(9-12x)=16T(x-x_*)^2\)，故极值在非零频率。允许 \(0\le\rho/\lambda<(4-\sqrt7)/9\)。[Iyiola–Shehu，arXiv:2207.09668，式 (16)–(17)、Algorithm 1、Theorem 3.2](https://arxiv.org/pdf/2207.09668) 取极大单调算子，使用相邻速度系数 \(0\le\theta<1/3,\ (3\theta-1)/(3+4\theta)<\delta\le0\)，得到弱收敛。本例 \((\theta,\delta)=(1/2,-1/4)\) 不在该区间。本文比较的是同一递推参数及真残差保证，不声称整个符号族或所有收敛结论均首次出现。

在有限维、零集非空、每步有输出、图闭、(7.2) 对所有零锚成立且 \(a>T\) 时，还可得到点收敛。由 (7.3) 或 (7.6) 得 \(G_j\to0\)，稳定速度递推给 \(u\to0\)。固定任一零锚，(7.6) 使 \(\xi_j\) 有界，故 \(x_j\) 有界。由闭图性任一聚点为零点。以此聚点作锚，\(E_s\) 非增且沿聚点子列趋零，故 \(\xi_j\) 和 \(x_j\) 都趋于此点。这里的有界性和聚点提取使用有限维。


### 7.2 符号复算

在仓库根目录执行
~~~sh
python3 research/code/multidimensional_mdph/pressure_test/verify.py
~~~
Python 3.12.16、SymPy 1.14.0，无随机采样或浮点误差。双滞后例的谱因子为 \(l(z)=\sqrt{T}(1-2x_*z+z^2)/2\)。式 (7.5) 中的矩阵与中心化后的余量矩阵分别为
\[
 P=\tfrac1{24}\begin{pmatrix}2+4\sqrt7&-5-\sqrt7\\-5-\sqrt7&-4+\sqrt7\end{pmatrix},
 \qquad
 V=\tfrac1{24}\begin{pmatrix}4\sqrt7-6&3-\sqrt7\\3-\sqrt7&\sqrt7\end{pmatrix}.
\]
程序逐个系数核对极值、谱因子与望远镜恒等式。\(\det P<0\)，但 \(E_s=c\|\xi_j-s\|^2+\langle u,Vu\rangle\)，\(V_{11}>0,\det V=1/48\)。脚本另核两点全锚范围例，不参与本定理证明。有限符号核验不承担一般维数证明。

## 8 四参数ADMM的曲率与路径分离

<a id="admm-four"></a>

在一个带线性等式约束的非凸能量拟合模型上，四个松弛量独立偏离 \(1\) 的全椭球局部单步降距半径恰为 \(7/25\)。当偏差放宽为 \(3/10\) 时，固定任一块为 \(1\) 而放开其余三块仍可收敛，同时放开四块却可在有限步内离开小管。更强地，两组选参过程的任意三个坐标具有相同的全过程分布，一组逐路径收敛，另一组从同一开初值族出发以至少 \(1/8\) 的概率离管。四块指同一等式约束的四组物理坐标，原问题只有两个待最小化的变量。下文区分全椭球上的锐门与真四维曲率证书所用的开角域。

### 8.1 原始近端与真残差

令 \(u,v,d\in(\mathbb R^m)^4,\ m\ge2\)，\(P=\mathbf1\mathbf1^\top/4\otimes I_m,\ Q=I-P,\ H=Q-P\)。置
\[
 A=aH,\quad F=I-A,\quad B=I+A,\quad 0<a,\eta<1,\qquad
 f(v)=\tfrac12v^\top Av,\quad
 g(u)=\tfrac{\eta}{4}(u^\top Fu-1)^2-f(u).
\]
考虑 \(\min\{g(u)+f(v):u=v\}\)。消去约束的目标 \(\Phi(v)=\eta(v^\top Fv-1)^2/4\) 的极小集是椭球 \(S_v=\{v:v^\top Fv=1\}\)，驻点集另含 \(0\)。\(A\) 的每个非对角块都等于 \(-aI_m/2\)。即使作可逆线性变换，目标的四次项也不能分成两个独立非零子空间的函数和。事实上，沿任意非零 \(x,y\)，\(\Phi(tx+ly)\) 中 \(t^2l^2\) 的系数为 \(\eta[(x^\top Fx)(y^\top Fy)+2(x^\top Fy)^2]/2>0\)。

罚参数取 \(1\)。给任意输入 \((v,d)\)、任意 \(\lambda\in(0,2)^4\)，写 \(\Lambda=\operatorname{diag}(\lambda_i)\otimes I_m\)，执行
\[
 u=\operatorname{prox}_g(v-d),\qquad
 b=v+\Lambda(u-v),\qquad
 v^+=\operatorname{prox}_f(b+d),\qquad d^+=d+b-v^+ . \tag{8.1}
\]
这里 \(\operatorname{prox}_j(t)\) 最小化 \(j(x)+\|x-t\|^2/2\)。松弛量在第二次近端和乘子更新中共同作用。等参时即通常的松弛 ADMM。两次近端的 Hessian 分别为
\[
 (1-\eta+\eta u^\top Fu)F+2\eta Fuu^\top F\succeq(1-\eta)F\succ0,\qquad B\succ0.
\]
因此两个近端子问题对每个输入各有唯一全局极小点。给 \(t=v-d\)，令 \(l=\|F^{-1/2}t\|\)，\(\rho\ge0\) 是 \(\rho(1-\eta+\eta\rho^2)=l\) 的唯一非负根。则 \(u=F^{-1}t/(1-\eta+\eta\rho^2)\)，包括 \(l=0\) 的情形，且 \(v^+=B^{-1}(b+d),\ d^+=Av^+\)。

从任意 \(v\) 以 \(d=Av\) 初始化即可。一般输入经过一步也落在这张图上，以下局部结论此时从入图后满足所列管条件的输入起算。记
\[
 w=F^{1/2}v,\quad S=\mathbb S^{4m-1},\quad
 r=\|w\|,\quad e=r-1,\quad s=w/r\ (r>0),\quad c=\frac{2\eta}{1+2\eta}.
\]
于是 \(l=r\)，在 \(r>0\) 时 \(u=\rho v/r\)。固定正定度量 \(F\) 下 \(v\) 到 \(S_v\) 的距离恰为 \(d_S(w)=|e|\)，在 \(r>1/2\) 时也等于到完整驻点集的距离。以 \(\mathbf e_i\) 表示 \(\mathbb R^4\) 中的第 \(i\) 个标准基向量，定义
\[
 T_\lambda=F^{1/2}B^{-1}\Lambda F^{-1/2},\qquad
 C_s=[cT_{\mathbf e_i}s]_{i=1}^4,\qquad \alpha_s=C_s^\top s,\qquad
 \phi=\frac{r-\rho}{ce}
     =\frac{\eta\rho(\rho+1)}{c[1+\eta\rho(\rho+1)]}.
\]
第二个等式在 \(e=0\) 定义 \(\phi=1\)。由 (8.1) 得
\[
 \Delta u=u-v=-(r-\rho)F^{-1/2}s,\quad
 \Delta v=v^+-v=B^{-1}\Lambda\Delta u,\qquad
 w^+=w-e\phi C_s\lambda . \tag{8.2}
\]
在 \(r=0\) 时两原变量与乘子均为零。因 \(\Lambda\) 可逆，(8.1) 的固定输入恰为 \(v\in S_v\cup\{0\},d=Av\)。若记 \(z=Bv\)，则 \(v=\operatorname{prox}_f(z),u=\operatorname{prox}_g(2v-z),z^+=z+\Lambda(u-v)\)，这也给出了同一迭代与 Douglas–Rachford 分裂的精确连接。

欧氏原变量驻点残差为 \(\|\nabla\Phi(v)\|=\eta|r^2-1|\,r\|F^{1/2}s\|\)。本步实际输出三元组的完整 KKT 残差为
\[
 \begin{aligned}
 R(u,v^+,d^+)
 &=\|(\nabla g(u)+d^+,\,Av^+-d^+,\,u-v^+)\|\\
 &=\|((\Lambda-I)\Delta u-\Delta v,\,0,\,\Delta u-\Delta v)\|. \tag{8.3}
 \end{aligned}
\]
式 (8.3) 由两个原始近端的一阶条件直接得到。取第一块与第三块之差给 \(R\ge\|(2I-\Lambda)\Delta u\|/\sqrt2\)。因此在任一紧参数集 \(L\subset(0,2)^4\) 的薄管内，这两个真残差均与 \(|e|\) 一致同阶。

### 8.2 锐门及四块同时变化的必要性

**定理8.1。** 对任一非空紧集 \(L\subset(0,2)^4\)，存在 \(0<q<1,\ h>0\)，使全部图上输入 \(|e|\le h\) 和全部 \(\lambda\in L\) 均有 \(d_S(w^+)\le q|e|\)，当且仅当
\[
 \boxed{\quad 0\prec c(\Lambda-A\Lambda A)\prec2(1-a^2)B\qquad(\lambda\in L).\quad} \tag{8.4}
\]
若式 (8.4) 成立，从上述薄管内出发的允许松弛量可依历史切换。每条路径均有有限长度，两原变量收敛至同一极小点，乘子收敛至对应 KKT 乘子，两真残差几何衰减。

**证明。** 由 (8.2) 展开 \((r^+)^2-1\) 得
\[
 \frac{r^+-1}{e}=
 \frac{r+1-2r\phi\alpha_s^\top\lambda+e\phi^2\|C_s\lambda\|^2}{r^++1}
 \ \longrightarrow\ 1-\alpha_s^\top\lambda . \tag{8.5}
\]
极限在单位球面与紧集 \(L\) 上一致。因此锐门是 \(0\prec c\,\operatorname{sym}T_\lambda\prec2I\)，其中 \(\operatorname{sym}T=(T+T^\top)/2\)。用 \(BF^{1/2}\) 合同变换，利用 \(\operatorname{sym}(F\Lambda B)=\Lambda-A\Lambda A,\ B^2F=(1-a^2)B\)，得 (8.4)。反向可取任意 \(\max_L\|I-c\,\operatorname{sym}T_\lambda\|<q<1\) 并缩管。从每个有限前缀的末点再用一次 (8.5)，归纳得 \(|e_j|\le q^j|e_0|\)，留管与下一步可解性同时成立。由 (8.2) 得 \(\|w^+-w\|\le C|e|\)，级数收敛，极限在 \(S\)。再用 \(v=F^{-1/2}w,\ d=Av\)、(8.2)–(8.3) 即证。

**下门的标量等价式。** 写 \(\overline b=\sum_{i=1}^4 b_i/4\)。则
\[
 \Lambda-A\Lambda A\succ0
 \quad\Longleftrightarrow\quad
 \overline\lambda\;\overline{\lambda^{-1}}<
 \frac{(1+a^2)^2}{4a^2}. \tag{8.6}
\]
确实，左端等价于 \(a\|\Lambda^{1/2}H\Lambda^{-1/2}\|<1\)。去掉张量因子，令 \(p=\mathbf1/2,\ x=\Lambda^{1/2}p,\ y=\Lambda^{-1/2}p\)，则反射矩阵为 \(I-2xy^\top,\ x^\top y=1\)。除去恒等作用的正交补，在包含 \(x,y\) 的二维平面上，两奇异值之积为 \(1\)，平方和为 \(4\|x\|^2\|y\|^2-2\)，故最大奇异值为 \(t+\sqrt{t^2-1}\)，其中 \(t=\sqrt{\overline\lambda\,\overline{\lambda^{-1}}}\)。这也包含 \(x,y\) 共线的情形，解不等式即 (8.6)。

**以下取 \(a=3/4,\ \eta=1/4,\ c=1/3\)。** 当 \(\|\lambda-\mathbf1\|_\infty\le1/3\) 时上门自动成立。令 \(\Lambda=I+D,\ \|D\|\le1/3\)，有
\[
 \frac{\Lambda-A\Lambda A}{1-a^2}
 =I+PDP+QDQ+\tfrac{25}{7}(PDQ+QDP).
\]
从 \(6B\) 减去右端，两个对角块分别下界为 \(1/2-1/3,\ 19/2-1/3\)，非对角块范数至多 \(25/21\)，而 \((1/6)(55/6)>(25/21)^2\)。

下门右端为 \(625/576\)。若 \(1-\delta\le\lambda_i\le1+\delta,\ 0\le\delta<1\)，则逐项有 \(\lambda_i+(1-\delta^2)/\lambda_i\le2\)。取均值和算术几何均值不等式得
\(\overline\lambda\,\overline{\lambda^{-1}}\le1/(1-\delta^2)\)，两高两低取等。故全盒存在一致 \(q<1\) 的局部单步降距界当且仅当 \(\delta<7/25\)。等号处无一致严格线性单步界。

取 \(\delta=3/10\)，固定任一坐标为 \(1\)，其余三坐标自由。矩阵门 (8.4) 仿射，只查顶点即可。若三坐标中有 \(k=0,1,2,3\) 个为 \(1+\delta\)，其余为 \(1-\delta\)，则 (8.6) 左端为
\[
 \frac{[4+(2k-3)\delta][1+k/(1+\delta)+(3-k)/(1-\delta)]}{16},
\]
四值的最大值 \(15577/14560\) 严格小于 \(625/576\)。四个三维截面可共同取 \(q,h\)，每步固定哪一块亦可变化。整个四维盒却包含下述严格扩张的参数。

### 8.3 三重边际完全相同的两组随机过程

**定理8.2。** 从 \(\{-1,1\}^4\) 中按 \(\prod_i\varepsilon_i=-1\) 或 \(+1\) 条件均匀抽取一次，往后保持该符号，设
\[
 \lambda_{i,j}=1+\tfrac3{10}\varepsilon_i+\xi_{i,j},\qquad j\ge0.
 \tag{8.7}
\]
可取全部 \(\xi=0\)，也可取各时各块独立、与符号独立的 \([-10^{-4},10^{-4}]\) 均匀变量。两律任取三个固定坐标，其**整个时间过程**同分布。以下以符号积为负、为正分别称为负积律、正积律。相同的是任意三组固定坐标的联合过程分布，并非任意三维线性投影。初值族的开性在原变量 \(v\) 中理解，乘子初始化为 \(d=Av\)。负积律的每条实现均从全椭球充分薄的管内收敛。正积律从下文同一开初态族出发，以至少 \(1/8\) 的概率有限步离开指定小管。离管之后的行为不在结论内。

**证明。** 指定任三个符号后，第四个唯一确定，故两律的这三个符号都均匀独立。相同的冻结和扰动构造给全过程同分布。每一时刻的协方差是 \((9/100+\operatorname{Var}\xi_{1,j})I_4\)。若符号积为负，则一高三低或三高一低，未扰动时 (8.6) 左端等于 \((1-\delta^2/4)/(1-\delta^2)=391/364\)。加扰动后该值至多乘 \(7001/6999\)，仍低于 \(625/576\)。上门仍自动成立，故定理8.1 适用。

仍取 \(\delta=3/10\)。令 \(E=\operatorname{diag}(1,1,-1,-1)\otimes I_m\)，\(m_0=\mathbf1\otimes e_x/2\)，其中 \(e_x,e_y\) 为块内两个正交单位向量，\(t=Em_0\)。取坏符号 \(\varepsilon_*=(1,1,-1,-1)\)，即未扰动时 \(\Lambda=I+\delta E\)。限制在 \(\operatorname{span}\{m_0,t\}\) 上，在正交基 \((m_0,t)\) 下
\[
 T_\lambda=
 \begin{pmatrix}4&4\sqrt7\,\delta\\4\delta/(7\sqrt7)&4/7\end{pmatrix},
 \qquad
 s_*=(m_0-\sqrt7\,t)/\sqrt8,\qquad
 \alpha_{s_*}^\top\lambda=\tfrac13(1-25\delta/7)=-1/42 .
\]
因此 (8.5) 的极限距比是 \(43/42\)。为了在同一个离管例上得到真正四维的正定证书，改取
\[
 \widehat v_i=\frac{(1-7\varepsilon_{*,i})e_x+e_y/4}{\sqrt{903}/4},
 \qquad \widehat s=F^{1/2}\widehat v .\tag{8.8}
\]
有 \(\|\widehat s\|=1\)，两个块内方向的平方权重为 \(128/129,1/129\)，故 \(\alpha_{\widehat s}^\top\lambda=(128/129)(-1/42)+(1/129)(4/3)=-4/301\)。扰动至多改动 \(4\sqrt7\,10^{-4}/3<4\cdot10^{-4}\)。由 (8.5) 的一致性，存在 \(b_0,h_0>0\)，使 \(\|s-\widehat s\|<b_0,\ 0<|e|<h_0\) 内的每个坏符号实现均有 \(|e^+|\ge1.01|e|\)。

缩小 \(h_0\) 至负积律的收缩管内。由 (8.2) 可取统一常数 \(C\) 使 \(\|s^+-s\|\le C|e|\)。再取 \(101Ch_0<b_0/2\)。从 \(\|s-\widehat s\|<b_0/2,\ 0<|e|<h_0\) 起，每一未离管前缀的输入 \(|e_j|\) 之和至多为 \(101h_0\)，这是把增长下界倒过来求几何和。故角向不能先出界，而径向必在有限步到达 \(|e|\ge h_0\)。坏符号在正积律下概率 \(1/8\)。对负积律若还要求留在这一角域，再把起始管宽缩至 \(C|e_0|/(1-q)<b_0/2\)，与坏符号使用同一开初值族。证毕。

这里的概率陈述依赖跨时间冻结的符号。若逐步重新独立抽符号，三重边际仍相同，但上面的 \(1/8\) 不是由相同证明得到的长期离管概率。

### 8.4 同窗曲率与全环退化边界

令 \(G_s=C_s^\top C_s,\ U_s=G_s-\alpha_s\alpha_s^\top\)，每步用 \(V=-e\phi C_s\) 及统一凸窗 \(\Omega=[0,2]^4\)，目标始终为 \(S\)。在 \(U_s\succ0\) 的任一紧角域上，充分小的 \(h=|e|\) 给出同一步全部参数共享的证书
\[
 K=e^2\phi^2(U_s-40hG_s),\qquad
 d_S(w^+)^2\le e^2[(1-\phi\alpha_s^\top\lambda)^2+
              40h\phi^2\|C_s\lambda\|^2].\tag{8.9}
\]
非驻定步有 \(K\succ0\)，\(e=0\) 时 \(V=K=0\)。事实上，\(\|C_s\|\le4\sqrt7/3<4,\ \|C_s\tau\|\le(4\sqrt7/3)\|\tau\|_\infty\le8\) 对全窗成立。若 \(h\le1/100\)，由 \(|\rho-1|\le4h/3\) 及 \(\phi=3\rho(\rho+1)/[\rho(\rho+1)+4]\) 得 \(|\phi-1|\le3h\)。窗内每个 \(z=w+V\tau\) 满足 \(\|z-s\|\le10h\)。于是
\[
 -\tfrac12\nabla^2_\tau H_{w,V}
 =V^\top\frac{I-\widehat z\widehat z^\top}{\|z\|}V
 \succeq V^\top(I-ss^\top-40hI)V=K,
 \qquad \widehat z=z/\|z\|.
\]
这里两单位向量投影之差的范数至多为其向量差范数，\(\|\widehat z-s\|\le20h,\ |1/\|z\|-1|\le 10h/(1-10h)\)。用式 (2.1) 即得 (8.9)。故在开角域内，定理8.1 的充分性及定理8.2 的收缩侧亦由同一四维矩阵直接得到。

在 (8.8) 处，四个 \(\widehat v_i\) 均非零，故 \(C_{\widehat s}\) 列满秩。若 \(\widehat s\in\operatorname{ran}C_{\widehat s}\)，则 \(B\widehat v\) 每一块平行于 \(\widehat v_i\)。但 \(B\widehat v=(1+a)\widehat v-2aP\widehat v\)，这些块与其非零均值不平行，矛盾。故 \(U_{\widehat s}\succ0\)，可预先把定理8.2 的整个闭角域取在这一开集中。

在 \(s_*\) 处则相反，四块共线，\(s_*\in\operatorname{ran}C_{s_*}\)。非驻定时每个 \(w+V\tau\) 仍在同一四维列空间，球面投影导数的径向核在窗内张成该空间，故任何统一 PSD 证书均为零。全椭球锐门使用 (8.5) 的精确径向式，也可逐条实际弦用一维证书。不能将 (8.9) 的正定性外推至全椭球。任意方向的最优一维信息仍可逐弦支配本文的支撑估计。

### 8.5 两个严格的证书比较

**任意固定正定度量的零曲率支撑。** 取较小的全盒 \(\delta=1/4<7/25\)。即使允许在 \(w\) 上任选一个与步数、输入及参数无关的正定度量 \(N\)，再用该度量下的最近锚 \(p_N\in S\)，也不能在全管上由
\(d_{S,N}(w^+)^2\le\|w^+-p_N\|_N^2\)
统一保证非增。

事实上，固定 \(s\) 令 \(e\to0\)。与锚 \(s\) 比较先得 \(w-p_N=O(|e|)\)，一阶最优性给 \(N(w-p_N)\) 平行于 \(p_N\)，且 \(s^\top(w-p_N)=e+O(e^2)\)。故
\[
 \frac{w-p_N}{e}\longrightarrow
 \frac{N^{-1}s}{s^\top N^{-1}s}.
\]
写 \(g_s=C_s\lambda\)。由 (8.2) 展开同锚上界，要使其不增，必要条件为
\[
 (g_s^\top Ng_s)(s^\top N^{-1}s)\le2s^\top g_s
 \quad\Longleftrightarrow\quad
 (g_s^\top Ng_s)ss^\top\preceq2(s^\top g_s)N . \tag{8.10}
\]
右式对 \(N\) 线性。若某个 \(N\) 在所有 \(s,\lambda\) 上满足 (8.10)，按四块置换和所有块同时进行的块内带符号坐标置换作共轭平均，仍满足 (8.10)。块内平均把各小矩阵化为标量矩阵，块间平均使对角块相等、非对角块相等，故可取 \(N=xP+yQ,\ x,y>0\)。

在定理8.2 的 \(s_*\) 及 \(\Lambda=I+E/4\) 处，\(s_*,T_\lambda s_*\) 在 \(m_0,t\) 上的分量乘积为 \(-3/8,27/56\)。由 Cauchy 不等式，(8.10) 左端至少为
\[
 \bigl((3/8+27/56)/3\bigr)^2=4/49>1/14=2s_*^\top g_{s_*},
\]
矛盾。这里仅排除固定正定度量中的同锚零曲率支撑。定理8.1 在该点取代它的是实际弦的径向估计。

**共同支撑中秩四与秩至多三的分离。** 这里比较同一组原物理列 \(V\)、同一整窗 \([0,2]^4\) 和一次从 \(0\) 到各参数的单侧支撑。取 \(m=2\)，
\[
 v_\circ=\tfrac13((-1,1),(1,-1),(2,0),(2,0)),\quad
 s_\circ=F^{1/2}v_\circ,\qquad
 \alpha_{s_\circ}=\tfrac1{189}(-46,50,100,100)^\top .
\]
直接代入 (8.2) 得 \(\|s_\circ\|=1\)，且
\[
 U:=U_{s_\circ}=\frac1{35721}
 \begin{pmatrix}
 4112&-3856&-1556&-1556\\
 -3856&3728&1156&1156\\
 -1556&1156&2456&2312\\
 -1556&1156&2312&2456
 \end{pmatrix}\succ I/2000 .
\]
所有归一化列 \(C_s\) 的法向读数均非零，所有六个两两交叉项均非零。写
\[
 X_0=\frac1{250}
 \begin{pmatrix}
 250&250&250&125\\130&30&30&401\\25&75&25&401\\25&25&75&401
 \end{pmatrix},\quad
 b_*=\tfrac{63}{68}\mathbf1,\quad
 \epsilon=10^{-5},\quad X=(1-\epsilon)X_0+\epsilon b_*\mathbf1^\top.
\]
参数集 \(L_*\) 是 \(b_*\) 与 \(X\) 四列的凸包，含四维内点，因为
\(\det(X_0-b_*\mathbf1^\top)=-567/10625\ne0\)。由
\(\alpha_{s_\circ}^\top X_0=(0,0,0,2),\ \alpha_{s_\circ}^\top b_*=1\)，对 \(L_*\) 的所有点都满足
\(\epsilon\le\alpha_{s_\circ}^\top\lambda\le2-\epsilon\)。由连续性，在 \(s_\circ\) 的某闭角邻域及足够小的管内，(8.9) 对同一步所有 \(\lambda\in L_*\) 给出统一 \(q<1\)。缩小初始角域和管宽，使 \(C|e_0|/(1-q)\) 小于角向余量，逐个有限前缀应用 (8.9)，得每步留域、有限长度、原变量恢复与真残差几何衰减。

反设存在 \(s\to s_\circ,\ e\to0,\ e\ne0\) 的序列，其每一步都能找一个共同 \(\operatorname{rank}K'\le3\) 证书，使单侧支撑在全部四个列参数上均保证距离不增。由内点 Hessian 界趋向窗的顶点 \(0\)，得
\[
 0\preceq K'/(e^2\phi^2)\preceq U_s/r .
\]
取子列极限 \(D\)，则 \(0\preceq D\preceq U,\ \operatorname{rank}D\le3\)。把四个上界除以 \(e^2\) 再取极限，列 \(x_i=X_{\cdot i}\) 上必须有
\[
 (1-\alpha_{s_\circ}^\top x_i)^2+x_i^\top(U-D)x_i\le1.
\]
相加即 \(\operatorname{tr}X^\top(U-D)X\le4[1-(1-\epsilon)^2]<8/10^5\)。然而
\(X^\top U X\succ I/10^4\)，在 \(X^\top D X\) 的单位核向量上已丢失超过 \(1/10^4\)。矛盾。两个严格矩阵界可直接对所列整数矩阵消元，文末脚本逐个核对顺序主子式。这说明缩小角域和管宽后，非驻定输入上所有秩至多三的共同证书均失败。该结论在可逆换基下不变。

再取第四列 \(x_4\)。即使乐观地将四个独立轴向二阶上限全部放在对角线上，省去交叉项，也会增加
\(x_4^\top(U-\operatorname{diag}(U_{ii}))x_4>0.35\)
的极限平方距比上界，远大于允许余量 \(1-(1-\epsilon)^2\)。这是固定物理列上的分离。不声称同一结论适用于每个参数单独换证书、按实际弦分别取最优一维曲率或改用其他势。

### 8.6 等参全局边界及一手比较

若 \(\Lambda=\ell I,\ 0<\ell<2\)，则 \(T_\lambda=\ell B^{-1}\)。由 (8.4) 得全椭球局部严格单步门为 \(0<\ell<3/2\)。对同一模型，**所有初值收敛至某个驻点**的精确范围是 \(0<\ell\le1/2\)。这允许任意初始乘子，因为一步后必有 \(d^+=Av^+\)。从该图上开始，若 \(r>1\) 且 \(\ell\le1/2\)，则 \(0<1-\rho/r<1\)，故 \(I-\ell(1-\rho/r)B^{-1}\) 的范数严格小于 \(1\)，即 \(r^+<r\)。若 \(0<r<1\)，有
\[
 r<r^+\le r+2(\rho-r)=2\rho-r=(5\rho-\rho^3)/4<1 .
\]
最后的多项式在 \([0,1]\) 上严格递增。由紧性，离开 \(0,1\) 的紧半径区间上相应严格差有一致正下界。因此半径若未命中零点，终将进入定理8.1 的薄管并收敛至极小点。命中零点则停在另一个驻点。例如 \(\ell=1/2,\ w\in\operatorname{ran}P,\ r=2\sqrt5\) 时，\(\rho=\sqrt5\)，一步得到 \(w^+=0\)，故不能将全初值结论加强为收敛到极小点。若 \(\ell>1/2\)，取 \(w\in\operatorname{ran}P\)，该空间不变，\(r\to\infty\) 时
\(r^+/r=|1-4\ell(1-\rho/r)|\to4\ell-1>1\)，所有充分大的这类输入均几何发散。

- [Boyd、Parikh、Chu、Peleato、Eckstein，§3.4.2–3.4.3](https://web.stanford.edu/~boyd/papers/pdf/admm_distr_stats.pdf) 的等式矩阵取 \(I,-I\)，右端为零，罚参数为 \(1\)，其松弛量为 \(\ell\) 时即 (8.1) 的等参支。四块版本仅将两处相同的标量松弛换成 \(\Lambda\)，未改变增广项度量。
- [Themelis–Patrinos，arXiv:1709.05747v4，Theorems 4.1、4.3、4.4](https://arxiv.org/pdf/1709.05747v4) 的 DRS 取 \(\varphi_1=f,\varphi_2=g,\gamma=1\)，两影子分别为 \(v,u\)，状态为 \(z=Bv\)。其光滑项 \(L=3/4,\sigma=-3/4\)，总目标强制且半代数。该步长条件为 \(1<\min\{(2-\ell)/(2\cdot3/4),4/3\}\)，即 \(\ell<1/2\)。上文仅在本模型上补到全局端点并求出更宽的局部界。没有用局部结果替代其一般全局定理。
- [Simões，arXiv:2112.03790v1，式 (4)、Definition III.1、Theorem III.3](https://arxiv.org/pdf/2112.03790v1) 已使用矩阵松弛的固定点迭代。形式上取 \(R(z)=z+2(u-v)\)、松弛矩阵 \(\Lambda/2\) 即得本例。其定理要求闭凸不变域上的非扩张 \(R\) 与受控的矩阵变化。本例完整固定集 \(B(S_v\cup\{0\})\) 非凸。若 \(R\) 在全空间非扩张，则两固定点的中点由三角等号必为固定点，矛盾。任意切换也未假设其矩阵变化条件。

这些比较限定于所列版本和明确的算法输入与假设。矩阵松弛、等参 ADMM 与 DRS 的连接、由法向线性化得到局部判据、奇偶符号的低阶边际性质均不单独作首创主张。

### 8.7 复算

仓库根执行
~~~sh
python3 research/code/multidimensional_mdph/four_dimensional/verify.py
~~~
Python 3.12.16、SymPy 1.14.0，有理数和实根式精确计算，无随机采样和浮点容差。全盒阈值处 16 个顶点中 6 个下门奇异，半径 \(3/10\) 的四组三维截面共 32 个顶点的最大乘积为 \(15577/14560\)，负积律为 \(391/364\)。两坏方向的极限距比为 \(43/42,305/301\)，切向 Gram 秩分别为 \(3,4\)。另核固定度量障碍、单纯形主子式与第四列交叉量，并对 \(\rho=1\pm10^{-8}\) 和 21 个参数顶点组合共 42 次回代原始近端一阶条件、消元式和 KKT 恒等式。有限复算不承担整窗或全程证明。

## 9 有限证书工具与方法的使用边界

要把具体算法接入本框架，先固定目标集合和实际状态中的方向，再写出更新与历史势；原始近端可解性、图值、真残差和同锚条件在此时给出。随后为所用凸窗提供可证明的矩阵强凹性，把各节点的距离系数与可用斜率组成有限模型。第2节的流量消元决定几何部分，原算法的Lipschitz或两点条件支付其余二次型。势非负、末端下界和局部留域仍单独核实。

配套工具以有理数保存节点、Gram、K、零总质量目标及选定最近锚的线性斜率限制。数值求解器只寻找候选；最终上界由标准库有理运算核对非负乘子、全部变量消去及常数。另附同值可行原始表时才标记精确LP最优。不可行需要Farkas证书，无界需要可行基点和正目标衰退方向。程序不检查未知目标的全窗曲率，也不把有限择锚插值升级为完整算子图或oracle插值。

第6.7节给出的实际四列近端边可直接输入工具，其距离部分最优值为 \(-3001/2400\)，相应曲率扣减为 \(881/1440\)。这些数值通过物理距离、完整唯一预解与精确对偶同时实现。工具另外保留三角形、四面体、四维单纯形、缺失斜率及矛盾输入的测试；它们用于核对接口，不代替算法全轨道证明。

固定零锚与最近锚的区别可以在一维中看见。令 \(F(y)=y(1-y)^2\)、\(S=\{0,1\}\)。有 \(F(y)y\ge0\)，且 \((I+F)'\ge2/3\)，故完整预解全域唯一。对 \(1/2<y<1\)，令 \(x=y+F(y)\)，则 \(y<x<1\)，最近锚是一，并有
\[
 \frac{F(y)(y-1)}{|F(y)|^2}=-\frac1{y(1-y)}\xrightarrow[y\uparrow1]{}-\infty,
 \qquad d_S(y)>d_S(x).
\]
因此原有固定锚不等式即使配合唯一预解，也不能直接提供非单点目标的最近锚界。这里需要实际转接估计，不能用统一符号省去。

## 10 结论与后续问题

多维距离轮廓提供了同一目标集合上的联合支撑语言。它对非负权多滞后法把全部旧距离与新点的一次项合并，只留下一个图内积；闭式速度权重和虚拟移位证明处理任意记忆长度。原生PDHG通过两条近端最优性方程接入，有符号历史用中心势与频率分解处理。四参数ADMM在非共线开角域内，用一步的同一秩四证书控制整个参数窗。两组选参律即使任意三坐标的全过程同分布，仍可分别产生逐路径收敛和正概率离管。

证明简化应按同一假设和同一输出逐项判断。OGDA+的混合项支付与Halpern的误差恒等式确实可压缩；CEG+定步长的原证明本已很短；单一球面步直接计算半径也可能更短。本文的实际收益包括已证的定量界、共同多参数证书以及可独立检查的有限势差输出，而不以改写符号的数量衡量价值。

一般弱凸性不提供所需锚条件。任意方向的最优一维曲率仍能逐弦恢复固定矩阵估计；四块模型的正定K也不能外推到所有共线输入。本文没有刻画所有非单调一阶算法的收敛类，未由局部优势推出所有初值的极小点收敛。自然模型中的在线证书取得、变参数与近似调用的统一最优成本，以及更广多块分裂的完整原变量恢复，仍需继续研究。
