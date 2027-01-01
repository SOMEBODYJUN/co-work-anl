# 微分几何原稿保真转写 · 物理第 5–6 页 · Boss-DG-A

本文件接续 `source-transcript.md` 的第 1–4 页。保留黑、蓝笔的并列草算；疑字见同段 Q 号，原图在 `evidence/p0005-*` 与 `p0006-*`。

## 第 5 页左栏

标题“微分方程与恒量”〔DG-P005-Q01：末两字待高倍核〕。$f(u,u',\ldots,u'')$，st. $df/dx$ 满足某条件 $=C$；$u(x)$，得出 $f$ 不依赖于 $x$；“以动能量，动量，找一个 $f$（守恒量）”。eg：横向箭头 $x(t)$，$m\,d^2x/dt^2=F$，$F=-dV/dt$〔原稿分母 $t$，不是 $x$〕；$m\,d^2x/dt^2+dV/dt=0$；$m\,dV/dt+u\,dV/dx$〔孤立一行，未见等号〕；$d(\tfrac12mu^2)/dt+dV/dt=0$；$E=\tfrac12mu^2+V$，旁注“守恒？”；$V$：“势能”。

“存在弧长有限，曲率无上界的（反例）”，$\kappa=1/s$、$(0,1)$。左下画向中心盘旋的平面螺线。再写“标架层面式”，Frenet $+$ 差动层面〔DG-P005-Q02：图题末字待核〕；曲线上一点引出三箭头，最右有图注。

## 第 5 页右栏

蓝字承第 4 页：$\widetilde s=s_2\circ\lambda(t)$，$\widetilde s=s$；$\widetilde\kappa_1(s)=\kappa_1\circ t_1(s)$，$\widetilde\tau_1(s)=\tau_1(t_1(s))$，$\therefore\widetilde\kappa_1(s)=\widetilde\kappa_2(s)$。

$\gamma_1:I\to\mathbb R^n$、$\gamma_2:J\to\mathbb R^n$，求 $\gamma_2(\phi(t))=A\gamma_1(t)+b$，$A\in O(n)$。$v_i(t)=\|\gamma'_i(t)\|$，$s_i(t)=\int_{t_{i,0}}^t v_i(u)du$，局部 $t_i=t_i(s)=s_i^{-1}(s)$；$\chi_i(s)=\gamma_i(t_i(s))$，$\chi_2(s)=A\chi_1(\operatorname{sign}\det(J\phi)\,s+c)+b$〔DG-P005-Q03：括号中笔画不稳〕。求 $\kappa_i(t)$、$\tau_i(t)$，经 $t_i=t_i(s)$ 得 $\widetilde\kappa_i(s)$、$\widetilde\tau_i(s)$；写“取 $s=s^*$ 或 $c$”。

eg：$\gamma_1(t)=(\cos t,\sin t,t^2)$；$g(u)=u+\sin u$；$\gamma_2(u)$ 写成三分量大括号：第一分量 $\frac{\sqrt3}{2}\cos g(u)-\frac{\sqrt2}{4}\sin g(u)+\frac{\sqrt2}{4}g(u)^2+2$，第二分量 $\frac12\cos g(u)+\frac{\sqrt6}{4}\sin g(u)-\frac{\sqrt6}{4}g(u)^2-1$，第三分量 $\frac{\sqrt2}{2}\sin g(u)+\frac{\sqrt2}{2}g(u)^2+3$〔DG-P005-Q04：700 dpi 首项确认为 $\sqrt3/2$〕。蓝字 $v_1(t)=\|\gamma'_1(t)\|=\sqrt{1+4t^2}$，$\gamma'_1(t)=(-\sin t,\cos t,2t)$，$\gamma''_1(t)=(-\cos t,-\sin t,2)$。

## 第 6 页左栏

“平面曲线”，$\kappa_r(t)=\frac{x'y''-x''y'}{(x'^2+y'^2)^{3/2}}$〔有向式左端无绝对值〕；极坐标 $\kappa(\theta)=\frac{r^2+2(r')^2-rr''}{(r^2+(r')^2)^{3/2}}$。$a'(s)=\theta'(s)\beta_r(s)$（括号字形 DG-P006-Q01）；$a(\theta)=(\cos\theta,\sin\theta)$，$\gamma'(\theta)=\sin\theta(s)$〔左端有改笔〕；“积分得曲线即可”，$d\theta/ds=\kappa_r(s)$。左栏中下大片留白。

## 第 6 页右栏

上接第 5 页：$\gamma'''_1(t)=(\sin t,-\cos t,0)$；$\|\gamma'_1\times\gamma''_1\|^2=4t^2+5$；$\kappa_1(t)=\frac{\sqrt{4t^2+5}}{(1+4t^2)^{3/2}}$；$\tau_1(t)=\frac{\langle\gamma'_1\times\gamma''_1,\gamma'''_1\rangle}{\|\gamma'_1\times\gamma''_1\|^2}=\frac{2t}{4t^2+5}$〔DG-P006-Q02：分子按图录〕。

对 $\gamma_2(u)$：$g'(u)=1+\cos u$，$v_2=g'(u)\sqrt{1+4g(u)^2}$；$\kappa_2(u)=\frac{\sqrt{4g(u)^2+5}}{(1+4g(u)^2)^{3/2}}$，$\tau_2(u)=\frac{2g(u)}{4g(u)^2+5}$。$\exists\phi$，$\gamma_2(\phi(t))=A\gamma_1(t)+b$，$\tau_2(\phi(t))=\det(A)\tau_1(t)$。代入 $\phi(t)=u$，由 $\tau_2(\phi(t))=\tau_1(t)$，写 $g(\phi(t))=t$，旁有红叉；$\phi'(t)=1/(1+\cos\phi(t))$，$g(\phi(0))=0\Rightarrow\phi(0)=0$。

$\gamma'_1(0)=(0,1,0)$，$T_1(0)=(0,1,0)$，$\gamma''_1(0)=(-1,0,2)$，$B_1(0)=\frac1{\sqrt5}(2,0,1)$；$\gamma'_1(0)\times\gamma''_1(0)=(2,0,1)$，$N_1=\frac1{\sqrt5}(-1,0,2)$。$\gamma'_2(0)=(-\sqrt6/2,\sqrt6/2,\sqrt2)$；同样有 $T_2(0)=(-\sqrt2/4,\sqrt6/4,\sqrt2/2)$〔DG-P006-Q03：与前一行归一关系疑似不一致〕，$B_2(0)=\frac1{6\sqrt5}(2\sqrt2+8\sqrt3,6-4\sqrt6,4\sqrt2)$〔系数 Q03〕，$N_2(0)=B_2(0)\times T_2(0)$，$E_1=(T_1,N_1,B_1)$，$E_2=(T_2,N_2,B_2)$。页末止于两个标架元组。
