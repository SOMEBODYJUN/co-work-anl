# Weak Minty 类的显式查询相图与多步势

<a id="wm-span-phase"></a>

## 精确问题与裁决

取 \(L,R>0\)。令 \(\mathcal F_{L,R,\tau}\) 为所有有限维实欧氏空间上的全域 \(L\)-Lipschitz 单值算子及给定初点构成的类，其中存在算法未知的零点 \(x_*\)，满足 \(\|x_0-x_*\|\le R\) 和
\[
 \langle F(x),x-x_*\rangle\ge-\frac{\tau}{L}\|F(x)\|^2
 \qquad(\forall x),\qquad \tau=-\rho L\ge0.
\]
每次查询返回精确 \(F(x)\)。允许算法知道 \(L,R,\tau\)。查询必须满足
\(x^{k+1}\in x_0+\operatorname{span}\{F(x^0),\ldots,F(x^k)\}\)，\(x^0=x_0\)。不限制系数的自适应性与大小。下界允许维数随预算增加，不是固定维数渐近结论。

令 \(\mathfrak M_N(\tau)\) 对确定性算法取下确界，表示 \(N\ge1\) 次查询后，返回任意 \(\widehat x\in x_0+\operatorname{span}\{F(x^0),\ldots,F(x^{N-1})\}\)（不再计一次查询）的最坏平方残差的 minimax 值。最佳已查输出与原递推最后查询分别在下文说明。则
\[
 \frac{L^2R^2}{4(N+1)}\le \mathfrak M_N(\tau)
 \le L^2R^2\min\left\{1,\frac{27}{4(1-\tau)^2N}\right\}
 \quad(0\le\tau<1),                                      \tag{A}
\]
并且
\[
 \boxed{\mathfrak M_N(\tau)=L^2R^2\quad(\tau\ge1).}        \tag{B}
\]
因此对每个固定 \(0\le\tau<1\)，精确阶为 \(\Theta_\tau(N^{-1})\)，不存在整个 WMVI 类上的统一 \(O(N^{-p})\)、\(p>1\)。这已经在更强的 \(\tau=0\) 成立。全局两两共单调是更窄的类，其加速结论不被这些下界否定。

(A) 不是临界参数趋近 1 时的最优联合常数。更强的有限预算平台为 \(\tau\ge\cos(\pi/(N+1))\) 时同样有 (B)；尚未据此给出其余有限 \(N,\tau\) 的精确 minimax 值。下界由同一显式实例约束所有跨度选择，故对随机跨度系数逐样本路径也成立；本页不将它推广为任意点随机 oracle 的结果。

上界由下面的单调用记忆算法给出，初点直接返回还给出平凡上界 \(L^2R^2\)。原始递推的最后查询未由最佳/均值界证明同速率；若预知预算并把末次查询用于复查此前最佳点，\(N\ge2\) 时只将上界中的 \(N\) 改为 \(N-1\)。

设 \(L,R>0\)，\(G=F/L\)，\(\tau=-\rho L\ge0\)，\(x_*\) 是指定零点。全域假设为
\[
 \|G(y)-G(w)\|\le\|y-w\|,\qquad
 \langle G(y),y-x_*\rangle\ge-\tau\|G(y)\|^2,\qquad
 \|x_0-x_*\|\le R .
\]
以下上界只要求上述条件。\(L=0\) 或 \(R=0\) 时在初点即得零。所有范数为有限维实欧氏范数。维数可随预算变化。

## 公共递推

取 \(0\le\tau<a<1,\ s>0\)，令 \(z_0=x_0,\ g_{-1}=0\)。对 \(k=0,\dots,N-1\)，
\[
 y_k=z_k-a g_{k-1},\qquad g_k=G(y_k),\qquad
 z_{k+1}=z_k-sg_k .
 \tag{1}
\]
每次只查一个 \(F(y_k)\)，\(y_0=x_0\)，其余查询均属于 \(x_0+\operatorname{span}\{F(y_i):i<k\}\)。消去 \(z\) 得
\(y_{k+1}=y_k-(a+s)g_k+a g_{k-1}\)，是 OGDA+ 形式。初始化使用虚拟零向量，不假设已知任何零点。下文的 \(g_N\) 在分析中由函数定义，运行时不查询。

<a id="wm-ogda-positive"></a>

## 显式一步记忆法的正势证明

取 \(s=(a-\tau)(1-a)/(1+a)\)。令
\[
 e_k=y_k+a g_k-z_k=a(g_k-g_{k-1}),\qquad
 P_k=\|z_k-x_*\|^2+a^{-1}\|e_k\|^2 .
\]
由 \(y_{k+1}-y_k=-s g_k-e_k\) 与 Lipschitz 条件，
\(\|e_{k+1}\|^2\le a^2\|s g_k+e_k\|^2\)。
由 \(z_k=y_k+a g_k-e_k\) 与锚点不等式，
\[
 \|z_{k+1}-x_*\|^2-\|z_k-x_*\|^2
 \le [-2s(a-\tau)+s^2]\|g_k\|^2+2s\langle g_k,e_k\rangle .
\]
合并并配方得
\[
\begin{aligned}
 P_{k+1}-P_k
 &\le[-2s(a-\tau)+(1+a)s^2]\|g_k\|^2
   +2s(1+a)\langle g_k,e_k\rangle-\frac{1-a^2}{a}\|e_k\|^2\\
 &= -s(a-\tau)\|g_k\|^2
  -\frac{1-a^2}{a}\left\|e_k-\frac{sa}{1-a}g_k\right\|^2 .
\end{aligned}
\]
第二行用到配方后 \(\|g_k\|^2\) 的系数为
\(-2s(a-\tau)+s^2(1+a)/(1-a)\)。
因 \(P_0=\|x_0-x_*\|^2+a\|G(x_0)\|^2\le(1+a)R^2\)，累加即得
\[
 \min_{0\le k<N}\|F(y_k)\|^2
 \le\frac1N\sum_{k=0}^{N-1}\|F(y_k)\|^2
 \le\frac{(1+a)^2L^2R^2}{(a-\tau)^2(1-a)N}.
 \tag{2}
\]

<a id="wm-ogda-correction"></a>

## WM-U2 v1.1　相邻差与上一残差的抵消

另取参数
\[
 u=a-\tau,\quad D=1-a^2,\qquad s=\frac{uD}{D+2ua},\quad
 b=\frac{sa}{D}=\frac{ua}{D+2ua}.
\]
有 \(0<s<u\le a,\ 0<b<1/2,\ bD=sa\)。记 \(d_k=g_k-g_{k-1}\)。
设
\[
 V_k=(1-b)\|z_k-x_*\|^2+b\|d_k\|^2-sa\|g_{k-1}\|^2 .
 \tag{3}
\]
**沿轨道非负，v1.1 订正。** 原 v1 把 \(z_k\) 写成 \(y_{k-1}+(a-s)g_{k-1}\)，遗漏 \(-a d_{k-1}\)。此等式撤回。采用反驳席的当步配方，以下证明不涉及前一步查询的距离。

记 \(w=y_k-x_*,\ g=g_k,\ h=g_{k-1}\)。由 \(z_k-x_*=w+ah\) 及 \(bD=sa\)，(3) 中 \(\|h\|^2\) 的系数为 \((1-b)a^2+b-sa=a^2\)。直接展开得
\[
\begin{aligned}
 V_k={}&\left\|a h+(1-b)w-\frac b a g\right\|^2+
 b(1-b)\|w\|^2+b(1-b/a^2)\|g\|^2+
 \frac{2b(1-b)}a\langle w,g\rangle\\
 \ge{}&\left\|a h+(1-b)w-\frac b a g\right\|^2+
 \frac{bu}a\|g\|^2\ge0 .
\end{aligned}
\]
这里用到 \(\|w\|\ge\|g\|\) 和 \(\langle w,g\rangle\ge-\tau\|g\|^2\)。合并后的系数为
\[
 b\left[2(1-b)\left(1-\frac{\tau}{a}\right)-\frac{bD}{a^2}\right]
 =\frac ba[2(1-b)u-s]=\frac{bu}{a}.
\]
初值 \(h=0\) 给出 \(V_0\le R^2\)。以上只依赖当前查询和合法回答，不要求 (3) 对各自独立的 \(w,g,h\) 半正定。

**递降。** 置
\[
 T_k=s^2\|g_k\|^2+sa(\|g_k\|^2-\|g_{k-1}\|^2)+sa\|d_k\|^2
 =s^2\|g_k\|^2+2sa\langle g_k,d_k\rangle .
\]
重复正势中的距离展开及相邻 Lipschitz 估计得
\[
 \|z_{k+1}-x_*\|^2-\|z_k-x_*\|^2\le-2su\|g_k\|^2+T_k,
 \qquad
 \|d_{k+1}\|^2\le\|s g_k+a d_k\|^2=T_k+a^2\|d_k\|^2 .
\]
分别乘以 \(1-b,b\) 相加，再减 \(sa(\|g_k\|^2-\|g_{k-1}\|^2)\) 得
\[
 V_{k+1}-V_k\le[-2(1-b)su+s^2]\|g_k\|^2+
 [sa-bD]\|d_k\|^2=-su\|g_k\|^2 .
\]
末式使用 \(s=(1-2b)u\)。因此
\[
 \min_{0\le k<N}\|F(y_k)\|^2\le
 \frac1N\sum_{k=0}^{N-1}\|F(y_k)\|^2
 \le \frac{D+2ua}{u^2D}\frac{L^2R^2}{N}.
 \tag{4}
\]
取 \(a=(2+\tau)/3\)，有 \(u=2(1-\tau)/3\)，\(2ua/D=4a/(1+a)<2\)，故 (4) 给出
\(27L^2R^2/[4(1-\tau)^2N]\)。这是 (1) 在此参数下的充分界，未声称常数最优。

**输出与收敛范围。** 两个证明都对全部前缀给出平方可和，从而同一无限运行的 \(F(y_k)\to0\)。对单个固定实例，尾段均值还给最优已查平方残差 \(o(1/N)\)，没有一致的小 \(o\) 声明。若必须最后一次查询达到保证，可将第 \(N\) 次用于重复查询前 \(N-1\) 次中的最优点，\(N\ge2\)，上界中的 \(N\) 改为 \(N-1\)。\(N=1\) 可用 \(L^2R^2\)。原始递推的最后查询没有由均值推出同速率。无需 \(x_*\) 来选最优已查点。


取 \(N\ge1,\ L,R>0,\ \tau=-\rho L\ge0\)。空间为 \(\mathbb R^d\)，初值 \(x^0=0\)，查询 \(F(x^0),\ldots,F(x^{N-1})\)。允许自适应选取任意线性组合系数。若计最佳或最后一个已查点，取 \(d=N\)。若还允许返回查询后张成空间中的任意一点，取 \(d=N+1\)。下文的平方残差均为真值 \(\|F(x)\|^2\)。

<a id="wm-span-hard-chain"></a>

## 对所有 \(\tau\) 的下界

存在全域 \(L\)-Lipschitz 算子，有唯一零点 \(z\)，\(\|z\|=R\)，甚至满足
\[
  \langle F(x),x-z\rangle\ge \|F(x)\|^2/L
  \quad(x\in\mathbb R^d).
\]
对上述对应输出合同，同时对所有线性张成算法和全部允许输出，
\[
  \|F(x)\|^2\ge L^2R^2/(4d).
\]
这给出该问题类的 minimax 下界。常数在下面写出的实例上取等，全类的最优常数尚未确定。

**构造。** 置 \(a=R/\sqrt d,\ c=a/2,\ z=a{\bf1}\)，记
\([v]_{\ell}^u=\min(u,\max(\ell,v))\)。用下标表示坐标，定义
\[
 b_1=c,\qquad b_i=[x_{i-1}]_0^c\ (i>1),
 \qquad F_i(x)=L[x_i-a]_{-b_i}^{b_i}.
\]
每个分量与 \(x_i-a\) 同号或为零，且绝对值至多 \(L|x_i-a|\)，故逐坐标相乘后求和即得上式。若 \(F(x)=0\)，先有 \(x_1=a\)，再由 \(b_i=c>0\) 递推 \(x_i=a\)。该单点条件不推出成对单调性。例如 \(d\ge2,\ 0<x_1<c,\ x_2<0\) 且其余坐标取负时，沿 \((1,1,0,\ldots,0)\) 的小正增量使第二个分量严格下降，其余分量不变。

**全域 Lipschitz 常数。** 在每个满维仿射区域，\(F/L\) 的每行导数至多有一个非零元，值为 \(1\) 或 \(-1\)。第 \(j\) 列出现在第 \(j\) 行要求 \(x_j>a-b_j\ge c\)，出现在第 \(j+1\) 行要求 \(0<x_j<c\)。故每列至多出现一次，矩阵算子范数至多 \(1\)。该连续分段仿射函数在各闭区域上依然服从同一界。把任意线段按有限个闭多面体细分并求和即得全域界，包括沿边界的线段。

**可见坐标与残差。** 记 \(E_j=\operatorname{span}\{e_1,\ldots,e_j\},\ E_0=\{0\}\)。若 \(x\in E_j,\ j<d\)，则 \(F(x)\in E_{j+1}\)。归纳得 \(x^j\in E_j\)，第 \(N\) 次查询后允许的额外输出落在 \(E_N\)。对应的 \(d\) 使所有待评估点都满足 \(x_d=0\)。取首个满足 \(x_i\le c\) 的坐标，则 \(b_i=c,\ F_i=-Lc\)，下界成立。依次取
\(x^{j+1}=x^j-2F(x^j)/L\)，在 \(0\le j<d\) 时前 \(j\) 坐标为 \(a\)，其余为零，只有第 \(j+1\) 个分量为 \(-Lc\)，恰取等。此证对随机系数逐条样本路径成立。

**光滑变体。** 若另要求 \(C^\infty\)，取 \(0<\delta<a/3\)，令 \(c_\delta=(a-\delta)/2,\ s=\delta+c_\delta=a-c_\delta\)。把门宽改为 \(b_1=c_\delta,\ b_i=[x_{i-1}-\delta]_0^{c_\delta}\)。上面的两种列使用条件分别变成 \(x_j>s\) 和 \(\delta<x_j<s\)。将新算子与支承在 \([-\epsilon,\epsilon]^d\) 的光滑乘积概率核卷积，各因子均为偶函数，\(0<\epsilon<\delta\)。平移平均保持 Lipschitz 界。每个分量仍关于自身坐标单调不减且关于 \(a\) 奇对称，故仍有该单点不等式。若前一坐标等于 \(a\)，其门宽在卷积中恒满，分量只在本坐标为 \(a\) 时为零，归纳给出唯一性。若前一坐标为零，卷积中门宽恒零，故零链保留。对首个 \(x_i\le s\)，卷积中恒有 \(b_i\ge c_\delta-\epsilon\) 且本坐标与目标相差至少 \(c_\delta-\epsilon\)。所得下界为 \(L^2(c_\delta-\epsilon)^2\)。令两参数趋零，光滑类的上确界有同样的 \(L^2R^2/(4d)\) 下界，无需假设其取到。

<a id="wm-span-plateau"></a>

## 有限查询预算下的精确平台

令 \(Qe_j=e_{j+1}\ (j<d),\ Qe_d=(-1)^{d+1}e_1,\ z=Re_d\)，并令
\(F(x)=LQ(x-z)\)。这是全域光滑的等比例等距映射，零点唯一。\(Q\) 的特征值是 \((-1)^{d+1}\) 的全部 \(d\) 次根，最近于 \(-1\) 的根与其角距为 \(\pi/d\)。因此
\[
 \lambda_{\min}((Q+Q^\top)/2)=-\cos(\pi/d).
\]
当且仅当 \(\tau\ge\cos(\pi/d)\) 时，此实例满足 WMVI。相同的支集递推给出 \(x_d=0\)，从而
\(\|F(x)\|^2=L^2(\|x\|^2+R^2)\ge L^2R^2\)。
任一问题在初值处都满足 \(\|F(0)\|\le LR\)，重复查询初值可使最后一个已查点也满足此界。因此该参数区间的 minimax 值恰为 \(L^2R^2\)。特别地 \(\tau\ge1\) 时对任意预算均成立。有限预算中 \(\cos(\pi/d)\) 是这个构造的门槛，尚未据此证明更小参数下全类必然离开平台。

## 可复算的全域实例

仓库根目录运行

```sh
python3 research/code/weak_minty_acceleration/lower_pep/verify_global_chains.py
```

[脚本](../../code/weak_minty_acceleration/lower_pep/verify_global_chains.py)及[输出](../../code/weak_minty_acceleration/lower_pep/global_chains.txt)使用 Python 3.12.16，前缀取七值网格，末坐标固定零。用整数及有理数精确检查两种残差、第一种算子的单点不等式与取等轨道，另以浮点显示余弦至小数点后九位。无随机性、SDP 求解器或 PSD 容差。下表给出除以 \(L^2R^2\) 后的实例最小平方残差。

| 查询数 | 截断链，已查 | 截断链，额外输出 | 等距链，在相应平台内 |
| ---: | ---: | ---: | ---: |
| 2 | 1/8 | 1/12 | 1 |
| 3 | 1/12 | 1/16 | 1 |
| 4 | 1/16 | 1/20 | 1 |
| 5 | 1/20 | 1/24 | 1 |

有限网格用于回归检查。全域公式和支集归纳给出了对全部算法的下界，不使用有限图插值假设。四行数据本身不能判定渐近阶。


## 已核范围与一手先例

[反驳席](../../runs/RUN-20261226-weak-minty-acceleration/reports/adversary.md)和[隐式席](../../runs/RUN-20261226-weak-minty-acceleration/reports/translator.md)独立重构了上界两种势，含负项的势使用当前约束下的配方证明非负；早期漏掉历史差项的推导已被明确撤回。下界由[构造席](../../runs/RUN-20261226-weak-minty-acceleration/reports/constructor.md#wm-cross-review)独立核对全域 Lipschitz、光滑化、支集和移位谱。

[Böhm，arXiv:2201.12247v3](https://arxiv.org/pdf/2201.12247)，Assumption 1、Theorem A.1 (11)，使用本文负参数的两倍正数约定。其 OGDA+ 递推正是本页公共递推消去辅助变量后的形式；正势参数范围可从该定理映出，初始化不同。因此不将 OGDA+ 或正势基本速率列为新算法。含负项的抵消式给出本页自足的 \((1-\tau)^{-2}\) 充分系数，不主张它是最优常数或未有先例。

[ICLR 2025，Pethick–Mavrothalassitis–Cevher](https://proceedings.iclr.cc/paper_files/paper/2025/file/7f44f98e5e70dea605d0c5baca231c58-Paper-Conference.pdf)，Theorem 6.1、Corollary 6.3 已给全 \(\tau<1\) 的 \(O(1/\epsilon)\) 真正算子调用数，其中 \(\epsilon\) 为平方残差容差。其 \(A=0\) 特例属于本页问题。上界阶和这一区间不是本轮首次发现。

**先例核验更新。** [精确对比](prior_comparison.md#wm-prior-comparison)已核 LongTails 固定核心源码和 LT1–LT4 的 Lean 依赖。普通 Minty/星余强制下界及全参数记忆势已有先例，移位平台由 GMRES 完全停滞构造直接推得。以上数学正文保留；原核验“未取得核心文件、未运行内核”的证据状态已被更新。临界参数的联合阶另由 [C543](joint_regime.md#wm-joint-minimax)闭合为 Θ(L²R²/[1+(1−τ)N])，锐常数仍开放。
