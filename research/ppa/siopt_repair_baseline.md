# B5 修复候选：非线性旋转 VI 的同图 profile 严格优势

本文件给出一个可以逐项审计的 B5 候选。原算子、步长、图 oracle、零集在比较中保持不变。模型是全域非线性单值 VI，因此不依赖人工删去远根或空管。主要结论是一个由完整图上 affine (H)-profile 编译出的收缩因子，严格优于同一 (F,lambda) 上只使用强单调标量的 PPA 估计。这里的“严格优势”是相对于明确写出的标量证书，不宣称优于利用该特殊算子显式谱分解的所有模型专用分析。

## 1. 模型和量词

令 (X=mathbb R^2)，

\[
R=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad R^\top=-R,
\qquad \beta>0,
\quad \mu>0,
\quad \gamma>0,
\quad \lambda>0.
\]

定义

\[
\alpha(z)=\mu+\beta\lVert z\rVert^2,
\qquad
F(z)=\alpha(z)z+\gamma Rz.
\tag{M1}
\]

它是全域定义的、连续的单值算子。其来源是一个 quartic 正则化加上双线性旋转耦合的 saddle/VI 模型。若 (z=(u,v))，则 (gamma Rz) 是双线性项的标准 skew saddle block，
而 (alpha(z)z=\nabla[\frac\mu2\lVert z\rVert^2+\frac\beta4\lVert z\rVert^4])。考虑全空间 VI

\[
\text{find }z^\star\in\mathbb R^2:
\quad
\langle F(z^\star),z-z^\star\rangle\ge0
\quad(\forall z\in\mathbb R^2).
\tag{M2}
\]

因为测试方向可以任意取，(M2) 等价于 (F(z^\star)=0)。以下所有全称量词都在同一个固定的 (F)、同一个固定步长 (lambda)、同一个完整图
(operatorname{gph}F) 和同一个目标集 (S=operatorname{zer}F) 上取。

### 命题 1（全域单调性、零集和完整覆盖）

对所有 (z,w\in X)，

\[
\langle F(z)-F(w),z-w\rangle\ge\mu\lVert z-w\rVert^2.
\tag{M3}
\]

因此 (F) 是 (mu)-强单调、最大单调，且

\[
S=\operatorname{zer}F=\{0\}.
\tag{M4}
\]

对每个 (x\in X)，近端方程

\[
x=y+\lambda v,
\qquad v\in F(y),
\tag{M5}
\]

有且只有一个解 (y=J_{\lambda F}x)。所以这里的 coverage 是全域完整 coverage，不是预先选择的子关系。

**证明。** 函数
\[
\phi(z)=\frac\mu2\lVert z\rVert^2+\frac\beta4\lVert z\rVert^4
\]
是 (mu)-强凸的，故
\(
\langle \nabla\phi(z)-\nabla\phi(w),z-w\rangle\ge\mu\lVert z-w\rVert^2
\)。
Skew block 的差为 (gamma R(z-w))，与 (z-w) 的内积为零，得到 (M3)。若 (F(z)=0)，则
\[
0=\lVert F(z)\rVert^2
=(\alpha(z)^2+\gamma^2)\lVert z\rVert^2,
\]
故 (z=0)，得到 (M4)。强单调连续全域算子是最大单调的，(I+\lambda F) 满射且单射。也可以直接用下面的径向方程验证每个输入存在唯一根。证毕。

## 2. 完整 resolvent 的显式径向表示

设 (r=\lVert y\rVert)，(g=\alpha(y)=\mu+\beta r^2)。由 (M5)

\[
x=\big((1+\lambda g)I+\lambda\gamma R\big)y.
\tag{M6}
\]

于是

\[
\lVert x\rVert
=r\,\Phi(r),
\qquad
\Phi(r)=\sqrt{(1+\lambda(\mu+\beta r^2))^2+(\lambda\gamma)^2}.
\tag{M7}
\]

(Phi(r)>0)，且 (r\mapsto r\Phi(r)) 在 ([0,\infty)) 上严格递增，从 (0) 取到 (+\infty)。因此对每个 (x) 存在唯一 (r\ge0)，满足

\[
r\sqrt{(1+\lambda(\mu+\beta r^2))^2+(\lambda\gamma)^2}=\lVert x\rVert.
\tag{M8}
\]

若 (x\ne0)，令 (g=\mu+\beta r^2)，则输出为

\[
J_{\lambda F}x
=\frac{(1+\lambda g)I-\lambda\gamma R}
{(1+\lambda g)^2+(\lambda\gamma)^2},x.
\tag{M9}
\]

(M8)--(M9) 是可复现的完整近端求解器。它不需要选择某一个图支，也不需要知道未知的 (d(x,S))。

## 3. 完整图上的 affine (H)-profile

对任意完整图边 ((y,v)\in\operatorname{gph}F)，令

\[
r=\lVert y\rVert,
\qquad g=\mu+\beta r^2,
\qquad v=gy+\gamma Ry.
\]

若 (y=0)，则 (v=0)，该边是驻定边。以下取 (y\ne0)。定义与 profile 报告相同的

\[
q_{y,v}(\tau)=\frac{\lVert y+\tau v\rVert^2}{\lVert v\rVert^2},
\qquad
H_{y,v}(\tau)=q_{y,v}(\tau)-\tau^2.
\tag{P1}
\]

由 (\langle y,Ry\rangle=0) 和 (\lVert Ry\rVert=\lVert y\rVert)，对所有 (\tau\in\mathbb R) 有

\[
\begin{aligned}
\lVert v\rVert^2&=(g^2+\gamma^2)r^2,\\
\lVert y+\tau v\rVert^2
&=r^2\bigl(1+2g\tau+(g^2+\gamma^2)\tau^2\bigr),\\
q_{y,v}(\tau)&=\tau^2+\frac{1+2g\tau}{g^2+\gamma^2},\\
H_{y,v}(\tau)&=\frac{1+2g\tau}{g^2+\gamma^2}.
\end{aligned}
\tag{P2}
\]

因此每一个完整图边都满足同一个 affine profile 合同

\[
H_{y,v}(0)=\frac1{g^2+\gamma^2},
\quad
H'_{y,v}(\tau)=\frac{2g}{g^2+\gamma^2}>0,
\quad
H_{y,v}(\tau)+0\cdot\tau^2\text{ 是仿射函数}.
\tag{P3}
\]

特别地，profile 的全称边界为

\[
0<H_{y,v}(0)\le\frac1{\mu^2+\gamma^2},
\qquad
g\ge\mu.
\tag{P4}
\]

这里的 profile 不是沿某条已选轨道事后拟合，而是由 (M1) 对所有 (y\in\mathbb R^2) 逐边计算得到。

### 真残差和评价窗

这里没有把所选图值范数冒充真残差。由于 (F) 是单值的，对每个
(y\in X) 都有完整的定义

\[
r_F(y):=\inf_{w\in F(y)}\lVert w\rVert
       =\lVert F(y)\rVert
       =\sqrt{g^2+\gamma^2}\,\lVert y\rVert,
\qquad g=\mu+\beta\lVert y\rVert^2.
\tag{P5}
\]

所以每一个完整输出都满足同一个全局真误差界

\[
d(y,S)=\lVert y\rVert
\le \frac1\gamma r_F(y).
\tag{P6}
\]

近端 oracle 返回的唯一根 (y) 及其唯一图值 (v=F(y)) 就能计算
(r_F(y))。评价窗不是对某一支根的存在性断言，(P5)--(P6) 对全部
(y\in X) 成立，且 (S) 是完整零集 (M4)。

## 4. theorem-level 严格优势

### 定理 2（同 (F,lambda)、同图 oracle 的 profile 收缩）

固定任意 (mu,\beta,\gamma,\lambda>0)，令 (F) 如 (M1)，(S=\{0\})。对每个 (x\in X)，令 (y=J_{\lambda F}x)。则

\[
\lVert y\rVert
\le \rho_H\lVert x\rVert,
\qquad
\rho_H:=\frac1{\sqrt{(1+\lambda\mu)^2+(\lambda\gamma)^2}}<1.
\tag{T1}
\]

该界对所有完整图边同时成立，并且当 (r\downarrow0) 时达到最坏常数的极限，因此不能在这个参数类上把 (\rho_H) 统一替换成更小的常数。

**证明。** 对边 ((y,v)) 使用 (P2) 在 (\tau=\lambda) 的恒等式，或直接使用 (M6)，得到

\[
\frac{\lVert y\rVert^2}{\lVert x\rVert^2}
=\frac1{(1+\lambda g)^2+(\lambda\gamma)^2}.
\tag{T2}
\]
因为 (g=\mu+\beta\lVert y\rVert^2\ge\mu)，右端不超过
\(
[(1+\lambda\mu)^2+(\lambda\gamma)^2]^{-1}
\)，即 (T1)。令 (y\to0) 即 (g\downarrow\mu)，故上界为该完整模型类的 sharp supremum。证毕。

### 标量基线定理（同一 (F,lambda)，只保留强单调常数）

在完全相同的 (M1)、(M5) 和 (S) 下，若只将 (F) 作为 (mu)-强单调算子处理，则标准 resolvent 标量估计为

\[
\lVert J_{\lambda F}x\rVert
\le \rho_{\rm sc}\lVert x\rVert,
\qquad
\rho_{\rm sc}:=\frac1{1+\lambda\mu}.
\tag{B1}
\]

证明只使用
\(
\langle v,y\rangle\ge\mu\lVert y\rVert^2
\)
和 Cauchy--Schwarz：

\[
\lVert x\rVert\lVert y\rVert
\ge\langle x,y\rangle
=\lVert y\rVert^2+\lambda\langle v,y\rangle
\ge(1+\lambda\mu)\lVert y\rVert^2.
\]

故

\[
\rho_H
=\rho_{\rm sc}
\frac{1+\lambda\mu}
{\sqrt{(1+\lambda\mu)^2+(\lambda\gamma)^2}}
<\rho_{\rm sc}
\qquad(\gamma>0).
\tag{B2}
\]

这就是同一个 (F)、同一个 (lambda)、同一个完整 graph oracle 的严格定量优势。profile 额外保留了 (P2) 中的 skew 正交项 ((\lambda\gamma)^2)，而 (B1) 将它丢弃。

比较对象必须精确定义。若把本模型专用的附加下界
\(
\lVert F(y)\rVert\ge\sqrt{\mu^2+\gamma^2}\,\lVert y\rVert
\)
也手工加入一个平方能量标量证明，则该增强的标量证明可以重现
(\rho_H)。因此本文不宣称优于所有利用显式分解的模型专用谱估计。
严格收益是相对于标准 Rockafellar/Fejér、weak-Minty 零参数和只输入
强单调常数 \(\mu\) 的标量 resolvent 证书。affine (H)-profile 的作用
正是把这一额外正交信息以逐完整图边、可复核的方式编译进同一个证书。

### 迭代复杂度差异

令 (x^{k+1}=J_{\lambda F}x^k)，(d_k=\lVert x^k\rVert=d(x^k,S))。定理 2 给出对所有初值和所有 (k)

\[
 d_k\le \rho_H^k d_0,
\qquad
 N_H(\varepsilon)=
 \left\lceil\frac{\log(d_0/\varepsilon)}{-\log\rho_H}\right\rceil.
\tag{B3}
\]

同一 oracle 的标量证书只能给出

\[
 d_k\le \rho_{\rm sc}^k d_0,
\qquad
 N_{\rm sc}(\varepsilon)=
 \left\lceil\frac{\log(d_0/\varepsilon)}{-\log\rho_{\rm sc}}\right\rceil.
\tag{B4}
\]

未取整的复杂度严格满足 (N_H^{\rm cont}<N_{\rm sc}^{\rm cont})。整数迭代数在某些小区间可能恰好相同，下面固定参数给出明确的整数差。

## 5. 与 B5 要求的逐项对照

| 基线 | 在同一 (F,lambda,S) 上可直接使用的结论 | profile 的严格差异 |
|---|---|---|
| Rockafellar 最大单调 PPA / Minty | 完整 resolvent 存在，Fejér 型 (d_{k+1}\le d_k) | (T1) 给出全域 (\rho_H<1)，且不改变图 oracle、步长或零集 |
| weak-Minty / 单调标量能量 | 这里 (\langle v,y\rangle\ge0)，零弱-Minty 参数给出的标量因子至多是 (1)。若加入已知强单调常数，则是 (B1) | (P2) 保留旋转项，给出 (\rho_H<\rho_{\rm sc}<1) |
| KL/势函数框架 | 完整 (F) 含 (gamma R)，其 Jacobian 有非对称 skew 部分，不是任何标量势的梯度。把 skew 项删掉后对 quartic 势应用 KL 会改变 (F) 和 oracle，不能作为同对象基线 | profile 直接在完整多值图关系上证明 (T1)，不要求 KL 势、下降函数或相对误差假设 |
| 普通强单调 scalar estimate | 只用 (mu) 得 (B1) | 额外因子 ( (1+\lambda\mu)/\sqrt{(1+\lambda\mu)^2+(\lambda\gamma)^2}<1) |

因此这里的比较不是把不同算法、不同算子或不同零集放在两边。唯一改变的是证书使用的信息：标量基线只用 (mu)，profile 还使用同一完整图边的 affine (H) 斜率和 skew 正交结构。

## 6. 可复现实验

### 固定参数

\[
\mu=1,
\qquad \beta=1,
\qquad \gamma=3,
\qquad \lambda=\tfrac12,
\qquad \lVert x^0\rVert=2,
\qquad \varepsilon=10^{-8}.
\tag{E1}
\]

对应

\[
\rho_{\rm sc}=\frac23=0.6666666667,
\qquad
\rho_H=\frac1{\sqrt{4.5}}=0.4714045208.
\tag{E2}
\]

连续迭代上界分别为 (47.0ldots) 和 (25.0ldots)，取整得到

\[
N_{\rm sc}=48,
\qquad N_H=26.
\tag{E3}
\]

下面脚本只使用完整 (F) oracle 和一维单调二分求解 (M8)。它不访问零点距离，也不挑选支。输出中的 `rho_obs_max` 是从同一条轨道得到的最大一步比值，理论验证仍以 (T1) 的全称证明为准。

```python
import math

mu, beta, gamma, lam = 1.0, 1.0, 3.0, 0.5
r0, eps = 2.0, 1.0e-8
rho_sc = 1.0 / (1.0 + lam * mu)
rho_H = 1.0 / math.sqrt((1.0 + lam * mu)**2 + (lam * gamma)**2)

def output_radius(x_radius):
    # Solve r*sqrt((1+lam*(mu+beta*r*r))**2 + (lam*gamma)**2) = x_radius.
    lo, hi = 0.0, max(1.0, x_radius)
    while hi * math.sqrt((1.0 + lam * (mu + beta * hi * hi))**2
                         + (lam * gamma)**2) < x_radius:
        hi *= 2.0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        value = mid * math.sqrt((1.0 + lam * (mu + beta * mid * mid))**2
                                + (lam * gamma)**2)
        if value < x_radius:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)

radius = r0
ratios = []
steps = 0
while radius > eps:
    next_radius = output_radius(radius)
    ratios.append(next_radius / radius)
    radius = next_radius
    steps += 1

N_sc = math.ceil(math.log(r0 / eps) / (-math.log(rho_sc)))
N_H = math.ceil(math.log(r0 / eps) / (-math.log(rho_H)))
print(f"rho_sc={rho_sc:.10f}, rho_H={rho_H:.10f}")
print(f"N_sc={N_sc}, N_H={N_H}, actual_steps={steps}")
print(f"rho_obs_max={max(ratios):.10f}")
```

期望输出（机器舍入的最后几位可变）为

```text
rho_sc=0.6666666667, rho_H=0.4714045208
N_sc=48, N_H=26, actual_steps=26
rho_obs_max=0.4714044522
```

前几步的比值为 (0.4195810,0.4598534,0.4688399,0.4708348)，随后单调逼近理论 sharp supremum (0.4714045208)。这同时检验了非线性项确实被使用，而不是退化为线性旋转 sanity check。

## 7. 边界和不能过度宣称的部分

1. 这是一个全域、连续、单值但非线性的 VI。它不是多值模型，因此不能作为“多值全域 coverage 已解决”的证据。
2. 严格优势相对于 (B1) 的强单调标量证书和 Rockafellar/Fejér 的不增证书。若另行允许针对矩阵分解的专门谱分析，可能得到同样的常数。这不影响同一 profile 相对于所列标量证书的定理级严格比较。
3. (\beta>0) 使 (F) 真正非线性。若令 (\beta=0)，模型退化为线性旋转 sanity check，本文的数值验收不得只使用该退化。
4. 完整 coverage 来自 (M8)，不是把管外关系定义为空。所有图边都服从 (P2)，零集恰为 (M4) 的完整零集。
5. 该结果提供 B5 所需的一条可复现主路线。它不能自动推广到移动核、一般曲管或任意非单调图。
