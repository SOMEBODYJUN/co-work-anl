# 构造席 · 临界余量、实际长度和商距离

**状态** candidate，已在固定输入上完整推导，待交叉复核与归档裁决。依赖 [SPEC](../SPEC.md) 的 f23b3b01f 版本及 [GF1–GF6 与 C472](../../../topics/dd2/functional_power_recovery.md#general-monotone-defect-exact-tail)。使用原近端关系、完整真残差、原锚下界与欧氏实际步。下面的 \(m\) 是逆模幂，\(\nu\) 是余量幂，均有别于 DD1 的 \(L,\sigma(t)\)。

<a id="critical-deficit"></a>
## 1. 相同指数主项，临界余量决定真实尾

固定 \(m>1,\ c,\lambda,A>0\)，令 \(g(t)=\lambda\psi^{-1}(t)=ct^m\) 且 \(G(t)=t^2+g(t)^2\)。正尺度取 \(\mathscr L(t)=\log(1/t)\) 和
\[
 D_*(t)=\frac{g(t)^2}{2},\qquad \epsilon(t)=A t^\nu \mathscr L(t)^\beta,\qquad
 D(t)=D_*(t)-\epsilon(t),\qquad \Phi=-D .
\]
取 \(\nu>2m,\ \beta\in\mathbb R\)，或 \(\nu=2m\) 且 \(\beta<0\)，或 \(\nu=2m,\beta=0,0<A\le c^2/2\)。可缩到 \(0<R<1\)，使 \(D(0)=0\) 连续、非减且 \(0\le D<D_*\) 于正尺度。幂对数余量为 \(o(t^{2m})\) 时，其导数为 \(\epsilon(t)(\nu-\beta/\mathscr L(t))/t=o(t^{2m-1})\)，故上述单调性成立。等阶常系数时 \(D\) 是非负纯幂。

取 \(g(t)<t\) 的小窗。在 GF2 中，\(B(t)\ge t\) 且 \(g^{-1}(B(t))>t\)，另有 \(G^{-1}(t^2+2D(t))<t\)。故唯一活动支为能量，
\[
 \mu(t)=G^{-1}(G(t)-2\epsilon(t)),\qquad \phi=\mu,\qquad \ell(t)=g(\mu(t)).
 \tag{1}
\]
\(\phi\) 是从给定证书导出的最紧统一下降曲线。另加预设更紧 \(\phi\) 时仍须验 GF3。由
\[
 2\epsilon(t)=G(t)-G(\mu(t))\ge t^2-\mu(t)^2
\]
先得 \((t-\mu(t))/t=O(t^{2m-2})\to0\)。再在 \([\mu(t),t]\) 用中值定理，\(G'(\xi)\sim 2t\)，故
\[
 t-\mu(t)\sim\epsilon(t)/t,\qquad \ell(t)\sim ct^m .
 \tag{2}
\]
等式 (1) 直接保留实际正余量。

对任一 \(t_0\in(0,R]\) 设 \(t_{j+1}=\mu(t_j)\)，定义数到阈值 \(t\) 的最坏步数 \(N(t)=\min\{j:t_j\le t\}\)。因为 \(t_{j+1}/t_j\to1\)，在每个 \([\mu(u),u]\) 中 \(v/u\to1\) 一致，且 \(\mathscr L(v)/\mathscr L(u)\to1\) 一致，从而
\[
 \int_{\mu(u)}^u \frac{v}{\epsilon(v)}\,dv\ \sim\ 1,\qquad
 \int_{\mu(u)}^u \frac{c\,v^{m+1}}{\epsilon(v)}\,dv\ \sim\ \ell(u).
 \tag{3}
\]
这是区间内一致比较与 (2)，无须导入正则变化定理。用任意固定相对误差夹住从充分靠后开始的所有区间，再累加。阈值位于相邻两点之间时只差一个有限趋于 1 的单元。得到
\[
 N(t)\sim\frac{t^{2-\nu}\mathscr L(t)^{-\beta}}{A(\nu-2)},\qquad
 W(t)\sim\int_{0}^{t}\frac{c\,v^{m+1}}{\epsilon(v)}\,dv
 \quad\text{当积分有限}.
 \tag{4}
\]
后者若发散，则 \(W(t)=+\infty\) 对所有小正 \(t\)。积分主项由换元和直接求导所得，完整分类为

| 余量 | 自由完整类的真实最坏尾 \(W(t)\) |
| --- | --- |
| \(\nu<m+2\) | \(\displaystyle W(t)\sim\frac c{A(m+2-\nu)}\,t^{m+2-\nu}\mathscr L(t)^{-\beta}\) |
| \(\nu=m+2,\ \beta>1\) | \(\displaystyle W(t)\sim\frac c{A(\beta-1)}\,\mathscr L(t)^{1-\beta}\) |
| \(\nu>m+2\) 或 \(\nu=m+2,\ \beta\le1\) | \(W(t)=+\infty\) |

对于局部 \(U\) 按 C472 核共同全边覆盖和首出位置预算，有限侧给实际步长、集合距离和点收敛。其匹配完整图给最坏距离计步和准确尾。固定一般图可能更快，另外指定凸目标时不继承自由类的点误差最优性。

<a id="singleton-sharpness"></a>
## 2. 同一连续单值原图覆盖所有正初距

在足够小的统一窗，\(s(t)=g(\mu(t))\) 满足严格三角
\[
 t-\mu(t)<s(t)<t+\mu(t).
\]
确实第一商由 (2) 及 \(\epsilon\le g^2/2\) 为 \(O(t^{m-1})\to0\)，第二商亦趋零。令
\[
 \cos\alpha(t)=\frac{t^2+\mu(t)^2-s(t)^2}{2t\mu(t)},\qquad 0<\alpha(t)<\pi .
\]
在 \(\mathbb R^2\)，令 \(T(0)=0\)，令 \(T\) 把半径 \(t\) 改为 \(\mu(t)\) 并旋转 \(\alpha(t)\)。函数 \(\mu\) 是严格增的，因为 \(t^2+2D(t)\) 严格增。角度 \(\alpha\) 连续且趋零。窗外用 \(\mu(R)+(t-R)\) 和常角 \(\alpha(R)\) 延拓。半径是全轴严格增同胚，逐半径的旋转有显式逆，零处连续由半径趋零保证。故 \(T\) 是全域同胚且唯一不动点为 0。取 \(F=(T^{-1}-I)/\lambda\)，完整 \(J_{\lambda F}=T\)，\(F\) 处处有唯一值且连续，精确零集 \(S=\{0\}\)。

对窗内每条边唯一最近锚为 0。余弦定理和 (1) 给
\[
 \|x-y\|=s(t),\quad r_F(y)=s(t)/\lambda,\quad
 \psi(r_F(y))=\mu(t),\quad
 \langle x-y,y\rangle=(t^2-\mu(t)^2-s(t)^2)/2=-D(t).
\]
图内半径不变窗，零驻定。每个正初距的轨道因此同图实现 (1)–(4)，包括实际长度的发散。单点下点误差就是半径，有限侧 W 的点误差取等属于 C472 的自由目标图。

**最小分离。** 固定 \(1<m<2\)、\(\nu=m+2\)。取同一 \(g,A\)，分别用 \(\beta=0,2\)。两数据的 \(D_1/D_2\to1\)、\(\sigma_1/\sigma_2\to1\)、\(D_i/D_*\to1\)，纯幂主项和归一临界系数全相同。全域连续单值见证的实际长度一者无限，一者有限。取 \(\epsilon=0\) 的第三数据也处于该粗等价类。用同一余弦公式令 \(\mu(t)=t\)，此时仍有严格三角，内积与真残差仍准确。在窗外保半径并接同一常角即可保持唯一不动点为零。其小正半径轨道从不降距。因此原指数对，即便加上缺陷的首项系数和相对 \(o(1)\) 等价，也不能决定下降相位或有限长度。

<a id="log-deficit-metric"></a>
## 3. 余量对数商距离的稳定性

固定 \(g=ct^m\)。以正的连续余量在零端定义扩展伪距离
\[
 d_\epsilon(\epsilon_1,\epsilon_2)=
 \limsup_{t\downarrow0}\left|\log\frac{\epsilon_1(t)}{\epsilon_2(t)}\right| .
\]
三角来自对数差的三角不等式。\(d_\epsilon=0\) 等价于 \(\epsilon_1/\epsilon_2\to1\)。在每个有限距离分量，取这个零距离等价关系即得真度量。如果允许同一参考余量的任意连续有界对数改变量，所得商等距于 \(C_b((0,R])/\{h:h(t)\to0\}\) 的商范数。确实左端为趋零处 \(\limsup|h|\)，从范数定义给下界，再在远离零的一段用连续截断抹去 \(h\) 给上界。这里只把满足 HYP-001 和 \(\epsilon\in(0,D_*]\) 的代表送入 DD 帽。可用代表集在商中的闭性和完备性留待核验。

令 \(\epsilon_0\) 为 §1 的幂对数参考，比较任意 \(\epsilon>0\) 满足同一 \(g\)、\(D_*-\epsilon\) 非负连续非减，且 \(d=d_\epsilon(\epsilon,\epsilon_0)<\infty\)。对每个 \(\eta>d\)，缩窗可逐点夹
\[
 e^{-\eta}\epsilon_0\le\epsilon\le e^\eta\epsilon_0 .
\]
若两端参考数据均满足非负非减条件，(1) 使余量序逆转为 \(\mu\) 序。由于这些 \(\mu\) 都严格增，迭代、\(\ell=g\circ\mu\) 和尾和保持序，计步也按较小 \(\mu\) 较快的方向有序。若较大参考超过 \(D_*\)，截为 \(\min\{e^\eta\epsilon_0,D_*\}\)。在允许参数中这仅会出现于常系数等阶情形，因此截后的 \(D\) 仍非负非减，较大参考幅度不会超过 \(e^\eta A\)。

因此同一有限侧或无限侧对整个有限距离分量成立，只需与一个幂对数参考同分量。若 \(W_{\epsilon_0}<\infty\)，由 (4) 按振幅的反比关系，
\[
 e^{-d}\ \le\ \liminf_{t\downarrow0}\frac{W_\epsilon(t)}{W_{\epsilon_0}(t)}
 \ \le\ \limsup_{t\downarrow0}\frac{W_\epsilon(t)}{W_{\epsilon_0}(t)}
 \ \le\ e^d .
\]
最坏计步 \(N\) 有同样比值界。可先在共同小窗选同一正初距，或对固定较大初距删有限次进窗前缀。比较夹逼不要求被扰动余量有导数或逐步自忽略性。距离零给准确相同的尾和计步首项。常比例余量使界取等，只要两组数据都可用。这里的连续性针对证书空间和可实现的共同最坏量。具体图对算子拓扑的扰动是否能推出余量对数小，需要独立建立完整残差和锚缺陷的传递。

## 4. 边界与下一复核

- [C424 与 WR9–WR10](../../../canonical/dd2_power_defect_finite_length.md#dd2-vanishing-budget) 在 \(c=\lambda=1,\ 1<m<2\) 已给次阶余量的长度门、对数两侧及连续单值旋转。§1、§2 对该原型作独立重构。本文相对原型的比较量包括实际最坏计步和尾的首项、余量对数商及其定量扰动常数。§5 的步帽支推广单列为候选。[C451](../../../topics/dd2/nonpower_rates.md#dd2-log-half-order) 则对应零缺陷、改动误差模的另一原型。
- 此处的度量定义在严格余量的正侧。零余量是该参数域的边界。
- 变 \(g\)、多次换支或原 \(\Phi>0\)、非单调原模的精确延拓开放。最小下一动作是冷读一次「严格三角 → 全域可逆关系 → 完整真残差」和在同一初距的计步截断。外部发表优先尚无认证。

<a id="both-active-branches"></a>
## 5. 同一余量分析穿过能量与步帽两支

仍取 \(g(t)=ct^m,\ m>0\)，现在用完整临界帽
\(D_*(t)=\max\{g(t)^2/2,\ g(t)(g(t)-t)\}\)。只考察 \(\epsilon=A t^\nu\mathscr L(t)^\beta=o(g(t)^2)\) 的临界逼近，令 \(D=D_*-\epsilon\)。三段中均可缩小工作窗，使 \(D\) 非负连续非减。\(m<1\) 时帽为 \(c^2t^{2m}-ct^{m+1}\)，其导数首项 \(2mc^2t^{2m-1}\) 为正且压过另两项。\(m=1\) 时帽是正系数乘 \(t^2\)，导数同样压过 \(\epsilon'\)。\(m>1\) 已在 §1 核完。

设 \(a=\min\{1,m\}\) 且取下表 \(B_m\)。在所有这些局部合同内，
\[
  t-\mu(t)\sim \frac{\epsilon(t)}{B_m t^{2a-1}},\qquad
  \ell(t)\sim c t^m .
\]
两支固定的范围以及交点处理如下。

| 参数 | 活动支 | \(B_m\) |
| --- | --- | --- |
| \(m>1\) | 能量 | \(1\) |
| \(m=1,\ c\le2\) | 能量 | \(1+c^2\) |
| \(m=1,\ c>2\) | 步帽 | \(c(2c-1)\) |
| \(0<m<1\) | 步帽 | \(2mc^2\) |

若 \(0<m<1\)，则 \(g(t)/t\to\infty\)。能量帽临界值 \(g(t)^2/2\) 与步帽临界值 \(g(t)(g(t)-t)\) 的间隔同阶于 \(g^2\)，所以 \(\mu_B<t<\mu_E\) 于小窗。由 \(B(t)=g(\mu_B(t))\) 和 \(B(B-t)=D\) 得
\[
 \epsilon(t)=(g(t)-g(\mu(t)))(g(t)+g(\mu(t))-t).
\]
因 \(g(\mu(t))=B(t)\ge t\)，第一因子至多 \(\epsilon(t)/g(t)=o(g(t))\)，于是 \(\mu(t)/t\to1\)。中值定理给 \(g(t)-g(\mu(t))\sim mc\,t^{m-1}(t-\mu(t))\)，第二因子 \(\sim2ct^m\)，即表中最后一行。\(m=1,\ c>2\) 时同一恒等式照用，第二因子为 \((2c-1+o(1))t\)。若 \(m=1,\ c<2\)，帽的固定二次系数间隔表明能量支独占，或 \(g(t)\le t\) 直接排除步帽。\(m=1,\ c=2\) 时名义临界相同，但令 \(e=\epsilon(t)/t^2\to0\)，能量和步帽分别给
\[
  \mu_E(t)/t=\sqrt{1-2e/5}=1-e/5+O(e^2),\quad
  \mu_B(t)/t=(1+\sqrt{9-4e})/4=1-e/6+O(e^2).
\]
能量支在正 \(e\) 小窗更小。其导数 \(G'=2(1+c^2)t\) 给同一表项。

因此 §1 的区间积分证明也适用于全部表项，时间与长度积分的密度分别变为
\[
 \frac{B_m u^{2a-1}}{\epsilon(u)}
 \qquad\text{和}\qquad
 \frac{cB_m u^{m+2a-1}}{\epsilon(u)} .
\]
尾长的准确临界幂是 \(\nu=m+2a\)，临界时恰需 \(\beta>1\)。前侧首项为
\(\frac{cB_m}{A(m+2a-\nu)}t^{m+2a-\nu}\mathscr L(t)^{-\beta}\)，临界可和首项为
\(\frac{cB_m}{A(\beta-1)}\mathscr L(t)^{1-\beta}\)。
时间在 \(\nu>2a\) 时为
\(\frac{B_m}{A(\nu-2a)}t^{2a-\nu}\mathscr L(t)^{-\beta}\)，
可用的零指数边界 \(\nu=2a,\ \beta<0\) 给
\(\frac{B_m}{A(1-\beta)}\mathscr L(t)^{1-\beta}\)。
整个命题的全图准确性由 C472 的自由闭目标构造给出。特别在 \(m<1\) 时 \(g(\mu(t))\gg t+\mu(t)\)，所以 §2 的单点实现没有该分支的参数。时间、尾部分类和固定单点可实现性是不同量词。
