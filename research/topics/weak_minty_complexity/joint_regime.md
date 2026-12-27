# Weak Minty 临界参数与查询数的联合 minimax 阶

<a id="wm-joint-minimax"></a>

固定 \(L,R>0\)、\(N\ge1\)、\(0\le\tau<1\)，令 \(\delta=1-\tau\)。对所有有限维全域 \(L\)-Lipschitz 映射 \(F:\mathbb R^d\to\mathbb R^d\)，假设存在算法未知的 \(x_*\)，满足
\[
 F(x_*)=0,\quad \|x_0-x_*\|\le R,\quad
 \langle F(x),x-x_*\rangle\ge-\frac{\tau}{L}\|F(x)\|^2\quad(\forall x).
\]
算法从 \(x_0\) 开始，作 \(N\) 次精确点查询，第 \(k+1\) 个查询点属于 \(x_0+\operatorname{span}\{F(x^0),\ldots,F(x^{k-1})\}\)，系数可任意依赖既有历史。最后可返回 \(x_0+\operatorname{span}\{F(x^0),\ldots,F(x^{N-1})\}\) 内任意点，含已查点，无须再作查询。令 \(\mathfrak M_N(\tau)\) 为确定性算法在全部维数和上述算子上的最坏输出平方残差的 minimax 值；维数可随 \(N,\delta\) 增长。上下界也分别约束最佳已查点；末次查询保证可预留一次重查。

**定理 C543-v1。** 对所有上述参数，
\[
 \boxed{\frac{L^2R^2}{2500^2(1+64\delta N)}
 \le\mathfrak M_N(1-\delta)
 \le L^2R^2\min\left\{1,\frac{18761}{\delta N}\right\}.} \tag{J}
\]
从而存在与 \(N,\delta,L,R\) 无关的正常数，使
\[
 \boxed{\mathfrak M_N(\tau)
 =\Theta\!\left(\frac{L^2R^2}{1+(1-\tau)N}\right).}
\]
这闭合的是**联合阶**：过渡预算为 \(N\asymp(1-\tau)^{-1}\)，长预算的必要幂次为 \(p=1\)。未给出锐乘法常数或精确有限预算曲线。上界为 LongTails 公开源码点值分支的重构；下界为下文的有理圆弧、有限矩与全域门控块拼接。先例归属和范围见 [逐项比较](prior_comparison.md#wm-prior-comparison)。本页没有使用真实预解、导数、已知零点或有限回答表插值。

下界构造是全域 Lipschitz 且零点唯一。其一般节点由有限维凸分离存在性给出；末节另给八组完全有理的有限实例。本页 v1 保留其原始范围；[C543-v2](blackbox_joint.md#wm-blackbox-joint)另用光滑向量门与谱副本完成光滑类和任意点随机查询的升级。固定维数仍开放。\(\tau\ge1\) 的精确平台仍见 [C541](explicit_phase.md#wm-span-plateau)。

## 公开点值上界的自足重构

沿用上文的定义，置 \(G=F/L\)，记 \(\delta=1-\tau\in(0,1]\)。在 \(N\) 次确定性跨度查询中，最佳已查点满足如下可达上界，因而同一上界也适用于允许额外跨度输出的 minimax 值。
\[
 \boxed{\ \min_{j<N}\|F(x^j)\|^2
 \le L^2R^2\min\left\{1,\frac{18761}{\delta N}\right\}.\ } \tag{5}
\]
这里 \(x^j\) 指下述分块算法的全部已查点。若要求最后一次查询也达到保证，\(N\ge2\) 时保留一次调用重查前 \(N-1\) 次中的最佳点，(5) 以 \(N-1\) 代 \(N\)。\(N=1\) 查初点。下文给出更直接的取整界与另一个适用于指定容差的停止规则。

**先例与范围。** (5) 是 [LongTails 固定版本](https://github.com/k3nfalt/longtails/tree/6dca8930d0e0a61bbcc6306d0057fef1ea514d0a/LongTails) 中点值分支的直接推论。具体为 Algorithms/FullRangeWeakMintyHalpern.lean 的 values，Proofs/FullRangeWeakMintyHalpernResidual.lean 的 energy_step、relative_error，Geometry 同系列文件的 moderate、large、project_progress，Execution 的 block、certified、value_accurate 及 Budget 的 value_margin_bound。原文 \(\rho_{\rm LT}=2\tau/L\)，故 \(1-\rho_{\rm LT}L/2=\delta\)。顶层 Theorems 的混合结果使用二阶模型。所取子引理 value_accurate（Execution 第 128 行起）仅要求 Lipschitz、锚点不等式、初距与参数范围。其辅助通道可令 \(J\equiv0\)，算法只用第一通道，既不接收导数，也不使用 \(x_*\)。假设 \(F(x_*)=0\) 在 (5) 只用于平凡上界。对该点值分支及其递归导入的仓库文件作源码检查，未发现额外公理声明或未证占位。上述公开入口的 58 个递归仓内模块已在指定 Lean 与 Mathlib 版本编译，十项公理依赖检查只含标准逻辑公理；详细范围见 [先例对比](prior_comparison.md#wm-prior-comparison)。下面独立重构实数算术中的证明。

### 每块算法与相对误差

置 \(t=\delta^{1/4}\)，\(K=\lceil 2+32/\sqrt\delta\rceil\)，\(B=2K+3\)。给定中心 \(c\)，从 \(p_0=c\) 做
\[
 p_{j+1}=c-\frac{j+1}{j+2}G(p_j),\qquad 0\le j<K.
\]
一次内循环返回 \(p_K,G(p_K)\)，含端点共计 \(K+1\) 次点查询。每块从 \(w\) 开始，第一块 \(w=x_0\)。

1. 查 \(b=G(w)\)。在 \(c=w-b/2\) 运行一次内循环，得 \(y,v=G(y)\)。
2. 若 \(t\|v\|\le\|b\|\)，取 \((p,g)=(y,v)\)。否则在 \(m=(w+2y)/3\) 再运行一次内循环，取 \((p,g)=(u,f)\)，其中 \(u\) 为第二个端点，\(f=G(u)\)。
3. 对所取的非零 \(g\)，令
   \[
   d(p,g)=\langle g,w-p\rangle/\|g\|-(1-\delta)\|g\|,
   \qquad w^+=w-d(p,g)g/\|g\|.
   \]
   任一已查零值可直接返回。所有运算只作仿射组合或使用已见回答，保持跨度。每块至多 \(B\) 次调用。

内循环无需假设预解单值或求得精确解。记 \(h_j=p_j-c,\ v_j=G(p_j),\ r_j=h_j+v_j\)，以及
\[
 E_j=\tfrac j2\|r_j\|^2+\langle r_j,h_j\rangle .
\]
代入 \(h_{j+1}=-(j+1)v_j/(j+2)\)，展开内积得
\[
 (j+2)E_{j+1}-(j+1)E_j
 =\tfrac{(j+1)(j+2)}2
 \big(\|v_{j+1}-v_j\|^2-\|h_{j+1}-h_j\|^2\big)\le0 .
\]
由 \(E_0=0\)，有 \((K/2+1)\|r_K\|^2\le\langle r_K,v_K\rangle\)。从而
\[
 \|r_K\|\le\tfrac{2}{K+2}\|v_K\|\le t^2\|v_K\|/16.
 \tag{6}
\]

### 两个端点的几何估计

证明每块均有 \(d(p,g)\ge t\|b\|/16\)。置 \(r=y-c+v\)，\(\mathcal L(p,g;q,h)=\|p-q\|^2-\|g-h\|^2\)，对所用两个图点有 \(\mathcal L\ge0\)。

若 \(t\|v\|\le\|b\|\)，直接代入 \(y-w=r-v-b/2\) 得
\[
 d(y,v)\|v\|=\delta\|v\|^2+\tfrac18\|b\|^2
 -\tfrac23\langle v,r\rangle+\tfrac16\langle b,r\rangle
 -\tfrac16\|r\|^2+\tfrac16\mathcal L(y,v;w,b).
\]
由 (6)，\(\|r\|\le t\|b\|/16\) 且 \(\|v\|\|r\|\le\|b\|^2/16\)。故右侧至少为
\((1/8-5/96-1/1536)\|b\|^2\ge t\|b\|\|v\|/16\)。

若 \(\|b\|<t\|v\|\)，记 \(s=u-m+f\)。代入 \(u-w=s-f+2(y-w)/3\) 得
\[
\begin{aligned}
 d(u,f)\|f\|={}&\delta\|f\|^2+\tfrac16\|b\|^2+\tfrac13\|v\|^2
 -\tfrac19\|y-w\|^2-\tfrac12\|s\|^2-\tfrac23\langle f,r\rangle\\
 &+\tfrac16\mathcal L(u,f;w,b)+\tfrac13\mathcal L(u,f;y,v).
\end{aligned}
\]
有 \(\|y-w\|\le25\|v\|/16\)。由 (6) 分别控制 \(r,s\)，记 \(X=t^2\|f\|,\ V=\|v\|\)，右侧至少为
\[
 \frac{511}{512}X^2+\frac{143}{2304}V^2-\frac{XV}{24}
 \ge \frac{X^2}2+\frac{V^2}{32}-\frac{XV}{24}
 \ge\frac{XV}{16}\ge\frac{t\|b\|\|f\|}{16}.
\]
这就给出所需的统一深度。

由锚点不等式，\(\langle g,w-x_*\rangle\ge d(p,g)\|g\|\)。因此
\[
 \|w^+-x_*\|^2\le\|w-x_*\|^2-d(p,g)^2
 \le\|w-x_*\|^2-\frac{\sqrt\delta}{256}\|G(w)\|^2.
 \tag{7}
\]
在固定 \(N\) 下，不设正容差的算法可完成 \(M=\lfloor N/B\rfloor\) 块，余数可重查最佳点。若 \(M\ge1\)，累加 (7) 给出 \(256L^2R^2/(M\sqrt\delta)\)。因 \(B\le73/\sqrt\delta\)，当 \(\delta N>18761\) 时该界至多为
\[
 \frac{18688L^2R^2}{\delta N-73\sqrt\delta}
 \le \frac{18761L^2R^2}{\delta N}.
\]
更短预算取初点即得 (5)。若采用原文停止规则，遇到范数不超过 \(\epsilon>0\) 的块首或内循环端点就停，未停的每块降距严格大于 \(\sqrt\delta\,\epsilon^2/(256L^2)\)。因而在
\[
 (2K+3)\left(1+\left\lfloor
 \frac{256 L^2R^2}{\sqrt\delta\,\epsilon^2}\right\rfloor\right)
\]
次点调用内必有已查合格点，剩余调用重复该点。两种输出保证都未声称原始未停递推的最后查询同速率。


## 与上界匹配的全域分块下界

以下沿用 (5) 的问题类，包括 \(N\) 次查询后的额外跨度输出。令 \(\mathfrak M_N(\tau)\) 为这一输出合同的最坏平方残差 minimax 值。本节给出
\[
 \boxed{\quad
 \frac{L^2R^2}{2500^2(1+64\delta N)}
 \ \le\ \mathfrak M_N(1-\delta)
 \ \le\ L^2R^2\min\{1,18761/(\delta N)\}\quad}
 \qquad (0<\delta\le1,\ N\ge1). \tag{9}
\]
因此联合阶为 \(\Theta(L^2R^2\min\{1,1/(\delta N)\})\)，比较常数与 \(N,\delta\) 无关。没有给出锐乘法常数。构造先用一段圆弧上的多项式估计得到单个块，块间仅通过一个截断标量耦合。关键是同一个块既能使线性跨度延迟增长，又保留足够的 Lipschitz 余量。以下只构造全域 Lipschitz 算子，未声称分块下界也适用于光滑子类。

若 \(\delta\ge1/64\)，[C541 的全域链](explicit_phase.md#wm-span-hard-chain) 取 \(d=N+1\) 已给下界。以下令
\[
 0<\delta\le1/64,\quad m=\lfloor (64\delta)^{-1}\rfloor,\quad
 \alpha=3/4,\quad H=1/(4\sqrt\delta),\qquad
 \Gamma=\left\{\lambda=\frac1{\alpha+i v}-1:\ |v|\le H\right\}.
\]
圆弧上有
\[
 \begin{aligned}
 D_\lambda=1-|\lambda|^2&=\tfrac12|1+\lambda|^2>0,\qquad
 |\lambda|\ge 1/3,\\
 \Re\lambda+(1-\delta)|\lambda|^2
 &=\frac{1-\alpha}{\alpha^2+v^2}-\delta|\lambda|^2\ge0 .
 \end{aligned} \tag{10}
\]
第一行用 \(\Re(1+\lambda)=\alpha|1+\lambda|^2\) 与 \(|1+\lambda|\le4/3\)，第二行用 \(\delta(\alpha^2+H^2)\le9/1024+1/16<1/4\)。

**圆弧估计。** 对任意次数至多 \(m\) 的多项式 \(p\) 有
\[
 \max_{|\lambda|\le1/10}|p(\lambda)|
 \le4\max_{\lambda\in\Gamma}|(1+\lambda)^2p(\lambda)|.
 \tag{11}
\]
置 \(Q(\lambda)=(1+\lambda)^2p(\lambda)\)，\(n=m+2\)。考虑
\[
 s(w)=\alpha+(H/2)(w^{-1}-w),\qquad
 B(w)=\frac{w-w_0}{1-w_0w},
\]
其中 \(w_0\in(-1,0)\) 为 \(s(w_0)=0\) 的根。另一根为 \(-1/w_0>1\)。函数
\(B(w)^nQ(1/s(w)-1)\) 在闭单位盘上解析，因 \(w_0\) 处至多 \(n\) 阶极点已抵消，\(1/s\) 在零点可解析延拓。圆周上 \(|B|=1\)，且 \(s(w)\in\alpha+i[-H,H]\)。由最大模原理，盘内函数模至多 \(\max_\Gamma|Q|\)。

对 \(|\lambda|\le1/10\)，令 \(s=1/(1+\lambda)\)，则 \(|s-\alpha|\le1/9+1/4<3/8\)，\(\Re s>\alpha\)。方程 \(s(w)=s\) 的两根乘积为 \(-1\)，均不在圆周上，取盘内根。由 \(\Re(s-\alpha)=(H/2)(|w|^{-2}-1)\Re w\) 知 \(\Re w>0\)。所以
\[
 1-|w|^2\le|1-w^2|\le2|s-\alpha|/H,\quad
 1-w_0^2\le2\alpha/H,\quad |1-w_0w|\ge1 .
\]
因此
\[
 1-|B(w)|^2=\frac{(1-|w|^2)(1-w_0^2)}{|1-w_0w|^2}
 \le18\delta<1/2 .
\]
用 \(-\log(1-u)\le2u\)（\(0\le u\le1/2\)）得
\(|B(w)|^{-n}\le\exp(18\delta n)\le\exp(54/64)<3\)。最后除以 \(|1+\lambda|^2\ge81/100\) 即得 (11)。

**单块与不可见方向。** 取 \(\sigma=1/1024\)。将 (11) 用于实系数多项式。对每个 \(x\in[0,\sigma]\) 用半径 \(1/20\) 的 Cauchy 导数估计，再沿实线段积分，有
\[
 \left|\frac{p(0)-p(\sigma)}{\sigma}\right|
 \le 80\max_{\Gamma}|(1+\lambda)^2 p(\lambda)|.
\]
于是存在有限个 \(\lambda_j\in\Gamma,\ \omega_j\in\mathbb C,\ \sum_j|\omega_j|\le80\)，使
\[
 \frac{p(0)-p(\sigma)}{\sigma}
 =\Re\sum_j \omega_j(1+\lambda_j)^2p(\lambda_j)
 \qquad(\deg p\le m). \tag{12}
\]
事实上，在次数至多 \(m\) 的实多项式空间的对偶中，取
\(p\mapsto\Re[\xi(1+\lambda)^2p(\lambda)]\)，\(|\xi|=1,\ \lambda\in\Gamma\) 生成的凸包。它是紧集，因为任一凸组合有超过 \(m+2\) 项时可用仿射相关性消去一项，直至至多 \(m+2\) 项。若 (12) 左侧的泛函除以 80 不在该凸包，严格分离提供一个违反导数界的实多项式。故可取至多 \(m+2\) 个节点。

把复平面当作实二维内积空间，内积为 \(\Re(\bar u v)\)。设 \(A_h=\operatorname{diag}(\lambda_j)\)，\(D_h=I-A_h^\top A_h\)。选择 \(z_h,q_h\) 使
\[
 \overline{q_{h,j}}z_{h,j}=\omega_j(1+\lambda_j)^2,\qquad
 |q_{h,j}|=|z_{h,j}|=\sqrt{|\omega_j|}|1+\lambda_j|.
\]
由 (10) 及权重和，两个向量的范数都小于 12，乘 \(D_h^{-1/2}\) 后的范数平方都至多 160。在直和中增添一个实坐标，取
\[
 A=\operatorname{diag}(\sigma,A_h),\qquad
 z=(1,z_h/2048),\quad q=(1,2q_h),\qquad D=I-A^\top A .
\]
由 (12)，
\[
 \langle q,p(A)z\rangle=p(0),\quad
 \langle q,z\rangle=1,\quad
 \langle q,A^kz\rangle=0\quad(1\le k\le m). \tag{13}
\]
此外 \(D\succ0\)，\(A\) 可逆，\(\langle Au,u\rangle\ge-(1-\delta)\|Au\|^2\) 对所有 \(u\) 成立。令
\[
 c=\langle Az,z\rangle,\qquad b=A^\top z/c .
\]
以下常数也约束所有节点数和维数。由直和和 (10)，
\[
 \begin{aligned}
 c&\ge1/1024-144/2048^2>1/1100,\qquad \|z\|\le11/10,\\
 \|D^{-1/2}q\|^2&\le1/(1-\sigma^2)+640<26^2,\qquad
 \|A^{-\top}q\|^2\le1024^2+36\cdot144<1100^2,\\
 \|D^{-1/2}Az\|^2&=\|D^{-1/2}A^\top z\|^2
 \le 1/(1024^2-1)+160/2048^2<1/150^2.
 \end{aligned} \tag{14}
\]
特别地，\(\|D^{-1/2}b\|<8\)。因 \(A\) 在各平面为复数乘法且与 \(D\) 可交换，\(\|D^{-1/2}A^\top Az\|\) 和 \(\|Az\|\) 也均小于 \(1/150\)。

**全域拼接。** 取 \(J=1+\lfloor N/(m+1)\rfloor\le1+64\delta N\)，以 \(x_i\) 表示第 \(i\) 个实向量块，\(Z=(z,\ldots,z)\)。记 \([u]_a^b=\min\{b,\max\{a,u\}\}\)。定义
\[
 \begin{aligned}
 h_1&=0,\qquad h_i=[1-2\langle q,x_{i-1}\rangle]_0^1\quad(i>1),\\
 t_i&=\langle b,x_i-z\rangle,\qquad s_i=[t_i]_{-h_i}^{h_i},\\
 \mathcal G_i(x)&=A(x_i-z-s_i z).
 \end{aligned} \tag{15}
\]
显然 \(\mathcal G(Z)=0\)。写 \(u_i=x_i-z-s_i z\)，因 \(\langle b,z\rangle=1\)，有
\[
 \langle \mathcal G_i(x),x_i-z\rangle+(1-\delta)\|\mathcal G_i(x)\|^2
 =\langle Au_i,u_i\rangle+(1-\delta)\|Au_i\|^2+c s_i(t_i-s_i)\ge0 .
\]
末项非负来自对称截断。逐块相加即全域锚点条件。

任取两点，记变化为 \(\Delta\)，\(W^2=\sum_i\|D^{1/2}\Delta x_i\|^2\)。截断分别对输入、半宽均为 1-Lipschitz，故由 (14) 及三角不等式，
\[
 \|\Delta s\|_{\ell^2}\le\|\Delta t\|_{\ell^2}+\|\Delta h\|_{\ell^2}
 \le(8+2\cdot26)W=60W .
\]
展开块平方和，用 \(\langle A\Delta x_i,Az\rangle=
\langle D^{1/2}\Delta x_i,D^{-1/2}A^\top Az\rangle\)，得
\[
 \|\Delta\mathcal G\|^2
 \le\|\Delta x\|^2-W^2+
   2W\|\Delta s\|_{\ell^2}/150+\|\Delta s\|_{\ell^2}^2/150^2
 \le\|\Delta x\|^2-W^2/25 .
\]
所以 (15) 在整个直和空间上非扩张。验证不需把有限回答表延拓成算子。

**查询归纳。** 记 \(E_\ell=\{0\}\)（\(\ell\le0\)），\(E_\ell=\operatorname{span}\{Az,\ldots,A^\ell z\}\)（\(1\le\ell\le m\)），并在 \(\ell>m\) 时令 \(E_\ell\) 为整个单块空间。从零初点开始，\(j\) 次查询后回答所张成空间中任一点的第 \(i\) 块均在
\[
 E_{j-(i-1)(m+1)}. \tag{16}
\]
初始显然。假定 (16) 对 \(j\) 成立，第 \(j+1\) 次查询点在这个空间中。若 \(\ell=j-(i-1)(m+1)\ge0\)，由 \(A x_i-(1+s_i)Az\) 的形式，新回答在 \(E_{\ell+1}\)。若 \(\ell<0\)，必有 \(i>1\)，该块 \(x_i=0\)，前块在 \(E_{\ell+m+1}\subseteq E_m\)。由 (13) 得 \(h_i=1,\ t_i=s_i=-1\)，新回答该块仍为零。结合空间嵌套即得归纳。

取 \(j=N\)，末块的下标 \(N-(J-1)(m+1)\le m\)，故任一允许输出均有 \(\langle q,x_J\rangle=0\)。取首个 \(\langle q,x_i\rangle<1/2\) 的块，则 \(h_i=0\)，由 (14) 得
\[
 \tfrac12<|\langle q,x_i-z\rangle|
 =|\langle A^{-\top}q,\mathcal G_i(x)\rangle|
 \le1100\|\mathcal G_i(x)\|.
\]
最后令 \(r=R/(\sqrt J\|z\|)\)，在原尺度取 \(x_0=0,\ F(x)=Lr\mathcal G(x/r)\)，零点 \(r Z\) 与初点距离为 \(R\)。缩放保持 (16) 的线性空间，且 \(\|F(x)\|\ge LR/(2500\sqrt J)\)。这给出 (9)。总实维数至多 \(J(2m+5)\)。同一算子同时限制全部已查点和额外跨度输出，对自适应系数没有大小限制。

## 独立重构与复算范围

本页上下界及所有取整已经分别从头重构。下界特别检查了 Blaschke 极点消除、\(m+2\) 的次数、实凸包的有限表示、正规矩阵的加权余量、全空间双点 Lipschitz、逐块 WMVI、\(N\bmod(m+1)=0,m\) 两个边界和额外未查输出。零点唯一性由首块 \(h_1=0\) 开始归纳：\(\mathcal G_1=0\) 给 \(x_1=z\)，随后 \(h_2=0\)，逐块得到 \(x_i=z\)。原始独立重构见 [反驳席](../../runs/RUN-20261226-weak-minty-acceleration/reports/adversary.md#wm-joint-block-review)。

[verify_gate.py](../../code/weak_minty_acceleration/joint_upper/verify_gate.py) 使用 Gaussian-rational 精确算术，在 \(m=1,2,4,8,12,16,20,24\)、\(\delta=1/(64m)\) 下，以有理复数节点和 Lagrange 权重实现 (12)。逐项验证截至 \(m\) 的矩、首次可见的 \(m+1\) 次矩、谱、权重、全域证明所用常数，并在每组 1,176 对确定点上检查门及加权双点不等式。共 9,408 对，无随机样本、无 SDP。[gate.txt](../../code/weak_minty_acceleration/joint_upper/gate.txt) 保存输出；有限检查不替代上文全称证明。

[verify_halpern.py](../../code/weak_minty_acceleration/joint_upper/verify_halpern.py) 精确核对内循环能量及两个几何恒等式；[halpern.txt](../../code/weak_minty_acceleration/joint_upper/halpern.txt) 保存余项。另有 [Hessenberg 线性族](../../runs/RUN-20261226-weak-minty-acceleration/reports/adversary.md#wm-joint-lower-v2) 给 \((1-\delta/2)^N\) 下界，解释临界常残差区，但它单独不能给长预算的 \(1/(\delta N)\)，故未用它替代分块定理。
