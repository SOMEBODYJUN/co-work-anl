# 迁移席 · 无周期方向模型和有限网格的原近端证书

**状态。** 固定 [RUN 规格](../SPEC.md) 与 f56f40bbf。以下为待交叉复核的自足推导。给任意预设整数 \(N\ge1\)，构造一个固定全域完整近端模型。其所有轨道原范数趋零且有限长，但前 \(N\) 个块长度均有真实扩张。扩张甚至在任意固定范数中成立。有限方向网格给严格证书，并能直接容纳原算子的真图扰动。

<a id="aperiodic-proximal-model"></a>
## 1. 一个模型逐一排除前 \(N\) 步，且方向无周期

固定 \(\lambda>0\)。平面取极坐标，令
\[
\alpha=1/N,\qquad \mu=\alpha/2,\qquad h(\theta)=\cos\theta,\quad
g(\theta)=-\mu+h(\theta)-h(\theta+\alpha),\qquad A(\theta)=e^{g(\theta)}.
\]
定义 \(J(0)=0\) 和
\[
J(re^{i\theta})=rA(\theta)e^{i(\theta+\alpha)},\qquad
F=(J^{-1}-I)/\lambda .
\tag{T1}
\]
每个射线缩放连续正，因而 \(J\) 是全域同胚。它及其逆在零以外光滑，且由光滑角函数、有界正径因子及齐次性可得全局 Lipschitz。具有 Lipschitz 球面系数的齐次映射可用半径差与 \(\min(r,s)|u-v|\le2|ru-sv|\) 分别估计。\(F\) 为全域连续单值原算子，所有完整原根恰为 \(J\)。因 \(\alpha\not\equiv0\pmod{2\pi}\)，精确零集仅有 \(S=\{0\}\)。对任何输出 \(y=J(x)\)，完整真残差为 \(r_F(y)=|x-y|/\lambda\)。

设 \(a_\pm=\exp(-\mu\pm2\sin(\alpha/2))\)。全域真实 DD1 两项预算可取
\[
L=\max_{a\in[a_-,a_+]}\frac{a}{\sqrt{1+a^2-2a\cos\alpha}},
\quad
\sigma=a_+^2-a_+\cos\alpha,\quad
\psi(\rho)=\lambda L\rho,\quad \Phi(t)=-\sigma t^2 .
\tag{T2}
\]
首式由完整真残差得到，分母至少 \(\sin\alpha>0\)。锚为 \(0\)，锚缺陷的无量纲项是 \([a^2-a\cos\alpha]_+\)，正部在 \(a>\cos\alpha\) 递增，且 \(a_+>1\)，所以两项皆是最优预算。这两个原指数是合法原数据，严格逐步降距门在该模型不成立。

沿任何真轨道，
\[
|J^n(re^{i\theta})|/r
 = \exp[-n\mu+h(\theta)-h(\theta+n\alpha)],\qquad
\sup_{\theta}|J^n(re^{i\theta})|/r
 = \exp[-n\mu+2|\sin(n\alpha/2)|].
\tag{T3}
\]
当 \(1\le n\le N\)，设 \(u=n\alpha/2\in(0,1/2]\)。由 \(\sin u\ge u-u^3/6\ge23u/24\)，第二项严格大于 \(1\)。这一方向可在任意正半径实现，缩窗无法令原块全体边降距。另一方面，\(|J^n(x)|\le e^2 e^{-\mu n}|x|\)，故真实总长不超过 \(e^2(1+a_+)|x|/(1-e^{-\mu})\)，且所有点趋零。\(N\) 可任取，选定后始终使用同一完整 \(F\)。由于 \(2\pi\) 为无理数，方向旋转 \(\alpha=1/N\) 不能有任何正周期。全体方向轨道的平均对数比恰为 \(-\mu\)，由 (T3) 逐条取极限。

**固定范数也不能认证前 \(N\) 步。** 对任意固定范数，令 \(p(\theta)=\log\|e^{i\theta}\|\)，其周期为 \(\pi\)。第 \(n\) 块在 \(\theta\)、\(\theta+\pi\) 上的两对数范数比取最大值，得到
\[
-n\mu+|h(\theta)-h(\theta+n\alpha)|+
p(\theta+n\alpha)-p(\theta).
\]
对均匀角积分，最后差为零，第一两项的平均为
\(-n\mu+(4/\pi)\sin(n\alpha/2)>0\)，因为上一段的正弦下界及 \(\pi<23/6\)。因此在这一固定范数中确有一个原块扩张。论证也适用于连续偶对称的正齐次半径函数。允许非线性坐标时，\(T(re^{i\theta})=re^{h(\theta)}e^{i\theta}\) 是全域同胚，直接给 \(TJT^{-1}=e^{-\mu}R_\alpha\) 和相容度量 \(d_T(x,y)=|T(x)-T(y)|\) 的收缩。这是本模型最强的直接基线，已给准确率。

**与库内旧检验的严格比较。** 对 \(1\le n\le N\)，即使把 \(J^n\) 重新完整实现为独立原近端 \(F^{[n]}=((J^n)^{-1}-I)/\lambda\)，其全局或任意小窗的一致降距仍因 (T3) 在真实边失败，因此 C430 的逐边最优补偿、C472 的最坏径向证书都不能给这个块严格下降。C486 的无方向包为
\[
K=\{a e^{i\alpha},a e^{-i\alpha}:a\in[a_-,a_+]\}.
\]
其齐次代表重新使用 \(a_+e^{i\alpha}\) 会发散，且从 C485 读出的两项最优指数与原模型相同。相对于旧方向反例的两步恢复，本例在无真实周期的方向图上排除了每个预先给定的有限块检查深度。\(n\mu>2\) 时长块的直接 Euclidean 检查可过。

<a id="angular-grid-witness"></a>
## 2. 保守网格认证与收敛速度

取 \(M\) 个等弧闭格 \(I_i\) 及各自中心 \(\theta_i\)，宽 \(\Delta=2\pi/M\)。只要存在 \(\theta\in I_i,\theta+\alpha\in I_j\)，就保留 \(i\to j\)，令其权 \(w_{ij}\) 为满足这两个角条件的全部 \(g(\theta)\) 上确界。旋转是精确的原方向边，所以任意真实路径映到一条同长度格路径，且对数径向比不超过格权之和。中心势 \(h_i=h(\theta_i)\) 给每条保守边
\[
w_{ij}+h_j-h_i\le -\mu+\Delta.
\tag{T4}
\]
这是两个端点各至多 \(\Delta/2\) 的 Lipschitz 误差。由望远镜，格图的最大环均值 \(\beta_M\le-\mu+\Delta\)。反向 \(\beta_M\ge-\mu\)：任意真路径有极限平均 \(-\mu\)，若有限格图的所有环均更低，删环仅剩长度小于 \(M\) 的有界权前缀，会与该真路径矛盾。因此 \(\beta_M\to-\mu\)，误差至多一格宽。取 \(M=32N\)，则 \(\Delta=\pi/(16N)<1/(4N)\)，确切证书为 \(\beta_M<-1/(4N)\)。这里格环允许虚假的闭合，却提供方向原图的严格可核上界。

给定 \(N\) 的计算只需圆格边与权。此格宽下，角增量恰为 \(16/\pi\in(5,6)\) 格，所以从格 \(i\) 只到 \(i+5,i+6\)（下标取模）。在未取模整数指标上，交区间两端为 \(\max(i\Delta,j\Delta-\alpha)\)、\(\min((i+1)\Delta,(j+1)\Delta-\alpha)\)。目标 \(g(\theta)=-\mu+2\sin(\alpha/2)\sin(\theta+\alpha/2)\) 的上确界由区间端点和可能在内的正弦峰取得。用有限图最大环均值复算，浮点值仅作诊断，严格号由 (T4) 给出。

| \(N\) | \(M\) | 格图最大环均值 | 方向真值 \(-\mu\) | 第 \(N\) 步最大原半径比 |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 32 | -0.4109014679 | -0.5000000000 | 1.5822550514 |
| 4 | 128 | -0.1085678019 | -0.1250000000 | 1.5822550514 |
| 16 | 512 | -0.0275025780 | -0.0312500000 | 1.5822550514 |
| 32 | 1024 | -0.0137822026 | -0.0156250000 | 1.5822550514 |

    from math import ceil, exp, pi, sin

    def check(n):
        m, alpha = 32 * n, 1 / n
        mu, mesh = alpha / 2, 2 * pi / m
        edges = []
        for i in range(m):
            for j in (i + 5, i + 6):
                lo = max(i * mesh, j * mesh - alpha) + alpha / 2
                hi = min((i + 1) * mesh, (j + 1) * mesh - alpha) + alpha / 2
                peak = pi / 2 + 2 * pi * ceil((lo - pi / 2) / (2 * pi))
                maximum = 1 if peak <= hi else max(sin(lo), sin(hi))
                edges.append((i, j % m, -mu + 2 * sin(alpha / 2) * maximum))
        # The graph is strongly connected, since residues 5 and 6 generate Z/m.
        unreachable = float("-inf")
        paths = [[0] + [unreachable] * (m - 1)]
        for _ in range(m):
            next_row = [unreachable] * m
            for i, j, weight in edges:
                next_row[j] = max(next_row[j], paths[-1][i] + weight)
            paths.append(next_row)
        cycle_mean = max(
            min(
                (paths[m][j] - paths[k][j]) / (m - k)
                for k in range(m) if paths[k][j] != unreachable
            )
            for j in range(m) if paths[m][j] != unreachable
        )
        assert -mu - 1e-10 <= cycle_mean <= -mu + mesh + 1e-10
        return cycle_mean, exp(-n * mu + 2 * sin(n * alpha / 2))

    for n in (1, 4, 16, 32):
        print(n, *(f"{value:.10f}" for value in check(n)))

<a id="true-graph-angular-perturbation"></a>
## 3. 非齐次真图扰动，所有完整根仍由网格认证

取连续单值 \(E:\mathbb C\to\mathbb C\)，使 \(|\lambda E(y)|\le\eta|y|/a_+\) 于全域，固定 \(0\le\eta\le\mu/16\)，并令 \(G=F+E\)。给任何输入 \(x\)，连续映射 \(y\mapsto J(x-\lambda E(y))\) 把半径 \(a_+|x|/(1-\eta)\) 的闭球送入自身，因此 Brouwer 给出原根。对于**每个**完整原根，写
\[
x_*=(I+\lambda F)y,\qquad x=x_*+\lambda E(y),\qquad y=J(x_*).
\]
便有 \(|x-x_*|\le\eta|x_*|\)。零输入只允许 \(y=0\)。非零边有 \(x,x_*,y\ne0\)。若令 \(\tau=\arcsin\eta,\ \ell=-\log(1-\eta)\)，则
\[
d_{\mathbb S^1}(\arg x,\arg x_*)\le\tau,\qquad \log(|x_*|/|x|)\le\ell.
\]
第一条由复数 \(x/x_*\) 落在圆心 \(1\)、半径 \(\eta\) 的圆盘上得到。对格 \(i\to j\)，保留任一可能 \(\theta_*=\arg x_*\)，使 \(d(\theta_*,I_i)\le\tau,\ \theta_*+\alpha\in I_j\)，权取 \(\sup g(\theta_*)+\ell\)。每条完整出边都被保守覆盖。中心势满足 (T4) 的扰动版
\[
w_{ij}+h_j-h_i\le-\mu+\Delta+\tau+\ell<-\mu/4.
\]
原因是 \(\Delta<\mu/2\)、\(\tau+\ell\le4\eta\le\mu/4\)。这给任意选择的实际全程几何径向界和有限原长，因为每步物理步长至多 \((1+a_+/(1-\eta))|x|\)。由对同方向的驻定边也有严格支付，可知精确零集仍仅为 \(\{0\}\)。因为 \(G\) 单值，
\[
r_G(y)=|G(y)|\ge \frac{\sin\alpha-\eta/a_+}{\lambda}|y|>0
\quad(y\ne0).
\]
此式从 \(x_*/y\) 位于角 \(-\alpha\) 的射线得到，用的是完整真输出残差。锚定的无量纲缺陷统一可取 \(a'_+(1+a'_+)\)，其中 \(a'_+=a_+/(1-\eta)\)。本节允许实际完整近端为多值。

若还取 \(E(y)=o(|y|)\)，则所有完整根满足 \(y=J(x)+o(|x|)\)，在 \(x\downarrow0\) 一致，因为根有统一线性帽且 \(J\) Lipschitz。归纳得对固定 \(n\)，初值 \(ru\) 的全部实际 \(n\) 步终点均为 \(rJ^n(u)+o(r)\)。因此 (T3) 的前 \(N\) 个扩张见证在足够小的同一原图上仍可兑现。在每个固定范数中选相应扩张方向，结论同样成立。\(E(y)=\varepsilon |y|y/(1+|y|)\)、\(0<\lambda\varepsilon\le\eta/a_+\) 是一个明确非齐次实例。全域帽同时处理完整根和 Brouwer 覆盖。一般仅近零扰动需要另核远处原图不会送来额外根。

## 先例和本轮差量

- 连续权、轨道空间和最大遍历平均属于既有理论。Jenkinson–Li–Liao–Zhang, arXiv:2503.18092v2 (2025-06-02), Theorem 3.3 已给紧多值上半连续系统上的最大时均与最大测度均值认同，第 4 节 Definition 4.1 及 Proposition 4.13 给相接边的图系统。可把这里的带权方向边作为状态，对下一条相接边取紧闭纤维，直接使用这些框架。该文第 6 节的精确 Hölder 势断言另需开放、扩张，当前等距方向旋转不满足扩张。见 [原文](https://arxiv.org/pdf/2503.18092v2)。
- 有限图的环均值及上述数值复算采用 Karp 型动态规划。这里的结论把保守格覆盖和可验证误差接回**同一个固定完整原近端**，并证明前 \(N\) 个块在任意固定范数下的实际严格分离。见 [Karp 原件](https://digicoll.lib.berkeley.edu/record/138411?ln=en)。
- 本例的直接非线性适配度量给精确收缩。网格额外提供有限检查、可收紧的误差、对原完整多根近端的扰动支持，以及无周期情形下用保守环的检验。外部公开优先性只核验上述明确重合，未穷尽。
