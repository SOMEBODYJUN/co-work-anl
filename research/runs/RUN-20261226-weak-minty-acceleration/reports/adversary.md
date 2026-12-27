# 全域零链与有限预算的平台下界

**v1 · candidate · [问题合同](../SPEC.md)**

取 \(N\ge1,\ L,R>0,\ \tau=-\rho L\ge0\)。空间为 \(\mathbb R^d\)，初值 \(x^0=0\)，查询 \(F(x^0),\ldots,F(x^{N-1})\)。允许自适应选取任意线性组合系数。若计最佳或最后一个已查点，取 \(d=N\)。若还允许返回查询后张成空间中的任意一点，取 \(d=N+1\)。下文的平方残差均为真值 \(\|F(x)\|^2\)。

## 1. 对所有 \(\tau\) 的下界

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

## 2. 有限查询预算下的精确平台

令 \(Qe_j=e_{j+1}\ (j<d),\ Qe_d=(-1)^{d+1}e_1,\ z=Re_d\)，并令
\(F(x)=LQ(x-z)\)。这是全域光滑的等比例等距映射，零点唯一。\(Q\) 的特征值是 \((-1)^{d+1}\) 的全部 \(d\) 次根，最近于 \(-1\) 的根与其角距为 \(\pi/d\)。因此
\[
 \lambda_{\min}((Q+Q^\top)/2)=-\cos(\pi/d).
\]
当且仅当 \(\tau\ge\cos(\pi/d)\) 时，此实例满足 WMVI。相同的支集递推给出 \(x_d=0\)，从而
\(\|F(x)\|^2=L^2(\|x\|^2+R^2)\ge L^2R^2\)。
任一问题在初值处都满足 \(\|F(0)\|\le LR\)，重复查询初值可使最后一个已查点也满足此界。因此该参数区间的 minimax 值恰为 \(L^2R^2\)。特别地 \(\tau\ge1\) 时对任意预算均成立。有限预算中 \(\cos(\pi/d)\) 是这个构造的门槛，尚未据此证明更小参数下全类必然离开平台。

## 3. 可复算的全域实例

仓库根目录运行

```sh
python3 research/code/weak_minty_acceleration/lower_pep/verify_global_chains.py
```

[脚本](../../../code/weak_minty_acceleration/lower_pep/verify_global_chains.py)及[输出](../../../code/weak_minty_acceleration/lower_pep/global_chains.txt)使用 Python 3.12.16，前缀取七值网格，末坐标固定零。用整数及有理数精确检查两种残差、第一种算子的单点不等式与取等轨道，另以浮点显示余弦至小数点后九位。无随机性、SDP 求解器或 PSD 容差。下表给出除以 \(L^2R^2\) 后的实例最小平方残差。

| 查询数 | 截断链，已查 | 截断链，额外输出 | 等距链，在相应平台内 |
| ---: | ---: | ---: | ---: |
| 2 | 1/8 | 1/12 | 1 |
| 3 | 1/12 | 1/16 | 1 |
| 4 | 1/16 | 1/20 | 1 |
| 5 | 1/20 | 1/24 | 1 |

有限网格用于回归检查。全域公式和支集归纳给出了对全部算法的下界，不使用有限图插值假设。四行数据本身不能判定渐近阶。

**独立复核义务。** 重构列导数互斥、支持递推和有符号移位谱。核对已公开的 Minty 下界与本构造的假设差异，再判断增量。当前未主张首创、任意点随机算法的界或 \(0\le\tau<1\) 的全类最优常数。

<a id="ogda-check"></a>

## 4. 独立复核显式上界

重构 [WM-U1](constructor.md#wm-ogda-positive) 与 [WM-U2 v1.1](constructor.md#wm-ogda-correction)，采用其中的 \(a,\tau,u=a-\tau,D=1-a^2\)。原 WM-U2 v1 的等式 \(z_k=y_{k-1}+(a-s)g_{k-1}\) 缺少 \(-a(g_{k-1}-g_{k-2})\)。例如一维 \(G(y)=y,\ x_*=0,\ y_0=1,\ \tau=0,\ a=2/3\) 给出 \(s=10/39\)，实际 \(z_1=29/39\)，该式却给 \(55/39\)。v1.1 已撤回此式。

以 \(w=y_k-x_*,\ g=g_k,\ h=g_{k-1},\ r=g_{k+1},\ e=a(g-h)\) 表示当步变量。三项松弛量为
\[
 M=\langle w,g\rangle+\tau\|g\|^2,\qquad H=\|w\|^2-\|g\|^2,\qquad
 T(t)=\|tg+e\|^2-\|r-g\|^2 .
\]
对使用步长 \(t\) 的轨道，三者分别由 WMVI、零点处 Lipschitz 估计和相邻查询的 Lipschitz 估计非负。记 \(P_+=P_{k+1},V_+=V_{k+1}\)。两种递推各用各自步长，下列恒等式逐项成立。

1. WM-U1 取 \(t=u(1-a)/(1+a)\)，有
   \[
   P_k-P_+=tu\|g\|^2+\frac{D}{a}\|e-ta g/(1-a)\|^2+2tM+aT(t).
   \]
2. WM-U2 取 \(s=uD/(D+2ua),\ b=ua/(D+2ua)\)，有
   \[
   V_k-V_+=su\|g\|^2+2(1-b)sM+bT(s).
   \]
   其非负性有如下两个等价配方，后一式保留对 \(h\) 配方时的系数 \(A=(1-b)/b=1+D/(ua)\)。
   \[
   \begin{aligned}
   V_k&=\|ah+(1-b)w-bg/a\|^2+\frac{bu}{a}\|g\|^2+
        b(1-b)H+\frac{2b(1-b)}aM,\\
   (A+1)a^2 V_k/b
       &=\|(A+1)a^2h+Aaw-g\|^2+(2au+D)\|g\|^2+
          Aa^2 H+2AaM .
   \end{aligned}
   \]

两式右端各项均非负，因而 \(V_k\) 中上一残差的负系数不妨碍求和。初值分别满足 \(P_0\le(1+a)R^2,\ V_0\le R^2\)，累加并乘回 \(L^2\) 即还原式 (2)、(4)。\(a=(2+\tau)/3\) 时 \(2ua/D=4a/(1+a)<2\)，故式 (4) 的系数至多 \(27/[4(1-\tau)^2]\)。第 \(N\) 次查询后只需取已查点中最优者。证明中的 \(r=g_N\) 是数学上存在的函数值，无需求值。末次查询若改为复查此前最优点则以 \(N-1\) 计，平均界不自动支持原递推的末点速率。

运行 [符号验算](../../../code/weak_minty_acceleration/lower_pep/verify_ogda_identities.py) 的命令如下。

```sh
python3 research/code/weak_minty_acceleration/lower_pep/verify_ogda_identities.py
```

Python 3.12.16 与 SymPy 1.14.0 对四条齐次二次式逐坐标约分的余项均为精确零，同时复现旧式反例。非负性在对坐标求和后使用，未把 WMVI 假设加强为逐坐标符号条件。

## 5. 外部先例的核验上限

LongTails 的 [2026 年 11 月 Lean 定理入口](https://github.com/k3nfalt/longtails/blob/98684e93f90740c6e22f46041ffb3d08aebe18d1/LongTails/Theorems/EuclideanWeakMintyLowerBound.lean) 把预算定义为
\(\lfloor\min\{(LR/(28\epsilon))^2,(d/257)^{1/3}\}\rfloor_+-1\)，再调用 MintyChainLowerBound.exists_failure。[当前 setup](https://github.com/k3nfalt/longtails/blob/main/LongTails/Setups/EuclideanWeakMinty.lean) 与[结果页](https://k3nfalt.github.io/longtails/results/EuclideanWeakMintyLowerBound/) 给出的公开范围为 \(d\ge257,\ 28\epsilon\le LR,\ 0\le\tau\le1/20\)，任意点精确查询，目标为期望残差范数不超过 \(\epsilon\)。其 \(\rho\) 与本报告相反。若该下界成立，取 \(\tau=0\) 即足以覆盖本问题全部更宽类的阶下界，用 Jensen 不等式可从期望范数下界推出期望平方范数下界。未能读取核心证明文件或核验公理依赖，故此处只保留已公开声明，不把它作为上文推理的前提。

<a id="resolvent-check"></a>

## 6. 独立复核精确预解

核对[迁移席 v1](translator.md) 的 I–IV。沿用该文 \(t=-\rho,\ \tau=Lt,\ c=\pi/(2L)\)。结论以欧氏有限维、单值全域 \(F\) 和各自覆盖条件为限。

**全支系数与覆盖。** 令 \(u=y-x^\star,\ h=u+\lambda f,\ f=F(y)\)。当 \(\tau<1\) 时，
\[
 \|h\|^2\ge\|u\|^2-t^2\|f\|^2+(\lambda-t)^2\|f\|^2
 \ge(1-\tau^2)\|u\|^2+(\lambda-t)^2\|f\|^2 .
\]
最后式还可用 \(\|u\|\ge\|f\|/L\) 还原表中第一行。对 \(s\in[0,\lambda]\) 同一球面无边界零点，Brouwer 度为 1。其余三行分别核过压缩映射、退化的 \(F=-u/\lambda\) 和
\(\|u\|\le\|h\|+\lambda\|f\|\le(2\lambda-t)\|h\|/(\lambda-t)\)。最后一步要求 \(\lambda>t\)。导数的同一下界使零点局部度非零，结合唯一原像及边界估计可延至给定输入。缺少零点可微性时 \(F(x)=L|x|\) 的漏值例成立。平面旋转、负标量算子以及平滑帐篷函数的锐性与多支例均符合各自行的参数。II 的距离系数 \(s[2(\lambda-t)-s]\) 由 \(\langle h,f\rangle\ge(\lambda-t)\|f\|^2\) 直接得到，旋转取等。精确大步长的单次界以能返回预解点为前提。

**混合下界。** 角度映射连同末坐标为单位向量。首角导数与后面各导数正交，后者的 Gram 矩阵为降维 Gram 矩阵乘 \(\sin^2 q_1\)。归纳得到算子范数至多 1，删末坐标不会增大。任一角为零时末坐标精确为零，残差范数即 \(\delta\)。预解方程每个标量左端的两点增量至少为自变量增量，且与恒等映射只差至多 \(\lambda\delta\)，故全域唯一解可按前缀递推。适应性选择的 \(a_i=\lambda_i\delta\) 只进入该位置及其后的权重。半径使用 \(\sum_i\lambda_i\le\sqrt{NB}\)，故最终构造不超预算。固定步长取 \(B=N\Lambda^2\) 得已查点下界 \(R^2/[N(\Lambda+c)^2]\)。当 \(\tau<1\) 且 \(BL^2/N\to\infty\) 时，单次 \(\lambda=\sqrt B\) 的上界与混合下界在乘 \(B/R^2\) 后均趋于 1。IV 的显式收缩计算还原了其余预算区间的阶。对 IV.3 可直接在困难族用 \(t=0\) 的 \(D_0(\lambda)=\sqrt{L^{-2}+\lambda^2}\)，从而避免一般类可能无覆盖的参数。

**确定性重放与维数。** 按原定理，\(d\ge2m\) 时第 \(i\) 列至多有 \(2i-1\) 个正交约束，额外输出情形末列至多有 \(2N+1\) 个。已查输入与本列正交使 \(z_i\le\lambda_i\delta\)，后续权重全零，故本次返回
\[
 y_i=p_i+\lambda_i\delta\sum_{j\le i}w_jU_j,\qquad
 f_i=-\delta\sum_{j\le i}w_jU_j
\]
与未来列无关。故所选列和阈值落定后同一个函数重放全部回答。在线性张成模型，\(d=m\) 取标准基即可。这里不作任意点随机算法断言。选轴符号令输入投影非正或可减少正交约束，未计入此次复核范围。
