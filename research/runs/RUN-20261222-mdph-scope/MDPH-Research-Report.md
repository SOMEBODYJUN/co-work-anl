# 度量距离剖面：锐界、非线性收敛、模型类定理与算法审计

依据本轮上传的 $\texttt{main.tex}$ 和独立审稿书。当前 $\texttt{main.tex}$ 与第 96 轮稿逐字节相同，SHA-256 为 $\texttt{00acd3b9c78278b07ad8c101417064dd784cd373ec682074151f91cc1c1dbee0}$。独立审稿书的 SHA-256 为 `e00804770658d5c242118edac730d7d79d78cc5810c668f3419353e188183096`。行号按本次上传稿。文献中的定理陈述用自有推导和量词重述。数学报告与稿件正文独立。

| 模块 | 核心结论 | 验算 |
|---|---|---|
| 一　锐界、轨道和无限维 | 只检查实际更新线段，也得到全参数精确一步界及平局覆盖。严格根支可以沿某些完整轨道取等，但无法在每个非解输入同时取等。Hilbert 投影公式有精确的近最优点条件。 | $\texttt{verify\_m1.py}$ |
| 二　一般模函数和对标 | Hölder 的最坏阶、常数及临界亏损分开处理。距离趋零可以伴随原变量逃逸。Luke–Tam 数值阈值可严格改进，局部化需区分输入球和选支球。Alcantara 已有估计可组合恢复零曲率两支。 | $\texttt{verify\_m2.py}$ |
| 三　原始模型类 | 从原始模型先验给出曲率和可用的 $\alpha>2$。分别处理非凸分裂中的全类一步因子及耦合椭球流形族的局部窗口。 | $\texttt{verify\_m3.py}$ |
| 四　算法代数和边界 | 交替度量用乘积判据，PALM 用法向谱补全，PDHG 追溯到实际近端选支。圆周临界可趋近整圆而无点极限。一般 ADMM 需要原变量恢复假设。 | $\texttt{verify\_m45.py}$ |
| 五　成像 | 残差保护仍可接受距离上升。首达分母、精度标签、同条件固定松弛基线均按原始记录复核。 | $\texttt{verify\_m45.py}$ |

### 共同记号与经典来源

取实 Hilbert 空间及有界自伴 $M\succeq0$，令 $A=M^{1/2}$、$S=\operatorname{zer}F=\{z:0\in F(z)\}$、$C=AS$。对所用预解值 $y$ 令 $x=y+\lambda v$ 且 $Mv\in F(y)$，$\lambda>0$。于是 $d_{S,M}(z)=d_C(Az)$。若 $A$ 奇异，原空间中不同点可以有相同像。即使 $S$ 闭，$C$ 也可能不闭，例如 $S=\{(u,1/u):u\ne0\}$、$M=\operatorname{diag}(1,0)$。所有用到移动态最近点的有限维论证均要求像集闭或明确的投影存在性。只需要平方距离下确界的代数等式，可在无投影时使用。

令 $w=Av\ne0$、$z=Ay$，写经典 Asplund 函数
$$
 \mathcal A_C(\xi)=\left(\tfrac12\|\cdot\|^2+\delta_C\right)^*(\xi)
 =\sup_{p\in C}\{\langle \xi,p\rangle-\tfrac12\|p\|^2\}
 =\tfrac12\|\xi\|^2-\tfrac12 d_C(\xi)^2.
$$
直接展开 $\|z+\tau w\|^2$ 即给出精确等式
$$
 H^M_{y,v}(\tau)=
 \frac{\|z\|^2+2\tau\langle z,w\rangle-2\mathcal A_C(z+\tau w)}{\|w\|^2}.
$$
其中的凹性是经典凸函数沿直线的负值与仿射项之和。前文的几何剩余量为 $D_M=H(\lambda)-\lambda H'_-(\lambda)-H(0)$，它在左导上支撑下非负。若某个 $p_x$ 达到左导斜率，则
$\|v\|_M^2D_M=\|y-p_x\|_M^2-d_{S,M}(y)^2$。这使稿件的正曲率和投影移动可直接进入最坏因子，随后才有取等分类与模型参数证书。独立研究的新颖性主张应落在这些精确结论上。Asplund 函数及无限维投影与次梯度的已知界线参见 [Strömberg，§3 和 §6](https://doi.org/10.1007/s00208-022-02546-x)。

本报告区分 $F$ 单值、预解全域单值、局部允许选支、每条可达边及整个算子图。松弛区间是保证稳定或严格降距的范围，最快固定松弛值还取决于所选的模型、度量和比较准则。数值实验用于核对展式、可达性、边界行为和原始记录，任意参数上的断言由解析证明给出。

## 模块一　双分支锐性、根支轨道与 Hilbert 空间边界

**结论速览。** 对原稿允许改变维数的闭凸整线类，非空性和一步最坏比都有闭式。原稿收缩区的最坏比成立。在扩张区，多出一段饱和值。严格根支上，审稿人给出的带状解集确实实现全域单值 Lipschitz 预解的一条等号边和临界二周期。更进一步，**严格收缩时也能由同一个全域单值 Lipschitz 预解沿一条无限轨道步步取等**，下文给出四维构造及开参数区。另一些参数却连一条这样的闭凸轨道都不允许。对任意严格根支参数，要求所有非解输入都取等，均不可能。

本节的“全域”指每个输入上预解有值且每条非零边都满足指定三项剖面假设。它不添加算子图上任意两点的单调性、次单调性或指定算法结构。除另行说明，整线锐性结论使用有限维欧氏距离、非空闭凸解集，维数可选。文中行号对应 `03-main.tex`。

### 1.1　[定位：必用] M1 的绝对值及端点支撑，行 407–480

记 $A=M^{1/2}$，$x=y+\lambda v$，$t=\|x-y\|_M>0$，$a=\sqrt{1-\kappa}\in(0,1]$，$d_z=d_{S,M}(z)$。原变量下设 $m=H'_-(\lambda)+2\lambda$。在含 $\lambda$ 及 $\tau_*=\lambda-m/(2a^2)$ 的闭区间上，若 $H+\kappa\tau^2$ 凹，则
$$
 q(\tau)\le q(\lambda)+m(\tau-\lambda)+a^2(\tau-\lambda)^2.
$$
当 $\tau_*<\lambda$ 时左导直接给左侧上支撑。当 $\tau_*>\lambda$ 时，全局凹的 $H$ 满足 $H'_-(\lambda)\ge H'_+(\lambda)$，加上相同的 $2\kappa\lambda$ 后，左导仍足以支撑右侧。两点重合时 $m=0$。代入顶点得
$$
 |H'_-(\lambda)+2\lambda|\le 2a\sqrt{q(\lambda)}.
$$
用其中 $m\le 2a\sqrt{q(\lambda)}$ 及斜率下界得
$$
 2\lambda-2\sigma q(\lambda)/\lambda\le m\le 2a\sqrt{q(\lambda)}.
$$
故 $q(\lambda)>0$ 且 $t^2-a d_x t-\sigma d_x^2\le0$。这同时修复第 462、464、466 行的符号和逻辑。只知 $[0,\lambda]$ 上的凹性时，取左端点而不调用顶点，仍有
$$
 d_y^2+(2-a^2)t^2\le(1+2\sigma)d_x^2.
$$
单用此式就有 $t\le B d_x$，$B=\sqrt{(1+2\sigma)/(2-a^2)}$。所以能量支若已给 $\rho<1$，原稿行 684–722 中的有限长度、商空间收敛和局部球论证都可取这个 $B$，尾长至多 $B d_{x^k}/(1-\rho)$。若 $t=0$，误差界令两端距离都为零，半范数像保持不变。应允许有限终止，避免对 $0/0$ 定义速率。

以下以
$$
 Q(\theta)=\lambda^{-2}q(\lambda\theta)=d_{y+\theta(x-y)}^2/t^2,
 \quad z=d_x/t,\quad w=d_y/t,
 \quad s=\frac{2}{a+\sqrt{a^2+4\sigma}},\quad
 W(u)=\sqrt{\frac{u^2+2-a^2}{1+2\sigma}}
$$
统一尺度。于是 $as+\sigma s^2=1$，斜率下界写成 $Q'_-(1)\ge 2-2\sigma z^2$，曲率条件为 $Q-a^2\theta^2$ 凹。两支分别给出 $z\ge s$ 和 $z\ge W(w)$，误差界为 $w\le L$。任一归一化实例取 $v=(x-y)/\lambda$ 即恢复任意给定的 $\lambda>0$。

### 1.2　[定位：必用，含超出原陈述的扩张区] M2 的非空性与全参数最坏比，行 488–547

**定理 1。** 固定 $L>0,\ \sigma\ge0,\ 0\le\kappa<1$，令
$$
 h=\begin{cases}1/(1/s-a),&\sigma>0,\\+\infty,&\sigma=0.\end{cases}
$$
则原稿 $\mathcal P_\lambda(L,\sigma,\kappa)$ 非空当且仅当 $s\le L+a$。非空时，上确界为最大值，且
$$
 \boxed{\displaystyle\rho_{\max}=\min\{L/s,\ L/W(L),\ 1+a/h\}.} \tag{1.1}
$$
当 $h=\infty$ 时，最后一项读成 1。若去掉凸性却保留整线曲率和其余剖面条件，非空判据与最大值仍相同。上界对任意非空集的有限距离剖面成立，取等集本身已闭凸。若固定较小维数，则不能照搬此处的最大值，例如一维非空真闭凸集在某条无界尾线上距离平方的归一化二次系数为 1，故 $\kappa>0$ 时没有合格非零边。

**证明，上界。** 整线凹性允许在每个点的二次上支撑取顶点，故 $|Q'_\pm|\le2a\sqrt Q$。亦可直接代回该上支撑得到 $Q(u)\le(\sqrt{Q(v)}+a|u-v|)^2$，交换两点得 $\sqrt Q$ 为 $a$-Lipschitz，零点无需除法。于是 $s\le z\le w+a\le L+a$。前两项上界来自
$$
 \frac wz\le\min\{w/s,w/W(w)\},
$$
其中两项均随 $w\ge0$ 递增。若 $\sigma>0$，则 $\sigma h^2=1+ah$，$W(a+h)=h$。对 $w\le a+h$ 用第二项，对 $w>a+h$ 用 $z\ge w-a$ 及 $w/(w-a)$ 递减，均得第三项。$\sigma=0$ 时能量支严格小于 1。

**证明，穷尽可达区间。** 记 $u=\min\{L,a+h\}$，有 $s\le a+u$，因为 $h\ge s$。逐项化简得
$$
\begin{aligned}
 (1+2\sigma)(W(u)^2-s^2)&=u^2-(s-a)^2,\\
 (1+2\sigma)((u+a)^2-W(u)^2)&=2[a(u+a)+\sigma(u+a)^2-1],\\
 (1+2\sigma)(W(u)^2-(u-a)^2)&=2[1+a(u-a)-\sigma(u-a)^2].
\end{aligned}
$$
若 $u\ge|s-a|$，则 $W(u)\ge s$，上界 $W(u)\le u+a$ 从第二式得出。下界 $W(u)\ge|u-a|$ 在 $u<a$ 时由 $W(u)\ge s\ge a-u$ 得出，在 $u\ge a$ 时由第三式及 $u-a\le h$ 得出。取
$$
 S=\mathbb R\times\{(0,0)\},\quad
 x-y=(\sqrt\kappa,a,0),\quad
 y=(0,b,\sqrt{u^2-b^2}),\qquad
 b=\frac{W(u)^2-u^2-a^2}{2a}.
$$
三角不等式保证根号有意义。直接展开 $Q=u^2+2ab\theta+a^2\theta^2$，故 $Q(1)=W(u)^2$、$Q'(1)-2=-2\sigma W(u)^2$。当 $u=L$ 达到能量支，当 $L>a+h$ 达到 $1+a/h$，后一情形使用比许可值更小的实际误差常数 $u$。

若 $u<|s-a|$，从 $s\le a+u$ 排除 $u<s-a$，于是 $L=u<a-s$。这恰是**严格根支**，自动有 $s<a$、$\sigma>\kappa/(1-\kappa)$。令
$$
 \theta_0=1-s/a,\quad c=L/\theta_0<a,\quad
 S=\operatorname{cone}\{(-\sqrt{1-c^2},c),(\sqrt\kappa,a)\},\quad
 y=(-\theta_0,0),\quad x=(1-\theta_0,0).
$$
此处已将原稿的平移锥连同两端点一起平移。对负横轴，将点投到左单位射线所得系数非负，残差与左边正交，与右边内积非正，正横轴的右射线同理。这正是凸锥投影条件。因此
$$
 Q(\theta)=\begin{cases} c^2(\theta-\theta_0)^2,&\theta\le\theta_0,\\
 a^2(\theta-\theta_0)^2,&\theta\ge\theta_0.\end{cases}
$$
接点函数值和一阶导都连续，$Q-a^2\theta^2$ 凹。$Q(0)=L^2, Q(1)=s^2, Q'(1)-2=2as-2=-2\sigma s^2$，达到 $L/s$。这也证明非空性的充分性。

**平局、临界和非收缩。** 两支平局为 $L=|s-a|$。上面的能量构造覆盖两种符号。若 $s<a$，锥构造也可取 $c=a$，拼接后两段曲率相同。原稿所用 $L/s\le1$ 单独不能推出 $c<a$，例如 $(a,L,\sigma)=(1,1/2,2)$ 给 $c=a$。由 $L/s<1\iff aL+\sigma L^2<1$ 和 $L/W(L)<1\iff 2\sigma L^2<2-a^2$，两阈值之差为 $a(a-2L)/(2L^2)$，故
$$
 T_\kappa(L)=
 \begin{cases}
 (1-aL)/L^2,&L<a/2,\\
 (2-a^2)/(2L^2),&L\ge a/2.
 \end{cases}
$$
第三项不引入新的收缩区。临界 $L<a/2$ 时 $s=L$，根支可达 1；$L\ge a/2$ 时 $W(L)=L$ 且 $|L-a|\le L$，能量支可达 1。平局 $L=a/2$ 两者一致。任意更大 $\sigma$ 仍容许同一临界实例，且 (1.1) 甚至给出严格大于 1 的可达比。分界 $L=a/2$ 比较的是收缩阈值，固定 $\sigma$ 下应比较 $L$ 与 $|s-a|$。

**算法层次。** 在能量构造区令 $\rho=u/W(u)>0$，则 $|1-\rho|\le a\rho/u\le1+\rho$。取平面旋转 $R$ 满足 $\cos\varphi=(1+\rho^2-a^2\rho^2/u^2)/(2\rho)$，从而 $(I-\rho R)^\top(I-\rho R)=(a\rho/u)^2 I$。在 $\mathbb R^2\times\mathbb R^2$ 定义
$$
 T(p,n)=(p-\sqrt\kappa(I-\rho R)n/a,\ \rho Rn).
$$
它可逆，且 $I-\rho R$ 无核。故 $F=(T^{-1}-I)/\lambda$ 为线性单值算子，$J_{\lambda F}=T$，$S=\mathbb R^2\times\{0\}$。任意非零边满足 $t=\rho\|n\|/u,\ z=W(u),\ w=u$，法向步占比为 $a$，故 $Q$ 二次项为 $a^2$，斜率取等。每个非解初值的距离均精确乘 $\rho$，包括饱和区和临界。饱和区的误差界以 $u$ 取等，以原 $L$ 有松弛。

### 1.3　[定位：必用] M4 的度量配对及无限维方向导数，行 138、172–218、273、584、598–602、670–673

**预条件配对。** 令图上值 $f=Mv\in F(y)$，射线用 $v=(x-y)/\lambda$。若 $F$ 欧氏单调，$p\in S=\operatorname{zer}F$，则 $\langle v,y-p\rangle_M=\langle f,y-p\rangle\ge0$。若仅有 $v\in F(y)$，取平面逆时针九十度旋转、$y=(1,0),v=(0,1)$，以及对角元 1、非对角元 $-1/2$ 的正定 $M$，得到 $-1/2$。关于弱单调的 $M$ 范数右端也须直接假定或单独换算。例如 $M\succ0$ 时欧氏 $\gamma$-弱单调给 $\gamma_M=\gamma/\lambda_{\min}(M)$，奇异度量没有这个通用换算。有限维应重申 $AS$ 闭，或直接假设所用投影存在。正漂移的条件是 $Ap_x\ne Ap_y$。有限维中，单边误差界只约束该边；要等价于常规度量次正则，需 $M=I$ 且在邻域中对每个 $y$ 及所有 $f\in F(y)$ 量化，再对 $f$ 取下确界。

**精确的逐方向条件。** 在实 Hilbert 空间中取有界半正定自伴 $M$、$A=M^{1/2}$、$C=AS\ne\varnothing$、$z=Ay,\ w_0=Av\ne0$、$\xi=z+\tau w_0$。对 $\epsilon\ge0$ 令
$$
 E_\epsilon=\{p\in C:\|\xi-p\|^2\le d_C(\xi)^2+\epsilon\},\quad
 b(p)=2\langle w_0,z-p\rangle/\|w_0\|^2 .
$$
无需投影存在，恒有
$$
 H'_-(\tau)=\lim_{\epsilon\downarrow0}\sup_{p\in E_\epsilon}b(p),
 \qquad H'_+(\tau)=\lim_{\epsilon\downarrow0}\inf_{p\in E_\epsilon}b(p). \tag{1.2}
$$
原稿左导的 **max** 版本成立当且仅当左式的极限由某个 $p\in E_0$ 实现，右导 **min** 版本同理。两侧可取不同点。这是单方向上的充要条件。若只需斜率下界，则任一给定投影的仿射支撑已经给 $H'_-\ge b(p)$，无须反向等号。

**证明。** 以任意 $p\in E_{h^2}$ 的仿射项上界 $H(\tau+h)$，得
$$
 H(\tau+h)-H(\tau)\le h b(p)+h^2/\|w_0\|^2.
$$
取 $h<0$ 时除以 $h$ 后取上确界给左导下界，$h>0$ 给右导上界。反向从 $\xi+hw_0$ 选平方误差不超过 $h^2$ 的点 $p_h$。距离连续和三角不等式给 $\|\xi-p_h\|^2-d_C(\xi)^2\to0$。同一个仿射项在 $\tau$ 处不低于 $H(\tau)$，故增量至少为 $h b(p_h)-h^2/\|w_0\|^2$，分别给出其余两侧。所有小误差集合有界，极限有限。证毕。

可检验的充分条件为任意极小化序列有强收敛到 $C$ 的子列。有限维像集闭即足够。Hilbert 空间中若 $C$ 弱序列闭，则有界极小化序列有弱收敛子列，弱下半连续性令极限达到最小值，范数收敛和弱收敛合成强收敛。特别地，闭凸像集足够。对所有方向同时成立也可以只要求每条方向的近最优线性函数极值不逃逸并在最近点上实现，如 (1.2) 所示。割线恒等式的代数部分只需左导，投影余量等式则需要实现左导的投影，漂移界还需所用的近端正则支撑。

**处处有最近点仍失败的显式反例。** 在 $\ell^2$ 的标准基下取
$$
 C=S=\{-e_0\}\cup\{e_0/n\pm e_n:n=1,2,\ldots\},\qquad M=I.
$$
各异点一致分离，故集合闭。在任意 $(u,h)\in\mathbb R\oplus\ell^2$ 处，最小距离等价于最大化
$$
 -u,\qquad u/n+|h_n|-1/(2n^2)\quad(n\ge1).
$$
序列趋零。若 $u>0$，最终有正项，若 $u\le0$，首项非负，因此总有最大值。在原点唯一最近点为 $-e_0$，但
$$
 H_{0,e_0}(t)=1+\min\{2t,\inf_n(1/n^2-2t/n)\}.
$$
负侧为 $1+2t$，正侧在 $[1-t^2,1]$ 内，故左右导分别为 2 和 0。最近点公式会给两者都是 2。将方向反转即得到左导失效的例子。此反例还说明仅仅要求基点投影紧，甚至唯一，都不足以排除逃逸。

### 1.4　[定位：必用] 审稿附注的带状构造与临界二周期

严格根支 $L<a-s$ 下，令 $I=[L,a-s]$，$S=\mathbb R\times I$。对 $x=(u,n)$ 取 $p=P_I(n)$、$d=|n-p|$、$\epsilon=\operatorname{sgn}(n-p)$，定义
$$
 h_d=\min\{ad/s,d+a-s\},\quad
 \phi=n-\epsilon h_d,\qquad T(u,n)=(u-\sqrt\kappa\,\epsilon h_d/a,\phi).
$$
以下所有预解构造均按关系逆定义
$$
 F(y)=\{(x-y)/\lambda:Tx=y\}.
$$
故 $y\in J_{\lambda F}(x)\iff y=Tx$，$\operatorname{zer}F=\operatorname{Fix}T$。此等价不依赖 $T$ 可逆，不能据此称 $F$ 单值。对多值 $T$，把 $Tx=y$ 改为 $y\in T(x)$ 即可。

**拼接和曲率。** 两个表达式在 $d=s$ 处同为 $a$，在 $d=0$ 处 $h_0=0$。有符号位移 $\epsilon h_d$ 是连续分段仿射函数，区间内斜率为 0，外侧斜率为 $a/s$ 或 1，因此 $T$ 全域 Lipschitz，固定点集恰为 $S$。非零边上 $t=h_d/a$，$z=ad/h_d\ge s$。沿归一化射线
$$
 Q(\theta)=\frac{d_I(\phi+\theta\epsilon h_d)^2}{t^2}.
$$
一维距离平方在两端与零段以零导拼接，故 $Q$ 为 $C^1$，导数分段仿射且局部绝对连续，$Q''$ 几乎处处为 0 或 $2a^2$。因此 $(Q-a^2\theta^2)'$ 单调不增，整线曲率成立。仅有几乎处处二阶导界而没有拼接或绝对连续控制，一般不能直接这样积分。又 $Q'(1)=2az$，由 $az+\sigma z^2\ge1$ 得斜率界。

**误差界。** 记带宽 $D=a-s-L>0$。若 $0<d\le s$，输出距为 $[ (a/s-1)d-D ]_+$，括号内减 $Ld/s$ 等于 $D(d/s-1)\le0$，故输出距至多 $Ld/s=Lt$。若 $d\ge s$，输出距恰为 $L$，此时 $t=(d+a-s)/a\ge1$。两支在 $d=s$ 拼接，达到 $d_y/d_x=L/s$ 且斜率取等。严格收缩时，下一步输入距 $L<s$，本构造不会沿同一轨道反复取等。临界 $s=L<a/2$ 时，法坐标 0 与 $a$ 交换，切向位移依次为 $+\sqrt\kappa$ 和 $-\sqrt\kappa$，产生真正的二周期。平局 $s=L=a/2$ 可用退化为单点的 $I$，也已由 1.2 的能量构造覆盖。

### 1.5　[定位：必用] 严格根支沿一条无限轨道取等，闭凸全域 Lipschitz 构造

**定理 2。** 设 $L<a-s$，$r=L/s\in(0,1)$，$b=s/a$，$l=L/a=rb$。若存在 $B$ 使
$$
 B\ge\frac{l}{1-b},\qquad D=B-l,\qquad P=\frac{1-b}{r},\qquad
 C=P-rD>0,\qquad N=B^2+C^2\le1,\qquad a^2N<\kappa, \tag{1.3}
$$
则存在同一个全域 Lipschitz 单值预解 $T$ 和闭凸固定点集，所有非零边都满足误差界、斜率界和整线曲率，且从某个非解出发，**每一步**满足 $d_{k+1}=r d_k>0$。例如
$$
 a=1/\sqrt2,\quad b=9/20,\quad l=9/25,\quad r=4/5,\quad
 B=2/3,\quad D=23/75,\quad P=11/16,\quad C=2653/6000.
$$
这里 $s=ab,\ L=al,\ \sigma=(1-as)/s^2$，(1.3) 的不等式均严格，因此有一整个开参数区。下述构造不依赖选择历史，输入的当前坐标决定下一步。

**定义。** 取 $S=\mathbb R_-^3\times\mathbb R$。在 $x=(z,u)$ 中令 $n=z_+$、$m=(-z)_+$（逐坐标取正部），$d=\|n\|$、$t=d/s$。三个指标按模 3 运算，定义
$$
 \xi_j=\left[n_j-\sum_{i\ne j}n_i\right]_+,\qquad
 \Delta_i=\min\left\{\frac{B\xi_{i-1}+C\xi_{i-2}}b,\ \frac{m_i}b,\ m_i+\frac{l\xi_{i-1}}b\right\}.
$$
取
$$
 g=\sqrt{\kappa t^2-\|\Delta\|^2},\qquad
 T(z,u)=(z-n/b+\Delta,\ u-g).
$$
至多一个 $\xi_j$ 为正且 $\|\xi\|\le d$，故 $\|\Delta\|^2\le N d^2/b^2=a^2Nt^2$。第二个截断给 $n\perp\Delta$，故实际步长平方恰为 $d^2/b^2+\kappa t^2=t^2$。固定点集即 $S$。所有正部、最小值和范数均 Lipschitz。对任意两输入，若 $t+t'>0$，有
$$
 |g-g'|\le
 \frac{\kappa|t-t'|+a\sqrt N\|\Delta-\Delta'\|}{\sqrt{\kappa-a^2N}},
$$
这是将平方差除以 $g+g'\ge\sqrt{\kappa-a^2N}(t+t')$ 的结果。两步长都为零时差也为零。因此 $T$ 全域 Lipschitz。条件 $a^2N<\kappa$ 用于控制平方根分量的 Lipschitz 常数。

**逐边验算。** 对 $d>0$，第一组三坐标的输出正部逐项至多 $l\xi_{i-1}/b$，故 $d_y\le ld/b=Lt$。射线上前三坐标为
$$
 -m+\big(1-(1-\theta)/b\big)n+(1-\theta)\Delta.
$$
在 $\theta\ge1-b$ 时，只有 $n_i>0$ 的坐标可能为正，故 $Q=a^2(\theta-1+b)^2$。在 $\theta<1-b$ 时，只有其余坐标可能为正，$Q=t^{-2}\sum_i[(1-\theta)\Delta_i-m_i]_+^2$。由 $b\Delta\le m$，两段以零导数拼接。左段 $Q''\le2\|\Delta\|^2/t^2\le2a^2$ 几乎处处，所有正部平方均有连续分段仿射导数，故整线曲率成立。$Q'(1)=2a^2b=2as$，$d_x/t=s$，故每条非零边的斜率均取等。

**完整轨道。** 取标准基 $e_0,e_1,e_2$，置 $v_j=b e_j-D e_{j+1}-P e_{j+2}$。从 $z_0=a v_0$ 及任意 $u_0$ 出发。若 $z_k=a r^k v_j$，$j=k\bmod3$，则 $d_k=s r^k$ 且仅 $\xi_j=d_k$ 非零。由 $B(1-b)\ge l$、$P\ge C$ 可知截断后仍有 $\Delta=a r^k(B e_{j+1}+C e_{j+2})$。又
$$
 v_j-rv_{j+1}=e_j-B e_{j+1}-C e_{j+2}.
$$
故 $z_{k+1}=a r^{k+1}v_{j+1}$，$u_{k+1}=u_k-r^k\sqrt{\kappa-a^2N}$。由归纳，轨道无限且每步都达到根支最坏比。这里的零集有三个轮换起作用的面，最后的自由坐标补足步长。

### 1.6　[定位：必用] 两条障碍与量词界线

**定理 3，单轨道的必要条件。** 设 $S$ 是有限维非空闭凸集，$r=L/s<1$，$L<a-s$。若有一条无限非零轨道，其每步满足相同的误差、斜率、曲率条件并精确达到 $d_{k+1}=r d_k$，则
$$
 \boxed{\quad (1-r^2)\big((a-s)^2-L^2\big)\le\kappa r^2
 \quad\Longleftrightarrow\quad (a-s)/r+L\le1.\quad} \tag{1.4}
$$
特别是 $\kappa=0$ 时不可能。此结论不要求算子连续、单值乃至存在全域算子，只要求这些边首尾相接，且步骤 1.1 的顶点条件成立。

**证明。** 因 $d_{k+1}\le Lt_k\le Ld_k/s$ 取等，必有 $t_k=d_k/s=r^kt_0$。置 $p_k=P_Sx_k$，$n_k=(x_k-p_k)/d_k$，$f_k=(x_k-x_{k+1})/t_k$。由 $Q'_k(1)=2s\langle n_k,f_k\rangle$，斜率和顶点两侧合并得 $\langle n_k,f_k\rangle=a$。故 $f_k=a n_k+w_k$，其中 $w_k\perp n_k$，$\|w_k\|=\sqrt\kappa$。

几何尾长给 $x_k\to x_*\in S$，$V_k=(x_k-x_*)/t_k$ 有界，且 $V_k=f_k+rV_{k+1}$。关键是
$$
 \langle n_k,V_k\rangle=s+o(1).
$$
事实上 $\langle n_k,p_k-x_*\rangle\ge0$。任取使 $n_k$ 收敛的子列，极限 $n_*$ 由投影不等式属于 $N_S(x_*)$，故 $\langle n_*,p_k-x_*\rangle\le0$。又 $\|p_k-x_*\|=O(t_k)$，夹逼后得到该子列上 $\langle n_k,p_k-x_*\rangle/t_k\to0$。单位球面的紧性给出全列结论。

记 $U_k=\|V_k-\langle n_k,V_k\rangle n_k\|$，则
$$
 \|V_k\|^2-r^2\|V_{k+1}\|^2
 =2\langle V_k,f_k\rangle-1
 \le 2as-1+2\sqrt\kappa U_k+o(1).
$$
两端取前 $m$ 项平均，左边为 $(1-r^2)\operatorname{avg}(s^2+U_k^2)+o(1)$。利用 $2\sqrt\kappa U-(1-r^2)U^2\le\kappa/(1-r^2)$，令 $m\to\infty$，得 $(1-r^2)s^2\le 2as-1+\kappa/(1-r^2)$。代入 $a^2+\kappa=1$、$L=rs$ 化简即 (1.4)。一旦 (1.4) 失败，相同证明还排除距离比趋于 $r$ 的无限轨道，只需把上式中的精确关系替换为 $d_k/t_k\to s$、$t_{k+1}/t_k\to r$、$\langle n_k,f_k\rangle\to a$，它们分别由两支夹逼、比值恒等式、斜率与顶点夹逼而得。此处排除的是比值极限等于 $r$，没有排除稀疏子列达到该值。

**整线给出的另一条必要条件。** 因 $d_S$ 沿每条单位步方向 $f_j$ 为 $a$-Lipschitz，向两个无穷远端使用支撑下界 $d_S(x)\ge\langle n_k,x-p_k\rangle$，得 $|\langle n_k,f_j\rangle|\le a$ 对所有 $j,k$ 成立。故
$$
 (a-s)/r=\lim_k(-\langle n_k,V_{k+1}\rangle)\le a/(1-r),
 \qquad r\ge\frac{a-s}{2a-s}. \tag{1.5}
$$
即使 $\kappa$ 较大，足够小的 $r$ 仍被排除。

**定理 4，所有输入同时取等不可能。** 对任意 $L<a-s$，无论 $r$ 是否小于 1，非空真闭凸集 $S\subset\mathbb R^d$ 不允许每个 $x\notin S$ 都有一条满足原整线条件的等号边。这里甚至允许为每个输入单独挑选输出。证明分两种情形。

- 若 $S$ 满维，取内点 $o$ 及距其最近的边界点 $p$。以 $o$ 为心、$R=\|p-o\|$ 为半径的闭球包含于 $S$。在 $p$ 的任一单位外法向必须也是此球的外法向，故为 $n=(p-o)/R$。取 $x=p+\delta n$。取等将迫使 $t=\delta/s$、$\langle n,f\rangle=a$，于是
$$
 \|y-o\|^2=(R+\delta-\delta a/s)^2+\delta^2\kappa/s^2<R^2
$$
对充分小的 $\delta>0$ 一致成立。故 $d_y=0$，矛盾。
- 若仿射包是 $p+V$ 且 $V\ne\mathbb R^d$，取 $p\in\operatorname{ri}S$、单位 $n\perp V$、$x=p+\delta n$。整线 $a$-Lipschitz 与到仿射包的距离下界给 $\|P_{V^\perp}f\|\le a$。结合 $\langle n,f\rangle=a$ 得 $P_{V^\perp}f=an$。于是 $d_y\ge(a-s)t>Lt$，同样矛盾。

因此存在全域合法算子、存在等号边、存在无限等号轨道、每个输入都等号这四件事必须分别表述。定理 2 与定理 4 可同时成立。

### 1.7　[定位：扩展] 扩张轨道及去掉凸性后的分离

**严格根支，$r=L/s>1$。** 这一整区也有全域 Lipschitz 单值预解沿一条无限轨道取等。令
$$
 c=(a-s)/s>r,\quad l=L/a=r/(1+c),\quad
 \delta=\frac{c+r^2}{r(1+c)},\quad \gamma=\sqrt{1-\delta^2}.
$$
由 $(r-1)(c-r)>0$，$0<\delta<1$，且 $\delta>l$。在平面取两条单位边 $e_0=(1,0),e_1=(\delta,\gamma)$，外单位法向 $n_0=(0,-1), n_1=(-\gamma,\delta)$，$K=\operatorname{cone}\{e_0,e_1\}$，$S=K\times\mathbb R$。对 $x=(z,u)$ 取 $p=P_Kz,\ d=\|z-p\|$，令
$$
 h=\min\{cd,(ld+\gamma\|p\|)/(\delta-l)\},\qquad
 T(z,u)=\big(p-h(z-p)/d,\ u-\sqrt\kappa(d+h)/a\big)
$$
且 $d=0$ 时取恒等。$h$ 为 Lipschitz，$0\le h\le cd$。映射 $h(z-p)/d$ 在 $d=0$ 以 0 延拓仍然 Lipschitz，因为两单位残差方向之差至多为两残差之差范数的两倍除以两残差范数较大者。投影与残差映射都 1-Lipschitz，可由两条投影不等式相加得出。故 $T$ 全域 Lipschitz。

当 $d>0$，步长 $t=(d+h)/a$，$d/t\ge a/(1+c)=s$，输入单位法向与步方向的内积为 $a$，故斜率界成立。沿射线，平面位移长为 $at$，对任意 $p'\in K$ 展开到 $p'$ 的平方距离，归一化并减去 $a^2\theta^2$ 后为仿射，取下确界得整线凹性。若 $p\ne0$，写 $p=m e_i$，则输出平面点为 $m e_i-h n_i$，到锥距离为 $[\delta h-\gamma m]_+$，因为在另一条边上的投影系数为 $m\delta+h\gamma\ge0$。若 $p=0$，则 $(z-p)/d$ 位于锥的极锥内，反方向与 $K$ 的夹角最多为 $\pi/2-\arccos\delta$，故输出距至多 $\delta h$。两者均由截断得 $d_y\le l(d+h)=Lt$。

置 $m_*=(c\delta-r)/\gamma>0$，从 $z_0=m_*e_0+n_0$ 出发。由于 $c\delta-\gamma m_*=r=l(1+c)$，每次截断都容许 $h=cd$。恒等式 $m_*\delta+c\gamma=r m_*$ 与另一法向上的内积 $c\delta-m_*\gamma=r$ 给出
$$
 m_* e_i-c n_i=r(m_*e_{1-i}+n_{1-i}).
$$
故 $z_k=r^k(m_*e_{k\bmod2}+n_{k\bmod2})$，$d_k=r^k$，每一步都扩张至最坏比。临界 $r=1$ 另用 1.4，避免在 $\gamma=0$ 处分母失效。

**严格收缩，放开凸性。** 对所有 $L<a-s,\ 0<r<1$，可用闭图全域多值预解在一条完整轨道上取等。置
$$
 X_k=\frac{a r^k}{1-r},\qquad p_k=X_k-s r^k,\qquad
 E=\{0\}\cup\{p_k:k\ge0\},\quad S=E\times\mathbb R.
$$
在 $(X_k,u)$ 处唯一最近的第一坐标为 $p_k$，因为 $p_k<X_k$，若 $k\ge1$，另一侧最近候选的距离 $p_{k-1}-X_k=(a-s)r^{k-1}>s r^k$。给每个输入 $(X,u)$ 都提供基本分支
$$
 (p,\ u-\sqrt\kappa(X-p)/a),\qquad p\in P_E(X).
$$
非零边的 $d_x/t=a\ge s$，输出距为零，某个最近点给出的斜率即足够，曲率来自第一坐标位移占比 $a$ 的仿射下包络。再于所有 $(X_k,u)$ 增添输出 $(X_{k+1},u-\sqrt\kappa r^k)$。新增的步长为 $r^k$，前后距离为 $s r^k,Lr^k$，输入法向与步方向内积为 $a$，仍有整线曲率。新增分支的有限聚点若对应 $k\to\infty$，即 $(0,u)$ 上的恒等分支，故总图闭。沿新增分支迭代即为等号轨道。去掉凸性同时保留全域唯一 Lipschitz 的问题未由这个例子解决。

### 1.8　[定位：备选，适合附录] 固定维数和 Lipschitz 上界的精确可行性判别

(1.3) 是可构造的充分区，(1.4)–(1.5) 是必要区。**未把二者之间的全部参数化成有限个标量不等式。** 若需要覆盖每一个参数而不要求闭式，以下给出等价的有限前缀判别。它允许有限不可行证据，不能由有限个可行前缀断言无穷可行。

**命题。** 固定 $d\in\mathbb N$、预解 Lipschitz 上界 $K_0<\infty$、$L<a-s$、$0<r=L/s<1$。存在 $\mathbb R^d$ 上的全域单值 $K_0$-Lipschitz 预解，非空闭凸固定点集，所有边满足前述剖面条件，且有一条非零无限取等轨道，当且仅当下述每个有限系统都可行。维数和 $K_0$ 未预先固定时要在“所有前缀”之前量化同一对 $(d,K_0)$，其中 $K_0$ 可取正整数。

对第 $m$ 个系统，输入输出对 $(X_i,Y_i)$ 包括前 $m$ 条相接轨道边 $(x_j,x_{j+1})$、某个固定枚举的前 $m$ 个有理输入及其自由输出、$(0,0)$。取递增有限集合 $D_m\subset\mathbb Q$，包含 0、1，并集为 $\mathbb Q$。对每对和每个 $q\in D_m$，令 $Z_{iq}=Y_i+q(X_i-Y_i)$，增加投影变量 $P_{iq}$，简记 $E_{iq}=\|Z_{iq}-P_{iq}\|^2$、$t_i^2=\|X_i-Y_i\|^2$。施加以下至多二次的有限约束。

1. 输入输出对两两满足 $\|Y_i-Y_j\|^2\le K_0^2\|X_i-X_j\|^2$。所有采样点两两满足 $\langle Z_{iq}-P_{iq},P_{jp}-P_{iq}\rangle\le0$，并令原点对的投影为 0。
2. 每对都满足 $E_{i0}\le L^2t_i^2$、$\langle X_i-Y_i,Y_i-P_{i1}\rangle\ge-\sigma E_{i1}$。函数值 $E_{iq}-a^2 q^2 t_i^2$ 在 $D_m$ 上满足每个递增三元组的割线斜率非增。
3. 轨道第 $j$ 步 $(j=0,\ldots,m-1)$ 强制 $t_i^2=r^{2j}$、$E_{i1}=s^2 r^{2j}$、$E_{i0}=s^2r^{2j+2}$，另加 $\|x_0\|\le1/(1-r)$。

**证明。** 必要性由平移轨道极限到原点、统一缩放首步为 1，代入真实投影即得。反向对 $m\to\infty$ 取可行解。由首点界和步长界，轨道变量有界。每个固定有理输入的输出因原点对和 Lipschitz 约束有界。每个固定采样点由对 0 的投影不等式有 $\|P_{iq}\|\le\|Z_{iq}\|$。有限维对角子列给全部约束的同时极限。以全部极限 $P_{iq}$ 的闭凸包为 $S$，两两法向约束对闭凸包延拓，故每个 $P_{iq}$ 恰为 $P_S Z_{iq}$。以有理输入的输出唯一 Lipschitz 延拓得 $T$，两两约束保证轨道对也落在同一个图上。由投影和距离连续，稠密射线三元组给整线凹性，稠密输入给全域三条件。固定点由误差界必在 $S$，反过来 $X\in S$ 时若 $TX\ne X$，斜率约束成为 $-\|X-TX\|^2\ge0$，不可能。故 $S=\operatorname{Fix}T$。按 1.4 将 $T$ 实现为预解即证。

若只问是否有一条几何轨道，可以删去有理输入及 Lipschitz 约束，保留原点对与投影约束，同一证明给相应充要条件。再增一条自由轴，将零集扩为 $S\times\mathbb R$，给每个 $(x,u)$ 附加分支 $(P_Sx,u-\sqrt\kappa d_S(x)/a)$，并在轨道上保留原来的相接边（自由轴恒为零），便得闭图全域多值预解。附加分支合法的验证与 1.7 相同。

### 1.9　[定位：必用，削弱曲率假设] 只检查实际更新线段时的精确结果

设误差界和斜率界不变，将曲率条件降为 $Q-a^2\theta^2$ **仅在 $[0,1]$ 上凹**。以下仍允许改变有限维欧氏空间维数。

**定理 5，闭凸情形。** 若 $S$ 闭凸，第 1.2 节的非空性和全参数精确最坏比完全不变。因而在闭凸像集下，获取根支不需要检验超过实际更新线段的曲率。

**证明。** 写 $D(\theta)=\sqrt{Q(\theta)}$。因 $S$ 凸，取两端最近点的凸组合即得 $D$ 凸。在区间任意两点 $u,v$ 及其中点 $m$ 上，
$$
 \tfrac12(D(u)-D(v))^2
 \le Q(u)+Q(v)-2Q(m)\le\tfrac12 a^2(u-v)^2.
$$
左式由中点凸性，右式由短段曲率。故 $D$ 在该段 $a$-Lipschitz，特别是 $|Q'_-(1)|\le2az$ 且 $|z-w|\le a$。这正是 1.2 上界所用的全部整线信息。原取等构造已经满足整线条件，故结论成立。对半正定度量可在闭凸像集 $AS$ 上直接使用此上界。

**定理 6，任意非空闭集。** 记
$$
 P(u)=\sigma u^2+(1+2\sigma)u+\sigma a^2-\kappa,\qquad
 h_0=\frac{1+\sqrt{1+4\sigma}}{2\sigma},\qquad R=\sqrt{h_0^2+2h_0+a^2}.
$$
当 $\sigma=0$ 取 $h_0=R=\infty$。短段剖面类非空当且仅当 $P(L)\ge0$。非空时令 $u=\min\{L,R\}$，其最大比为
$$
 \boxed{\rho_{[0,1]}=\begin{cases}
 L/s,& L<a-s,\\
 u/W(u),& L\ge a-s.
 \end{cases}} \tag{1.6}
$$
因此，**对任意闭集，原稿两段式 $T_\kappa(L)$ 仍是最优一致严格收缩阈值。** 仅保证收缩与有限长度时，原文 (K) 可统一缩短到 $[0,\lambda]$。这一推论用于无松弛更新，不能替代其他松弛步跨越区间上的曲率检查。

**证明，必要性和上界。** 归一距离 $D$ 总是 1-Lipschitz，故 $Q'_+(0)\le2w,\ Q'_-(1)\ge-2z$。在两个端点分别使用短段二次支撑，与能量式合并得
$$
 W(w)^2\le z^2\le w^2+2w+a^2,\qquad w^2\le z^2+2z+a^2.
$$
由
$$
 (1+2\sigma)(w^2+2w+a^2)-(w^2+2-a^2)=2P(w)
$$
可知 $P(w)\ge0$，从而 $P(L)\ge0$。**独立核对 $\sigma=0$ 端点。** 短段凹性直接给
$$
 2w\ge Q'_+(0)\ge Q'_-(1)-2a^2\ge 2\kappa.
$$
故此时必须 $L\ge w\ge\kappa$，与 $P(L)=L-\kappa$ 一致。若 $L=\kappa>0$，各处取等，短段剖面被迫为 $Q(\theta)=\kappa^2+2\kappa\theta+a^2\theta^2$。下文平面构造的根号内为 $G(v)=\kappa(2\kappa v+a^2 v^2)$，在 0 取零，在其余区间非负，故边界也能实现。

若 $s\le a$ 却 $z<s$，则
$$
 0<2(1-\sigma z^2)\le Q'_-(1)\le z^2+a^2-w^2<2a^2.
$$
此时顶点 **自动** 落在 $(0,1)$，由 1.1 得 $z\ge s$，矛盾。特别地，严格根支完全由短段条件推出。

能量上界始终给 $w/z\le L/W(L)$。当 $\sigma>0$ 时，$\sigma h_0^2=1+h_0$ 且 $W(R)=h_0$。在 $z\le h_0$ 用 $w^2/z^2\le1+2\sigma-(2-a^2)/z^2$，在 $z\ge h_0$ 用 $w^2/z^2\le1+2/z+a^2/z^2$，均得 $w/z\le R/h_0$。这证明 (1.6) 的上界。

**证明，可达性。** 当 $L<a-s$ 时用第 1.2 节的锥。否则由 $R>a$ 得 $u\ge a-s$，且 $P(u)\ge0$。后者在 $u=R<L$ 时由 $W(R)=h_0<R$ 可见。取
$$
 z=W(u),\qquad b=(z^2-u^2-a^2)/2,\qquad
 Q_0(\theta)=u^2+2b\theta+a^2\theta^2.
$$
先证 $G(v)=Q_0(v)-(b+a^2v)^2\ge0$ 对 $v\in[0,1]$ 成立。因 $G'(v)=2\kappa(b+a^2v)$，只需分三种情形。

- $b\ge0$ 时，$P(u)\ge0$ 即 $b\le u$，故 $G(0)\ge0$。
- $b\le-a^2$ 时，$b+a^2=1-\sigma z^2\ge-z$，因为 $z\le h_0$，故 $G(1)\ge0$。
- $-a^2<b<0$ 时最小值为 $u^2-b^2/a^2$。若 $u\ge a$ 则 $b\ge-au$ 自动成立。若 $u<a$，则 $0<a-u\le s$，故 $1-a(a-u)-\sigma(a-u)^2\ge0$，由第 1.2 节第三个恒等式得 $z^2\ge(u-a)^2$，即 $b\ge-au$。

在平面取紧集及单位步
$$
 S=\{(v-b-a^2v,\sqrt{G(v)}):0\le v\le1\},\qquad y=(0,0),\quad x=(1,0).
$$
点 $(\theta,0)$ 到参数 $v$ 对应点的平方距离恰为 $Q_0(\theta)+\kappa(\theta-v)^2$。故短段上取下确界得到 $Q=Q_0$，输入左导 $Q'_-(1)=2-2\sigma z^2$，输出距为 $u$，达到 (1.6)。这也证明非空性。

若 $L<a-s$，则 $L<a/2$ 时根阈值最大，$L\ge a/2$ 时 $s<a-L\le L$ 使根比大于 1，且此时 $W(L)<s$ 令能量比也大于 1。若 $L\ge a-s$ 且 $L<a/2$，则 $s\ge a-L>L$，又 $W(L)\ge L$ 实为严格不等式，因为 $s\le a$ 时 $W(L)\ge s$，$s>a$ 时 $W(0)>a$。若 $L\ge a-s,\ L\ge a/2$，直接比较能量比和 1 即可，截断值 $R/h_0>1$ 不改变结论。临界可达性已有闭凸实例。综上，非空时严格收缩恰等价于 $\sigma<T_\kappa(L)$。

**短段与整线确有差异。** 取 $a=1/2,\ \sigma=0,\ L=1$。有 $P(L)=1/4$，短段例给 $z=\sqrt{11}/2<s=2$，比值 $2/\sqrt{11}>1/2=L/s$。所以短段上不能对任意非凸集无条件套用根支。这里整线类为空。另取 $a=1/2,\sigma=2,L=4$，两类均非空，短段最大值 $\sqrt{13}/2$ 和整线最大值 $1+(\sqrt{33}-1)/8$ 不同，差异出现在扩张区。

### 1.10　[定位：验算] 复核范围及尚未覆盖的量词

运行 `python verify_m1.py`。脚本用 SymPy 核对顶点、分支、临界、扩张和障碍恒等式，用有理数逐点检查参数区、闭凸锥、带状映射和三坐标截断，另以有理数检验 Hilbert 反例的有限截断。实际运行通过了 23 项符号恒等式、13,829 个整线参数样本（含 173 个平局、33 个临界）、18,432 个短段样本（含 7 个零亏损的非零曲率边界点）、871 条带状非零边、3,375 个正交锥输入和 120 步连续精确取等递推。完整摘要见同目录 `verification-results.txt`。稠密性、紧性与无限轨道结论由上述证明承担，有限采样不作证明。

第 1.2 节与第 1.9 节覆盖允许变维时的整线与短段一步最坏值。第 1.5 节给严格收缩时单条无限轨道的开参数区，所构造的预解是非线性的。第 1.6 节排除所有非解输入都取等，也排除若干参数上的单条闭凸轨道。第 1.8 节是含无穷量词的等价判别，尚未化为全参数的有限终止算法。若附加任意两图点的次单调性、限制图外分支、规定某个原始分裂结构或要求生成算子 $F$ 本身单值，应重新做可达性分析。

## 模块二　非线性误差界、轨道收敛和同量词阈值

本节对应 03-main.tex 第 407–482、597–731、854–860 行与审稿意见 L2。只讨论精确、无松弛、固定度量的近端步。先给出任意严格递增误差函数的标量界，再解决 Hölder 速率、步长可和性和比较定理。全文的锐性都有明确对象。一次距离比、整条轨道、限制图和全图分别陈述。

**主要结果。** 在输入最近点条件下，距离收敛与迭代点收敛分开。对 $\psi(t)=A_0t^{1/q}$、$0<q<1$，令 $p=1/q$，$c=1+\kappa$。决定精确最坏距离速率的量为

$$
\Theta=\limsup_{r\downarrow0}\frac{2\sigma(r)}{cA_0^2r^{2p-2}}.
$$

$\Theta<1$ 给出显式渐近常数，$\Theta=1$ 允许恒距轨道。$\sigma=0$ 时，单靠最近点假设能对所有轨道保证有限长度的精确积分条件为 $\int_0^\epsilon t/\psi(t)\,dt<\infty$。对幂函数，这要求 $q>1/2$。经典最大单调情形的全解 Fejér 性另能保证点收敛。文献比较中，Luke–Tam 原印本的同半径球结论有一个二维线性反例。保留其图假设，改为内外两球后，可以证明更大的阈值。Alcantara 固定步证明中的两个已有估计合起来已经给出零曲率两支。

### 2.1　[定位：必用] 假设、尺度和单步界

在有限维实空间令 $M\succeq0$、$A=M^{1/2}$，$S=\operatorname{zer}F$ 非空闭，$AS$ 闭。记 $d(x)=d_{AS}(Ax)$。固定 $\lambda>0$。对每一允许的输入 $x$，指定非空选值集

$$
\mathcal J(x)\subseteq\{y:M(x-y)\in\lambda F(y)\}.
$$

没有选支限制时取全部值。所有边假设都量化到每个 $y\in\mathcal J(x)$。写

$$
s=x-y=\lambda v,\qquad h=\|s\|_M,\qquad r=d(x),\qquad u=d(y),\qquad c=1+\kappa.
$$

取严格递增函数 $\psi:[0,\infty)\to[0,\infty)$，$\psi(0)=0$，无须连续或满射。取有限值函数 $\sigma:[0,\infty)\to[0,\infty)$，约定 $\sigma(0)=0$。要求

$$
\psi(u)\le h=\lambda\|v\|_M. \tag{2.1}
$$

当 $M=I$、$d_S(y)\le\ell\, d(0,F(y))^q$ 时，(2.1) 中 $\psi(t)=\lambda(t/\ell)^{1/q}$。$q=1$ 即 $\psi(t)=t/L$、$L=\ell/\lambda$。对半正定 $M$ 不把 $v$ 当作 $F(y)$ 中的元素。真实关系是 $Mv\in F(y)$。反过来，在 $M=I$ 下，若所有图点 $(y,w)$ 都受 (2.1) 约束，取 $x=y+\lambda w$ 并对 $w$ 取下确界，才直接得到 $\psi(d_S(y))\le\lambda d(0,F(y))$。空值时约定右端无穷大。仅对局部输入或选支检验时不能这样倒推。

对 $h>0$，令

$$
Q(t)=d(y+ts)^2,\qquad H(t)=Q(t)-t^2h^2.
$$

这是原文剖面按步长换元并乘回 $h^2$ 后的量。要求

$$
H'_-(1)\ge-2\sigma(r)r^2,\qquad H(t)+\kappa h^2t^2\ \text{在 }[0,1]\text{ 上凹},\qquad \kappa\ge0. \tag{2.2}
$$

第一条等价于某个 $p_x\in P_{S,M}(x)$ 满足 $\langle s,y-p_x\rangle_M\ge-\sigma(r)r^2$。确实，展开后 $H$ 是一族仿射函数的下确界，斜率为 $2\langle s,y-p\rangle_M$。任意在 $1$ 处活跃的斜率给出左导下界。对 $t\uparrow1$ 取 $t$ 处活跃点，左差商上界是其斜率。投影在 $A$ 像空间局部有界且图闭，取收敛子列便知左导等于活跃斜率的最大值。对右导同理取最小值。$\kappa=0$ 时凹性在整线自动成立。

**定理 2.1（一般单步界）。** 设 (2.1)–(2.2) 成立。令 $W(r)=(1+2\sigma(r))r^2$。则

$$
u^2+c h^2\le W(r),\qquad u^2+c\psi(u)^2\le W(r). \tag{2.3}
$$

能量支已经给出 $h\le\sqrt{(1+2\sigma(r))/c}\,r$。若 $0\le\kappa<1$，记 $a=\sqrt{1-\kappa}$。另假设同一凹性在包含 $[0,1]$ 和 $t_*=1-Q'_-(1)/(2a^2h^2)$ 的区间上成立，则

$$
h\le b(r)r,\qquad b(r)=\frac{a+\sqrt{a^2+4\sigma(r)}}2,\qquad \psi(u)\le b(r)r. \tag{2.4}
$$

对 $\kappa\ge1$ 只用 (2.3)。在不使用 (2.4) 时，以下公式删去含 $b$ 的约束。令

$$
E(r)=\sup\{t\ge0:t^2+c\psi(t)^2\le W(r),\ \psi(t)\le b(r)r\}.
\tag{2.5}
$$

则 $u\le E(r)$。当 $\psi$ 连续、严格递增且无界时，$E(r)$ 是 $(\operatorname{id}^2+c\psi^2)^{-1}(W(r))$ 和 $\psi^{-1}(b(r)r)$ 的较小值。一般情形直接用 (2.5)。对 $r>0$，

$$
E(r)<r
\ \Longleftrightarrow\
2\sigma(r)r^2<c\psi(r-)^2
\quad\text{或}\quad b(r)r<\psi(r-).
\tag{2.6}
$$

这里 $\psi(r-)$ 是左极限。若有跳跃，把它换成 $\psi(r)$ 会混淆逐边严格下降与统一收缩。

**证明。** $h=0$ 时 (2.1) 推出 $u=r=0$。$h>0$ 时，凹函数在 $1$ 处的左支撑线给出

$$
Q(t)\le r^2+Q'_-(1)(t-1)+(1-\kappa)h^2(t-1)^2,\qquad
Q'_-(1)\ge2h^2-2\sigma(r)r^2.
$$

取 $t=0$ 即得 (2.3)，同时排除 $r=0$ 的非零步。可在 $t_*$ 代入时，由 $Q(t_*)\ge0$ 得 $|Q'_-(1)|\le2ahr$，继而 $h^2-ahr-\sigma(r)r^2\le0$，这就是 (2.4)。若 (2.6) 右侧有一条成立，则全部充分靠近 $r$ 的左邻域点及更大点都被排除。若两条都不成立，所有 $t<r$ 满足两个约束，故 $E(r)\ge r$。证毕。

**关于 $\kappa\ge1$。** 若要求整线凹性且 $h>0$，$\kappa>1$ 时上面的二次上界在远处为负，矛盾。$\kappa=1$ 时 $Q$ 是整线上非负凹函数，只能为常数，故 $u=r$。单段曲率与整线曲率的适用范围不同。

#### 整线曲率下的精确可行域

**定理 2.2。** 取 $0\le\kappa<1$、$r>0$、$h>0$、$u\ge0$。在整线版本的 (2.1)–(2.2) 下，存在一个闭凸集与一条具有这三个标量的欧氏边，当且仅当

$$
\max\{\psi(u),|r-u|/a\}\le h\le b(r)r,\qquad
u^2+ch^2\le W(r). \tag{2.7}
$$

同一必要性对任意闭集成立。若固定 $r$ 的剖面类非空且 $E(r)\le r$，则 $E(r)$ 正是这类闭凸剖面的输出距离上确界。$\psi$ 连续时可取到。这里的锐性固定输入距离，没有对所有迭代步施加相同的几何构造。

**证明。** 把定理 2.1 的二次支撑式用在任意 $t_0$，全线非负性给出 $|Q'_-(t_0)|\le2ah\sqrt{Q(t_0)}$。代回得 $\sqrt{Q(t)}\le\sqrt{Q(t_0)}+ah|t-t_0|$。互换两点可得 $|r-u|\le ah$。其余必要条件来自定理 2.1。

若 $ah\le r+u$，由三角形条件可在法平面取长度为 $r,u$、间距为 $ah$ 的向量 $z,z'$。在 $\mathbb R\times\mathbb R^2$ 取 $S=\mathbb R\times\{0\}$，$x=(0,z)$，$y=(\sqrt\kappa h,z')$。这时 $Q''=2a^2h^2$，$H'_-(1)=r^2-u^2-ch^2$，满足所需不等式。若 $ah>r+u$，置 $w=ah-r-u$，取带状集 $S=\mathbb R\times[0,w]$，$x=(0,-r)$，$y=(\sqrt\kappa h,w+u)$。沿线 $Q$ 在带内为零，在两侧各为平方函数，一阶导连续且几乎处处 $Q''\le2a^2h^2$，故满足曲率要求。这时 $H'_-(1)=2ahr-2h^2$，所需斜率条件等价于 $h\le b(r)r$。

最后，取可行输出 $u_0$。对满足 (2.5) 中两个约束的 $u\in[u_0,r]$，令 $h=\max\{\psi(u),(r-u)/a\}$。其第二项不超过 $u_0$ 所对应的原步长，故 $h\le b(r)r$。函数 $t\mapsto t^2+c(r-t)^2/a^2$ 凸，在 $u_0,r$ 处均不超过 $W(r)$，故 (2.7) 的能量不等式也成立。$h>0$ 来自 $r>0$。向 $E(r)$ 取上确界即可。证毕。

特别地，若 $\psi$ 在 $r$ 连续，$L_r=r/\psi(r)$，则两支同时可用时，(2.6) 恰为

$$
\sigma(r)<T_\kappa(L_r),\qquad
T_\kappa(L)=
\begin{cases}
(1-aL)/L^2,&0<L<a/2,\\
c/(2L^2),&L\ge a/2 .
\end{cases} \tag{2.8}
$$

这是因为两条界分别给出 $c/(2L^2)$ 与 $(1-aL)/L^2$，后者减前者为 $a(a-2L)/(2L^2)$。在等号处取 $u=r$、$h=\psi(r)$，(2.7) 给出闭凸极值边。若 $\psi(t)=t/L$，(2.5) 直接化为 $\rho r$，其中

$$
\rho=\min\left\{Lb,\frac{L\sqrt{1+2\sigma}}{\sqrt{L^2+c}}\right\}.
\tag{2.9}
$$

将 $L_r$ 代进线性公式 (2.9) 通常不能得到非线性距离比。$L_r$ 在这里仅用于判定临界点 $u=r$。

### 2.2　[定位：必用] 从距离到点列

**定理 2.3（局部与全局）。** 在选定输入区的每条允许边上假设 (2.1)–(2.2)，并在需要时加 (2.4) 的延伸条件。固定 $R>0$。若

$$
\forall \epsilon\in(0,R],\qquad
\sup_{\epsilon\le r\le R} E(r)/r<1, \tag{2.10}
$$

则从 $r_0=d(x^0)\le R$ 开始，任何留在该区内的轨道都有 $r_k\downarrow0$，其中 $r_k=d(x^k)$。输入区正向不变时自动适用。若全空间上条件对每个有限 $R$ 成立，就得到任意初值的距离收敛。连续 $\psi,\sigma$ 且 (2.6) 在 $(0,R]$ 成立时，(2.10) 自动成立。

以下任一条件可同时给出有限长度与局部化。设 $h_k=\|x^{k+1}-x^k\|_M$。

1. 若 $E(r)\le \rho r$、$h\le Br$，$0\le\rho<1$，取 $\mathcal L(r)=Br/(1-\rho)$。
2. 若 $\bar\sigma=\sup_{0<r\le R}\sigma(r)<\infty$，令 $B=\sqrt{(1+2\bar\sigma)/c}$。若存在 $0<\eta<1$、$0\le\theta<1$ 使得在 $0<r\le R$ 上
   $$
   2\sigma(r)r^2\le\theta c\,\psi(\eta r)^2,\qquad
   \int_0^R\frac{t}{\psi(t)}\,dt<\infty,
   \tag{2.11}
   $$
   取
   $$
   \mathcal L(r)=
   \frac{B}{1-\eta}\,r+
   \frac{2}{c(1-\theta)}\int_0^r\frac{t}{\psi(\eta t)}\,dt .
   \tag{2.12}
   $$
   此时无需另验 (2.10)。

结论为 $\sum_{j\ge k}h_j\le\mathcal L(r_k)$，且 $Ax^k\to z^\infty\in AS$、$\|Ax^k-z^\infty\|\le\mathcal L(r_k)$。若 $M\succ0$，则 $x^k$ 收敛到 $S$ 中一点。对局部输入区 $U=A^{-1}(V)$，其中 $V$ 在 $\operatorname{ran}A$ 内开，只需

$$
x^0\in U,\quad r_0\le R,\quad
\mathcal L(r_0)<\operatorname{dist}(Ax^0,\operatorname{ran}A\setminus V).
\tag{2.13}
$$

此时无需预设正向不变，所有选支均留在 $U$，极限像位于 $V\cap AS$。$M\succ0$ 时任意开集 $U$ 可写成该形式。$M$ 奇异时，若区域在核方向另有限制，需要单独证明这些限制一直成立。

**证明。** 在 (2.10) 下，若下降距离的极限 $r_*>0$，取 $\epsilon=r_*$ 会得到统一几何下降，矛盾。连续情形若紧区间上存在 $E(r_j)/r_j\to1$，取 $r_j$ 的收敛子列及逼近上确界的可行输出，连续性给出极限处 $u=r$ 可行，与 (2.6) 矛盾。有限终止后 $r=h=0$。

第一种情形用几何级数。第二种情形，在 $u\ge\eta r$ 时由 $h\ge\psi(u)$ 得

$$
r^2-u^2\ge c(1-\theta)h^2,\qquad
h\le\frac{r^2-u^2}{c(1-\theta)\psi(\eta r)}
\le\frac{2}{c(1-\theta)}\int_u^r\frac{t}{\psi(\eta t)}\,dt .
$$

在 $u<\eta r$ 时，由 (2.3) 得 $h\le Br\le B(r-u)/(1-\eta)$。两个情形都导出 $h\le\mathcal L(r)-\mathcal L(u)$。若正极限存在，最终必有 $u\ge\eta r$，此时每步平方距离至少下降 $c(1-\theta)\psi(\eta r_*)^2>0$，矛盾。此距离结论不需要积分收敛。

逐步求和得到任意有限段的长度上界。若 (2.13) 成立，考虑首个可能出界的步，以上估计已包含该最后一步，故不可能出界。有限长度使 $Ax^k$ 为 Cauchy 列。闭性给出极限属于 $AS$，严格内距保证极限在 $V$。证毕。

**更一般的局部判据。** 只要有任意趋零的函数 $\mathcal L$ 满足 $h\le\mathcal L(r)-\mathcal L(u)$，上述局部化证明原样适用。若只有距离下降，整管 $\{d<R\}$ 仍正向不变。若像空间中的解 $\bar z$ 孤立且 $h\le Br$，取小球使其内最近解仅为 $\bar z$，再选足够小的初始球，使其半径乘 $1+B$ 仍落在前一小球内。以 $r_k=\|Ax^k-\bar z\|$ 归纳即可得到点收敛，即使积分发散也成立。若对所有解都满足 Fejér 不等式，则对 $m\ge k$、任意 $z\in AS$ 有 $\|Ax^m-Ax^k\|\le2\|Ax^k-z\|$，取下确界给出 $2r_k$，也足以保证点收敛。

**半正定度量的限制。** $M=\operatorname{diag}(1,0)$、$\lambda=1$、$F(u,w)=(u,0)$ 时，预解允许任意 $(u/2,w')$。$\psi(t)=t$、$\sigma=\kappa=0$ 有效，像距离每步减半，而 $w'=w+1$ 使原序列无界。

#### 积分条件的反向构造

**定理 2.4。** 在 $\kappa=\sigma=0$ 的全部最近点模型中，$\int_0^\epsilon t/\psi(t)\,dt<\infty$ 是对所有全局轨道保证有限长度的充要条件。当积分发散，可取欧氏平面上一支处处有值的预解、仿射零点集，令 $d(x^k)\to0$ 而 $\|x^k\|\to\infty$，初始距离可任意小。

**证明。** 充分性由定理 2.3 的有界亏损版本给出。必要性先假设 $\psi$ 连续。对 $r>0$ 取唯一 $0<u<r$ 满足 $h^2=r(r-u)$、$h=\psi(u)$，存在唯一性来自两边分别严格递减和严格递增。令 $S=\mathbb R\times\{0\}$，$x=(w,\pm r)$，

$$
Jx=(w+h\sqrt{u/r},\ \pm u),\qquad J|_S=I,\qquad F=J^{-1}-I
\tag{2.14}
$$

（逆为关系，$\lambda=1$）。于是 $\operatorname{Fix}J=\operatorname{zer}F=S$，$J_F=J$。法向步长为 $r-u$，切向步长为 $h\sqrt{u/r}$，平方和为 $h^2$。对最近点 $(w,0)$，$\langle x-Jx,Jx-(w,0)\rangle=(r-u)u-h^2u/r=0$。整线曲率满足 $\kappa=0$。距离降至零，因为正极限会使每步下降 $h^2/r$ 有正下界。又

$$
\int_u^r\frac{t}{\psi(t)}\,dt
\le\frac{r^2-u^2}{2h}\le h,\qquad
0\le h-h\sqrt{u/r}\le h^2/r=r-u.
$$

积分发散迫使总步长发散，第二式说明切向位移总量也发散，方向始终相同。

任意严格递增的 $\psi$ 只需处理跳跃。积分发散必有 $\psi(0+)=0$。取下降曲线 $h=\sqrt{r(r-u)}$ 与递增函数 $u\mapsto\psi(2u)$ 补入竖直跳段后的交点，即 $\psi(2u-)\le h\le\psi(2u+)$。存在性可由取集合 $\{v\in(0,r):\sqrt{r(r-v)}>\psi(2v)\}$ 的上确界得到，交点在 $(0,r)$，且因一方严格下降而唯一。现在 $h\ge\psi(u)$，$t\ge u$ 时 $\psi(3t)\ge h$。将积分中的分母换成 $\psi(3t)$，同一估计仍成立，变元代换说明积分仍发散。证毕。

这一反例也解释了局部化的限制。若只在有界球内知道边假设，起点靠近解并不能阻止切向漂移使轨道离开该球。

### 2.3　[定位：必用] Hölder 阶、锐常数与非单调轨道

**定理 2.5。** 令 $\psi(t)=A_0t^p$、$A_0=\lambda\ell^{-1/q}>0$、$p=1/q>1$，$C=cA_0^2$，假设

$$
\Theta=\limsup_{r\downarrow0}
\frac{2\sigma(r)}{C r^{2p-2}}<1. \tag{2.15}
$$

取 $\Theta<\theta_0<1$ 并缩小 $R$ 使 $2\sigma(r)\le\theta_0 C r^{2p-2}$ 对 $0<r\le R$ 成立。对该范围内任意允许边，

$$
u^2+C u^{2p}\le r^2+\theta_0 C r^{2p}.
\tag{2.16}
$$

取 $\theta_0^{1/(2p)}<\eta<1$，令
$$
D=\min\{(p-1)C(\eta^{2p}-\theta_0),\
(\eta^{-2(p-1)}-1)R^{-2(p-1)}\}>0.
$$

凡 $0<r_0\le R$ 且每步有定义并受控的轨道，都满足

$$
r_k\le(r_0^{-2(p-1)}+Dk)^{-1/(2(p-1))},\qquad
\limsup_{k\to\infty} k^{1/(2(p-1))}r_k
\le[(p-1)(1-\Theta)C]^{-1/(2(p-1))}.
\tag{2.17}
$$

全局版本可取任意 $R$，前提是每个有限 $R$ 上该比值有严格小于 $1$ 的统一上界。若仅近零有 (2.15)，可先以 (2.10) 确保进入小管。局部输入区为完整小管时，(2.16) 自行保证正向不变。对一般开集，可用定理 2.3 的内距、孤立解或全解 Fejér 条件之一确保轨道留在区内。

**证明。** (2.16) 直接来自 (2.3)，并且 $r>0$ 蕴含 $u<r$。$u=0$ 时距离有限终止。其余情形令 $\beta=r^2$、$\beta'=u^2$、$z=\beta'/\beta$。若 $z\ge\eta^2$，则

$$
(\beta')^{1-p}-\beta^{1-p}
=(p-1)\int_{\beta'}^\beta t^{-p}\,dt
\ge(p-1)\frac{\beta-\beta'}{\beta^p}
\ge(p-1)C(z^p-\theta_0).
$$

若 $z<\eta^2$，左端至少为 $(\eta^{-2(p-1)}-1)R^{-2(p-1)}$。相加得首界，从而 $r_k\to0$。对逆幂差的任意子列，再取使 $z$ 收敛的子列。若其极限小于 $1$，差趋于无穷。若为 $1$，以上积分界中将 $\theta_0$ 换为实际比值 $2\sigma(r)/(Cr^{2p-2})$，得到下极限至少 $(p-1)C(1-\Theta)$。取算术平均再还原即可。证毕。

因此 $\kappa=\sigma=0$ 时，$r_k=O(k^{-q/(2(1-q))})$。这与 [Li–Mordukhovich 作者稿，第 7.2、7.3(i) 定理](https://web.maths.unsw.edu.au/~gyli/papers/lm-subreg12final.pdf) 的固定步最大单调距离阶相同。在该共同情形，对任何零点 $p_0$，$\langle x-y,y-p_0\rangle\ge0$ 直接给出全解 Fejér 不等式，起点位于次正则球内即可。本文仅靠最近点条件时没有这条保证。相同 $A_0,\Theta$ 下，$\kappa>0$ 使 (2.17) 的上界常数乘上 $(1+\kappa)^{-q/(2(1-q))}$，这是额外曲率信息带来的变化。

若 $q>1/2$，在 (2.11) 取 $\theta=\theta_0/\eta^{2p}$，(2.12) 中的积分为 $r^{2-p}/[A_0\eta^p(2-p)]$。于是剩余长度和像空间点误差均为 $O(r_k^{2-p})=O(k^{-(2q-1)/(2(1-q))})$。若 $q\le1/2$，定理 2.4 已证明仅靠最近点条件不能普遍保证点收敛。

**其余阶与变步。** $q=1$ 时用 (2.9)。对 $q>1$，若 $\sigma\le\bar\sigma$ 局部有界，记 $B=\sqrt{(1+2\bar\sigma)/c}$，(2.3) 推出 $u\le(B/A_0)^q r^q$，在足够小的管内可用几何长度界并获得距离的 $Q$ 超线性收敛。整线 $\kappa>0$ 且 $\sigma(r)\to0$ 时还要核验非空性。对 $0<\kappa<1$，(2.7) 会给出 $1-u/r\le ab(r)\to1-\kappa<1$，与 $u/r\to0$ 矛盾。对 $\kappa=1$ 的整线限制见定理 2.1 后的说明。

对变步 $\lambda_k>0$，若同一 $\ell$ 的 Hölder 误差界适用于每步、$\sigma=0$、$0<q<1$，令 $C_k=c\lambda_k^2\ell^{-2/q}$。当 $r_0>0$ 且轨道留在受控区时，就有

$$
r_k\le\left[r_0^{-2(p-1)}
+d_*\sum_{j<k}\min\{C_j,C_j^{(p-1)/p}\}\right]^{-1/(2(p-1))},
\qquad d_*=\min\{(p-1)2^{-p},(1-2^{1-p})r_0^{-2(p-1)/p}\}.
\tag{2.18}
$$

证明仍按 $z=\beta'/\beta$ 分段。$z\ge1/2$ 时逆幂差至少为 $(p-1)2^{-p} C_k$。$z<1/2$ 时差至少为 $(1-2^{1-p})(\beta')^{1-p}$，而 $C_k(\beta')^p\le\beta\le r_0^2$，故此时 $C_k^{(p-1)/p}$ 的系数可取 $(1-2^{1-p})r_0^{-2(p-1)/p}$。将这两项系数取小即得 (2.18)。这重现上述作者稿第 7.2 定理中步长求和的幂次。$q=1$、$\sigma=0$ 时逐步因子为 $\ell/\sqrt{\ell^2+c\lambda_k^2}$，$\lambda_k\to\infty$ 给出距离超线性。变步不会自动保证迭代所在区域。

#### 同一预解上达到渐近常数

以下构造同时给出正例、临界反例和无统一余量时的慢速反例。取 $0\le\kappa<1$、$\lambda=1$、$M=I$，$\ell=A_0^{-q}$。令 $S=\mathbb R^2\times\{0\}\subset\mathbb R^2\times\mathbb R^2$，$x=(w,z)$、$r=\|z\|$。对 $0<r\le R$，指定 $0\le\theta(r)\le1$，记

$$
\sigma(r)=\tfrac12\theta(r)C r^{2p-2},\qquad
u^2+C u^{2p}=r^2+\theta(r)C r^{2p},\qquad h=A_0u^p .
\tag{2.19}
$$

左端严格递增，唯一根满足 $0<u\le r$。当 $r\downarrow0$，$u/r\to1$，因为 $0\le r^2-u^2\le Cr^{2p}$。记 $e=z/r$，$K$ 为逆时针直角旋转，置

$$
\delta=\frac{h^2-\sigma(r)r^2}{ahr},\qquad
d_N=ah\bigl(\delta e+\sqrt{1-\delta^2}Ke\bigr),\qquad
J(w,z)=\left(w-\frac{\sqrt\kappa}{a}d_N,\ z-d_N\right).
\tag{2.20}
$$

这里 $a=\sqrt{1-\kappa}$。$\delta=O(r^{p-1})$，故存在统一的小 $R$。例如 $CR^{2p-2}\le3/4$ 给出 $u\ge r/2$，再取 $(1+c/2)2^p A_0R^{p-1}\le a$ 即可。取 $J|_S=I$，需要全域时在 $r>R$ 取 $d_N=z$ 并沿用 (2.20) 的最后一式，令外部 $\sigma(r)=\kappa/a^2$。这样一步即到解集，外部允许分段定义。令 $F=J^{-1}-I$，则 $J_F=J$，$\operatorname{zer}F=S$。全域构造只保证所列图假设，不附加边界连续性。

由 $\|d_N\|=ah$ 和 $\langle z,d_N\rangle=h^2-\sigma(r)r^2$，

$$
\|x-Jx\|=h,\qquad
\|z-d_N\|^2=(1+2\sigma(r))r^2-ch^2=u^2 .
$$

法向步长平方占 $a^2$，整线曲率恰为 $\kappa$。最近点为 $(w,0)$，相应内积为 $-\sigma(r)r^2$。小管内 (2.1)、(2.2) 的斜率式与 (2.3) 均取等。外部实际步长为 $r/a$，同样满足 (2.1)–(2.3)。任一正亏损边与零点图对已经否定单调性。轨道上 $w-\sqrt\kappa z/a$ 不变，故 $r_k\to0$ 时到极限点的误差恰为 $r_k/a$。

- **正亏损仍收敛。** 取常数 $\theta(r)=\theta_*\in(0,1)$。由 (2.19)，$\beta-\beta'=C[(\beta')^p-\theta_*\beta^p]\sim C(1-\theta_*)\beta^p$。逆幂差趋于 $(p-1)C(1-\theta_*)$，故 (2.17) 的上界常数在每条小管内非平凡轨道上取到。$\theta_*=0$ 时同一距离计算仍成立。
- **临界恒距。** 取 $\theta(r)=1$，则 $u=r$，每一非零小半径保持不变，步长恒正。初值可任意接近解。因该边的最近点唯一，所需的最小输入亏损确为 $Cr^{2p-2}/2$。单写 $\sigma(r)=O(r^{2/q-2})$ 不够。
- **低于临界却变慢。** 取 $\theta(r)=1-B_0r^\omega$、$B_0,\omega>0$，缩小 $R$ 使其非负。距离严格下降，连续性排除正极限。由中值定理，$(\beta-\beta')(1+Cp\xi^{p-1})=CB_0\beta^{p+\omega/2}$，其中 $\beta'\le\xi\le\beta$。令 $m=p+\omega/2$，则 $r_k\sim[(m-1)CB_0 k]^{-1/(2(m-1))}$。各步严格下降不能替代统一余量。
- **更慢衰减的最小亏损。** 给定 $0\le\nu<2p-2$，在 (2.20) 中直接取 $u=r$、$h=H_0r^{1+\nu/2}$、$\sigma(r)=cH_0^2r^\nu/2$。$H_0>0$ 足够小，$\delta=ah/(2r)$ 满足 $|\delta|\le1$，小管内 $A_0r^p\le h$。前面的恒距验证仍成立，且最小亏损恰为 $\Theta(r^\nu)$，此处 $\Theta(\cdot)$ 表示双边同阶。

**点误差的独立锐性。** 当 $0<\kappa<1$ 时，把 (2.20) 的切向更新换成 $w+\sqrt\kappa h e_1$，其中 $e_1$ 为固定单位向量。法向、斜率、误差界、距离速率均不变。常数 $\theta_*<1$ 时 $h_k\asymp k^{-p/(2(p-1))}$。故 $p\ge2$ 时切向逃逸，$1<p<2$ 时切向尾和与 $k^{-(2-p)/(2(p-1))}$ 同阶，正好达到前述点误差上界。$\kappa=0$ 作为曲率下界时也包括这些例子。要求曲率下界为零而不指定恰好取等时，不能给出更快的统一点误差阶。

### 2.4　[定位：必用] Luke–Tam 的限制图、同半径问题和精确阈值

核对 [Luke–Tam，Definition 2、Assumption 2、Theorem 2、式 (29)–(30)，出版稿第 4、10–11 页](https://pubsonline.informs.org/doi/pdf/10.1287/moor.2025.0863)。本节用其有限维欧氏设定。区分全零集与 $S_D=\operatorname{zer}F\cap D$，所有距离相对于后者。

**保留的假设。** 固定 $\lambda>0$。$S_D$ 非空闭，$J=J_{\lambda F}$ 在 $D$ 上自映。对每个参考解 $\bar x\in S_D$，有邻域 $N$，$\{x\in D:J(x)\subseteq N\cap D\}$ 非空，且

$$
d_{S_D}(y)\le\ell\,d(0,F(y))\qquad(y\in N\cap D).
$$

存在 $\bar x$ 的邻域 $U,U'$ 与零的邻域 $W$，令 $G=\operatorname{gph}(\lambda F)\cap(U\times W)$。要求 $U'\subseteq\{y+s:(y,s)\in G\}$，并且对所有 $(y,s),(z,t)\in G$ 有

$$
\langle y-z,s-t\rangle\ge-\tau\|(y+s)-(z+t)\|^2 .
\tag{2.21}
$$

保留其局部极大性，即任何保有原图且仍满足此限制不等式的扩张都不在 $U\times W$ 增添点。下面的证明实际只需覆盖与 (2.21) 来产生局部唯一值。原数值条件为 $\tau<1/[2(1+L)^2]$，其中 $L=\ell/\lambda$。比较时只替换这条数值条件，其他条件照留。若模量定义为下确界，先选可用的严格稍大模量，最后按严格阈值留出的余量取近似。

**定理 2.6（内外两球）。** 设上述图条件成立且 $\tau<T_0(L)$。令

$$
b=\frac{1+\sqrt{1+4\tau}}2,\qquad
\rho=\min\left\{Lb,\ L\sqrt{\frac{1+2\tau}{1+L^2}}\right\}<1,\qquad
\Gamma=b/(1-\rho).
$$

可取 $R_o>R>r_*>0$，使每个 $x\in B_R(\bar x)\cap D$ 有唯一 $y\in J(x)\cap B_{R_o}(\bar x)$。对任意 $x^0\in B_{r_*}(\bar x)\cap D$，每步取该局部值，则所有输入和输出均在 $B_R(\bar x)\cap D$，收敛到 $x^\infty\in B_R(\bar x)\cap S_D$，且

$$
d_{S_D}(x^k)\le\rho^k d_{S_D}(x^0),\qquad
\|x^k-x^\infty\|\le\Gamma d_{S_D}(x^k).
\tag{2.22}
$$

**证明。** 取 $B_{R_o}(\bar x)\subset U\cap N$ 且 $B_{2R_o}(0)\subset W$。取 $B_R(\bar x)\subset U'$，$2R<R_o$ 且 $\sqrt{1+2\tau}R<R_o$。覆盖给出 $(y,s)\in G$、$x=y+s$。由 (2.21) 与 $(\bar x,0)$ 比较，

$$
\|y-\bar x\|^2+\|s\|^2\le(1+2\tau)\|x-\bar x\|^2.
$$

故 $y$ 在外球，且自映性保证 $y\in D$。任一外球内预解均有 $s=x-y\in W$，因此都落在 $G$。同输入两图对的 (2.21) 左端为 $-\|y-z\|^2$、右端为零，故唯一。取 $p\in P_{S_D}(x)$，则 $\|p-\bar x\|\le2\|x-\bar x\|<R_o$，从而 $(p,0)\in G$。由 (2.21)、局部误差界，

$$
\langle s,y-p\rangle\ge-\tau d_{S_D}(x)^2,\qquad
d_{S_D}(y)\le L\|s\|.
$$

故同尺度确为 $\sigma=\tau,\ \kappa=0$。定理 2.1 给出距离因子 $\rho$ 和步长因子 $b$。选 $(1+\Gamma)r_*<R$，对每一尚在 $B_R$ 的输入应用上述估计，连同刚产生的一步求和，得 $\|x^{k+1}-\bar x\|\le(1+\Gamma)\|x^0-\bar x\|<R$。归纳与尾和即得 (2.22)，极限属于闭集 $S_D$。证毕。

原文的极限平方因子为 $1+2\tau-(1+L)^{-2}$。其与能量平方因子的差为 $(1+2\tau)/(1+L^2)-(1+L)^{-2}>0$。并且

$$
\frac1{2(1+L)^2}<\frac1{2L^2}\le T_0(L),\qquad
T_0(L)=
\begin{cases}
(1-L)/L^2,&0<L<1/2,\\
1/(2L^2),&L\ge1/2 .
\end{cases}
$$

数值扩大有真实例子。取 $\lambda=1$、$D=\mathbb R$、$F=-3I$、$J=-I/2$，精确 $L=1/3$、$\tau=3/4$，原阈值 $9/32$，新阈值 $6$，距离因子恰为 $1/2$。全域预解保证 (2.21) 的全图极大性，因为同输入的已有图对排除任何新图对。相同论证也用于下文的全域单值例。

#### 为什么不能照搬同半径结论

出版稿第 10 页 Theorem 2 的首个断言要求有一个 $\delta>0$，使每个 $x\in B_\delta(\bar x)\cap D$ 都有预解落在同一个 $B_\delta(\bar x)$。这在原数值条件下也可能失败。取 $D=N=U=U'=W=\mathbb R^2$、$\bar x=0$、$\lambda=1$，

$$
J(u,v)=(u+v/10,v/2),\qquad F=J^{-1}-I,\qquad F(u,v)=(-v/5,v).
$$

$S_D=\mathbb R\times\{0\}$，精确 $\ell=5/\sqrt{26}$。令输入差为 $(a_1,a_2)$，有恒等式

$$
\langle J a,(I-J)a\rangle+\|a\|^2/100=(a_1-5a_2)^2/100 .
$$

故 $\tau=1/100$、原数值条件成立。全域单值性给出极大性，覆盖、自映与误差界全局成立。每个 $\delta>0$ 取 $x=(999/1000)\delta(10,1)/\sqrt{101}$，则 $\|x\|<\delta$，但

$$
\frac{\|Jx\|^2}{\delta^2}
=\left(\frac{999}{1000}\right)^2\frac{(101/10)^2+1/4}{101}>1 .
$$

唯一预解在球外。该反例也适用于闭球。轨道本身仍然收敛，极限为 $(u_0+v_0/5,0)$。因此可以主张在同一图假设下改进距离因子和内外球收敛阈值。若还要逐字保留同半径球的断言，需另加对应的局部球自映条件。例如在某个足够小的闭球中，每个输入都有该球内的预解，则局部唯一性和逐步估计对整个闭球成立。

**远支不能忽略。** 取 $D=\mathbb R$、$\lambda=1$，从 $F(y)=\{y\}$ 出发，在 $F(3)$ 添入 $[-13/4,-11/4]$。于是 $J(x)$ 始终有 $x/2$，在 $|x|\le1/4$ 时另有 $3$。$S_D=\{0\}$，取 $N=\mathbb R$、$\ell=2$，因为 $3\le2(11/4)$。取 $U=U'=W=(-1,1)$，限制图是恒等图，$\tau=0$，覆盖成立。任一候选 $(y,s)\in U\times W$ 可与同输入的原图点 $((y+s)/2,(y+s)/2)$ 比较，故局部极大。局部轨道收敛。若容许远支，从零也能进入 $3\to3/2\to3/4\to3/8\to3/16\to3$ 的循环。即使所有原假设成立，局部选支结论不能提升到任意全图选支。

#### 限制图类别中的局部临界失败

**定理 2.7。** 在定理 2.6 保留的假设类别内，允许一般相对集合 $D$ 时，$T_0(L)$ 是保证任意充分近初值的局部轨道收敛的最佳统一严格阈值。每个 $L>0$ 在等号处都有任意近的失败轨道。

**证明。** 对 $L\ge1/2$，取 $\lambda=1$、$D=\mathbb R^2$，$J$ 为角度 $2\arcsin(1/(2L))$ 的旋转，$F=J^{-1}-I$。唯一零点为零，弦长给出 $\|(I-J)x\|=\|x\|/L$，相应 $\ell=L$。由 $\|Jx\|=\|x\|$ 得 $\langle Jx,(I-J)x\rangle=-\|x\|^2/(2L^2)$，线性性将其推广到任意两输入差。全域预解确保极大性。每个非零初值的轨道恒距且步长恒正。

对 $0<L<1/2$，令 $s_n=2^{-n}$、$a_n=10s_n$、$b_n=11s_n$、$p_n=a_n+Ls_n$、$q_n=b_n-Ls_n$，$n\ge1$。令 $D=\{0\}\cup\bigcup_n\{a_n,p_n,q_n,b_n\}$。在每个 $[a_n,b_n]$ 上，令 $J$ 为经过以下四点的连续分段仿射函数，横坐标为输入。

$$
(a_n,b_n),\quad(p_n,p_n),\quad(q_n,q_n),\quad(b_n,a_n).
$$

在 $[a_n-s_n,a_n]$ 取常值 $b_n$，在 $[b_n,b_n+s_n]$ 取常值 $a_n$。相邻区块之间剩余空隙 $[6s_n,9s_n]$ 从值 $5s_n$ 仿射接到 $11s_n$。在 $x\le0$ 令 $Jx=x$，最右平台向右恒定延伸。所有区块趋于零，故 $J$ 在零连续。置 $F=J^{-1}-I$、$\lambda=1$。图允许 $F$ 多值。

每段斜率属于 $\{1-1/L,1,0,2\}$。因此 $2J-I$ 的 Lipschitz 常数不超过 $2/L-1$，在负斜率段取等。跨越零的估计由连续性和三角不等式得到。对任意两输入之差 $\Delta x$，记相应输出差为 $\Delta y$，有

$$
4\langle\Delta y,\Delta x-\Delta y\rangle
=\|\Delta x\|^2-\|2\Delta y-\Delta x\|^2 .
$$

于是 (2.21) 的精确参数为 $[(2/L-1)^2-1]/4=(1-L)/L^2$。取 $U=U'=W=N=\mathbb R$，极大性与覆盖成立。$D$ 自映，$S_D=\{0\}\cup\bigcup_n\{p_n,q_n\}$ 闭。端点 $a_n,b_n$ 到 $S_D$ 的距离均为 $Ls_n$。两平台和区块内部的严格取值范围表明，距 $a_n$ 小于 $s_n$ 的点不会映到 $a_n$，而 $b_n$ 映到 $a_n$。对 $b_n$ 同理。故 $d(0,F(a_n))=d(0,F(b_n))=s_n$，相对次正则模量恰为 $L$。每个 $a_n,b_n$ 形成完整二周期，且这些周期趋近参考解 $0$。证毕。

小 $L$ 的这个构造依赖相对集合 $D$。它没有证明在 $D$ 必须包含解的开邻域、同时要求全图成对次单调时仍有同样的局部反例。

### 2.5　[定位：必用] Alcantara 的全解条件与固定步版本

对照 [Alcantara 的 arXiv 正文，Proposition 3.4(b)、式 (10)–(16) 与 Remark 3.5](https://arxiv.org/abs/2611.20523) 和[可读全文镜像](https://borowiecki.dev/pdf/2611.20523)。本次读取的不带版本号的 arXiv 正文题头署 2026 年 11 月 25 日。[SciRate 的书目记录](https://scirate.com/search?q=au%3AAlcantara_J+in%3Amath) 标记为 v2。带版本后缀的正文入口未能直接打开，因此逐式对照以官方无后缀全文及可读镜像为准，两处相关估计一致。

令 $\mathcal H$ 为实 Hilbert 空间，$J=J_{\lambda F}$，$R_f=I-J$ 是前向残差关系，$G_f=(R_f^{-1}-I)^{-1}=\lambda F$。最后一式来自 $s\in R_f(x)\iff s\in\lambda F(x-s)$。$S=\operatorname{zer}R_f=\operatorname{zer}F\ne\varnothing$。原文前向步长和 $\beta$ 取 $1$，原文 $\varepsilon=\sigma$、$\widehat\chi=L$。这里的近端步长 $\lambda$ 仍保留在 $J$ 中。保留如下原始量词。

- 对所有 $(x,s)\in\operatorname{gph}R_f$ 和所有 $p\in S$，有
  $$
  \langle s,x-p\rangle\ge\|s\|^2-\sigma\|x-p\|^2 . \tag{2.23}
  $$
- 某个 $B_R(\bar x)$ 上 $R_f$ 每点非空，$\bar x\in S$，且 $d_S(y)\le Ld(0,G_f(y))$ 对球中每个 $y$ 成立。局部误差界用于 $y=x-s$。这是原文选项 (b)，选项 (a) 直接控制输入残差，有不同的模量。

原命题在固定步、上述参数下的额外正性为 $\Delta=1-2\sigma L^2>0$。其 Remark 3.5 直接给出平方因子 $(1+2\sigma)L^2/(1+L^2)$。原证明式 (11) 后另给出 $\|s\|\le b\,d_S(x)$，其中 $b=(1+\sqrt{1+4\sigma})/2$。配合 (b) 即得第二个因子 $Lb$。两步代数都不依赖 $\Delta>0$。

**定理 2.8（保持全解、全值量词）。** 将该正性条件换成 $\sigma<T_0(L)$，仍可在内球从任意初值、对每步任意选值获得局部强收敛。精确地，取 (2.9) 的 $\kappa=0$、$\Gamma=b/(1-\rho)$，选 $(1+b+\Gamma)r_*<R$。每个 $x^0\in B_{r_*}(\bar x)$ 的轨道均留在 $B_R(\bar x)$，并满足 (2.22) 中将 $S_D$ 替换为 $S$ 后的全部估计。

**证明。** (2.23) 与 Cauchy–Schwarz 给出 $\|s\|^2\le\|s\|\|x-p\|+\sigma\|x-p\|^2$，解二次不等式后对 $p$ 取下确界，得 $\|s\|\le b\,d_S(x)$。再展开 $\|x-s-p\|^2$ 并取下确界，得 $d_S(x-s)^2+\|s\|^2\le(1+2\sigma)d_S(x)^2$。无需假设投影存在。若 $y=x-s$ 在球内，(b) 给出 $d_S(y)\le L\|s\|$，于是有 (2.9) 两支。

归纳时，先假设截至当前输入都满足前几步的距离界，则已走过的长度至多 $\Gamma d_S(x^0)$。用当前输入处的残差上界先得 $\|x-s-\bar x\|\le(1+\Gamma+b)\|x^0-\bar x\|<R$，再调用 (b) 产生本步的距离界。由尾和得强极限 $x^\infty$，严格内距保证它在球内，且 $d_S(x^\infty)=0$。即使未假设 $S$ 闭，此处 $R_f(x^\infty)$ 非空，残差上界迫使其值全为零，故 $x^\infty\in S$。证毕。

这给出两层不同的判断。对 $L\ge1/2$，明示阈值完全相同。对 $0<L<1/2$，$T_0(L)$ 超过明示阈值，差为 $(1-2L)/(2L^2)>0$。就零曲率代数而言，两支是已有证明中估计的直接组合，贡献限于放宽正性后的轨道论证和下面的临界构造。全解全值不等式与限制图上的成对条件，也各有额外量词。

**定理 2.9（全解版本的局部临界失败）。** 在定理 2.8 的假设类别中，$T_0(L)$ 同样是最佳统一严格阈值。

**证明。** $L\ge1/2$ 用定理 2.7 的旋转，全零集为单点，(2.23) 取等。对 $L<1/2$，沿用 $a_n,b_n,s_n$，置

$$
S=\{0\}\cup\bigcup_{n\ge1}[a_n+Ls_n,\ b_n-Ls_n].
$$

定义多值 $J(x)$ 包含全部 $P_S(x)$，此外在 $x=a_n$ 增加 $b_n$，在 $x=b_n$ 增加 $a_n$，没有其他值。取 $\lambda=1$、$F=J^{-1}-I$，则 $J=J_F$，$S=\operatorname{zer}F$。任意投影边均有 $d_S(y)=0$。特殊边上 $d_S(y)=Ls_n=L|x-y|$，所以全图次正则性成立，且任意零邻域内的最小模量正是 $L$。

写 $\sigma_*=(1-L)/L^2>2$。投影边有 $|s|\le |x-p|$，故 $\langle s,x-p\rangle-|s|^2\ge-2|x-p|^2$。特殊边取有向比值 $t=(x-p)/(x-y)$，则 (2.23) 就是 $\sigma_*t^2+t-1\ge0$，二根为 $L$ 和 $-L/(1-L)$。沿箭头方向的解满足 $t\ge L$，反向的解隔着相邻区块间隙，$t\le-1\le-L/(1-L)$。对相邻区块，左侧最近的另一块右端至多为 $5.5s_n$，右侧最近的另一块左端至少为 $20s_n$，故间隙估计成立。在本块最近点 $t=L$ 处取等，最小亏损即为 $\sigma_*$。选择新增的两个值便得到任意靠近 $0$ 的二周期。证毕。

**严格扩大的可检验实例。** 取 $L=1/4$，将上述左端距离改为 $2s_n/7$，保留右端距离 $Ls_n$，只新增 $a_n\mapsto b_n$ 单向边。对这条边 $t\ge2/7$ 或 $t\le-1$，故最小 $\sigma=35/4$。全图模量仍精确为 $1/4$。于是 $8<35/4<12$，明示正性不成立，但 $b=7/2$，根支因子 $Lb=7/8$，在新增边取等。任意球中都有这些边。下一步只能取投影。该例排除了人为放大模量造成的表面改进。

#### 保留两篇原文量词后再加入正曲率

**推论。** 分别保留定理 2.6 和 2.8 的全部结构假设。取 $0<\kappa<1$。在前者中，对每条局部输入球到外球的预解边相对于 $S_D$，在后者中，对每条以 $B_R(\bar x)$ 中点为输入的预解边相对于 $S$，均加上 (2.2) 的曲率项和 (2.4) 的延伸要求。则各定理中的零曲率因子可换成 (2.9) 的 $\rho$，步长常数可换成 $b_{\sigma,\kappa}$，严格阈值可换成 $T_\kappa(L)$。Luke–Tam 情形取 $\sigma=\tau$。令 $\Gamma=b_{\sigma,\kappa}/(1-\rho)$，其余球半径按各自定理取，前者的外球选取仍用 $1+2\tau$。若只加线段曲率，则用能量因子和 (2.3) 的步长常数即可。

**证明。** 对 Luke–Tam 的有限维闭集 $S_D$，定理 2.6 已保证输入最近点存在并落在限制图中，故可直接用定理 2.1。对 Alcantara 的 Hilbert 空间全解版本，无须预设 $S$ 有投影。取 $\epsilon>0$，选 $p_\epsilon\in S$ 使 $\|x-p_\epsilon\|^2\le r^2+\epsilon^2$。由剖面的仿射下包络和 (2.23) 可得

$$
\frac{H(1)-H(1-\epsilon)}{\epsilon}
\ge 2\langle s,y-p_\epsilon\rangle-\epsilon
\ge-2\sigma(r^2+\epsilon^2)-\epsilon .
$$

令 $\epsilon\downarrow0$ 即得左导下界。因此定理 2.1 中只用实变量凹性和非负性的证明继续适用。各自局部化照旧，后者的极限仍由球内残差界辨认。若将全解条件削弱为存在一个最近点，则须另保留投影存在及解集闭性，或提供相应的近似锚点和极限辨认论证。一般 Hilbert 空间中闭性本身不保证投影存在。

对任意固定 $L>0$，$T_\kappa(L)$ 是 $(1-L\sqrt{1-\kappa})/L^2$ 与 $(1+\kappa)/(2L^2)$ 的最大值。二者都随 $\kappa$ 严格增加，所以 $T_\kappa(L)>T_0(L)$ 对每个 $L>0$ 成立。该严格增益使用了额外曲率。证毕。

**同一全图算子上的严格增益。** 取 $\lambda=1$、$\mathcal H=D=\mathbb R^2$、$F=J^{-1}-I$，

$$
J(u,v)=(u+13v/5,-19v/20),\qquad S=\mathbb R\times\{0\}.
$$

全域可逆，限制区域全取 $\mathbb R^2$。步长为 $(13/4)|v|$，输出距离为 $(19/20)|v|$，精确 $L=19/65$。法向步长比例为 $3/5$，整线 $\kappa=16/25$。对输入差 $(u,v)$，令 $d_0=689/80$，则

$$
-\langle J(u,v),(I-J)(u,v)\rangle
=(13/5)uv+d_0v^2 .
$$

最小成对亏损为矩阵 $\left(\begin{smallmatrix}0&13/10\\13/10&d_0\end{smallmatrix}\right)$ 的最大特征值 $\tau=(689+\sqrt{689^2+208^2})/160$。同输入唯一性保证极大。取任意零点为参考时，输入差也跑遍全空间，故 (2.23) 的最小全解亏损同为 $\tau$，而只取输入最近点时最小亏损为 $d_0$。这里有严格链

$$
T_0(L)=2990/361<d_0<\tau<9<3484/361=T_\kappa(L).
$$

其中 $\tau<9$ 也可由 $9(9-d_0)>(13/10)^2$ 验证。即使取最近点的最小亏损，零曲率证书仍失败。用较强原文量词的实际 $\tau$ 和正曲率，则 (2.9) 给出约 $0.959458$，实际距离因子为 $0.95$。该例证明在两种原文量词下加入曲率确有可用的扩大，并未证明对这两种更强类别，正曲率阈值也各自最优。

### 2.6　[定位：必用] 通常弱单调常数的独立换算

设 $M=I$，对某个 $p_x\in P_S(x)$ 有 $\langle v,y-p_x\rangle\ge-\gamma\|y-p_x\|^2$。记 $g=\lambda\gamma$，$V=\|y-p_x\|^2$。标准亏损项以 $V$ 为尺度，(2.2) 则以 $r^2$ 为尺度。

- $g<1/2$ 时，$r^2\ge h^2+(1-2g)V$，给出原稿充分换算 $\sigma=g/(1-2g)$，故 $g<T_\kappa(L)/(1+2T_\kappa(L))$ 足够。$L=1/4,\kappa=3/4$ 时这给出 $14/29$。
- $0\le g<1$ 时，$\langle x-p_x,y-p_x\rangle\ge(1-g)V$。Cauchy–Schwarz 给出 $V\le r^2/(1-g)^2$，故可用更紧的 $\sigma=g/(1-g)^2$。在 $0<g<1/2$，$(1-g)^2>1-2g$，新换算严格较紧。若记 $T=T_\kappa(L)$，对应条件为 $g<2T/(1+2T+\sqrt{1+4T})$。

还可直接解最近点版本的单边问题，避免换算损失。

**定理 2.10（对 $\gamma$ 的单边锐界）。** 考虑任意非空闭集，$u\le Lh$，$0\le\kappa<1$，整线曲率成立，只有上面的某个输入最近点弱单调条件。保证所有 $r>0$ 的边有统一严格距离收缩的精确阈值为

$$
g<G_\kappa(L)=
\begin{cases}
(1+aL)/(1+2aL+L^2),&0<L<1,\$$2pt]
(1+\kappa)/(2(L^2+\kappa)),&L\ge1.
\end{cases}
\tag{2.24}
$$

这里允许非凸零点集。该锐性没有要求所有图对都满足 $\gamma$ 弱单调，也没有断言相应算法的全部局部轨道阈值相同。

**证明。** 输入处对应任意最近点的二次函数 $\|y+ts-p_x\|^2$ 的导数位于 $Q'_+(1)$ 和 $Q'_-(1)$ 之间。该导数也是 $Q(t)-a^2h^2t^2$ 补回二次项后的支撑斜率。将支撑上界用于 $t=0$ 以及全线最小值，分别给出

$$
u^2+\kappa h^2\le V,\qquad
V=r^2+h^2-2\langle s,x-p_x\rangle\le r^2+h^2+2ahr .
$$

$g<1/2$ 时由 $r^2\ge h^2+(1-2g)V$ 得

$$
\frac ur\le
\left[(1-2g)+\frac{1+(1-2g)\kappa}{L^2}\right]^{-1/2}.
$$

$L\ge1$ 时即得 (2.24) 充分性。$L<1$ 且 $g\le1/2$ 时有 $h\le r$，故 $u/r\le L<1$。余下 $L<1$、$g>1/2$ 的情形，若 $t=h/r>1$，则 $V>0$ 且

$$
g\ge\frac12+\frac{h^2-r^2}{2V}
\ge f(t):=\frac{t^2+at}{1+2at+t^2}.
$$

$f'(t)=(at^2+2t+a)/(1+2at+t^2)^2>0$，且 $f(1)=1/2$、$f(1/L)=G_\kappa(L)$。当 $g<G_\kappa(L)$ 时 $t\le\max\{1,f^{-1}(g)\}<1/L$，有统一严格收缩。

为证必要性，设 $r=u=1,h=1/L$。$L\ge1$ 时取定理 2.2 的仿射法向弦构造，弦长 $ah\le2$，$V=1+\kappa h^2$，故 $g=(1+\kappa)h^2/[2(1+\kappa h^2)]$ 取等。$L<1$ 时取两条平行直线的并 $S=\mathbb R\times\{0,2+ah\}$，$x=(0,1)$，$y=(\sqrt\kappa h,1+ah)$。$Q$ 为两个同首项系数 $a^2h^2$ 的二次函数之小者，减去 $a^2h^2t^2$ 后为凹函数。唯一输入最近点为原点，$V=1+2ah+h^2$，从而 $g=f(h)$ 取等。证毕。

在 $L=1/4,\kappa=3/4$ 例中，两个充分换算和直接阈值依次为 $14/29$、$28/(29+\sqrt{57})$ 和 $6/7$。直接阈值对象为指定曲率下的最近点单边问题。不能把 $14$ 作为 $\lambda\gamma$ 的阈值。

### 2.7　[定位：必用] 比较边界和复核

| 结果 | 可直接对照的共同情形 | 不能由本节推出的内容 |
|---|---|---|
| [Li–Mordukhovich，第 7.2、7.3 定理](https://web.maths.unsw.edu.au/~gyli/papers/lm-subreg12final.pdf) | 最大单调、欧氏空间或相应 Hilbert 的全解 Fejér 情形，固定步 Hölder 距离幂次、线性因子与变步求和量 | 最近点假设没有全解 Fejér 性，点列收敛需另证 |
| [Luke–Tam，第 2 定理](https://doi.org/10.1287/moor.2025.0863) | 同一限制图和相对集合 $D$ 上，$\tau=\sigma$，$L=\ell/\lambda$，用两球定位得到更大阈值 | 原印本的同半径自映断言、远支收敛 |
| [Alcantara，第 3.4(b) 命题与注 3.5](https://arxiv.org/abs/2611.20523) | 全解、全残差，前向步与 $\beta$ 均为 $1$，两支来自原有估计的组合 | 不能将 $L\ge1/2$ 说成严格扩大，不能据此覆盖其变步、退化和恢复理论 |
| [Combettes–Pennanen，第 3.1 定理](https://nms.kcl.ac.uk/teemu.pennanen/cohSICON.pdf) | 单算子、精确步、局部图对满足 $\langle v,y-p\rangle\ge-\mu\|v\|^2$ 时，可直接在 (2.3) 将 $c$ 改为 $c-2\mu/\lambda$、右端取 $r^2$，要求新系数为正 | 原文允许多算子、误差及局部选支，$\rho_i\ge0$，归一化松弛 $\lambda_n/(1-\rho_{i(n)}/\gamma_n)$ 与 $0,2$ 保持距离。不能借此直接推出任意带符号参数的超松弛 |
| [Bredies 等，第 2.14 定理及推论 2.15](https://arxiv.org/pdf/2109.11481) | $M=CC^*$ 时，$\|C^*(x-y)\|=\|x-y\|_M$，像空间是自然比较对象 | 该文在可容许预条件、闭值域和相应单调性下研究约化迭代弱收敛，另加条件恢复原变量。本节有限维距离界不能单独替代这些条件 |

上表 Combettes–Pennanen 一行的换算来自 $H'_-(1)\ge-2(\mu/\lambda)h^2$，直接代入定理 2.1 的支撑线即可。Bredies 一行的等距性来自 $\|C^*s\|^2=\langle CC^*s,s\rangle$。这两处都不主张统一覆盖前作全部结论。

复核程序为 verify_m2.py，在本目录执行 Python 3 加文件名即可。符号部分检验阈值分支、$\gamma$、线性反例和非线性轨道的恒等式。数值部分从具体欧氏坐标计算距离、内积、步长和轨道，另验临界二周期、积分边界及变步递推。程序只作可复核的交叉检查，极限、全称量词与最优性以正文证明为准。

## 模块三　由原始模型预先认证超松弛

**定位。** 对应 03-main.tex 第 763–820、916–926、988–1132 行及独立审稿书 A2、A3、DA3 和升档条件。下文给出两条可独立使用的类定理。定理 3A 给出非凸分项 DRS 的精确全类最坏单步因子和两个不同的稳定端点。定理 3B 从原始二次型和权矩阵计算非凸解流形附近的剖面参数、入口检验、有效管半径及一阶锐端点。全部算子都在有限维实空间。谱范数和欧氏范数均记作 $\|\cdot\|$。

### 3.1　四类候选的取舍

| 候选 | 从原始结构能否推出每条非零可达边都有正曲率 | 取舍 |
|---|---|---|
| 线性等式约束近端增广拉格朗日法 | 可行原变量不动、只扰动乘子，得到曲率恒零的边 | 排除全图版本 |
| 等维原对偶、二次模型的正定 PDHG | 非常值总二次目标的秩阻碍全图正曲率 | 排除这一大类 |
| 原函数含相反双线性项的 DRS | 剩余切向分量由耦合的奇异值控制，允许非光滑分项和非交换矩阵 | **定理 3A，正文优先** |
| 多组耦合二次等式的旋转梯度 PPA | 原始矩阵给出正曲率、可验管半径和精确的一阶最坏比 | **定理 3B，正文或附录** |

**两个排除论证。** 对近端增广拉格朗日法，设 $Gu=b$，$G\ne0$，有 KKT 点 $(u_*,p_*)$，所有所用子问题强凸，$M\succ0$ 为原稿对角度量。取 $y=(u_*,p_*+\epsilon h)$，$G^\top h\ne0$，则 $F(y)=(\epsilon G^\top h,0)$。输入 $x=y+M^{-1}F(y)$ 确实生成 $y$。任意两个 KKT 点之差的原变量部分都在 $\ker G$，故 $F(y)$ 与所有这样的差正交。剖面的仿射下包络各直线平行，曲率为零。这在任意小邻域成立。

对二次 PDHG，设原对偶各 $n$ 维，$K$ 为耦合矩阵，$g^*$ 的 Hessian 正定，$M\succ0$，两子问题强凸，有零点且总目标 $f+g\circ K$ 非常值。对偶变量由原变量唯一确定，消去对偶变量后零点投影是总目标的驻点集。有驻点的非常值二次函数的 Hessian 非零，故零点仿射空间 $S$ 的维数 $r<n$。原对偶算子 $\mathcal A$ 为仿射，线性部分的秩为 $2n-r>r$。白化残差 $M^{-1/2}\mathcal A(y)$ 的值域维数也为 $2n-r$，向 $M^{1/2}S$ 的方向空间投影不可能单射。选一条投影为零的非零残差，令 $x=y+M^{-1}\mathcal A(y)$ 即可达，沿零点缩放还可任意局部化。两个阻碍都允许在额外不变集或适当选支上另作正结论。

**统一尺度。** 记 $r=x-y$，$x^+=x-\alpha r$，$p_x=P_Sx$，$\alpha>0$。本节在最近点唯一的区域，非零边采用
$$
 \widehat\eta=\frac{\langle r,y-p_x\rangle}{\|r\|^2},\qquad
 H(\tau)=\frac{d_S^2(y+\tau r)}{\|r\|^2}-\tau^2,\qquad
 k(\tau)=-H''(\tau)/2.
$$
原稿用 $v=r/\lambda$，故这里的 $\widehat\eta$ 是原稿斜率系数 $\eta/\lambda$，时间 $\tau$ 对应原时间 $\lambda\tau$，曲率数值不变。$H'(1)=2\widehat\eta$。若 $k\ge\kappa$ 覆盖 $[1-\alpha,1]$，直接积分得
$$
 d_S^2(x^+)\le d_S^2(x)-\alpha[2(1+\widehat\eta)-\alpha(1-\kappa)]\|r\|^2. \tag{3.1}
$$
仿射 $S$ 使用实际曲率时取等。零残差时迭代保持原位，不取比值。

### 3.2　[定位：冲 SIOPT 用] 定理 3A　含相反双线性项的非凸 DRS

#### 原始数据与精确量词

令 $u\in\mathbb R^p$，$n\in\mathbb R^q$，$B\in\mathbb R^{p\times q}$，$0\prec B^\top B\prec I$，$a\in\mathbb R^p$ 任意。考虑
$$
 f(u,n)=\langle u,Bn+a\rangle+\phi(n),\qquad
 g(u,n)=-\langle u,Bn+a\rangle+\psi(n).
$$
记 $J=I-B^\top B$，$M_0=I+B^\top B$，$\Delta=JM_0^{-1}$，$s_-\le s_+$ 为 $\Delta$ 的极端特征值，即 $(1-\sigma_i(B)^2)/(1+\sigma_i(B)^2)$ 中最小和最大者。假设 $\phi$ 二阶连续可微，
$$
 0<mJ\preceq\nabla^2\phi(n)\preceq MJ\quad(\forall n),\qquad
 \psi\text{ 为闭真凸函数},\qquad 0<m\le M<\infty.
$$
这里的 $M$ 是标量，迭代空间始终使用欧氏距离。$\psi$ 可含约束指标。定义原始图
$$
 A_1(u,n)=(Bn+a,B^\top u+\nabla\phi(n)),\qquad
 A_2(u,n)=(-Bn-a,-B^\top u+\partial\psi(n)),
$$
其中 $\partial\psi$ 为凸次微分。对精确单位步 DRS，记
$$
 P=(I+A_1)^{-1}x,\quad Q=(I+A_2)^{-1}(2P-x),\quad
 r=P-Q,\quad y=Tx=x-r,\quad x^+=x-\alpha r,\quad S=\operatorname{Fix}T .
$$
记
$$
 \delta=\max_{\theta=m,M}\frac{|1-\theta|}{1+\theta},\qquad
 K_0=\frac{s_-+s_+}{2\sqrt{s_-s_+}},\qquad t=\alpha/2.
$$
固定 $B,a,m,M$，取满足上述条件的**全部** $\phi,\psi$ 和所有起点。两个子问题的预解全域唯一，$S$ 为非空闭仿射空间。对每个 $\alpha>0$，
$$
 \boxed{\ \sup_{\phi,\psi}\ \sup_{x\notin S}
 \frac{d_S(x^+)}{d_S(x)}
 =q_\sharp(\alpha)
 =t\delta K_0+\sqrt{(1-t)^2+t^2\delta^2(K_0^2-1)}\ }. \tag{3.2}
$$
同一个模型可对每个 $\alpha$ 取到上确界，起点可随 $\alpha$ 改变。令
$$
 \alpha_\sharp=\frac{4(1-\delta K_0)}{1-\delta^2},\qquad
 \alpha_R=\frac4{1+\delta}.
$$

1. 全类欧氏距离一致严格单步收缩恰为 $0<\alpha<\alpha_\sharp$，端点非正时此区间为空。$\alpha_\sharp>2$ 当且仅当 $\delta<\sqrt{s_-/s_+}$。
2. 全类从任意起点到解的 R 线性收敛区间恰为 $0<\alpha<\alpha_R$。$x^k$ 收敛到 $S$ 中一点，$P^k,Q^k$ 收敛到同一原始解。$\alpha_\sharp\le\alpha_R$，各向异性且 $\delta>0$ 时严格。两个端点之间允许初期距离上升。
3. 每条非零边整线 $k\equiv\kappa_e\ge1-s_+^2>0$，$d_S(y)\le L\|r\|$，可取 $L=s_+(1+\delta)/(1-\delta)$。若 $\delta K_0<1$，则
$$
 \alpha_\sharp
 \le \frac{2(1+\widehat\eta)}{1-\kappa_e}
 \le \frac{4(1+\delta K_0)}{1-\delta^2}=:\alpha_{\rm up},
 \qquad
 \frac{\alpha_\sharp s_-^2}{2}-1\le\widehat\eta
 \le\frac{\alpha_{\rm up}s_+^2}{2}-1 . \tag{3.3}
$$
分别代入统一斜率下界与曲率下界得到 $\alpha_{\rm sep}=\alpha_\sharp(s_-/s_+)^2$。保留同一步的两个量可恢复 $\alpha_\sharp$。
4. 在 $F_{\rm DR}=T^{-1}-I$ 及下文的标准退化提升图上，**每一个**固定零点的任意小邻域内都不存在固定有限矩阵的 oblique weak Minty 二次下界，反例全在可达图上。$A_1$ 非单调。只要 $\partial\psi$ 的定义域含两个不同点，$A_2$ 也非单调。
5. 若 $\delta K_0<1$，令 $D_0=1+\delta^2(K_0^2-1)$，则使 (3.2) 最小的参数为
$$
 \alpha_{\rm mm}=\frac{2}{D_0}
 \left(1-\delta K_0\sqrt{\frac{D_0-1}{1-\delta^2}}\right)\le2. \tag{3.4}
$$
若 $\delta>0$ 且 $s_-<s_+$，严格小于 2。这个结论针对全类最坏单步比，不决定特定模型的最佳迭代参数。

#### 证明

**第一步，直接消元。** 两个近端目标加单位二次项后，其光滑基础二次块的 Schur 补均为 $J\succ0$，余下的 $\phi,\psi$ 均凸。两个近端问题强凸、闭、胁迫且有唯一解，最优条件与上述预解双向等价。写 $x=(x_u,x_n)$，$P=(u,n)$，$Q=(v,l)$，并设
$$
 \zeta=J^{-1/2}\big[x_n-B^\top(x_u-a)\big],\qquad
 \widetilde\phi(\xi)=\phi(J^{-1/2}\xi),\qquad
 \widetilde\psi(\xi)=\psi(J^{-1/2}\xi).
$$
第一块给 $u=x_u-Bn-a$ 和 $Jn+\nabla\phi(n)=J^{1/2}\zeta$。第二块给 $v=u-B(n-l)$ 及 $Jl+\partial\psi(l)\ni Jn-\nabla\phi(n)$。因此
$$
 J^{1/2}n=\operatorname{prox}_{\widetilde\phi}\zeta,\qquad
 J^{1/2}l=\operatorname{prox}_{\widetilde\psi}(2J^{1/2}n-\zeta),\qquad
 r=(Bw,w),\quad w=n-l .
$$
记 $R_h=2\operatorname{prox}_h-I$，$\mathcal Q=R_{\widetilde\psi}R_{\widetilde\phi}$，则 $2J^{1/2}w=\zeta-\mathcal Q\zeta$。$\widetilde\phi$ 的 Hessian 谱在 $[m,M]$。其反射预解导数为 $(I-H)(I+H)^{-1}$，$H$ 在近端点取值，范数至多 $\delta$。凸次梯度的单调性给 $\|\operatorname{prox}_h z-\operatorname{prox}_h z'\|^2\le\langle z-z',\operatorname{prox}_h z-\operatorname{prox}_h z'\rangle$，展开即知 $R_{\widetilde\psi}$ 非扩张。故 $\mathcal Q$ 为 $\delta<1$ 的压缩，有唯一不动点 $\zeta_*$。从而
$$
 S=\{x:x_n-B^\top(x_u-a)=J^{1/2}\zeta_*\}.
$$
求证书无需计算 $\zeta_*$。设 $z=\zeta-\zeta_*$，$v_0=\mathcal Q\zeta-\mathcal Q\zeta_*$，$b_0=z-v_0$，则 $\|v_0\|\le\delta\|z\|$。法向等距坐标由 $N=\binom{-B}{I}M_0^{-1/2}$ 给出，$N^\top N=I$。对任意 $s\in S$，
$$
 E=N^\top(x-s)=\Delta^{1/2}z,\quad h=N^\top r=\tfrac12\Delta^{1/2}b_0,\quad
 \|r\|=\tfrac12\|\Delta^{-1/2}b_0\|,\quad d_S(x)=\|E\|.
$$
于是 $E^+=(1-t)E+t\Delta^{1/2}v_0$，$z^+=(1-t)z+t v_0$。这两条恒等式决定了两个不同的端点。

**第二步，精确欧氏单步因子。** 令 $\|E\|=1$ 作同次归一化，对 $\|a_0\|=1$，由 Cauchy 不等式和加权算术几何均值，
$$
 \langle a_0,E^+\rangle\le (1-t)\langle a_0,E\rangle+
 \frac{t\delta}{2}
 \left(\frac{\langle a_0,\Delta a_0\rangle}{g_0}
       +g_0\langle E,\Delta^{-1}E\rangle\right),\qquad
 g_0=\sqrt{s_-s_+}.
$$
右侧是向量 $(a_0,E)/\sqrt2$ 上的块二次型。在 $\Delta$ 的每一特征方向 $s$ 上，对应矩阵为
$$
 \begin{pmatrix}t\delta s/g_0&1-t\\1-t&t\delta g_0/s\end{pmatrix}.
$$
最大特征值是 $t\delta K_s+\sqrt{(1-t)^2+t^2\delta^2(K_s^2-1)}$，其中 $K_s=(s/g_0+g_0/s)/2\le K_0$。对 $a_0$ 取上确界，得到 (3.2) 上界。

为证可达，选端点 $\theta\in\{m,M\}$ 使 $c_\theta=(1-\theta)/(1+\theta)$ 的绝对值等于 $\delta$，置 $\widetilde\phi(\xi)=\theta\|\xi\|^2/2$。在极端特征向量张成的平面内，取交换两轴的正交反射 $U$，在正交补上取恒等。选 $\widetilde\psi$ 为 $\operatorname{sgn}(c_\theta)U$ 的正一特征空间的指标函数，则相应反射预解正是这个对称正交矩阵，$\mathcal Q=\delta U$。当 $\delta=0$ 可直接取 $\widetilde\psi=0$。此时平面内 $E\mapsto E^+$ 的矩阵为
$$
 \begin{pmatrix}
 1-t & t\delta\sqrt{s_-/s_+}\\
 t\delta\sqrt{s_+/s_-} &1-t
 \end{pmatrix}.
$$
计算转置乘积的最大特征值，开方即得 (3.2)。取相应右奇异向量作 $E$，再令 $x=s+NE$ 即达等号。当 $s_-=s_+$ 且 $q\ge2$ 可任选两轴。$q=1$ 时取 $\widetilde\psi$ 为非负半轴指标，其反射是绝对值，选择 $z$ 的符号即达 $|1-t|+t\delta$。故各 $\alpha$ 的极值由同一模型实现，无需每步更换算子。

将 $q_\sharp<1$ 移项平方，得到 $t(1-\delta^2)<2(1-\delta K_0)$。反向平方合法，因为 $2\delta K_0(1-\delta K_0)<1-\delta^2$（由 $(1-\delta K_0)^2+\delta^2(K_0^2-1)>0$ 得到）。解 $\alpha_\sharp>2$ 等价于 $(\delta-\sqrt{s_-/s_+})(\delta-\sqrt{s_+/s_-})>0$。若 $D_0>1$，对 $t\delta K_0+\sqrt{1-2t+D_0t^2}$ 求导，导数严格递增，解唯一零点得 (3.4)。$D_0=1$ 时直接最小化 $|1-t|+t\delta$ 即得。

**第三步，剖面与点列。** 由仿射投影公式，
$$
 1-\kappa_e=\frac{\|h\|^2}{\|r\|^2}\in[s_-^2,s_+^2],\qquad
 1+\widehat\eta=\frac{\langle E,h\rangle}{\|r\|^2}.
$$
$\|E-h\|\le\sqrt{s_+}(1+\delta)\|z\|/2$ 且 $\|r\|\ge(1-\delta)\|z\|/(2\sqrt{s_+})$，得到 $L$。要直接从同一步剖面得到端点，注意
$$
 \left\|z-\frac{b_0}{1-\delta^2}\right\|
 \le\frac{\delta\|b_0\|}{1-\delta^2},\qquad
 \frac{2(1+\widehat\eta)}{1-\kappa_e}
 =4\frac{\langle z,\Delta b_0\rangle}{\langle b_0,\Delta b_0\rangle}.
$$
第一式等价于 $\|z-b_0\|\le\delta\|z\|$。对任一单位向量 $v$，置 $\mu=\langle v,\Delta v\rangle$。由 $(s-s_-)(s-s_+)\le0$ 得
$$
 \|\Delta v\|^2/\mu^2\le
 \frac{(s_-+s_+)\mu-s_-s_+}{\mu^2}
 \le K_0^2 .
$$
将球上内积的最大、最小值代入即得 (3.3)。这说明单独下界可能丢失同方向的信息。

在约化坐标，$\|z^+\|\le(|1-t|+t\delta)\|z\|$，故 $\alpha<\alpha_R$ 时 $z^k$ 几何收敛，$\|r^k\|\le(1+\delta)\|z^k\|/(2\sqrt{s_-})$。步长之和的尾项几何衰减，故 $x^k$ R 线性收敛到 $S$。由消元公式两个近端点都 Lipschitz 依赖输入，且差趋零，共同极限满足 $0\in A_1P+A_2P$，也是 $f+g$ 的全局极小点。选上述二次 $\widetilde\phi$，再用零函数或单点指标使 $\mathcal Q=-\delta I$，就有 $z^+=[1-t(1+\delta)]z$。端点交替，超过则放大。若 $q\ge2$，前述交换反射已有 $-\delta$ 特征方向，亦可用于这个结论。

**第四步，任意固定锚点的局部反例。** 令 $V=S-S$，$\Pi_V$ 为投影。残差只依赖 $z$，且 $\|\Pi_Vr\|\ge\sqrt{1-s_+^2}\|r\|$。任意固定 $s_*\in S$，先取 $x'=s_*+\epsilon N e$，$e$ 为单位向量，令 $r'=r(x')$。由上述界 $\|r'\|$ 与 $\epsilon$ 同阶。再取
$$
 x_\epsilon=x'-\sqrt\epsilon\,\Pi_Vr'/\|\Pi_Vr'\|,\qquad
 y_\epsilon=Tx_\epsilon .
$$
切向平移不改残差。因此
$$
 \frac{\langle r',y_\epsilon-s_*\rangle}{\|r'\|^2}
 =O(1)-\frac{\sqrt\epsilon\|\Pi_Vr'\|}{\|r'\|^2}\longrightarrow-\infty .
$$
这是 $F_{\rm DR}$ 的实际可达图，输入、输出均趋于 $s_*$。对退化提升，令
$$
 Q_0(c,d)=c-d,\quad P_0=Q_0^\top Q_0,\quad
 G(c,d)=(A_1c+d,A_2^{-1}d-c),\quad \Phi(x)=(P,P-y).
$$
因 $P-y=2P-x-Q\in A_2Q$，有 $Q_0\Phi(x)=y$ 及 $(r,-r)\in G\Phi(x)$。取任意提升输入 $\omega$ 满足 $Q_0\omega=x$，即有 $P_0(\omega-\Phi(x))=(r,-r)$。任意提升零点 $\zeta_*=(c_*,d_*)$ 必满足 $d_*=-A_1c_*\in A_2c_*$，故 $s_*=Q_0\zeta_*\in S$，$\Phi(s_*)=\zeta_*$。还可取 $\omega_\epsilon=\zeta_*+Q_0^\top(x_\epsilon-s_*)/2$ 使输入也趋于 $\zeta_*$。提升图的归一化内积等于上式的一半，仍趋负无穷。任何固定矩阵在单位球上的二次型有有限下界，这便排除了两种指定表示在每个固定锚点的局部条件。最后，$A_1,A_2$ 的双点内积含 $\pm2\langle\Delta u,B\Delta n\rangle$，固定两不同的 $n$ 及相应次梯度后可任调 $\Delta u$，即得原始非单调性。证毕。

#### 验算与边界

**非光滑、非交换例。** 取 $B=\operatorname{diag}(0.5,0.55)$，$a=(0.4,-0.3)$，在 $\xi=J^{1/2}n$ 坐标取
$$
 \widetilde\phi(\xi)=\tfrac12\xi^\top
 \begin{pmatrix}1.12&-0.24\\-0.24&0.98\end{pmatrix}\xi
 +(-0.8,0.15)^\top\xi,\qquad
 \widetilde\psi(\xi)=0.3|\xi_1-0.1|+0.2|\xi_2+0.2|.
$$
缩放 Hessian 谱为 $0.8,1.3$，两分项光滑部分在原坐标的 Hessian 最小特征值分别为 $-0.324636,-0.55$，交换子谱范数约 $0.491756$。由原始数据得 $\delta=3/23$，$s_-=279/521$，$s_+=3/5$，$L=0.78$，$\kappa_e\ge0.64$，$\widehat\eta\in[-0.492762,-0.171845]$。所有非零边的实际斜率都为负。分开认证端点约 $2.817991$，精确全类一步端点约 $3.537603$，全类点收敛端点约 $3.538462$。从 $x^0=(1,-1,-0.5,1.6)$ 起，$d_0=2.1433822$。

| $\alpha$ | $d_1$ | $d_5$ | $d_{20}$ |
|---:|---:|---:|---:|
| 1.0 | 1.04704 | 0.060970 | $1.23\times10^{-6}$ |
| 1.9 | 0.26334 | $3.87\times10^{-5}$ | 小于 $10^{-14}$ |
| 2.5 | 0.70786 | 0.008722 | $4.11\times10^{-10}$ |
| 3.2 | 1.46065 | 0.375072 | 0.001152 |
| 4.0 | 2.34256 | 3.66359 | 27.65745 |

距离核验使用事后算出的缩放极小点 $(0.1+0.34/1.12,-0.2)$。固定锚点反例中 $\epsilon=10^{-2},10^{-4},10^{-6},10^{-8}$ 的提升图比值依次约 $-4.73,-45.88,-457.37,-4572.24$。

**端点分离。** 取 $s_-=0.2,s_+=0.8$，即 $B=\operatorname{diag}(\sqrt{2/3},1/3)$，$\delta=0.45$。选 $\widetilde\phi=(1-\delta)\|\xi\|^2/[2(1+\delta)]$，$\widetilde\psi$ 为直线 $\xi_1=\xi_2$ 的指标。此时 $\alpha_{\rm mm}=1.413792$，$\alpha_\sharp=2.194357$，$\alpha_R=2.758621$。同一模型在 $\alpha=2.4$ 的最坏方向从 $d_0=1$ 到 $d_1=1.126691$，再到 $d_{24}=0.000884$。在另一对等向模型 $B=0.6I,\ \widetilde\phi=c\|\xi\|^2/2,\ \widetilde\psi=0$ 中，$c=2$ 和 $c=1/2$ 给相同的 $\delta=1/3$，真实单步比为 $|1-\alpha c/(1+c)|$。各自最佳参数为 $1.5$ 和 $3$，精确端点为 $3$ 和 $6$。这两例说明仅知反射范数不能判断具体模型应否越过 2。

**文献与主张边界。** [Evens 等，Definition 2.1 及其下的可达图放宽、Lemma 3.1、Assumption II.a3](https://arxiv.org/pdf/2305.03605) 是这里固定锚点比较的对象。反例针对原 DRS 图和该提升图，不能排除换表示后的理论。约化变量 $\zeta$ 的凸反射收缩与点收敛界已有 [Giselsson–Boyd，Theorems 1–2](https://arxiv.org/pdf/1410.8479) 的依据，其松弛系数为本节的 $\alpha/2$。本类总目标在 $u$ 上平坦，约化后为凸问题。值得保留的内容是原始非凸分项的消元、原欧氏距离的全类最坏单步曲线、与点收敛端点的分离和两张可达图的反例。以上推导不声称文献首创。

### 3.3　[定位：冲 SIOPT 用] 定理 3B　耦合二次等式与旋转梯度的非凸 PPA

#### 原始数据与结论

设 $y=(y_1,\ldots,y_m)$，每块维数为正偶数。给定对称正定 $A_i$、正数 $b_i$、对称正定且逐项非负的 $W\in\mathbb R^{m\times m}$。令 $\Omega$ 为分块对角矩阵，每块反对称且正交。对 $\beta>0$ 定义
$$
 q_i(y)=\tfrac12y_i^\top A_i y_i,\qquad
 \Phi(y)=\tfrac12(q(y)-b)^\top W(q(y)-b),\qquad
 C=I+\beta\Omega,\quad c=\sqrt{1+\beta^2},\quad F=C\nabla\Phi .
$$
这是一组带耦合权重的二次测量等式。$F$ 的零点中包含所有满足测量的解，也可能有其他驻点。写 $\mathcal M=\{q=b\}$，$S=\operatorname{zer} F$。每步精确解 $x=y+\gamma F(y)$，再更新 $x^+=x-\alpha(x-y)$。以 $a_i^-,a_i^+$ 表示 $A_i$ 的最小、最大特征值，定义
$$
 D_\pm=\operatorname{diag}\sqrt{2b_i a_i^\pm},\quad
 \ell_0=\lambda_{\min}(D_-WD_-),\quad U=\lambda_{\max}(D_+WD_+),\quad
 B_0=\max_i (Wb)_i a_i^+ .
$$
若 $\gamma>0$ 满足 $\gamma c^2B_0<1$，则预解全域单值。对每个固定
$$
 \boxed{\quad 0<\alpha<\alpha_*:=2\big(1+1/(\gamma U)\big)\quad} \tag{3.5}
$$
存在仅由以上参数和 $\alpha$ 可算的正半径，使从该管内出发的 $d_{\mathcal M}(x^k)=d_S(x^k)$ 一致逐步线性收缩，$x^k$ 以 R 线性速度收敛到 $\mathcal M$ 中一点。每个 $p\in\mathcal M$ 的任意小邻域内 $F$ 非单调，任一这样的固定锚点都不满足可达图上的固定二次型下界。这个局部断言不涉及 $S\setminus\mathcal M$ 上的锚点。

精确的一阶最坏比为
$$
 \lim_{\epsilon\downarrow0}\ \sup_{0<d_{\mathcal M}(x)\le\epsilon}
 \frac{d_{\mathcal M}(x^+)}{d_{\mathcal M}(x)}
 =\max_{\theta\in\{\ell_0,U\}}
 \left|1-\alpha\frac{\gamma\theta}{1+\gamma\theta}\right|. \tag{3.6}
$$
因此 $\alpha_*$ 是局部统一单步严格收缩的锐端点。端点处不能有统一因子小于 1，越过端点后任意薄管内都有一步扩张。令 $h(\theta)=\gamma\theta/(1+\gamma\theta)$，最小化 (3.6) 的参数是 $2/[h(\ell_0)+h(U)]$。它针对整个解流形上的最坏一阶行为，不保证每条轨道上的最优速度。

#### 输入检验和整段证书

欲一次覆盖所有固定 $0<\alpha\le A<\alpha_*$，先算
$$
 a_{\max}=\max_i a_i^+,\quad d_-=\min_i(D_-)_{ii},\quad d_+=\max_i(D_+)_{ii},\quad
 R=\frac{d_-}{a_{\max}},\quad K=2a_{\max}d_+\|W\|,\quad
 \Lambda=\frac{c}{1-\gamma c^2B_0}.
$$
从任一 $0<e\le R$ 开始，逐次减半，计算
$$
 \xi=\frac{Ke}{\ell_0},\quad
 D=1+\max(1,|1-A|)\gamma c(U+Ke),\quad
 \varepsilon=4\xi+\frac{4De}{R},\quad k_0=\frac{\beta^2}{c^2},
$$
$$
 \kappa=k_0-\varepsilon,\qquad
 \eta_0=\frac{1-c\xi}{\gamma c^2U(1+\xi)^2}-k_0-\varepsilon,\qquad
 L=\frac1{\gamma c\ell_0(1-\xi)}. \tag{3.7}
$$
先验检查 $\xi<1/c$ 后再计算 $L$。遇到
$$
 \xi<1/c,\qquad De<R/2,\qquad \kappa>0,\qquad
 2(1+\eta_0)>A(1-\kappa) \tag{3.8}
$$
便停止。算法必有限停止，因为 $e\downarrow0$ 时最后一个比较的右端对应的许可上限趋于 (3.5)。可用入口为
$$
 \Gamma(x^0):=\left(\sum_i
 \frac{(\sqrt{2q_i(x^0)}-\sqrt{2b_i})^2}{a_i^-}\right)^{1/2}
 \le e/\Lambda . \tag{3.9}
$$
所有 $d_{\mathcal M}(x^0)\le e/\Lambda$ 的点也适用。$\Gamma$ 只是由输入计算的充分检验。对每个非零步，$\widehat\eta\ge\eta_0$，$k(\tau)\ge\kappa$ 对 $\tau\in[1-A,1]$ 成立，且 $d_S(y)\le L\|x-y\|$。因此
$$
 d_S(x^+)\le
 \sqrt{1-\alpha[2(1+\eta_0)-\alpha(1-\kappa)]/(1+L)^2}\ d_S(x). \tag{3.10}
$$
当 $\gamma U\beta^2>1$，在最大法向特征方向附近，实际斜率严格为负，完全去掉曲率的 (3.1) 不能保证 $\alpha>2$。

#### 证明

**第一步，全域可解及分量隔离。** 写 $G_y=Dq(y)$，第 $i$ 行只在第 $i$ 块有 $(A_i y_i)^\top$。有
$$
 \nabla^2\Phi(y)=G_y^\top W G_y+
 \operatorname{diag}\big((W(q(y)-b))_i A_i\big)\succeq-B_0I .
$$
这里使用了 $W$ 逐项非负。因 $C^\top C=c^2I$，$C^{-1}$ 的对称部分为 $I/c^2$，映射 $P(y)=C^{-1}y+\gamma\nabla\Phi(y)$ 强单调，模量 $\mu=c^{-2}-\gamma B_0>0$。其 Jacobian 处处可逆，故像开。由 $\mu\|u-v\|\le\|P(u)-P(v)\|$，任意收敛像点列对应的原点列为 Cauchy，故像闭。有限维全空间连通，得 $P$ 满射且单射。解 $P(y)=C^{-1}x$ 的映射 Lipschitz 常数至多 $\Lambda$。

若各 $y_i\ne0$，$G_y$ 满行秩，$F(y)=0$ 即 $q(y)=b$。因此任何其他零点至少一个块为零，到 $\mathcal M$ 的距离至少 $\min_i\sqrt{2b_i/a_i^+}\ge R$。管 $d_{\mathcal M}<R/2$ 内两个距离与最近点集合一致。将每块经 $A_i^{1/2}$ 变为球面再径向投影，逆变换的范数至多 $1/\sqrt{a_i^-}$，于是 $d_{\mathcal M}(x)\le\Gamma(x)$，零块任选同半径球面点即可。无需预知任何解。

**第二步，定量投影估计。** $\mathcal M$ 是光滑紧致的椭球面乘积。在 $p\in\mathcal M$，法向量形如 $\nu_i=t_i A_i p_i$，$\|A_i p_i\|\ge d_-$。任取 $p'\in\mathcal M$，令 $v=p'-p$，则 $\langle A_i p_i,v_i\rangle=-v_i^\top A_i v_i/2$，从而
$$
 |\langle\nu,p'-p\rangle|\le\frac{\|\nu\|}{2R}\|p'-p\|^2 .
$$
展开平方知 $\|\nu\|<R$ 时 $p$ 是 $p+\nu$ 的唯一最近点。反之，任一最近点的位移必法向，故管内投影 $\mathcal P=P_{\mathcal M}$ 唯一。微分 $z=p+\operatorname{diag}(t_i A_i)p$ 与 $q(p)=b$，投影到 $T_p\mathcal M$，得到
$$
 D\mathcal P(z)=
 \left[I+\Pi_{T_p}\operatorname{diag}(t_i A_i)\big|_{T_p}\right]^{-1}
 \Pi_{T_p},\qquad
 \|D\mathcal P(z)-\Pi_{T_p}\|\le\frac{\|\nu\|}{R-\|\nu\|}.
$$
方括号内是切空间算子，扰动范数至多 $\|\nu\|/R<1$，法向乘子再由法向分量唯一决定。这也给出隐函数定理所需的可逆性，因而投影光滑。

若固定 $p\in\mathcal M$，$\|z-p\|\le r_0<R/2$，则 $\|p'-p\|\le2r_0$，其中 $p'=\mathcal Pz$。各块法线夹角正弦至多 $\|A_i(p_i'-p_i)\|/\|A_i p_i\|$，即对应秩一投影差的范数上界。由上一式在 $p'$ 使用投影导数估计，得
$$
 \|D\mathcal P(z)-\Pi_{T_p}\|\le 4r_0/R . \tag{3.11}
$$

**第三步，谱和非线性余项。** 在 $p\in\mathcal M$ 令 $H_p=G_p^\top W G_p$。它在切空间为零，在法空间正定，其非零特征值等于
$W^{1/2}\operatorname{diag}(\|A_i p_i\|^2)W^{1/2}$ 的谱。由
$2b_i a_i^-\le\|A_i p_i\|^2\le2b_i a_i^+$ 可知这些特征值全在 $[\ell_0,U]$。令各 $p_i$ 分别位于 $A_i$ 的最小或最大特征方向并按约束缩放，两个极端都能实际达到。法空间由各块的一维法线正交直和而成，故 $\Omega$ 将法空间等距送入切空间。

现取预解输出 $y$，$p=\mathcal P y$，$\nu=y-p$，$l=\|\nu\|$。输入满足 $d_{\mathcal M}(x)\le e/\Lambda$，每个 $p'\in\mathcal M$ 都是不动点，故 $l\le\Lambda d_{\mathcal M}(x)\le e$。若 $l=0$ 即终止。其余情形设 $g=\nabla\Phi(y)$，$g_0=H_p\nu$。由 $q(y)-b=G_p\nu+q(\nu)$、$\|G_y-G_p\|\le a_{\max}l$、$\|q(\nu)\|\le a_{\max}l^2/2$ 得
$$
 \|g-g_0\|\le\|W\|\big(3a_{\max}d_+/2+a_{\max}^2 l/2\big) l^2
 \le Kl^2,\qquad
 \ell_0 l\le\|g_0\|\le Ul .
$$
最后使用 $l\le R\le d_+/a_{\max}$。令 $r=\gamma Cg$，$r_0'=\gamma Cg_0$，则
$$
 \|r-r_0'\|\le\xi\|r_0'\|,\qquad
 \gamma c\ell_0(1-\xi)l\le\|r\|\le\gamma c(U+Ke)l .
$$
这给出 $L$。同时对 $\tau\in[\min(0,1-A),1]$ 有 $\|y+\tau r-p\|\le De<R/2$，覆盖更新段和斜率估计所用的整段。

**第四步，曲率、斜率与收敛。** 由 $\nabla(d_S^2/2)=I-\mathcal P$ 在该管内成立，故
$$
 k(\tau)=\frac{\langle r,D\mathcal P(y+\tau r)r\rangle}{\|r\|^2}.
$$
$\Pi_{T_p}r_0'=\gamma\beta\Omega g_0$，所以切向能量占比为 $k_0$。$r$ 与 $r_0'$ 的单位向量相差至多 $2\xi$。结合 (3.11) 得整段 $|k(\tau)-k_0|\le4\xi+4De/R=\varepsilon$。再由积分公式
$$
 \widehat\eta
 =\frac{\langle r,\nu\rangle}{\|r\|^2}-\int_0^1 k(\tau)\,d\tau .
$$
因 $\langle Cg_0,\nu\rangle=\langle g_0,\nu\rangle\ge\ell_0l^2$，$\|g_0\|^2\le U\langle g_0,\nu\rangle$，且误差 $|\langle C(g-g_0),\nu\rangle|\le cKl^3\le c\xi\langle g_0,\nu\rangle$，遂得
$$
 \frac{\langle r,\nu\rangle}{\|r\|^2}
 \ge\frac{1-c\xi}{\gamma c^2 U(1+\xi)^2}.
$$
这证明 (3.7)。代入 (3.1)，并用 $d_S(x)\le(1+L)\|r\|$ 得 (3.10)。由于已先验控制 $x^+$ 仍在 $R/2$ 管内，$d_{\mathcal M}(x^+)=d_S(x^+)\le e/\Lambda$。归纳即得全过程收缩。又有 $\|r\|\le\gamma c(U+Ke)\Lambda d_{\mathcal M}(x)$，步长尾和几何衰减，从而原点列 R 线性收敛到 $\mathcal M$。

**第五步，一阶锐性与固定锚点失败。** 在 $p\in\mathcal M$，$DF(p)=CH_p$，预解导数为 $(I+\gamma C H_p)^{-1}$。按法、切空间排序，$H_p$ 只有法向对角块，$\Omega$ 将法向送入切向。故松弛映射导数的法向块为
$$
 I-\alpha\gamma H_p|_{N_p}\,(I+\gamma H_p|_{N_p})^{-1}.
$$
写 $x=p+\nu$，$p=\mathcal P x$，$\nu\in N_p$。投影残差 $I-\mathcal P$ 在 $p$ 的导数为 $\Pi_{N_p}$，以上导数连续且 $\mathcal M$ 紧，Taylor 一阶余项对 $p$ 一致为 $o(\|\nu\|)$。取范数上界，再取实际达到极端谱的 $p$ 和相应单位法向量，就得 (3.6)。在 $U$ 方向，前述斜率积分公式给出 $\widehat\eta\to1/(\gamma c^2U)-k_0$，得严格负斜率的参数条件。

任取 $p\in\mathcal M$、单位法向特征向量 $v$，$H_pv=\theta v$，$\theta>0$。令 $p_h=\mathcal P(p-\sqrt h\,\Omega v)$、$y_h=p_h+hv$。投影光滑，$p_h=p-\sqrt h\,\Omega v+O(h)$，且 $F(y_h)=h\theta Cv+O(h^{3/2})$。于是
$$
 \frac{\langle F(y_h),y_h-p\rangle}{\|F(y_h)\|^2}
 =-\frac{\beta}{c^2\theta\sqrt h}+O(1)\longrightarrow-\infty .
$$
取 $x_h=y_h+\gamma F(y_h)$ 即是收敛到 $p$ 的可达输入，故固定锚点二次下界和任意该邻域上的单调性均失败。证毕。

#### 验算与边界

取两块二维，$\Omega$ 每块为逆时针直角旋转，
$$
 A_1=\operatorname{diag}(1,3/4),\quad A_2=\begin{pmatrix}1&1/5\\1/5&1\end{pmatrix},\quad
 W=\begin{pmatrix}1&1/4\\1/4&5/4\end{pmatrix},\quad
 b=(1/2,2/5),\quad \gamma=9/40,\quad\beta=2 .
$$
$A_1,A_2$ 的谱分别是 $\{0.75,1\},\{0.8,1.2\}$，$W$ 的谱约 $\{0.845492,1.404508\}$。直接算得 $\ell_0=0.6$，$U=1.1+\sqrt{0.07}$，$B_0=0.75$，$\gamma c^2 B_0=0.84375<1$，$R=2/3$。最大法向的极限斜率约 $-0.148597$。取 $A=6,e=10^{-3}$，(3.7)–(3.9) 得
$$
 e/\Lambda\approx6.98771243\times10^{-5},\quad
 \kappa\approx0.750881,\quad\eta_0\approx-0.213066,\quad
 L\approx3.331409,\quad
 \frac{2(1+\eta_0)}{1-\kappa}\approx6.317734 .
$$
该管证书按 $A=6$ 计算，故直接覆盖 $0<\alpha\le6$。更大的候选需重算整段。缩管后锐端点 $\alpha_*\approx8.514034$，流形最坏一阶最优参数约 $5.652128$。

为检验边界，令 $p=(1,0,1/\sqrt3,1/\sqrt3)$，取 $H_p$ 最大特征值的单位特征向量 $v$，用 $x^0=p+5\times10^{-5}v$。入口实测 $\Gamma(x^0)=6.016984\times10^{-5}$，低于上述半径。该点 $\operatorname{sym} DF(p)$ 的最小特征值约 $-0.843354$。为固定特征向量符号，取 $v$ 首坐标为负。反向只影响高阶项。

| $\alpha$ | $d_1/d_0$ | $d_5$ | $d_{10}$ |
|---:|---:|---:|---:|
| 1 | 0.765105 | $1.31\times10^{-5}$ | $3.44\times10^{-6}$ |
| 2 | 0.530204 | $2.09\times10^{-6}$ | $8.78\times10^{-8}$ |
| 5 | 0.174540 | $8.10\times10^{-9}$ | $1.31\times10^{-12}$ |
| 6 | 0.409467 | $5.75\times10^{-7}$ | $6.62\times10^{-9}$ |
| $\alpha_*$ | 1.000113 | $5.00\times10^{-5}$ | $5.00\times10^{-5}$ |
| $\alpha_*+0.1$ | 1.023607 | $5.62\times10^{-5}$ | $6.31\times10^{-5}$ |

在终点附近以 $e=10^{-3}$ 开始折半，候选上限依次为 $\alpha_*-10^{-1},\alpha_*-10^{-2},\alpha_*-10^{-3}$ 时，脚本得到的输入半径分别约为 $1.09\times10^{-6},1.36\times10^{-7},1.71\times10^{-8}$。这些是保守的充分半径。表中边界及越界两行检验的是局部放大，不能据此断言所有轨道发散。该模型适用于显式二次测量和指定旋转结构，未向黑箱去噪器转移。

### 3.4　复现与采用建议

运行同目录的 **verify_m3.py**，需要 Python 3、NumPy 和 SymPy。SymPy 验算极值矩阵奇异值的迹与行列式，以及椭球算例的极端特征值和全域可解条件。脚本从原模型求解 DRS 两个近端问题，独立核对图、非光滑拐点、提升恒等式和逐步界。另以交换反射验证精确因子，遍历 378 组标量组合。对椭球模型，脚本以局部 Newton 法求全域唯一预解并检查方程残差，用独立的椭球乘子方程核验投影和沿段导数。数值抽样用于查错，定理的整段保证来自解析证明。

**建议正文优先保留 (3.2) 的全类极值、(3.3) 的同一步配对、两个不同的端点和可达图反例。** 需要展示非仿射结构时，再列 (3.5)–(3.9) 及双椭球算例。第一个模型揭示何时允许超过 2 却不宜按最坏一步选它，第二个模型给出何时最优一阶参数本身就超过 2。两个结论的量词不同。

## 模块四　算法嵌入、松弛区间与原变量恢复

本节均在实有限维欧氏空间中。除显式说明退化度量外，$M\succ0$。记 $x=y+\lambda v,\ Mv\in F(y)$，$S=\operatorname{zer}F$；距离用整个 $S$ 的当前最近点。有限维下非空闭的度量像 $\sqrt M S$ 足以保证最近像点存在。零度量边无需定义剖面，投影状态保持不变。所有精确区间均针对固定正松弛参数，允许任意起点时以非解起点检验严格端点。验算入口为 $\texttt{verify\_m45.py}$。

### 4.1　[定位：必用] A1，曲率增益应对照真实斜率

令 $F(u,n)=(n,n)$、$S=\mathbb R\times\{0\}$、$M=I$。对任意 $\lambda>0$，$(I+\lambda F)$ 的行列式为 $1+\lambda$，故预解全域唯一。令 $y=(u,n)$，则 $v=(n,n)$，$x=(u+\lambda n,(1+\lambda)n)$，而 $P_Sx=(u+\lambda n,0)$。若 $n\ne0$，
$$
 H(\tau)=\tfrac12(1+\tau)^2-\tau^2,\quad
 \kappa=\tfrac12,\quad \eta=\tfrac12H'_-(\lambda)=\tfrac{1-\lambda}{2},
 \quad L=\frac1{\sqrt2\lambda}.
$$
故保留真实斜率但令 $\kappa=0$ 给 $0<\alpha<(1+\lambda)/\lambda$；保留曲率给 $0<\alpha<2(1+\lambda)/\lambda$。直接更新法向为 $(1-\alpha\lambda/(1+\lambda))x_n$，所以后一界恰为全空间稳定区间。端点法向翻号，超出时放大。推荐 $(\lambda,\alpha)=(1,3)$，零曲率界 2、精确界 4、比值 $1/2$；或 $(3/2,3)$，真实斜率 $-1/4$、两界 $5/3,10/3$、比值 $4/5$。原参数 $\lambda=1/4$ 的零曲率界已经是 5。

固定任意 $p_*=(u_*,0)$，令 $y_\epsilon=(u_*-\sqrt\epsilon,\epsilon)$，$\epsilon\downarrow0$。在每个 $p_*$ 的任意小邻域，
$$
 \frac{\langle F(y_\epsilon),y_\epsilon-p_*\rangle}
      {\|F(y_\epsilon)\|^2}
 =\frac{1-\epsilon^{-1/2}}2\longrightarrow-\infty.
$$
由于 $x_\epsilon=y_\epsilon+\lambda F(y_\epsilon)\to p_*$，这些边是可达的。任意固定有界线性算子 $V$ 的二次型除以 $\|F(y_\epsilon)\|^2$ 有界，所以即使在局部可达图上也不存在相对该锚点的 oblique weak Minty 下界。与经典固定锚点分析的比较可参照 [Evens–Pas–Latafat–Patrinos](https://doi.org/10.1007/s10107-024-02182-0)。脚本检查剖面、严格斜率、端点、负向构造及两组比值。

### 4.2　[定位：必用；可和路线备选] 交替度量的乘积判据

**定理。** 设 $S$ 非空闭，$\mu I\preceq M_k\preceq U I$ 且 $\mu>0$。沿每条实际选取的 $M_k v^k\in F(y^k)$，$v^k=(x^k-y^k)/\lambda_k$，假设有
$$
 d_{S,M_k}(x^{k+1})\le q_k d_{S,M_k}(x^k),\qquad
 \|x^{k+1}-x^k\|_{M_k}\le B\,d_{S,M_k}(x^k).
$$
定义 $m_k=\sqrt{\lambda_{\max}(M_k^{-1/2}M_{k+1}M_k^{-1/2})}$，$r_k=m_kq_k$。可用任何已知较小的、在相关状态区域上成立的距离比较因子替换 $m_k$。若 $\sup_k r_k<\infty$，存在整数 $p\ge1$、$\theta<1$ 使每个分块满足 $\prod_{i=0}^{p-1}r_{jp+i}\le\theta$，则分块距离 $Q$-线性收缩，完整度量距离、欧氏距离及原序列均 $R$-线性收敛，且原变量极限属于 $S$。假设可以逐边成立；全局结论须保证各步可执行，局部版须由选支及区域不变性保证全轨道覆盖。

**证明。** 对每个 $z\in S$，$\|x-z\|_{M_{k+1}}\le m_k\|x-z\|_{M_k}$；取下确界得 $\delta_{k+1}\le r_k\delta_k$。分块相乘，再用至多 $p-1$ 个有界前缀因子得 $\delta_{jp+i}\le C\theta^j\delta_0$。若 $\theta=0$，首块已到 $S$，由位移界续步固定。否则，$\|x^{k+1}-x^k\|\le B\mu^{-1/2}\delta_k$，几何尾和给出 $R$-线性极限；闭性与 $d_S(x^k)\to0$ 给极限归属。若采用稿件耗散 $d_{S,M_k}(x^{k+1})^2+c_k\|x^k-y^k\|_{M_k}^2\le d_{S,M_k}(x^k)^2$，可取 $B=\sup_k\alpha_k/\sqrt{c_k}$，以及 $q_k=\sqrt{1-c_k/(1+L_k)^2}$ （有非解边时根号必非负）。严格逐步 $Q$-线性需要更强条件；块乘积无法推出同样的逐步结论。

**原例及对照。** 对 $F(u,n)=(n,n),\,\lambda_k=1,\,M_k=\operatorname{diag}(1,b_k)$，每一步唯一。令 $h=b_kn/(b_k+1)$，解得 $y=(u-h,h),\,v=(h,h/b_k)$。直接代入得
$$
 H^{M_k}(\tau)=\frac{b_k}{1+b_k}(b_k+2\tau-\tau^2),\
 \eta_k=0,\ \kappa_k=\frac{b_k}{1+b_k},\ L_k=\frac{b_k}{\sqrt{1+b_k}} .
$$
对固定 $0<\alpha<2(1+b_k)$，精确同度量距离比 $q_k=|1-\alpha/(1+b_k)|$。取 $b_{2j}=1,b_{2j+1}=3,\alpha=3$，精确相邻比 $\sqrt3/2,\,1/(4\sqrt3)$，周期乘积 $1/8$。用全空间算子界 $m_{2j}=\sqrt3,m_{2j+1}=1$ 也得 $\sqrt3/8<1$。两步切向总位移为 $-3n/8$，有符号法向变为 $-n/8$，极限 $(u_0-n_0/3,0)$。原可和命题若用于此交替序列，必需 $\nu_{2j}\ge2$，故假设失败。允许把奇步改成 $b=5$；测得相邻比 $\sqrt5/2>1$，两步乘积 $1/4$，直接显示逐步 $Q$-收缩的缺口。可和版本取 $b_k=1+2^{-k}$，有 $M_{k+1}\preceq M_k$（$\nu_k=0$），$\inf\kappa_k\ge1/2$，同一非单调算子在 $\alpha=3$ 时 $q_k\le1/2$。固定锚点失效由 4.1，且 $M_k^{-1}$ 一致有界使相应输入仍可达。脚本检查三种度量序列的前 80 步及精确周期比。文献对比以 [Rockafellar, Variable-Metric Proximal Point Algorithm, Theorem 2.2 和 §3](https://sites.math.washington.edu/~rtr/papers/rtr261-VariablePPA.pdf) 的具体算法与假设为准。

### 4.3　[定位：必用] 近端增广拉格朗日例，切向二阶检验和全空间谱

对一般 $C^1$ 目标、等式 $Gu=0$、$Q\succ0,c>0$，选取实际取得的全局或局部近端 ALM 极小点 $\bar u$ 并令 $\bar p=p+cG\bar u$。一阶必要条件给 $Q(u-\bar u)=\nabla f(\bar u)+G^\top\bar p$、$c^{-1}(p-\bar p)=-G\bar u$，即 $Mv=F(y)$（$\lambda=1$）。一般 $C^1$ 情形仍须单独给出子问题取得性、闭 KKT 集和覆盖选支的条件。这里按定义 $S$ 是实际 KKT 集；如果整体剖面假设只在可执行序列上成立，结论亦只针对这些序列。

原例 $f(u,n)=-un+3n^2/4$、约束 $n=0$。可行切向非零向量 $(1,0)$ 的拉格朗日 Hessian 二次型为 0（约束是线性的），故每个 KKT 点均失去严格/强二阶充分条件。子问题 Hessian $\left(\begin{smallmatrix}2&-1\\-1&7/2\end{smallmatrix}\right)$ 行列式为 6，首主元为 2，故全域唯一精确解。记 $d=p-u$、$h=(n-d)/3$，则 $\bar n=h,\bar u=u+h/2,\bar p=p+h$。$S=\{(t,0,t)\}$ 是闭直线，$M=\operatorname{diag}(2,1,1)$；$2u-p$ 沿所有松弛步不变。法向商坐标 $(n,d)$ 未松弛矩阵
$$
 U=\begin{pmatrix}1/3&-1/3\\1/6&5/6\end{pmatrix}
$$
在 $d=-n/2$ 方向的特征值为 $1/2$，另一个为 $2/3$。两特征值互异，松弛后为 $1-\alpha/2,1-\alpha/3$。因此对任意初值全空间收敛到 $(2u_0-p_0,0,2u_0-p_0)$ 的精确正区间是 $0<\alpha<4$。在 4，沿第一特征向量二周期；在 $>4$，该方向放大；$\alpha=0$ 恒等。此谱结论不要求第一步的 $M$ 距离收缩。在 $\alpha=3,(n,d)=(1,1)$ 时更新到 $(-2,1)$，且 $d_{S,M}^2=n^2+2d^2/3$，首步距离比为 $\sqrt{14/5}$。此时所有输入一步落入 $d^+=-n^+/2$（可直接验矩阵），从第二步起精确减半。在该平面 $\bar n=n/2$；代入 $v=(-h/2,h,-h)$、$y$ 和距离即得原式 $H=(7+14\tau-8\tau^2)/15$、$\eta=-1/15,\ \kappa=8/15$，故零曲率界为 $28/15$，曲率界为 4。脚本在符号层复算全部矩阵和剖面，并检验端点与初值反例。

### 4.4　[定位：必用] 非凸 PDHG，广义次微分和可达图

在 $\mathbb R^n\times\mathbb R^m$ 上，以 $\partial$ 表示 Mordukhovich 极限次微分，即由函数值收敛且 Fréchet 次梯度收敛的序列得到的图。输入为两个闭真函数 $f$ 和 $h$，稿件的 $h=g^*$ 在来自 Fenchel 共轭时自动凸；若单独指定非凸 $h$，算法对应鞍型表示 $\mathcal L(u,p)=f(u)+\langle Ku,p\rangle-h(p)$，勿直接换称同一个原始 $g$。精确近端用全局 $\arg\min$ 定义，须假设有选支或证明取得。设 $\mathcal A=(\partial f+K^\top p,\partial h-Ku)$。近端全局极小条件与光滑项精确求和法则给
$$
 s^{-1}(u-\bar u)-K^\top p\in\partial f(\bar u),\qquad
 t^{-1}(p-\bar p)+K(2\bar u-u)\in\partial h(\bar p).
$$
移项即 $M(x-y)\in\mathcal A(y)$，$M=\bigl(\begin{smallmatrix}s^{-1}I&-K^\top\\-K&t^{-1}I\end{smallmatrix}\bigr)$。Schur 补 $t^{-1}I-sKK^\top$ 给半正定/正定界分别 $st\|K\|^2\le1/<1$。只有当相关近端目标使零次梯度成为全局最优的充分条件时（如凸，或 $\rho$-弱凸且步长 $<1/\rho$），才可用反向等价。反例 $f(u)=-u^2+u^4$，中心 0 步长 1 时零为驻点，而 $\pm1/2$ 的目标值为 $-1/16$。一般 $\sqrt M\operatorname{zer}\mathcal A$ 的闭性需要独立保证，不能仅以 $f,h$ 闭真推出。

原例 $K=1/2,s=t=1,f=-u^2/8,h=p^2/2$ 的两个近端 Hessian 分别 $3/4,2$。故每个图边通过 $x=y+M^{-1}\mathcal A(y)$ 达到，且解析解恰为两步近端。写 $\xi=\bar p-\bar u/2$，$v=\xi(4/3,5/3)$，$S=\{(a,a/2)\}$；令行向量 $\ell=(-1/2,1)$，则 $\ell M^{-1}\ell^\top=1$，距离为 $|p-u/2|$，$\ell v=\xi/1$ 且 $\|v\|_M^2=7\xi^2/3$。所以
$$
 H(\tau)=\frac{3+6\tau-4\tau^2}{7},\quad
 \eta=-1/7,\quad \kappa=4/7,\quad L=\sqrt{3/7}.
$$
法向松弛比 $|1-\alpha/2|$，窗口 $(0,4)$，边界 4 法向翻号。对任意固定 $z_*=(a,a/2)$，令 $y_\epsilon=(a-\sqrt\epsilon,(a-\sqrt\epsilon)/2+\epsilon)$，则与该点的归一化内积为 $4(1-\epsilon^{-1/2})/5$；由于 $M$ 可逆及两个强凸子问题，上述图边确为局部可达。故任意固定 $V$ 的 oblique weak Minty 条件均失败。该例原始目标 $f+g\circ K\equiv0$，贡献是非单调表示及选支稳定性。对照 [Evens–Latafat–Patrinos, JOTA](https://doi.org/10.1007/s10957-025-02680-x)。

### 4.5　[定位：必用；临界轨道为冲 SIOPT 备选] 圆周管邻域与临界 $\alpha=4$

取 $M=I,\lambda=1$，$R$ 为平面正 $90^\circ$ 旋转，$F(y)=(\|y\|^2-1)(I+R)y/2$，闭解集 $S=\{0\}\cup\mathbb S^1$。令 $y=tp,b=(t^2-1)/2$，$\|p\|=1$。输入 $x=t[(1+b)p+bRp]$ 的半径 $r(t)=t\sqrt{(t^4+1)/2}$ 自 0 严格增至无穷；给定半径后，仅需逆转一个确定的旋转，故全域唯一。$DF(p)$ 的对称部特征值为 $(1\pm\sqrt2)/2$；导数负方向使每个单位点附近非单调。

**管的构造。** 固定 $\alpha\in(0,4)$，写 $T=\max\{1,|1-\alpha|\}$，并固定外管 $U=\{z:|\|z\|-1|<1/4\}$，其中 $P_S z=z/\|z\|$（原点不会获选）。因
$$
 \sup_{\tau\in[1-\alpha,1]}\|y+\tau v-p\|\le
 |t-1|+T\sqrt2\,|b|t ,
$$
有 $\delta_\alpha>0$ 使输入半径差小于 $\delta_\alpha$ 时整段在 $U$，特别是 $x^+\in U$。此处使用 $r'(1)=2>0$ 与 $r^{-1}$ 的连续性。统一于 $p$，有 $v/(t-1)\to p+Rp$、$(x-P_Sx)/(t-1)\to2p$，故按 $H'_-(1)/2=\langle v,x-P_Sx\rangle/\|v\|^2-1$ 得 $\eta_{\rm exact}\to0$；由 $DP_S(z)=(I-zz^\top/\|z\|^2)/\|z\|$ 得 $-H''(\tau)/2\to1/2$ 在整段上一致。误差界比值是 $\sqrt2/[t(t+1)]$。选 $0<\epsilon<1/2$ 满足 $c=\alpha[2(1-\epsilon)-\alpha(1/2+\epsilon)]>0$，将 $\delta_\alpha$ 再缩小即可统一使用 $\eta=-\epsilon,\kappa=1/2-\epsilon,L<\infty$。三角不等式 $d_S(x)\le(1+L)\|v\|$ 给 $d_S(x^+)\le qd_S(x)$ 且 $q<1$。因已独立检查 $x^+\in U$，其半径差就是 $d_S(x^+)<\delta_\alpha$，由归纳得到整条轨道处于内管。耗散给 $\|x^+-x\|\le\alpha d_S(x)/\sqrt c$，故轨道 $R$-线性到圆上的一点。对 $x$ 在圆上，预解与更新均保持其自身。直接径向导数 $1-\alpha/2$；$\alpha>4$ 时跨过圆的径向偏差在任意足够小管内会被放大，故圆不能在该参数下局部稳定。

**临界点精算。** 当 $\alpha=4$，令 $\delta=t^2-1$，它随每次输入的逆半径唯一决定。已知 $\|x\|^2=1+2\delta+3\delta^2/2+\delta^3/2$，直接代入 $x^+=t[(1-3b)p-3bRp]$ 得 $\|x^+\|^2=1-2\delta+3\delta^2/2+9\delta^3/2$。由解析逆函数，$\delta_+=-\delta+(5/2)\delta^3+O(\delta^4)$；复合两步 $\delta_{++}=\delta-5\delta^3+O(\delta^4)$。因此充分小的非零 $|\delta|$ 在偶步保持相同符号、严格减小且趋零（局部余项绝对值可压到 $ (5/2)|\delta|^3$ 以下），奇步也留在外管且趋零。两步倒平方差为 $10+O(|\delta|)$，故 $\delta_{2j}^2\sim(10j)^{-1}$，距离仅以 $j^{-1/2}$ 衰减。单步角差
$$
 \Delta(\delta)=\arg(1-3b-3bi)-\arg(1+b+bi)
 =-2\delta-2\delta^2+O(\delta^3).
$$
相邻两步角差为 $-4\delta^2+O(\delta^3)$，最终同号、趋零、但总和发散到 $-\infty$。半径趋 1，偶步相位穿过每个相位任意多次且跨越误差趋零；于是原序列无极限。临界点展示了同一具体多项式中距离趋零与原变量收敛的差别。脚本符号检查三阶系数，并在 $\alpha=3.99,4,4.02$ 分别复算近边界行为。

### 4.6　[定位：必用] DRS 提升的双向代数恒等式

在 $\mathbb R^d$，设 $A_1,A_2$ 为任意关系，$J_i=(I+A_i)^{-1}$ 全域单值。取
$$
 T=I-J_1+J_2(2J_1-I),\quad Q(a,b)=a-b,\quad
 P=Q^\top Q,\quad G(a,b)=(A_1a+b,\ A_2^{-1}b-a).
$$
假设 $S=\operatorname{Fix}T\ne\varnothing$ 且闭，如 $J_i$ 连续时所保证。对任意 $x$ 记 $a=J_1x,\ w=J_2(2a-x)$，$\Phi(x)=(a,a-Tx)=(a,2a-x-w)$。由预解定义 $x-a\in A_1a$、$b=2a-x-w\in A_2w$；于是
$$
 Q\Phi(x)=Tx,\qquad Q^\top(x-Tx)=(a-w,w-a)\in G\Phi(x).
$$
若 $P(z-y)\in G(y)$ 且 $Qz=x,\ y=(a,b)$，令 $r=x-Qy$。第一块 $r-b=x-a\in A_1a$ 强制 $a=J_1x$；第二块 $a-r=2a-b-x\in A_2^{-1}b$ 等价于 $a-r=J_2(2a-x)$。由此 $y=\Phi(x)$，全空间退化预解唯一。取 $r=0$ 得 $Q(\operatorname{zer}G)\subseteq\operatorname{Fix}T$，反向用 $Tx=x$ 与 $\Phi(x)$。另外 $J_1 S=\operatorname{zer}(A_1+A_2)$：对固定点 $w=a$，两预解包含相加得零；若选 $-b\in A_1a,b\in A_2a$，取 $x=a-b$ 则两预解都输出 $a$，所以固定。对任意提升射线，$\|h\|_P=\|Qh\|$，$d_{\operatorname{zer}G,P}(z)=d_S(Qz)$。因此完整剖面及其耗散逐点一致。$J_1$ 在投影极限连续给出 shadow 收敛；局部 Lipschitz 给相同 $R$-线性上界。提升变量的原序列满足 $z^{k+1}=(1-\alpha)z^k+\alpha\Phi(Qz^k)$。即使 $\Phi$ Lipschitz，核分量也有因子 $1-\alpha$，$\alpha>2$ 时任意初始核差会放大，不能把 quotient 的超松弛率写成提升变量的收敛。

原例检查 $A_1,A_2,J_1,J_2,T,\Phi,Q$ 的矩阵恒等式，且 $v=x-Tx=n(2,1)/5$，取 $\zeta_*=((4p,p),(3p,p))$ 得
$\langle Q^\top v,\Phi(x)-\zeta_*\rangle=2n(u-p)/5$、
$\|Q^\top v\|^2=2n^2/5$，沿 $n\downarrow0,u=p-\sqrt n$ 局部归一化比趋 $-\infty$。$\Phi(p,0)=\zeta_*$ 且连续，确为对应可达图。提升是 [Bredies–Chenchene–Lorenz–Naldi](https://arxiv.org/abs/2109.11481) 和 [Evens 等](https://arxiv.org/abs/2305.03605) 已用的代数结构；新内容来自该结构上正曲率与移动锚点的估计。

### 4.7　[定位：必用] 标准非凸 ADMM，可嵌入的状态与不能一般恢复的变量

**条件迁移定理。** 令 $Au+Bz=c$ 为有限维等式约束，$f,g$ 为原始目标的两项。取固定罚参数 $\beta>0,\gamma=1/\beta$，标准未松弛、$u$ 先更新的精确 ADMM 为
$$
 \begin{split}
 u^{k+1}&\in\arg\min_u\;\{f(u)+(\beta/2)\|Au+Bz^k-c+d^k\|^2\},\\
 z^{k+1}&\in\arg\min_z\;\{g(z)+(\beta/2)\|Au^{k+1}+Bz-c+d^k\|^2\},\\
 d^{k+1}&=d^k+Au^{k+1}+Bz^{k+1}-c .
 \end{split}
$$
假设这两类子问题实际取得。令像函数 $f_A(a)=\inf_{Au=a} f(u)$、$g_B(w)=\inf_{c-Bz=w}g(z)$，假设两者闭真，所考察中心的像近端 $J_f=\operatorname{prox}_{\gamma f_A}$、$J_g=\operatorname{prox}_{\gamma g_B}$ 有唯一值（全域版要求对所有中心，局部版仅限于下述中心和邻域上的选支）。定义 $s^k=Au^{k+1}+d^k$，$w^k=c-Bz^{k+1}$。对选中的原子问题极小值，沿纤维比较得其原目标值等于像函数，跨纤维取下确界再得 $w^k=J_gs^k$。同理 $Au^{k+2}=J_f(w^k-d^{k+1})=J_f(2w^k-s^k)$；且 $d^{k+1}=s^k-w^k$。故 $s^{k+1}=s^k-J_gs^k+J_f(2J_gs^k-s^k)$。反过来，从这些近端像及相应取到的纤维极小点可逐步构造 ADMM。此段证明针对列出的标准更新；其他松弛位置需另推，不能直接代入 $\alpha$ 就称同一 ADMM。

可令 $A_1=J_g^{-1}-I,\ A_2=J_f^{-1}-I$ 代入 4.6（两个关系反映的是像近端的精确最小分支）。于是退化预条件 $P=Q^\top Q$ 嵌入成立。有限维下若 $T$ 的非空固定点集闭，$\operatorname{Fix}T=Q(\operatorname{zer}G)$ 也是闭像，且模块一的统一线性剖面假设沿 $s^k$ 成立，得到 $s^k$ 到某个固定点的 $R$-线性率。若 $J_g$ 在极限邻域 Lipschitz，$w^k,d^{k+1}$ 同率收敛，$Au^{k+2}=w^k+s^{k+1}-s^k$ 同率到同一个 $w^\infty$。要恢复原变量，可加以下任一条件。

- $A,B$ 各自列满秩。存在有界线性左逆把像误差转为原变量误差。
- 沿实际像值，纤维极小点由同一个在极限处 Lipschitz 的单值选择给出，且极限选择仍为纤维极小点。用选择映射作用在同率收敛的像上。
- 若只要求原变量收敛，假设实际纤维极小点序列有界、两个纤维 $\arg\min$ 图在极限处闭且极限纤维极小点唯一。任取收敛子列，其极限属于唯一纤维解；有限维有界性推出整列收敛。无 Lipschitz 常数时此路线未给原变量线性率。

恢复后得到可行性。若 $f,g$ 为 $C^1$，原精确子问题的一阶条件取极限给原 KKT；非光滑时可另假设相关广义次微分图在该序列上闭（例如次微分图闭于函数值也收敛的序列，并补证函数值收敛）。Bredies 的退化 DRS 减维及 [Themelis–Patrinos 的非凸 ADMM 等价，定理 5.5、5.6、5.8](https://arxiv.org/abs/1709.05747) 已区分像与原变量；这里给出的只是与距离剖面定理对接的具体条件。

**强反例（每个原子问题有唯一全局最小值）。** $u\in\mathbb R,\ z=(t,w)\in\mathbb R^2$，约束 $u-t=0$，$\beta=1$，
$$
 f(u)=u^2/2,\qquad
 g(t,w)=t^2/2+(t^2+w^2)(tw-1)^2 .
$$
两项非负且光滑多项式，$g$ 的 Hessian 在 $(1,0)$ 处不定。每个 $t$ 的唯一纤维极小点是 $w=1/t$ 若 $t\ne0$、$w=0$ 若 $t=0$，且像函数恒为 $t^2/2$。因此两个精确子问题对任意输入都唯一；原问题有唯一全局极小点 $(0,0,0)$。ADMM 直接化为
$$
 u^+=\tfrac12(t-d),\qquad t^+=\tfrac12(u^++d),\qquad
 d^+=u^++d-t^+=t^+ .
$$
取 $t_0=d_0\ne0$ 且 $w_0=1/t_0$，得到 $u^{k+1}=0,\ t_{k+1}=d_{k+1}=t_k/2,\ w_{k+1}=2^{k+1}/t_0$。两个像近端都是 $I/2$，$T=I/2$，$S=\{0\}$ 闭，且 $s^k=t_k$；商空间严格线性收敛，原第二块的核坐标仍指数逃逸。纤维选择单值、每个子问题全域唯一和像函数强凸光滑均已满足。故一般两块非凸 ADMM 的原变量结论应从稿件算法清单撤下，保留有恢复假设的条件版或只保留像变量。脚本用有理数检查 20 步/罚数转化，并验证 Hessian 的负特征值。

## 模块五　PnP 控制器和实验记录复核

### 5.1　[定位：必用] BB2 与残差回退不能认证距离下降

**量词和模型。** 在 $\mathbb R$，$M=I,\lambda=1$，取 $J_1=I,\ D(t)=t-r(t)$，
$$
 r(t)=\begin{cases}t,&t\le1,\\1+(t-1)/(24/5),&t>1.\end{cases}
$$
于是 $T=D,\ S=\operatorname{Fix}T=\{0\}$ 闭，预解关系 $F=T^{-1}-I$ 的全域唯一输出就是 $T$，任何 $x$ 对应 $v=x-Tx=r(x)\in F(Tx)$。两段在 1 连续；该例甚至有全域 Lipschitz 残差与唯一当前最近点。取前一状态 $29/5$，前一松弛 $12/5$，则 $r(29/5)=2$，新状态 $29/5-(12/5)\,2=1$，残差为 1。BB2 原值
$$
 \frac{\langle \Delta r,\Delta z\rangle}{\|\Delta r\|^2}
 =\frac{-24/5}{-1}=24/5.
$$
若截断和平滑后试探 $\alpha\in[12/5,14/5]$，则试探状态 $1-\alpha<0$，距离和残差都为 $\alpha-1\in[1.4,1.8]$。距离从 1 上升；三点残差最大值至少 2，保护阈值至少 $1.18\times2=2.36$，所以接受。

**含普通指数平滑初始化的可达版本。** 当最近两次保留状态均在 $(1,\infty)$，原始 BB2 始终为 $24/5$。因此从任意通常初值（如 1.6）以固定非零新信息权重做普通指数平滑，且上限保持 2.8，有限步后提议 $\alpha_j>2$。事先取起点使选择的第 $j$ 步准确落在 1。具体地，令该步之前的初始残差为 $\prod_{i=0}^j(1-5\alpha_i/24)^{-1}$；在右段，下降残差依次乘 $1-5\alpha_i/24$，直至 1，所有更早的点严格大于 1，均不触发回退。到达 1 的割线仍给相同 BB2。下一试探系数仍大于 2 且不超过 2.8；上一残差大于 $12/7$，试探残差不超过 1.8，仍通过保护。本结论针对稿件定义的残差规则和上述平滑条件，说明保留步可增大 $d_S$，单凭它并不能推断该程序的极限行为。

真实移动锚点系数为 $\langle r(z),z-P_Sz\rangle/\|r(z)\|^2$（唯一投影时）；二点差分一般不能恢复它或整段的 $\kappa$。原稿线性 DRS 例有同方向连续残差差 $\Delta r=\Delta z/5$，于是 BB2 为 5，同时真实 $1+\eta=1$；5 恰为法向最优松弛系数。条件命题仍可用于满足剖面、误差界和统一松弛裕量的可达图；把条件命题、受到剖面启发的经验规则、定预算实验三者分别表述。严格下降允许 $\alpha>2$ 当且仅当该耗散证书满足 $1+\eta>1-\kappa$，而证书自身的最优点超出 2 则须 $1+\eta>2(1-\kappa)$。AA 的组合候选一般不共线，不能用原射线估计替代。原始谱步长和相近的保护方式可分别引用 [Barzilai–Borwein](https://doi.org/10.1093/imanum/8.1.141) 和 [Xu 等的自适应松弛 ADMM](https://openaccess.thecvf.com/content_cvpr_2017/html/Xu_Adaptive_Relaxed_ADMM_CVPR_2017_paper.html)。

### 5.2　[定位：必用] Table 2，Ryu 条件的实际证据与浮点精度

Ryu 等的 Assumption (A) 要求存在对所有输入对有效的 $\epsilon$，使 $I-D$ 的差分范数不超过 $\epsilon$ 倍输入差分范数。他们的 PnP-DRS Theorem 2 在其保真项假设下还要求 $\epsilon<1$ 和相应保真项步长条件才能由定理推出收缩。用稿件给定的 $p=x_+-x_-$、$q=D(x_+)-D(x_-)$ 在同一输入对上计算
$$
 e(p,q)=\frac{\|p-q\|}{\|p\|}=\sqrt{1-2a+g^2}.
$$
可用一次 $e\ge1$ 否定严格 $\epsilon<1$，有限样本中的所有 $e<1$ 仅给出全局常数的下界。$g>1$ 单独无法否定，例如 $D=1.1I$，残差 Lipschitz 常数是 0.1；$a<0$ 一定给 $e>1$。不能把不同扰动方向、半径或图片上的列极值当同一对代入。若想直接搜索较大的 $e$，可用 $(I-J_D)^\top(I-J_D)$ 的矩阵自由 Krylov 搜索，再以真正双点前向验证；这里仅独立重读现有前向记录。MRI 欠采样保真项 $A^*A$ 存在核，故出于另一独立原因不能直接套用该强凸保真版本的定理。来源为 [Ryu 等，ICML 2019，Assumption (A)、Theorem 2](https://proceedings.mlr.press/v97/ryu19a/ryu19a.pdf)。

**确有精度标签问题。** 稿件 Table 2 的多项数字与仓库 $\texttt{probes.json}$ 和 $\texttt{probe\_stress.json}$ 的 float32 前向记录吻合，例如 DRUNet 的 $a=-0.0286,g=2.8151,\beta=-5.2701$，以及 FDnCNN 高噪声的 $a=-0.1235,g=3.0514,\beta=-6.3178$。这些前向结果在差分归约中用双精度，不等同于网络 float64 前向。单独的 $\texttt{probe\_fp64.json}$ 和 $\texttt{probe\_stress\_fp64.json}$ 验过同方向在 $h=10^{-3}$ 的实际 float64 前向，给出的相应 DRUNet $a=-0.0314,g=2.8336,\beta=-5.3696$，FDnCNN 高噪声 $a=-0.1236,g=3.0514,\beta=-6.3188$。要么按现有精度与尺度如实分列，要么用独立 float64 文件重出 Table 2；标题中的“三个尺度均双精度前向”与现有和表中数字吻合的记录不一致。不同列的 $\beta$ 与 $a,g$ 甚至不必由同一方向产生，建议保留单独的 $e_{\rm obs}$ 证据列。脚本核对全部保存条目的 $a-g^2=\beta$，并从同对数据重算 $e$。

| 配置和前向记录 | 最大观测 $e$ | Ryu 的 $\epsilon<1$ 结论 |
|---|---:|---|
| DnCNN，名义，float64 | 1.220705 | 这一个模型/工况有反证 |
| DRUNet，名义，float64 | 1.937958 | 有反证 |
| FFDNet，名义，float64 | 1.133599 | 有反证 |
| FDnCNN，$\sigma=0.2$，float64 | 2.080211 | 有反证 |
| RealSN 4-layer，名义，float64 | 0.953983 | 样本未反证 |
| DDPM，$\sigma=0.2$，float64 | 2.136340 | 有反证 |
| FFDNet，实验剂量 $\sigma=0.025$，float64 | 0.998910 | 样本未反证 |
| FFDNet，$\sigma=0.035$，float64 | 0.998435 | 样本未反证 |

全名义集 float64 含 11 模型：11/11 有 $g>1,\beta<0$，6/11 观察到 $a<0$，**7/11** 有 $e>1$。其中还存在 $a>0$ 的工况反证，如名义 FDnCNN 的 $e=1.040098$。实验实际使用的 FFDNet $\sigma=0.025$ 不应借名义 0.0588 的反例下结论。探针来源 [固定 Git 提交下的原始记录](https://github.com/SOMEBODYJUN/co-work-anl/tree/b54b63e36ea679d9410f72193e86973f3c12625f/research/code/mdph-pnp/results)。

### 5.3　[定位：必用] Table 3，AA5 分母已查明，MRI 计时及同条件对照

从固定提交的 $\texttt{runs/brain4/raw.jsonl}$、$\texttt{runs/ab4/raw.jsonl}$、$\texttt{runs/paired4/raw.jsonl}$ 选取十个同样初值、同数据、同预算的 MRI 项（编号 2–11），以同一编号的 DRS 1.6@16 PSNR 减去 $0.2\rm\,dB$ 为阈值，在原始历史按 NFE 取第一次命中。下面均由逐例历史重算；时间是通过调用到首次命中的记录墙钟。

| 方法 | 第 16 次 PSNR（dB） | 达标 | 达标者平均 NFE | 达标者平均秒 |
|---|---:|---:|---:|---:|
| DRS 1.0 | 26.331045 | 0/10 | — | — |
| AA5 | 26.547200 | 2/10 | 16.0 | 5.149242 |
| DRS 1.6 | 26.801776 | 10/10 | 13.8 | 4.279430 |
| DRS 1.8 | 26.923095 | 10/10 | 12.4 | 3.830610 |
| 固定 DRS 2.2（同批省略行） | 27.088027 | 10/10 | 10.7 | 2.886554 |
| 自适应 cap 2 | 26.939659 | 10/10 | 11.6 | 3.071018 |
| 自适应 cap 2.8 | 26.976558 | 10/10 | 11.2 | 3.606320 |
| cap 2.8 关闭回退 | 26.976558 | 10/10 | 11.2 | 3.061853 |

**AA5 是合理的配对分母，但表头隐去了该口径。** 命中者恰为编号 5 和 10；DRS 1.6 在这两例上的均值是 13.0 次、3.927873 秒。因此 $-23.0769\%$ 和 $-31.0949\%$ 正确。若机械把两例均值除以十例基线的 13.8、4.279430，才会得到约 $-15.94\%$、$-20.33\%$，这种跨子集比例缺少配对意义。明确标注所有百分比均相对于该方法达标者的相同编号；对 AA5 独立报告 2/10，并可附十例共同 16-NFE 的 PSNR。原文章中的达标是有参考 GT 的离线比较指标。

**放宽 cap 的效果。** 相对 cap 2，十例平均首次 NFE 少 $3.4483\%$，表内原始秒数慢 $17.4307\%$（用截断显示 3.61/3.07 计算是 $17.59\%$），10 例中 9 例更慢。网络累计用时分别为 3.566407、3.035906 秒，几乎解释了 $0.5353$ 秒的墙钟差；两组都没有回退。关闭回退组的 PSNR 和达标 NFE 与 cap 2.8 一致，但计时为 3.061853 秒，因此不能把计时差归因于多做回退或控制器的计算成本。公开重复计时时可用同进程预热、同一设备和线程、轮换执行顺序、配对重复测量和明确的前向同步。第 16 次 cap 放宽在十例平均 $+0.036899\,\rm dB$，10/10 为正，支持小幅配对差。表中应列同批固定 DRS 2.2，它在这十例上按达标次数、墙钟和定预算 PSNR 均领先自适应两组；其它工况的稳定性表现须另由对应逐例结果支持。

**去模糊的 26 例配对。** 从 $\texttt{final\_split.jsonl}$ 逐例配对 $\texttt{hybrid}$ 和 $\texttt{hybrid2}$ 的同一 12-NFE 记录。放宽 cap 平均 $+0.019823\,\rm dB$，中位 $+0.012131\,\rm dB$，胜 21/26，个体范围 $[-0.002096,+0.112517]\,\rm dB$。以种子 1066 的 100,000 次逐图配对 percentile bootstrap，95% 描述性区间为 $[0.011002,0.030508]\,\rm dB$。12 次下的均值 28.3511，与 16 次固定 1.8 的 28.3817、AA5 的 28.3965、HQS 的 28.7924 对照为预算与画质的折中。依据是固定实验日志的复算，未重跑神经网络。来源 [结果目录](https://github.com/SOMEBODYJUN/co-work-anl/tree/b54b63e36ea679d9410f72193e86973f3c12625f/research/code/mdph-pnp/results) 和 [首次达标的原统计口径](https://github.com/SOMEBODYJUN/co-work-anl/blob/b54b63e36ea679d9410f72193e86973f3c12625f/research/code/mdph-pnp/benchmarks/analyze.py)。

## 复算入口与证据版本

在归档目录运行

~~~bash
python -m pip install -r requirements.txt
python verify_all.py
~~~

脚本不依赖网络、原稿、GPU 或模型权重。计算环境为 Python 3.12.16、NumPy 2.3.5、SymPy 1.14.0。模块一和模块二使用符号或有理数检验，并给出需要浮点模拟的边界。模块三计算矩阵谱、测距及原图残差。模块四和五的脚本复算原始记录，可用 $\texttt{--probe-csv}$ 重新导出精确同对探针表。若从 Git 目录运行，则使用同仓库的 PnP 结果目录，也可用 $\texttt{--pnp-results}$ 指定已取得的固定版本结果。单独查看 $\texttt{verification-results.txt}$ 可检查本次输出。原始记录的提交及逐件校验和见 $\texttt{pnp-results/SHA256SUMS}$。

论文主线可用模块一的一步与轨道量词、模块二的非线性锐常数，以及模块三的原始数据定理。模块四中的条件迁移和临界反例可按篇幅择入。成像数据的精度、分母、固定步基线和归因按模块五校正。
