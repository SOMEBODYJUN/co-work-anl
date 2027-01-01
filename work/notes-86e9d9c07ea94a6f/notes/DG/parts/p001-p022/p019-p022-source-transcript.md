# 原稿保真转写 · DG 物理第 19–22 页 · Boss-DG-A

按物理页左右栏与笔色顺序。算式或字形不稳处留〔Q〕，不把复习稿的数学修正写回原文。

## 第 19 页

左上接第二基本形式：一句“找微分 $ds$ 与 $dn$”〔DG-P019-Q01〕，$dr\cdot dn=(ds)^2$，下一行 $-dr\,dn=$ 留空。$dn=d\beta=\beta' ds=-k a\,ds$，曲率 $k$ 之外在弯曲。标题“4.1 法曲率”。① $k_n=II/I$，写方向 $(du/dv)$ 或切点 $(X,\vec v)$〔DG-P019-Q02：分式的方向变量字形待核〕。② 法线/法截曲线图，黑红两条曲线及相切切线。③ 曲线在曲面上的曲率向量与法向夹角 $\theta$，$k_n=(\cos\theta)k$。接标题“4.3 高斯映射”：$n(u,v)$ 为单位法向量，$r\to S^2$，画圆柱和单位球的法向像。

右上从曲线 Frenet 公式推：$da/ds=k\beta,\ d\beta/ds=-ka+\tau\gamma,\ dr/ds$ 一行写 $-\tau\beta$〔DG-P019-Q03：曲线符号及末式待核〕；$k(s)=-a\cdot d\beta/ds$。法曲率（固/方向）：$r(s)$ 在曲面上，$k_n=(da/ds)\cdot n=-a\cdot dn/ds$。一般参数 $ds=|r'(t)|dt,\ T=dr/ds=r'(t)/|r'(t)|$，红圈
$$k_n(s)=\frac{r''(t(s))\cdot n(s)}{|r'(t)|^2}.$$
旁有红笔括注 $r''(s)\cdot n$；又写 $k=r''(t)\cdot\beta/|r'(t)|^2$ 和 $k_n=(\cos\theta)k$，$\cos\theta=\beta\cdot n$。最后说投影到法向得到法曲率。

## 第 20 页

左栏“对高斯映射的讨论”：$g:S\to\Sigma$（单位球图），$T_pS$ 中选 $r_u,r_v$，球面切空间选 $n_u,n_v$，沿曲线 $g(r(u(t),v(t)))=n(u(t),v(t))$，
$$\frac{dn}{dt}=n_u\frac{du}{dt}+n_v\frac{dv}{dt},\quad
\frac{dr}{dt}=r_u\frac{du}{dt}+r_v\frac{dv}{dt},\quad
Dg(r_u)=n_u,\ Dg(r_v)=n_v.$$
蓝笔写 $Dg\circ Dr\circ D\phi=Dn\circ D\phi$。两切平面可等同，$Dg$ 是 $T_pS$ 的线性变换；定义 $W=-Dg$（Weingarten 映射）。$II=W(dr)\,dr$ 的缩写〔DG-P020-Q01：双线性内积记号省略〕。$W$ 是双线性量的对应，写 $W(dr)(\delta r)=dr\,W(\delta r)$。以 $V$、内积、对称算子说明 $(a,W\beta)=(Wa,\beta)$；存在特征向量/特征值，对称矩阵可正交对角化。

右栏画法截曲线与 $a,\beta,n$，红字 $k_n/k=\cos\theta$、$\theta=\angle(\beta,n)$。任意方向的曲线法曲率
$$k_n=L(du/ds)^2+2M(du/ds)(dv/ds)+N(dv/ds)^2.$$
写“不依赖 $u(t),v(t)$，只与 $(du/dt,dv/dt)$ 有关”，切向量 $r_u du+r_v dv$。法截曲线的 $\beta=\pm n$，$|k_n|=k$。蓝字“因为法截线是平面曲线”。蓝红交叉画曲面法向、切向、曲线；红 Rem 对 $n$ 与 $V(du,dv)$ 的正交有一句解释〔DG-P020-Q02：红字逐字待核〕。接着 $d a/ds=k_n n+k_g e$，称法测/测地曲率 $k_g=0$ 时曲线与 Frenet 标架关系〔DG-P020-Q03：末句待核〕。

## 第 21 页

左上“谱定理：自伴可以被正交（角）对角化”，因而曲率有可供二次型。写“不妨让主曲率与高斯与平均曲率……”〔DG-P021-Q01：红色横条遮去一整行，不能恢复〕。改写公式：$e=\cos\theta e_1+\sin\theta e_2$，
$$W(e)=\lambda_1\cos\theta e_1+\lambda_2\sin\theta e_2,\qquad
k(\theta)=\frac{W(e)\cdot e}{e\cdot e}
=\lambda_2+(\lambda_1-\lambda_2)\cos^2\theta
=k_1\cos^2\theta+k_2\sin^2\theta.$$
箭头 $\lambda_i$。称临界点是 $1/k$ 的点，法曲率在不同方向取极值；曲率线、主方向，Rodrigues 定理，$dn(t)/dt$ 与 $dr(t)/dt$ 平行；例如旋转面的经线、纬线是曲率线。在 $T_pS(r_u,r_v)$ 到自身的矩阵有一组 $(-1,0;0,-1)$〔DG-P021-Q02：所指例子/括号待核〕，下接“并不一样”。

右上接谱定理：切点间内积与第二形式、法向选择关系。写 $k_n=-a\cdot dn/ds$；因曲线的法曲率对切向量，$\forall\vec v\in T_pS$，$dn/d\vec v\in T_pS$。蓝笔 proof 先写 $\langle n,n\rangle=1$，对 $u$ 求导得 $n_u\cdot n=0$，继而又写 $n\cdot n=0$〔DG-P021-Q03：原稿数学错误，照图〕。红笔“任意 $\vec V\in T_pS$ 不必……可求解”〔DG-P021-Q04〕。下方 $F:U\subset\mathbb R^2\to\mathbb R^m$，$p=(u_0,v_0),\chi=(a,b)$，$d_\chi F(p)=\frac d{dt}F(p+t\chi)|_{t=0}$，$\gamma(t)=p+t\chi$。

## 第 22 页

左上称 $\det$ 与 trace 的对应不变量；$(k_1+k_2)/2$ 平均曲率，$k_1k_2$ 高斯曲率，$\operatorname{tr}W$。正交的主方向给曲率线网，$F=M=0$；“高斯/欧拉定理”一行〔DG-P022-Q01：标题待核〕。特征方程
$$\lambda^2-2H\lambda+K=0.$$
高斯曲率内蕴、平均曲率外在的叙述。例：球 $K=1/R^2,H=-1/R$；圆柱 $II=-(1/a)\,du^2$，主方向 $du,dv$，$k_1=-1/a,k_2=0,K=0,H=-1/(2a)$。标题“4.5 高斯曲率”；$K$ 的外在几何，$K<0,K>0,K=0$ 的马鞍、凸面、柱面图与正/负/零曲率的备注。下方“5 活动标架……记号”〔DG-P022-Q02：标题末字待核〕，开始 $(r(u,v),r_u,r_v,n)$，$r(u',v')$，$r_a=dr/du_a$，Einstein 求和约定 $\sum a_i b_i=a_i b_i$，末行未完，交第 23 页。

右栏先写链式法则 $dF(\gamma(t))/dt=F_u u'(t)+F_v v'(t)$，对 $\chi=(a,b)$ 定义 $dF/\delta\chi=\chi$（坐标下）〔DG-P022-Q03：自指简写待核〕。再对 $r(u,v),n(u,v)$ 记 $r_\alpha=\partial_\alpha r,n_\alpha=\partial_\alpha n$，$r_\alpha\cdot n=0$；对 $r_\alpha\cdot n=0$ 求导，写 $r_{\alpha\beta}\cdot n+r_\alpha\cdot n_\beta=0$ 与交换混合偏导的对称关系。红 Rem：$\chi_\alpha$ 若为某坐标下基向量，变基前应说明相应系数〔DG-P022-Q04：红字逐字待核〕。黑字结论：(1) $II=0$ 曲面是平面；(2) $II=cI$ 曲面是球面。蓝笔证明 (1) 从 $L=M=N=0$、$r_i\cdot n_j=0$ 推 $n_u=n_v=0$；证明 (2) 由 $II=cI$ 得 $dn+c\,dr=0$ 一类式，推出球心常向量的计算跨到第 23 页〔DG-P022-Q05：$c$ 的常数前提及符号应联读〕。
