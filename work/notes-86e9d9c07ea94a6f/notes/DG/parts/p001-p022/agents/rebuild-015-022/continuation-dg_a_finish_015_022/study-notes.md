# DG 第 15–22 页复习稿（接续独立复核）

## 1. Möbius 变换与圆盘自同构（15–16 页）

分式线性变换写成
\[
f(z)=\frac{az+b}{cz+d},\qquad ad-bc\ne0.
\]
矩阵乘非零标量给同一个 Riemann 球面变换，因此
\[
PGL(2,\mathbb C)=GL(2,\mathbb C)/\mathbb C^*.
\]
三个互异点可被归一化到 `0,1,∞`。若只要求 `p\mapsto0,q\mapsto∞`，可用 `\psi(z)=(z-p)/(z-q)`，还留有尺度自由度。

单位圆盘的标准自同构由
\[
\phi_a(z)=\frac{z-a}{1-\bar a z},\qquad a\in D,
\]
给出，并满足 `\phi_a(a)=0`、`\phi_a^{-1}=\phi_{-a}`。若 `f:D\to D`，则对任意 `a,z∈D`
\[
\left|\frac{f(z)-f(a)}{1-\overline{f(a)}f(z)}\right|
\leq
\left|\frac{z-a}{1-\bar a z}\right|.
\]
令 `g=\phi_{f(a)}\circ f\circ\phi_a^{-1}` 后有 `g(0)=0`，Schwarz 引理给 `|g(w)|≤|w|`。非零点取等号时，`g(w)=e^{i\theta}w`。

页 16 的不动点例把 `1,-1` 送到 `0,∞`：
\[
\psi(z)=\frac{z-1}{z+1},\qquad \psi T\psi^{-1}(w)=\lambda w.
\]
原稿给出的特例迭代是 `S^n(w)=(1/2)^n w`。不要从残行外推一般 `\lambda`。

**分类提示。** 原稿以 `t=\operatorname{tr}A` 的实性和大小作课堂分类，页面同时写了椭圆、抛物、伸缩等旁注。严格的 `PSL(2,\mathbb C)` 分类通常需结合特征值或 `\operatorname{tr}^2`，不能只以复迹模值作普遍断言。此处保留原笔记，避免将复习解释冒充原文。

## 2. 可展与直纹曲面（17 页）

圆柱
\[
r(\theta,z)=(R\cos\theta,R\sin\theta,z)
\]
的第一基本形式是
\[
I=R^2d\theta^2+dz^2.
\]
在局部坐标 `x=R\theta,y=z` 下与平面 `dx^2+dy^2` 相同，因此圆柱局部可展开到平面。绕一周的全局接缝不由局部等距式消除。

直纹曲面
\[
r(u,v)=a(u)+v l(u)
\]
满足
\[
r_v=l,\qquad r_u=a'+v l'.
\]
母线方向固定 `u` 时，若切平面沿母线不变，则法向 `r_u\times r_v` 随 `v` 只改变倍数。计算得
\[
(a'(u)\times l'(u))\times l(u)=0
\quad\Longleftrightarrow\quad
(a'(u),l(u),l'(u))=0.
\]
圆柱、锥面与曲线切线曲面是课堂中出现的例子。切线曲面 `r=a(u)+v a'(u)` 在原曲线处可能不正则，`K=0` 应理解为正则部分的结论。

## 3. 第二基本形式（18 页）

单位速度曲线的切线曲面 `r(s,t)=\gamma(s)+tT(s)` 给
\[
I=(1+t^2\kappa^2)ds^2+2,ds,dt+dt^2.
\]
给定单位法向 `n=(r_u\times r_v)/|r_u\times r_v|`，原稿约定第二基本形式为
\[
II=-dr\cdot dn=Ldu^2+2Mdu,dv+Ndv^2,
\]
其中
\[
L=-r_u\cdot n_u,\qquad M=-r_u\cdot n_v,\qquad N=-r_v\cdot n_v.
\]
由 `r_u\cdot n=r_v\cdot n=0` 和混合偏导可得 `r_u\cdot n_v=r_v\cdot n_u`。平面 `II=0`。球面按本页法向约定满足 `II=-(1/R)I`。

Taylor 式
\[
f(a+h)=f(a)+Df_a(h)+\frac12h^TH_f(a)h+o(|h|^2)
\]
提示第二基本形式是曲面法向二阶偏离的系数，具体系数为 `L=r_{uu}\cdot n,M=r_{uv}\cdot n,N=r_{vv}\cdot n`。

## 4. 法曲率与高斯映射（19–20 页）

对单位速度曲线，取 Frenet 标架 `(\alpha,\beta,\gamma)`：
\[
\alpha'=\kappa\beta,\qquad
\beta'=-\kappa\alpha+\tau\gamma,\qquad
\gamma'=-\tau\beta.
\]
曲面法向为 `n` 时，法曲率是
\[
k_n=\alpha'\cdot n=-\alpha\cdot n'.
\]
任意参数 `t` 给
\[
k_n(t)=\frac{r''(t(s))\cdot n(s)}{|r'(t(s))|^2}.
\]
若空间曲率向量主法向为 `\beta`，两者夹角为 `\theta`，则
\[
k_n=\kappa\cos\theta.
\]
高斯映射 `g:S\to S^2` 把 `p` 送到 `n(p)`。自然识别两个切平面后，`Dg` 是 `T_pS` 上的线性变换。形算子
\[
W=-Dg
\]
是自伴的，且
\[
II(X,Y)=\langle W X,Y\rangle.
\]
任意参数曲线方向的法曲率为
\[
k_n=L\left(\frac{du}{ds}\right)^2+2M\frac{du}{ds}\frac{dv}{ds}+N\left(\frac{dv}{ds}\right)^2.
\]
法截曲线是平面曲线，故其主法向 `\beta=\pm n`，有 `|k_n|=\kappa`。曲率向量分解为
\[
\alpha'=k_n n+k_g e,
\]
其中 `k_g` 是测地曲率。`k_g=0` 时为测地线。

## 5. 主曲率、Euler 公式和曲率线（21–22 页）

由于 `W` 自伴，可取正交主方向 `e_1,e_2` 及特征值 `k_1,k_2`。单位方向
\[
e=\cos\theta e_1+\sin\theta e_2
\]
上的法曲率满足 Euler 公式
\[
k_n(\theta)=k_1\cos^2\theta+k_2\sin^2\theta.
\]
主方向是法曲率的极值方向。曲率线的切向为主方向。原稿引用 Rodrigues 条件 `dn(t)/dt\parallel dr(t)/dt`，并举旋转面的经线、纬线。

主曲率给
\[
H=\frac{k_1+k_2}{2},\qquad K=k_1k_2=\det W,
\]
并满足
\[
\lambda^2-2H\lambda+K=0.
\]
球面按原法向约定有 `k_1=k_2=-1/R`，所以 `K=1/R^2,H=-1/R`。半径 `a` 的圆柱有 `k_1=-1/a,k_2=0`，所以 `K=0,H=-1/(2a)`。`K` 不随法向反向改变，`H` 随法向反向变号。

第 22 页同时给出 `K<0` 马鞍、`K>0` 凸面、`K=0` 柱面示意，并引入活动标架 `(r,r_u,r_v,n)`、下标微分和 Einstein 求和。对 `r_\alpha\cdot n=0` 求导得到
\[
r_{\alpha\beta}\cdot n+r_\alpha\cdot n_\beta=0,
\qquad r_{\alpha\beta}=r_{\beta\alpha}.
\]

## 6. 局部分类结论与跨页接缝

原稿列出：

- `II=0` 时，法向 `n` 为常量，曲面局部在平面内。
- `II=cI` 时，若 `c` 是常数，则 `dn+c,dr=0`，所以 `n+c r` 为常向量，曲面局部在球面上。若 `c=0`，退化为平面情形。

第 22 页只看到了
\[
n_u=-c r_u,\qquad n_v=-c r_v.
\]
第 23 页继续 `n+c r` 的常向量计算。故学习时把球面结论标为跨页证明，不能把第 22 页蓝笔未完部分当作页内完成证明。
