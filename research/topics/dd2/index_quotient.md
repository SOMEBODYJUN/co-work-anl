# DD 指数的配对、商空间与临界余量

DD 手稿称 \(L=\ell/\lambda\) 为正则指数，\(\sigma(t)=[-\Phi(t)]_+/t^2\) 为尺度 \(t\) 的次单调指数。后者只约束某个最近输入零锚。DD2 用原真残差模 \(\psi\) 替换线性模，并在检验指定下降曲线时用有符号的 \(-\Phi/t^2\)。纯幂参数 \(p,q\) 只是专门化。本页固定原 \(\Phi=-D\le0\)，比较补偿证书及其相应的最坏保证。一般有符号或非单调模继续使用 [C430](reverse_compensation.md#dd2-compensation-piecewise)。

<a id="dd2-compensation-quotient"></a>
## C482-v1 · 联合余量商及物理计步、尾长的扰动界

### 对象与结论

固定 \(\lambda>0\)。在有限维欧氏空间中，\(S\subseteq\operatorname{zer}F\) 非空闭。工作距离窗内每条允许原近端边 \(y\in\mathcal J(x)\subseteq J_{\lambda F}(x)\)，输入距 \(t=d(x,S)\)、输出距 \(a=d(y,S)\) 和步长 \(s=\|x-y\|\) 满足
\[
a\le\psi\!\left(\inf_{v\in F(y)}\|v\|\right),\qquad
\exists p\in P_S(x):\ \langle x-y,y-p\rangle\ge-D(t).
\]
\(D\ge0\) 连续非减、\(D(0)=0\)，\(\psi\) 是 \([0,\infty)\) 的严格增自同胚。记
\[
g(t)=\lambda\psi^{-1}(t),\qquad
\epsilon(t)=\tfrac12g(t)^2-D(t).
\]
固定常数 \(1<m<2,\ \nu>2m,\ c,A>0,\ \beta\in\mathbb R\)，参考
\[
g_0(t)=ct^m,\qquad
\epsilon_0(t)=At^\nu\log(e/t)^\beta,\qquad
D_0=\tfrac12g_0^2-\epsilon_0 .
\]
参考 \(D_0\) 在充分小窗非负且非减，因为 \(\nu>2m\)。
对所有 \((g,D)\) 要求 \(\epsilon>0\) 于某共同使用的小窗，且下列两个偏差有限：
\[
d_g=\limsup_{t\downarrow0}|\log(g(t)/g_0(t))|,\qquad
d_\epsilon=\limsup_{t\downarrow0}|\log(\epsilon(t)/\epsilon_0(t))|.
\tag{IQ1}
\]
在这一证书类上，把参考项换成第二份证书即可定义两项伪距离。和或最大值满足三角不等式。将二者同为零的证书视为等价，即两项比值分别趋于 \(1\)，所得商上的距离为真距离。定义只用充分小正尺度；同一等价类可以有不同的共同可用窗。

在缩小后的窗内，令
\[
G(t)=t^2+g(t)^2,\qquad
\mu(t)=G^{-1}\bigl(G(t)-2\epsilon(t)\bigr),\qquad
W(t)=\sum_{j\ge0} g\bigl(\mu^{j+1}(t)\bigr).
\tag{IQ2}
\]
每个正初距 \(t_0\) 的最坏距离序列为 \(\mu^k(t_0)\)。对 \(u\downarrow0\)，其首次达 \(u\) 以下的计步 \(N(u;t_0)=\min\{k:\mu^k(t_0)\le u\}\) 与
\[
N_0(u)=\frac{u^{2-\nu}\log(e/u)^{-\beta}}{A(\nu-2)}
\tag{IQ3}
\]
之比的下、上极限分别夹于 \(e^{-d_\epsilon}\) 和 \(e^{d_\epsilon}\) 之间。对无限续接的任意允许轨道，这给进入物理距离 \(u\) 的统一最坏计步上界。同一自由闭目标、维数至少二的完整闭图类中，\(W(t)\) 是 [C472](functional_power_recovery.md#general-monotone-defect-exact-tail) 的准确最坏实际长度。在有限侧也给同样准确的共同最坏点误差上界（取极限点已由有限长度与目标识别确定）。

以
\[
I_0(t)=\frac{c}{A}\int_0^t u^{m+1-\nu}\log(e/u)^{-\beta}\,du
\tag{IQ4}
\]
为参考。全类共同有限长度等价于 \(I_0(t)<\infty\)，即
\[
\nu<m+2\quad\text{或}\quad \nu=m+2,\ \beta>1.
\tag{IQ5}
\]
有限侧 \(\liminf W/I_0\) 和 \(\limsup W/I_0\) 夹于 \(e^{-(d_g+d_\epsilon)}\) 和 \(e^{d_g+d_\epsilon}\) 之间。下文还证明，任意两个同类证书在零距离时具有相同计步与有限尾首项；扰动证书的 \(g,D,\epsilon\) 不需要导数，也不需要各自的相邻尺度比值收敛。两个界的端点由分别乘常数的 \(g_0,\epsilon_0\) 达到。必要性沿用 C472 的自由完整类；对指定目标、指定固定图、额外收紧的 \(\varphi\) 或局部留域需要各自核验。局部轨道的正向结论沿用 C472 的覆盖、全部允许边及 \(W(t_0)<d(x^0,U^c)\) 条件。

### 证明

**准确分支。** 由 (IQ1)，\(g(t)=o(t)\)。由于 \(G(t)-2\epsilon(t)=t^2+2D(t)\ge t^2\)，\(\mu>0\) 在正窗。右侧连续严格增，因此 \(\mu\) 连续严格增，且 \(\mu(t)<t\)。C472 的步帽 \(B(t)\ge t\)，且 \(g(\mu(t))\le g(t)<t\)，故其混支准确包络在小窗取能量支 \(\mu\)。可取 \(\varphi=\mu\)，或任何已指定的 \(\mu\le\varphi<t\)。\(\mu^j(t)\downarrow0\) 由连续和严格降距。C472 给全类上界及同一完整图的实际达到性，证书比较由此落到实际轨道。

**能量坐标。** 令 \(v=G(t)\sim t^2\)，沿取等序列 \(v_j=G(\mu^j(t))\) 有完全准确的关系
\[
v_j-v_{j+1}=2\epsilon\!\left(G^{-1}(v_j)\right).
\tag{IQ6}
\]
这一步避免对可能不光滑的原真残差模作差分求导。定义连续参考函数
\[
f_0(v)=2A v^{\nu/2}\log(e/\sqrt v)^\beta,\qquad h_0(v)=cv^{m/2}.
\]
分别有 \(f_0(G(t))/(2\epsilon_0(t))\to1\)、\(h_0(G(t))/g_0(t)\to1\)。因 \(2\epsilon(t)=O(t^\nu\log(e/t)^\beta)=o(t^2)\)，相邻 \(v_{j+1}/v_j\to1\)，且误差对充分小的壳起点一致。两个显式参考函数在 \([v_{j+1},v_j]\) 上相对各自右端值一致趋 \(1\)。对每个 \(\eta>0\)，(IQ1) 因而给充分小壳上
\[
\begin{aligned}
e^{-d_\epsilon-\eta}
 &\le \int_{v_{j+1}}^{v_j}\frac{dv}{f_0(v)}
 \le e^{d_\epsilon+\eta},\\
e^{-d_g-d_\epsilon-\eta}
 &\le
 \frac{g(G^{-1}(v_{j+1}))}{\displaystyle\int_{v_{j+1}}^{v_j}h_0(v)/f_0(v)\,dv}
 \le e^{d_g+d_\epsilon+\eta}.
\end{aligned}
\tag{IQ7}
\]
第一式将积分除以壳长并使用 (IQ6)。第二式还使用 \(g(G^{-1}(v_{j+1}))/h_0(v_{j+1})\) 的上下界，以及 \(h_0(v_{j+1})/h_0(v_j)\to1\)。不需要 \(\epsilon\) 在壳内接近自己的右端。

对第二式求和，参考积分为 \(I_0(\sqrt{G(t)})\)，这由 \(v=u^2\) 代换得到。有限时 \(I_0(\sqrt{G(t)})/I_0(t)\to1\)，因为 \(\sqrt{G(t)}/t\to1\) 且
\[
I_0(t)\sim \frac{c}{A(m+2-\nu)}\,t^{m+2-\nu}\log(e/t)^{-\beta}\quad(\nu<m+2),
\qquad
I_0(t)=\frac{c}{A(\beta-1)}\log(e/t)^{1-\beta}\quad(\nu=m+2,\ \beta>1).
\]
严格幂区的首项用求导比趋 \(1\) 得出；等幂区代换 \(\log(e/t)\)。其他情形积分发散。第一式求和至首次到达，任意固定首段只贡献有限常数，末端跨越至多一个参考壳预算。对 \(v=u^2\) 代换后，从 \(u\) 到固定正尺度的参考时间积分渐近于 (IQ3)，还是直接用求导比。将 \(u\) 换成 \(\sqrt{G(u)}\) 不改变首项。让 \(\eta\downarrow0\) 即得两组界。对 \(g=e^{\pm d_g}g_0\)、\(\epsilon=e^{\mp d_\epsilon}\epsilon_0\)，相应 \(D=g^2/2-\epsilon\) 在小窗合格，计算得到两个界端点。

<a id="dd2-arbitrary-representatives"></a>
### 任意商代表的首项比较

实际上对本节任意合格数据，
\[
N(u;t_0)\sim \int_u^{t_0}\frac{t}{\epsilon(t)}\,dt,\qquad
W(t)\sim\int_0^t\frac{u g(u)}{\epsilon(u)}\,du\quad\text{在有限侧}.
\tag{IQ7a}
\]
因此对任意两份同类数据，(IQ3)–(IQ4) 的乘法上下界仍成立，只需把参照函数换成第二份数据的实际计步、实际最坏尾，并按两数据之间的距离计算常数。计步比较允许各自选固定的正初距。零距离类由此保持这两项首项；边界上的有符号加性商 (IQ8) 不服从这一结论。

**壳层变差证明。** 在能量坐标中记 \(E(v)=2\epsilon(G^{-1}(v))\)、\(H(v)=g(G^{-1}(v))\)。在 \(v\in[a/2,2a]\) 上，\(E\asymp e_a:=a^{\nu/2}\log(e/\sqrt a)^\beta,\ H\asymp a^{m/2}\)，比较常数对小 \(a\) 一致。由于 \(g,D\) 非减，\(v\mapsto G^{-1}(v)\) 保序，且 \(D\le g^2/2\)，
\[
\operatorname{Var}_{[a/2,2a]}E=O(a^m),\qquad
\operatorname{Var}_{[a/2,2a]}H=O(a^{m/2}).
\]
这里 \(\operatorname{Var}\) 是区间总变差，第一式对 \(g^2-2D\) 分项估计。以右端 \(v_j\in[a,2a]\) 分组同一轨道的壳（二进层的共享端点只归一组） \(I_j=[v_{j+1},v_j]\)，它们内部不交且因 \(E(v_j)=o(v_j)\) 均落在 \([a/2,2a]\)。由 \(|I_j|=E(v_j)\) 得
\[
\begin{aligned}
\left|1-\int_{I_j}\frac{dv}{E(v)}\right|
 &\le C\,\operatorname{osc}_{I_j}(E)/e_a,\\
\left|H(v_{j+1})-\int_{I_j}\frac{H(v)}{E(v)}\,dv\right|
 &\le C\left[\operatorname{osc}_{I_j}(H)
              +a^{m/2}\operatorname{osc}_{I_j}(E)/e_a\right].
\end{aligned}
\]
第一式比较 \(E(v_j)/E(v)\) 和 \(1\)，第二式再比较 \(H(v)\) 与 \(H(v_{j+1})\)。各组误差和至多 \(O(a^m/e_a)\)、\(O(a^{m/2}+a^{3m/2}/e_a)\)，分别比该完整参考层上的积分量 \(a/e_a\)、\(a^{m/2+1}/e_a\) 小 \(O(a^{m-1})\)、\(O(e_a/a+a^{m-1})\)。

对尾部从 \(v=G(t)\) 向零作二进分层。这些完整层恰铺满积分区间，最大相对误差趋零，逐层求和得到首项，有限性由 (IQ5) 给出。对计步从 \(v=G(u)\) 向固定尺度作二进分层。与 \(G(u)\) 相交的最后一壳的参考积分有共同上界；上端不足一个完整层的误差在远离零的固定区间有界。对其余完整层求和，任意远离零的前缀只贡献有限常数，小尺度层的相对误差可统一取任意小。参考计步积分发散，故末壳和固定前缀不改变首项。

把积分换回物理尺度时，正 Stieltjes 测度满足 \(dG=2t\,dt+d(g^2)\)。在物理尺度 \([a,2a]\)，\(d(g^2)\) 项与 \(2t\,dt\) 项的积分量之比为 \(O(a^{2m-2})\)：两种权重 \(1/(2\epsilon)\) 和 \(g/(2\epsilon)\) 在同层都各自有一致的两侧比较，而 \(g(2a)^2-g(a)^2=O(a^{2m})\)。相同的分层求和给 (IQ7a)。最后对任意两数据的积分核在相同 \(t\) 下使用各自比值的上下界，并把远离零的固定计步前缀吸收入渐近式，即得任意两代表的乘法界。

<a id="dd2-critical-distance"></a>
### 从距离读出临界稳健半径

令 \(w(t)=t^\nu\log(e/t)^\beta\)。保留 \(g\) 为全域严格增同胚及 \(D\) 连续非减非负的条件，扩大余量空间，允许有符号的余量 \(\epsilon=\frac12g^2-D\)，只要求 \(g/g_0\) 有两侧正界且 \(\epsilon/w\) 有界。固定该尺度 \(w\)，在等价类上用距离
\[
d_w((g,D),(\widetilde g,\widetilde D))=
\max\left\{\limsup|\log(g/\widetilde g)|,\
                 \limsup\frac{|\epsilon-\widetilde\epsilon|}{w}\right\}.
\tag{IQ8}
\]
若 \(d_w((g,D),(g_0,D_0))<A\)，则 \(\epsilon\) 在小窗有正常数倍 \(w\) 的两侧界，故严格下降、物理计步阶及 (IQ5) 的长度分类稳定。距参考 \(A\) 处，取同 \(g_0\)、\(D=g_0^2/2\)，其余量为零。真实坏图可取平面上保持半径 \(t\) 的旋转，角为 \(2\arcsin(g_0(t)/(2t))\)，窗外冻结角。此全域同胚 \(J\) 诱导全域连续单值 \(F=(J^{-1}-I)/\lambda\)，完全原近端为 \(J\)，全域零集为单点 \(0\)。在认证小窗，真残差为 \(g_0(t)/\lambda\)，锚积为 \(-g_0(t)^2/2\)，任意小正半径轨道均不降距。由此，\(A\) 是到失去共同距离趋零保证的准确距离。若参考处于有限侧，即使把坏例限制为仍严格下降的证书，\(A\) 也是到失去共同有限长保证的准确距离。此时改用 \(\epsilon=t^{\nu'}\)、\(\nu'>m+2\)，有 \(\epsilon/w\to0\)，由上段积分比较和 C472 取得实际无限长度。这两份边界证书在 (IQ8) 中距离为零，所以边界类本身不能决定严格降距。关于 \(A\) 的表述取证书中失去保证的集合（或它在商映射下的像）；开球内每个代表均有相同保证。

**与已有结果的差量。** [C424、WR9–WR10](../../canonical/dd2_power_defect_finite_length.md#dd2-vanishing-budget) 已给固定幂模下的次阶壳层积分、对数长短分离及连续旋转见证。这里新增的是允许误差模和缺陷同时变化的商距离、对壳内无光滑假设的比较、原计步和实际尾长的锐乘法界及加性稳健半径。两个量 \(D\) 和 \(g\) 各自的相对近似不能替换余量控制：WR9 的两个数据 \(g=t^m,\ D=t^{2m}/2-t^{m+2}\log(e/t)^\beta\) 取 \(\beta=0,2\)，已有相反的长度答案，却有 \(D_0/D_2\to1\)。这里的下标 \(0,2\) 指两种对数幂值。外部方法对照见[工作室记录](../../runs/RUN-20261206-dd-index-quotients/DECISION.md)。

<a id="dd1-paired-index"></a>
## C483-v1 · DD1 的最坏指数压缩与原算子扰动

**同一降距等价类的长度。** 对 \(\Phi(t)=-\sigma t^2,\ \psi(\rho)=\lambda L\rho\) 的完整自由闭目标类，在 DD1 的严格侧记准确比例为 \(\kappa=\sup a/t<1\)。[C400](core.md#dd2-reverse) 的两支比例和 C472 的取等支付分别为
\[
\kappa=\min\left\{L b,\ L\sqrt{\frac{1+2\sigma}{1+L^2}}\right\},
\qquad b=\frac{1+\sqrt{1+4\sigma}}2,\qquad
W(t)=\frac{\kappa}{L(1-\kappa)}t .
\tag{IQ9}
\]
第一式中 \(b\ge1>\kappa\)，所以可略外帽。第二式用 \(g(\mu(t))=\kappa t/L\) 代入 C472，求和，并由其同图链达到。固定 \(\kappa\in(0,1)\)，任取 \(0<L<\kappa/(1+\kappa)\)，以 \(\sigma=\kappa(\kappa-L)/L^2\) 代入 C400 的高 \(r\) 支得原 \(\kappa\)。所以单用 \(\kappa\) 给指数对建等价类，可以精确保住最坏降距，却连一个共同有限的长度系数也保不住。保留 \((\kappa,\kappa/L)\) 则恢复这两项最坏保证。这里两项均指原自由完整类的最坏值，局部留域仍需位置预算。

**固定指数合同的扰动距离。** 对 \(L,\sigma>0\) 的常数上界，取 \(d_\infty=\max(|\log(L'/L)|,|\log(\sigma'/\sigma)|)\)。若 \(\sigma<T(L)\)，到 \(\sigma'\ge T(L')\) 的准确距离是唯一 \(r_*>0\) 满足
\[
e^{r_*}\sigma=T(e^{r_*}L).
\tag{IQ10}
\]
这是因为半径 \(r\) 内两指标能同时变坏到 \((e^r L,e^r\sigma)\)，且 \(T\) 连续严格降至零。等号由右上角达到。若 \(e^{r_*}L\ge 1/2\)，则 \(r_*=\frac13\log(1/(2\sigma L^2))\)；若 \(e^{r_*}L<1/2\)，则 \(z=e^{r_*}\) 解 \(\sigma L^2z^3+Lz=1\)。这是证书上界的独立相对误差问题；\(\sigma=0\) 不在对数坐标的定义域中。

**逐边配对。** 每条原边 \(y\in J_{\lambda F}(x)\) 在 \(t,a>0\) 且真残差 \(\rho>0\) 时，取 \(L_e=a/(\lambda\rho)\) 和 \(\sigma_e=[-\langle x-y,y-p\rangle]_+/t^2\)，其中 \(p\in P_S(x)\)。C400 可逐边使用。若每条边的配对比例统一 \(\le\kappa<1\)，各 \(\sigma_e\) 有共同有限上界，且对输出 \(a=0\) 的边也有同一锚缺陷帽，则所有受检边共享 DD1 的 A+B。零输入驻定、覆盖、留域按 DD1 原合同。这允许直接校验同边的联合值，避免放进由两个边际上确界张成的矩形。单值 \(F\)、\(S=\{0\}\)、\(\langle x-y,y\rangle\le0\) 的正边上，\(\lambda\rho=\|x-y\|\)，且平方能量等号使
\[
\frac{a}{t}=L_e\sqrt{\frac{1+2\sigma_e}{1+L_e^2}} .
\tag{IQ11}
\]
在严格降距窗，C400 的配对比例恰为实际比，因为这项取等且其余上界不能更小。

**完整图上的严格分离和准确扰动半径。** 在 \(\mathbb R^2\) 取 \(Q\) 为直角旋转、\(\lambda=1\)、\(M=-I+2Q\)。在连续单值全域算子中考虑真图扰动
\(F(y)=My+e(y)\)，其中 \(\|e(y)\|\le\varepsilon\|y\|\)，距离为 \(\sup_{y\ne0}\|e(y)\|/\|y\|\)。任意 \(\varepsilon<1\) 时，\(F(0)=0\)，且 \(\|F(y)\|\ge(\sqrt5-\varepsilon)\|y\|\)，故完整真零集为 \(S=\{0\}\)。每个输入 \(x\) 处，连续映射
\(y\mapsto (2Q)^{-1}(x-e(y))\) 把半径 \(\|x\|/(2-\varepsilon)\) 的闭球送入自身；Brouwer 给一根。任意根都满足
\(\|x\|=\|2Qy+e(y)\|\ge(2-\varepsilon)\|y\|\)。
于是所有根的距离比不超过 \(1/(2-\varepsilon)\)，且位移至多 \((1+1/(2-\varepsilon))t\)。所有轨道有限长并点收敛至零。由于 \(\langle F(y),y\rangle\le -(1-\varepsilon)\|y\|^2\)，配对 DD1 也由 (IQ11) 读出同一界。\(F=-I+Q\) 距 \(M\) 正好为 \(1\)，完整近端 \(Q^{-1}\) 保距，故此原算子扰动类的锐收敛半径恰为 \(1\)。直接范数估计已给这个半径。

进一步取 \(\varepsilon=19/20\)、\(y\ne0\) 时 \(\omega(y)=y_1^2/\|y\|^2\)，定义
\[
e(y)=\omega(y)(-\varepsilon M/\sqrt5)y+
          (1-\omega(y))(-\varepsilon Q)y,\qquad e(0)=0.
\tag{IQ12}
\]
它连续，满足上述扰动帽。\(e_1\) 方向上 \(\rho/\|y\|=\sqrt5-\varepsilon\)，故独立最佳正则指数为 \(L_*=(\sqrt5-\varepsilon)^{-1}>1/2\)。\(e_2\) 方向上 \(y+F(y)=(2-\varepsilon)Qy\)、\(\sigma_{e_2}=400/441\)，并达到实际比例 \(20/21\)。另一方面，独立缺陷帽 \(\sigma_*\ge400/441\)，而
\[
T(L_*)=(\sqrt5-\varepsilon)^2/2<169/200<400/441.
\]
所以独立的两个最优上界也不能通过原矩形证书，尽管每条完整原边的配对证书都通过。该例复用 [C481](parameter_selection.md#dd-parameter-small-step-examples) 的中心算子，新增的是同一扰动图上的配对指数分离；直接范数收缩仍是这个模型的基线。相对原算子扰动的半径和 (IQ10) 中独立指数误差的半径是不同对象。

**同一原算子扰动球的准确尾长。** 把平面记为复平面，\(Q\) 对应乘 \(i\)。每条正尺度原边可写成 \(x=z y\)，其中 \(|z-2i|\le\varepsilon\)。因此
\[
B_\varepsilon=\max_{|z-2i|\le\varepsilon}\frac{|z-1|}{|z|-1}
\tag{IQ14}
\]
是 \(s/(t-a)\) 的共同上界。对 \(\varepsilon<1\)，最大值存在且分母为正；沿全部边求和给长度上界 \(B_\varepsilon t_0\)。线性乘子 \(F(y)=(z_*-1)y\) 取最大点 \(z_*\)，使同一原图的每步及总长度达到。最慢距离图的乘子为 \(z_0=i(2-\varepsilon)\)，对于 \(\varepsilon=19/20\)，其尾系数为 \(29\)。在边界参数 \(z(\theta)=\varepsilon\sin\theta+i(2-\varepsilon\cos\theta)\) 上，\(|z(\theta)|\) 于零点导数为零，\(|z(\theta)-1|\) 的导数为 \(-\varepsilon/|z_0-1|<0\)。负的小角度便给比 \(29\) 大的尾系数；达到最慢距离的常数乘子未达到全扰动球的最长尾。

<a id="dd-index-quotient-obstructions"></a>
## C484-v1 · 普通芽商与径向商的两个障碍

**普通一致拓扑。** 固定连续非减 \(\Delta:[0,R]\to[0,\infty)\)，\(\Delta(0)=0,\ \Delta(t)>0\) 于正尺度。令 \(X\) 为连续非减 \(D\)，满足 \(D(0)=0,\ 0\le D(t)<\Delta(t)\) 于正尺度，配一致范数拓扑。以小窗完全相等为芽等价。这个芽商有至少两个点（例如 \(0\) 和 \(\Delta/2\)），每个类在 \(X\) 稠密。给定待逼近的 \(D\) 和指定芽的代表 \(B\)，在 \(0\le t\le\delta\) 取 \(B(t)\)。在 \(t\ge\delta\)，当 \(B(\delta)\ge D(\delta)\) 取 \(\max(B(\delta),D(t))\)，否则取 \(D(t)-D(\delta)+B(\delta)\)。连接处连续，整个函数非减、非负且低于 \(\Delta\)；后两段的误差至多 \(|B(\delta)-D(\delta)|\)，第一段由零处连续性趋零。非空开饱和集必碰到每个稠密类，故商只有空集和全空间两个开集。取 \(\Delta=g^2/2\) 且 \(g(t)<2t\) 于窗内，这个障碍已经发生在严格 DD2 补偿证书内。它把 [C177](../../canonical/topological_repair_obstructions.md#tr-germ) 的障碍保到单调、严格可行的证书子类。

**同一个完整图的径向商。** 固定 \(\lambda=1,\ S=\{0\}\times\mathbb R\)，取
\[
F(v,z)=\bigl\{(v^3,bv^2): b\in\{-1,0,1\}\bigr\}.
\tag{IQ13}
\]
这是全域非空、闭的完整关系，精确零集为 \(S\)。每个输入 \((u,w)\) 有唯一法向解 \(v+v^3=u\) 及全部输出 \((v,w-bv^2)\)。以 \((0,w)\) 作最近输入锚，内积恰为 \((1-b^2)v^4\ge0\)，真残差恰为 \(|v|^3\)，由 \(b=0\) 在完整纤维中达到。因此同一个 \(D=0,\psi(\rho)=\rho^{1/3}\) 合同覆盖全部输出并取等。任意分支序列都共享 \(t_k=t_{k+1}+t_{k+1}^3\)，任意正初距下 \(t_k\downarrow0\)，且 \(t_k^2\sim 1/(2k)\)：倒数平方差 \((2+t_{k+1}^2)/(1+t_{k+1}^2)^2\to2\)。

每步选 \(b=0\) 时，实际长度为正初距 \(t_0\)，轨道点收敛。每步选 \(b=1\) 时，切向增量的绝对值为 \(t_{k+1}^2\)，故轨道无界且实际长度发散。从相同初值取切向坐标为零，另可选 \(b=-1\) 直到切向坐标首越 \(1\)，再选 \(b=1\) 直到首降至 \(0\) 以下，然后重复。每段有限步完成，超越量趋零，两端各聚于 \(0,1\)，得到有界、距离趋零但点不收敛且无限长的轨道。径向商每条轨道完全相同，原空间的长度和点收敛仍不同。此例属于弱幂模的 DD2，完整 DD1 的线性正则和步长门不适用。

**整个准确下降包络仍会丢失长度门。** 固定 \(p=5/2\)，令 \(\mu(t)\) 是 \(a\mapsto a+a^p\) 的逆。在同一充分小窗设置
\[
g_m(a)=a^m,\qquad
D_m(t)=\tfrac12\big[\mu(t)^{2m}-2\mu(t)^{p+1}-\mu(t)^{2p}\big],\qquad m\in\{5/4,13/8\}.
\]
因 \(2m<p+1\)，括号作为 \(\mu(t)\) 的函数在零附近非负、严格增。\(G_m(\mu(t))=t^2+2D_m(t)\)，且 \(g_m(\mu(t))<t\le B(t)\)，所以两数据在 C472 中有同一个准确 \(\mu\)。其真实最坏长度分别为 \(\sum_{j\ge0}(\mu^{j+1}(t))^m\)。令 \(a_j=\mu^j(t)\)，则 \(a_j=a_{j+1}+a_{j+1}^p\) 给 \(a_{j+1}^{1-p}-a_j^{1-p}\to p-1\)，故 \(a_j\sim[(p-1)j]^{-1/(p-1)}\)。两组级数的幂分别为 \(5/6\) 与 \(13/12\)，前者由一个完整取等图达到无限长度，后者在完整自由类统一有限长。等价类即使保留全部准确径向迭代，仍须另保支付 \(g_m\circ\mu\)。

即便用相容度量把一个下降包络变成几何收缩，物理距离也须另作比较。例如 \(d_*(t,0)\ge c t^\alpha\)（\(c,\alpha>0\)）若成立，则 \(d_*\) 的几何率推出 \(t\) 的几何率，与 (IQ13) 的 \(k^{-1/2}\) 径向率矛盾。Meyers 的相容压缩度量定理适用于紧窗内有全局吸引固定点的连续单值径向映射，此处由 \(\mu^k(R)\downarrow0\) 及保序得到共同吸引；该定理本身不给这样的统一幂比较。任意实际轨道的物理结论仍需额外保留位移、原范数比较或纤维动力学。
