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
