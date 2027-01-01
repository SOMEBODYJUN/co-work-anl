# DG-A 物理页 8–14 保真转写（continuation）

- 运行：`notes-86e9d9c07ea94a6f`
- 读图方式：原 PDF `input/pdf/微分几何.pdf`，物理页 7–15 作为边界参照；页 8–10 逐页四分区复核，页 11–14 使用 600 dpi 原页与四分区裁图复核。
- 原则：黑/蓝/红字按原图保留。原板书中的代数或记号错误不在本稿暗改。`[疑]` 是字形或遮挡导致的未决读法，`[待证]` 是原图红字等待或跨页未完。

## 第 8 页

### 左栏：曲面论

1. **参数化**：
   \[
   r=(x(u,v),y(u,v),z(u,v)).
   \]
2. **曲纹坐标**：固定 \((u_0,v_0)\)，图中先画平面直线网格，再画曲面上的弯曲坐标网格。
3. **正则性**：图中标出 \(r_u,r_v\)，条件为
   \[
   r_u\times r_v\ne0.
   \]
4. **参数变换**：变换至少三次可微，
   \[
   F:\quad u=u(\tilde u,\tilde v),\qquad v=v(\tilde u,\tilde v),
   \]
   且 \(|dF|\ne0\)，因此
   \[
   r_{\tilde u}\times r_{\tilde v}\ne0.
   \]
5. **定向**：每个参数化给出 \(r_u\times r_v\)。两张图表重叠时，图中写
   \[
   \frac{\partial(u_1,v_1)}{\partial(u_2,v_2)}>0.
   \]
6. **圆周流形例**：图中给两个坐标域 \((0,2\pi)\) 与 \((-\pi,\pi)\)，配以圆的局部坐标图。

### 右栏：微分与切向量

标题为“微分：是向量 \(\overset J\longrightarrow\) 向量”。

给定 \(F:M\to N\)、\(p\in M\)、\(v\in T_pM\)，取
\[
\gamma(0)=p,\qquad \gamma'(0)=v,
\]
并写
\[
 dF_p(v)=\left.\frac d{dt}\right|_{0}F(\gamma(t))=\ [待证，原图红笔停在等号后].
\]
旁图从 \(v\) 指向 \(dF_p(v)\)，并在像空间标出曲线切向量。

对 \(F:\mathbb R^n\to\mathbb R^m\)，原图写
\[
 dF_p(\vec h)=J_F(p)\quad [原图右端未写出 \(\vec h\)，保真保留].
\]
当 \(m=1\) 时，
\[
 df_p(h)=\nabla f(p)\cdot h.
\]

对参数面 \(r:U\subset\mathbb R^2\to\mathbb R^3\)，令 \(q=(u,v)\)、\(p=r(q)\)，图中列出
\[
 r_u=dr_q(\partial_u),\qquad r_v=dr_q(\partial_v),
\]
\[
 dr_q(a\partial_u+b\partial_v)=a r_u+b r_v,
\]
\[
 T_pS=\operatorname{Im}(dr_q)=\operatorname{span}\{r_u,r_v\}.
\]

参数变换一栏写
\[
 \phi:\bar U\to U,\qquad
 D\phi=\begin{pmatrix}u_{\bar u}&u_{\bar v}\\v_{\bar u}&v_{\bar v}\end{pmatrix},
\]
并以列向量形式示范
\[
 d\phi_q(\partial_{\bar u})=u_{\bar u}\partial_u+v_{\bar u}\partial_v.
\]

## 第 9 页

### 左栏：参数面上的曲线、切向量与对偶基

上部承接参数化与坐标变换，列出“球极坐标，正螺旋面”等例子。曲线有两种看法：

1. **内蕴坐标曲线**：
   \[
   u=u(t),\qquad v=v(t).
   \]
2. **外在曲线**：
   \[
   r=r(u(t),v(t)).
   \]

导数与微分写成
\[
 \frac{dr}{dt}=\frac{du}{dt}r_u+\frac{dv}{dt}r_v,
 \qquad dr=du\,r_u+dv\,r_v.
\]
图中说明把 \(du,dv\) 只看作坐标分量时，\(dr\) 与 \(\delta r\) 仍是不同的切向量。

“7. \(du\) 的含义”一节给出两种说明。第一种是在基 \((r_u,r_v)\) 下取坐标分量。第二种引入对偶基：
\[
 V=T_pS,\quad \{r_u,r_v\}\subset V,
\qquad V^*=T_pS^*,
\]
\[
 e_i^*(e_j)=\delta_{ij},
\qquad du=r_u^*,\quad dv=r_v^*.
\]
对一般基 \(e_i\)，图中写
\[
 u=\sum_i u_i e_i,
 \qquad e_i^*(u)=u_i,
 \qquad u=\sum_i e_i^*(u)e_i.
\]

### 右栏：换坐标的链式法则与函数微分

首先给出
\[
 d\phi_q(\partial_{\bar v})
 =u_{\bar v}\partial_u+v_{\bar v}\partial_v.
\]
令 \(\bar r=r\circ\phi\)，图中逐项写
\[
 r_{\bar u}=u_{\bar u}r_u+v_{\bar u}r_v,
\]
\[
 r_{\bar v}=u_{\bar v}r_v+v_{\bar v}r_v
 \quad [原图黑字两项均写成 }r_v\text{，这是板书中的笔误；红色矩阵给出的正确第一项应为 }r_u].
\]
红色矩阵行给出应有的系数排列，并写
\[
 r_{\bar u}\times r_{\bar v}
 =\det\!\begin{pmatrix}u_{\bar u}&u_{\bar v}\\v_{\bar u}&v_{\bar v}\end{pmatrix}
 (r_u\times r_v).
\]
旁注说明旧坐标/新坐标下的分量随雅可比变换。

对 \(f:S\to\mathbb R\)，写
\[
 df_p:T_pS\to\mathbb R.
\]
沿曲线 \(\gamma\) 的定义为
\[
 df_p(\gamma'(0))=\left.\frac d{dt}\right|_0 f(\gamma(t)).
\]
令 \(p=r(u,v)\)、\(\tilde f=f\circ r\)，若
\[
 X=a\,r_u+b\,r_v,
\]
则图中写
\[
 df_p(X)=d\tilde f_{(u,v)}(a,b)
 =\tilde f_u a+\tilde f_v b.
\]

蓝色例题：抛物面
\[
 S:\ z=x^2+y^2,\qquad f=z-x-y,
\]
要求最小值。先令
\[
 r(u,v)=(u,v,u^2+v^2),\qquad \tilde f=f\circ r,
\]
得
\[
 \tilde f_u=2u-1,\qquad \tilde f_v=2v-1,
\]
所以临界点为 \((u,v)=(\tfrac12,\tfrac12)\)。

## 第 10 页

### 左栏：导数、微分与坐标矩阵

承接对偶基，原图写
\[
 e_i^*(u)=u_i,\qquad u=\sum_i e_i^*(u)e_i.
\]
对切向量 \(X\)，
\[
 X=du(X)r_u+dv(X)r_v.
\]
板书句子为“导数是 \(J(\vec a)\)，而微分是像”〔语序按图记录，含义需结合右栏理解〕。

坐标微分例子先写
\[
 dy=y' dx,\qquad x=x(t),
\]
再写
\[
 y'\frac{dx}{dt}dt=dy.
\]
随后给出两种看法：一是矩阵乘法中的 \(y'(dx/dt)\)，二是把 \(dx,dy\) 当作坐标的一阶微分。

对 \(f:\mathbb R^n\to\mathbb R^m\)，板书有
\[
 J(f)=df,
 \qquad dy=df\,dx.
\]
图中用列向量说明基向量经矩阵映到像空间，并列出
\[
 x=x(\tilde x),\qquad y=y(\tilde y)
\]
作为坐标变换例子。

### 右栏：临界点、切平面与球面立体投影

抛物面例继续：
\[
 r(u,v)=(u,v,u^2+v^2),
\quad \tilde f=f(r(u,v)),
\quad \tilde f_u=2u-1,\quad \tilde f_v=2v-1,
\]
因此 \(d\tilde f=0\) 当且仅当 \(u=v=\tfrac12\)。旁注再次标明 \(du,dv\) 是对偶基的坐标分量。

切平面有两种写法。参数法为
\[
 (r_u\times r_v)\cdot(\vec x-\vec p)=0.
\]
隐式法若 \(S=\{F=0\}\)，则
\[
 T_pS=\ker dF_p,
 \qquad dF_p(\vec v)=\nabla F(p)\cdot\vec v=0.
\]

单位球面
\[
 S_1^2=\{x^2+y^2+z^2=1\}
\]
的两张立体投影参数化写为
\[
 r_N(u,v)=\left(\frac{2u}{u^2+v^2+1},\frac{2v}{u^2+v^2+1},
 \frac{u^2+v^2-1}{u^2+v^2+1}\right),
\]
其像漏掉北极 \((0,0,1)\)。另一个为
\[
 r_S(\xi,\eta)=\left(\frac{2\xi}{\xi^2+\eta^2+1},\frac{2\eta}{\xi^2+\eta^2+1},
 \frac{1-\xi^2-\eta^2}{\xi^2+\eta^2+1}\right),
\]
其像漏掉南极 \((0,0,-1)\)。重叠域满足
\[
 r_N(u,v)=r_S(\xi,\eta),\qquad
 \xi=\frac{u}{u^2+v^2},\quad \eta=\frac{v}{u^2+v^2}.
\]
红字为“算 \(\partial(\xi,\eta)/\partial(u,v)\)”并跨页继续。

## 第 11 页

### 左栏：微分坐标行与内蕴切空间

顶部微分换坐标逐行写为
\[
 d\tilde y=(?),d\tilde x,
\]
\[
 dy(\tilde y)d\tilde y=dy,
 \qquad dx(\tilde x)d\tilde x=dx,
 \qquad dy=Df\,dx,
\]
以及
\[
 \bigl(dy(\tilde y)\bigr)^{-1}dx(\tilde x)\,d\tilde x=d\tilde y
 \quad [原图逆号/对象按可见字形转写；首行系数明确留空].
\]

“内蕴定义的切空间”：\(T_pS\) 是由 \(\partial/\partial u,\partial/\partial v\) 张成的线性空间，暂不使用外在描述。\(\partial_u\) 作用在光滑函数上，旁注为 \(\partial f/\partial u\)。内蕴向量
\[
 a\partial_u+b\partial_v
\]
在参数化 \(r(u,v)\) 下对应外在向量
\[
 ar_u+br_v.
\]
图示 \(r_u,r_v,r_u\times r_v\)。

随后谈“黎曼度量”：切空间在每个点有内积，内积随点光滑变化；图画多个小方片，并在基 \((\partial_u,\partial_v)\) 下写矩阵 \((g_{ij})\)。

### 右栏：参数变换不改变正则性与 Monge 形式

设
\[
 \tilde r(\tilde u,\tilde v)=r(u(\tilde u,\tilde v),v(\tilde u,\tilde v))=r\circ\phi,
\]
图中直接套链式法则
\[
 D\tilde r=Dr\circ D\phi,
\]
红字写
\[
 Dr=(r_u,r_v),
 \qquad D\phi=\frac{\partial(u,v)}{\partial(\tilde u,\tilde v)},
 \qquad D\tilde r=(r_{\tilde u},r_{\tilde v}).
\]
旁边问“是否共线”，并写
\[
 \tilde r_{\tilde u}\times\tilde r_{\tilde v}\ne0
\]
作为正则性的结论。

“Monge 形式细节”部分写：若坐标投影的雅可比
\[
 J(x(u,v),y(u,v))\ne0,
\]
则由反函数定理局部得到
\[
 u=u(x,y),\qquad v=v(x,y).
\]
红笔计算叉积随参数雅可比的缩放。先写
\[
 |r_u\times r_v|^2
 =|r_u|^2|r_v|^2-(r_u\cdot r_v)^2
 =EG-F^2,
\]
后面又写成
\[
 r_u\times r_v=\sqrt{EG-F^2}
 \quad [原图缺少范数且向量/标量不一致，保真保留].
\]

## 第 12 页

### 左上：度量系数与二次微分式

板书从 \(g_{\alpha\beta}(u,v)\) 开始，文字为“度量 \(g_{\alpha\beta}\) 为 \(u,v\) 的 \(C^\infty\) 函数”。取方向量 \(\chi\)，图中可见
\[
 \chi=\begin{pmatrix}du_1\\du_2\end{pmatrix},
 \qquad
 (\chi,\chi)=\sum_{\alpha,\beta=1}^2g_{\alpha\beta}(u,v)\,du_\alpha du_\beta.
\]
旁注将其称为二次微分式。曲面小方片图旁写“内积依赖 \((u,v)\) 参数”。右下还有一行关于坐标变换的短注，字形不稳定，保留为 `[原短注，字形不稳，见 p12-q1]`。

### 右上：正定度量与变坐标矩阵

标题为“正度量”。参数变换
\[
 (u,v)\longmapsto (u(\tilde u,\tilde v),v(\tilde u,\tilde v))
\]
旁边画 \(d\vec r\) 与坐标雅可比的矩阵乘法。红色两条注释可辨为

- “① \(du\,dv\) 指量”；
- “② \(du\,dv\) 是对偶向量？” `[疑]`。

图中同时出现 \(J\binom{du}{dv}\)、\((du,dv)J^T\) 和度量矩阵的 \(J^T(\tilde G)J\) 型乘积。由于箭头方向与行列向量排版交叠，本页保留原乘积，不替其选择唯一的 \(J\) 定义。

### 左下：3.1 第一基本形式

标题“3.1 第一基本形式”，说明将外在内积重写到切空间上：
\[
 I=g_{\alpha\beta}du^\alpha du^\beta.
\]
矩阵与系数为
\[
 (g_{ij})=\begin{pmatrix}E&F\\F&G\end{pmatrix},
 \qquad E=r_u\cdot r_u,\quad F=r_u\cdot r_v,\quad G=r_v\cdot r_v.
\]
对两微分向量，图中把 \(dr,\delta r\) 分别对应到 \((du,dv)\)、\((\delta u,\delta v)\)，并写矩阵内积
\[
 dr\cdot\delta r
 =(du,dv)\begin{pmatrix}E&F\\F&G\end{pmatrix}
 \binom{\delta u}{\delta v}.
\]
长度为
\[
 \|dr\|=\sqrt{I(dr,dr)}.
\]
坐标方向正交当且仅当 \(F=0\)。

### 右下：曲面间的度量传递

交换图从 \(S_1,g_1\) 到 \(S_2,g_2\)，坐标图之间写
\[
 r_2\circ\phi\circ r_1^{-1}.
\]
图旁两步说明：

1. 把 \(S_1\) 上的线/微分送到 \(S_2\)，要求 \(D\phi\) 非退化。
2. 把 \((u_1,v_1)\) 作为 \((\tilde u,\tilde v)\)，让两曲面在同一组参数下比较。

## 第 13 页

### 左上：长度、面积与换元

曲线 \(r(t)\) 的切向量写为
\[
 r'(t)=r_u u'(t)+r_v v'(t).
\]
蓝字给出曲线长度的度量表达。区域面积写为
\[
 A(D)=\iint_D\sqrt{EG-F^2}\,du\,dv.
\]
红字追问参数变换下的面积密度，蓝字用换元定理画出参数域与曲面片，得到
\[
 \sqrt{\tilde E\tilde G-\tilde F^2}
 =\bigl(\sqrt{EG-F^2}\circ\phi\bigr)|J(\phi)|,
\]
所以曲面片面积不因正则换参而改变。

标题写作“3.2 正多参数曲面”或近似字形 `[疑]`，红色 Rem 为“局部坐标、等距结构”。

### 右上：度量矩阵与拉回

两张曲面的系数矩阵记作
\[
 I_i=\begin{pmatrix}E_i&F_i\\F_i&G_i\end{pmatrix}.
\]
坐标映射
\[
 J=\frac{\partial(u_2,v_2)}{\partial(u_1,v_1)}
 =\begin{pmatrix}f_u&f_v\\g_u&g_v\end{pmatrix}
\]
把 \((u_1,v_1)\) 送到 \((u_2,v_2)\)。蓝字写拉回的矩阵型
\[
 J^*I_2\ \leadsto\ J^T I_2 J
\]
并用面积换元说明行列式的平方根与 \(|J|\) 相消。

### 中下：等距、保角、等长

交换图为
\[
 S_1\xrightarrow{\ r_2\circ\delta\circ r_1^{-1}\ }S_2,
 \qquad g_1=\delta^*g_2.
\]
第二曲面的度量写成
\[
 g_2=E(u_2,v_2)du_2^2+2Fdu_2dv_2+Gdv_2^2.
\]
拉回后出现 \(\tilde E,\tilde F,\tilde G\)。板书结论为：若 \(g_1=\delta^*g_2\)，两曲面局部等距。

原文还写“度量的内蕴几何”：在等距映射下保持不变的性质，以及橡胶面在外在弯折/变形下仍保留的内蕴量。

### 三个例子

1. 圆柱、圆锥和平面极坐标：
   \[
   I_{\rm cyl}=a^2d\theta^2+dz^2,
   \]
   \[
   I_{\rm cone}=(1+k^2)du^2+u^2dv^2,
   \]
   \[
   I_{\rm polar}=d\rho^2+\rho^2d\phi^2.
   \]
   取
   \[
   \rho=\sqrt{1+k^2}\,u,
   \qquad \phi=\frac{v}{\sqrt{1+k^2}}.
   \]
2. 对 \(E(u)du^2+2F(u)du,dv+G(u)dv^2\)，取
   \[
   \tilde v=v+\phi(u),\qquad d\tilde v=dv+\phi'(u)du.
   \]
   原图在具体式子中展开为
   \[
   I=(1+u^2)du^2+2u\,du(d\tilde v-\phi' du)+(d\tilde v-\phi' du)^2,
   \]
   \[
   I=\bigl(1+u^2-2u\phi'+(\phi')^2\bigr)du^2
   +2(u-\phi')du\,d\tilde v+d\tilde v^2,
   \]
   并取 \(\phi'(u)=u\)。
3. 两个无交叉项度量：
   \[
   I_1=du^2+(u+1)^2dv^2,
   \qquad I_2=4d\xi^2+\xi^2d\eta^2.
   \]
   取
   \[
   \xi=\frac{u+1}{2},\qquad \eta=2v,
   \]
   得 \(4d\xi^2=du^2\)、\(\xi^2d\eta^2=(u+1)^2dv^2\)。

## 第 14 页

### 左上：保角与等温坐标

标题“保角对应”。原图定义为存在 \(\delta\) 使
\[
 \delta^*I_2=\lambda^2I_1,
\]
并说明切映射
\[
 d\delta:T_pS_1\to T_{\delta(p)}S_2
\]
保持角度。随后写“曲面基本定理：等温坐标存在性”。量词行大意为对每个曲面点局部存在坐标，但原行中部分量词与坐标符号重叠，保留为 `[原行：∀S_1,S_2,∀p,∃u,v…，字形/上下文待核]`。

左侧蓝笔草算有 `W`、`\bar W`、`d\tilde z=\lambda W` 一类记号，并把度量写成复坐标形式。可辨的结论方向是
\[
 I=\frac{dx^2+dy^2}{|\lambda|^2}
\]
或其等价移项，但蓝字的 \(W\) 定义、共轭位置和比例方向受重笔遮挡，完整逐式不臆补，参见 `crops/p14-q1.png`。

### 左下：Mercator 投影剖面法

图示圆柱包住球面，标题“Mercator 投影剖面法”。平面极坐标反演写为
\[
 (\rho,\theta)\longmapsto \left(\frac{r^2}{\rho},\theta\right).
\]
并列出
\[
 dx^2+dy^2=d\rho^2+\rho^2d\theta^2,
\]
反演后的度量为
\[
 \frac{r^4}{\rho^4}\bigl(d\rho^2+\rho^2d\theta^2\bigr).
\]

### 右栏：参数变换下的面积微元与保角投影

红题为“参数变换下面积微元”。设
\[
 r_2(u_2,v_2),\qquad r_1(u_1,v_1),
\]
并令
\[
 r_2\bigl(u_2(u_1,v_1),v_2(u_1,v_1)\bigr)=r_2\circ\phi(u_1,v_1).
\]
拉回度量写作
\[
 \tilde G_2=
 \begin{pmatrix}\tilde E_2&\tilde F_2\\\tilde F_2&\tilde G_2\end{pmatrix}(u_1,v_1).
\]
其中一项展开为
\[
 \tilde E_2
 =\left\langle
 r_{2u_2}u_{2u_1}+r_{2v_2}v_{2u_1},
 r_{2u_2}u_{2u_1}+r_{2v_2}v_{2u_1}
 \right\rangle.
\]
板书结论是
\[
 \sqrt{\det\tilde G_2}
 =\sqrt{\det(G_2\circ\phi)}\,|J(\phi)|.
\]

下方红题“面积投影也是保角的”，蓝笔写矩阵关系的某一方向为
\[
 \lambda^2\widehat G=J\tilde GJ^T,
\]
并写面积平方根满足
\[
 \sqrt{\det G}=\lambda\sqrt{\det\tilde G}\,|J|,
\]
末端板书标成 `\lambda^2=1`。按二维保角缩放复核，面积比例应为 \(\lambda^2\)，因此红蓝行是原稿推导/记号待核处，保留原式并在复习稿中纠正。

### 右下：旋转曲面与球面度量

旋转曲面参数化为
\[
 r(u,v)=\bigl(f(v)\cos u,f(v)\sin u,g(v)\bigr),
\]
其第一基本形式系数
\[
 E=f(v)^2,\qquad F=0,\qquad G=f'(v)^2+g'(v)^2.
\]
球面半径 \(R\) 的度量写为
\[
 I_{\rm sphere}=R^2(d\theta)^2+R^2\sin^2\theta\,(d\phi)^2.
\]
最后写
\[
 \delta^*I_{\rm sphere}=\lambda^2I_{\rm plane},
\]
并以 `proof:` 收尾，证明跨到物理页 15。
