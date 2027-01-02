<a id="dg-b01"></a>

## 两种基本形式怎样确定曲面

### 全脐曲面练习　从法向找平面或球心

**原页 22 右（题）→ 23 右上、右中下 → 24 右上（证）**

**题一**　若 $\mathrm{II}=0$，证明曲面在平面内。

由 $L=M=N=0$，$n_u,n_v$ 与 $r_u,r_v$ 的内积都为零。又 $n\cdot n=1$，所以 $n_u,n_v$ 与 $n$ 也垂直，得 $n_u=n_v=0$。因此 $n=n_0$，继而

$$
d(r\cdot n)=dr\cdot n+r\cdot dn=dr\cdot n=0,
\qquad (r-r_0)\cdot n_0=0.
$$

**页边注**　为什么两个偏导都为零就能断言函数为常值？先固定一个变量，化为一元问题，再固定另一个，得
$f(u_1,v_1)=f(u_2,v_1)=f(u_2,v_2)$。

<span style="color:#1565c0">〔补充条件〕上述折线路径在小矩形内成立。把相交的小矩形连起来，就能在整个连通参数域上使用这个结论。下题同理。</span>

**题二**　若 $\mathrm{II}=c\mathrm I$，证明曲面在球面上。

由 $\mathrm{II}=-dr\cdot dn$ 得 $dr\cdot(dn+c\,dr)=0$。在每个固定的 $(u,v)$，按原稿两条红线分别记

$$
a=n_u+c\,r_u,\qquad b=n_v+c\,r_v.
$$

于是

$$
\begin{aligned}
0&=dr\cdot(n_u\,du+n_v\,dv+c\,r_u\,du+c\,r_v\,dv)\\
 &=dr\cdot(a\,du+b\,dv)\\
 &=(r_u\cdot a)\,du^2+(r_u\cdot b+r_v\cdot a)\,du\,dv
   +(r_v\cdot b)\,dv^2 .
\end{aligned}
$$

两个平方项给 $r_u\cdot a=r_v\cdot b=0$。再看混合项，利用 $r_u\cdot n_v=r_v\cdot n_u$，

$$
r_u\cdot b=r_u\cdot n_v+c\,r_u\cdot r_v=r_v\cdot a.
$$

相等而和为零，故二者也为零。由于 $n\cdot a=n\cdot b=0$，得 $a=b=0$，即 $n_u=-c\,r_u,\ n_v=-c\,r_v$。

**第 24 页右上续证**　先容许 $c$ 依点而变。由

$$
n_{uv}=-(c_vr_u+c\,r_{uv}),\qquad
n_{vu}=-(c_ur_v+c\,r_{vu})
$$

得 $c_vr_u-c_ur_v=0$。因 $r_u,r_v$ 线性无关，$c_u=c_v=0$。于是 $dn=-c\,dr$，$d(n+cr)=0$。当 $c\ne0$ 时，存在常向量 $r_0$ 使

$$
n+cr=cr_0,\qquad r-r_0=-\frac1c\,n,\qquad |r-r_0|=\frac1{|c|}.
$$

<span style="color:#1565c0">〔订正〕第 23 页中间展开一度写作 $c\,r_u\,du+r_v\,dv$，后一行首因子似 $dn$。由首式与下方混合项计算，应保留两个 $c$，外因子取 $dr$。$c=0$ 回到题一。两题所得是平面片或球面片，单凭局部条件无法断言覆盖整个平面或球面。</span>

<a id="dg-b02"></a>

### 从内积读坐标　Gram 矩阵与升降指标

**原页 23 左下、24 左、25 左上、28 右下、29 右、32 右下、33–34 右**

**第 5 章的记号**　原标架写成 $(r(u,v),r_u,r_v,n)$，箭头转入 $r(u^1,u^2)$。记 $r_\alpha=\partial_\alpha r$。Einstein 求和约定把 $\sum_i a_i b^i$ 缩成 $a_i b^i$。例如 $C=AB$ 时，

$$
C_{ij}=\sum_{k=1}^n A_{ik}B_{kj},\qquad C^i{}_j=A^i{}_kB^k{}_j .
$$

$k$ 是哑指标。第一、第二基本形式写成

$$
\mathrm I=g_{\alpha\beta}\,du^\alpha du^\beta,\qquad
\mathrm{II}=b_{\alpha\beta}\,du^\alpha du^\beta,\qquad
G=(g_{\alpha\beta}),\quad G^{-1}=(g^{\alpha\beta}).
$$

<span style="color:#1565c0">〔记号〕原页 23 同时出现 $u_a$ 与 $u^a$、$\sum a_i b_i$ 与 $a_i b^i$。下文统一以 $u^\alpha$ 表参数，$\partial_\alpha=\partial/\partial u^\alpha$。曲面指标取 1、2。若有显式求和，以求和号为准。</span>

**问题**　在一个非正交、会变化的基底里，如何从内积反推系数？设 $v=x^1e_1+x^2e_2$。正交归一时 $v\cdot e_1=x^1$。一般地，

$$
\binom{v\cdot e_1}{v\cdot e_2}=
\underbrace{\begin{pmatrix}
 e_1\cdot e_1&e_2\cdot e_1\\ e_1\cdot e_2&e_2\cdot e_2
\end{pmatrix}}_{G\text{，Gram 矩阵}}
\binom{x^1}{x^2}.
$$

用 $G^{-1}$ 乘内积列，就得到真实坐标。若标架随 $t$ 变化，写 $e'_1=A^1{}_1e_1+A^2{}_1e_2$，则

$$
\begin{aligned}
e'_1\cdot e_1&=A^1{}_1(e_1\cdot e_1)+A^2{}_1(e_2\cdot e_1),\\
e'_1\cdot e_2&=A^1{}_1(e_1\cdot e_2)+A^2{}_1(e_2\cdot e_2),\\
\binom{e'_1\cdot e_1}{e'_1\cdot e_2}
 &=G\binom{A^1{}_1}{A^2{}_1},\qquad
\binom{A^1{}_1}{A^2{}_1}=G^{-1}\binom{e'_1\cdot e_1}{e'_1\cdot e_2}.
\end{aligned}
$$

<span style="color:#1565c0">〔订正〕第 29 页的“正交”还需单位长度，否则 $x^1=(v\cdot e_1)/|e_1|^2$。若二向量只张成空间中的一个运动平面，以上求得 $e'_1$ 在该平面内的投影分量，还要另求法向分量。</span>

**对偶空间的解释**　内积给有限维实向量空间 $V$ 到 $V^*$ 的正则同构。$v$ 对应 $g_v$，$g_v(w)=(v,w)$。$X=(X^1,\ldots,X^n)^T$ 对应下标分量 $X_\alpha=g_{\alpha\beta}X^\beta$，在二维即 $(X_1,X_2)$。第 28 页又把这两个量记成 $w_i$ 或 $v_i^{(g)}$，提醒它们依赖于度量。第 32 页用矩阵复算如下。

$$
\begin{aligned}
\binom{V_1}{V_2}&=G\binom{V^1}{V^2},&
V_1&=\sum_{\eta=1}^2g_{1\eta}V^\eta,&
V_\alpha&=\sum_{\eta=1}^2g_{\alpha\eta}V^\eta,\\
\binom{V^1}{V^2}&=G^{-1}\binom{V_1}{V_2},&
V^1&=\sum_{\eta=1}^2g^{1\eta}V_\eta,&
V^\alpha&=\sum_{\eta=1}^2g^{\alpha\eta}V_\eta .
\end{aligned}
$$

<span style="color:#1565c0">〔订正〕第 28 页 $w_i,u^i$ 两式的求和字母与自由指标重合，第 32 页列向量混写 $V^1,V_2$，末行升完仍写 $V_\alpha$。上式保留自由指标，统一用 $\eta$ 作哑指标。</span>

**矩阵的两个位置**　设 $B=(b_{\alpha\beta})=\left(\begin{smallmatrix}b_{11}&b_{12}\\ b_{21}&b_{22}\end{smallmatrix}\right)$。原页两箭头旁注“写对顺序再使升降”。逐次固定一个指标，升另一个。

1. 固定 $\beta$，按列升第一个指标。$(b^\delta{}_\beta)=G^{-1}B$，故
   $b^\delta{}_\beta=\sum_\eta g^{\delta\eta}b_{\eta\beta}$。
   第一列为 $G^{-1}(b_{11},b_{21})^T$，其中 $b^2{}_1=\sum_\eta g^{2\eta}b_{\eta1}$。
2. 固定 $\alpha$，按行升第二个指标。$(V_1\ V_2)G^{-1}=(V^1\ V^2)$，
   $V^1=\sum_\eta V_\eta g^{\eta1}$。把这一行换成 $(b_{\alpha1}\ b_{\alpha2})$，得
   $b_\alpha{}^1=\sum_\eta b_{\alpha\eta}g^{\eta1}$，
   $b_\alpha{}^\beta=\sum_\eta b_{\alpha\eta}g^{\eta\beta}$，即 $(b_\alpha{}^\beta)=BG^{-1}$。

**例**　分两次升到 $b^{21}$。先升第二个指标，再升第一个。

$$
\begin{aligned}
b_\eta{}^1 &=\sum_{\xi=1}^2 b_{\eta\xi}g^{\xi1},\\
b^{21}&=\sum_{\eta=1}^2 g^{2\eta}b_\eta{}^1
 =\sum_{\eta=1}^2 g^{2\eta}\sum_{\xi=1}^2 b_{\eta\xi}g^{\xi1}
 =\sum_{\eta,\xi=1}^2 g^{2\eta} b_{\eta\xi}g^{\xi1}.
\end{aligned}
$$

一般地，$(b^{uv})=G^{-1}BG^{-1}$，
$b^{uv}=\sum_{\eta,\xi}g^{u\eta}b_{\eta\xi}g^{\xi v}$。同时下降得
$b_{uv}=\sum_{\eta,\xi}g_{u\eta}b^{\eta\xi}g_{\xi v}$。三指标的例子是
$b_{\alpha\beta\gamma}g^{\beta\xi}g^{\gamma\eta}=b_\alpha{}^{\xi\eta}$。

<span style="color:#1565c0">〔核读〕第 33 页由行向量换到 $b$ 时左侧仍写 $V_{\alpha\eta}$。第 34 页把 $G^{-1}b_2{}^1$ 和 $b_{\eta1}G^{-1}$ 当成取分量的简写，$\sum_\eta g^{2\eta}b_\eta{}^1$ 连写两次。计算须先乘整列或整行，再取分量。</span>

<a id="dg-b03"></a>

### 为什么法曲率的极值就是主曲率

**原页 24 右中下 → 25 右**

**线性代数工具**　给定两个实二次型，仍以 $f,g$ 表示它们的对称双线性型。若 $f$ 正定，记 $f=\langle\, ,\,\rangle$，则有自伴变换 $A$ 满足

$$
g(v,w)=f(Av,w),\qquad
\langle Av,w\rangle=\langle v,Aw\rangle\quad(v,w\in V).
$$

取基 $e_1,\ldots,e_n$，按原页先用行坐标 $X=(x_1,\ldots,x_n),Y=(y_1,\ldots,y_n)$。设 $g=XCY^T$、$f=XBY^T$，$B$ 对称正定，则

$$
g(v,w)=XCB^{-1}BY^T=(XCB^{-1})BY^T .
$$

所以 $Av$ 的行坐标是 $XCB^{-1}$，原记 $A=CB^{-1}$。

<span style="color:#1565c0">〔补证〕$f(Av,w)=g(v,w)=g(w,v)=f(Aw,v)=f(v,Aw)$。由 $f$ 非退化，$A$ 唯一。若改用列坐标，矩阵转置为 $B^{-1}C$。第 24 页计算中省去的 $Y$ 上标 $T$ 已依前式补齐。</span>

**极值计算**　取 $f$ 下正交归一的特征基 $v_1,\ldots,v_n$，此时 $B$ 为单位矩阵。设 $Av_i=\lambda_i v_i$，$\lambda_1\ge\cdots\ge\lambda_n$。若 $v=\sum_i x_i v_i\ne0$，由 $f(v_i,v_j)=\delta_{ij}$ 得

$$
\begin{aligned}
f\left(\sum_i x_i v_i,\sum_j x_jv_j\right)
 &=\sum_{i,j}x_ix_j f(v_i,v_j)=\sum_i x_i^2,\\
\frac{g(v,v)}{f(v,v)}
 &=\frac{f(Av,v)}{f(v,v)}
 =\frac{f(\sum_i\lambda_ix_iv_i,\sum_jx_jv_j)}{\sum_i x_i^2}\\
 &=\frac{\sum_{i,j}\lambda_ix_ix_j f(v_i,v_j)}{\sum_i x_i^2}
 =\frac{\sum_i\lambda_i x_i^2}{\sum_i x_i^2}.
\end{aligned}
$$

最大值为 $\lambda_1$，最小值为 $\lambda_n$。原旁注把对应方向与矩阵束 Pencil $(A,B)$ 联系起来。

<span style="color:#1565c0">〔辨析〕商是特征值的加权平均，取等当且仅当 $v$ 属于相应的极值特征空间。方向由特征向量给出。沿用上面的矩阵命名，列坐标满足 $Cx=\lambda Bx$，矩阵束为 $C-\lambda B$。</span>

**应用到曲面**　令 $f=\mathrm I,g=\mathrm{II}$，得到 Weingarten 映射 $S=W$。有

$$
\mathrm{II}(v,w)=\mathrm I(Sv,w),\quad
[S]=[\mathrm I]^{-1}[\mathrm{II}],\quad
k_n(v)=\frac{\mathrm{II}(v,v)}{\mathrm I(v,v)} .
$$

$S$ 对 $\mathrm I$ 自伴。$k_n$ 的极大、极小值即两主曲率。以 $r_X,n_X$ 表沿参数方向 $X$ 的导数，原稿写
$-\langle r_X,n_Y\rangle=\langle W(r_X),r_Y\rangle=-\langle r_Y,n_X\rangle$。

<span style="color:#c62828">〔原页 25 末行待续〕$\mathrm{II}(X,Y)=-\langle r_X,n_Y\rangle={}$</span>

<span style="color:#1565c0">〔补全〕由 $n\cdot r_X=0$ 求导，并用第二基本形式的对称性，上式续为 $\langle n,r_{XY}\rangle=-\langle n_X,r_Y\rangle=\mathrm I(Wr_X,r_Y)$，其中取坐标方向或在该点作常系数延拓。因此 $W=-dn$，把参数方向与对应的切向量作自然识别。</span>

<a id="dg-b04"></a>

### 活动标架的四组系数

**原页 24 左中、25 左中、27–32 右、39 右上；换基题见 26 左上**

已知 $\mathrm I,\mathrm{II}$，即使还不知道三维直角坐标中 $r_\alpha,r_\beta,r_{\alpha\beta},n$ 的具体分量，也可由内积反推标架导数。在基 $r_1,r_2,n$ 下列式，原第 24 页在 $\Gamma r$ 下划线注“求和”，第 27 页再把两式并列写出求和范围。

$$
\begin{cases}
\partial_\beta r_\alpha=\displaystyle\sum_{\gamma=1}^2
 \Gamma^\gamma_{\alpha\beta}r_\gamma+C_{\alpha\beta}n,\\
\partial_\beta n=\displaystyle\sum_{\gamma=1}^2D^\gamma_\beta r_\gamma+D_\beta n .
\end{cases}
$$

**第一步，两个法向分量**　两式分别与 $n$ 作内积。前式给出 $C_{\alpha\beta}=r_{\alpha\beta}\cdot n=b_{\alpha\beta}$，即
$b_{11}=L,\ b_{12}=b_{21}=M,\ b_{22}=N$。后式用第 27 页下划线所说的“配凑技巧”，

$$
D_\beta=(\partial_\beta n)\cdot n
=\tfrac12\partial_\beta(n\cdot n)=0.
$$

<span style="color:#1565c0">〔订正〕原页 $M=b_{21}$ 与 $b_{12}$ 之间仅一横。由混合偏导相等，此处为连等，若作相减则会误得 $M$ 恒为零。</span>

**第二步，法向量的导数**　固定 $\beta$，依次令 $\xi=1,2$。由 $n\cdot r_\xi=0$，

$$
\sum_\gamma D^\gamma_\beta g_{\gamma\xi}
=\sum_\gamma D^\gamma_\beta r_\gamma\cdot r_\xi
=n_\beta\cdot r_\xi=-b_{\beta\xi}.
$$

用逆矩阵等式 $\sum_\xi g^{\gamma\xi}g_{\xi a}=\sum_\xi g_{\xi a}g^{\gamma\xi}=\delta^\gamma_a$，可得

$$
\begin{aligned}
-\sum_\xi b_{\beta\xi}g^{\xi a}
&=\sum_\xi\left(\sum_\gamma D^\gamma_\beta g_{\gamma\xi}\right)g^{\xi a}\\
&=\sum_\gamma D^\gamma_\beta
  \left(\sum_\xi g_{\gamma\xi}g^{\xi a}\right)
=\sum_\gamma D^\gamma_\beta\delta_\gamma^a=D^a_\beta.
\end{aligned}
$$

把 $a$ 改记为 $\gamma$，正是第 28 页“等价于”箭头下的
$D^\gamma_\beta=-\sum_\xi b_{\beta\xi}g^{\xi\gamma}=-b^\gamma{}_\beta$。
上升的是 $b$ 中参与求和的那个位置。

**同一计算用列向量复核**　先取 $\beta=1$，再把它换成任意固定的 $\beta$，对应第 29 页末到第 30 页两次列式。

$$
\begin{aligned}
\binom{n_1\cdot r_1}{n_1\cdot r_2}
 &=G\binom{D^1_1}{D^2_1}=-\binom{b_{11}}{b_{12}},&
\binom{D^1_1}{D^2_1}&=-G^{-1}\binom{b_{11}}{b_{12}},\\
\binom{n_\beta\cdot r_1}{n_\beta\cdot r_2}
 &=\begin{pmatrix}r_1\cdot r_1&r_1\cdot r_2\\r_1\cdot r_2&r_2\cdot r_2\end{pmatrix}
   \binom{D^1_\beta}{D^2_\beta}=-\binom{b_{\beta1}}{b_{\beta2}},&
\binom{D^1_\beta}{D^2_\beta}&=-G^{-1}\binom{b_{\beta1}}{b_{\beta2}}.
\end{aligned}
$$

<span style="color:#1565c0">〔订正〕第 24 页把 $D$ 接到 $\mathrm{II}^{-1}$，而 $\mathrm{II}$ 甚至可能退化。第 30 页首例混入 $n_2r_2,D^1_2$，末尾又写 $b_\beta{}^a=D_\beta{}^a,\ n_\beta=\sum b_\beta{}^a r_a$。固定第一例的 $\beta=1$，并由 $n_\beta\cdot r_\xi=-b_{\beta\xi}$ 及第 35 页复写式核回两个负号，得 $D_\beta^a=-\sum_\eta g^{a\eta}b_{\beta\eta}$，$n_\beta=-\sum_a b^a{}_\beta r_a$。</span>

**第三步，由 Gram 矩阵的导数反推切向系数**　内积空间中 $e_1(u),\ldots,e_n(u)$ 线性无关，$u=(u^1,\ldots,u^n)$。已知 $G_{ij}=e_i\cdot e_j$ 及其偏导，并有 $\partial_j e_i=\partial_i e_j$，对应曲面上的 $r_{ij}=r_{ji}$。按第 31 页三支箭头，把内积对象、原向量、求导方向依次排成

$$
A_{kij}=(\partial_j e_i)\cdot e_k=A_{kji}.
$$

由 $\partial_jG_{ik}=(\partial_j e_i)\cdot e_k+e_i\cdot(\partial_j e_k)$，轮换指标，照原稿覆写的 $X,Y,Z$ 记

$$
\begin{aligned}
P&=\partial_jG_{ik}=A_{kij}+A_{ikj}=X+Y,\\
Q&=\partial_iG_{jk}=A_{kji}+A_{jki}=X+Z,\\
R&=\partial_kG_{ij}=A_{jik}+A_{ijk}=Z+Y .
\end{aligned}
$$

故 $X=(P+Q-R)/2$，即

$$
\begin{aligned}
A_{kij}
&=\tfrac12(\partial_jG_{ik}+\partial_iG_{jk}-\partial_kG_{ij})\\
&=\tfrac12\{\partial_j(e_i\cdot e_k)+\partial_i(e_j\cdot e_k)
-\partial_k(e_i\cdot e_j)\}.
\end{aligned}
$$

若 $\partial_j e_i=\sum_m C^m_{ij}e_m$，则
$A_{kij}=\sum_m C^m_{ij}(e_m\cdot e_k)$。
第 32 页接着写成列向量相乘及其逆运算，

$$
\begin{pmatrix}A_{1ij}\\ \vdots\\ A_{nij}\end{pmatrix}
=G\begin{pmatrix}C^1_{ij}\\ \vdots\\ C^n_{ij}\end{pmatrix},
\quad
\begin{pmatrix}C^1_{ij}\\ \vdots\\ C^n_{ij}\end{pmatrix}
=G^{-1}\begin{pmatrix}A_{1ij}\\ \vdots\\ A_{nij}\end{pmatrix},
\quad C^m_{ij}=\sum_\eta g^{m\eta}A_{\eta ij}.
$$

<span style="color:#1565c0">〔订正〕第 32 页改排成 $A_{ij1},\ldots,A_{ijn}$，此处沿用第 31 页定义，把内积对象放在第一位。在曲面上只需将 $\partial_j e_i$ 的切向投影作这种展开，法向部分已在第一步算出。</span>

取 $e_i=r_i$，便得到第一类与第二类 Christoffel 符号。先固定 $\alpha,\beta$，再把内积指标升起。

$$
\begin{aligned}
\Gamma_{\eta\alpha\beta}
&=\tfrac12(\partial_\beta g_{\eta\alpha}
 +\partial_\alpha g_{\eta\beta}-\partial_\eta g_{\alpha\beta}),\\
\Gamma^\xi_{\alpha\beta}&=\sum_{\eta=1}^2g^{\xi\eta}\Gamma_{\eta\alpha\beta},\\
\binom{\Gamma^1_{\alpha\beta}}{\Gamma^2_{\alpha\beta}}
&=G^{-1}\binom{\Gamma_{1\alpha\beta}}{\Gamma_{2\alpha\beta}}.
\end{aligned}
$$

<span style="color:#1565c0">〔订正〕第 39 页把列向量写在 $G^{-1}$ 左边。若取行向量，可按原先次序右乘，列向量须如上左乘。原页举例在正交坐标中算得 $\Gamma^1_{11}=E_u/(2E)=\tfrac12\partial_u\log E$。</span>

**原页 26 的换基问题**　引入的 $b^\beta{}_\alpha,\Gamma^\sigma_{\alpha\beta},C^\delta{}_\alpha$ 如何变？<span style="color:#c62828">〔原稿红圈〕推导 $\widetilde\Gamma^\delta_{\alpha\beta}$。</span>

<span style="color:#1565c0">〔补证〕设 $u=u(y)$，记 $J^i_a=\partial u^i/\partial y^a$。在同一法向下，$\widetilde r_a=r_iJ^i_a$，再求导得 $\widetilde r_{ab}=r_{ij}J^i_aJ^j_b+r_i\partial_bJ^i_a$。分别取法向、切向部分，得到下式。</span>

$$
\color{#1565c0}
\begin{aligned}
\widetilde B&=J^TBJ,\qquad [\widetilde S]=J^{-1}[S]J,\\
\widetilde\Gamma^c_{ab}
&=(J^{-1})^c_k\left(\Gamma^k_{ij}J^i_aJ^j_b+
 \frac{\partial^2u^k}{\partial y^a\partial y^b}\right).
\end{aligned}
$$

<span style="color:#1565c0">〔说明〕若 $C^\delta{}_\alpha$ 表一个线性算子的矩阵，按 $J^{-1}CJ$ 换基。若 $C_\beta$ 表下节的联络矩阵，则 $\widetilde C_b=J^{-1}(\sum_i J^i_b C_i)J+J^{-1}\partial_bJ$。附加的二阶导数说明 Christoffel 符号一般不按张量变换。</span>

<a id="dg-b05"></a>

### 从混合偏导读出 Gauss–Codazzi 方程

**原页 25 左下 §5.2、§5.3，26 左，27 左上，32 右中，35–36 右，37 左缘及右上**

**问题**　从给出的 $\mathrm I,\mathrm{II}$ 能否找出唯一曲面？较简单的例子是已知 $P(x,y),Q(x,y)$，求 $f_x=P,\ f_y=Q$。原旁注提示排除奇点，复习 Green 公式。更一般的一阶系统是

$$
\frac{\partial y^i}{\partial x^a}=f_a^i(x^1,\ldots,x^m,y^1,\ldots,y^n).
$$

<span style="color:#1565c0">〔补充〕在小矩形内，$P_y=Q_x$ 使闭路积分 $\oint P\,dx+Q\,dy$ 为零，于是积分与路径无关。全域有孔时还需检查闭路积分。一般系统的混合偏导给出 $\partial_b f_a^i+(\partial_{y^j}f_a^i)f_b^j=\partial_a f_b^i+(\partial_{y^j}f_b^i)f_a^j$。</span>

**曲面的情形**　已知 $r_1,r_2,n_1,n_2$，要还原 $r,n$。求导次序无关给出相容条件。第 26 页用大括号并列 Gauss、Codazzi 两式，另记 Riemann 符号 $R^\delta{}_{\alpha\beta\gamma}$，要求具体化简一组指标。第 32 页说用纯矩阵推导。固定列标架 $F=(r_1,r_2,n)$，从

$$
\partial_\beta r_\alpha=\sum_{\gamma=1}^2\Gamma^\gamma_{\alpha\beta}r_\gamma+b_{\alpha\beta}n,
\qquad
\partial_\beta n=-\sum_{\gamma=1}^2b^\gamma{}_\beta r_\gamma
$$

得到 $\partial_\beta F=FA_\beta$。将两个方向的系数都写为分块矩阵。

$$
\begin{aligned}
A_\beta&=\begin{pmatrix}C_\beta&-P_\beta\\ q_\beta^T&0\end{pmatrix},&
A_\gamma&=\begin{pmatrix}C_\gamma&-P_\gamma\\ q_\gamma^T&0\end{pmatrix},\\
C_\beta&=\begin{pmatrix}\Gamma^1_{1\beta}&\Gamma^1_{2\beta}\\
\Gamma^2_{1\beta}&\Gamma^2_{2\beta}\end{pmatrix},&
q_\beta&=\binom{b_{1\beta}}{b_{2\beta}},\qquad
P_\beta=\binom{b^1{}_\beta}{b^2{}_\beta}=G^{-1}q_\beta .
\end{aligned}
$$

<span style="color:#1565c0">〔订正〕第 35 页旁注称“下降指标”，由 $P_\beta=G^{-1}q_\beta$ 可知这里升起的是第一个指标。</span>

对 $\partial_\beta F=FA_\beta$ 交换求导次序，约去左侧可逆的 $F$，得

$$
\partial_\gamma A_\beta+A_\gamma A_\beta
=\partial_\beta A_\gamma+A_\beta A_\gamma .
$$

**左上 $2\times2$ 块，Gauss 方程**　保留原页 35 的相减次序，用 $\mathcal R_{\beta\gamma}$ 指这整块。

$$
\mathcal R_{\beta\gamma}
=\partial_\gamma C_\beta-\partial_\beta C_\gamma
 +C_\gamma C_\beta-C_\beta C_\gamma
=P_\gamma q_\beta^T-P_\beta q_\gamma^T .
$$

**例，展开 $(1,1)$ 元**　$(\beta,\gamma)$ 固定求导顺序，$(\delta,\alpha)$ 是曲率矩阵的行列。第 36 页令 $\delta=\alpha=1$，即取第一列沿 $r_1$ 的分量。

$$
\begin{aligned}
(\mathcal R_{\beta\gamma})^1{}_1
&=\partial_\gamma\Gamma^1_{1\beta}-\partial_\beta\Gamma^1_{1\gamma}
+\sum_\eta\Gamma^1_{\eta\gamma}\Gamma^\eta_{1\beta}
-\sum_\eta\Gamma^1_{\eta\beta}\Gamma^\eta_{1\gamma}\\
&=\partial_\gamma\Gamma^1_{1\beta}-\partial_\beta\Gamma^1_{1\gamma}
+\Gamma^1_{1\gamma}\Gamma^1_{1\beta}+\Gamma^1_{2\gamma}\Gamma^2_{1\beta}
-\Gamma^1_{1\beta}\Gamma^1_{1\gamma}-\Gamma^1_{2\beta}\Gamma^2_{1\gamma}\\
&=(P_\gamma q_\beta^T)_{11}-(P_\beta q_\gamma^T)_{11}
=b^1{}_\gamma b_{1\beta}-b^1{}_\beta b_{1\gamma}.
\end{aligned}
$$

原稿把此元记成 $R^1{}_{1\beta\gamma}$。下降第一个指标就是左乘 $G$。第 36 页右下到 37 页左边的断式接为

$$
\sum_{\eta=1}^2g_{1\eta}(\mathcal R_{\beta\gamma})^\eta{}_1
=b_{1\gamma}b_{1\beta}-b_{1\beta}b_{1\gamma}=0.
$$

<span style="color:#1565c0">〔订正与符号约定〕第 36 页导数项有 $F^1_{1\beta}$ 与 $\Gamma^1_{2\gamma}$，由所取矩阵位置须为 $\Gamma^1_{1\beta},\Gamma^1_{1\gamma}$。首次降指标写作 $g^{1\eta}$，下方已改成 $g_{1\eta}$。该页末注“反一下”，第 27 页又指定 $R_{1212}=b_{11}b_{22}-b_{12}^2$。要使二者一致，在以下四下标记法中把最后两位按实际求导次序排成 $\gamma,\beta$，即</span>

$$
\color{#1565c0}
R_{\delta\alpha\gamma\beta}
:=(G\mathcal R_{\beta\gamma})_{\delta\alpha}
=b_{\delta\gamma}b_{\alpha\beta}-b_{\delta\beta}b_{\alpha\gamma},
\qquad
R_{1212}=b_{11}b_{22}-b_{12}^2 .
$$

<span style="color:#1565c0">〔补证，左下块〕直接取分块等式的最后一行前两列，得 $\partial_\gamma q_\beta^T+q_\gamma^T C_\beta=\partial_\beta q_\gamma^T+q_\beta^T C_\gamma$。按列展开即 Codazzi 方程，利用 $\Gamma^\eta_{\beta\gamma}=\Gamma^\eta_{\gamma\beta}$ 还可写成协变导数的对称性。</span>

$$
\color{#1565c0}
\partial_\gamma b_{\alpha\beta}-\partial_\beta b_{\alpha\gamma}
=b_{\eta\beta}\Gamma^\eta_{\alpha\gamma}
 -b_{\eta\gamma}\Gamma^\eta_{\alpha\beta},
\qquad
\nabla_\gamma b_{\alpha\beta}=\nabla_\beta b_{\alpha\gamma}.
$$

<span style="color:#1565c0">〔补充〕右下块由 $q_\gamma^TG^{-1}q_\beta=q_\beta^TG^{-1}q_\gamma$ 自动成立。用 $\partial_\gamma G=C_\gamma^TG+GC_\gamma$ 对 $P_\beta=G^{-1}q_\beta$ 求导，右上块化回左下块的等式。至此已检查各块。</span>

<a id="dg-b06"></a>

### 为什么相容条件足够　两次常微分方程与一次检验

**原页 30 左中、37 右中下 → 38 左缘“步初值”及右栏**

先回忆线性系统 $dx_i/dt=\sum_{j=1}^n a_{ij}(t)x_j$ 的存在唯一性。第 30 页将“系数”与“解存在”用双箭头相连。第 37 页在一块曲面片上画了 $s,t$ 两族曲线，给定一个初值 $Y(t_0,s_0)=P_0$，求 $Y(t,s)\in\mathbb R^m$ 满足

$$
Y_t=A(t,s)Y,\qquad Y_s=B(t,s)Y.
$$

<span style="color:#1565c0">〔条件〕线性常微分方程的系数在区间上连续即可保证给定初值的解在该区间存在唯一。以下取足够小的矩形，$A,B$ 光滑。这里未知量为列向量，系数左乘，上一节的标架方程转置后正属此型。</span>

![先沿底边求解，再沿六条竖线用底边的值作初值](figures/b-transport.svg)

[原笔网格与初值，第 37 页右栏](../../work/notes-86e9d9c07ea94a6f/notes/DG/project/pages/p0037.png) · [原笔六向上箭头及验证步骤，第 38 页右栏](../../work/notes-86e9d9c07ea94a6f/notes/DG/project/pages/p0038.png)

1. 固定 $s=s_0$，解 $dY/dt=A(t,s_0)Y$，得到一行 $Y(t,s_0)$。原页 37 右下“用处是下”接 38 左缘“步初值”。
2. 对每个固定的 $t$，用 $Y(t,s_0)$ 作初值，解 $Y_s=B(t,s)Y$，得到矩形内的 $Y(t,s)$。
3. 验证两条方程。第二步已经保证 $Y_s=BY$ 处处成立。
4. $Y_t=AY$ 目前只在 $s=s_0$ 已知。取 $F(t,s)=Y_t-A(t,s)Y$，则 $F(t,s_0)=Y_t(t,s_0)-A(t,s_0)Y(t,s_0)=0$。
5. 用相容条件 $A_s-B_t+AB-BA=0$ 得 $F_s=BF$。
6. 该齐次方程有零解，按唯一性 $F$ 处处为零。原页强调“因为只给了一个初值，只能从 $s_0$ 开始！”

<span style="color:#1565c0">〔补算〕$F_s=B_tY+BY_t-A_sY-ABY=BF+(B_t+BA-A_s-AB)Y$。这也核回第 38 页复述第 5 步时写成 $E_s=QS,\ E_s(t,s_0)=0$ 的两处记号。初值给的是误差本身为零。相容条件是使任意初值都可解的条件，单个零解不能反推矩阵恒等式。</span>

<span style="color:#1565c0">〔补证，回到曲面唯一性定理〕给定光滑正定 $G$ 和对称 $B$，满足以上 Gauss、Codazzi 方程。在基点选 $F_0$ 使 $F_0^TF_0=\operatorname{diag}(G_0,1)$。按上述方法唯一解出标架。$F^TF$ 和 $\operatorname{diag}(G,1)$ 均满足 $\partial_\beta H=A_\beta^TH+HA_\beta$ 且初值相同，因此标架保持指定内积。因 $b,\Gamma$ 的下标对称，$\partial_2r_1=\partial_1r_2$，再积分 $dr=r_1du^1+r_2du^2$ 得局部浸入。改变基点位置给平移，改变初标架给正交变换，故曲面局部唯一到刚体运动。</span>
