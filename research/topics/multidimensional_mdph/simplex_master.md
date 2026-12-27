# 单纯形主不等式与最优有限势差

<a id="simplex-master"></a>

C544-v1。有限维、非空闭解集、同一物理切片和明确凸窗口。单纯形Jensen、单侧支持与流量势定理共用一个公式；有限斜率信息的精确界由可实现距离轮廓的线性规划给出。证明经独立重构，几何恒等式不单独作世界首次主张。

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
这只需逐边加 (1)。当 \(D_i=0\) 时连这个节点的锚也不用求。当 \(D_i\ne0\) 时，同一行合并后只需一个所选最近锚在一个方向上的上界。可以针对该行择最有利的最近锚。除非固定解也是该行的最近锚，或另有显式转接估计，否则不能直接代入固定解条件；锚本身可以位于切片之外。若 \(E_j\ge0\)，逐步有右端 \(\le-\eta_j R_j^2,\ \eta_j>0\)，则 \(\min_{j<N}R_j^2\le E_0/\sum_{j<N}\eta_j\)。若另有 \(\eta_jR_j^2\ge c E_j,\ 0<c\le1\)，则 \(E_j\le(1-c)^j E_0\)。这里 \(R_j\) 的身份须由具体算法给出，完整算子残差为 \(d(0,F(x))\)。若某一步用单个 \(v\in F(x)\)，只有 \(d(0,F(x))\le\|v\|\) 自动成立。留域、输入覆盖和分支选择仍须逐算法证明。

<a id="m2"></a>
## M2　有限势差的最优界及实际距离实现

先约去退化。只在 \(L=\operatorname{span}(\Omega-\Omega)\) 上比较二次型。对 \(d\in L\cap\ker V\)，在相对内点沿 \(\pm d\) 取短线，凹性给 \(Q_K(d)=0\)，故 \(Kd=0\)。于是 \(K|_L\) 唯一降到 \(VL\) 上的物理二次型。改用该切片正交坐标并平移基点，以下 \(t\in\mathbb R^r,\ r=\dim VL,\ G=I_r,\ M=I_r-K\)，\(x_t=(t,0)\)。原 \(f\) 与新 \(f\) 只差仿射函数。\(r=0\) 时 \(q\) 常数。

**定理。** 设 \(0<r<n\)，窗有界，有限节点 \(t_i\in\Omega\)。取每点一个最近锚，允许给出联合线性信息 \(Ag\le b\)，其中 \(g=(g_i)_i\)。例如不规定某行，或规定 \(\langle g_i,v_i\rangle\) 的上下界。对 \(\sum_i\lambda_i=0\)，在所有满足这些条件的闭集和所选锚上，
\[
\begin{aligned}
 \sup\sum_i\lambda_i q_i
 &=\sum_i\lambda_iQ_M(t_i)+\sup_{f_i,g_i}\sum_i\lambda_i f_i,\\
 f_j-f_i&\le (g_i-2Mt_i)^\top(t_j-t_i)\quad(\forall i,j),\qquad Ag\le b.
\end{aligned}\tag{5}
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
