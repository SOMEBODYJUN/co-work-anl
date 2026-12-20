# v2 反方复核：surplus-paid Proposition 与非孤立/triangular VI

**审查对象**：`research/manuscripts/siopt_distance_profile_v2/main.tex` 当前 v2 主稿，重点是 `A certified surplus-paid energy gain`、`A nontrivial zero set where profile curvature is active` 与 `A triangular family with an explicit selection law`。

**裁决（SIAM Journal on Optimization 标准）**：新增内容的恒等式和显式计算大多正确，但目前还不能支撑“surplus 产生新的 profile-level 收缩率”或“非孤立零集给出超越已有 PPA/VI 证书的理论发现”。surplus 命题严格优于的是把曲率参数人为设为 \(\kappa=0\) 后的未弯曲标量 energy branch。对同一 \((L,\sigma,\kappa)\) 的最强 energy branch，稿件没有给出严格优势，已有显式例子甚至精确相等。非孤立与 triangular 族是有用的全域回归测试、隐式选择律和锚漂移解释，但就当前证明而言仍是可直接解出的线性/三角形 resolvent 重述，不能单独承担 SIOpt 级新算子理论。

## 1. surplus-paid Proposition 的代数结论与真正比较对象

稿件定义
\[
D=H(\lambda)-\lambda H'_-(\lambda)-H(0),\qquad
Q=H(\lambda)+\lambda^2=t^2/\|v\|^2,
\]
并假设 \(D\ge\delta Q\)。由 secant 恒等式和斜率预算确实得到
\[
 t^2-a^2\ge s^2-(2\sigma-\delta)t^2,
\qquad
a^2+s^2\le(1+2\sigma-\delta)t^2,
\]
进而
\[
\frac a t\le S_{\delta}:=
L\sqrt{\frac{1+2\sigma-\delta}{1+L^2}}.
\]
这个证明没有发现代数错误，前提是 \(1+2\sigma-\delta\ge0\)，并且 \(\delta\) 对 complete fiber 中的每一条边都有统一下界。

关键问题在比较。稿件只声明
\[
S_\delta<e_{L,0}(\sigma)
=L\sqrt{\frac{1+2\sigma}{1+L^2}}
\quad(\delta>0).
\]
这句话形式上正确，却把已经由主定理获得的 profile curvature \(\kappa\) 强行抹掉。对同一 profile 类中的 curvature-aware branch
\[
e_{L,\kappa}(\sigma)=
L\sqrt{\frac{1+2\sigma}{1+\kappa+L^2}},
\]
真正的严格改进条件是
\[
\boxed{\quad
\delta>
\frac{(1+2\sigma)\kappa}{1+\kappa+L^2}
\quad}.
\]
当该条件不成立时，surplus-paid branch 可能等于甚至弱于 \(e_{L,\kappa}\)。因此“surplus 是 curvature theorem 之外的严格 rate gain”尚未成立。当前文字应改成“相对未弯曲标量证书的严格改进”，除非补出上框条件下的同-\(\kappa\) 定理与严格 witness。

## 2. 稿件已有非孤立 witness 暴露了这个阻断项

取稿件中的
\[
S=\mathbb R\times\{0\},\qquad F(u,n)=(n,n),\qquad \lambda=1.
\]
对任意非驻定 edge，稿件计算得到
\[
L^2=\tfrac12,\quad \sigma=0,\quad
\kappa=\tfrac12,\quad D/Q=\delta=\tfrac14.
\]
于是
\[
S_\delta=\frac12,
\qquad e_{L,\kappa}(0)=\frac12,
\qquad e_{L,0}(0)=\frac1{\sqrt3}.
\]
实际 normal distance factor 也是 \(1/2)。所以该例严格证明了“保留 surplus 比强行丢弃 \(D\) 好”，但同时精确证明了 surplus-paid bound 没有超过同一 profile 的 curvature-aware energy branch。\(1/\sqrt3\) 只是在选取较弱的 \(\kappa=0\) 信息后得到的基线，不能称为相对于完整 H-profile 理论的新 rate。

`research/ppa/deeper_discovery.md` 中的 affine family 更强化了这一点。对
\[
F(u,n)=(\gamma n,\mu n),\quad
\theta=1-c^2,\quad \mu=c/L,\quad \gamma=\sqrt\theta/L,
\]
主稿可同时达到
\[
\frac a t
=S_\delta=e_{L,\kappa}=\frac{L}{L+c}.
\]
这是一条有效的算子级 sharpness family，但它证明的是两条证书分支在自然线性族上相等，而不是 surplus 产生了额外的同-\(\kappa\) 优势。

## 3. 非孤立零集 witness：正确但发现性有限

对一般
\[
F(u,n)=(\gamma n,\mu n),\qquad S=\mathbb R\times\{0\},
\]
近端输出和 profile
\[
J_\lambda(x_1,x_2)=
\left(x_1-\frac{\lambda\gamma}{1+\lambda\mu}x_2,
\frac{x_2}{1+\lambda\mu}\right),
\]
\[
q(\tau)=\frac{(1+\mu\tau)^2}{\mu^2+\gamma^2},\qquad
H(\tau)=\frac{1+2\mu\tau-\gamma^2\tau^2}{\mu^2+\gamma^2}
\]
均为直接解方程所得，且 \(-H''/2=\gamma^2/(\mu^2+\gamma^2)\)。这给出一个干净的 nonisolated zero-set 例子，说明切向分量可使 \(H\) 具有正曲率，并验证了 surplus 与锚漂移恒等式。

但该模型的解集距离收缩是显式的
\[
\dist(J_\lambda x,S)=\frac1{1+\lambda\mu}\dist(x,S),
\]
这同时也是标准强单调性 PPA 在同一 \(\mu\) 下给出的精确 factor。因而例子没有显示算法优于标准 PPA，也没有显示 H-profile 优于保留完整块矩阵的直接分析。它的可发表价值是“几何机制和隐式选择的可审计 witness”，不是独立的收敛理论。

摘要和正文中“profile curvature can improve the certificate strictly over the corresponding scalar energy bound”必须明确 `scalar energy bound` 是 \(\kappa=0\) 的弱证书；若读者理解为同一 profile 的 \(e_{L,\kappa}\)，当前 witness 不支持该句。

## 4. triangular VI：恒等式正确，仍属受控重述

稿件对
\[
F(u,z)=(Bz,G(z)),\qquad
G(z)=(\mu I+K)z+\beta\|z\|^2z,
\quad K^{\mathsf T}=-K
\]
给出
\[
\|z^{k+1}\|\le
[(1+\lambda\mu)^2+\lambda^2\gamma^2]^{-1/2}\|z^k\|,
\]
以及选择律
\[
u^\infty=u^0-\lambda B\sum_{j\ge1}z^j.
\]
对每条 edge 的 profile 和
\[
\|F(y)\|^2D_y=\lambda^2\|Bz\|^2
=\|P_Sx-P_Sy\|^2
\]
也都可由两行展开验证。该族有两个实际优点。

1. 它把非孤立零集、法向收缩和切向漂移放在同一个 globally covered model 中。
2. 它给出 distance-to-set 收缩而不 Fejer 于预先选定的零点的具体反例，并给出最终零点的显式隐式偏置。

不过，这些结论目前都是三角方程的直接解法。\(K^{\mathsf T}=-K\) 与 \(\|Kz\|\ge\gamma\|z\|\) 是强结构假设，稿件也应明确 \(\gamma\ge0\)（标量 \(K=0\) 时只能取 \(\gamma=0\)）。没有一个非交换、受约束或一般 skew-coupled 类的 compiler，来证明这种选择律/锚 surplus 不能由标准 resolvent 分块分析得到。故 triangular VI 适合作为机制示例和 sharpness 回归测试，尚不足以成为“实质数学发现”的应用定理。

## 5. 最致命的单一阻断项与最低修复路线

### 阻断项

**当前稿没有证明 surplus 对同一完整 H-profile 证书产生严格新收益。** 它只证明了相对于 \(\kappa=0\) 的人为弱基线的改进，而 nonisolated witness 与 affine sharpness family 都满足
\[
S_\delta=e_{L,\kappa}.
\]
在 SIOpt 审稿中，这会被判为“重新参数化/重复使用已知 curvature information”，而不是超越常规 PPA/VI 估计的新 rate mechanism。

### 最低可接受修复路线（二选一）

**路线 A（保留强 novelty 叙事）**：把上框条件写成正式定理的一部分，给出一个原始算子类的 uniform compiler，证明
\[
\delta>
\frac{(1+2\sigma)\kappa}{1+\kappa+L^2}
\]
在所有 complete fibers 上成立，并构造同一 \((L,\sigma,\kappa,\delta)\) 下严格达到或逼近
\[
S_\delta<e_{L,\kappa}(\sigma).
\]
还要核对 root branch 不会先于两条 energy branch 控制结果。最好给出一个非仿射 profile 或锚切换族，因为当前 affine 族天然给出等号。

**路线 B（可在当前证据下发表）**：撤回“超越完整 H-profile/统一 PPA”的叙事，明确命题只提供“已知 \(D\) 下相对 uncurved scalar certificate 的严格改进”。把 nonisolated/triangular 结果定位为 exact mechanism witness、selection-law application 和 sharpness regression test。摘要和结论均不得暗示相对于 \(e_{L,\kappa}\) 的严格优势。这样主线可以收缩为一篇窄的 one-step sharp performance-estimation 论文，前提是把 operator-class compiler、全 fiber 量词、true residual 与 profile-only 限制保持完整。

## 6. 可发表性结论

以当前主稿的数学承重，最稳妥的 SIOpt 定位是：**闭凸 distance profiles 上的 sharp one-step performance-estimation 定理，加一个完整覆盖的 skew/triangular 编译器和一个非孤立零集的隐式选择 witness。** 该主线有条件的几何价值，但不能宣称建立了超越常规 PPA/VI/KL/Fejer 文献的普适理论。

若坚持“surplus 是独立新 rate source”，路线 A 是不可省略的核心补强；若不补，路线 B 是最低可接受的收缩。只增加格式、更多线性例子或数值迭代数不能解决这一阻断项。

## 7. 与既有 PPA/VI/KL/Fejér 后端的差异必须收窄

非孤立三角例的“对某个零点不 Fejér”不能作为新的 Fejér 理论。以
\[
F(u,z)=(z,z),\quad S=\mathbb R\times\{0\}
\]
为例，\(\dist(\cdot,S)\) 每步正好减半，但相对选定零点 \((1,0)\) 的距离可以增加。这只是“到零集的 Fejér 性”和“到一个指定零点的 Fejér 性”不同的显式提醒；准 Fejér、集合值 Fejér、metric-subregular PPA 后端均不会由此自动被超越。该线性算子还不是单调算子，故不能把这个例子当作违反经典 maximal-monotone PPA 结论的反例。

同样，triangular VI 的法向 geometric rate 是一个可直接求解的 resolvent recurrence。它没有 KL 结构，也没有证明 profile 证书能替代 KL/准 Fejér 所需的轨道可和性、函数下降或 cluster-point 论证。稿件必须把差异写成“one-step certificate plus a particular complete compiler”，不能写成统一收敛后端或 KL/Fejér replacement。若要主张超越现有 PPA/VI 文献，最低证据应是同一完整 oracle 和同一根量词下，对一个既有标量/metric-subregular 证书的严格 minimax 比较，而非与人为丢弃 \(\kappa\) 的基线比较。

## 8. 后续修复：存在同 \(\kappa\) 严格 profile witness

本审查完成后，在 profile 层面找到了一条路线 A 的严格见证。取 \(\lambda=1\)、锥顶点 \((1/5,0)\)，左右生成方向
\[
(-\sqrt7/4,3/4),\qquad (\sqrt3/2,1/2),
\]
并取水平图边 \(y=(0,0)\)、\(v=(1,0)\)。其 profile 满足
\[
L=3/20,\quad \kappa=7/16,\quad \sigma=5,
\quad \delta=295/64,
\]
且
\[
S_\delta=3/8<\min\left\{e_{L,\kappa}(\sigma),L b_{\sigma,\kappa}\right\}.
\]
因此原报告关于“当前没有同 \(\kappa\) 严格 profile witness”的判断已被这条锥形构造修正。它证明 Proposition~B 在 profile 层面确有新信息，并可作为主稿中的显式例子。原报告的 operator-wide 警告仍然成立：该构造只是一条完整闭凸距离 profile，尚未给出对所有 proximal edges 统一满足同一 \(\delta\) 的非仿射算子编译器。因此最稳妥的主张仍是“conditional profile-level strict gain”，而非固定 surplus 子类的普适算法速率。
