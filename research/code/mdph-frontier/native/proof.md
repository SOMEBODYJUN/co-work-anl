# 从近似驻点到解轨道的可计算误差界

研究对象是连通无向图上、每条边恰记一次的等权弦距离平方和。多重边可以保留。只考虑 $SO(3)$ 旋转，$Z_e$ 表示从 $j$ 到 $i$ 的相对旋转，目标为

$$
F(R)=\tfrac12\sum_{e=(i,j)}\|R_i Z_e-R_j\|_F^2,
\qquad Q_e=R_i Z_eR_j^\top .
$$

同时左乘同一旋转不改变目标。用 $\mathcal S$ 表示全局极小点集，它可以包含多个轨道。以下所有范数若无下标均为元素平方和开根。先给精确算术的结果，最后说明如何数值检验。

## 1. 一次图拉普拉斯回代

定向关联矩阵 $B$ 每行在 $i,j$ 处为 $+1,-1$，$L=B^\top B$。记 $H_e=(Q_e-Q_e^\top)/2$，$S_e=(Q_e+Q_e^\top)/2$。逐坐标解

$$
LU=B^\top H,\quad C=BU,\quad K=H-C .
$$

右端与常量正交，固定一个顶点即可。$B^\top K=0$，$C$ 是满足同一散度的最小范数边场。实际只需处理三个反对称坐标。令对称块矩阵 $P$ 在每条边累加对角块 $S_e,S_e$，累加非对角块 $-(Q_e-C_e)$ 及其转置。由于 $B^\top K=0$，$P$ 消去常量向量。给定 $\delta>0$，若

$$
P\succeq\delta (L\otimes I_3),\tag{1}
$$

则有

$$
0\le F(R)-\min F\le G:=\frac{\|C\|^2}{2\delta},\qquad
\sum_e\|Y_i^\top Y_j-R_i^\top R_j\|^2\le\frac{8G}{\delta}
\quad (Y\in\mathcal S).\tag{2}
$$

**推导。** 任取竞争者 $Y_i=A_iR_i$，令 $A=[A_1,\ldots,A_n]$，$E=\sum_e\|A_i-A_j\|^2$。展开目标并消去正交因子可得

$$
2(F(Y)-F(R))=\operatorname{tr}(APA^\top)
  -2\sum_e\operatorname{tr}(A_i C_e A_j^\top).
$$

因为 $\operatorname{tr}(A_i C_e A_i^\top)=0$，后一项的绝对值至多 $2\|C\|\sqrt E$。代入 (1)，下界为 $\delta E-2\|C\|\sqrt E$。配方给出第一个结论。若 $Y$ 最优，下界必不正，故 $E\le4\|C\|^2/\delta^2$。逐边在两侧乘以正交矩阵得到 $E=\sum_e\|Y_i^\top Y_j-R_i^\top R_j\|^2$。证毕。

这一步允许输入还不是驻点。若 $C=0$，则 (1) 表明 $R$ 最优且连通性使所有最优解只相差一个共同旋转。另一个实用对照是把 $C=0$ 直接代入块构造得到 $P_0$，对不满足驻点的 $R$ 检查 $P_0+\epsilon I\succeq0$。同样展开可得目标差不超过 $3n\epsilon/2$。panel.py 取 $\epsilon=2\cdot10^{-6}/(3n)$。这个对照只检验目标值。

## 2. 何时可以只分解一个 n 阶实矩阵

记 $k_e$ 为 $K_e$ 的轴向量，即 $K_e w=k_e\times w$，令 $m_e=(\operatorname{tr}Q_e-1)/2-\delta$。要求所有 $m_e>0$。设 $\varepsilon>0$，计算

$$
D=B^\top\operatorname{diag}(m_e/2)B-
\operatorname{diag}\!\left(|B|^\top(\|k_e\|^2/m_e)_e+\varepsilon\mathbf1\right).
$$

**充分条件。** 若 $D$ 只有一个负特征值，(1) 成立。事实上，对顶点向量 $a_i\in\mathbb R^3$，对称部分给出的单边下界为 $m_e\|a_i-a_j\|^2$。交叉项满足

$$
2|a_i^\top K_e a_j|
\le (m_e/2)\|a_i-a_j\|^2+
(2\|k_e\|^2/m_e)\|a_i\|^2 .
$$

这是用 $a_j-a_i$ 替换 $a_j$ 再用杨氏不等式所得。交换两端并取平均，得到三列各自的 $D$ 二次型之和作为下界。设唯一负方向为 $u$。因 $\mathbf1^\top D\mathbf1<0$，$u^\top\mathbf1\ne0$。给三个坐标列分别减去一个常数，使其均与 $u$ 正交。原块二次型因行和为零保持不变，变换后的下界非负。证毕。

程序取 $\delta=1/4,\varepsilon=10^{-10}$。标量检验失败不推出原矩阵不定，转而删去一个顶点的三个坐标直接验证 (1)。完整检查在 duel.py 用 PARDISO，对接地矩阵再减 $10^{-9}I$。独立实验 rotation.py 用 SuperLU。标量惯性由同一行列置换、不作阈值主元交换的分解估计。有限精度下可能遇到舍入误差、极小主元和数值秩变化。给出的数值为后验诊断，未作区间算术或形式验证。

## 3. 不用真解判断到解集的距离是否缩短

把 $R$ 嵌入边空间 $\Phi(R)=(R_i^\top R_j)_e$。在连通图上，两组旋转有相同的像当且仅当它们相差一个共同左旋转。式 (2) 说明 $\Phi(\mathcal S)$ 包含在以 $\Phi(R)$ 为中心、半径 $\rho=\sqrt{8G/\delta}$ 的球内。对输入 $X$，令 $d=\|\Phi(X)-\Phi(R)\|$，有

$$
\frac{d(\Phi(R),\Phi(\mathcal S))}{d(\Phi(X),\Phi(\mathcal S))}
\le\frac{\rho}{d-\rho}\quad(d>\rho).
$$

因此 $d>2\rho$ 足以判断严格降距。这里比较一次从输入到输出的整段计算。若写成边空间的 MDPH，取 $y=\Phi(R),v=\Phi(X)-\Phi(R)$，上式控制的是 $\sqrt{H(0)/(1+H(1))}$。$v=0$ 时不作剖面除法。边空间已消去共同旋转自由度，要识别移动最近锚的贡献还要回到原顶点空间。

## 4. 怎样在原坐标中量出真正的换锚盈余

固定顶点 0。定义 $r^2=(8G/\delta)\sum_i\mathrm{dist}_{\rm graph}(0,i)$。对每条最短路径使用柯西不等式，有 $\|A_i-A_0\|^2\le\mathrm{dist}_{\rm graph}(0,i) E$。因此每个全局最优解经某次整体旋转后到 $R$ 的距离至多 $r$。同样，任意 $OR$ 到某个全局最优解的距离至多 $r$。

给定 $X$，令 $d_0=\min_{O\in SO(3)}\|X-OR\|$，取达到最小的 $O$。有 $d_0-r\le d(X,\mathcal S)\le d_0+r$ 和 $d(R,\mathcal S)\le r$。关键是下界化任意旧锚 $p\in P_{\mathcal S}(X)$ 到新输出的距离。由 $p$ 对全局旋转的一阶必要条件，

$$
\operatorname{skew}\sum_iX_ip_i^\top=0,\quad
\|R-p\|\ge \|\operatorname{skew}\sum_i X_iR_i^\top\|/\sqrt n.
$$

再令 $T=\sum X_iR_i^\top$，$s=\sigma_2(T)+\operatorname{sgn}(\det T)\sigma_3(T)>0$，奇异值降序。取 $U$ 使 $\|p-UR\|\le r$。于是 $\|X-UR\|\le d_0+2r$。将 $O^\top T$ 对角化后对 $O^\top U$ 用轴角表示，有

$$
\|X-UR\|^2-d_0^2
=2\langle O-U,T\rangle\ge(s/2)\|O-U\|_F^2 .
$$

理由是对角元差为 $(1-\cos\theta)(1-a_j^2)$，三个系数 $1-a_j^2$ 的和为 2，每个至多 1，故加权和至少为两个最小带符号奇异值之和。由三角不等式得到第二个下界

$$
\|R-p\|\ge\sqrt n\|I-O\|_F-r-\sqrt{8nr(d_0+r)/s}.
$$

令 $b$ 为两条下界与零的最大值。于是

$$
\|R-p\|^2-d(R,\mathcal S)^2\ \ge\ [b^2-r^2]_+ .
$$

这正是原剖面中 $\|v\|^2D$ 的下界，取 $y=R,v=X-R$ 以及在输入点实现左导数的最近锚即可。若 $d_0>2r$ 且 $b>d_0+r$，所有输入最近锚均见到距离增大，而解集距离严格缩小。此判断只用观测、输入与待检验输出。

**解释范围。** anchors.csv 中 centered 是迭代器自然输出，pinned 把第一帧固定为单位阵，输入生成树也以第一帧为单位阵。二者描述完全相同的相对旋转。固定锚失败包含坐标规范的影响，改做商空间对齐亦能避免它。这里的结果说明一个固定锚下降测试能误拒好解，并未证明超松弛有独立加速效应。式 (1) 对较大噪声会失败。即便精确求得数据目标的全局最小，错误却彼此一致的观测也可能给出完全错误的姿态。
