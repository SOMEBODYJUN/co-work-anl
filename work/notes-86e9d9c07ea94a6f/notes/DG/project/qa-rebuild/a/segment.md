## A1　怎样判断两条曲线只是摆放方式不同

**原图定位**　第 1 页左上第 ①② 项、右上两条引理及证明，左中第 ③ 项及右中证明栏。第 2 页左中、下的两幅标架图将在 A3 接着使用。

原页写「等距变换群仅有平移、反射」「刚体变换不允许做反射」，旁有疑问「等距群里无行列式」。第一个问题是哪些变换保距离，第二个问题是哪些还保定向。

<span style="color:#1565C0">【订正】平移和超平面反射可以**生成**全部欧氏等距变换。例如旋转可以由两次反射复合得到。一般仿射映射没有直接作为一个方阵的行列式，判定定向看其线性部分。下文按原页约定把保定向的等距变换称为刚体运动，即允许偶数次反射的合成。</span>

**引理 1**　若 $f:\mathbb R^n\to\mathbb R^n$ 保距离，则 $f(x)=Ax+b$，$A\in O(n)$，即 $A^TA=I$。取 $b=f(0)$，$g=f-b$，则 $g(0)=0$，$\|g(x)\|=\|x\|$，$\|g(x)-g(y)\|=\|x-y\|$。把平方展开，

$$
2g(x)\cdot g(y)=\|x\|^2+\|y\|^2-\|x-y\|^2=2x\cdot y.
$$

<span style="color:#1565C0">【续证】标准基的像 $g(e_i)$ 两两正交且模为 1，构成一组基。由 $g(x)\cdot g(e_i)=x_i$ 得 $g(x)=\sum_i x_i g(e_i)$。以这些像为列排出 $A$ 就得到结论。反向代入也立即验证保距。</span>

**引理 2**　每个 $A\in O(n)$ 都可以写成关于过原点超平面的反射的乘积。

<span style="color:#1565C0">【补证】若 $Ae_1\ne e_1$，令 $w=Ae_1-e_1$，取 $H(x)=x-2(w\cdot x)w/\|w\|^2$。由 $2w\cdot Ae_1=\|w\|^2$ 知 $HAe_1=e_1$。若本来相等，取 $H=I$。此时 $HA$ 在 $e_1^\perp$ 上仍正交，降一维递推，每一步的反射都可延拓为固定先前基向量的反射。最后利用 $H^{-1}=H$ 还原 $A$。一次反射的行列式为 $-1$，故 $\det A$ 就记录了奇偶性。</span>

**运动有几个自由度**　在 $E^3$ 中，旋转轴方向用两个参数，转角用一个，故 $SO(3)$ 为三维。再加位置的三个参数，得到六个。用六维空间里的一条曲线记三维曲线及其标架，看似有冗余，恰好可以把位置变化与方向变化分开。

**沿曲线求导的工具**　设 $a,b,c$ 为可微向量函数，$(a,b,c)=(a\times b)\cdot c$。原页红圈 ③ 中的三条乘法法则为

$$
\begin{aligned}
(a\cdot b)'&=a'\cdot b+a\cdot b',\\
(a\times b)'&=a'\times b+a\times b',\\
(a,b,c)'&=(a',b,c)+(a,b',c)+(a,b,c').
\end{aligned}
$$

原页还问 $\|a\|=C\iff a'\cdot a=0$，方向不变 $\iff a'\times a=0$。<span style="color:red">【原待填】右中「证明」下留白。</span>

<span style="color:#1565C0">【补证】在连通参数区间，$(\|a\|^2)'=2a'\cdot a$ 给出第一条。第二条要求 $a$ 处处非零。写 $a=\rho u$，$\rho=\|a\|$，$\|u\|=1$。则 $a'\times a=\rho^2u'\times u$，而 $u'\perp u$。叉积为零等价于 $u'=0$，即单位方向固定。若允许经过零点，$a(t)=te_1$ 可在零点两侧反向。</span>

## A2　把参数换成沿曲线走过的距离

**原图定位**　第 1 页左下第 ④ 项至第 2 页左上。下列四组草算在第 2 页右栏，原有蓝、黑两种笔迹和重复编号，按各自给定的数据分别处理。

曲线可以用参数或隐式方程表示。同一条曲线的参数不唯一，可以选有几何意义的弧长，也可以用任意参数定义几何量，再验证它不依赖于参数。<span style="color:#1565C0">【订正】第 1 页「再验证不依赖于几何量」的被排除项应为参数的选择。</span>

正则条件是 $r'(t)\ne0$。例如 $r(t)=(t^3,t^2)$ 在 $0$ 处两分量的导数同时为零。<span style="color:#1565C0">【看图】消元得 $x^2=y^3$，左右两支在原点共享竖直切线。由 $(-|t|^3,t^2)$ 走入，沿 $(|t|^3,t^2)$ 走出，单位切向量的两个单侧极限反向。</span>

$$
L=\int_a^b\|r'(t)\|\,dt,\qquad s(t)=\int_a^t\|r'(u)\|\,du,\qquad \frac{ds}{dt}=\|r'(t)\|=v(t)>0.
$$

<span style="color:#1565C0">【换元证明】若 $t=\phi(q)$，则 $\|(r\circ\phi)'(q)\|=v(\phi(q))|\phi'(q)|$。保向时直接换元，反向时绝对值与积分上下限的倒置抵消，故总长相同。由链式法则 $\|dr/ds\|=1$。反过来速度恒为 1 的参数与同向弧长只差起点常数。这就是原页蓝笔的判据。</span>

![第 1 页的尖点及第 2 页的双曲线与参数点](figures/a-cusp-conic.svg)

**右上蓝笔 (1)　只给速度向量，怎样求切向量**

$$
r'(t)=(-3\cos^2t\sin t,\ 3\sin^2t\cos t,\ -2\sin2t),\qquad T=\frac{r'}{\|r'\|}.
$$

<span style="color:#1565C0">【解】提出 $\sin t\cos t$ 后，余向量为 $(-3\cos t,3\sin t,-4)$，模为 5。因此 $v=5|\sin t\cos t|$，$T=\operatorname{sgn}(\sin t\cos t)(-3\cos t,3\sin t,-4)/5$。在 $t\in(\pi/2)\mathbb Z$ 处速度为零，不能相除。</span>

**右中蓝笔 3　双曲柱面上的空间曲线**　原图的右支为 $x=a\cosh t,\ y=b\sinh t$。图上从原点引向右上点的连线、顶点处竖线和横竖投影分别提示点的位置及两坐标。令 $t=z/a$，

$$
r(z)=\left(a\cosh\frac za,\ b\sinh\frac za,\ z\right),\quad S=\int_a^z\|r'(t)\|\,dt.
$$

原稿接写 $\int_a^z\sqrt{\sinh^2(z/a)+\cosh^2(z/a)+1^2}$，没有写微分。

<span style="color:#1565C0">【订正】按半轴 $a,b>0$，第二分量求导需乘 $b/a$，积分内改用哑变量 $t$。漏掉该系数的速度式仅在 $a=b$ 时成立。由 $\cosh^2u-\sinh^2u=1$，得到</span>

$$
\color{#1565C0}
\begin{aligned}
r'(t)&=\big(\sinh(t/a),(b/a)\cosh(t/a),1\big),\\
S&=\int_a^z\sqrt{1+b^2/a^2}\cosh(t/a)\,dt
=\sqrt{a^2+b^2}\,[\sinh(z/a)-\sinh1].
\end{aligned}
$$

<span style="color:#1565C0">【条件】上式是以 $z=a$ 为零点的有向弧长。若问两点间沿曲线走过的长度，取 $|S|$。</span>

**右中下两个 (2) 与小字 2**　另一行写 $S=\int_a^{z_0}\sqrt{z^2+1}\,dz$，其下另有 $(2)\ S=\int_a^{z_0}\|r'(t)\|\,dt$。<span style="color:#1565C0">【解】若后一式的速度为前一式的被积函数，则 $S=\tfrac12[z\sqrt{1+z^2}+\operatorname{arsinh}z]_a^{z_0}$。这个速度不能由上面的双曲柱面例子直接推出。</span>

黑笔 (2) 两行右括号外各有一道竖笔，依次写 $(3-3t^2,t,3+3t^2)$ 和 $(-6t,6,6t)$。

<span style="color:#1565C0">【核算】若两行为相邻两阶导数，按第一行求导得到 $(-6t,1,6t)$。若第二行正确，第一行中项可取 $6t+C$。尤其 $C=0$ 且第一行为速度时，模为 $3(1+t^2)$，从 0 起算的弧长为 $3t+t^3$。照抄中项 $t$ 时模则为 $\sqrt{18+ t^2+18t^4}$。原页未给完整题干，两读法不能混用。</span>

**右下 (4)**　「$x(s),y(s),z(s)$ 代入求解」，括号列 $s=0\Rightarrow(2,2,1)$ 与 $\|r'(s)\|=1$。

<span style="color:#1565C0">【解】这两项只确定起点和速度大小。取任意连续单位向量场 $T(s)$，则 $r(s)=(2,2,1)+\int_0^s T(u)\,du$ 都满足。例如 $T=(1,0,0)$ 给直线，$T=(\cos s,\sin s,0)$ 给圆。若要选出一条特定曲线，还需原题中的轨迹或方向条件。</span>

## A3　把标架的变化读成曲率和挠率

**原图定位**　第 1 页左上两处三脚架，第 2 页左栏三图及空公式，第 3 页左栏推导与右栏红圈，第 4 页左上标架法和红笔计算、右上证明，第 5 页左下标准展开图。

在正则空间曲线曲率非零的区间，按弧长 $s$ 置

$$
\alpha=T=\frac{dr}{ds},\qquad
\beta=N=\frac{\alpha'}{\|\alpha'\|},\qquad
\gamma=B=\alpha\times\beta.
$$

这给出 Frenet 标架 $\{r;\alpha,\beta,\gamma\}$。第 3 页右栏红圈把三个叉积循环排列，另两式为 $\beta\times\gamma=\alpha,\ \gamma\times\alpha=\beta$。

![空间螺线两处标架、密切平面与标架曲线的两个分量](figures/a-frame.svg)

**如何读第 2 页的双向箭头与内外框**　由同一个 $s$ 同时追踪点 $r(s)$ 和三根向量。把三根向量逐行排成 $A$。原图把「曲线＋Frenet 标架」对应到「$E^6$ 刚体运动群」的一条曲线上，大框内标「正交矩阵群」，框旁标 $E^3$，切向量分成 $\alpha$ 与 $dA/ds$ 两支。<span style="color:#1565C0">【说明】这里的 6 表示自由度。标架位置和定向的取值空间是 $\mathbb R^3\times SO(3)$，带刚体运动的复合法则时为 $SE(3)$。投回位置可恢复原曲线。任意一条标架空间曲线要满足下述微分关系，才是 Frenet 标架的轨迹。</span>

**为什么只剩两个系数**　第 4 页把活动标架法分三步，先在标架空间描述运动，再把群作用在切空间里线性化，最后从导数取出外在几何量 $k,\tau$。由 $A^TA=I$，第 3 页写出 $A'A^T+(A^T)'A=0$。

<span style="color:#1565C0">【订正】这里混用了两个乘法次序。为对应原页 $A'=\Lambda A$，对 $AA^T=I$ 求导得到 $A'A^T+A(A')^T=0$。故 $\Lambda=A'A^T=-\Lambda^T$。若先选坐标使 $A(0)=I$，则 $A'(0)I+A'(0)^T=0$。在一般点反对称的是 $A'A^T$，不能直接断言 $A'$ 反对称。</span>

$$
\Lambda=\begin{pmatrix}0&a&b\\-a&0&c\\-b&-c&0\end{pmatrix},\qquad
\alpha'=a\beta+b\gamma.
$$

原页用双横线强调 $s$。由 $\alpha'=\|\alpha'\|\beta$ 知 $a=k=\|\alpha'\|,\ b=0$。置 $c=\tau$。第 3 页接着写成 $\bigl(\begin{smallmatrix}0&k&0\\k&0&\tau\\0&-\tau&0\end{smallmatrix}\bigr)$。<span style="color:red">【原待填】第 2 页左栏 $d(\alpha,\beta,\gamma)^T/ds$ 的右端。</span>

<span style="color:#1565C0">【订正并补全】原矩阵第二行第一项缺负号。由 $(\alpha\cdot\beta)'=0$ 得 $\alpha\cdot\beta'=-k$。采用上述三向量按行排列及右手定向时，完整公式为</span>

$$
\color{#1565C0}
\frac d{ds}\begin{pmatrix}\alpha\\\beta\\\gamma\end{pmatrix}
=
\begin{pmatrix}0&k&0\\-k&0&\tau\\0&-\tau&0\end{pmatrix}
\begin{pmatrix}\alpha\\\beta\\\gamma\end{pmatrix}.
$$

$k$ 是切向量每单位弧长的转速，$\alpha,\beta$ 所张的平面平移到 $r$ 处即密切平面。挠率描述曲线偏离平面的方式，$\gamma'=-\tau\beta$。<span style="color:#1565C0">【辨号】$\|\gamma'\|=|\tau|$，$\tau=-\gamma'\cdot\beta$ 保留了方向。若 $\tau\equiv0$，则 $\gamma$ 固定，$(r\cdot\gamma)'=0$，故整段在同一平面内。弧长不依赖参数，$k,\tau$ 也与参数选择无关。反射改变挠率符号，见 A5。</span>

### A3.1　一般参数的计算公式

下文圆点代表 $d/dt$，撇号暂留给 $d/ds$。第 4 页左上红笔写 $r'(s)=r'(t)/\|r'(t)\|$，$ds/dt=|r'(t)|=$，另有 $((r'(t))^2)'=2r'(t)\cdot r''(t)=(\|r'(t)\|^2)'$。右上从 $ds=\|r'(t)\|dt$ 出发，写 $\alpha'=r'/\|r'\|=$。

<span style="color:#1565C0">【订正】末式右端是 $\alpha$ 本身。红笔平方求导的末项应为 $2v\dot v$。把两个等号后未写完的换元和投影接上，$v=ds/dt=\|\dot r\|$，$\dot v=\dot r\cdot\ddot r/v$，从而</span>

$$
\color{#1565C0}
\dot\alpha=\frac{\ddot r}{v}-\frac{\dot v}{v^2}\dot r
=\frac{\ddot r_\perp}{v},\qquad
\ddot r_\perp=\ddot r-(\ddot r\cdot\alpha)\alpha.
$$

由 $\|\dot r\times\ddot r\|=v\|\ddot r_\perp\|$，原页右上得到

$$
k=\frac{\|\dot\alpha\|}{v}=\frac{\|\dot r\times\ddot r\|}{v^3}.
$$

<span style="color:#1565C0">【补推挠率】对 $C^3$ 曲线在 $k>0$ 处，由 $\dot r=v\alpha$，$\ddot r=\dot v\alpha+v^2k\beta$ 得 $\dot r\times\ddot r=v^3k\gamma$。再求一次导数，只有 $v^2k\dot\beta$ 有 $\gamma$ 分量，它是 $v^3k\tau\gamma$。取点积消去其余项，得</span>

$$
\color{#1565C0}
\tau=\frac{(\dot r,\ddot r,\dddot r)}{\|\dot r\times\ddot r\|^2}.
$$

### A3.2　第 5 页的「Frenet＋泰勒展开」

原图在曲线上一点画出三箭，旁写「以…为…」。<span style="color:#1565C0">【补全】以 $r(s_0)$ 为原点，以该点的 $(\alpha,\beta,\gamma)$ 为坐标基。$r'=\alpha,\ r''=k\beta,\ r'''=-k^2\alpha+k'\beta+k\tau\gamma$。对 $C^3$ 曲线取 $h=s-s_0$，系数均在 $s_0$ 计算，则</span>

$$
\color{#1565C0}
r(s_0+h)-r(s_0)=
\left(h-\frac{k^2h^3}6\right)\alpha+
\left(\frac{kh^2}2+\frac{k'h^3}6\right)\beta+
\frac{k\tau h^3}6\gamma+o(h^3).
$$

<span style="color:#1565C0">【读图】切线给一阶方向，密切平面容纳前两阶。三阶项的副法向分量第一次把挠率显出来。</span>

## A4　由曲率和挠率重建曲线

**原图定位**　第 4 页左中下的基本定理与右中「剥离坐标」，第 5 页左栏的守恒量例与螺旋图，第 6 页左上的平面曲线公式。

**曲线论基本定理**　给定 $s\in(a,b)$ 上的 $k(s)>0,\tau(s)$，在刚体运动下存在唯一的弧长参数曲线。<span style="color:#1565C0">【条件】若要求 $C^3$ 曲线，可取 $k\in C^1,\tau\in C^0$。先指定一个起点与正定向标准正交标架，得到确定的解。</span>

取 $s_0\in(a,b)$，设 $r(s_0)=r^0,\ e_i(s_0)=e_i^0$，其中 $e_i^0\cdot e_j^0=\delta_{ij}$，$(e_1^0,e_2^0,e_3^0)=1$。以 A3 的反对称矩阵为 $(a_{ij})$，解

$$
\frac{dr}{ds}=e_1,\qquad \frac{de_i}{ds}=\sum_{j=1}^3 a_{ij}e_j.
$$

令 $g_{ij}=e_i\cdot e_j-\delta_{ij}$。原页要求证明它们满足线性齐次方程，再由解的唯一性推出 $g_{ij}\equiv0$。

<span style="color:#1565C0">【补证】直接求导，常数项 $a_{ij}+a_{ji}$ 消去，得到 $g'_{ij}=\sum_\ell(a_{i\ell}g_{\ell j}+a_{j\ell}g_{i\ell})$，初值全为零。于是标架始终正交，行列式只能为 $\pm1$，由连续性始终为 1。积分 $r=r^0+\int_{s_0}^s e_1(u)\,du$ 即得单位速曲线，$k>0$ 保证其主法向恰为 $e_2$，从而曲率和挠率确为给定函数。</span>

**另一种唯一性证明**　若 $r_1(s),r_2(s)$ 满足 $k_1=k_2,\ \tau_1=\tau_2$，则存在刚体运动 $G$ 使 $r_1(s)=G(r_2(s))$。先按原页在 $s=0$ 处用 $G$ 对齐 $C_2$ 与 $C_1$ 两标架及两点，再考察 $f=(C_1-C_2)^2,\ g=(r_1-r_2)^2$。

<span style="color:#1565C0">【补证】可平移弧长原点使 $s_0=0$。对齐后记行标架差为 $D=C_1-C_2$，则 $D'=\Lambda D$，$f=\operatorname{tr}(D^TD)$。所以 $f'=\operatorname{tr}[D^T(\Lambda^T+\Lambda)D]=0$。由 $f(0)=0$，处处 $D=0$。再由 $g'=2(r_1-r_2)\cdot(e_{11}-e_{21})=0$ 得 $g\equiv0$。其中 $e_{i1}$ 指第 $i$ 条曲线的单位切向量。</span>

**第 5 页旁例　常微分方程的守恒量**　沿解 $u(x)$，若 $d f(u,u',\ldots)/dx=0$，则 $f=C$，不随 $x$ 改变。原页举能量、动量，配有 $x(t)$ 朝右的直线箭头。保守力一例写成 $m\,d x^2/dt^2=F$，一旁写 $F=-dV/dt$，后有 $m\,du/dt+dV/dx=0$，$V$ 旁注「势能」。

<span style="color:#1565C0">【订正与推导】取位置 $x$ 和速率带符号的速度 $u=dx/dt$，势能 $V=V(x)$。牛顿方程为 $m\,d^2x/dt^2=F=-dV/dx$，对位置求导才给力。乘以 $u$ 得 $mu\,du/dt+u\,dV/dx=0$，即 $d(\tfrac12mu^2)/dt+dV/dt=0$。故 $E=\tfrac12mu^2+V$ 守恒。动量 $mu$ 在合力为零时守恒。标架方程中保持不变的则是各内积。</span>

### A4.1　平面曲线只需一个有符号曲率

第 6 页左上以 $k_r$ 记有符号曲率，笛卡尔式原写 $(x'y''-x''y')/(x'+y')^{3/2}$。<span style="color:#1565C0">【订正】两处一阶导数都要平方。一般参数下分母是速度的三次方。取逆时针为正，极坐标式中 $r$ 表极径，导数改对极角 $\theta$ 求。</span>

$$
\color{#1565C0}
k_r(t)=\frac{x'y''-x''y'}{(x'^2+y'^2)^{3/2}},\qquad
k_r(\theta)=\frac{r^2+2(r')^2-rr''}{(r^2+(r')^2)^{3/2}}.
$$

<span style="color:#1565C0">【推导】写 $T=(\cos\vartheta,\sin\vartheta)$，$\beta_r=(-\sin\vartheta,\cos\vartheta)$ 是左法向。$dT/ds=(d\vartheta/ds)\beta_r$。对位置向量 $p$ 有 $\det(p',p'')=v^3d\vartheta/ds$。极坐标中 $p'=r'e_r+re_\theta$，$p''=(r''-r)e_r+2r'e_\theta$，代入行列式即得第二式。</span>

原页用 $\theta$ 兼记切线角，写 $x'(\theta)=\cos\theta(s)$、$y'(\theta)=\sin\theta(s)$ 以及 $d\theta/ds=k_r(s)$，旁注「积分得曲线方程」。

<span style="color:#1565C0">【订正并积分】左边的导数应对弧长 $s$ 求。将切线角改记 $\vartheta$，先求 $\vartheta(s)=\vartheta_0+\int_{s_0}^s k_r(u)\,du$，再求 $(x,y)(s)=p_0+\int_{s_0}^s(\cos\vartheta(u),\sin\vartheta(u))\,du$。</span>

**能否弧长有限而曲率无上界**　第 5 页左下写 $k=1/s,\ 0<s<1$，配一条卷向中心的螺旋。

<span style="color:#1565C0">【解】选 $k_r=1/s$，则可取 $\vartheta=\log s$。上一式积分后取极限点为原点，得到</span>

$$
\color{#1565C0}
p(s)=\frac s2\big(\cos\log s+\sin\log s,\ \sin\log s-\cos\log s\big).
$$

<span style="color:#1565C0">【验证】$p'=(\cos\log s,\sin\log s)$，总长 $\int_0^1 1\,ds=1$，而 $k=1/s\to\infty$。半径 $s/\sqrt2$ 趋零，极角 $\log s-\pi/4$ 趋向负无穷。卷绕无穷多圈与有限弧长相容。</span>

![曲率为 1/s 的螺旋及其放大的内圈](figures/a-log-spiral.svg)

## A5　两条曲线参数不同，如何找出对应点与刚体运动

**原图定位**　第 4 页右下接第 5 页右上，随后是第 5 页右中下到第 6 页右栏的算例，第 7 页右上收尾。第 7 页左栏及右中下留白。

**先统一弧长**　若 $r_1(t),r_2(u)$ 有参数对应 $u=\lambda(t)$，且

$$
s_1(t)=s_2(\lambda(t)),\qquad
k_1(t)=k_2(\lambda(t)),\qquad
\tau_1(t)=\tau_2(\lambda(t)),
$$

则有刚体运动 $M$ 使 $r_2(\lambda(t))=M(r_1(t))$。原页取 $s_1(t)=\int_0^t\|r'_1(x)\|dx$。由 $s_1'=\|r'_1\|>0$，局部有逆函数 $t=t_1(s)$，$s_1\circ t_1=\mathrm{id}$。同理 $u=u_2(\tilde s)$。写 $\tilde r_1=r_1\circ t_1,\ \tilde r_2=r_2\circ u_2$。

<span style="color:#1565C0">【接上第 5 页首行】$\tilde s=s_2\circ\lambda(t)=s$ 意味着 $u_2(s)=\lambda(t_1(s))$。故 $\tilde k_1(s)=k_1(t_1(s))=k_2(u_2(s))=\tilde k_2(s)$，挠率同理。由 A4 即得。这里的弧长等式已把起点与行进方向对齐。</span>

**再允许换起点、反向及反射**　原页一般问题为 $r_1:I\to\mathbb R^n,\ r_2:J\to\mathbb R^n$，求 $\phi,\ A\in O(n),\ b$ 使 $r_2(\phi(t))=Ar_1(t)+b$。记 $v_i(t)=\|r_i'(t)\|,\ s_i(t)=\int_{t_{i,0}}^t v_i(u)\,du$，$t_i=s_i^{-1}$，$\chi_i(s)=r_i(t_i(s))$。原页在 $\chi_2(s)=A\chi_1(\operatorname{sign}(\det J\phi)s+c)+b$ 下面给出求 $k_i,\tau_i$ 再换为弧长函数的办法，挠率一行左右均写成 $\tilde\tau_1$。

<span style="color:#1565C0">【订正】设参数变换为区间上的微分同胚，$\varepsilon=\operatorname{sgn}\phi'$，$\delta=\det A$。微分后取模得 $v_2(\phi)|\phi'|=v_1$，所以 $s_1=\varepsilon s_2+c$。用一对对应点 $s_1^*,s_2^*$ 定出 $c=s_1^*-\varepsilon s_2^*$。对于三维且 $k>0$ 的曲线，应比较不同下标</span>

$$
\color{#1565C0}
\tilde k_2(s)=\tilde k_1(\varepsilon s+c),\qquad
\tilde\tau_2(s)=\delta\,\tilde\tau_1(\varepsilon s+c).
$$

<span style="color:#1565C0">【理由】反向使一、三阶导数同时反号，混合积不变。正交变换使混合积乘 $\delta$。起点、方向、行列式及定义域都匹配后，必要时先作一次固定反射，再用 A4。上述两个量足以判定的论证限于三维。</span>

### A5.1　原例从两组坐标算回 $A,b,\phi$

第 5 页右下给 $r_1(t)=(\cos t,\sin t,t^2)$，$g(u)=u+\sin u$。将原来的三行坐标写齐，记 $q=g(u)$，

$$
r_2(u)=
\begin{pmatrix}
\frac{\sqrt3}2\cos q-\frac{\sqrt2}4\sin q+\frac{\sqrt2}4q^2+2\\
\frac12\cos q+\frac{\sqrt6}4\sin q-\frac{\sqrt6}4 q^2-1\\
\frac{\sqrt2}2\sin q+\frac{\sqrt2}2q^2+3
\end{pmatrix}.
$$

**求不变量**　$r_1'=(-\sin t,\cos t,2t)$，$r_1''=(-\cos t,-\sin t,2)$，$r_1'''=(\sin t,-\cos t,0)$。于是 $v_1=\sqrt{1+4t^2}$，$\|r_1'\times r_1''\|^2=4t^2+5$，

$$
k_1(t)=\frac{\sqrt{4t^2+5}}{(1+4t^2)^{3/2}},\qquad
\tau_1(t)=\frac{(r_1',r_1'',r_1''')}{\|r_1'\times r_1''\|^2}=\frac{2t}{4t^2+5}.
$$

因 $g'(u)=1+\cos u$，有 $v_2=g'\sqrt{1+4q^2}$，$k_2(u)=\sqrt{4q^2+5}/(1+4q^2)^{3/2}$，$\tau_2(u)=2q/(4q^2+5)$。

<span style="color:#1565C0">【条件】这两条曲率、挠率表达式按正则参数推导，只在 $u\ne(2j+1)\pi$ 时直接成立。各坐标对 $\cos q,\sin q,q^2$ 的三个系数列正交归一且正定向，所以正则段可直接套用换参公式。</span>

**求对应点**　原页先写 $\tau_2(\phi(t))=\det(A)\tau_1(t)$，取行列式为 1，随后由挠率相等跳到红星标记的 $g(\phi(t))=t$。

<span style="color:#1565C0">【补足红星处的理由】记 $z=g(\phi(t))$。单用挠率相等只得 $(z-t)(5-4zt)=0$。还要用 $k_1$ 随 $t^2$ 严格递减，故 $z^2=t^2$。结合挠率符号才能得 $z=t$，包括 $t=0$。于是 $\phi=g^{-1}$，$g(\phi(0))=0$ 给出 $\phi(0)=0$，$\phi'(t)=1/(1+\cos\phi(t))$。$g$ 在全实轴严格递增，但逆函数在奇数倍 $\pi$ 处不可微。若允许反射，则 $z=-t$、$\phi=g^{-1}(-t)$ 和下式的 $A\operatorname{diag}(1,-1,1)$ 也给出一解。</span>

**由初始标架恢复矩阵**　$r_1'(0)=(0,1,0)$，$r_1''(0)=(-1,0,2)$，叉积为 $(2,0,1)$。所以

$$
T_1=(0,1,0),\quad B_1=\frac{(2,0,1)}{\sqrt5},\quad N_1=\frac{(-1,0,2)}{\sqrt5}.
$$

第 6 页右下写 $r_2'(0)=(-\sqrt6/2,\sqrt6/2,\sqrt2)$。<span style="color:#1565C0">【订正】由 $g(0)=0,\ g'(0)=2$，第一项应为 $-\sqrt2/2$，故 $r_2'(0)=(-\sqrt2/2,\sqrt6/2,\sqrt2)$，模为 2，与原页下一行的 $T_2$ 相合。</span>

$$
T_2=\left(-\frac{\sqrt2}4,\frac{\sqrt6}4,\frac{\sqrt2}2\right),\quad
B_2=\frac{(2\sqrt2+8\sqrt3,\,8-2\sqrt6,\,4\sqrt2)}{8\sqrt5},\quad N_2=B_2\times T_2.
$$

这里按原页改用**列**标架 $E_i=(T_i,N_i,B_i)$。第 7 页右上接 $E_2=AE_1$，$A=E_2E_1^{-1}$，$b=r_2(\phi(0))-Ar_1(0)=(2,-1,3)$。

<span style="color:#1565C0">【算完并验回】$E_1^{-1}=E_1^T$，相乘得到</span>

$$
\color{#1565C0}
A=\begin{pmatrix}
\sqrt3/2&-\sqrt2/4&\sqrt2/4\\
1/2&\sqrt6/4&-\sqrt6/4\\
0&\sqrt2/2&\sqrt2/2
\end{pmatrix}.
$$

<span style="color:#1565C0">【核验】$A^TA=I,\ \det A=1$，将 $q=g(\phi(t))=t$ 代回三行坐标，恰有 $r_2(\phi(t))=Ar_1(t)+b$。</span>
