# 原稿保真转写 · DG 物理第 15–18 页 · Boss-DG-A

依左右栏、笔色和图记述。原稿算式按所见保留；〔Q〕是尚需独立复核的字形或推导。

## 第 15 页

左栏接上页共形变换。分式线性变换 $f(z)=(az+b)/(cz+d)$，$a,b,c,d\in\mathbb C$，旁列平移 $z\mapsto z+b$、反演 $z\mapsto1/z$、伸缩旋转等生成变换；画有球面/平面变换小图。矩阵 $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$，射影线性群 $PGL(2,\mathbb C)=GL(2,\mathbb C)/\mathbb C^*$；旁列 affine、Möbius、conformal 的包含关系。取 $\det A=1$，以 $t=\operatorname{tr}A$ 分类：$|t|<2$ 椭圆型（旋转 $z\mapsto e^{i\theta}z$）、$t=\pm2$ 抛物型、实数 $|t|>2$ 双曲型、非实数斜驶型〔DG-P015-Q01：分类所需前提与末项汉字待核〕。例 $f(z)=i(1-z)/(1+z)$。左下提球面上的 Möbius 变换、立体投影、保角群及维数界 $n(n+1)/2$〔DG-P015-Q02：对象与维数语句待核〕。

右栏：单位圆盘 $D$ 的 $\phi_a(z)=(z-a)/(1-\bar a z)$，$a\in D$，$\phi_a(a)=0$，逆为 $\phi_{-a}$；说明圆盘到自身。三点归一化到 $0,1,\infty$；给 $p\ne q$ 的分式 $(z-p)/(z-q)$ 把 $p,q$ 送到 $0,\infty$。Schwarz 引理的两点式
$$\left|\frac{f(z)-f(a)}{1-\overline{f(a)}f(z)}\right|\leq\left|\frac{z-a}{1-\bar a z}\right|.$$
蓝笔令 $g=\phi_{f(a)}\circ f\circ\phi_a^{-1}$，$g(0)=0$，等号情形 $g(w)=e^{i\theta}w$。右下例 $(3z+1)/(z+3)$〔DG-P015-Q03：例式前后语境待核〕。

## 第 16 页

左上接例：不动点 $1,-1$，$\psi(z)=(z-1)/(z+1)$；共轭 $S=\psi\circ T\circ\psi^{-1}$ 写成 $\lambda w$，下方幂迭代写 $(1/2)^n w$〔DG-P016-Q01：$\lambda$ 的具体取值与 $S^n$ 字形待核〕。两圆/两点 $p,q$ 的示意图，旁有 $M(z)=(z-p)/(z-q)$。红笔以 “Talk 1” 和 “2.” 起两条提示〔DG-P016-Q02：提示文字待核〕。左下大面积空白；右栏全白。保留页内断点，不补写第 17 页内容。

## 第 17 页

左栏上方“分类描述：与平面……等距的曲面”〔DG-P017-Q01：修饰字待核〕。标题“3.6 可展曲面”。圆柱 $x^2+y^2=R^2$，$r(\theta,z)=(R\cos\theta,R\sin\theta,z)$，$I_1=R^2d\theta^2+dz^2$；平面 $I_2=dx^2+dy^2$，令 $x=R\theta,y=z$。画圆柱、锥面及直母线图。直纹曲面 $r(u,v)=a(u)+v\,l(u)$，图示母线 $l(u)$；切线曲面 $r(u,v)=a(u)+v a'(u)$。写高斯曲率零、沿母线切平面不变的叙述〔DG-P017-Q02：限定条件待核〕。

右栏继续：$r_v=l,\ r_u=a'+v l'$，法向量与 $(a'+v l')\times l$ 平行。沿母线切平面不变的条件写三重积 $(a',l,l')=0$，旁有两个叉积共线的展开和直纹曲面示意图〔DG-P017-Q03：三重积符号次序及中间代数式待核〕。

## 第 18 页

左上切线曲面用 Frenet 标架，记 $r(s,t)=\gamma(s)+t\gamma'(s)$ 与
$$I=(1+t^2\kappa^2)\,ds^2+2\,ds\,dt+dt^2.$$
旁有平面展开图及一句曲线的限定语〔DG-P018-Q01：限定语字形待核〕。标题“3.7 第二基本形式”。$dr=r_u\,du+r_v\,dv$，单位法向 $n=(r_u\times r_v)/|r_u\times r_v|$；$II=-dr\cdot dn=Ldu^2+2Mdu\,dv+Ndv^2$，$L=-r_u\cdot n_u,\ M=-r_u\cdot n_v,\ N=-r_v\cdot n_v$，并写 $r_u\cdot n=r_v\cdot n=0,\ r_u\cdot n_v=r_v\cdot n_u$。画法向变化及平面曲线和法线图。左下 $II_{\rm 平}=0,\ II_{\rm 球}=-(1/R)I_{\rm 球}$（按所取法向），另有曲线和两种曲率符号的零散问号〔DG-P018-Q02〕。

右上延续切线曲面 $r(s,t)$ 的推算，法向与 Frenet 架的关系〔DG-P018-Q03：上端残式待核〕。右中以 $f:\mathbb R^n\to\mathbb R$ 写 Taylor 二阶式
$$f(a+h)=f(a)+Df_a(h)+\tfrac12 h^T H_f(a)h+o(|h|^2),\qquad h=(\delta x_1,\delta x_2,\ldots,\delta x_n).$$
随后 $L=r_{uu}\cdot n,\ M=r_{uv}\cdot n,\ N=r_{vv}\cdot n$，并问 $dr\cdot dn$ 与 $II$ 的对应〔DG-P018-Q04：中间符号的逐字待核〕。右下留白。
