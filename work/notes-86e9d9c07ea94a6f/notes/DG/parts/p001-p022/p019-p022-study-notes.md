# 复习稿 · DG 物理第 19–22 页 · Boss-DG-A

## 第 19 页：法曲率

曲面上正则曲线 $\gamma(s)$ 取弧长参数、单位切向 $T$ 和曲面单位法向 $n$，法曲率 $k_n=\gamma''(s)\cdot n=-T\cdot n'(s)$。若用任意参数 $t$，$\gamma''(t)\cdot n=|\gamma'(t)|^2 k_n$：加速度的切向参数项与 $n$ 正交。于是 $k_n=II(v,v)/I(v,v)$，其中 $v$ 是非零切向。空间曲线的主法向 $\beta$ 与 $n$ 的夹角 $\theta$ 给 $k_n=\kappa\cos\theta$，符号依曲面法向而定。原稿左上 $dr\cdot dn=(ds)^2$ 不宜当一般恒等式；右上 Frenet 残式也应先核笔画。

## 第 20 页：高斯映射和形算子

高斯映射 $g(p)=n(p)\in S^2$，在自然的平行向量空间中 $T_{n(p)}S^2$ 与 $T_pS$ 都是 $n(p)^\perp$。定义形算子 $W_p=-Dg_p=-dn_p$。其自伴性来自 $II(X,Y)=\langle W X,Y\rangle=\langle X,W Y\rangle$，并可由 $r_{uv}=r_{vu}$ 验证。曲线方向的法曲率是 $\langle W T,T\rangle$。任意参数曲线的 $II$ 二次式是 $L\dot u^2+2M\dot u\dot v+N\dot v^2$；若 $\dot u,\dot v$ 是弧长参数导数则 $I(T,T)=1$。法截曲线的空间曲率大小为 $|k_n|$，不必把普通曲线与其法截曲线混同。

## 第 21–22 页：主曲率、曲率线

$W$ 自伴，故有正交特征方向，特征值 $k_1,k_2$ 为带方向选择的主曲率。对单位方向 $e=\cos\theta e_1+\sin\theta e_2$，Euler 公式 $k_n(e)=k_1\cos^2\theta+k_2\sin^2\theta$。$K=\det W=k_1k_2$，$H=\frac12\operatorname{tr}W=(k_1+k_2)/2$，主曲率满足 $\lambda^2-2H\lambda+K=0$。球取外法向，依 $W=-dn$ 有 $k_1=k_2=-1/R$，$K=1/R^2,H=-1/R$；半径 $a$ 的外法向圆柱有 $-1/a,0$，$H=-1/(2a)$。$K$ 的符号不依反向法向，$H$ 会变号。

第 21 页蓝笔最后一行 $n\cdot n=0$ 是原稿笔误：同处先给 $\langle n,n\rangle=1$，微分仅推出 $\langle n_u,n\rangle=0$。第 22 页 $F=M=0$ 需在正交主方向的局部坐标、远离脐点的适当条件下解释，不能视作任意坐标结论。$II=0$ 的连通曲面片局部落在平面；若 $II=cI$ 且 $c$ 是非零常数，则 $W=c\,\mathrm{Id}$，$dn=-c\,dr$，故 $n+c r$ 为常向量，局部落在半径 $1/|c|$ 的球面。若 $c=0$ 则是平面；若只说逐点比例函数，还需用 Codazzi 或直接可积条件推其常数性。第 23 页蓝笔正继续这一证明。

## 接给第 23 页

第 22 页左下刚引入活动标架 $(r,r_u,r_v,n)$、下标微分与 Einstein 求和；右下在 $II=0$、$II=cI$ 的局部分类证明中断。第 23 页左上以常高斯曲率的旋转曲面和极小曲面举例，右上接续“$n_u,n_v$ 为切向，$r_i\cdot n_j$”的证明，随后进入活动标架的微分/基本形式。因此 B 应从第 22 页右下蓝笔接算，并保持 $II$ 的法向与符号约定。
