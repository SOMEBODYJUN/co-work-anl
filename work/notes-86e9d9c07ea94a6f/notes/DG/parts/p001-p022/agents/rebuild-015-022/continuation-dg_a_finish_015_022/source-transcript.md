# DG 物理第 15–22 页保真转写（接续独立复核）

- RUN：`notes-86e9d9c07ea94a6f`
- 原件：`input/pdf/微分几何.pdf`，SHA-256 `a71faab951af74e549f1fbed9b83312ff4c8b8dcd5171b1d0d7ecb16f47fc9e1`
- 本稿由新 REBUILD 线程从原图独立复核后写成。原稿笔色用 `[黑]`、`[蓝]`、`[红]` 标注。`〔Q〕` 只保留确实影响原意且图像无法唯一判定的字形。
- 每页先看整图，再看六个重叠区 `r1c1,r1c2,r2c1,r2c2,r3c1,r3c2`。第 14、23 页只作边界参考，未把边界页内容冒充本段正文。

## 物理第 15 页

### 左栏（r1c1、r2c1、r3c1）

[黑] 分式线性变换
\[
f(z)=\frac{az+b}{cz+d},\qquad a,b,c,d\in\mathbb C,
\]
并列出平移 `z↦z+b`、反演 `z↦1/z`（旁注“共形反射”）等基本变换。写“分式线性变换群”
\[
PGL(2,\mathbb C)=GL(2,\mathbb C)/\mathbb C^*.
\]
树状图下列出平移变换、旋转变换、复共轭（图下字形略草）。

[黑] 取
\[
A=\begin{pmatrix}a&b\\c&d\end{pmatrix},\qquad \det A=1,\qquad t=\operatorname{tr}(A).
\]
当 `t∈R, |t|<2`，旁注“共轭”并写成 `z↦e^{iθ}z`。`t=±2` 旁注“抛物”。下一行写 `t∉R, |t|>2`，末字形似“伸缩”〔DG15-Q1：此处是分类旁注，原图能确定 `t∉R` 与 `|t|>2`，末一词不影响公式〕。例
\[
f(z)=i\frac{1-z}{1+z},
\]
旁注“莫比乌斯变换”。

[黑] 下方写“球面上的莫比乌斯变换”，并提到在 `S^2` 上保角，旁注 `O(3)` 的反演/反射。末行写“n 维球面保角群维数 ≤ n(n+1)/2”（不等号和末项在照片中清楚）。

### 右栏（r1c2、r2c2、r3c2）

[黑] 标题“① 圆盘自同构”。对 `a∈D` 写
\[
\phi_a(z)=\frac{z-a}{1-\bar a z},\qquad \phi_a(a)=0,
\]
并写 `\phi_a^{-1}=\phi_{-a}`。旁注说明在单位圆盘 `D` 上为自同构。

[黑] “② 改基变换为逆，`C(w)=…`”的一行只作课堂提示，分母/字母不稳定，保留为〔DG15-Q2〕。接着“③ 三点正规化”：取三个互异点，写
\[
z_1\mapsto0,\qquad z_2\mapsto1,\qquad z_3\mapsto\infty,
\]
并注明这是 Möbius 变换。

[黑] “④ 共轭类找标准型”下，对 `p\ne q` 写
\[
\psi(z)=\frac{z-p}{z-q},\qquad \psi(p)=0,\quad \psi(q)=\infty.
\]

[黑] 单位圆盘 `f:D\to D`，任意 `a,z∈D`，写 Schwarz 两点式
\[
\left|\frac{f(z)-f(a)}{1-\overline{f(a)}f(z)}\right|
\leq
\left|\frac{z-a}{1-\bar a z}\right|.
\]

[蓝] 令
\[
g=\phi_{f(a)}\circ f\circ\phi_a^{-1},\qquad g(0)=0.
\]
由 Schwarz 引理，`|g(w)|≤|w|`；若在非零点取等号，则 `g(w)=e^{i\theta}w`。下方例式
\[
M(z)=\frac{3z+1}{z+3},
\]
右侧有 `z\ne-3` 的提示〔例式的限制条件不完整，按可见内容保留〕。

## 物理第 16 页

### 左栏（r1c1、r2c1、r3c1）

[黑] 接上页共轭例。取不动点 `1,-1`，令
\[
\psi(z)=\frac{z-1}{z+1},\qquad S=\psi\circ T\circ\psi^{-1}=\lambda w.
\]
下方写 `S^n=(1/2)^n w`（`1/2` 是图上可见的特例；未补推 `\lambda` 的一般值）。

[黑] 画两个相交圆，交点标为 `p,q`，一条箭头指向 `0`，另一条指向 `\infty`。文字“把 Ω 送到 …”的末字被图和边界遮住。下方写“用 M 把这两点送到…”，并再次写
\[
M(z)=\frac{z-p}{z-q}.
\]

[红] 页中下部有 `Talk 1`，第二条以 `2.` 开头的红色提示，具体字形无法可靠辨认，保留原位置和未决标号 `DG16-Q1`。左下及右栏大面积留白，未补入第 17 页内容。

## 物理第 17 页

### 左栏（r1c1、r2c1、r3c1）

[黑] 页首接“与平面等距的曲面”描述，标题

**3.6 可展曲面**

圆柱
\[
x^2+y^2=R^2,qquad r(\theta,z)=(R\cos\theta,R\sin\theta,z),
\]
第一基本形式
\[
I_1=R^2d\theta^2+dz^2.
\]
平面写 `I_2=dx^2+dy^2`，令 `x=R\theta,y=z`，说明这是局部等距展开（图示圆柱展开到平面）。

[黑] 图示一般曲面、锥面和直母线。直纹曲面
\[
r=a(u)+v\,l(u),
\]
并画母线 `l(u)` 与准线 `a(u)`。特例写“柱面 `r=a(u)+v l`”、“锥面 `r=a+v l(u)`”，以及切线曲面
\[
r=a(u)+v a'(u).
\]
旁注“沿母线切平面不变，故 `K=0`”的结论限于正则部分。

### 右栏（r1c2、r2c2、r3c2）

[黑] 写
\[
r_v=l(u),\qquad r_u=a'(u)+v l'(u),
\]
并取法向量
\[
N(u,v)=r_u\times r_v=a'(u)\times l(u)+v\,l'(u)\times l(u).
\]
旁注说明若沿母线 `v` 变化，切平面保持不变，则 `N(u,v)` 与 `N(u,v_0)` 共线。展开叉积后写
\[
(a'(u)\times l'(u))\times l(u)=0.
\]
下方用混合积恒等式
\[
a\times(b\times c)=b(a\cdot c)-c(a\cdot b)
\]
化简，最终得到
\[
(a'(u),l(u),l'(u))=0.
\]
这是直纹曲面沿母线切平面不变的混合积条件。图中红蓝线分别标两个参数位置的切平面，属于原图示信息。

## 物理第 18 页

### 左栏（r1c1、r2c1、r3c1）

[黑] 用 Frenet 标架讨论切线曲面，写
\[
r(s,t)=\gamma(s)+t\gamma'(s),
\]
并给第一基本形式
\[
I=(1+t^2\kappa^2)\,ds^2+2\,ds\,dt+dt^2.
\]
页中有“平面曲面”的曲线草图和关于曲线限定语〔DG18-Q1：限定语字形不稳〕。

[黑] 标题

**3.7 第二基本形式**

写
\[
dr=r_u\,du+r_v\,dv,
\]
以及单位法向
\[
n(u,v)=\frac{r_u\times r_v}{|r_u\times r_v|}.
\]

[黑] 定义
\[
II=-dr\cdot dn=L(du)^2+2M\,du\,dv+N(dv)^2,
\]
并写
\[
L=-r_u\cdot n_u,\qquad M=-r_u\cdot n_v,\qquad N=-r_v\cdot n_v.
\]
旁列 `r_u·n=r_v·n=0`，并由混合偏导得 `r_u·n_v=r_v·n_u`。图中法向变化、平面曲线和法线示意均保留。

[黑] 图下写平面和球面例
\[
II_{\rm 平}=0,\qquad II_{\rm 球}=-(1/R)I_{\rm 球}
\]
（法向取向按原稿约定）。

### 右栏（r1c2、r2c2、r3c2）

[黑] 接续切线曲面，写 `\gamma(s,t)=\gamma(s)+tT(s)`，并以“proof”开头，但页内没有完整证明。

[黑] Taylor 二阶式
\[
f(a+h)=f(a)+Df_a(h)+\frac12h^TH_f(a)h+o(|h|^2),
\qquad h=(\delta x_1,\delta x_2,\ldots,\delta x_n).
\]
随后写法向二阶系数
\[
L=r_{uu}\cdot n,\qquad M=r_{uv}\cdot n,\qquad N=r_{vv}\cdot n,
\]
并问 `dr·dn` 与 `II` 的对应。页末余白未补写。

## 物理第 19 页

### 左栏（r1c1、r2c1、r3c1）

[黑] 页首写“寻找 `ds` 与 `dn`”，并有
\[
dr\cdot dr=(ds)^2,qquad -dr\cdot dn=\cdots.
\]
接着
\[
dn=d\beta=\beta' ds=-\kappa\alpha\,ds,
\]
旁注“曲率之外在弯曲”，语义不完整但位置保留。

[黑] 标题 **4.1 法曲率**。写
\[
 k_n=\frac{II}{I},
\]
并在旁边标“方向 `(du,dv)`”以及“法截曲线”。图中画曲面上的法截曲线、切线和法向。

[黑] 对曲面上曲线写曲率向量与法向夹角 `\theta`，得到
\[
k_n=(\cos\theta)k,
\]
然后标题 **4.3 高斯映射**。单位法向 `n(u,v)` 给映射 `r\to S^2`，图示圆柱和单位球的法向像。

### 右栏（r1c2、r2c2、r3c2）

[黑] Frenet 公式清楚可辨为
\[
\frac{d\alpha}{ds}=\kappa\beta,\qquad
\frac{d\beta}{ds}=-\kappa\alpha+\tau\gamma,\qquad
\frac{d\gamma}{ds}=-\tau\beta.
\]
原旧稿把第三式一度看成 `dr/ds`，本次回看确定是 `d\gamma/ds`。另写
\[
\kappa(s)=-\alpha\cdot\frac{d\beta}{ds}.
\]

[黑] 曲面上曲线的法曲率
\[
k_n=\frac{d\alpha}{ds}\cdot n=-\alpha\cdot\frac{dn}{ds}.
\]
任意参数 `t` 下
\[
ds=|r'(t)|dt,\qquad T=\frac{dr}{ds}=\frac{r'(t)}{|r'(t)|}.
\]
红圈公式
\[
k_n(t)=\frac{r''(t(s))\cdot n(s)}{|r'(t(s))|^2}.
\]
普通空间曲率同理写成 `k=r''(t)·\beta/|r'(t)|^2`，并再次写 `k_n=(\cos\theta)k`、`\cos\theta=\beta\cdot n`。末句说明“投影到法向得到法曲率”。

## 物理第 20 页

### 左栏（r1c1、r2c1、r3c1）

[黑] 标题“对高斯映射的讨论”。记 `g:S\to\Sigma`（右上画单位球图），在 `T_pS` 中取 `r_u,r_v`，在球面切空间取 `n_u,n_v`。沿曲线写
\[
g(r(u(t),v(t)))=n(u(t),v(t)),
\]
\[
\frac{dn}{dt}=n_u\frac{du}{dt}+n_v\frac{dv}{dt},\qquad
\frac{dr}{dt}=r_u\frac{du}{dt}+r_v\frac{dv}{dt},
\]
以及
\[
Dg(r_u)=n_u,\qquad Dg(r_v)=n_v.
\]
蓝笔补 `Dg\circ Dr\circ D\phi=Dn\circ D\phi`。

[黑] 说明两个切平面可自然等同，`Dg` 是 `T_pS` 的线性变换。定义
\[
W=-Dg:T_pS\to T_pS
\]
并写 `II=W(dr)dr` 一类的简写，以及 `W(dr)(\delta r)=dr\,W(\delta r)`。旁列 `W` 为自伴算子，若 `a,\beta` 为向量则 `(a,W\beta)=(Wa,\beta)`，因而存在特征向量和特征值、对称矩阵可正交对角化。

### 右栏（r1c2、r2c2、r3c2）

[黑] 法截曲线图标 `\beta,a,n`，红字写
\[
k_n/k=\cos\theta,\qquad \theta=\angle(\beta,n).
\]
任意方向的法曲率二次式
\[
k_n=L\left(\frac{du}{ds}\right)^2+2M\frac{du}{ds}\frac{dv}{ds}+N\left(\frac{dv}{ds}\right)^2.
\]
旁注强调与参数函数 `u(t),v(t)` 无关，只依赖方向导数（原稿写法为 `du/dt,dv/dt`）。法截曲线的 `\beta=\pm n`，故 `|k_n|=k`。蓝字说明“因为法截线是平面曲线”。

[蓝/红] 曲面法向、切向、曲线交叉图；红 Rem 讨论 `n` 与 `V(du,dv)` 的正交，完整字形不稳定，记为〔DG20-Q1〕。

[黑] 曲率向量分解
\[
\frac{d\alpha}{ds}=k_n n+k_g e,
\]
其中 `k_g` 为测地曲率；`k_g=0` 时曲线为测地线。页底文字提到大圆是球面的测地曲线，并留下“但 …”的未完句。

## 物理第 21 页

### 左栏（r1c1、r2c1、r3c1）

[黑] “谱定理：自伴可以被正交（酉）对角化”，说明曲率来自二次型。红色横条遮住中间一整行，禁止臆补，记〔DG21-Q1〕。

[黑] 取单位方向
\[
e=\cos\theta,e_1+\sin\theta,e_2,
\]
并写
\[
W(e)=\lambda_1\cos\theta\,e_1+\lambda_2\sin\theta\,e_2,
\]
\[
k(\theta)=\frac{W(e)\cdot e}{e\cdot e}
=\lambda_2+(\lambda_1-\lambda_2)\cos^2\theta
=k_1\cos^2\theta+k_2\sin^2\theta.
\]
箭头标 `\lambda_i` 与 `k_i` 的对应。

[黑] 旁注“临界点是 `1/k` 的点”字形略草，紧接“法曲率在不同方向取极值”。继续写曲率线、主方向和 Rodrigues 定理，条件图示为
\[
\frac{dn(t)}{dt}\parallel\frac{dr(t)}{dt}.
\]
举例旋转面的经线、纬线是曲率线。另有 `T_pS(r_u,r_v)` 到自身的矩阵例，括号形似 `(-1,0;0,-1)`，具体指代不确定〔DG21-Q2〕。

### 右栏（r1c2、r2c2、r3c2）

[黑] 写法曲率
\[
k_n=-\alpha\cdot\frac{dn}{ds}.
\]
强调对任意 `\vec v\in T_pS`，`dn/d\vec v\in T_pS`。蓝笔证明先写
\[
\langle n,n\rangle=1,
\]
对坐标求导得到 `n_u\cdot n=0`；原蓝笔中另出现 `n\cdot n=0` 的笔误，本稿照原图保留并在学习稿订正为 `n_u\cdot n=0`。

[黑/红] 红笔写“任意 `\vec V\in T_pS` 不必……可求解”，未完成〔DG21-Q3〕。下方定义
\[
F:U\subset\mathbb R^2\to\mathbb R^m,\qquad p=(u_0,v_0),\qquad \chi=(a,b),
\]
\[
d_\chi F(p)=\left.\frac d{dt}F(p+t\chi)\right|_{t=0},\qquad \gamma(t)=p+t\chi.
\]

## 物理第 22 页

### 左栏（r1c1、r2c1、r3c1）

[黑] 以 `det` 与 trace 讨论不变量，写
\[
H=\frac{k_1+k_2}{2},\qquad K=k_1k_2=\det W,
\]
并在旁注“平均曲率”“高斯曲率”。写特征方程
\[
\lambda^2-2H\lambda+K=0.
\]
继续说明高斯曲率为内蕴量、平均曲率为外在量。

[黑] 球面例
\[
K_{\rm 球}=\frac1{R^2},\qquad H_{\rm 球}=-\frac1R.
\]
圆柱例
\[
II=-\frac1a(du)^2,
\]
主方向 `du,dv`，主曲率 `k_1=-1/a,k_2=0`，故 `K=0,H=-1/(2a)`。标题 **4.5 高斯曲率**，左下图示 `K<0` 马鞍面、`K>0` 凸面、`K=0` 柱面，并有曲率符号图。

[黑] 页下起标题 **5 活动标架……记号**，写
\[
(r(u,v),r_u,r_v,n),\qquad r(u',v'),
\]
并定义 `r_\alpha=\partial r/\partial u_\alpha`，写 Einstein 求和约定
\[
\sum a_i b_i=a_i b_i.
\]
本栏末行未完，交第 23 页。

### 右栏（r1c2、r2c2、r3c2）

[黑] 链式法则
\[
\frac d{dt}F(u(t),v(t))=F_u(u(t),v(t))u'(t)+F_v(u(t),v(t))v'(t).
\]
在 `\chi=(a,b)` 下写方向导数为坐标系数的线性组合，原稿简写不完整，记〔DG22-Q1〕。

[黑] 对 `r(u,v),n(u,v)` 记
\[
r_\alpha=\partial_\alpha r,\qquad n_\alpha=\partial_\alpha n,qquad r_\alpha\cdot n=0.
\]
对 `r_\alpha\cdot n=0` 求导，写
\[
r_{\alpha\beta}\cdot n+r_\alpha\cdot n_\beta=0,
\qquad r_{\alpha\beta}=r_{\beta\alpha}.
\]
红色 Rem 提醒：`\chi_\alpha` 若被当作某坐标下基向量，变基前应说明对应系数，不能把坐标向量与分量混用〔DG22-Q2〕。

[黑] 结论写为

1. `II=0`，曲面是平面。
2. `II=cI`，曲面是球面。

[蓝] (1) 证明起于 `L=M=N=0`，由 `r_i\cdot n_j=0` 得 `n_u,n_v` 都为零，故法向常量，局部曲面为平面。

[蓝] (2) 证明在页末断开。可见的起始式为
\[
 n_u=-c r_u,\qquad n_v=-c r_v,
\]
即 `dn+c,dr=0` 的坐标分量形式。第 23 页左上继续把 `n+c r` 视为常向量并完成球面结论；不把该页后续写回第 22 页正文。

## 物理第 14、23 页边界观察

- 第 14 页右下已出现 `I=Edu^2+Gdv^2`、`II=n\cdot d^2r` 以及曲面等距/展开的推导，故第 15 页分式线性内容是新单元，未把第 14 页内容重复并入本段。
- 第 23 页左上承接第 22 页 `II=cI` 证明，出现“常高斯曲率的高斯曲面”以及 `n_u,n_v`、`r_u,r_v` 的继续推导。第 22 页本段的跨页交接点是 `n_u=-c r_u,n_v=-c r_v`，不是完整的球面证明。
