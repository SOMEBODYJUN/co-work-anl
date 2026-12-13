# 双线性耦合鞍点模型的真残差、角度与步长

<a id="track-3-1"></a>
## 3.1 由分量梯度和最小奇异值得到全局步长

取 \(B\in\mathbb R^{n\times n}\)，\(\kappa=\sigma_{\min}(B)>0\)。考虑
\[
 \min_{u\in\mathbb R^n}\max_{v\in\mathbb R^n}
 \mathcal L(u,v)=g_1(u)-\langle Bu,v\rangle-g_2(v),\qquad
 g_i(s)=\tfrac\alpha2\|s\|^2+\phi_i(s).
 \tag{1}
\]
固定常数
\[
 D=\sqrt{\alpha^2+\kappa^2},\qquad 0<\alpha<a<D,\qquad P=D^2-a^2 .
\]
假设 \(\phi_i\in C^1\)，且对 \(i=1,2\) 和所有 \(s\) 有
\[
 \phi_i(s)\ge\phi_i(0)=0,\qquad \|\nabla\phi_i(s)\|\le a\|s\|.
 \tag{2}
\]
允许两个分量各自非凸。由于 \(\alpha>0\)，每个 \(u\) 的内层极大值有限且取到。又有 \(\mathcal L(0,v)\le0\le\mathcal L(u,0)\)，所以原点是全局鞍点。

例如，可取有限个非负权重 \(w_{ij}\) 和向量 \(d_{ij}\)，令
\[
 \phi_i(s)=\sum_j w_{ij}(1-\cos\langle d_{ij},s\rangle),\qquad
 a\ge\max_i\left\|\sum_j w_{ij}d_{ij}d_{ij}^{\mathsf T}\right\|.
\]
因 \(\nabla^2\phi_i\) 介于相应矩阵及其负矩阵之间，梯度为 \(a\)-Lipschitz，且在原点为零。取标准基、权重 \(5\)、\(\alpha=1,\ \kappa\ge14\)，便得到[现稿中的非凸非凹鞍点例](../../../发表成果整理/DD/sections/parameters.tex)。在该例的任一分量中令一个坐标等于 \(\pi\)，相应二阶导数即为 \(-4\)。

### 原算子估计与全部近端根

记 \(y=(u,v)\)，定义
\[
 K=\begin{pmatrix}0&-B^{\mathsf T}\\ B&0\end{pmatrix},\qquad
 E(y)=(\nabla\phi_1(u),\nabla\phi_2(v)),\quad
 F(y)=(\nabla_u\mathcal L,-\nabla_v\mathcal L)=(\alpha I+K)y+E(y).
\]
以下均为 \(x=y+\lambda F(y)\) 的完整近端对，\(\lambda>0\)。这是同一原始–对偶算子的隐式近端步。与 [2.2 的 CP 分裂](top_tier_track2_split.md#track-2-2) 相比，这里直接求联立方程，允许每步改变 \(\lambda\)。

**定理 1。** 对满足 (1)–(2) 的模型，\(S=\operatorname{zer}F=\{0\}\)。原算子的全局真残差界与角度条件为
\[
 \|y\|\le\ell r_F(y),\quad r_F(y)=\|F(y)\|,\qquad
 \langle F(y),y\rangle\ge-\theta\|F(y)\|\,\|y\| ,
\]
其中可取
\[
 \boxed{\ell=\frac1{D-a},\qquad
 \theta=\frac{a\kappa-\alpha\sqrt P}{D^2},\qquad
 b=\sqrt{1-\theta^2}=\frac{\alpha a+\kappa\sqrt P}{D^2}.}
 \tag{3}
\]
每个 \(\lambda>0\) 和每个输入 \(x\) 均有近端根。若两个 \(\nabla\phi_i\) 还都是 \(a\)-Lipschitz，则根唯一。全部根均满足
\[
 \|x\|\ge R(\lambda)\|y\|,\qquad
 R(\lambda)=\sqrt{(1+\alpha\lambda)^2+\kappa^2\lambda^2}-a\lambda>0 .
 \tag{4}
\]

**证明。** 因 \(K\) 斜对称且 \(\|Ky\|\ge\kappa\|y\|\)，故
\(\|(\alpha I+K)y\|^2=\alpha^2\|y\|^2+\|Ky\|^2\ge D^2\|y\|^2\)。
结合 \(\|E(y)\|\le a\|y\|\)，得到 (3) 的残差界和零点唯一性。任一鞍点都满足一阶条件，故鞍点也唯一。

对 \(y\ne0\)，取正交单位向量 \(e=y/\|y\|,\ f=Ky/\|Ky\|\)。由 (3) 的显式公式和 \(a>\alpha\) 得 \(0<\theta<1,\ b>0,\ b^2+\theta^2=1,\ \alpha b+\kappa\theta=a\)。因此单位向量 \(n_0=be+\theta f\) 满足
\[
 \langle F(y),n_0\rangle\ge(\alpha b-a)\|y\|+\theta\|Ky\|\ge0.
\]
写 \(e=bn_0+\theta(\theta e-bf)\)，括号内向量为单位向量，故 \(\langle F(y),e\rangle\ge-\theta\|F(y)\|\)。原点处两式均成立。

令 \(H_\lambda=(1+\alpha\lambda)I+\lambda K\)，\(d_\lambda=\sqrt{(1+\alpha\lambda)^2+\kappa^2\lambda^2}\)。同一正交恒等式给 \(\|H_\lambda y\|\ge d_\lambda\|y\|\)，故 \(H_\lambda\) 可逆。由 \(d_\lambda>\lambda D>\lambda a\)，对 \(x=H_\lambda y+\lambda E(y)\) 用反三角不等式即得 (4)。反过来，对给定 \(x\)，连续映射
\[
 y\longmapsto H_\lambda^{-1}(x-\lambda E(y))
\]
把以原点为心、半径 \(\|x\|/R(\lambda)\) 的闭球映入自身，因为其范数至多为 \((\|x\|+\lambda a\|y\|)/d_\lambda\)。由 Brouwer 不动点定理得到根，\(x=0\) 时唯一根为零。若 \(E\) 为 \(a\)-Lipschitz，映射的 Lipschitz 常数不超过 \(\lambda a/d_\lambda<1\)，故也给出全局收敛的求根迭代。

### 给定距离比时的四个步长下界

固定 \(0<r<1\)，要求每个近端根都满足 \(\|y\|\le r\|x\|\)。下列各个下界都是闭端点。

**保留联合结构。** 由 (4)，\(R(\lambda)\ge1/r\) 等价于
\[
 P\lambda^2+2(\alpha-a/r)\lambda+1-r^{-2}\ge0 .
\]
解此二次不等式得到
\[
 \boxed{\lambda\ge\lambda_{\rm joint}(r)=
 \frac{a/r-\alpha+\sqrt{(a/r-\alpha)^2+P(r^{-2}-1)}}{P}.}
 \tag{5}
\]
存在某个一致距离比 \(r<1\) 的充分条件为 \(\lambda>2(a-\alpha)/P\)。下文在同一光滑模型上证明这两条界对整个类都不可改进。

**只保留真残差与角度。** 令 \(t=\|x\|,\ h=\|y\|,\ s=\|x-y\|\)，则
\[
 t^2\ge h^2+s^2-2\theta hs,\qquad s\ge\lambda h/\ell,\qquad s\le t/b .
 \tag{6}
\]
最后一式来自配方 \((h-\theta s)^2+b^2s^2\)。这里目标是单点，故 \(h\) 恰为输出距离。若 \(h>0\)，在 \(\xi=s/h\ge\theta\) 上，\(1+\xi^2-2\theta\xi\) 非减。令它至少为 \(r^{-2}\)，得单点目标下的充分条件
\[
 \lambda\ge\lambda_{\rm pt}(r)=\ell\bigl(\theta+\sqrt{\theta^2+r^{-2}-1}\bigr).
 \tag{7}
\]
若 \(h=0\)，所求距离比自动成立。若只用[现稿的一般目标角度定理](parameter_selection.md#dd-parameter-raw-angle)，对应条件为
\[
 \lambda\ge\lambda_{\rm ang}(r)=
 \begin{cases}
 \lambda_{\rm pt}(r),&\theta\le r/\sqrt{1+r^2},\\
 \ell/(rb),&\theta>r/\sqrt{1+r^2}.
 \end{cases}
 \tag{8}
\]
第二支可直接由 \(h\le\ell s/\lambda,\ s\le t/b\) 得到。

**先换成固定二次缺陷。** 由 (6) 得 \(t^2\ge2(1-\theta)hs\)，故所有 \(\lambda>0\) 共享
\[
 \langle x-y,y\rangle\ge-\sigma t^2,\qquad
 \sigma=\frac{\theta}{2(1-\theta)} .
\]
代入 [DD1 的目标比反演](parameter_selection.md#dd-parameter-inversion)，得
\[
 \lambda\ge\lambda_{\rm fix}(r)=\frac{\ell}{r}
 \begin{cases}
 \sqrt{1-r^2+2\sigma},&\sigma\le r(1+r),\\[2pt]
 (1+\sqrt{1+4\sigma})/2,&\sigma>r(1+r).
 \end{cases}
 \tag{9}
\]
确实，固定缺陷给 \(h^2+s^2\le(1+2\sigma)t^2\) 和 \(s^2-st\le\sigma t^2\)。结合 \(s\ge\lambda h/\ell\) 后，两式分别给出 (9) 内的两个候选下界。取较小者，交点为 \(\sigma=r(1+r)\)。

**变参数轨道。** 由定理 1，任取初值，逐步选取满足上述任一充分条件的 \(\lambda_k\) 与任一完整近端输出 \(x^{k+1}\)，均有
\[
 \|x^k\|\le r^k\|x^0\|,\qquad
 \sum_{j\ge k}\|x^{j+1}-x^j\|\le\frac{\|x^k\|}{(1-r)b}.
\]
第一式来自逐步缩距，第二式把 (6) 的步长界沿尾段求和即可。这些结论无需局部初值或预先选定根分支。

<a id="track-3-1-sharp"></a>
### 同一光滑非凸非凹模型上的锐性

固定上述任意 \(B,\alpha,a\)，取任意 \(\omega_1,\omega_2>0\)，令
\[
 \phi_i(s)=\frac a{\omega_i}\left(1-\cos\frac{\omega_i\|s\|^2}{2}\right),\qquad
 \nabla\phi_i(s)=a\sin\left(\frac{\omega_i\|s\|^2}{2}\right)s .
 \tag{10}
\]
此模型满足 (2)。在正弦取 \(-1\) 的球面上，余弦为零，故 \(\nabla^2g_i=(\alpha-a)I\prec0\)。因此 (1) 关于 \(u\) 非凸、关于 \(v\) 非凹。此处 \(F\) 也不单调，因为在第一分量的该球面上，沿任意非零方向 \((d,0)\) 有 \(\langle DF(y)(d,0),(d,0)\rangle=(\alpha-a)\|d\|^2<0\)。定理 1 仍保证全域近端覆盖。

**定理 2。** 对同一固定模型 (10)，(3) 的 \(\ell,\theta\) 分别是最小全局常数，(9) 所用的 \(\sigma\) 是跨全部 \(\lambda>0\) 的最小共同二次缺陷系数。对每个固定 \(\lambda>0\) 有
\[
 \sup_{\substack{x\ne0\\y\in(I+\lambda F)^{-1}(x)}}\frac{\|y\|}{\|x\|}=\frac1{R(\lambda)} .
 \tag{11}
\]
故 (5) 是该模型保证全部输出达到目标比 \(r\) 的充要条件，也是满足 (1)–(2) 的全类统一阈值。

**证明。** 取单位奇异向量 \(d_1,d_2\)，使 \(Bd_1=\kappa d_2,\ B^{\mathsf T}d_2=\kappa d_1\)。取 \(U,V>0\)，令
\[
 y=(U d_1,-V d_2),\quad
 U^2=(4j+3)\pi/\omega_1,\qquad V^2=(4k+1)\pi/\omega_2,\qquad j,k\in\mathbb N .
\]
在这些点 \(E(y)=(-aU d_1,-aV d_2)\)。记 \(\gamma=\arctan(V/U)\)，则在 \((d_1,0),(0,d_2)\) 张成的平面内，取正交单位基 \(e=y/\|y\|,\ f=Ky/\|Ky\|\)，有
\[
 \frac{F(y)}{\|y\|}
 =(\alpha-a\cos(2\gamma))e+(\kappa-a\sin(2\gamma))f .
 \tag{12}
\]
对任意 \(0<\gamma_*<\pi/2\)，令 \(j\to\infty,\ k/j\to(\omega_2/\omega_1)\tan^2\gamma_*\) 即得 \(\gamma\to\gamma_*\)。让 \(k/j\) 趋于零或无穷也可逼近两端。以下各次取极限只改变受检图点，保持模型及全部参数不变。

- 让 \((\cos(2\gamma),\sin(2\gamma))\to(\alpha,\kappa)/D\)，则 \(\|F(y)\|/\|y\|\to D-a\)，故 (3) 的 \(\ell\) 不可减小。
- 让该单位向量趋于 \((b,\theta)\)，则 (12) 的系数趋于 \(\sqrt P(-\theta,b)\)，故最小角度常数为 \(\theta\)。在同一列上固定 \(\lambda=1/\sqrt P\)，取 \(x=y+\lambda F(y)\)。此时 \(\|x-y\|/\|y\|\to1\)，故 \(-\langle x-y,y\rangle/\|x\|^2\to\theta/[2(1-\theta)]\)，证明共同 \(\sigma\) 的锐性。
- 固定任意 \(\lambda>0\)，让该单位向量趋于 \((1+\alpha\lambda,\kappa\lambda)/d_\lambda\)。则 \(\|y+\lambda F(y)\|/\|y\|\to d_\lambda-a\lambda\)，结合 (4) 即得 (11)。

特别地，\(0<\lambda<2(a-\alpha)/P\) 时存在扩距的实际近端对。等号处最坏距离比的上确界为 \(1\)，仅排除统一严格收缩。

<a id="track-3-1-gain"></a>
### 步长改进量

取 \(\alpha=1,\ a=5,\ \kappa=7,\ r=1/2\)。由 (3) 得 \(\ell=(1+\sqrt2)/5,\ \theta=3/5,\ b=4/5\)，最小共同 \(\sigma=3/4\)。对 (10) 的同一非单调原图，四种计算如下。

| 所用信息 | 保证半距的步长下界 | 近似值 |
| --- | --- | ---: |
| 共同二次缺陷与真残差 (9) | \(3\ell\) | 1.449 |
| 一般目标角度 (8) | \(5\ell/2\) | 1.207 |
| 单点目标角度 (7) | \((3+2\sqrt{21})\ell/5\) | 1.175 |
| 原联合结构 (5) | \((9+2\sqrt{39})/25\) | 0.860 |

相对共同二次缺陷，保留一般角度信息使下界降低 \(1/6\)，利用联合结构则降低约 \(40.7\%\)。前三行比较相应充分判据，最后一行由 (11) 给出真实最优下界。

**单独针对 \(\lambda=1\) 优化缺陷也有差距。** 由 (11)，此时真实最坏距离比为 \(1/(\sqrt{53}-5)<1/2\)。在 (12) 中让 \((\cos(2\gamma),\sin(2\gamma))\to(3/5,4/5)\)，则 \(F(y)/\|y\|\) 的系数趋于 \((-2,3)\)，而 \(x/\|y\|\) 的系数趋于 \((-1,3)\)。因此任一覆盖 \(\lambda=1\) 所有输出的二次缺陷系数都至少为 \(2/10=1/5\)。将 \(\lambda=1,\ r=1/2\) 与最优 \(\ell\) 代入 (9)，则要求
\[
 \sigma\le \frac1{8\ell^2}-\frac38=\frac{72-50\sqrt2}{8}<\frac15 .
\]
这里 \(\sigma>3/4\) 的第二支也不可能通过，因为它所需的步长大于 \(3\ell>1\)。因此把候选集缩到 \([1,\infty)\)，甚至只保留参数 \(1\)，该二次缺陷与线性误差界的分开估计仍不能证明半距。这一比较针对所列的 DD1 反演公式。
