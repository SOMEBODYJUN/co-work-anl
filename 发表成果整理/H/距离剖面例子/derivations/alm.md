## 例三　非凸等式问题的近端增广拉格朗日法

考虑两原变量、一个乘子的模型
\[
 \min_{u,n\in\mathbb R} f(u,n)=-un+\tfrac34n^2
 \quad\text{满足}\quad n=0.
\]
目标的 Hessian 行列式为 \(-1\)，可行线上目标恒为零。交叉项使最优乘子随原变量变化。按 \(x=(u,n,p)\) 排列原始和对偶变量，取
\[
 F(x)=(-n,\ p-u+\tfrac32n,\ -n),\quad
 S=F^{-1}(0)=\{(t,0,t):t\in\mathbb R\},\quad
 M=\operatorname{diag}(2,1,1)\succ0.
\]
这里 \(F=(\nabla_{u,n}(f+pn),-n)\)。取 \(z=(1,1,0)\) 得 \(\langle F(z)-F(0),z\rangle=-1/2\)，故 \(F\) 非单调。

**实际子问题。** 固定罚参数和近端尺度均为 \(1\)，先算
\[
 (U,N)=\arg\min_{a,b}\left\{
 f(a,b)+pb+\tfrac12 b^2+(a-u)^2+\tfrac12(b-n)^2\right\},
 \qquad P=p+N.
\]
子问题 Hessian 为 \(\left(\begin{smallmatrix}2&-1\\-1&7/2\end{smallmatrix}\right)\)，顺序主子式为 \(2,6\)，故每个输入都有唯一全局极小点。记 \(w=p-u\)。两条一阶方程
\(2(U-u)=N\)、\(-U+p+7N/2-n=0\) 给出
\[
 N=(n-w)/3,\qquad U=u+N/2,\qquad P=p+N.
\]
因此 \(y=(U,N,P)\) 是 \(M(x-y)=F(y)\) 的唯一解。以下对原始和对偶变量同时作松弛 \(x^+=x+\alpha(y-x)\)。令 \(\ell=2u-p\)，则
\[
 \ell^+=\ell,\quad
 d(x)^2:=d_{S,M}(x)^2=n^2+\tfrac23w^2,\quad
 \binom{n^+}{w^+}=B_\alpha\binom nw,\qquad
 B_\alpha=\begin{pmatrix}1-2\alpha/3&-\alpha/3\\
 \alpha/6&1-\alpha/6\end{pmatrix}.
\]
距离公式由最近点 \((t,0,t)\) 的 \(t=(2u+p)/3\) 得到。

**正曲率与负斜率。** 取有内部的不变域
\[
 C=S\cup\{x:n\ne0,\ -1\le w/n\le-1/2\}.
\]
对 \(x\in C\setminus S\)，有 \(N\ne0\)。令
\[
 \beta=\frac{n-N}{N}=\frac{2n+w}{n-w}\in[1/2,1],
 \quad v=x-y=M^{-1}F(y)=N(-1/2,\beta,-1),
 \quad V=\tfrac32+\beta^2.
\]
从 \(P-U=(\beta-3/2)N\) 和 \(\|v\|_M^2=VN^2\) 得整条射线的剖面
\[
 H^M(\tau)=
 \frac{(1+\beta\tau)^2+\frac23(\beta-\frac32-\frac12\tau)^2}{V}-\tau^2.
\]
故
\[
 \kappa=-\tfrac12(H^M)''=\frac4{3V}\ge\frac8{15},
 \qquad m=(H^M)'(1)=\frac{4\beta-5}{3V}\in[-4/7,-2/15].
\]
剖面是二次式，松弛恒等式精确给出
\[
 d(x^+)^2=d(x)^2-\alpha\,[2+m-\alpha(1-\kappa)]VN^2.
\]
取 \(\alpha=3\)，仅凭上述两项统一界，方括号已至少为 \(2-4/7-3(1-8/15)=1/35>0\)。若同斜率估计丢掉曲率，方括号变为 \(m-1<0\)。保留同一步的两个精确读数，还得到
\[
 2+m-4(1-\kappa)=\frac{2(1-\beta)(1+3\beta)}{3V}\ge0.
\]
故每个这样的非零步在 \(0<\alpha<4\) 时严格降距。对 \(x\in S\) 则 \(v=0\)，迭代固定，无需定义归一化剖面。

**不变性和锐收缩率。** 固定 \(\alpha=3\)，有
\[
 (n^+,w^+)=(-(n+w),(n+w)/2),\qquad
 d(x^+)^2=\tfrac76(n+w)^2.
\]
任意初值一步后都进入 \(C\)。在 \(C\) 内，\(|n+w|\le|n|/2\) 且 \(d(x)^2\ge7n^2/6\)，故 \(d(x^+)\le d(x)/2\)，当 \(w=-n/2\) 时取等。从任意初值出发，\(k\ge1\) 时 \(d(x^{k+1})=d(x^k)/2\)。由于 \(u=\ell+w,\ p=\ell+2w\)，整列收敛到 \((\ell^0,0,\ell^0)\)。

还有一个无初值限制的两步估计。由 \((n+w)^2\le(5/2)(n^2+2w^2/3)\) 得
\[
 d(x^{k+2})\le\sqrt{35/48}\,d(x^k)\qquad(k\ge0).
\]
在 \(w=3n/2\ne0\) 处取等。首步却可扩距。例如取 \(x=(0,c,c)\)，\(c\ne0\)，则 \(y=(0,0,c)\)，\(v=(0,c,0)\)，\(H^M\) 恒定，\(\kappa=m=0\)，且 \(d(x^+)^2/d(x)^2=14/5\)。因此全空间的两步结论与锥内的单步结论须分开。

**临界值。** 对 \(3\le\alpha\le4\)，
\(B_\alpha=-(\alpha/3-1)I+(\alpha/3)B_3\)。
将 \(C\) 在 \((n,w)\) 平面中的像分成 \(n\ge0\) 与 \(n\le0\) 两个闭凸锥，\(-I\) 和 \(B_3\) 都把每个锥送入另一锥，故 \(C\) 不变。距离对应于此平面上的加权范数，三角不等式给出
\[
 d(x^+)\le(\alpha/3-1+\alpha/6)d(x)=(\alpha/2-1)d(x).
\]
在 \(w=-n/2\ne0\) 上，\(\beta=1\)，\(\kappa=8/15\)，\(m=-2/15\)，法向因子为 \(1-\alpha/2\)。于是上界取等，剖面临界值 \((2+m)/(1-\kappa)=4\) 对应真实二周期。全空间也可独立核算，\(B_\alpha\) 的两个特征值为 \(1-\alpha/2,1-\alpha/3\)，故固定正松弛参数使所有初值收敛到 KKT 点的充要条件为 \(0<\alpha<4\)。这些结论只比较同一度量、同一斜率下保留曲率的效果，不推断松弛参数越大速度越快。
