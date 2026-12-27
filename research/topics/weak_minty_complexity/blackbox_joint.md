# 光滑 Weak Minty 算子的任意点黑盒联合下界

<a id="wm-blackbox-joint"></a>

以 [C543-v1 的单块引理，式 (10)–(14)](joint_regime.md#wm-joint-minimax) 为起点。固定 \(L,R>0,\ 0<\delta=1-\tau\le1,\ N\ge1\)。维数可增长，算法只知公开参数和初点。一次查询在任意有限向量 \(x\) 处精确得到 \(F(x)\)，共至多 \(N\) 次。所有查询点和另一个输出 \(\hat x\) 均可自适应选择，无跨度和范数限制。随机策略为关于内部随机种子及所见历史联合可测的规则。种子独立于问题。令 \(V_N=\min\{\|F(x^1)\|^2,\ldots,\|F(x^N)\|^2,\|F(\hat x)\|^2\}\) 为全部已查点和输出中最小的真平方残差。提前停止时，可保留原输出并补足查询。

**定理 C543-v2。** 存在仅依赖参数的有限维实例分布，其每个实例都是全域 \(C^\infty\)、\(L\)-Lipschitz 的单值映射，具有唯一零点 \(x_*\)，满足
\[
 \|x_0-x_*\|=R,\qquad
 \langle F(x),x-x_*\rangle\ge-\frac{\tau}{L}\|F(x)\|^2
 \quad(\forall x).
\]
设
\[
 m=\min\{N,\lfloor1/(64\delta)\rfloor\},\qquad
 J=1+\lfloor N/(m+1)\rfloor\le1+64\delta N .
\]
对每个可测策略，均有
\[
 \Pr_{F,\,\mathrm{seed}}\!\left\{V_N\ge\frac{L^2R^2}{2323^2J}\right\}
 \ \ge\ 15/16 . \tag{B1}
\]
因而对每个随机算法有一个固定实例，使同一事件关于该算法种子仍有至少 \(15/16\) 的概率。特别地，该实例上
\[
 \mathbb E_{\mathrm{seed}} V_N
 \ \ge\ \frac{15L^2R^2}{16\cdot2323^2 J}
 \ >\ \frac{L^2R^2}{2400^2(1+64\delta N)} .
\]
对任意确定性策略，即使不作可测性假设，也有固定实例使 (B1) 中的事件必然成立。上界沿用 C543 的确定性点值法。这给出任意点算法在光滑类和原全域 Lipschitz 类的同一联合阶。此处的光滑性不另规定高阶导数的统一常数，oracle 不返回导数。

令光滑类为 C543-v1 的全域 Lipschitz 类再要求 \(C^\infty\)：存在满足同一 WMVI 的零锚且 \(\|x_0-x_*\|\le R\)，不要求零点唯一。定义 \(\mathfrak M_N^{\rm all,\infty}(\tau)\) 为任意点随机算法在所有维数和该类上的最坏期望输出平方残差的 minimax 值；算法可知维数，实例先于独立种子固定。\(\mathfrak M_N^{\rm all,Lip}\) 表示同一模型的全域 Lipschitz 类。已有点值上界对这些算法类仍是一个可选算法，故
\[
 \boxed{\frac{L^2R^2}{2400^2[1+64(1-\tau)N]}
 \le\mathfrak M_N^{\rm all,\infty}(\tau)
 \le\mathfrak M_N^{\rm all,Lip}(\tau)
 \le L^2R^2\min\!\left\{1,\frac{18761}{(1-\tau)N}\right\}.} \tag{BB}
\]
因此两类的联合阶均为 \(\Theta(L^2R^2/[1+(1-\tau)N])\)，常数统一于 \(N,\tau\)。确定性任意点类同样成立。\(V_N\) 的下界还强于只约束最终输出的下界。期望可为无穷，全部概率论估计均作用于非负随机量。

以下给出升级证明。光滑化作用于径向收缩和标量门，不对整个向量场作卷积。未激活块仍精确返回 (B4) 的副本等变映射；高维副本空间负责精确揭示这些信息，门上的死区只隐藏下一块的特定方向。标准随机旋转不能单独完成这一步。

### 加权单块余量

若 \(m\ge1\)，沿用 C543 的圆弧、Blaschke 因子和 \(n=m+2\)。在其式 (11) 的证明中，\(u=1-|B(w)|^2\le18\delta\) 且 \(n\delta\le3/64\)，故
\[
 -n\log|B(w)|\le\frac{9n\delta}{1-18/64}\le27/46<3/5 .
\]
用级数得 \(e^{3/5}\le 1+3/5+(9/50)/(1-1/5)<19/10\)。式 (11) 右侧系数可改为 \((19/10)/(81/100)\)。取 \(\sigma=1/1024\)，在 \([0,\sigma]\) 上用半径 \(99/1000\) 的 Cauchy 估计，该半径加 \(\sigma\) 小于 \(1/10\)。于是式 (12) 的权重和可取
\[
 \sum_j|\omega_j|\le(19/10)/(81/100)/(99/1000)<24 .
\]
仍用原实凸包分离和等模分拆，取 \(p\le 2m+5\) 维的
\(A=\operatorname{diag}(\sigma,A_h),\ z=(1,z_h/2048),\ q=(1,2q_h)\)。
若 \(m=0\)，直接取 \(p=1,\ A=\sigma,\ z=q=1\)。

置 \(D=I-A^\top A,\ c=\langle Az,z\rangle,\ b=A^\top z/c\)。由 C543 的谱公式和矩恒等式，二者都满足
\[
\begin{gathered}
 D\succ0,\quad \|A^{-1}\|\le1024,\quad
 \langle Au,u\rangle+\tau\|Au\|^2\ge0\quad(\forall u),\\
 \langle b,z\rangle=\langle q,z\rangle=1,\qquad
 \langle q,A^kz\rangle=0\quad(1\le k\le m),\\
 c>1/1100,\quad \|z\|<1.01,\quad \|A^{-\top}q\|<1100,\\
 \|D^{-1/2}q\|<14,\quad \|D^{-1/2}b\|<4,\quad
 \max\{\|Az\|,\|D^{-1/2}A^\top Az\|,\|D^{-1/2}Az\|\}<1/275 .
\end{gathered}\tag{B2}
\]
具体地，\(\|z_h\|^2=\|q_h\|^2\le 24(4/3)^2=128/3\)，两者经 \(D_h^{-1/2}\) 加权后的平方范数至多 \(48\)。于是
\(\|D^{-1/2}q\|^2\le1/(1-\sigma^2)+192\)，
\(\|D^{-1/2}Az\|^2\le1/(1024^2-1)+48/2048^2<1/275^2\)。
由正规性，\(A^\top z\) 的加权范数相等，\(A^\top Az\) 的加权范数不增。又 \(c\ge \sigma-(128/3)/2048^2\)，余式随即得到。

### 旋转前的光滑映射

每块空间为 \(\mathcal H=\mathbb R^p\otimes\mathbb R^M\)，用 \(e\) 表示副本空间 \(\mathbb R^M\) 的第一个单位向量。写 \(\bar A=A\otimes I_M,\ \bar D=D\otimes I_M,\ Z=z\otimes e\)。各块中的未知方向稍后独立旋转。令
\[
 M=(N+1)p(1+16J\cdot1792^2),\qquad d=JpM .
\]
这是 \(O((N+1)^3)\) 维的一致选择。事实上 \(Jp\le5(N+1)\)，当 \(J\ge2\) 时用 \((J-1)(m+1)\le N\) 和 \(J(2m+5)\le5[(J-1)(m+1)+1]\) 即得，\(J=1\) 时直接用 \(m\le N\)。当 \(m=0\) 时 \(p=1,J=N+1\)，该界亦成立。因此 \(d\le25(1+16\cdot1792^2)(N+1)^3\)，维数上界不依赖 \(\delta\)。

取 \(f(t)=e^{-1/t}\)（\(t>0\)），其余处取零，令
\[
 \theta(t)=\frac{f(t)}{f(t)+f(1-t)},\qquad
 a(r)=\int_0^r[1-\theta(s-1)]\,ds,\qquad
 P(v)=a(\|v\|)\frac{v}{\|v\|},\quad P(0)=0 .
\]
在 \(r\le1\) 时 \(a(r)=r\)，在 \(r\ge2\) 时由反射对称性 \(a(r)=3/2\)。
径向、切向导数 \(a'(r),a(r)/r\) 均在 \([0,1]\) 中，故 \(P\) 为光滑非扩张映射。对所有 \(v\) 有
\[
 \langle P(v)-e,v-P(v)\rangle\ge0 . \tag{B3}
\]
事实上，半径不超过 1 时第二因子为零，否则该内积为
\((a(r)-\langle e,v/r\rangle)(r-a(r))\ge0\)。

以 \(\rho(u)=C f(1-1024u^2)\) 为积分为 1 的非负光滑核，置
\[
 g=\rho*\left[t\mapsto\min\{1,\max\{0,(8/3)(t-3/32)\}\}\right].
\]
于是 \(g\) 光滑非降，导数不超过 \(8/3\)，在 \(t\le1/16\) 时为零，在 \(t\ge1/2\) 时为一。令
\[
 T(X)=\frac{\langle q\otimes e,X\rangle}
 {\sqrt{1+\|\bar D^{1/2}X\|^2/64}},\quad
 h_1=0,\quad h_i=1-g(T(X_{i-1}))\quad(i>1).
\]
定义
\[
 v_i=(b^\top\otimes I_M)X_i,\quad
 w_i=(1-h_i)e+h_iP(v_i),\quad
 \mathcal G_i(X)=\bar A X_i-Az\otimes w_i . \tag{B4}
\]
在 \(h_i=1\) 时，该块回答关于副本空间的正交变换等变，其公式不含 \(e\)。这仍允许算法精确获知线性信息。后面的揭示过程将这些信息全部计入。

**全域锚点与零点。** 置 \(u_i=X_i-z\otimes w_i\)。由 \(\langle b,z\rangle=1\) 得
\[
\begin{aligned}
 \langle\mathcal G_i,X_i-Z\rangle+\tau\|\mathcal G_i\|^2
 &=\langle\bar A u_i,u_i\rangle+\tau\|\bar A u_i\|^2
    + c\langle w_i-e,v_i-w_i\rangle,\\
 \langle w_i-e,v_i-w_i\rangle
 &=h_i\langle P(v_i)-e,v_i-P(v_i)\rangle
   +h_i(1-h_i)\|P(v_i)-e\|^2\ge0 .
\end{aligned}
\]
由 (B2) 逐副本应用并由 (B3) 逐块求和，得到全域 WMVI。由于 \(T(Z)>1/2\)，\(\mathbf Z=(Z,\ldots,Z)\) 为零点。首块 \(h_1=0\)，零回答必有 \(X_1=Z\)，从而 \(h_2=0\)。归纳得唯一性。

**全域双点界。** 对任意两点用 \(\Delta\) 表示差，记 \(W^2=\sum_i\|\bar D^{1/2}\Delta X_i\|^2\)。映射 \(y\mapsto y/\sqrt{1+\|y\|^2/64}\) 的径向和切向导数均不超过 1，故 \(T\) 对加权范数的 Lipschitz 常数至多 14。由 \(\|P(v)-e\|\le5/2\) 和 (B2)，
\[
 \|\Delta w\|_{\ell^2}\le\|\Delta v\|_{\ell^2}+\tfrac52\|\Delta h\|_{\ell^2}
 \le (4+\tfrac52\cdot\tfrac83\cdot14)W<98W\quad(W>0).
\]
展开 (B4) 的双点平方差，交叉项用 \(\|D^{-1/2}A^\top Az\|\) 控制，得到
\[
 \|\Delta\mathcal G\|^2
 \le\|\Delta X\|^2-\big[1-2(98/275)-(98/275)^2\big]W^2
 \le\|\Delta X\|^2 .
\]

**残差判据。** 若 \(T(X_J)<1/2\)，取第一个 \(T(X_i)<1/2\) 的块。此时 \(h_i=0\)。若 \(\|\mathcal G_i(X)\|<1/2300\)，则
\[
 \|X_i\|\le\|Z\|+1024/2300<3/2,\qquad
 \langle q\otimes e,X_i\rangle>1-1100/2300=12/23>25/48 .
\]
分母小于 \(\sqrt{1+(3/2)^2/64}<25/24\)，故 \(T(X_i)>1/2\)，矛盾。于是
\[
 T(X_J)<1/2\quad\Longrightarrow\quad\|\mathcal G(X)\|\ge1/2300 . \tag{B5}
\]

### 独立旋转与条件揭示

令 \(U_i\) 为 \(\mathcal H\) 上独立的 Haar 正交矩阵，\(U=\operatorname{diag}(U_i)\)。平移后可令 \(x_0=0\)，原尺度的实例为
\[
 r_*=\frac{R}{\sqrt J\|z\|},\qquad
 F(x)=Lr_* U\mathcal G(U^\top x/r_*),\qquad x_*=r_*U\mathbf Z .
 \tag{B6}
\]
该分布在运行算法之前确定。正交变换和缩放保持全部全域结论。以下把外部点除以 \(r_*\)，将其第 \(i\) 块记为 \(y_i\)，内部坐标为 \(X_i=U_i^\top y_i\)。

取 \(E_t=0\)（\(t\le0\)），\(E_t=\operatorname{span}\{Az,\ldots,A^tz\}\)（\(1\le t\le m\)），\(E_t=\mathbb R^p\)（\(t>m\)）。记
\[
 K(S,t)=\mathbb R^p\otimes S+E_t\otimes e,\qquad
 t_i(j)=j-(i-1)(m+1).
\]
此处 \(E_t\otimes e=\{u\otimes e:u\in E_t\}\)。固定种子构造模拟器，初始各 \(S_i=0\)。经过 \(j\) 次查询后，模拟器已知 \(U_i\) 在 \(K(S_i,t_i(j))\) 上的限制。条件于已揭示信息，其余部分为独立均匀的正交延拓。算法从模拟器只接收点值。

**一次新输入的揭示。** 在第 \(j+1\) 个查询或 \(j=N\) 时的额外输出，先由已见历史确定外部向量。逐块略去下标，令 \(S=S_i,\ t=t_i(j),\ K=K(S,t)\)。把 \(y\) 分解为 \(U(K)\) 中的分量与正交分量。前者的逆像已知，后者非零时，其逆像 \(\xi\) 条件均匀分布于 \(K^\perp\) 中同半径的球面。正交分量为零时置 \(\xi=0\)。取适配 \(E_t\) 的第一因子正交基，令 \(S'\) 为 \(S\) 加上 \(\xi\) 的全部 \(p\) 个副本空间行向量的跨度。则实际输入的逆像 \(X\in K(S',t)\)。继续揭示 \(U\) 在 \(K(S',t)\) 上的限制，令 \(S_i\gets S'\)。

这些条件分布由正交不变性直接给出。给定已知等距限制，延拓相当于两个正交补之间的均匀等距同构。对固定的非零目标向量，右复合任意源正交变换保持分布，故其逆像方向在源球面均匀。给定逆像后，余下映射仍为两个更小正交补之间的均匀等距同构，可等价地先采该球面方向，再均匀补全两个正交标架。此时 \(S'\) 已由逆像确定，继续揭示其余所需基向量的像，余下延拓仍均匀。各种基可对固定坐标顺序作 Gram–Schmidt 选定。所有块的当前外部输入在揭示前已确定，各块条件独立地进行此步骤。

**模拟回答。** 对 \(j<N\)，在 \(t_i(j)<0\) 的块强制 \(h_i=1\)，其它块严格按 (B4) 取值。前一种情形 \(X_i\in\mathbb R^p\otimes S_i\)，因此 \(v_i,P(v_i)\in S_i\)，回答属于 \(\mathbb R^p\otimes S_i\)。后一种情形 \(v_i,P(v_i),w_i\in S_i+\mathbb R e\)，并且 \(A E_t\subseteq E_{t+1}\)、\(Az\in E_{t+1}\)。两种情形均有
\[
 \mathcal G_i^{\rm sim}\in K(S_i,t_i(j+1)).
\]
再揭示 \(U_i\) 在这个稍大空间上的限制，即可按 (B6) 返回模拟点值，条件均匀延拓性质保持。\(j=N\) 的输出只做逆像揭示，无额外点值调用。全过程未对下文的高概率事件作条件化。

**副本方向的投影。** 当 \(\xi\ne0\) 时，可将 \(K^\perp\) 中的标准高斯向量缩放至指定半径得到 \(\xi\)，行跨度不受这一公共缩放影响。缩放前，在适配 \(E_t\) 的基下，前 \(\dim E_t\) 行是 \(S^\perp\cap e^\perp\) 中独立标准高斯向量，其余行为 \(S^\perp\) 中独立标准高斯向量，两组独立。这由
\[
 K^\perp=(E_t\otimes(S^\perp\cap e^\perp))\ \oplus\
          (E_t^\perp\otimes S^\perp)
\]
即得。先加入前一组，\(\|\Pi_S e\|^2\) 不增。对后一组逐行加入，若当时空间为 \(V\)，新行在 \(V^\perp\) 中的正交分量方向均匀，其对投影平方的条件期望增量为
\(\|(I-\Pi_V)e\|^2/(M-\dim V)\)。这是因为单位球面方向的各坐标平方均值相等且和为 1。至多 \(N+1\) 次输入，每次至多加入 \(p\) 行，故每块最终空间 \(S_i^{\rm end}\) 满足
\[
 \mathbb E\|\Pi_{S_i^{\rm end}}e\|^2\le
 \frac{(N+1)p}{M-(N+1)p}.
\]
由 Markov 不等式及 \(J\) 块并集界，以至少 \(15/16\) 的概率同时有
\(\|\Pi_{S_i}e\|\le1/1792\)，且由嵌套性对每次输入揭示后均成立。

**回到真实回答。** 当 \(t\le m\) 时 \(q\perp E_t\)。在 \(X\in K(S,t)\) 上，
\[
 \langle q\otimes e,X\rangle=\langle q\otimes\Pi_S e,X\rangle,\qquad
 |T(X)|\le 8\|D^{-1/2}q\|\,\|\Pi_S e\|\le1/16
\]
在上述事件上成立。第一式是因为被减去的向量与 \(K(S,t)\) 的两个加项都正交。第二式的分母同时控制了任意大的查询范数。当 \(t_i(j)<0\) 时，必有 \(i>1\) 且 \(t_{i-1}(j)=t_i(j)+m+1\le m\)，所以真实的 \(h_i\) 恰好等于 1。取同一组预采旋转与同一算法种子，逐轮归纳，模拟点值和真实点值完全相同，下一次输入及末次输出亦相同。这里不要求算法关于微小误差连续。

最后一块始终有 \(t_J(j)\le t_J(N)=N\bmod(m+1)\le m\)，包括未查询输出。由 (B5)–(B6)，在同一事件上，全部这些点的真残差范数至少为 \(LR/(2300\|z\|\sqrt J)>LR/(2323\sqrt J)\)。固定种子所得概率界一致，关于种子积分得 (B1)。交换两个积分，存在一个固定的 \(U\) 使对算法种子的成功概率至少为 \(15/16\)，这里的事件是全部残差下界同时成立。该实例无需知道实际种子。

对任意确定性规则，另可仅作等距延拓。在每次新输入时，非零正交分量 \(y_\perp\) 的逆像直接选为 \(\|y_\perp\|(a\otimes f)\)，其中 \(a\) 为第一因子任意单位向量，\(f\) 为 \(S^\perp\cap e^\perp\) 中的单位向量。令 \(S\) 增加 \(\mathbb Rf\)，按以上顺序任意等距补全所需限制。始终 \(S\perp e\)，故每个回答都是真实值。输出处理完毕再延拓为完整正交矩阵，便得到一个与全历史和最终输出一致的固定实例，无需对该规则积分。

本证明用到了副本重数和归一化的光滑门。单纯对原分块作随机旋转时，任意大查询可放大未见分量，精确线性回答也可能被任意重标度。这里每个新输入的全部行跨度均计入揭示，只有跨块门在小归一化投影上严格恒定。上述结论不包含固定维数下界、带导数的 oracle 或锐乘法常数。

### 双副本有理复算

从仓库根运行以下命令，环境为 Python 3.12.16、SymPy 1.14.0，使用有理数和高斯有理数，未作随机抽样。

~~~sh
python3 research/code/weak_minty_acceleration/blackbox_constructor/verify_copies.py
~~~

[脚本](../../code/weak_minty_acceleration/blackbox_constructor/verify_copies.py)对 (B4) 中的插值恒等式逐坐标符号展开，余项为零。取 \(m=0\) 的标量例和 \(m=1,2,4,8,12,16\) 的 [C543 有理节点](../../code/weak_minty_acceleration/joint_upper/verify_gate.py)，直接检查 (B2)。在双副本空间中取 \(e=(1,0)\)、\(k=3584\)、\(S=\operatorname{span}\{(2k,k^2-1)\}\)，故 \(\|\Pi_S e\|=2k/(k^2+1)<1/1792\)。每组 9 个前块输入含正负 \(10^{120}\) 倍的分量，最大的未归一化投影绝对值超过 \(10^{116}\)，归一化后全部落入 \(g=0\) 的区间。

[输出](../../code/weak_minty_acceleration/blackbox_constructor/copies.txt)共 63 个前块门值、189 个块锚点检验、126 个实际双块输入残差和 1,071 对带余量的 Lipschitz 检验。锚点检验包括内部插值 \(h=1/2\)，实际双块输入选择 \(h=0,1\) 的前块和 \(\|v\|\le1\) 或 \(\|v\|\ge2\) 的后块，均能精确求值。双副本例只检验代数和有限输入，高维概率、平滑过渡和所有查询的保证由解析证明承担。

## 复算和引用范围

[check_margins.py](../../code/weak_minty_acceleration/blackbox_smoothing/check_margins.py)逐项核对指数、Cauchy半径、权重、加权范数、门宽、双点余量、触发残差和2400常数的有理数不等式；[margins.txt](../../code/weak_minty_acceleration/blackbox_smoothing/margins.txt)为输出。[verify_exposure.py](../../code/weak_minty_acceleration/blackbox_adversary/verify_exposure.py)另核有限投影迹公式与张量门代数，见 [exposure.txt](../../code/weak_minty_acceleration/blackbox_adversary/exposure.txt)。有限检查不承担条件Haar或全称黑盒定理的证明，后者由上文的精确延迟揭示论证给出。

CDHS (2020) 的稳健零链、条件旋转及无界查询处理见 [一手比较](../../runs/RUN-20261226-weak-minty-acceleration/reports/translator.md#wm-blackbox-smoothing-v3)。该文关于标量目标及局部导数oracle的定理未直接导入为WMVI定理。本页明确保留精确线性回答，以重复谱副本和归一化死区门替代直接套用稳健坐标零链。独立重构见 [反驳席](../../runs/RUN-20261226-weak-minty-acceleration/reports/adversary.md#wm-blackbox-adversary-v3)。
