# 临界近端查询的精度复杂度

<a id="dd-memory-complexity"></a>
<a id="dd-oracle-complexity"></a>
## C517-v1 · 首次取得残差证书的最坏调用数

给定精度 \(\sigma>0\)，每次查询 \(x\) 得到一个允许近端输出 \(y\)。当 \(\|x-y\|\le\sigma\) 时，返回 \(y\) 即可保证 \(r_F(y)\le\sigma/\lambda\)。需要多少次查询才能取得这样的证书？答案由残差模的两个量决定。积分项计入距离下降所需的步数，对数项计入位移上界逐次缩小的代价。对任意连续非减正模，这两项相加给出匹配的上下界。

### 1. 对象、信息和成本

采用 [C516-v1 的闭目标与最近锚条件](deterministic_memory.md#dd-memory-contract)。在有限维欧氏空间 \(H\) 中，\(F:H\rightrightarrows H\)，\(\varnothing\ne S\subseteq\operatorname{zer}F\) 闭，\(d=d_S\)。固定 \(\lambda,R>0\)，\(b:[0,R]\to[0,\infty)\) 连续非减，\(b(0)=0\)，且 \(b(t)>0\) 于 \(t>0\)。对每个 \(t=d(x)\le R\) 的输入至少有一个允许输出。每个允许对 \((x,y)\) 均满足
\[
 \begin{gathered}
 x-y\in\lambda F(y),\qquad a=d(y)\le R,\qquad s=\|x-y\|,\\
 b(a)\le\lambda r_F(y)\le s,\qquad r_F(y)=\inf_{v\in F(y)}\|v\|,\\
 \exists\,p\in P_S(x)\quad 2\langle x-y,y-p\rangle\ge-b(t)^2 .
 \end{gathered}                                                     \tag{1}
\]
输出的真残差取完整纤维的下确界。允许选边可以依赖查询历史。涉及期望时，要求算法和选边均可测。上界适用于任何这样的选取，两个下界的完整预解式都满足 (1)。

给定起点 \(x_0\)，固定 \(t_0=d(x_0)\in[0,R]\)。第 \(i\) 次输入和输出记为 \(\xi_i,y_i\)，令 \(s_i=\|\xi_i-y_i\|\)。以
\[
 N_\sigma=\inf\{i\ge1:s_i\le\sigma\}
\]
计费，未成功时取 \(+\infty\)。包括首次成功的调用，只计算固定 \(\lambda\) 的外层近端查询。算法知道环境维数、起点、精度和固定查询参数 \(\lambda\)。即使另给 \(b,R,t_0\) 及各次输出的 \(r_F(y_i)\)，下界仍成立。目标、投影和算子未知，信息来自上述逐次应答。区分两类规则。

1. **沿当前直线的规则**从 \(\xi_1=x_0\) 开始，每次令 \(\xi_{i+1}=\xi_i+\alpha_i(y_i-\xi_i)\)。实数 \(\alpha_i\) 可用全部历史和随机性。
2. **任意位置的确定规则**可以用全部历史选择任意查询点，包括与 \(x_0\) 不同的首个查询点。

算法只可在有覆盖保证的范围内查询。以下下界实例把 \(b\) 在 \(R\) 以后常值延拓，在全空间保证覆盖，且满足同一真残差界及最近锚界。只对 \(t\le R\) 的输入要求 \(a\le R\)。因此即使在这些实例上额外允许离管查询，下界仍然有效。

写 \(\log^+u=\log\max\{1,u\}\)，定义
\[
 I_\sigma(t)=\int_0^t\frac{r}{\max\{\sigma^2,b(r)^2\}}\,dr,\qquad
 L_\sigma(t)=\log^+\frac{b(t)}{\sigma},\qquad
 D=I_\sigma(t_0)+L_\sigma(t_0).
\]
对第一类取最坏期望调用数的下确界，对第二类取最坏调用数的下确界，最坏情形遍及满足 (1) 的模型和允许选边。两者均为
\[
                         \Theta(1+D).                            \tag{2}
\]
常数与 \(b,\lambda,R,t_0,\sigma\) 及维数无关。第一类在固定三维已成立，且下界逐条随机路径成立。第二类取所有有限维数上的统一保证，所需下界维数至多为 \(O(1+D)\)。两类共用一个确定上界。下界中每次实际应答都满足 \(\lambda r_F(y_i)=s_i\) 直至所需预算，因此若任务改为返回一个已取得的近端输出且其真残差不超过 \(\sigma/\lambda\)，阶数也相同。直接返回未经查询得到的点属于另一个问题。

### 2. 带一个标量记忆的确定上界

取 \(\rho=\sqrt{4/5}\)。每次查询先检测 \(s\le\sigma\)，成功就交付 \(y\)。失败时使用 C516 的更新。首步取 \(x^+=y\)，置 \(U=s\)。此后若 \(s\le\rho U\)，仍取 \(x^+=y\) 并重置 \(U=s\)。否则取 \(x^+=(x+y)/2\) 并保留 \(U\)。

令 \(G(t)=t^2+b(t)^2\)。由 (1) 展开平方得 \(a^2+s^2\le G(t)\)，所以 \(G(a)\le G(t)\)，从而 \(a\le t\)。全步后 \(b(a)\le U^+=s\)。只要本步 \(b(t)\le U\) 且决定取中点，记 \(m=d((x+y)/2)\)，用本边的最近锚 \(p\) 比较得
\[
 t^2-m^2\ge 3s^2/4-b(t)^2/2\ge s^2/8,\qquad
 s>\rho U\ge\rho b(t).                                         \tag{3}
\]
因此所选更新始终留域，首步之后 \(b(t)\le U\) 始终成立。证明只用被选中的中点，\(S\) 可以非凸。

每次未通过检测的中点步有
\[
 I_\sigma(t)-I_\sigma(m)
 \ge\frac{t^2-m^2}{2\max\{\sigma^2,b(t)^2\}}\ge\frac1{20}.
\]
故这类调用至多 \(20I_\sigma(t_0)\) 次。第一次全步的位移至多 \(\sqrt{G(t_0)}\)，其后每次全步的位移至多为上次全步的 \(\rho\) 倍。失败全步次数至多
\(1+\log^+(\sqrt{G(t_0)}/\sigma)/\log(1/\rho)\)。
置 \(M=\max\{\sigma,b(t_0)\}\)。利用 \(b\) 非减，有
\[
 \log^+\frac{\sqrt{G(t_0)}}{\sigma}
 \le L_\sigma(t_0)+\tfrac12\log(1+t_0^2/M^2)
 \le L_\sigma(t_0)+\frac{t_0^2}{2M^2}\le D .
\]
任意失败前缀长度都有统一上界。加入成功调用即得
\[
             N_\sigma\le 2+20 I_\sigma(t_0)+D/\log(1/\rho).     \tag{4}
\]
若 \(t_0=0\)，由 (1) 必有 \(s_1=0\)，一次查询即成功。整个计数无须 \(\int_0^{t_0}r/b(r)\,dr\) 有限。

### 3. 两种下界共用的标量估计

在半轴上用常值延拓的 \(b\)，令
\[
 B(a)=\max\{b(a),2\min\{a,\sigma\}\},\qquad
 a^2+B(a)^2=t^2+\tfrac12 b(t)^2 .                             \tag{5}
\]
两侧分别是从零到无穷的连续严格增函数。故 \(a=a(t)\) 是半轴同胚，且 \(0<a(t)<t\) 于 \(t>0\)。写
\[
 j(t)=b(t)/\sqrt2,\qquad n(t)=\sqrt{t^2-a(t)^2},\qquad
 K_\sigma(t)=\log^+\frac{b(t)}{2\sigma}.
\]
有 \(j(t)^2+n(t)^2=B(a(t))^2\)。以下记 \(a=a(t)\)。只要下一半径 \(m\ge a\)，就有
\[
 \begin{aligned}
 I_\sigma(t)-I_\sigma(m)
 &\le\frac{t^2-a^2}{2\max\{\sigma^2,b(a)^2\}}
 \le\frac{B(a)^2}{2\max\{\sigma^2,b(a)^2\}}\le2,\\
 K_\sigma(t)-K_\sigma(m)&\le\log\sqrt2 .
 \end{aligned}                                                 \tag{6}
\]
第二式在 \(b(t)\le2\sqrt2\sigma\) 时直接成立。否则 \(B(a)\ge b(t)/\sqrt2>2\sigma\)，故 \(b(m)\ge b(a)=B(a)\ge b(t)/\sqrt2\)。

若一次成功能推出 \(B(a)\le\sigma\)，则 \(a\le\sigma/2\)，由 (5) 得
\[
 t^2\le 5\sigma^2/4,\qquad b(t)\le\sqrt2\sigma,\qquad
 I_\sigma(t)\le5/8,\qquad K_\sigma(t)=0.                       \tag{7}
\]
对任意从 \(t_0\) 出发、每次满足 \(m\ge a(t)\) 的半径序列，若第 \(N\) 次查询满足 (7)，就由 (6) 和 \(L_\sigma\le K_\sigma+\log2\) 得
\[
 D\le C_*(N-1)+A_*,\qquad C_*=2+\log\sqrt2,\qquad A_*=5/8+\log2.  \tag{8}
\]
下面第一个模型直接控制实际查询半径，第二个模型在任意查询点下控制一个辅助半径。

<a id="dd-oracle-line-lower"></a>
### 4. 三维连续单值算子上的直线下界

固定 \(b,\sigma,\lambda\)。在 \(H=\mathbb R\times\mathbb R^2\) 中取 \(S=\mathbb R\times\{0\}\)，\(Q\) 为平面直角旋转。可平移坐标原点使给定 \(x_0\) 的初距恰为 \(t_0\)。给定 \(x=(u,v)\)，若 \(t=\|v\|>0\)，记 \(a=a(t),\ j=j(t),\ n=n(t)\)，令
\[
 T(u,v)=(u+j,w),\qquad w=\frac{a^2v+anQv}{t^2}.
\]
在 \(t=0\) 时取 \(T(u,0)=(u,0)\)。有 \(\|w\|=a\) 和 \(\langle v,w\rangle=a^2\)。由输出半径 \(a\) 唯一恢复 \(t\)，再减去 \(j\) 并反转法向平面上的非零相似变换，即得连续逆。零半径处的双向连续性来自 \(a\to0\) 与 \(t\to0\) 等价，且 \(j\to0\)。因此 \(T\) 是全域同胚，\(F=(T^{-1}-I)/\lambda\) 为全域连续单值算子，完整预解式唯一且为 \(T\)，零集恰为 \(S\)。

对每个 \(y=Tx\)，有
\[
 \lambda r_F(y)=s=\sqrt{j^2+n^2}=B(a)\ge b(a),\qquad
 \langle x-y,y-P_S x\rangle=-j^2+\langle v-w,w\rangle=-b(t)^2/2.
\]
所有边都满足 (1)。法向输出与法向弦正交，故对任意实数 \(\alpha\)，
\[
 m^2=d(x+\alpha(y-x))^2=a^2+(1-\alpha)^2n^2\ge a^2 .
\]
从任意初距 \(t_0\) 出发，逐步使用 (6)，首次成功由 \(s=B(a)\) 满足 (7)，便得到 (8) 中 \(N=N_\sigma\) 的下界。若一直未成功，下界自动成立。模型可以依赖精度，但整张图在选择规则及其随机抽样之前已经固定，故 (8) 同时限制每一条随机路径。

<a id="dd-oracle-arbitrary-lower"></a>
### 5. 任意位置的确定查询下界

对每个正整数预算 \(k\) 和 \(t_0>0\)，预先固定维数 \(3k+1\)。给定任意确定规则，先构造前 \(k\) 次应答，再给出能重现全部应答的一个固定闭图。若 \(D>C_*(k-1)+A_*\)，则这些应答全部失败。这里使用的辅助半径不随算法选择的试探点改变。令
\[
 r_0=t_0,\qquad r_i=a(r_{i-1}),\qquad c_i=n(r_{i-1}),\qquad
 j_i=j(r_{i-1})\qquad (1\le i\le k).
\]

收到第 \(i\) 次输入 \(\xi_i\) 后，选正交单位向量 \(e_i,f_i\)，均垂直于此前全部 \(e_h,f_h\) 和当前为止的所有 \(\xi_h-x_0\ (1\le h\le i)\)。这些条件至多占 \(3i-2\) 个维度。令
\[
 z_i=\sum_{h<i}(\langle \xi_i-x_0,e_h\rangle-c_h)e_h,\qquad
 y_i=\xi_i-z_i+c_i e_i+j_i f_i .
\]
若规则可观测真残差，同时报告 \(\|\xi_i-y_i\|/\lambda\)。提前终止的规则可任意续满 \(k\) 次，以检验其已有前缀是否成功。

最后选单位向量 \(e_*\) 垂直于所有 \(\xi_i-x_0,e_i,f_i\)，固定仿射目标
\[
 S=\{x:\ \langle x-x_0,e_i\rangle=c_i\ (1\le i\le k),\quad
                  \langle x-x_0,e_*\rangle=r_k\}.
\]
这是非空闭凸集，\(d(x_0)^2=\sum_{i=1}^k c_i^2+r_k^2=t_0^2\)。输入 \(\xi_i-x_0\) 的第 \(i\) 个及以后的法向坐标均为零。输出把前 \(i\) 个坐标改成目标值，\(f_i\) 与全部约束方向正交。于是
\[
 \begin{aligned}
 d(\xi_i)^2&=\|z_i\|^2+r_{i-1}^2,\qquad d(y_i)=r_i,\\
 s_i^2&=\|z_i\|^2+c_i^2+j_i^2=\|z_i\|^2+B(r_i)^2,\\
 y_i-P_S\xi_i&=j_i f_i-\sum_{h>i}c_h e_h-r_k e_*,\\
 \langle \xi_i-y_i,y_i-P_S\xi_i\rangle&=-j_i^2\ge-b(d(\xi_i))^2/2 .
 \end{aligned}                                                 \tag{9}
\]

用投影补全全部输入，取
\[
 \operatorname{gph}T=\operatorname{gph}P_S\ \cup\
       \{(\xi_i,y_i):1\le i\le k\},\qquad F=(T^{-1}-I)/\lambda .
\]
\(T\) 的图是闭集，交换坐标再作可逆线性变换得 \(F\) 的闭图。完整预解式就是 \(T\)，全域覆盖，零集恰为 \(S\)。投影边的锚内积与输出真残差均为零。其余边由 \(r_0>r_1>\cdots>r_k>0\) 知 \(y_i\) 两两不同，且均非投影边的输出。因此完整纤维 \(F(y_i)\) 只含 \((\xi_i-y_i)/\lambda\)，报告的真残差准确，且 \(\lambda r_F(y_i)=s_i\ge B(r_i)\ge b(r_i)\)。结合 (9) 得到 (1)，原管内的输出也都满足 \(d(y_i)\le R\)。

重复查询同一点允许给出不同的合法输出。对上述有限记录的每个前缀及其对应查询，依次选取记录中的输出，其他历史取投影。这是固定图上的可测选取。确定规则观察到相同记录，因此在这张图上产生同一查询序列。图可依赖规则和预算，执行时始终固定。

现在对 \(t=r_{i-1},\ m=r_i\) 使用 (6)。若第 \(i\le k\) 次成功，(9) 给 \(B(r_i)\le\sigma\)，由 (7) 和 (8) 得 \(D\le C_*(i-1)+A_*\)。因此当 \(D>A_*\) 时，取 \(k=\lceil(D-A_*)/C_*\rceil\)，就有 \(D>C_*(k-1)+A_*\)，前 \(k\) 次查询均失败，至少需要 \(k+1\) 次调用。若 \(D\le A_*\)，任务要求返回已查询输出，一次调用本身即给所需下界。结合 (4) 得 (2)。这里的闭图构造允许多值预解式及 \(F\) 在部分点取空值。若先固定随机种子再作上述构造，图会依赖种子，不能由此推断任意位置随机算法的最坏期望下界。

### 6. 哪些模需要对数项

若 \(b(r)\le Cr\) 于 \([0,t_0]\)，\(C>0\)，从 \(\sigma/C\) 到 \(t_0\) 积分（空区间取零）得
\[
 C^2 I_\sigma(t_0)\ge\log^+(Ct_0/\sigma)\ge L_\sigma(t_0).
\]
此时 \(1+I_\sigma(t_0)\) 已给出依赖 \(C\) 的同阶估计。例如 \(b(r)=r^2\) 且 \(0<\sigma<t_0^2\) 时，\(I_\sigma(t_0)=1/\sigma-1/(2t_0^2)\)。即使有限长度所用的积分发散，给定精度的证书仍有有限调用界。

反过来，取 \(b(r)=\sqrt r\)，固定 \(0<t_0\le R\le1/4\)。此时 \(I_\sigma(t_0)\le t_0\)，而 \(L_\sigma(t_0)\to\infty\) 当 \(\sigma\downarrow0\)。在 §4 的三维图中可对整个半轴直接取 \(B=b\)，因为原管内 \(b(a)\ge2a\)，且对数估计只用 \(b(a)\ge b(t)/\sqrt2\)，此式由 (5) 在 \(B=b\) 时全域成立。成功时 \(b(t)\le\sqrt2\sigma\)。因此同一张与精度无关的图对所有 \(\sigma\) 都要求对数阶调用。
