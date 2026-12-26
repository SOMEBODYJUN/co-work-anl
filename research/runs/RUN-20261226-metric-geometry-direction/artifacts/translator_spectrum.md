# 双步长的谱条件和四维共振

**TP4-v1，candidate。** 这是 [A1](../reports/adversary.md) 的下一轮待审扩展，未进入本轮已核结论。用实向量空间 \(\mathbb C^2\simeq\mathbb R^4\) 时内积取标准 Hermitian 内积的实部。

## 谱条件

保留 A1 的连续性、零点、强 Minty 下界 \(\langle x,F(x)\rangle\ge m\|x\|^2\)、全输入和共同光滑坐标与目标。仅将 \(DF(0)=cI\) 改为 \(D=DF(0)\) 存在。此时 \(D+D^\top\succeq2m I\)，故每个复特征值 \(\rho\) 的实部至少 \(m\)。

对固定步长 \(\mu>0\)，存在仅依赖 \(\mu,D\) 的有限例外集，使任意另一个正步长 \(\lambda\ne\mu\) 落在例外集外时，A1 的仿射刚性和常内积等价结论仍成立。构造这个集合时，对每组允许重复的 \(k\ge2\) 个复特征值定义
\[
 P_k(t)=\prod_{j=1}^k(1+t\rho_j),\qquad Q_k(t)=\frac{P_k(t)-1}{t}.
\]
取全部正实根 \(Q_k(\lambda)=Q_k(\mu)\)，去掉 \(\lambda=\mu\)。例外集只给必要共振候选，不保证每根均有非仿射实现。

**推导。** 对任何共轭坐标 \(h\) 减去零点仿射部分。若余项有首个非零齐次项 \(H_k\)，则 A1 的双步恒等式给出
\[
 \frac{H_k((I+\mu D)x)-H_k(x)}{\mu}
 =
 \frac{H_k((I+\lambda D)x)-H_k(x)}{\lambda}.
\]
在复数域三角化 \(D\)，对总次数 \(k\) 的单项式按字典序排基，预复合 \(I+tD\) 的矩阵同向三角，对角元恰为 \(P_k(t)\)。所以必须有上述共振。若无共振，所有高阶项均灭，A1 控制平坦余项的球内严格压缩原样成立。若全部特征值为实数，它们全为正，\(Q_k\) 的正次幂系数全正，故没有例外。

为证例外有限，令 \(M=\|D\|\)，取 \(0<\eta<\mu\) 且 \(\eta M<\mu m\)。在 \(0<t<\eta\) 上，
\[
 |Q_k(t)|\le k M(1+\eta M)^{k-1},\qquad
 |Q_k(\mu)|\ge ((1+\mu m)^k-1)/\mu.
\]
前式来自积分 \(P_k'\)，故充分大 \(k\) 时两者不能相等。在 \(t\ge\eta\) 上，
\[
 \begin{aligned}
 t(\log |Q_k(t)|)' &=
 \operatorname{Re}\Big[\sum_j \frac{t\rho_j}{1+t\rho_j}
                 \Big(1+\frac{1}{P_k(t)-1}\Big)\Big]-1\\
 &\ge \frac{k\eta m}{1+\eta m}-\frac{k}{(1+\eta m)^k-1}-1.
 \end{aligned}
\]
这里 \(\operatorname{Re}(t\rho/(1+t\rho))\ge tm/(1+tm)\)，模至多 1。下界对充分大 \(k\) 为正。故只剩有限多个 \(k\)，每阶有限组特征值，且各 \(Q_k\) 为次数 \(k-1\) 的非常数多项式。特别地，任意无限步长集若共享同一见证，坐标必仿射。

## 有实际单调化差异的共振候选

取 \(\lambda=1,\ \mu=1/1000\)，令
\[
 D_*(z)=((1+\mu z)^{15}-1)/\mu,\qquad
 P(z)=(1+z)^{15}-1-D_*(z).
\]
设 \(z_0=(418274+56910965\,i)/10^8\)，\(r=10^{-6}\)。下方精确有理数检查给
\[
 |P(z_0)|<10^{-6},\quad |P'(z_0)|>100,\quad
 \operatorname{Re}D_*(z_0)>0.028,\quad
 |1+z_0|+r<1.2,\quad |1+\mu z_0|+\mu r<1.001.
\]
圆盘内由二项式微分可得 \(|P''|<2400,\ |D_*'|<16\)。边界上
\[
 |P(z)-P'(z_0)(z-z_0)|<10^{-6}+1200r^2<100r .
\]
故由 Rouché 定理盘内恰有一根 \(\rho\)。等价地，\(z\mapsto z-P(z)/P'(z_0)\) 把闭盘送入自身，导数模至多 \(2400r/100<1\)，直接给同一结论。特别 \(\operatorname{Re}\rho>0.004\)，\(d=D_*(\rho)\) 满足 \(\operatorname{Re}d>0.027\)。

设 \(\epsilon=10^{-3}, \psi(u)=1-\cos(\operatorname{Re}u)\)，定义
\[
 \begin{aligned}
 h(z,w)&=(z,w+z^{15}),\\
 G(z,u)&=(\rho z,d u+\epsilon\psi(u)),\\
 F(z,w)&=(\rho z,d w+\epsilon\psi(w+z^{15})).
 \end{aligned}
\]
\(h\) 是全局光滑实微分同胚，未要求全局 Lipschitz。\(\psi\) 为 1-Lipschitz，故 \(G\) 强单调且连续全域。与其全图单调相关的点通过沿每个正负方向取极限即被图吸收，故极大。由于
\(|\psi(w+z^{15})|\le |w|+\min(2,|z|^{15})\le|w|+2|z|\)，
原场锚定内积至少为
\[
 (0.004-\epsilon)|z|^2+(0.027-2\epsilon)|w|^2 .
\]
原点导数为复对角 \(\operatorname{diag}(\rho,d)\) 对应的实矩阵，强正定对称部。对 \(t=\mu,1\)，\((1+t\rho)^{15}=1+td\)，逐分量展开得
\[
 h\circ(I+tF)=(I+tG)\circ h .
\]
故两步长的原完整预解均处处唯一，满足同一非仿射坐标和同一极大单调目标的精确共轭。

不存在常正定内积 \(M\) 使 \(F\) 单调。否则 \(MDF+DF^\top M\succeq0\)。在实点 \(z=R,\ w=\pi/2-R^{15}\) 令 \(R\to\infty\)，将导数除以 \(15\epsilon R^{14}\) 后得到 \(N(\xi,\eta)=(0,\operatorname{Re}\xi)\)。于是 \(\langle v,Nv\rangle_M\ge0\) 对所有 \(v\) 成立。取 \(Nu\ne0\)，代入 \(v=u-s Nu\)，由 \(N^2=0\) 得左端为 \(\langle u,Nu\rangle_M-s\|Nu\|_M^2\)，大 \(s\) 时矛盾。该例排除直接把标量线性化改为任意强正定对称部的双步版本，未排除额外全局 Lipschitz 假设。其有限性证明及例子均需下一位独立重建。

### 圆盘端点的可复核整数运算

在仓库根运行以下 Python 3 标准库片段。以有理数对表示复数，模比较全部平方，无浮点误差。此检查只给圆盘不等式，其他结论依上文推导。

```python
from fractions import Fraction as Q

def add(z, w):
    return z[0] + w[0], z[1] + w[1]

def scale(a, z):
    return a * z[0], a * z[1]

def power(z, n):
    x, y = 1, 0
    for _ in range(n):
        x, y = x * z[0] - y * z[1], x * z[1] + y * z[0]
    return x, y

def sq(z):
    return z[0]**2 + z[1]**2

s, r = Q(1, 1000), Q(1, 10**6)
z = Q(418274, 10**8), Q(56910965, 10**8)
a, b = add((1, 0), z), add((1, 0), scale(s, z))
d = scale(1/s, add(power(b, 15), (-1, 0)))
p = add(add(power(a, 15), (-1, 0)), scale(-1, d))
dp = scale(15, add(power(a, 14), scale(-1, power(b, 14))))
assert sq(p) < r**2 and sq(dp) > 100**2 and d[0] > Q(28, 1000)
assert sq(a) < (Q(6, 5)-r)**2 and sq(b) < (1+s-s*r)**2
assert 210 * (Q(6, 5)**13 + s*(1+s)**13) < 2400
assert 15*(1+s)**14 < 16 and r + 1200*r**2 < 100*r
print("rational disk inequalities verified")
```
