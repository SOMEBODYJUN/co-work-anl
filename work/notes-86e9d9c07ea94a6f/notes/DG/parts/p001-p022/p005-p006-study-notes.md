# 微分几何复习稿 · 物理第 5–6 页 · Boss-DG-A

本稿接续 `study-notes.md`。对应保真稿为 `p005-p006-source-transcript.md`，原图位置见 `source-locations.md`。

## 1. 弧长重参数与刚体配准

第 4–5 页先把正则曲线 $\gamma_i$ 改写为弧长曲线 $\chi_i(s)=\gamma_i(t_i(s))$，其中 $s_i(t)=\int_{t_{i,0}}^t\|\gamma'_i(u)\|du$，$t_i=s_i^{-1}$。比较曲率与挠率时，要将 $\kappa_i(t)$、$\tau_i(t)$ 同时拉回到同一个弧长参数。原稿允许参数重排 $\phi$、正交矩阵 $A$ 和平移 $b$。

<span style="color:#2458b5">【范围说明】$A\in O(n)$ 包含反射；在三维反射下有向挠率变号。$\operatorname{sign}\det(J\phi)$ 的字形不稳定，且一元重参数方向与空间反射应分别记录。局部反函数要求速度不为零。$g(u)=u+\sin u$ 有 $g'(u)=1+\cos u$，在 $u=(2k+1)\pi$ 处速度会为零，不能在这些点以 $g$ 作光滑局部正则重参数。</span>

## 2. 守恒量草算与螺线反例

原稿举 $m\ddot x=F$、势能 $V$ 与 $E=\tfrac12mu^2+V$，又举有限弧长却无界曲率的平面螺线，标示 $\kappa=1/s$、$s\in(0,1)$。

<span style="color:#2458b5">【订正·机械能】若 $u=\dot x$ 且 $F=-dV/dx$，乘以 $u$ 后 $m u\dot u+(dV/dx)u=0$，即 $d(\tfrac12mu^2+V(x(t)))/dt=0$。保真稿中的 $F=-dV/dt$ 和 $m\ddot x+dV/dt=0$ 混用了势能对位置与对时间求导，不能直接证明能量守恒。</span>

<span style="color:#2458b5">【补充·反例的存在】取弧长区间 $(0,1)$，给定连续 $\kappa(s)=1/s>0$ 与 $\tau(s)=0$；曲线论基本定理逐局部构造平面单位速曲线，整个参数区间长度为 1 而曲率向 $s\downarrow0$ 无界。图上画盘旋线，但不必把那一笔迹当作该 ODE 解的精确参数式。</span>

## 3. 平面曲线及极坐标曲率

第 6 页写平面参数曲线的有向曲率与极坐标曲率。对于 $r(t)=(x(t),y(t))$，

$$\kappa_{\mathrm{signed}}(t)=\frac{x'y''-y'x''}{(x'^2+y'^2)^{3/2}}.$$

极坐标 $r(\theta)$ 的图上公式为 $(r^2+2(r')^2-rr'')/(r^2+(r')^2)^{3/2}$。<span style="color:#2458b5">【条件】该极坐标式是有向曲率，要求分母非零；若学习无向曲率须取绝对值。以切线转角 $\theta(s)$ 表示单位切向时 $T=(\cos\theta,\sin\theta)$，$T'=\theta'(-\sin\theta,\cos\theta)$，故有向曲率 $\theta'=\kappa_{\mathrm{signed}}$；积分转角，再积分切向，便可恢复平面曲线到平移、转动。</span>

## 4. 两曲线例子的可核计算

原稿 $\gamma_1(t)=(\cos t,\sin t,t^2)$，$g(u)=u+\sin u$，另一条 $\gamma_2$ 是旋转、平移与 $g$ 的组合。对第一条，$\gamma'_1=(-\sin t,\cos t,2t)$，$\gamma''_1=(-\cos t,-\sin t,2)$，$\gamma'''_1=(\sin t,-\cos t,0)$；$\|\gamma'_1\|^2=1+4t^2$，$\|\gamma'_1\times\gamma''_1\|^2=4t^2+5$，叉积与三阶导数点积为 $2t$，所以

$$\kappa_1(t)=\frac{\sqrt{4t^2+5}}{(1+4t^2)^{3/2}},\qquad \tau_1(t)=\frac{2t}{4t^2+5}.$$

<span style="color:#2458b5">【核验】用符号运算分别展开三重积及叉积平方，得到 $2t$、$4t^2+5$；与第 6 页蓝笔相合，因此 DG-P006-Q02 定稿。$\gamma_1$ 在 $0$ 处 $T_1=(0,1,0)$、$B_1=(2,0,1)/\sqrt5$、$N_1=(-1,0,2)/\sqrt5$，三者正交且 $T_1\times N_1=B_1$。</span>

原稿对 $\gamma_2$ 写 $\kappa_2(u)=\kappa_1(g(u))$、$\tau_2(u)=\tau_1(g(u))$，并尝试解 $g(\phi(t))=t$，在某行旁画红叉。后续 $T_2,B_2$ 的分量与上一行导数存在不一致，先保留原稿，待高倍核数与第 7 页后续计算；不能直接拿这组不稳定分量定旋转矩阵。
