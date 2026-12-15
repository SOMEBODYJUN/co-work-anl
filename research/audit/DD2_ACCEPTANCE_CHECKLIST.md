# DD1–DD2 最终验收清单

**当前认领** `待认领`

这是当前主任务的工作清单，也是最终应交给作者的完整答卷。题面来自[作者原协议](../topics/dd2/DD2_FINAL_ACCEPTANCE_PROTOCOL.md)。225 项主问题与交付物保留原文及次序，55 项明确补列公式检查、恢复类别、分支审查等原协议义务。每项有自己的勾选框。以前的[总索引及分节审计](FINAL_PROTOCOL_MASTER_2026-11-21.md)只提供复核所需证据。新会话先读 [GPT Pro 开工提示词](DD2_PRO_START_HERE.md) 的核心说明并完成自检，再继续首个未勾项。

## 逐项执行

1. 恢复并安全同步 PPA 仓库。通读原协议的假设、公式、质量要求及 README、RESEARCH_STATE、CLAIMS、FAILED_ROUTES。运行 `git fetch origin main` 和 `python3 research/code/dd2/verify_acceptance_checklist.py`。认领第一项未勾任务，把顶部「当前认领」改为该编号。每次只认领一项。可以研究当前项需要的后续依赖，勾选仍按清单顺序。
2. 写出当前题的精确数学问题和答案，核对原量词、适用域和边界。成立须有完整证明；不成立须有严格反例或足以裁决原问题的精确错误证明；文献须定位一手证据；交付物须实际完成且可复核。原题若要求条件或分类，必须给出原范围内该问要求的条件及证据。复用旧证明时逐项独立核对，引用到具体正文，必要时补证明或反例。
3. 在该项下面填写四个字段，以本页为答卷。裁决只接受 `Proved`、`Sharp`、`Strict Extension`、`Equivalent / Recovered`、`Refuted`、`Invalid`、`Verified` 或 `Delivered`。末两种用于经过核实的文献或审查事实及实际交付物。合理的附加条件须写在结论和证明里。用以下缩进格式填写，证据链接相对于此 Markdown 文件。

   ```markdown
     - **裁决** Proved
     - **结论** 写出对原题的完整答案和适用范围
     - **证据** [证明](../topics/dd2/core.md#dd2-reverse)
     - **复核** 写出已重构的关键推导、核实的边界和对异议的裁决
   ```

4. 有了完整证据才打勾，并把顶部恢复为「待认领」。把这一项的答卷和证据一起暂存，运行 `python3 research/code/dd2/verify_acceptance_checklist.py --staged`。以 `DD2 <编号>: <实质结果>` 为标题单独 commit。push 后再次 fetch，确认该项及证据已进入远端 `main`，才能认领下一项。提交标题由 Git 记录，按题号可以定位相应提交。
5. 若缺证明，继续研究当前题。可以换路线或严谨地证伪，不能换掉原问题。仅有 `Open`、`Partial`、候选、未排除的致命异议、链接指向概述，或缺少同量词证据时，当前框保持未勾。必要时做保留该认领编号的中途 checkpoint，恢复后继续同一项。
6. 全部勾完后，执行 `git fetch origin main` 和 `python3 research/code/dd2/verify_acceptance_checklist.py --final`。逐项复核实际数学证据，把**远端完整清单（所有题号、勾选、结论、证据与复核）**原样作为最终答卷交还作者，同时给出最终提交。中途暂停只能报告当前题号、已勾数量和具体研究进展。脚本检查任务覆盖、记录格式、证据文件与单项提交历史；数学验收依赖每项的证明、反例和复核。

## §1 DD2 的数学身份是否已经完全固定？

- [x] `S01.01` DD2 究竟削弱了 A、B 中的哪一个？是否同时推广了二者？
  - **裁决** Proved
  - **结论** DD1 和 DD2 都允许一般有符号零锚函数 \(\Phi\)。DD1 讨论稿在线性输出真误差界下给出统一比例的 A 与输入型 \(B_\Phi\)。DD2 从把 A 改为指定的逐尺度目标 \(a\le\varphi(t)\) 出发，再反推允许的锚定缺陷或所需的误差界强度。DD2 允许一般输出真残差误差界 \(\psi\)，而 C400 固定 \(\ell\) 算出了精确反演特例。C401 在一般 \(\psi\) 下用附加耗散和可积性获得同一步长度势。如果 B 特指原稿 \(s\le B_\omega(t)\) 或 DD1 的 \(s\le B_\Phi(t)\)，该输入步长根界仍由 \(\Phi\) 决定。输出误差界 \(\psi\) 是另一项前提。老师提出的 \(s\le C a\) 另有自身量词。
  - **证据** [原 A 与输入 B 的定义](../canonical/ppa_ab_necessary_bounds.md#ab-scope)、[DD1 作者讨论稿第七及十三节](../manuscripts/dd1_2026_11_20/DD1_2026-11-20_教师讨论稿.md)、[C400 固定线性误差界反演](../topics/dd2/core.md#dd2-reverse)、[C401 一般误差界和长度势](../topics/dd2/core.md#dd2-general-gauge)。
  - **复核** 固定 \(L=\ell/\lambda\)，C400 逐尺度只把目标 \(r\) 换成 \(A(t)/t\)，没有改变输出误差界及同一输入锚。取 \(A(t)=\kappa t\) 即为统一比例版本。锚定内积展开后仍给 \(s^2-ts+\Phi(t)\le0\)，与 \(\psi\) 无关。C401 则用 \(t\le a+s\le s+\psi(s/\lambda)\) 得到位移下界，再与平方能量配合推导长度势。两条推导明确区分 A、输入步长上界和输出误差界。
- [x] `S01.02` DD2 的一般下降函数与旧 A 的固定收缩因子之间是什么关系？
  - **裁决** Proved
  - **结论** 旧 A 是 \(A(t)=\kappa t\) 的特例。在共同距离窗 \(0<t\le R\)，给定下降函数 \(A\) 能由某个统一 \(\kappa<1\) 控制，充要条件是 \(\sup_{0<t\le R}A(t)/t<1\)。DD2 允许 \(A(t)<t\) 而该上确界为 1。这里判断的是从指定比较曲线能否推出统一比例，固定算子的实际率有时更强。
  - **证据** [C400 的目标比率和旋转取等例](../topics/dd2/core.md#dd2-trajectory)。
  - **复核** 逐尺度除以 \(t>0\) 即得上确界条件。取 \(A(t)=t/(1+t)\)、\(L=\lambda=1\) 和旋转角 \(\cos\theta(t)=(1+t)/2\)。余弦定理给 \(s=a=A(t)\)，径向严格增的完整近端使 \(r_F(y)=a\)，且锚定内积为 \(t^2/2-a^2\)。实际比率 \(a/t=1/(1+t)\to1\)，所以在线性真误差界仍取等时，也有任何统一 \(\kappa<1\) 都失败的 DD2 算子。
- [x] `S01.03` DD2 的步长控制究竟是一般函数包络，还是直接的有限长度耗散不等式？
  - **裁决** Proved
  - **结论** DD2 保有输入型逐步上包络 \(s\le B_D(t)=(t+\sqrt{t^2+4D(t)})/2\)，对有符号下界可用较精确的 \(B_\Phi\)。在有限长度层，可以用上包络加可和的比较迭代，也可以由 C401 的净耗散直接得到 \(s\le(2/\delta)[\Theta(t)-\Theta(a)]\)。下降 \(a\le A(t)\) 与这两个长度充分机制分别判定。
  - **证据** [C400 输入步长与轨道例](../topics/dd2/core.md#dd2-trajectory)、[C401 同一步耗散和积分势](../topics/dd2/core.md#dd2-general-gauge)。
  - **复核** 在 C401 的前提下，\(s\ge\chi(t)\) 及 \(t^2-a^2\ge\delta s^2\) 给 \(s\le(t^2-a^2)/(\delta\chi(t))\le(2/\delta)\int_a^t u/\chi(u)\,du\)，第二步用 \(\chi\) 非减。反之，仅用 C400 的 \(A(t)=t/(1+t)\) 取等实例，沿真实轨道 \(s_k=t_{k+1}=(k+1+t_0^{-1})^{-1}\)，总长发散。
- [x] `S01.04` DD2 对算子 `F`、目标集 `S`、近端参数 `\lambda`、投影点、合法近端对有哪些精确要求？
  - **裁决** Proved
  - **结论** 普通 DD2 固定欧氏空间 \(H\)、关系 \(F:H\rightrightarrows H\)、闭非空 \(S\subseteq F^{-1}(0)\)、\(\lambda>0\)、开集 \(U\) 及 \(R>0\)。对 \(x\in U_R=\{x\in U:d(x,S)\le R\}\) 和每个 \(y\in\mathcal J(x)\subseteq\{z:x-z\in\lambda F(z)\}\)，要求某个 \(p\in P_S(x)\) 满足同边锚定下界，并在实际输出上核 \(a\le\psi(\inf_{v\in F(y)}\|v\|)\)。一步版只量化已有边；轨道版另要求 \(\mathcal J(x)\ne\varnothing\) 和留域。若输出误差界局部有定义，需对实际 \(y\)、\(r_F(y)\)，以及使用单调比较时的 \(s/\lambda\)，逐一检查评价窗。
  - **证据** [对象、复合图与误差域](../canonical/ppa_ab_necessary_bounds.md#ab-scope)、[C400 基本量词](../topics/dd2/core.md#dd2-reverse)、[C401 工作窗及留域预算](../topics/dd2/core.md#dd2-general-gauge)、[C414 有符号正尺度版本](../canonical/dd2_general_phi_exact.md)。
  - **复核** 边包含式给实际图值 \((x-y)/\lambda\in F(y)\)，所以 \(0\le r_F(y)\le s/\lambda\)，不要求残差下确界达到。锚的距离是输入尺度 \(t\)，误差界使用输出距离 \(a\)。C414 原陈述只取 \(t>0\)。在 C400/C401 的 \(D(0)=0\) 下，\(t=0\) 时唯一最近锚是 \(x\)，锚定内积为 \(-s^2\)，因此只能驻定。有限前缀长度严格小于工作域余量时，下一输入仍在 \(U_R\)，于是可以再次调用覆盖。
- [x] `S01.05` 是所有合法近端输出满足条件，还是只要求存在某个选择？
  - **裁决** Proved
  - **结论** 在所声明的已覆盖关系 \(\mathcal J\) 中，每个受检输入的每个允许输出都须满足两个条件，因而轨道定理量化 \(\mathcal J\) 上的所有选择。若对每个输入只找到一条好边，可以用好边构成非空允许子关系；结论只覆盖这个子关系。当且仅当使用完整关系作允许关系时，定理的量词才覆盖全部原近端输出。
  - **证据** [完整窗与允许图的定义](../canonical/ppa_ab_necessary_bounds.md#ab-scope)、[C400 每边锚条件](../topics/dd2/core.md#dd2-reverse)、[C408 分支及完整残差覆盖](../../CLAIMS.md#c408)。
  - **复核** 取 \(\lambda=1,S=\{0\},F(y)=\{y,-2y\}\)。直接解包含式得 \(J_F(x)=\{x/2,-x\}\)，且 \(r_F(y)=|y|\)。好支 \(y=x/2\) 的锚内积为 \(x^2/4\) 并严格收缩；坏支 \(y=-x\) 的内积为 \(-2x^2\)，且非零轨道在两点间来回切换。即使完整真误差界成立，选定好支仍不能支撑完整关系的收敛结论。
- [x] `S01.06` 零点锚定条件对所有最近点成立，还是仅对某个最近点成立？
  - **裁决** Proved
  - **结论** 锚定条件的确切量词为 \(\forall x\in U_R\ \forall y\in\mathcal J(x)\ \exists p\in P_S(x)\)。其中 \(p\) 可随该边变化。要求对每个最近锚或每个目标零点都成立，是更强的假设。
  - **证据** [C400 的逐边最近锚](../topics/dd2/core.md#dd2-reverse)、[C414 的有符号锚条件](../canonical/dd2_general_phi_exact.md)、[C400 由有限零集加边反演完整图](../topics/dd2/core.md#dd2-geometry)。
  - **复核** 在实线上取 \(S=\{-1,1\}\)、\(x=0,y=1/2\)。最近输入锚有两个。取 \(p=1\) 得内积 \(1/4\)，取 \(p=-1\) 得 \(-3/4\)，所以 \(\Phi=0\) 仅在一个最近锚成立。取 \(\lambda=1,J=P_S\cup\{(0,1/2)\}\) 再反演原算子，所有投影边可用自身输出作锚；特殊输出的真残差为 \(1/2\)，其距离也是 \(1/2\)。反例保留了完整闭图、覆盖和真输出界。
- [x] `S01.07` DD2 是否要求预解式单值、局部存在、满射性、连续性、闭图或其他结构？
  - **裁决** Proved
  - **结论** 一步 DD2 不要求 \(J_{\lambda F}\) 单值、连续、闭图或全域非空；计算以受检的已有边为对象。欲对实际选择轨道保证续接，必须有局部允许边覆盖及留域，或直接已知所研究的轨道一直合法。有限长度分支由完备性和已声明的 \(S\) 闭性识别点极限；普通版本不另外使用原算子闭图。\(I+\lambda F\) 的全域满射等价于完整预解式全域非空，只是较强的覆盖方式。
  - **证据** [一步版的允许关系](../topics/dd2/core.md#dd2-reverse)、[C401 局部覆盖、留域与点极限](../topics/dd2/core.md#dd2-general-gauge)、[由近端关系反演 F](../canonical/ppa_ab_necessary_bounds.md#ab-scope)。
  - **复核** 例如 \(\lambda=1,S=\{0\}\)，取 \(J(x)=\{x/2\}\)，仅对 \(x>1\) 再加 \(x/3\)。反演所得完整图多值且不闭，因附加边趋于未包含的 \((1,1/3)\)。每条边的锚内积非负，\(r_F(y)=|y|\)，且 \(a\le t/2\)、\(s\le t\)，故覆盖、距离和有限长度仍成立。若仅在某个小窗取 \(J(x)=\{x/2\}\)，窗外为空，反演同样给出小窗内结论而无全局覆盖。
- [x] `S01.08` 对有限维欧氏空间与一般 Hilbert 空间，哪些结论仍然有效？
  - **裁决** Proved
  - **结论** 实 Hilbert 空间在同样的近端边、最近锚、输出误差界、覆盖与留域前提下，保留普通 DD2 的一步估计、比较递推和 C401 有限长度及强点收敛。自由目标类的二维几何取等可嵌入任一维数至少二的实 Hilbert 空间。非空范数闭集在有限维有最近点，一般无限维需要另验；闭凸目标可用 Hilbert 投影。近似锚、弱聚点和物理 shadow 各按对应版本验收。
  - **证据** [C400 欧氏证明和二维构形](../topics/dd2/core.md#dd2-geometry)、[C401 耗散、留域与 Cauchy 极限](../topics/dd2/core.md#dd2-general-gauge)、[Hilbert 最近锚反例和约化条件](../topics/dd2/pppa_recovery.md)。
  - **复核** 平方展开、三角不等式、残差比较和势积分都不调用维数或紧性。有限前缀受控后，尾长趋零使轨道为 Cauchy，完备性给强极限，范数闭的 \(S\) 以距离趋零识别极限。\(\ell^2\) 中 \(S=\{(1+1/n)e_n:n\ge1\}\) 的不同点彼此至少隔 \(\sqrt2\)，故范数闭，\(d(0,S)=1\) 却不达到。这个反例排除了从一般 Hilbert 范数闭性直接获得最近锚的推断。
- [x] `S01.09` 原来的 `B_\omega`、新的 `B_\Phi`、输出相对步长条件是否被严格区分？
  - **裁决** Proved
  - **结论** 旧 \(B_\omega(t)=(t+\omega(t))/2\) 是输入尺度的实际步长上界。DD1 的 \(B_\Phi(t)=(t+\sqrt{t^2-4\Phi(t)})/2\) 同样控制输入尺度，在存在合法锚定边的尺度上使用。若以 \(D=[-\Phi]_+\) 代入，则得到放宽上界 \(B_D(t)\)，正 \(\Phi\) 时一般变松。老师提出的 \(s\le C a\) 使用输出距离，方向也与 \(a\le Ls\) 不同。
  - **证据** [原输入 B 与量词](../canonical/ppa_ab_necessary_bounds.md#ab-scope)、[DD1 作者讨论稿第七及十三节](../manuscripts/dd1_2026_11_20/DD1_2026-11-20_教师讨论稿.md)、[C414 精确有符号根界](../canonical/dd2_general_phi_exact.md)。
  - **复核** 对同一个最近输入锚 \(p\) 展开，\(\|2y-x-p\|^2=t^2-4\langle x-y,y-p\rangle\)。因此锚定反射界 \(\omega(t)\) 对应 \(\Phi_\omega(t)=(t^2-\omega(t)^2)/4\)，代入恰得 \(B_{\Phi_\omega}=B_\omega\)。这是同一锚的等价式，输入步长上界本身不会反推出反射条件。取完整 \(J=P_{\{0\}}\)，非零输入有 \(s=t>0\) 与 \(a=0\)，可满足输入步长界及 \(a\le Ls\)，而 \(s\le C a\) 对任何有限 \(C\) 都失败。
- [x] `S01.10` DD2 所有函数的定义域、连续性、单调性、非负性、可逆性要求是否真正必要？
  - **裁决** Proved
  - **结论** 按一步、整窗、标量递推和长度版本逐项裁决。\(\Phi\) 的有限逐尺度几何不需跨尺度连续、单调、非负或可逆；有边强制 \(\Phi(t)\le t^2/4\)。原 \(\psi\) 只在真残差域评价；对所有残差点对直接换成 \(\psi(s/\lambda)\) 的标量代换需要非减，保留 \(\rho\) 的联合域则允许不连续和振荡。上半连续足以保证直接位移模的最大值，任意模用原可行域的上确界及超水平端点，严格逆非必要。全部标量递推趋零等价于 \(A(0)=0,A(t)<t\) 及每个正 \(l<R\) 有右邻域使 \(A(u)\le l\)；连续性和非减性均非必要，非减收敛主曲线另需 \(\sup_{u\le t}A(u)<t\)。实际零输入吸收、评价域、正位移下界和有限前缀留域仍独立核验。C419 用任意原 \(\psi\) 的 \(b_\psi(t)=\inf_\rho\max\{\lambda\rho,t-\psi(\rho)\}\) 给一般充分长度版本，不要求势凹或零点可微。C401 的耗散门非普遍必要，\(\delta=0\) 即使积分有限仍可失败；给定模的积分非固定图必要，但 C420 证明连续非减模的零缺陷统一类中它充要。各版本分别登记 C417–C420，不改旧 C400/C401/C414 身份。
  - **证据** [函数评价域与零尺度](../canonical/dd2_function_hypotheses.md#fh-domains)、[原真残差域及完整前像分离](../canonical/dd2_function_hypotheses.md#fh-raw-residual)、[最值和广义逆端点](../canonical/dd2_function_hypotheses.md#fh-sup-inverse)、[标量充要判据及完整图反例](../canonical/dd2_function_hypotheses.md#fh-distance)、[任意模的长度充分证明](../canonical/dd2_function_hypotheses.md#fh-general-length)、[临界与非必要性反例](../canonical/dd2_function_hypotheses.md#fh-length-boundaries)、[零缺陷统一类积分充要证明](../canonical/dd2_function_hypotheses.md#fh-zero-defect-sharp)、[精确 Claim 身份](../../CLAIMS.md#c417)。
  - **复核** 分工独立重建后交叉攻击实际正文：核 \(a=0\Rightarrow\rho=0\)、\(s=0\)、精确零集/子零集及不闭纤维；核上确界不达到不能闭合出可行边；用 \(\Phi=3t^2/16\)、单点突升的 \(\psi\) 证明单边可达 \(1/2\) 而完整整窗最优 \(1/4\)。标量右侧条件的反向递归选点、正距离极限闭图链，以及固定图精确包络不合该条件却全轨道有限长的例子均已逐式重构。长度复核含 \(\eta=s^{2/3}\)、\(2D=\chi^2\) 的完整连续单值无限长例；C420 另逐一核平台、有界模、全部前像、真残差最小端、图闭、全域唯一近端及 \(b/2\le\int_a^t u/b(u)\,du\le b\)。没有把安全上界、统一标量必要性或固定模统一类必要性升级为任意固定算子结论。
- [x] `S01.THEOREM` 交出 Exact Theorem Statement，写清对象、量词、定义域、工作区域、零点集、投影选择、参数依赖与结论，并记录假设变化对应的版本。
  - **裁决** Delivered
  - **结论** 正式陈述已并入核心正文 §0：公共对象固定完整 \(F\)、\(S\subseteq\operatorname{zer}F\)、\(\lambda>0\)、\(U_R\) 及允许子关系，量词为每个受检输入的每个允许输出存在一个最近输入锚，误差界在实际输出和完整真残差上评价。G/R/L 分别陈述直接位移几何、原真残差联合域、线性反向预算；D/L-tail/F/F-raw 分别陈述距离、比较级数、原积分势及非规则模长度。Z 单列零缺陷统一类的积分充要性。每个版本列清函数域、零尺度、覆盖与初值预算、结论及证明位置，版本表保留原 Claim 身份；Hilbert 传递沿用 S01.08 并显列最近锚前件。没有将单边尖锐性、完整窗尖锐性和实际轨道必要性合并。
  - **证据** [Exact Theorem Statements](../topics/dd2/core.md#dd2-exact-statements)、[公共对象与量词](../topics/dd2/core.md#dd2-exact-contract)、[一步三版本](../topics/dd2/core.md#dd2-exact-one-step)、[轨道与长度各版本](../topics/dd2/core.md#dd2-exact-dynamics)、[版本表及 Hilbert 传递](../topics/dd2/core.md#dd2-exact-versions)、[C417–C420 完整证明](../canonical/dd2_function_hypotheses.md)、[已同步的 §1 审计](FINAL_PROTOCOL_S1_S3_2026-11-21.md)。
  - **复核** 三路先独立重构再读实际陈述，修正原模与抽象位移模的精确性范围、线性模全残差域、自由输出位置窗和二维锐性维度；一维 \(D=0,L=1\) 的最优值为 \(t/2\)，故不能套二维 \(t/\sqrt2\) 的反向必要性。检查 \(U_t\) 仅在根区间上评价、空根/空联合域不提供覆盖、\(a=0\Rightarrow\rho=0\) 与精确零集加闭纤维的反向条件分别成立。轨道证明先估当前边，再以严格有限前缀预算留域及调用覆盖；极限也严格位于 \(U\)。\(\delta\in(0,1]\)、\(b(0)=0\) 的公式延拓、\(H_Q(t),P(t)\) 的域和固定 \(\lambda\) 均已显写。原先 §1.9/§1.10 审计摘要与表内过时状态同步到已验收版本。

## §2 一般函数补偿关系是否真正得到完整刻画？

- [x] `S02.01` 对一般 `\Phi,\psi`，是否存在显式、可计算的一步下降上包络？
  - **裁决** Proved
  - **结论** 存在不单调化原 \(\psi\) 的显式一维上确界。对 \(t>0,\Phi(t)\le t^2/4\)，令 \(B=(t+\sqrt{t^2-4\Phi})/2,h=|B-t|,\alpha=(t-B)_+,E=B^2+h^2\)，在 \(\mathcal R_t=\{\rho\in D_\psi\cap[0,B/\lambda]:\psi(\rho)\ge\alpha\}\) 上取 \(M_R=\sup\min\{\psi(\rho),\sqrt{E-\max(h,\lambda\rho)^2}\}\)。对自由单边、\(S\subseteq\operatorname{zer}F\)、\(0\in D_\psi\) 类准确；空域就是无边。严格下降另需 \(M_R\le\varphi<t\)。任意函数仅靠有限点值查询没有统一精度保证，连续性本身也不足；若原模有有效连续模与认证求值，可用明确误差的有限网格逼近，允许非单调。非减模另有无需连续性的右端网格证书。有效常数、合法评价域、非空证明及精确等号的额外证据分别保留。
  - **证据** [原残差一维消元及取等证明](../canonical/dd2_function_hypotheses.md#fh-envelope-explicit)、[两种有限精度证书和查询反例](../canonical/dd2_function_hypotheses.md#fh-envelope-computation)、[C421 精确身份](../../CLAIMS.md#c421)、[已修正的旧审计入口](FINAL_PROTOCOL_S1_S3_2026-11-21.md)。
  - **复核** 独立重建 \(U_t\) 在 \(h\) 取峰 \(B\) 的两种符号分支，逐残差用 \(q=\max\{h,\lambda\rho,t-\psi(\rho)\}\) 验证几何可行性与目标值不变；零输出的真残差限制由独立零边处理，未把零候选当成同残差见证。核重根 \(\Phi=t^2/4\)、三角截断、空超水平域及不达到情形。计算证书由 \(|\sqrt u-\sqrt v|\le\sqrt{|u-v|}\) 推出 \(\sqrt{2B\lambda\delta}\)，与原模连续误差或右端非减比较合并；非空时无约束样点不抬高最优值。窄峰反例逐项核完整闭图、精确零集、全域覆盖及真残差，另核已知 Lipschitz 模仍不能仅靠有限查询统一判断精确等号。一般正 \(\Phi\) 的完整整窗最优不由此升级。
- [x] `S02.02` 该上包络究竟是最优的，还是只是一条方便的充分上界？
  - **裁决** Proved
  - **结论** G 在维数至少二的自由两锚几何类中、R/C421 在同维自由闭目标原真残差单边类中，都是逐尺度最小共同上界；不达到仍是锐上确界。整个窗 \(\Phi\le0\)、允许 \(S\subseteq\operatorname{zer}F\) 且无额外输出位置限制时，R 也对完整覆盖闭图类精确。一般正 \(\Phi\) 的完整窗只获得安全界，已有同数据 \(1/2\) 对 \(1/4\) 的严格差距；固定图、目标和一维也可更小。C422 证明原域非空时前缀几何与原残差的最优上确界相同，不能把端点可行性损失误写成数值必然变松。真正把完整输出前件换为前缀误差界则可严格放宽。正部替换和遗漏三角截断一般不锐；原两项全域上确界可用残差坐标认证安全，未经核验的物理位移 G 代换却可低估实际值。
  - **证据** [最优性定义、C422 等值证明及范围表](../canonical/dd2_function_hypotheses.md#fh-envelope-optimality)、[G 每点两锚实现](../canonical/dd2_general_phi_exact.md)、[完整覆盖实现](../canonical/dd2_function_hypotheses.md#fh-raw-residual)、[正下界完整窗严格分离](../canonical/dd2_function_hypotheses.md#fh-positive-fibers)、[C422 精确身份](../../CLAIMS.md#c422)。
  - **复核** 独立从 \(b=\max\{a,|t-s|\}\) 重建全部三角点、第二锚距离及真残差前像；非正下界用垂直锚差的辅助方向保全部边合格，零残差的额外恒等边只在子零集类调用。正下界反证核近极小真实图值所生输入仍在窗内，未假设残差达到。前缀等值逐点使用 \(g_t(\rho)\ge a\) 并取前缀上确界，另给原 \(3/4\) 不达到而前缀达到的非空例。固定 \(F=I\) 与一维为 \(t/2\)，二维自由为 \(t/\sqrt2\)；固定单点目标的另一例为 \(1/3\)，自由两锚为 \(1/2\)。完整窗改用前缀的 \(1/4\to1/2\)、错误物理 G 返回零却有真实 \(1/2\) 均由完整闭图核验。见证按尺度及近优精度量化，未宣称同一轨道逐步取等。
- [x] `S02.03` 是否真正使用了全部四点几何限制？
  - **裁决** Proved
  - **结论** 是，准确 G/R 域在维数至少二的自由闭目标、固定正尺度类中使用了全部四点几何在 \((t,s,a)\) 上的限制。四个角色为 \(x,y,p,q\)，其中 \(p\in P_S(x),q\in P_S(y)\)，允许重合；令 \(b=\|y-p\|,c=\|x-q\|\)。输入最近性 \(c\ge t\) 配 \(c\le s+a\) 给三角下界，输出最近性 \(b\ge a\) 配 \(b\le t+s\) 给三角上界；同锚能量与 \(b\ge a\)、\(b\ge|t-s|\) 分别给平方能量和步长根。反向平面坐标同时补全两锚间距离与全部欧氏相容性。只保留平方能量并未使用全部信息，固定目标、锚间距离或凸性也不属于该自由几何合同。
  - **证据** [四点对应、G1–G6 坐标证明与退化核验](../canonical/dd2_general_phi_exact.md#dd2-four-point-geometry)、[原真残差在同一几何域上的额外条件](../canonical/dd2_function_hypotheses.md#fh-raw-residual)、[C414 身份保持](../../CLAIMS.md#c414)。
  - **复核** 独立重建全部四个三角与两处最近性，再以 \(b=\max\{a,|t-s|\}\)、\(z=(t^2+s^2-b^2)/(2s)\) 检查 \(|z|\le t\)、两项距离及内积符号；第二锚 \(q=(s+a)e_1\) 使 \(\|x-q\|\ge t\) 且 \(d(y,S)=a\)，并非只凭三角列表假设六边可实现。核 \(s=0,a=0,b=0\)、共线、锚重合和重根；零尺度另由 \(p=x\) 处理。用合法 \((t,s,a,b)=(1,2,1/2,1)\) 排除暗加 \(b=a\) 或 \(s\le t+a\)。四组精确伪数据逐一满足其余限制但违反被删除项，证明根、三角上下端及能量各有实际约束作用。Hilbert 正向不暗加输出投影存在，完整真残差和整窗前像量词单列。
- [x] `S02.04` 是否存在没有被当前平方能量推导捕获的额外几何信息？
  - **裁决** Proved
  - **结论** 有，但须按层次回答。裸平方能量遗漏步长根与距离三角；C414 的完整自由四点标量域则无遗漏。C426 证明在维数至少二时，每组该域数据都可由紧凸线段、甚至同一固定射线实现；指定凸四点仍有法向限制，却不降低自由单边最优值。C427 证明自由仿射类的准确附加条件为 \(\lvert t-a\rvert\le s\) 及 \(s^2+a^2+(s^2-(t+a)^2)_+\le t^2-2\Phi(t)\)，输出到输入锚的最小平方距离比自由类多 \(2t(s-t-a)_+\)。在 \(\lambda=1,\Phi=-2t^2,\psi=r/4\) 下，自由闭／凸／固定射线、自由仿射和指定单点的锐值依次为 \(t/2,(1+\sqrt{193})t/32,t/3\)。原真残差通过完整纤维核验；在 \(U=H\)、无附加输出位置限制及 \(0\in D_\psi\) 的非正整窗，逐边可实现完整覆盖闭图；精确零集和闭纤维另需 \(\rho=0\Rightarrow a=0\)。固定图、正下界整窗及动态达到性不由单边实现自动取得。
  - **证据** [裸能量与完整几何的严格差距](../topics/dd2/target_geometry.md#dd2-energy-versus-geometry)、[凸线段与指定四点条件](../topics/dd2/target_geometry.md#dd2-convex-scalar-realization)、[固定射线和完整纤维](../topics/dd2/target_geometry.md#dd2-fixed-ray-realization)、[仿射域及全域线性锐例](../topics/dd2/target_geometry.md#dd2-affine-exact-geometry)、[动态边界](../topics/dd2/target_geometry.md#dd2-target-dynamic-boundary)、[C426](../../CLAIMS.md#c426)、[C427](../../CLAIMS.md#c427)。
  - **复核** 独立从两处凸投影重建线段、固定射线坐标及全部边界；用法向射线添加前像后逐一核完整 \(F(y)\)、零残差、精确零集和窗内每条边。仿射法切分解给 \(b^2=a^2+d^2,s^2=\|u-v\|^2+d^2\)，单点和直线分别达到两支；二维固定直线的严格域差另有精确反例。对 \(r_*=(1+\sqrt{193})/32\) 核 \(16r_*^2=3+r_*\)、\(J(u,v)=(-r_*u,v+d_*u)\) 的逆和真残差，锚内积逐点等于 \(-2t^2\)。动态复核明确 \(t_0>0\)：自由 \(1/2\) 取等强制 \(s=2t,b=t>a\)，总长 \(4t_0\) 与 C413 的闭凸收敛锚障碍冲突。正式 Claim 与实际正文经分工独立复读，未把指定四点限制、逐边存在算子或自由仿射维数误写为共同轨道或任意固定目标结论。
- [x] `S02.05` 如果允许 `\Phi` 变号、不连续、非单调或局部振荡，结论如何变化？
  - **裁决** Proved
  - **结论** 有限 \(\Phi\) 的逐尺度 G/R 域不需连续、可测、非减或可逆；变号时保留 \(E=t^2-2\Phi(t)\) 及正下根，正部替换一般只给较松充分界。\(\Phi(t)>t^2/4\) 表示无边；只有认证域内实际存在该尺度的输入时才与覆盖矛盾。跨尺度最优值可以不连续、非单调，必须分别核共同收缩余量、C418 的正距离右侧门及实际长度证书。C428 在线性标尺 \(\lambda=1,\psi(r)=r,\Phi(0)=0,\Phi(t)\le t^2/4\) 下证明完整覆盖闭图类的逐尺度精确值为 \(\sqrt{t^2/2-\Phi(t)}\)，共同 \(\kappa<1\) 恰需 \(\inf_{0<t\le R}\Phi(t)/t^2>-1/2\)。密集变号不连续例仍统一有限长；逐点严格下降的闭图例则可使距离趋于正极限，连续下界也可伴无限长度。闭图不能将原证书自动上半连续化。一般原 \(\psi\) 的正下界完整前像障碍、零尺度吸收和局部留域各自保留。
  - **证据** [符号、根域与同尺度偏序](../canonical/dd2_function_hypotheses.md#fh-irregular-phi)、[C428 精确公式和完整图取等](../canonical/dd2_function_hypotheses.md#fh-signed-linear-calibration)、[密集变号及错误闭包的完整反例](../canonical/dd2_function_hypotheses.md#fh-oscillatory-phi-example)、[右侧门、连续下界与长度边界](../canonical/dd2_function_hypotheses.md#fh-irregular-phi-dynamics)、[零尺度反例](../canonical/dd2_function_hypotheses.md#fh-zero)、[C428 身份](../../CLAIMS.md#c428)。
  - **复核** 三路独立核符号根、真残差与动态量词。对固定 \(t\) 的坐标 \(x=te_1,y=(t/2)e_1+\sqrt{m^2-t^2/4}e_2\) 验得 \(a=s=m\)、锚积恰 \(\Phi(t)\)；在 \(J=I/2\) 加这条边后，每个完整输出的全部前像都给 \(r_F(z)=\|z\|\)，未遗漏基线前像或退化重合。密集例的两值为 \(\sqrt{3/8}t,\sqrt{5/8}t\)，根给统一 \(s\le(1+\sqrt{3/2})t/2\)，故长度用几何级数而非不成立的 C401 严格余量。C418 的实际 \(t_k\downarrow1\) 和 C400 调和旋转分别复核，未将标量必要性授予固定图。零点 \(-s^2\ge\Phi(0)\)、正重根还须原残差可行、上半连续闭包会排除真实孤立边均独立检查。
- [x] `S02.06` 如果 `\psi` 不能严格求逆，能否使用广义反函数而保持定理成立？
  - **裁决** Proved
  - **结论** 可以，但须保持用途与端点。精确自由单边反演用 \(E_>(c)=\{\rho\in D_\psi:\psi(\rho)>c\}\)、\(E_\ge(c)=\{\rho\in D_\psi:\psi(\rho)\ge c\}\) 的首端 \(q=\inf E\) 及标记 \(q\in E\)，空层取 \(+\infty\)；前缀 \([0,v]\) 命中恰当且仅当 \(v>q\) 或 \(v=q\in E\)。代回 C417 的两支坏边条件即保充要性，无需原模单调或可逆。在整个非负半轴连续非减且零处为零的 \(\eta\) 有平台也不妨碍 \(I+\eta\) 的普通逆；一般已核直接模的广义逆由固定超水平集嵌套自动非减可测。原非单调 \(\psi\) 的长度下界则用 C429：\(b_\psi(t)=\inf_{\rho\in D_\psi}\max\{\lambda\rho,t-\psi(\rho)\}=\inf\{s\ge0:s+\sup_{\rho\in D_\psi,\lambda\rho\le s}\psi(\rho)\ge t\}\)，保留固定 \(D_\psi\ni0\)，允许前缀不达或无穷。它非减且 \(1\)-Lipschitz；继续保留正性、严格耗散、积分、零吸收和覆盖留域，才保长度结论。广义逆数值不恢复非单调函数在指定点的值，也不自动给正下界完整窗最优。
  - **证据** [严格／非严格层集与端点的准确合同](../canonical/dd2_function_hypotheses.md#fh-generalized-inverse-contract)、[原残差位移下确界的等值与正则性](../canonical/dd2_function_hypotheses.md#fh-generalized-step-inverse)、[直接位移逆的独立前件及错误代换反例](../canonical/dd2_function_hypotheses.md#fh-direct-step-inverse)、[C429 精确身份](../../CLAIMS.md#c429)、[C419 长度合同](../canonical/dd2_function_hypotheses.md#fh-general-length)。
  - **复核** 独立重建前缀命中证明，核空层、零首端、未达首端、平台、跳跃、局部域和非单调层集。\(\psi_{\rm c}=\mathbf1_{[2,\infty)},\psi_{\rm o}=\mathbf1_{(2,\infty)}\) 的同首端 2 分别给完整图锐值 1 与 0，全部前像与零集已核；平台例单独否定将 \(>c\) 改为 \(\ge c\)。C429 两向证明分别用候选步长 \(\max\{\lambda\rho,t-\psi(\rho)\}\) 和前缀 \(\epsilon\)-近优残差；非减及 Lipschitz 比较由同一指标集传递。未达例明确两集合只在首端不同，不能据前缀截窗非空判原域非空。零点跳跃可使位移下界为零，原非单调模的错误物理逆可超过真实步长；这些边界均阻止无条件套长度势。复核按默认子零集、精确零集与闭纤维分别保留残差限制。
- [x] `S02.07` 是否能构造显式双向补偿关系：给定 `\Phi` 求允许的 `\psi`，给定 `\psi` 求允许的 `\Phi`？
  - **裁决** Proved
  - **结论** 可以。C430 固定 \(t,\lambda>0,c=A(t)\ge0\)，允许任意有限有符号 \(\Phi(t)\) 和任意非负原 \(\psi:D_\psi\to[0,\infty),0\in D_\psi\)。给定 \(\Phi\)，先核实根及原可行行；\(c<\alpha=(t-B)_+\) 无非空成功，\(c\ge B\) 自动达标，其余恰需 \(\psi\le c\) 于 \(D_\psi\cap[0,B/\lambda]\cap[0,\sqrt{E-c^2}/\lambda)\)。同一 \(\psi\) 的整窗允许帽是逐尺度帽的点态交集，原域非空逐点另核。给定 \(\psi\)，其原位移下确界给准确非空上端；严格坏层 \(\{\psi>c\}\) 的首端 \(q=\lambda\inf\{\psi>c\}\) 及首端归属给三个显式下界条件，取并后与非空区间相交即为允许的 \(\Phi(t)\)。一般正下界完整窗仅直接继承充分性；非正整窗、\(U=H\)、无附加输出位置限制的自由子零集类有全部正尺度的完整闭图统一必要性。零尺度吸收另核。精确零集且闭纤维另保 \(\rho=0\Rightarrow a=0\)。
  - **证据** [对象与非空原域](../topics/dd2/reverse_compensation.md#dd2-compensation-contract)、[给定锚界求原模帽](../topics/dd2/reverse_compensation.md#dd2-compensation-psi-cap)、[给定原模求有符号区间](../topics/dd2/reverse_compensation.md#dd2-compensation-phi-budget)、[线性与端点见证](../topics/dd2/reverse_compensation.md#dd2-compensation-calibration)、[完整窗范围及严格分离](../topics/dd2/reverse_compensation.md#dd2-compensation-scope)、[C430 精确身份](../../CLAIMS.md#c430)。
  - **复核** 三路分别从准确原残差行、最小几何代价及坏层首端重构反演，并核实际正文与注册表。非空门通过 \(f_t(\rho)=\max(\lambda\rho,t-\psi(\rho))\) 和根上支严格递减性得到，不能以前缀上确界虚补原候选；坏边恰需 \(B>c,E>c^2+q^2\) 及 \(q<B\) 或 \(q=B\) 且首端属于坏层，取反给三门。核 \(c=0\)、重根、空坏层、未达首端、两门相等及无非空成功。\(L=1,c=3t/4\) 得完整区间 \([-t^2/16,t^2/4]\)，限制非负缺陷才是 \(D\le t^2/16\)。两阶跃模的开闭预算及平方能量边界的闭覆盖例单独复算；正下界连续目标的分离用完整近极小前像证明，没有把标量必要性转授给固定图或长度。
- [x] `S02.08` 哪些条件是充分的？哪些是必要的？哪些是充要的？
  - **裁决** Proved
  - **结论** 必须固定对象类与结论量词。正尺度有边要求 \(\Phi\le t^2/4\)，但根存在不保证原误差界兼容。C414/C417 的完整标量域对实际边必要、对自由类存在实现充要；非空自由类的指定非严格目标 \(\forall a\le A(t)\) 恰等价准确 \(M_R\le A\)，所以 C430 两向门充要。非正整窗在 \(U=H\)、无额外输出位置限制、自由子零集完整闭覆盖类中保全部正尺度必要性；一般正下界完整窗、固定图、指定受限目标和一维仅直接继承充分性，严格反例已核。精确零集且闭纤维先以有效 \(\psi(0)=0\) 过滤零残差行。每边严格 \(a<c\) 允许 \(M=c\) 不达到；共同 \(\kappa<1\) 则恰需 \(\sup M(t)/t<1\)。原模非减只在对全部标量点对直接代换残差时必要，R 版无需它。C418 的充要性属于全部标量路径，C419 长度门充分但非必要，C420 在固定连续非减模、零缺陷、\(U=H\)、有窗内覆盖且含二维的统一算子类中证明积分充要。新反例 C431 证明逐尺度非空且统一达标仍不保证完整整窗存在，同一组数据却有固定闭图的允许选择实现。
  - **证据** [对象类、精确上确界及条件表](../topics/dd2/reverse_compensation.md#dd2-compensation-necessity)、[C430 两向充要证明](../topics/dd2/reverse_compensation.md#dd2-compensation-phi-budget)、[目标类严格差距](../topics/dd2/target_geometry.md#dd2-affine-sharp-example)、[固定图标量必要性失败](../canonical/dd2_function_hypotheses.md#fh-positive-limit)、[长度门的范围](../canonical/dd2_function_hypotheses.md#fh-length-boundaries)、[C420 统一类积分充要](../canonical/dd2_function_hypotheses.md#fh-zero-defect-sharp)、[C431 完整窗兼容反例与允许图正面](../topics/dd2/reverse_compensation.md#dd2-compensation-compatibility-obstruction)、[C431 身份](../../CLAIMS.md#c431)。
  - **复核** 三路独立从类的实际输出值集核必要性，逐一复读构造及全部纤维。RC17 以 \(\psi(0)=0,\psi(r)=\sqrt{(1-r^2)_+}\ (r>0)\) 给精确零集闭覆盖类的未达 \(M(1)=1\)，但任一 \(a=1\) 都会强制 \(s=\rho=0\) 而矛盾。C431 高段重根给 \(a=s=t/2\)，低段正输出给 \(a^2\le t^2-1/64\le3t^2/4\)；单位输入的近极小完整图值产生 \(1/3<\|w\|<2/3\) 的前像，被迫同时有位移小于及大于 \(1/6\)。环域两组前像的固定闭图则使允许选择全部合格，明确只把闭性授予完整 \(J,F\)。核零尺度仅在实际受检输入使用、原残差无须达到、空域非覆盖、一般必要性不能从较大对象类或较松证书移植。有限长度反例保持工作窗和覆盖前件，未提前授予后续条目验收状态。
- [x] `S02.09` 哪些边界是逐尺度尖锐的？哪些只有统一充分性？
  - **裁决** Proved
  - **结论** C414/C421 的自由几何／原残差上确界及 C430 的两向补偿在所声明的非空自由类逐尺度尖锐；不规则模不保证最值达到。非空原残差自由域的物理上根 \(s=B\) 可达到，正下根还须额外误差界行。C400 的固定线性两支预算可取等并在坏侧有完整闭覆盖见证；C428 在 \(\lambda=1,\psi(r)=r,\Phi(0)=0,\Phi(t)\le t^2/4\) 下保一般有符号整窗逐尺度取等。C426 非正整窗的凸／固定射线实现、C427 仿射及固定单点锐值均有各自完整证据；任意正下界完整窗和未另证的受限对象通常只继承充分性。预算边界精确不等于存在 \(a=A(t)\) 的端点边。C419 的一般耗散、积分和开窗预算是充分机制，非一般锐门；C420 的固定连续非减模、零缺陷、\(U=H\)、覆盖且含二维的统一类另有积分充要边界。C400 和 C411 已核子构造保留动态取等，但新 C434 严格区分每尺度另选算子、同图各尺度取等及实际轨道连续取等；不改变 C411 总账的候选状态。
  - **证据** [尖锐性定义、范围表及线性证据](../topics/dd2/reverse_compensation.md#dd2-compensation-sharpness)、[预算锐而输出无取等](../topics/dd2/reverse_compensation.md#dd2-sharp-budget-without-equality)、[C434 取等量词分离](../topics/dd2/reverse_compensation.md#dd2-sharpness-quantifier-separation)、[球域留域反例](../topics/dd2/reverse_compensation.md#dd2-local-budget-not-necessary)、[固定曲线完整旋转](../topics/dd2/core.md#dd2-trajectory)、[目标结构锐值及动态障碍](../topics/dd2/target_geometry.md#dd2-affine-sharp-example)、[C413 闭凸收敛锚障碍](../topics/dd2/lowL_dynamic_sharpness.md#dd2-low-l-convex)、[C420 统一长度边界](../canonical/dd2_function_hypotheses.md#fh-zero-defect-sharp)、[C434 身份](../../CLAIMS.md#c434)。
  - **复核** 独立重算线性两支预算差 \(((1+L)r-L)((1-L)r-L)/(2L^2)\)、全部最近锚及唯一输出前像。原模 \(\mathbf1_{(2,\infty)}\) 在 \(t=\lambda=1,c=1/2,\Phi=-2\) 给 \(M=0\)，每个 \(\Phi<-2\) 由 RC23 完整图给 \(a=1\)，所以不能虚构临界输出等号。C434 密集例取无理尺度近优边趋向正有理尺度，有限维、固定单点和完整图闭性迫使违反小上界的极限；固定射线例核 \(t,a,s,\rho\)、精确零集及全部后继，虽同图全尺度取等却至多两条非驻定边，而且任意该射线的锐边都从端点投影转入相对内部，不能连续。RC24 以 \(a\le t/\sqrt2,s\le t\) 归纳整个类自动留球，初值预算 \(3>1/4\) 的失败并不影响实际成功。各反例与非空类、零尺度、原残差和覆盖条件均逐项核对；没有将空完整类、单边上确界或结构验证脚本当成动态尖锐性证明。
- [x] `S02.10` 是否存在比目前 DD2 更强、更简洁的共同关系式？
  - **裁决** Proved
  - **结论** C435 在二维及以上自由单边类给原真残差的精确共同式 \(2\Phi(t)+Q_t(a,\lambda\rho)\le t^2\)，\(Q=\max\{a^2+(t-a)^2,a^2+(\lambda\rho)^2,(\lambda\rho)^2+(\lambda\rho-t)_+^2\}\)，另保残差域、原误差界及零输出条件。它同时给最大可实现锚积、最小物理步长与全部可实现步长区间，等价恢复 C421/C430，严格改进原正部及缺少输出帽的候选；不能降低同一个已准确自由类的锐值。C436 在 \(U=H\)、所有窗内完整前像受检且包含零尺度时再给真残差的右闭包必要门；合取原误差界后，在非空完整类实例中把 \(t=1\) 的自由锐值 \(1/2\) 严格降为 \(1/4\)，由 \(F=3I\) 达到。该新门没有被升为一般完整整窗兼容或动态实现的充要刻画。
  - **证据** [C435 精确代价和实现](../topics/dd2/joint_relation.md#dd2-joint-exact-cost)、[逐行投影及全部位移](../topics/dd2/joint_relation.md#dd2-joint-projection)、[原候选严格比较与线性校准](../topics/dd2/joint_relation.md#dd2-joint-candidate-comparison)、[C436 完整前像证明](../topics/dd2/joint_relation.md#dd2-complete-fiber-filter)、[非空完整类的严格增益](../topics/dd2/joint_relation.md#dd2-complete-fiber-strict-gain)、[不闭纤维端点反例](../topics/dd2/joint_relation.md#dd2-complete-fiber-right-endpoint)、[C435–C436 身份](../../CLAIMS.md#c435)。
  - **复核** 三席先独立重构再逐式复读实际稿。核 \(s^2+\max\{a^2,(s-t)_+^2\}\) 在 \(s\ge|t-a|\) 严格递增、三项展开、锚上限的分段替换、全部位移区间和完整真实纤维补全；\(t=0,a=\rho=0\) 可在不同零点间移动，精确零集闭纤维另加反向零过滤。原候选比较始终使用残差坐标，不误加物理下根。完整门逐一审查窗外分支、窗内最近锚、从右近极小值、残差达到及零输出；JR14 的异常行违反 \(u\ge a/3\)，而完整 \(F=3I\) 达界。JR15 的真残差 \(1/4\) 未达且前像集合为 \((1/4,\infty)\)，全部窗内边、零集和覆盖均核准，图明确非闭。原误差界前件、非空性和自由／完整量词在正文与总账已对齐，没有用单纯代数改写代替实质加强。
- [x] `S02.F01` 公式在所声明的定义域上良定；
  - **裁决** Invalid
  - **结论** 原正部候选的字面 max 在一般局部残差域及任意有限非负原模下不普遍良定：可能评价域缺值，或有限上确界不达到。根号本身对全部 \(s\in[0,B_+]\) 均良定，不能将非锐、正部信息损失或算子前件不相容混称为根号错误。保留 \(t\ge0,\lambda>0\)、有限有定义的 \(\Phi(t)\)，将公式改为 \(\rho\in D_\psi\cap[0,B_+/\lambda]\) 上的 sup，在该前缀非空时必为有限非负实数，无需原模连续、单调、可逆、可测或局部有界。精确有符号 G/R 版本另先核实根、直接模评价域及准确可行集非空；C421/JR9 只在其精确非空域读作最优值。零尺度独立判定，空域不得伪装成零输出或覆盖。
  - **证据** [WD1–WD7 的参数、根号、评价域及空域合同](../canonical/dd2_function_hypotheses.md#fh-formula-well-defined)、[原残差联合域](../canonical/dd2_function_hypotheses.md#fh-raw-residual)、[C421 精确非空域及数值式](../canonical/dd2_function_hypotheses.md#fh-envelope-explicit)、[C435 逐行和零尺度](../topics/dd2/joint_relation.md#dd2-joint-projection)。
  - **复核** 三席独立后实际逐段核稿。由 \(B_+^2-tB_+=D_+\) 得 \(E_+-B_+^2=(B_+-t)^2\)，故根号全区间非负，能量帽保证有限 sup，即使 \(\psi\) 在有界前缀不有界。完整 \(F=I\) 在单位输入窗配 \(D_\psi=[0,1/2],\psi(r)=r\) 满足全部前件，却使字面原式评价缺值；全域阶跃原模给未达 \(\sqrt3/2\)，同数据完整 \(J\equiv0\) 确保算子类非空。正重根搭配连续非减 \(\psi(r)=\min(r/2,1/4)\) 时两种未滤公式给 \(1/4\)，实际域却空，明确区分数值存在与前件相容。另核整窗评价域的并集、\(\Phi\) 点点有限不保证共同有界、\(\Phi(0)\) 三种符号和不达到的零残差候选过滤；未提前授予后续达到、统一上界或最优性条目。
- [x] `S02.F02` 最大值是否确实达到；
  - **裁决** Proved
  - **结论** 一般不保证达到。C437 给正部数值式、直接位移 G、原真残差 R 各自上确界的准确命中条件。对已核非空的默认自由 R，\(m=M_R>0\) 达到恰需原非严格超水平层 \(\{\psi\ge m\}\) 命中 \([0,\min\{B,\sqrt{E-m^2}\}/\lambda]\)，首端相等时必须真属于该层；\(m=0\) 则已达到。其实际输出值集为 \([\alpha,m)\) 或 \([\alpha,m]\)。紧残差前缀与相对上半连续模是充分条件，非必要；精确零集加闭纤维须删正高度的零残差行，并重新求该类的值。连续原模也可能在此加强后只有不达上确界。固定图自身的最大值另需实际边集紧性；有限维紧输入层加相对闭边集充分，无界零集或一般 Hilbert 空间有完整闭图反例。数值达到、真残差达到、单边输出达到、同图全尺度达到和轨道取等分别保留量词。
  - **证据** [AT1–AT3 精确条件及输出区间](../canonical/dd2_function_hypotheses.md#fh-attainment-exact)、[紧性证明及三个边界](../canonical/dd2_function_hypotheses.md#fh-attainment-compactness)、[AT5 精确零集与闭纤维严格分层](../canonical/dd2_function_hypotheses.md#fh-attainment-closed-fiber)、[AT6–AT7 固定图紧性正反证](../canonical/dd2_function_hypotheses.md#fh-attainment-fixed-graph)、[C437 身份](../../CLAIMS.md#c437)、[F154 失败机制](../../FAILED_ROUTES.md#f154)。
  - **复核** 三席独立后复读实际稿，逐项重构几何帽和原层交集，核 \(m=\alpha\)、\(m=0\)、空弱层、首端归属和零尺度。紧性证明只对补回零输出删行的松弛集取极值，再按正最大或零最大回到真实域，没有误称原联合域紧。阶跃、开残差前缀、非上半连续但仍达到的例子均有完整真实纤维。AT5 同一 \(\Phi=-2\tau^2,\psi=(2-r)_+\) 下，正步长 1 的输出 2 可由额外零点或未达零残差实现；精确零集闭纤维使 \(\rho>0\)，只能由真残差 \(r\) 的闭图族逼近。AT6 逐式反演连续单值图并核其自身 \(t/2\) 未达，AT7 以统一范数分离核闭图、单前像和 \(1/\sqrt2\) 未达。全部原模、目标、覆盖和完整前像条件均已检查，未提前验收后续统一界或最优性条目。
- [x] `S02.F03` 该表达式是否给出所有合法近端步的统一上界；
  - **裁决** Proved
  - **结论** 是，对同一组前件实际认证的全部边成立。WD5 的真残差前缀 sup 总是安全；字面原 max 在其评价域完整且确有最大值时与之同值，故也安全。任意非单调原 \(\psi\) 不影响该正向结论，因为在实际 \(u=\lambda r_F(y)\le s\) 处取样，未将原残差替换为物理步长。保留符号与输出帽的 (UB3) 给更小或相同的统一界；把它命名为精确 \(M_R\) 时仍保 C421 的正尺度、含零域及非空自由类合同。输入覆盖、残差达到、图闭和输出留域均不用于一步证明，Hilbert 中只需实际最近输入锚存在。若要由本证明保证完整近端的全部选择，前件也须对这些完整输出逐边核准；只认证允许子关系时结论只覆盖该关系，完整真残差定义不变。
  - **证据** [UB1–UB3 的全部受检边证明](../canonical/dd2_function_hypotheses.md#fh-uniform-upper-bound)、[UB4 非单调残差与错误物理筛选](../canonical/dd2_function_hypotheses.md#fh-uniform-upper-bound)、[UB5 允许图与完整输出范围](../canonical/dd2_function_hypotheses.md#fh-uniform-upper-bound)、[原公式的良定前件](../canonical/dd2_function_hypotheses.md#fh-formula-well-defined)、[原残差与数值放宽的既有分层](../canonical/dd2_function_hypotheses.md#fh-envelope-optimality)。
  - **复核** 三席分别重构并逐段复读实际稿。同锚展开、\(a\le\|y-p\|\)、反三角给 \(s^2+a^2\le E\)、物理根；距离 1-Lipschitz 再给输出根 \(a^2-ta+\Phi\le0\)，故 \(a,u\le B\) 与 \(a^2+u^2\le E\)。比较 \(B\le B_+,E\le E_+\) 后直接在真实 \(\rho\) 取样，未使用单调性或最值达到。UB4 的完整纤维为 \(\{e_1/2,e_2/100\}\)，全部边合格且正确界 \(1/2\)，错误 G 才只剩零输出；UB5 的额外输出 2 真残差为 1、输出误差界成立但锚积 \(-2\) 失效，证明只认证好选择不能凭此推全输出。另核零尺度三分支、局部域、允许图不改变完整残差，以及不含零残差域的正向安全与 C421 精确身份的区别。没有将不锐或未达当成不安全。
- [x] `S02.F04` 它是否为相应几何模型的精确最优值；
  - **裁决** Refuted
  - **结论** 原正部两项式的一般精确性被否证；它只对 OP1 删除若干几何约束后的标量域精确。修订后的 G 与 R 在各自自由单边类中给最小共同上界，非正整窗另有完整闭覆盖实现。保留 C421 含零残差域及准确非空条件时，\(\Phi\le0\) 给 \(M_R=\min\{B_+,W_+\}\)，故原式精确恰需 \(W_+\le B_+\)。一般符号的 OP3 用所有严格低于 \(W_+\) 的水平命中原残差三帽精确判定等值，允许上确界未达。零尺度分开处理。正下界既有严格损失也有等值例；固定对象、仿射、一维及正下界完整窗必须保留自己的域，二维自由最优值不能自动转授。
  - **证据** [OP1–OP3 的模型与精确比较](../canonical/dd2_function_hypotheses.md#fh-formula-exact-optimum)、[G 同平面两锚实现](../canonical/dd2_general_phi_exact.md#dd2-four-point-geometry)、[R 完整真残差实现](../canonical/dd2_function_hypotheses.md#fh-raw-residual)、[C435 的精确投影及候选严格差距](../topics/dd2/joint_relation.md#dd2-joint-candidate-comparison)、[完整窗额外约束](../topics/dd2/joint_relation.md#dd2-complete-fiber-strict-gain)、[固定对象和目标范围](../canonical/dd2_function_hypotheses.md#fh-envelope-optimality)。
  - **复核** 三席先独立推导再逐式复读实际稿。逐行上界与反向取值证明 OP1 恰为放宽域；G 的输入最近性、输出最近性及退化同时实现，R 从投影底图加主边，在必要时补最短前像，零输出及额外零点另行核准。非正整窗全部边认证没有由闭图或覆盖替代。OP3 用严格超水平存在性处理未达值及 \(c<\alpha\)，没有误检最优端点。完整 \(F=I\) 给 \(2t/\sqrt5>t/2\)，完整 \(F=-I/2\) 给 \(4\sqrt{5/17}\,t>2t\)；正重根配截顶模在单位尺度两式同为 \(1/2\)，三例的全部纤维与窗内前件均核准。另核 \(t=0\) 的原域、零输出过滤及 \(\Phi(0)\le0\) 时的同一截帽式；Hilbert 自由锐性用二维嵌入，固定闭目标仍需实际输入锚。没有把最大值未达、不安全与不精确相互混同。
- [x] `S02.F05` 何时有 `\varphi(t)<t`；
  - **裁决** Proved
  - **结论** C438 在含零原残差域给准确严格门：原两项上确界 \(W_+(t)<t\) 恰需原模在 \(\lambda\rho\le\min\{B_+,\sqrt{2D_+}+\varepsilon\}\) 的前缀上确界随 \(\varepsilon\downarrow0\) 的极限严格小于 \(t\)。无需原模单调、连续或最大值达到。准确非空 R 在 \(\Phi>0\) 时由 \(B<t\) 自动严格，\(\Phi\le0\) 时与原式同判。每条边严格下降的较弱弱层判据另列，允许未达 \(M_R=t\)。指定 \(A=\varphi\) 仍须验 \(M_R\le A<t\)，不能用诱导曲线替换预先目标；跨尺度统一 \(\kappa\) 另需 \(\sup M_R(t)/t<1\)。线性原模严格恢复 \(D_+/t^2<T(L)\) 两段门，临界等号有真实输出 \(a=t\)。G 保自己的物理筛选，零尺度及空域独立处理。
  - **证据** [C438 的 SC1–SC4 充要证明与正则性化简](../canonical/dd2_function_hypotheses.md#fh-strict-decrease)、[SC5–SC7 逐边严格、同一连续图及右侧跳跃](../canonical/dd2_function_hypotheses.md#fh-strict-edge-versus-margin)、[指定目标、G 筛选、跨尺度余量与线性校准](../canonical/dd2_function_hypotheses.md#fh-strict-target-calibration)、[C438 精确身份](../../CLAIMS.md#c438)、[F155 失败机制](../../FAILED_ROUTES.md#f155)。
  - **复核** 三席独立重构后复读实际稿。核膨胀前缀含零、非闭原域、无穷原上确界、根截断与开能量端；反向只在 \(q+\varepsilon<B_+\) 时用能量根，未偷补评价点。SC5 同残差降至 \(a=t\) 由 C435 实现，默认子零集与精确零集闭纤维过滤未混同。SC6 的完整 \(F(u,z)=(0,z/(1+u^2))\) 全窗每边严格，但沿无界目标有固定图上确界 \(t\)；SC7 的真残差 \(r\downarrow1/2\) 逼出未达 1，临界闭前缀却恒零。正下界完整 \(F=I\) 证明正部可漏共同余量；连续原模 \(\sqrt r\) 又证明 \(\mathcal H_t/t=0\) 不给统一比例。线性 \(L=1/2\)、退化 \(\ell=0\)、准确非空门、零尺度三支均核准，未把本项提前升级为距离趋零或长度结论。
- [x] `S02.F06` 何时有 `\varphi^{\circ n}(t)\to0`；
  - **裁决** Proved
  - **结论** 先核同一函数的自映射和评价合同。C439-A 在 \(A(0)=0,A(t)<t\) 下给纯复合趋零的充要条件：每个正门槛的某右邻域内，每个初值都能在依该点而定的有限步内降到门槛；等价有限逆像层穷尽或整数退出秩。一般自映射另有前向不变小集及最终进入的完整判据。全部 \(t_{n+1}\le A(t_n)\) 路径仍由 C418 的一步右侧门充要刻画；非减时纯复合与该门等价，可合法归纳比较。一般非单调时不能这样替换。C439-B 给两个同函数、同完整图单步标量数据、同处处达到最优包络的闭图；纯复合一致几何趋零，但一个图全部轨道趋零，另一个有距离趋 1 的真实链。合法无限路径、覆盖和物理留域分别核验；不从本项推点收敛或长度。
  - **证据** [复合的函数域及一般自映射合同](../topics/dd2/scalar_iteration.md#dd2-scalar-iteration-contract)、[有限步越过、逆像层和秩的充要证明](../topics/dd2/scalar_iteration.md#dd2-composition-exit)、[非减比较与右极限等号](../topics/dd2/scalar_iteration.md#dd2-monotone-composition)、[两个完整图的全部坐标与真纤维](../topics/dd2/scalar_iteration.md#dd2-same-envelope-different-trajectories)、[危险前缀及留域合同](../topics/dd2/scalar_iteration.md#dd2-composition-applications)、[C439 身份](../../CLAIMS.md#c439)、[F156 失败机制](../../FAILED_ROUTES.md#f156)。
  - **复核** 三席先独立推导再逐段复读实际稿。核退出步数的量词、阈值吸收、有限链反例及非减归纳，两个同右极限例区分等号实际命中；\(W_+\) 前缀非空与准确 R 原域非空分别保留。两图以全域双射底图保证每个输出有前像，所有完整入边满足 \(s=a\)，故真 \(\rho=a\) 且包含窗外前像。角式 \(\cos\gamma_k=1/2+1/((k+4)(k+6))\)、预算裕量 \(b_k^2-a_k^2>1/((k+4)(k+5))>h_k^2/2\)、反射保锚与四点距离、沿零集逃逸保闭性均独立核准。好图影子半径只可能匹配下一标记却高度不同，坏图链才可持续；单输入四元组、固定图最大值、原字面 max 与自由 \(M_R\) 逐一核等。原始 A 未被换成其非减化，位置窗反例、零尺度及全部允许选择范围已检查。
- [x] `S02.F07` 何时可以构造非减的下降模函数；
  - **裁决** Proved
  - **结论** C440 在有限闭窗自映射合同内给最小非减上界 \(Q_b(t)=\sup_{u\le t}b(u)\)。它零吸收且正尺度严格下降恰需 \(b(0)=0,Q_b(t)<t\)；在逐点 \(b<t\) 下，后者等价每个正点含右端的左上极限严格低于该点。存在非减且复合趋零的主曲线还需 C418 的一步右侧门，等价全部标量不等式路径对全窗初值和选择一致趋零。需要连续、右连续严格主曲线，或严格递增且复合趋零的主曲线时，准确条件是右连续上界 \(Q_b^+(0)=0,Q_b^+(t)<t\)，并给显式连续构造。非减化保持最坏一步比例，不能自动创造 DD1 统一收缩。预设目标仍是 \(A\)；需要 \(b\le\widehat b\le A\) 时另核 \(Q_b\le A\)，计算界和固定图必要性保持原范围。
  - **证据** [MM1–MM4 三层存在判据及全窗一致性](../topics/dd2/scalar_iteration.md#dd2-monotone-majorant)、[MM5–MM7 连续条件与构造](../topics/dd2/scalar_iteration.md#dd2-continuous-majorant)、[MM8–MM10 左右障碍及完整闭图实现](../topics/dd2/scalar_iteration.md#dd2-majorant-obstructions)、[指定目标与部分域合同](../topics/dd2/scalar_iteration.md#dd2-majorant-target-scope)、[C440 身份](../../CLAIMS.md#c440)、[F157 失败机制](../../FAILED_ROUTES.md#f157)。
  - **复核** 三席先独立重构再逐式复读实际稿，核前缀未达、闭窗右端、C418 右门的等号、任意长倒排有限链及全窗一致量词。连续构造用非负下半连续 \(\gamma\) 的紧最小值和 \(1/2\)-Lipschitz 估计；严格递增必要性无需偷加连续。MM10 指定主值 arccos，左端回全域底图，临界尺度沿零集逃逸，右端实含；全体完整入边 \(s=a\) 保真 \(\rho=a\)，包括窗外前像，原式与准确包络均逐尺度取等。零点另核，C439 右侧障碍的复合精确趋 1。固定图好轨道反证一般必要性外推，连续构造未被宣称保持任意预设 \(A\)，空域未被补零。
- [x] `S02.F08` 反向刻画是否成立；
  - **裁决** Proved
  - **结论** 原两项式自身有 C441 的精确数值反演：指定 \(c=A(t)\)，原模须在闭根前缀且满足 \((\lambda\rho)^2+c^2<E_+\) 的原残差点不超过 \(c\)。固定原模后，以严格危险层首端 \(q\) 及其归属 \(e\) 得能量／根两道预算；分界 \(q=t+c\) 保安全等号，根支端点由 \(e\) 决定。准确有符号自由 R 仍用 C430 的三门及非空上端；直接 G 保物理筛选。非正 \(\Phi\) 且 \(c<t\) 时，虽然原式未必是准确值，\(M_R=\min(B_+,W_+)\) 仍使两种目标反演等价；在已声明的非正完整闭覆盖统一类也有实际坏尺度见证。一般正下界、任意固定图或未过滤的精确零集类不具有原式必要性，均有完整反例。预设目标不被诱导界替换，零尺度、严格目标及完整窗存在另核。
  - **证据** [C441 的 RV1–RV6 数值逆、预算分段与目标恢复](../topics/dd2/reverse_compensation.md#dd2-original-envelope-inverse)、[准确原模帽](../topics/dd2/reverse_compensation.md#dd2-compensation-psi-cap)、[有符号三门及非空上端](../topics/dd2/reverse_compensation.md#dd2-compensation-phi-budget)、[完整统一类及正下界分离](../topics/dd2/reverse_compensation.md#dd2-compensation-scope)、[逐尺度非空与完整窗不相容](../topics/dd2/reverse_compensation.md#dd2-compensation-compatibility-obstruction)、[C441 精确身份](../../CLAIMS.md#c441)。
  - **复核** 三席独立推导后逐式复读实际 RV1–RV6，核原域含零、严格坏层为空、\(q=0,q=t,q=t+c\)、负能量预算及零尺度；根换元保 \(q\ge t\)，不凭广义逆值猜首端归属。能量等号用 \(a=3/5,s=\rho=4/5\) 的完整投影添边验证，根端用两个开闭阶跃原模验证。正重根 \(F=I\) 分离正部式与准确目标，零下界同图另分离固定图与统一类；\(\psi(0)=1\)、其余零的闭纤维精确零集例核过滤必要。RC13 非空完整类与 C431 不存在性未混同。严格目标使用该类自身 \(M_{\mathcal C}\) 加排除等号，未达上确界不伪造等号边；非正坏尺度经过实际全纤维实现，不把数值逆直接称为算子最优，也未推出共同轨道或长度。
- [x] `S02.F09` 相关临界界是否存在可实现的取等构型。
  - **裁决** Proved
  - **结论** 可实现性有准确条件，不能全称肯定。C435/C437 给任意正目标高度 \(c\) 的同一原残差证书：\(\alpha\le c\le B\)，且 \(\{\psi\ge c\}\) 命中 \([0,\min(B,\sqrt{E-c^2})/\lambda]\)；全部真实步长为 EQ2，两个最近锚和完整纤维可同时实现。先证 \(M_R\le c\) 再命中才是安全且取等。原字面 max 达到只判其放宽域；甚至 \(W_+=M_R\) 且原 max 已达，准确真实上确界仍可能未达，EQ3 给同数据正下界完整闭覆盖类的实际证明。C441 的被包含有限预算端点化成弱层命中 \([0,q/\lambda]\)，相同严格危险层和预算可分别有、没有目标等号。线性能量／步长两支有完整取等图；非空上端、零尺度、精确零集过滤、完整整窗和共同轨道各保原量词。
  - **证据** [EQ1–EQ4 同原残差取等、全部步长及完整反例](../topics/dd2/reverse_compensation.md#dd2-attainment-certificate)、[C437 的原达到条件](../canonical/dd2_function_hypotheses.md#fh-attainment-exact)、[C435 的同锚代价及步长区间](../topics/dd2/joint_relation.md#dd2-joint-projection)、[C400 两支同构形](../topics/dd2/core.md#dd2-geometry)、[预算尖锐但输出不取等](../topics/dd2/reverse_compensation.md#dd2-sharp-budget-without-equality)、[C434 两次量词分离](../topics/dd2/reverse_compensation.md#dd2-sharpness-quantifier-separation)、[C437 补证记录](../../CLAIMS.md#c437)、[F154 失败机制](../../FAILED_ROUTES.md#f154)。
  - **复核** 三席独立重构并逐式复读实际稿。核同一四点的两处最近性、残差点与实际步长的区别、闭弱层与反演严格层、根端和零端。EQ3 的 \(I/4\) 底图、闭球短支及两附边逐一核全部纤维，包含窗外前像；每个固定 \(F_r\) 的单位层最大值为 \(r<1/2\)，只有类上确界逼近 \(1/2\)，不虚构固定图未达。另核唯一最优残差 \(1/10\) 不能作物理步长、同 \(q=2,e=0,d_*=2\) 的改模取等构型、两个完整线性／射线见证。C426 非正整窗的附加前件显写，C434 保固定单点和固定射线范围；正下界完整兼容、任意模共同轨道仍未被升级为已解。复用既有 Claim 并补证据，无额外重复命题。

## §3 DD2 是否严格恢复 DD1 的全部分段机制？

- [x] `S03.01` DD2 的假设能否容纳 DD1 的完整假设？
  - **裁决** Proved
  - **结论** DD1 教师稿第七节的一般有符号 \(\Phi\)、每条允许边存在某个最近输入锚及完整真残差线性界，取 \(\psi(r)=\ell r\) 即原样进入 DD2 E0，正尺度兼容另行携入。R/G 保留原符号，L 可在正尺度选统一二次副证书及某个共同目标 \(A=\kappa t\)。但原正尺度上确界不控制零输入；C442 的完整闭图反例否定未经补充的含零比例界和全部留域路径有限长度。受检零输入驻定恰是将比例步长界延到零处的条件，\(\Phi(0)\ge0\) 为充分证书；原稿、修订合同与原协议二次校准分别保留。F 的耗散条件、L-tail 所需的工作窗覆盖和位置预算不能冒充 DD1 原前件。
  - **证据** [源文身份及 D1H1–D1H2](../topics/dd2/dd1_recovery.md#dd1-assumption-source)、[E0/R/G/L/L-tail 逐项映射](../topics/dd2/dd1_recovery.md#dd1-dd2-assumption-map)、[D1Z1–D1Z5 完整闭图、任意小二周期及最小零修订](../topics/dd2/dd1_recovery.md#dd1-zero-obstruction)、[局部化与反射版本](../topics/dd2/dd1_recovery.md#dd1-localization-scope)、[C442 精确身份](../../CLAIMS.md#c442)、[F158 失败机制](../../FAILED_ROUTES.md#f158)。
  - **复核** 三席先完成四项开工自检，分别独立重读原教师稿、重建版本映射及攻击零尺度，再复读实际 D1H1–D1Z5、C442、F158。核源提交与 blob、\(\forall\)边\(\exists\)锚、原完整输出纤维、允许子图和认证窗；核反例的全域覆盖、闭图、精确零集、每条完整边及任意小正初值周期。有符号根仍有效，受检零边的驻定充要性不外推未受检分支；只给正初值、\(A(0)=0\) 或 \(\psi(0)=0\) 不替代修订。旋转例仅排除 F 及以 \(b_\psi\) 为指定下界的 F-raw 门，不否定另证更强实际位移下界。未将全部路径已知留域升级为自动留域，未提前签收后续因子或算法恢复。
- [x] `S03.02` DD2 的结论是否恢复 DD1 的统一收缩及步长估计？
  - **裁决** Equivalent / Recovered
  - **结论** 在原正尺度前件下，固定 \(\sigma_R\le\theta<T(L)\)，DD2 恢复 \(\kappa_\theta=\min\{Lb_\theta,L\sqrt{(1+2\theta)/(1+L^2)}\}\in(0,1)\)，其中 \(b_\theta=(1+\sqrt{1+4\theta})/2\)。这正是源稿 (7.1)；DD2 的额外根项因 \(b_\theta\ge1>\kappa_\theta\) 在下降区不改变因子。实际边保原有符号 \(s\le B_\Phi(t)\)，正尺度再有 \(B_\Phi(t)\le b_\theta t\)，对应 (7.2)。受检零边补 C442 的驻定后，\(a\le\kappa_\theta t,s\le b_\theta t\) 延至零，合法路径尾长至多 \(b_\theta t_k/(1-\kappa_\theta)\)，并收敛到闭 \(S\) 中一点。原 \(\Phi(0)<0\) 时根函数仍可能正值，不能把实际驻定写成原根归零。全部选择自动续接和极限在 \(S\cap U\) 另核覆盖及严格位置预算；未修订含零原句仍由 C442 限制。
  - **证据** [D1R1–D1R4 同一统一因子与反向预算恢复](../topics/dd2/dd1_recovery.md#dd1-uniform-recovery)、[D1R5–D1R10 原符号根、比例步长、完整反例及尾长](../topics/dd2/dd1_recovery.md#dd1-step-and-tail)、[C400 原三项式和线性反演](../topics/dd2/core.md#dd2-reverse)、[C442 零合同](../topics/dd2/dd1_recovery.md#dd1-zero-obstruction)、[C400 补证记录](../../CLAIMS.md#c400)。
  - **复核** 三席分别独立重构因子、步长与轨道，再逐式复读实际 D1R1–D1R10 及原稿 (7.1)/(7.2)。核完整 \(\rho\le s/\lambda\)、同一最近锚、固定 \(\theta\) 与上确界不必达到；步长严格门先核 \(0<L<1\) 再平方，能量门和并集比较无遗漏。核 \(\theta=0,L=1/2\)、任意固定正 \(L\)、正 \(\Phi\) 的判别式及空尺度；显示因子门不被当成固定图必要条件。另给目标时先核 \(\kappa\ge r_0\)，原更强有符号数据可另证。完整 \(F=I\) 的跳跃 \(\Phi(0)\) 例区分原根和实际驻定，完整 \(J\equiv0\) 反驳输出比例 \(s\le Ca\)。几何级数按实际路径求和，开域留存用有限前缀归纳，未先假设无限续接；无须 \(F\) 闭图。没有提前签收后续临界锐性。
- [x] `S03.03` 两段临界边界分别由什么几何机制决定？
  - **裁决** Proved
  - **结论** 固定正尺度和 \(r_0\le r\le1\) 的目标高度 \(a=rt\)，写 \(q=r/L\)、同一输入锚距 \(h=\|y-p\|\)。完整线性误差导出 \(s\ge a/L\)，同锚最小能量在 \(s=qt,h=t\max\{r,q-1\}\) 达到。\(q\le1+r\) 时可共锚，\(h=a\)，平方能量给 \(\Sigma_E\)；\(q>1+r\) 时共锚三角不容那么长的步，一般须 \(h\ge s-t>a\) 并换输出锚，最小预算处 \(h=s-t\)，步长根给 \(\Sigma_B\)。固定目标的分界是 \(L=r/(1+r)\)；固定 \(0<L<1\) 改缺陷时，因子两项换序于 \(\sigma_*=L/(1-L)^2\)。在临界高度 \(a=t\)，比较 \(t/L\) 与 \(2t\) 才得到低 \(L<1/2\) 的 \((1-L)/L^2\) 和高 \(L>1/2\) 的 \(1/(2L^2)\)，端点两者同为 2。严格换锚可由紧凸线段实现，不要求非凸目标；小 \(L\) 不表示所有缺陷下都由步长项支配。
  - **证据** [D1G1–D1G7 同锚最小代价、构形及三条分界](../topics/dd2/dd1_recovery.md#dd1-two-branch-mechanisms)、[C400 反向预算与原两项因子](../topics/dd2/core.md#dd2-reverse)、[C426 紧凸线段实现](../topics/dd2/target_geometry.md#dd2-convex-scalar-realization)、[C400 机制补证](../../CLAIMS.md#c400)。
  - **复核** 三席先独立重建代价和三角障碍，再逐式复读实际 D1G1–D1G7。核 \(r\ge r_0>L/(1+L)\) 使另一三角端不活动，\(f_r\) 在允许半轴严格递增，预算等号仍排除 \(a>rt\)。能量支取等时须输入锚本身也是输出最近锚；严格步长支有 \(h>a\)，凸线段两端分别投影，不能直接凸化源稿放在输出外侧的旧第二锚。核预算差、步长候选平方前的 \(r\ge L\)、\(\sigma_*\) 的相减方向及其相对 \(T(L)\) 的三种位置；根门在不支配区仍可有效，原“高参数不可用”的解释已修正。取等属于含二维平面的自由闭目标类，未外推任意固定图；\(r<r_0\) 是统一保证失败而非高度不可实现。完整纤维、全部最近点和局部算子锐性未被提前验收。
- [x] `S03.04` 两类极值构型是否满足全部最近点约束？
  - **裁决** Proved
  - **结论** 在 \(t>0,L>0,r_0\le r\le1\) 的相应分支域内，两类坐标确实同时实现两处最近点及全部四组三角。教师稿 \(s=1\) 的低支六距为 \((t,a,s,h,c,d)=(L,L,1,1-L,1+L,1)\)，高支为 \((L,L,1,L,L,0)\)。一般能量支用同一真实三角与单点目标；步长支的外侧有限两点、内侧有限两点及内侧整段各有完整证书。外侧两点不能直接凸化，必须改变第二锚才能保留正输出距离。二维固定射线也逐边实现两支并核对其全部点；不据此外推任意指定目标或共同算子。\(L=1/2\) 的旧外侧锚可并列而不重合，内侧段则退化；正高度族、零输入与维数边界均另明。
  - **证据** [D1N1–D1N6 原坐标、一般三角、六距和整个目标的投影](../topics/dd2/dd1_recovery.md#dd1-nearest-point-audit)、[C414 的全部四点约束](../canonical/dd2_general_phi_exact.md#dd2-four-point-geometry)、[C426 的内侧线段](../topics/dd2/target_geometry.md#dd2-convex-scalar-realization)、[固定射线](../topics/dd2/target_geometry.md#dd2-fixed-ray-realization)、[C427 的仿射限制](../topics/dd2/target_geometry.md#dd2-affine-exact-geometry)、[C400 最近点补证](../../CLAIMS.md#c400)。
  - **复核** 三席分别从教师稿原坐标、整个目标集和边界攻击独立重算，再复读实际 D1N1–D1N6。核源几何参数为 \(L\) 而非真残差，所有六距来自同一坐标，交叉最近性对两点集足够但不自动覆盖更大集合。核根号的乘积分解、\(r=r_0\) 的直角、\(s=t+a\) 的共线与并列、\(L=1/2\) 旧标签不必重合；线段和固定射线分别对全体参数点证明距离最小。目标扩大以 D1N6 保距离，精确零集身份仍须单独排除所有外部零点；仿射的正交限制不被凸线段例掩盖。有限/线段低支可一维，固定射线严格低支用二维；正输入的 \(s=0\) 与线性界矛盾，\(a=0\) 不是正高度极值。未把几何取等当作完整残差或整窗算子证明。
- [x] `S03.05` 在 `L=1/2` 处是否连续，是否存在结构切换？
  - **裁决** Proved
  - **结论** \(T(1/2)=2\) 且两侧极限同为 2，但左、右导数为 \(-12,-8\)，连续而不可微。正尺度临界高度 \(a=t\) 的低侧取 \(h=s-t>a\) 并换输出锚，高侧取 \(h=a\) 且共锚三角非退化；端点 \(s=2t,h=a=t\)，两组边界同时取等。结构切换针对临界边，不表示每个严格可行实例在此换支：固定 \(0\le\sigma<2\) 时附近始终由能量项支配。固定 \(0<r<1\) 的可保证域为 \(0<L\le r/\sqrt{1-r^2}\)，切点是 \(L_r=r/(1+r)<1/2\)；\(r=1/\sqrt5\) 时 \(1/2\) 只是零预算的域右端。二维自由目标中可选连续相接的内侧凸段/单点代表，旧外侧标签仍可能只对输出并列最近，不推出固定算子或轨道的参数连续性。
  - **证据** [D1C1–D1C5 极限、导数、活跃约束、有效域及连续几何族](../topics/dd2/dd1_recovery.md#dd1-critical-half-continuity)、[D1G 的三个分界](../topics/dd2/dd1_recovery.md#dd1-two-branch-mechanisms)、[D1N 的原坐标及内侧替代](../topics/dd2/dd1_recovery.md#dd1-nearest-point-audit)、[C400 原分段门](../topics/dd2/core.md#dd2-reverse)、[C400 连续性补证](../../CLAIMS.md#c400)。
  - **复核** 三席分别独立微分、重建临界几何和攻击参数量词，再逐式复读实际 D1C1–D1C5。核 \(t>0\)、\(\sigma_*\) 仅在 \(0<L<1\) 存在、左右取等余量消失以及 \(K_{1/2}(\sigma)=\sqrt{(1+2\sigma)/5}\) 的严格预算范围。对固定目标分别核 \(r>1/\sqrt5\) 的双侧平滑能量域、等号的单侧可行域及低目标的统一认证失败。连续代表在平面中保 \(x=0,y=e_1,t=a=L,s=1\)，两侧 Hausdorff 距离分别为 \(1/2-L\) 和 \(\sqrt{L^2-1/4}\)；原外侧集合极限不同，未伪造标签合并。共锚表示认证输入锚也最近于输出，不要求所有标记输出锚重合。只签收本题的函数及几何连续性，严格门与实际算子按后项验收。
- [x] `S03.06` 严格不等号能否放宽？
  - **裁决** Sharp
  - **结论** 原固定二次校准的自由完整局部类中，\(\sigma<T(L)\) 不能改成 \(\sigma\le T(L)\) 而保留共同收缩、距离趋零、点收敛或有限长度。临界只普遍保 \(a\le t\) 及 \(t/(1+L)\le s\le b_{T(L)}t\)，已知合法且零驻定的路径有限长当且仅当 \(\sum t_k<\infty\)。对每个固定 \(L>0\)，高支完整旋转或低支在非孤立闭零集上的投影增边图在等号给任意小正距离的真实不收敛轨道；更宽预算也包含这些例子。一般 \(\Phi\) 的逐尺度 \(\sigma(t)<T(L)\) 只给逐边严格，不能替代 \(\sup\sigma<T(L)\)。指定严格目标 \(r_0\le r<1\) 的预算 \(\sigma_R\le\Sigma_L(r)\) 却允许等号。固定图可以越过类门仍收敛，即使两条单项常数各自准确；零合同、维数与局部留域范围另明。
  - **证据** [D1S1–D1S11 正面估计、全部纤维和实际轨道](../topics/dd2/dd1_recovery.md#dd1-strict-critical-gate)、[完整临界图和不变局部窗](../topics/dd2/dd1_recovery.md#dd1-critical-full-operators)、[逐尺度严格及固定图边界](../topics/dd2/dd1_recovery.md#dd1-pointwise-strict-boundaries)、[C285 原临界见证](../canonical/rleb_sharp_linear_frontier.md#rsl-threshold)、[C400 指定目标与长度分离](../topics/dd2/core.md#dd2-trajectory)、[C418 正极限完整图](../canonical/dd2_function_hypotheses.md#fh-positive-limit)。
  - **复核** 三席先独立推导门、重构完整图及攻击动态量词，再逐式复读实际正文。高支核 \(\eta=1/L\le2\)、旋转角、单点纤维与恒定步长；低支核全体锚、双向唯一前像、精确零集、闭性、覆盖及 \(U_N=(-r_N,r_N)\) 的全部输出不变性，残差帽与坏周期能同时保留。核旧反射常数不是当前 \(L\)，核 C400 调和路径、C418 逃逸链的预算间隙和完整真残差。正距离输出与非零向量已区分；临界 \(\sigma_R=T\) 可以不达到，缩窗恢复统一证书须 \(\limsup_{t\downarrow0}\sigma(t)<T\)。\(\operatorname{diag}(1,-3)\) 以不同轴分别达到最优误差界与缺陷常数，却有真实因子 \(1/2\)，阻止将类的必要性转授固定图。未提前签收后项的全参数锐性分类。
- [x] `S03.07` 分段曲线是否对整个四点几何类尖锐？
  - **裁决** Sharp
  - **结论** 是，精确范围为 \(t>0,L>0,\sigma\ge0,\Phi(t)=-\sigma t^2\)、\(a\le Ls\)，维数至少二且目标 \(S\) 自由选择的闭非空四点几何类。D1F2 是全部最近性与欧氏相容条件的准确消元，输出投影恰为 \([0,m_L(\sigma)t]\)，其中 \(m_L=\min\{b,Lb,L\sqrt{(1+2\sigma)/(1+L^2)}\}\)、\(b=(1+\sqrt{1+4\sigma})/2\)。能量、步长与输出锚距三支以及全部交界均有真实坐标取等；故指定 \(r_0\le r<1\) 的 \(\Sigma_L(r)\) 是闭的准确预算，任意超预算都有 \(a>rt\)，并有 \(m_L(\sigma)<1\iff\sigma<T(L)\)。自由闭凸类也达到；一维和任意指定目标不自动继承同一锐值，几何结论不代替完整纤维或轨道认证。
  - **证据** [D1F1–D1F9 准确全域、三个最大构形及反演](../topics/dd2/dd1_recovery.md#dd1-four-point-whole-class)、[严格坏侧与对象边界](../topics/dd2/dd1_recovery.md#dd1-four-point-reverse-sharp)、[C414 全四点消元](../canonical/dd2_general_phi_exact.md#dd2-four-point-geometry)、[C400 原反演](../topics/dd2/core.md#dd2-reverse)、[C426 固定射线与凸目标](../topics/dd2/target_geometry.md#dd2-fixed-ray-realization)。
  - **复核** 三席先独立消元、构造各支并攻击受限类，再逐式复读实际 D1F1–D1F9。平方根、交叉最近性及未指定六距由同一坐标核实；每个 \(0\le v\le m\) 以 \(u=\max\{v/L,|1-v|\}\) 回到准确域。能量三角用 \((b^2-u^2)(b^2-v^2)\ge0\) 核实，步长支内侧两锚可填成整段，输出锚距支在 \(L>1\) 的非下降区才活动。全包络分界 \(\tau_L=L/(1-L)^2\) 与旧两因子换序的范围分别注明，\(L=1\) 始终能量支；核零预算、零输出、共线交界、严格坏侧、各最大构形可外置输出锚使四标签互异，以及平方前的 \(r\ge L\)。一维 \(\sigma=0,L=1\) 的最大值 \(t/2\) 排除无维数限定的锐性；没有将所有目标都凸或固定的范围混入自由类。
- [x] `S03.08` 是否对完整局部 PPA 算子类尖锐？
  - **裁决** Sharp
  - **结论** 是，范围为维数至少二、固定 \(\lambda,\ell>0\)、目标自由的完整闭图类，锚下界为非正 \(-D\)，按每个受检输入的全部完整近端输出核某个最近锚及完整真残差。D1O1–D1O2 把全部单尺度可行数据放入同一给定 \(D\) 轮廓的完整图；最大值和反演坏侧保持。固定二次数据另有 C443：同一个完整图、固定零点射线，在每个正尺度达到三项包络取小所得的最优输出距离 \(m_L(\sigma)t\)。任意小坏尺度则能拼入一个固定图，并有任意小的完整不变局部窗和正位置/残差/使用图值帽。固定 \(\sigma\) 的轨道严格门之必要性由真实临界旋转/二周期独立给出，不能用只走一条坏边就投影结束的图替代。任意指定目标、一维、正 \(\Phi\)、连续单值或全对约束不自动继承该必要性。
  - **证据** [D1O1–D1O12 完整图及全部局部量词](../topics/dd2/dd1_recovery.md#dd1-complete-local-sharpness)、[C443 同一固定射线图的全尺度取等](../topics/dd2/dd1_recovery.md#dd1-homogeneous-fixed-ray-attainment)、[精确间隔、完整纤维及不变窗](../topics/dd2/dd1_recovery.md#dd1-local-sharp-gluing)、[实际临界轨道](../topics/dd2/dd1_recovery.md#dd1-critical-full-operators)、[C443 精确身份](../../CLAIMS.md#c443)、[C426 固定射线几何](../topics/dd2/target_geometry.md#dd2-fixed-ray-realization)。
  - **复核** 三席先重构补全、局部拼接与量词攻击，再逐式复读实际正文。核 \(J_{\lambda F}=J\)、闭图剪切、精确零集、零输入驻定、正距离输出唯一完整前像及零输出残差为零；严格输出锚距支未误写误差界取等。C443 核 \(\gamma\in[0,\pi]\)、射线缩放、所有前像及 \(t>0\) 的单点纤维。拼接用 \(c_n=4^{-n}\)、块半径 \(c_n/8\)，核全部跨块最近性、\(19/32\) 间隙、\(U_N=B(0,c_N/3)\) 和 \(R_N=b_*t_{N+1}\le c_N/64\) 的全部输出不变性。保给定轮廓的 \(\sigma_nt_n^2\le D(t_n)\)；剪归一化预算到 \(T(L)\) 只保严格坏侧，未冒充原最大值。整窗共同因子的充要性显式排除额外帽，并给残差帽反例；任意小局部构造仍适配正帽。真残差始终评价未截断的完整 \(F\)，同图全尺度与共同轨道继续分开。
- [x] `S03.09` 是否可以构造达到临界边界的实际算子？
  - **裁决** Sharp
  - **结论** 可以，原一般完整局部类的每个 \(L>0\) 均有精确 \(\Phi=-T(L)t^2,\psi(\rho)=\ell\rho\) 的实际失败算子。\(L>1/2\) 用二维连续单值线性旋转，\(L=1/2\) 用一维反射，\(L<1/2\) 用同一完整闭图上的任意小二周期；低支零集闭且在原点聚集。坏边同时取 \(a=t=\ell\rho\) 与锚积 \(-Tt^2\)，两个常数均最优，坏轨道始终留在完整不变小窗。另有 C444：在 \(n\ge2\) 中，每个 \(L\) 的固定射线完整图每尺度临界取等且两个常数同边最优，所有轨道却至多两条非驻定边结束，总长准确上界为 \((1+1/L)t_0\)。临界实际取等与存在持续不收敛轨道必须分开证明。
  - **证据** [实际算子分类及全部量词](../topics/dd2/dd1_recovery.md#dd1-critical-operator-classification)、[完整临界旋转／二周期](../topics/dd2/dd1_recovery.md#dd1-critical-full-operators)、[C444 同边最优而全轨道两步终止](../topics/dd2/dd1_recovery.md#dd1-critical-finite-termination)、[精确身份](../../CLAIMS.md#c444)。
  - **复核** 先独立重构临界算子再逐式对照实际源，核完整图坐标反演、所有纤维、精确零集、逐边锚、双向边及全部选择覆盖。低支 \(0\) 是聚点，已更正旧“离散闭目标”措辞；允许投影选择收敛不妨碍坏二周期反驳全选择保证。C444 用锥距离齐次性排除特殊输出成为特殊输入，核全初值与全选择、\(L=1/2\)、两项常数同边最优及总长取等；\(R<\epsilon/\max\{1,1/L-1\}\) 保不变小窗，全部残差用未截断完整纤维。位置帽先缩开球、数值帽再缩距离窗的审查异议已修复并复读。两组例子没有被误写为同一零集或同一逐输入数据。
- [x] `S03.10` 是否存在更强的第三分支或目前未发现的约束？
  - **裁决** Proved
  - **结论** 原二维及以上自由类的全参数第三项 \(b\) 在 \(L>1,\sigma>L/(L-1)^2\) 严格活动，边界与能量支并列；其值大于 1，不能改变严格下降的两段 \(T(L)\)。完整连续线性 \(J=bI\) 达到，\(L=2,\sigma=6\) 的准确值为 3 而旧两项给 \(\sqrt{52/5}\)。准确标量投影及完整图逐点实现排除了原同组前件下再删点或降低最大值的遗漏约束；固定图、目标、轨道与附加帽另验。维数限制有真实强化：C445 给一维自由闭目标的准确 \(m^{(1)}=\max\{L/(1+L),\min(Lb,b-1),\min(L(b-1),b)\}\) 及三段 \(T_1\)，在 \(L>1/2\) 严强于原 \(T\)，并有同一完整图的任意小临界二周期。该一维新身份不改原 C400，不暗加凸性。
  - **证据** [第三项分区及实际完整图](../topics/dd2/dd1_recovery.md#dd1-third-branch-and-scope)、[C445 一维准确域及三段门](../topics/dd2/dd1_recovery.md#dd1-one-dimensional-exact)、[一维真实临界轨道及全部选择不变窗](../topics/dd2/dd1_recovery.md#dd1-one-dimensional-critical-cycles)、[C445 精确身份](../../CLAIMS.md#c445)、[固定仿射目标的额外代价](../topics/dd2/target_geometry.md#dd2-affine-exact-geometry)。
  - **复核** 三路先独立推分支、受限几何和量词，再交叉核实际源。三项排序保 \(L=1\)、双项并列和第三项非下降域；双值完整纤维例核真残差可能严格小于所用图值范数 \(s/\lambda\)，截支图与全域扩张的动态不互移。一维归一最近锚后按三个输出位置穷尽，负向候选不可行时严格被基线压住；小预算平台未误当严格单调。临界两向块逐边核完整前像、精确零集、跨块最近性、闭图和 \(U_N,R_N\) 全选择不变，零尺度显式使用二次下界。另核一维凸例 \(\sqrt5-1\) 对 \(2/3\)，没有把二维凸自由锐性或一维闭目标三段门外推成任意固定目标的结论。
- [x] `S03.GATE` 在原协议指定换参下严格恢复 DD1 临界函数 T(L)，同时给出严格门的正面证明与等号或越界的实际失败证据。
  - **裁决** Sharp
  - **结论** 固定原非负二次校准，C285 的反射参数 \(c_\sigma=\sqrt{1+4\sigma}\)、\(\eta=1/L\) 恰恢复 \(T(L)=(1-L)/L^2\)（\(L\le1/2\)）或 \(1/(2L^2)\)（\(L\ge1/2\)）。\(\sigma<T(L)\) 给原两项的最小值 \(\kappa_\sigma<1\)、\(s\le b_\sigma t\) 及已知合法轨道的有限长和尾长；自动全选择续接另核覆盖及 \(b_\sigma t_0/(1-\kappa_\sigma)<d(x^0,U^c)\)。每个 \(\sigma\ge T(L)\) 都有实际最小缺陷系数恰为 \(\sigma\) 的完整闭图坏轨道：\(\sigma\le2\) 为定角旋转，\(\sigma\ge2\) 为同图任意小二周期。原自由类的严格门不能放宽；固定图成功、一般 \(\Phi\) 零合同及一维 \(T_1\) 各保独立身份。
  - **证据** [D1K1–D1K5 换参、原因子与合法路径](../topics/dd2/dd1_recovery.md#dd1-final-calibrated-gate)、[D1K6–D1K8 精确临界及越界失败](../topics/dd2/dd1_recovery.md#dd1-exact-supercritical-failure)、[C285 原参数门](../canonical/rleb_sharp_linear_frontier.md#rsl-threshold)、[原教师稿第七节](../manuscripts/dd1_2026_11_20/DD1_2026-11-20_教师讨论稿.md)、[全部参数最大值](../topics/dd2/dd1_recovery.md#dd1-four-point-reverse-sharp)、[C400 的指定目标反推](../topics/dd2/core.md#dd2-reverse)。
  - **复核** 三路独立重建代数、实际路径和量词，再对照实际源。核正数平方的分区、非空门、\(L=1/2\)、\(\sigma=0\)、二次零驻定、源中距离和反射符号；C285 旧候选包络不误当全参数准确 \(M\)。严格侧先估有限前缀再用覆盖，不用结论预设留域。坏侧核全部前像、真残差、\(\sigma=2\) 合锚、全选择不变窗及每条周期边的精确缺陷；帽为 \(\mu R/\lambda\) 或 \(\sqrt{2\sigma}R/\lambda\)，未把残差与步长混同。坏例只证明类保证的必要性，未声称所有坏侧图或全部选择必失败。
- [x] `S03.SCOPES` 分别验收自由四点几何与完整局部 PPA 算子类的尖锐性，核对构造满足各自全部假设。
  - **裁决** Sharp
  - **结论** 已交付两份精确合同及逐项义务表。固定原 \(\sigma\ge0,\lambda,\ell>0,n\ge2\)，自由四点几何的准确 \((s/t,a/t)\) 域为 D1Q1；取遍完整闭图、精确零集、全域非空近端且所有输出合格的自由算子类，实际边投影恰为同一域。两层因此有同一三项最大值、指定下降比例 \(r<1\) 的闭预算、严格坏侧与临界门，归一化步长最大值 \(b\)（物理步长 \(bt\)）也真实达到。C443 同图每尺度取等、D1O 同图趋零尺度与完整不变窗、D1K 持续失败轨道另逐行签明量词；几何取等不直接替代完整真残差或轨道证明。原一般函数、任意指定目标、额外固定帽和一维版本保各自范围。
  - **证据** [D1Q1–D1Q3 两层合同与逐项对照](../topics/dd2/dd1_recovery.md#dd1-sharpness-two-scope-contract)、[全部四点的直接坐标](../topics/dd2/dd1_recovery.md#dd1-four-point-whole-class)、[完整投影加边和全纤维](../topics/dd2/dd1_recovery.md#dd1-complete-local-sharpness)、[同图全部输出不变窗](../topics/dd2/dd1_recovery.md#dd1-local-sharp-gluing)、[真实临界与越界轨道](../topics/dd2/dd1_recovery.md#dd1-exact-supercritical-failure)。
  - **复核** 三路独立核几何、完整实现和量词，再复读实际合同。核两处最近性及六距相容、\(s=0\) 不可行与 \(a=0\) 可行；正输出唯一前像给 \(\rho=s/\lambda\)，零距离输出给 \(\rho=0\)。完整 \(J\) 的全部底边、精确零集与覆盖独立验证。局部拼接保递减尺度、跨块间隔、闭图及所有选择留域，位置与数值帽不截纤维；同图每尺度不蕴含共同取等轨道；D1K 的一列缩小不变窗中，每窗各有一条坏轨道。固定窗边界不得要求超窗最大边；二维凸一步实现不升级为低参数凸目标的持续失败，一维 C445 也未混入原域。

## §4 不要求统一 `\kappa<1`，究竟能够证明多强的收敛结论？

- [x] `S04.01` DD2 在什么条件下只有严格距离下降？
  - **裁决** Proved
  - **结论** 三个不同层次已分别验收：每条实际正距离边 \(a<t\)、固定尺度的共同余量 \(M(t)<t\)、全窗存在同一 \(\kappa<1\)（等价于 \(\sup M(t)/t<1\)）。对非空的默认自由原残差类，正 \(\Phi(t)\) 由输出根 \(B<t\) 自动给共同严格性；非正支的共同严格性恰需 C438 的临界右前缀 \(\mathcal H_t<t\)，每边严格则只需原弱层 \(\{\psi\ge t\}\) 不命中临界闭前缀。预设 \(A<t\) 仍须先被原前件认证，固定图可另证自身目标。对已知合法且零距离吸收的轨道，仅有前两种严格性时只保证距离单调并有非负极限；不能保证极限零、点收敛、有限长、渐近正则或真残差趋零。
  - **证据** [S04.01 的完整答案与范围](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-strict-distance-acceptance)、[C438 准确严格门](../canonical/dd2_function_hypotheses.md#fh-strict-decrease)、[SC6 同一连续完整图的未达上确界](../canonical/dd2_function_hypotheses.md#fh-strict-edge-versus-margin)、[C418 的完整正极限轨道](../canonical/dd2_function_hypotheses.md#fh-positive-limit)、[E0 原始对象](../topics/dd2/core.md#dd2-exact-contract)。
  - **复核** 三路独立重建坏边的原残差前缀、共同余量、线性校准及真实轨道，再复读实际源。核内部峰、右跳、非空原域、未达上确界、正下界、零输入和非单调模的评价域；一般条件不偷换成连续非减端点式。SC6 保同一完整连续图，C418 逐项核完整纤维、精确零集、全覆盖、全部选择距离窗不变及 \(t_k\downarrow1,\ s_k=\rho_k\to1\)；其位置窗为 \(H\)。必要性不转授固定图、精确零集闭纤维、一维或正下界整窗。旧审计公共合同同步修正为 E0，未以真空成立或图闭补出轨道留域。
- [x] `S04.02` 何时能够保证距离趋于零？
  - **裁决** Proved
  - **结论** 已认证的预设 \(a\le A(t)\) 下，全部标量不等式路径趋零恰需 \(A(0)=0\)、每个正尺度 \(A(t)<t\)，以及每个 \(0<\ell<R\) 右侧某邻域内 \(A(u)\le\ell\)。该条件充分用于始终合法的实际轨道，必要性不转授固定图。非减 \(A\) 可由趋零复合比较；一般非单调 \(A\) 不可。全窗所有初值与标量选择一致趋零另需 \(Q_A(t)=\sup_{u\le t}A(u)<t\)。固定图还可用受检强极限边的紧性，或正距离壳的累计净耗散排除正极限。覆盖、零吸收、位置留域分别核验；不要求共同 \(\kappa<1\)，不自动推出点收敛或长度。
  - **证据** [S04.02 的正反证明、原模翻译与范围](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-distance-zero-acceptance)、[C418 准确右侧条件](../canonical/dd2_function_hypotheses.md#fh-distance)、[C439 同单输入数据的好坏完整图](../topics/dd2/scalar_iteration.md#dd2-same-envelope-different-trajectories)、[C440 全窗一致性](../topics/dd2/scalar_iteration.md#dd2-majorant-uniformity)、[C446 的有界闭性及窗边界反例](../topics/dd2/scalar_iteration.md#dd2-bounded-closure-boundaries)、[原模反演](../topics/dd2/scalar_iteration.md#dd2-composition-applications)。
  - **复核** 三路独立重建标量必要充分证明、实际紧性/净耗散与反例，再复读实际源和新身份。核右侧等号、零点和右端、非单调纯复合、逐路径与一致量词、原残差危险集的开闭端及非空条件。C439 核全部前像同范、图闭和真实空间续接；C446 独立核 \(g\) 的连续双射、完整 \(F(0)\) 与正输出唯一纤维、两种允许/位置合同及 \((-1)^k(1+2^{-k})\) 的合法链。紧性结论保全部受检正边严格、允许边相对闭及窗内限输入；耗散仅在正尺度使用，未删去续接所需的留域条件。
- [x] `S04.03` 何时能够保证点列本身收敛？
  - **裁决** Proved
  - **结论** 对已知合法路径，可和实际步尾给强 Cauchy，另由距离趋零与闭 \(S\) 识别极限。C401/C419 的同一步耗散及有限积分，或 C400 的已认证非减比较尾和，给可核的长度证书。另一充分机制是对每个固定零锚的共同可和平方误差加 \(\liminf t_k=0\)：点列直接强 Cauchy，尾误差不超过 \(t_k+\sqrt{t_k^2+E_k}\)，无需有限长度。单点目标加距离趋零、强聚点唯一加范数预紧也可定位。最近锚存在量词不自动给全锚；仅距离趋零，即使加有界、渐近正则、连续完整算子及全部聚点入目标，仍不足以点收敛。自动续接另保全窗覆盖、末边证书及严格位置预算。
  - **证据** [S04.03 充分证明、尾界和合同](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-point-convergence-acceptance)、[C401 同一步积分](../topics/dd2/core.md#dd2-general-gauge)、[C419 原模位移下界](../canonical/dd2_function_hypotheses.md#fh-general-length)、[全锚估计](../topics/dd2/relaxation.md#dd2-all-anchor)、[C447-A 的半阶圆聚点 PC1–PC6](../topics/dd2/relaxation.md#dd2-bounded-circular-ppa)、[C447-B 的线性区间聚点 CV1–CV3](../topics/dd2/core.md#dd2-bounded-linear-trajectory)、[C400 点收敛而无限长及切向逃逸](../topics/dd2/core.md#dd2-trajectory)。
  - **复核** 三路先独立重建充分条件、完整反例及删项攻击，后复读实际证明。已核普通逆的全域或合法延拓、原非单调残差域、共同误差与逐锚误差、liminf 门和有限前缀首退出边。两个新分支的零集、连续性、完整纤维、全选择不变、实际递推及强聚点集合均逐式复核；A 的半阶模、正锚及平方步和不转授 B，B 的线性真界不转授 A。固定图目标与自由包络分开，未假定不等价的图闭、有限长或全锚条件。三席已复读最终身份卡、图边、地图、失败机制及本记录；窗口、正下界端点、定位和比较步长合同的表述已按实际证明校准。
- [x] `S04.04` 何时能够保证有限长度？
  - **裁决** Proved
  - **结论** 下列证书直接控制实际步长。一般证书 \(s\le C[V(t)-V(a)]\) 配有限初值及沿轨道有限下界即可望远镜；不必预先要求势连续、凹或可微。C401/C419 从合法正非减位移下界、统一严格缺陷吸收及有限积分得到 \(\mathcal L_k\le2P(t_k)/\delta\)；C400 在原反向预算下用 \(s\le b_Lt\) 和可和非减比较迭代得到 \(b_LH_Q(t_k)\)。固定连续非减误差模、零缺陷、\(U=H\)、距离窗覆盖且含二维的统一自由类中，C420 的积分才是充要条件；不授予固定图、正下界或另给更强目标。距离/点收敛与平方步可和不保证长度；积分或指定严格耗散门也不各自成为一般固定图的必要条件。局部全选择结论按所用版本另核末边、零尺度、距离不出窗、覆盖与严格初始位置预算；这是一组充分合同。
  - **证据** [S04.04 的势、积分、比较、充要范围及边界](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-finite-length-acceptance)、[C419 原模位移下界与望远镜](../canonical/dd2_function_hypotheses.md#fh-general-length)、[C420 零缺陷统一类全纤维证明](../canonical/dd2_function_hypotheses.md#fh-zero-defect-sharp)、[F148 的完整反例](../canonical/dd2_function_hypotheses.md#fh-length-boundaries)、[C400 匹配目标预算与实际轨道](../topics/dd2/core.md#dd2-trajectory)、[C444 临界等距边与全选择终止](../topics/dd2/dd1_recovery.md#dd1-critical-finite-termination)、[C447-A 平方步可和而无限长](../topics/dd2/relaxation.md#dd2-bounded-circular-ppa)。
  - **复核** 三路已独立重建同一步势与有限前缀、统一类必要性、完整反例及删项攻击。特别核原非单调 \(\psi\) 的评价域和 \(b_\psi\)，零尺度驻定，C400 非减比较及匹配预算的限制；C420 平台水平集的最小完整前像与实际步并不总相等，原算子空纤维不被误称为近端无覆盖。F148 的松模、正下界、\(7t^2/50\) 与零余量例均逐式核完整图，C444 的等距正步不能满足单一距离势。三席已复读实际终稿、清单、总账补证、失败机制及地图；共同下界和末边范围、数值表达与可计算性的区别、固定图和统一类的量词均已校准。
- [x] `S04.05` 何时只有渐近正则性？
  - **裁决** Proved
  - **结论** 普通固定参数 PPA 的渐近正则是实际 \(s_k\to0\)。有限长、范数点收敛、共同正平方耗散、沿路径可和负缺陷或有符号累计亏损有统一上界都可保证它；距离有有限极限且沿路径负缺陷趋零也足够，不要求该极限为零。C401/C419 的平方耗散用于本项时不需长度积分。仅有加权平方和的普适逐项结论需尾部正权下界；总权发散一般只给 \(\liminf s_k=0\) 及最佳前缀，不是最后一步。松弛方向 \(\|q\|\) 与实际 \(\alpha\|q\|\) 使用不同权重。正则不自动给距离归零、点收敛、平方步可和或有限长；反向仅距离归零也不够。原函数零点值、穿孔零端和受检零边分别核，闭性加范数预紧的加强另保各自合同。
  - **证据** [S04.05 完整正面证明、权重和边界](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-asymptotic-regularity-acceptance)、[C448 两条完整原图 AR1–AR10](../topics/dd2/asymptotic_regularity.md#dd2-asymptotic-endpoint-separation)、[C401/C419 的平方耗散](../canonical/dd2_function_hypotheses.md#fh-general-length)、[C418 实际正距离限与退化权](../canonical/dd2_function_hypotheses.md#fh-positive-limit)、[C447-A 的平方步可和及圆聚点](../topics/dd2/relaxation.md#dd2-bounded-circular-ppa)、[C447-B 的非平方可和正则](../topics/dd2/core.md#dd2-bounded-linear-trajectory)、[零距离完整二周期](../canonical/dd2_function_hypotheses.md#fh-zero)、[C402 松弛的实际耗散](../topics/dd2/relaxation.md#dd2-adaptive-length)。
  - **复核** 三路独立重建正面合同、完整反例及加权逻辑，已复读实际审计和 AR1–AR10。核有符号根、沿路径求和与全选择预算、穿孔/零点分离、实际所选向量的闭性识别；核权重充要只属数列层、最佳前缀小 \(o\) 非最后一步率、松弛零项及原方向/实步区分。C448 两图逐项核全部纤维、闭图、精确零集、覆盖、零驻定、距离窗和两种全选择量词；固定图目标未冒充自由反向预算。原零间二周期文字已修正为距离吸收不等于驻定。三席已复读最终身份卡、图边和本记录；E760 已移除不适用于跳跃原模的 D04 原点连续前件，B 的全边量词明确限于其认证窗。
- [x] `S04.06` 何时能够保证残差趋于零？
  - **裁决** Proved
  - **结论** 普通固定 \(\lambda>0\) 的合法轨道恒有 \(0\le\rho_k\le\|v_k\|=s_k/\lambda\)；实际步趋零与所选值趋零等价，充分给完整真残差趋零，且实际步的各次幂可和性可传递。平方耗散、有限长度、范数点收敛及 S04.05 的其他实际步证书均适用；无需为这条比较另加闭图、误差界或残差达到。逆向不成立：C449 的全部距离/真残差几何趋零而仍有链步趋 1。原域与 \([0,\epsilon]\) 相交所得前缀上确界（空集记零）趋零，是仅凭原 \(\psi\) 对全部标量列反推距离趋零的充要门，非固定图必要条件。变参数必须保 \(s/\lambda_k\)，松弛必须保 \(h/(\alpha_k\lambda_k)\) 且在实际影子评价；退化 PPPA 由实际 \(Cq\in A(y)\) 控制原影子残差，不把跨 lift 的下确界当作所选值。
  - **证据** [S04.06 正向传递、原模门和参数/评价点 RZ1–RZ5](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-residual-zero-acceptance)、[C449 完整纤维与实际链 RT1–RT5](../topics/dd2/asymptotic_regularity.md#dd2-true-residual-without-selected-regularity)、[C448-A 距离趋零而真残差不趋零](../topics/dd2/asymptotic_regularity.md#dd2-distance-zero-without-regularity)、[C448-B 原模的零端跳跃](../topics/dd2/asymptotic_regularity.md#dd2-regularity-without-distance-zero)、[C78/C79 完整绝对值次梯度](../topics/examples/absolute_value_subgradient.md#av-prox)、[C408 近极小完整图 lift](DD2_PRO_COMPLETION_2026-11-20.md#dd2-pro-coverage)、[PPPA 原空间实际值与全部纤维](../topics/dd2/pppa_recovery.md#dd2-pppa-gauges)。
  - **复核** 三席完成四项数学自检后，分别独立重构充分条件、完整反例和参数/残差类型。已有真残差例与逐尺度添边机制已查重；固定 \(\lambda\)、变 \(\lambda\) 及松弛评价点分开。三席已复读真实最终 RZ1–RZ5、RT1–RT5、身份卡、图边与本记录；原域空前缀/孤立零、真残差零项、最佳前缀小 o、参数比值的充分性及三个评价点均校准。C449 完整纤维、闭图、精确零集、全选择覆盖与实际坏链逐式核准；C448 节点的已签状态字段同步纠正，不改其数学身份。

- [x] `S04.07` 何时能确认极限属于指定的 `S`，而不只是 `\operatorname{zer}F`？
  - **裁决** Proved
  - **结论** E0 的闭目标下，强聚子列到同一 \(S\) 的距离趋零直接使该聚点在 \(S\)，无需图闭；整列已有范数极限时，限点入 \(S\) 恰等价距离趋零。完整真残差趋零时，相应强/弱零值图闭可识别 \(\operatorname{zer}F\)，这组等价条件只对全部相应点列量化，不作成功固定轨道的必要条件；同目标误差证书或相关范围零点包含可再识别 \(S\)。另有受检恒等极限边加 \(\psi(0)=0\) 的入口，不需穿孔连续。C450 以全部轨道有限长的完整模型分别攻击允许边闭性、限点仍受检及跨点零值闭性，坏链距离趋 1。Hilbert 扩展分别核弱序列闭或 demiclosedness；物理 \(S^*\) 与投影 \(C^*S^*\) 的识别不互换，也不以聚点识别代替点收敛。
  - **证据** [S04.07 强/弱识别、自环门及范围 TI1–TI7](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-target-identification-acceptance)、[C450 完整纤维及全轨道分类 ID1–ID7](../topics/dd2/target_identification.md#dd2-target-identification-boundaries)、[原模的零端门](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-residual-zero-acceptance)、[AT5 的额外零点与受检恒等边](../canonical/dd2_function_hypotheses.md#fh-attainment-closed-fiber)、[开位置窗不保限点](../topics/dd2/dd1_recovery.md#dd1-localization-scope)、[C404 非闭投影和双影子](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)、[C447 的非唯一强聚点](../topics/dd2/core.md#dd2-bounded-linear-trajectory)。
  - **复核** 三席先完成四项数学自检，再独立重建强极限、弱拓扑与完整图边界；ID1–ID7 的原纤维、闭/非闭图、全窗 E0、全部选择及有限长分类已核。三席已复读最终 TI1–TI7、ID1–ID7、身份卡、图边、失败记录及本项四字段；强/弱闭性、全点列等价与固定轨道充分性、含零与穿孔原模、输出残差索引均校准。A/B 与 C 的零集和图闭身份不互授；物理识别显保同子列的可见极限和所选图值，并按目标拓扑区分闭性。

- [x] `S04.08` 是否能够允许没有传统线性收敛率的迭代？
  - **裁决** Proved
  - **结论** 可以，且有限长度与无限长度均有完整原图实例。实际正误差比趋 1 时，对数 Cesàro 给根率 1，排除距离/相应点误差的 Q、R 线性。C400 的匹配反向预算旋转精确给 \(t_k=(t_0^{-1}+k)^{-1}\)、\(s_k=t_{k+1}\)，点趋零而长度无限；C399 的完整剪切以及原 \(q=3/4,p=3\) 非单调例在各自小窗有限长，却无 R 线性距离与点误差率。预设目标分别从原锚下界与完整真残差界认证。\(A/t\to1\) 和多项式上界本身不排除固定图几何率：同 C400 全部数据的 \(F=I\) 即反证。当前另列的非绝对可和点收敛主问题保持开放。
  - **证据** [S04.08 的 NR1–NR5：定义、完整实例、原 DD 目标和边界](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-nonlinear-rate-acceptance)、[C400 匹配目标的同一完整旋转](../topics/dd2/core.md#dd2-trajectory)、[C399 完整剪切](../canonical/dd2_power_defect_finite_length.md#dd2-sublinear-power-rates)、[C399 负缺陷非单调实例及有限长门](../canonical/dd2_power_defect_finite_length.md#dd2-power-witnesses)、[C399 补证](../../CLAIMS.md#c399)、[F138 速率误推的断点](../../FAILED_ROUTES.md#f138)。
  - **复核** 三席先完成四项数学自检，独立重构速率逻辑、完整实例与范围，再复读最终 NR1–NR5、清单、身份补证、地图及失败记录。核正项 Cesàro、有限终止与 Q/R 量词；旋转半径延拓、同数据恒等算子、剪切完整反解及 \(2^{-11/3}\) 目标系数逐式核准。原非单调径向图的远根排除、小窗单射覆盖、负缺陷、完整真残差及 \(G^{-1}\) 目标均核，C399 的严格幂次门和位置预算没有省略。式号与分段名分开，正距离极限和固定图后继的不同身份已明确。无未解决的致命异议；未将本项存在性误记为当前文章主问题已闭。

- [x] `S04.09` 是否能够覆盖有收敛率但没有固定收缩系数的情况？
  - **裁决** Proved
  - **结论** C399 的原三种幂次兼容门可认证预设 \(\varphi_\gamma=t-\gamma t^{1+\nu}\)，\(\nu=2/q-2,\alpha=2-1/q\)，并给同一步势。满足原严格位置预算的全部允许选择有 \(t_k\le(t_0^{-\nu}+\nu\gamma k)^{-1/\nu}\)，实际尾长与点误差至多其 \(\alpha\) 次幂乘 \(C\)；零初值及有限终止另核驻定。完整剪切实际比值趋 1，距离及点误差／尾长达到上述指数，统一类指数不能提高；同数据的更快完整图说明这不是每个固定图的最优性。一般非减比较 \(Q\ge A\) 给复合率，额外正非减 \(h=t-Q\) 给积分计步逆；它们单独不提供点率、长度或位置留域。旧句已校正为目标比例或已证实际模型的比值趋 1，端点 \(q=1/2,1\) 不代入。
  - **证据** [S04.09 的 VR1–VR3：合同、速率对象、实际例与比较](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-variable-ratio-rate-acceptance)、[C399 显式计步 PR1–PR3](../canonical/dd2_power_defect_finite_length.md#dd2-power-explicit-rates)、[完整剪切的渐近式 PR4–PR7](../canonical/dd2_power_defect_finite_length.md#dd2-sublinear-power-rates)、[C439 原复合合同及完整反例](../topics/dd2/scalar_iteration.md#dd2-composition-applications)、[C399 补证身份](../../CLAIMS.md#c399)。
  - **复核** 三席先做四项数学自检，再独立重建原同一步估计、完整剪切的全参数轨道及一般比较；已复读实际 VR1–VR3、PR1–PR7、清单、身份补证与地图。核原真残差、系数、严格临界门、正双端倒幂积分、零输入、有限前缀续接及每个初值的严格预算。剪切的 \(1/[c(2-m)]\) 尾量常数和快图的全部纤维独立相符，指数必要性未转授固定图或更强正下界。积分计步的逆域和方向、非单调目标不能直接复合、只在残差代换时核保序均明确。将同一步势误写成所有点率的必要条件已纠正，并分开定量点控制与实际步的尾量控制；无未解决的致命异议。

- [x] `S04.10` 是否能够得到更一般的、无法由简单幂次描述的收敛过程？
  - **裁决** Proved
  - **结论** 可以，且有完整图及原 DD 目标认证。C400 的预设 \(A=\exp[-\sqrt{\log^2(1/t)+1}]\) 由匹配 \(L=1\) 预算实现，真实点误差快于所有正幂却无 R 线性，实际尾长有限。C451 对数强化半阶模用原 \(\Phi=0,\psi=w^{-1}\)、\(w(a)=a^2[\log(1/a)]^\beta\) 认证目标；完整旋转和剪切给精确距离/实步渐近。剪切在 \(\beta>1\) 有限长且实际点误差仅按 \((\log k)^{1-\beta}\)，无任何正幂上界；\(\beta\le1\) 长度失败。固定该原模的 C420 零缺陷统一类中长度门恰为 \(\beta>1\)，非固定图必要；目标复合与原势给相应统一率。两图的指定零集不同，点结论与常数不互授。一般原模无需幂化，上包络必须有实际存在和兼容证据，不能无条件连续化或丢掉对数修正。
  - **证据** [S04.10 的 NF1–NF4：实际过程、原模和范围](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-nonpower-rate-acceptance)、[C400 平方对数计步 NP1–NP3](../topics/dd2/nonpower_rates.md#dd2-stretched-exponential-target)、[C451 完整旋转/剪切及精确渐近 LG1–LG6](../topics/dd2/nonpower_rates.md#dd2-log-half-order)、[C420 零缺陷统一类合同](../canonical/dd2_function_hypotheses.md#fh-zero-defect-sharp)、[C451 身份](../../CLAIMS.md#c451)、[F148 对数修正的可回收信息](../../FAILED_ROUTES.md#f148)。
  - **复核** 三席先完成四项数学自检，独立重建预设时标、对数原模/完整图与范围，再复读 NP1–NP3、LG1–LG6、NF1–NF4、身份卡、E763、清单和地图。核主 arccos 分支、完整逆和唯一纤维、尾和起点与积分夹界；两对数图的零输入、负高度、外侧冻结、最近锚及 \(\sigma=1,2\) 的距离/实步/点尾常数逐式相符。核原模反解、\(\chi\) 与势的零端、\(\beta=1\) 临界及非减复合的全初值界。两种 \(S\) 和统一类/固定图量词、无 Hölder 原图性质与函数比例分开；旧无条件包络句及汇总矩阵已修正。三席均无未解决的致命异议；C451 仅按新精确身份提升，旧 C400/C420 身份及文章开放问题保持。

- [x] `S04.IMPLICATIONS` 给出严格距离下降、距离趋零、点收敛和有限长度之间的精确蕴含关系，逐条给出所需附加条件或反例。
  - **裁决** Proved
  - **结论** 对固定参数的合法实际轨道，以范数点收敛到任意点为 \(\mathsf P\)，四性质间十二条非对角箭头仅有限长度 \(\mathsf L\Rightarrow\mathsf P\) 无条件成立；闭目标下 \(\mathsf P_S\iff\mathsf P\wedge\mathsf T\)。C444、C450、C447-A、C400 四个完整图否其余箭头，并保原图全选择量词；正文另逐项列出正向性质的合取边界。零吸收与驻定、每步与最终严格分别定义。C418 右侧门、实际受检极限边、全锚可和误差、原模零端、目标识别、实际步帽和同一步势分别给明确充分桥；几何距离没有步帽不保有限长，R 线性点率也不是有限长必要条件。全部选择的续接、位置留域与指定目标识别不由形式箭头代替。
  - **证据** [IM1–IM7 的定义、十二箭头、证明及附加合同](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-dynamics-implications-acceptance)、[C444 等距正步后有限终止](../topics/dd2/dd1_recovery.md#dd1-critical-finite-termination)、[C450 有限长的目标外极限](../topics/dd2/target_identification.md#dd2-target-identification-boundaries)、[C447-A 有界圆聚点](../topics/dd2/relaxation.md#dd2-bounded-circular-ppa)、[C400 调和旋转](../topics/dd2/core.md#dd2-trajectory)、[C448-A 几何距离与长步](../topics/dd2/asymptotic_regularity.md#dd2-distance-zero-without-regularity)、[C451 非幂点率有限长](../topics/dd2/nonpower_rates.md#dd2-log-half-order)。
  - **复核** 三席先完成四项数学自检，分别独立重建逻辑、完整反例和强化证书，再复读实际最终 IM1–IM7、十二箭头、四行真值、原模型、清单及地图。逐核各图全选择前件、C450 三种删项、零尺度、范数完备性和闭目标；原模前缀、全锚共同误差、严格极限边、比较域和有限实值势均校准。比例步帽和全窗覆盖已明确为各自充分合同，首出界边和严格位置预算未省略；ID6 的遗漏反斜杠仅作排版修复。三席无未解决的致命异议；本项整合既有数学身份，未将充分桥升级为固定图必要性，也未关闭另列文章主问题。


## §5 有限长度是否有真正的一般函数型判据？

- [x] `S05.01` 什么条件保证这样的 `\Theta` 存在？
  - **裁决** Proved
  - **结论** 对固定受检尺度边集，存在共用有限常数和有限非负同一步距离势，当且仅当每个起点的全部有限标量可拼路径成本有共同有限上界；JP18 的最小上解直接给势，零点归一另需零起点预算为零。C419 的实际正有限非减位移下界、统一严格缺陷吸收及有限积分是一组可核充分条件；C401 和原 F1–F3 在各自原域提供它们，比较尾势另成一路。普通逆存在不能代替支付证明；候选积分失败不排除其他势。C278 的完整严格降距两步终止图仍无距离势，揭示尺度假拼接；C400 的有限实值无下界的对数势揭示共同下界的必要用途。势存在本身不替代实际覆盖、位置留域和指定目标识别。
  - **证据** [PT1–PT5 的准确存在判据与充分证书](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-potential-existence-acceptance)、[JP18/PE1–PE4 的自足有限路径证明](../canonical/unified_ppa_joint_certificates.md#ujc-distance-potential-existence)、[C278 完整反例及 E0 桥 JP46a](../canonical/unified_ppa_joint_certificates.md#ujc-distance-state)、[C419 原模下界、积分势及边界](../canonical/dd2_function_hypotheses.md#fh-general-length)、[作者原 F1–F3](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-original-f1-f3)、[C400 比较尾和与调和旋转](../topics/dd2/core.md#dd2-trajectory)、[F148 断点与回收](../../FAILED_ROUTES.md#f148)。
  - **复核** 三席先完成四项数学自检，独立重构有限路径等价、积分证书与反例，再复读实际最终 PT1–PT5、PE1–PE4、JP46a、身份补证、失败记录、地图及本项。首边上确界、空路径、逐起点共同预算、零归一与外包络自身零行均核；C278 完整纤维、水平虚接、竖直下界与原 DD 桥逐式核准。F1–F3 按现有原式转录重证数学充分性，原逆域和常数 4 未换；对数势限定原受检窗，比较尾的错误零端断言已撤。首出窗边与受检输入距离窗、位置预算及指定目标识别保持独立。现成精确复算仅作附证，一般结论由解析证明给出；三席无未解决致命异议。JP18/C278 已查重，不新增同义 Claim，也不改 C277 动力学范围。

- [x] `S05.02` 能否直接由 `\Phi,\psi` 构造？
  - **裁决** Proved
  - **结论** 可以有条件地直接构造，但原函数、固定参数和评价域不保证势总有限。原 $b_{\psi,\lambda}=\inf_{\rho\in D_\psi}\max\{\lambda\rho,t-\psi(\rho)\}$ 配统一严格吸收及有限积分给 $\Theta$，不需原模保序、可测或逆端点达到；原非单调例亲算 $b=t/3$。保有符号根可另造比较尾势，正二次下界及密集变号例均有显式线性势。C435 原可行行的最大实际步长再接 JP18，给自由单边池归一 $C=1$ 的最小非负共同支付函数；先认证预设目标和域，不删坏输出。正下界完整窗、固定图、逐算子各自势的必要性不互授；同原数据的 C400 旋转与 $F=I$ 分别无非负势与有线性势，反驳无条件的固定图反判。
  - **证据** [RC1–RC4 的三种直接构造及边界](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-raw-potential-construction)、[IP1–IP2 原非单调模的准确下界](../canonical/dd2_function_hypotheses.md#fh-irregular-psi-potential)、[JB1–JB4 最大实际成本和联合势](../topics/dd2/joint_relation.md#dd2-joint-length-bellman)、[C429 原域下界](../canonical/dd2_function_hypotheses.md#fh-generalized-step-inverse)、[C428 有符号密集例](../canonical/dd2_function_hypotheses.md#fh-oscillatory-phi-example)、[C436 完整前像障碍](../topics/dd2/joint_relation.md#dd2-complete-fiber-filter)、[同数据完整旋转与恒等算子](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-nonlinear-rate-acceptance)。
  - **复核** 三席先完成四项数学自检，独立重建原域积分、有符号几何和同数据边界，再逐式复读实际最终 RC1–RC4、JB1–JB4、IP1–IP2、C419/C435 补证、失败记录、地图及清单。固定指标集、原逆的全域/局部资格、零输入三分、IP 下确界未达与原目标比较均核；正二次与变号系数、每行最大实际成本及其完整实现逐式相符。非空尺度才评价 M/根，扩域不认证目标，最小性按 C=1 或支付函数 CΘ 归一。非正整窗的逐行补图只授整个类共用势，不授一般正下界完整窗、固定图或共同轨道。三席无未解决的致命异议，未修改原 Claim 的对象和量词。

- [x] `S05.03` 所需条件是否可以写成可计算的积分判据？
  - **裁决** Proved
  - **结论** C419 的正非减实际步下界与严格吸收合同给候选积分；它精确等价于二进正项级数收敛，并可由认证紧段上下和加已证零端尾界核算。任意精度需要有效尾模，有限采样不能证全窗吸收或积分敛散。C401 普通逆积分可准确换为原模平方积分，无须可微；幂与对数模型给显式尾证书。共享有效连续模的连续严格增原模仍有有限查询同答、积分分别为 2 与无穷的例子；同完整非空图和同预设目标均核，反证只限信息模型，不反判固定图真实长度。
  - **证据** [CI1–CI4 的验收](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-computable-integral-acceptance)、[IC1–IC6 的级数、误差、换元与反证](../canonical/dd2_function_hypotheses.md#fh-integral-computation)、[C419 原充分合同](../../CLAIMS.md#c419)、[F149 计算失败边界](../../FAILED_ROUTES.md#f149)。
  - **复核** 三席先完成四项数学自检，独立推导后逐式复读实际 IC1–IC6、CI1–CI4、C419/F149、地图与清单。核准二进壳常数与尾索引、非连续 b 的加权夹逼、固定原域截断与合法网格、认证实数运算、一次有限尾证与有效尾模的区别；CI3 已补含零域守卫。普通逆恒等式用非负积分交换，不要求导数。自适应有限查询、共同连续模、完整 F=I 真残差及共同预设目标均逐边核，未转授轨道必要性；远端语义澄清已安全合入。无未关闭致命异议，原 C419 身份未改。

- [x] `S05.04` 积分判据是充分、必要，还是某个函数类中的充要条件？
  - **裁决** Proved
  - **结论** C419 的积分与实际正非减步下界、统一严格吸收、零驻定及覆盖留域合取后充分，裸积分不充分，所选候选对固定图也不必要。C420 在固定连续非减归零原模、零缺陷、自由含二维全窗覆盖类中充要，完整旋转逐一核平台真残差及实际壳积分；预设目标不排除准确包络时必要性保持，原模平方积分是等价表述。C424 在固定 Hölder 模、连续可比余量和严格增取等半径的小窗类另有余量积分充要式。松原模、弱下界、正锚信息、额外强目标和一维固定单点各有精确失败侧；不把全类、固定图、共同势与任意可积候选的量词互换。
  - **证据** [NI1–NI5 的分类、完整构造与反例](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-integral-necessity-acceptance)、[C420 原反向证明](../canonical/dd2_function_hypotheses.md#fh-zero-defect-sharp)、[ZI1–ZI2 原目标和原模积分接口](../canonical/dd2_function_hypotheses.md#fh-zero-defect-target-integral)、[C419 两侧边界](../canonical/dd2_function_hypotheses.md#fh-length-boundaries)、[C424 余量判据与显式常数](../canonical/dd2_power_defect_finite_length.md#dd2-vanishing-budget)、[F148](../../FAILED_ROUTES.md#f148)。
  - **复核** 三席先各完成四项数学自检，再独立重建充分、完整反向及量词攻击，最终逐式复读实际 NI1–NI5、ZI1–ZI3、C424 常数补证、C420/C424、F148、地图与清单。核准平台最小完整前像、零输出与可空原纤维、全部正起点的壳积分、预设目标阈值、原模换元系数及三类势/长度等价的限定范围；五类必要性边界均保非空。严格余量的两侧模型已核真实残差、窗外延拓、常数及对数望远镜；C424 以同 K 壳估计给显式常数和局部预算。已修源码转义并扫描控制字符，当前实际公式与身份一致，无未关闭致命异议。

- [x] `S05.05` `\Theta` 是否需要单调、连续、凹或可微？
  - **裁决** Proved
  - **结论** 望远镜只用同一步有限势差、统一常数及所用末值的有限下界，四项全域正则性均非代数必要条件；沿受检边势值仍必须非增，零端显式尾界另核。C419 积分自动绝对连续和严格增，准确 bψ 或 C401 普通逆给正内点 C¹，原积分却可严格凸或零端无有限导数；一般跳下界给内点折角。积分合同内可以另构凹、正内点 C¹ 的支付势，逐段支配且全窗总量至多四倍。一般势存在则不能如此保证：C452 同一完整 DD2 图有最小非负势、两步终止和 2t₀ 预算，却无任何有限非减、内点连续、凹或可微替代。有效的不规则势与无法规则化的存在障碍分别证明。
  - **证据** [RG1–RG3 的验收](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-potential-regularity-acceptance)、[PR1–PR3 的代数、积分和显式例](../topics/dd2/potential_regularity.md#dd2-potential-regularity)、[C452 完整构造和精确最小势](../topics/dd2/potential_regularity.md#dd2-potential-regularization-obstruction)、[PE1–PE4](../canonical/unified_ppa_joint_certificates.md#ujc-distance-potential-existence)、[C419](../../CLAIMS.md#c419)、[C452 身份](../../CLAIMS.md#c452)。
  - **复核** 三席先各做四项实际数学自检，独立重建代数与尾极限、积分正则性/凹化、完整结构反例，再逐式复读 PR1–PR6、RG1–RG3、C452 身份和 E764、F148、地图与清单。核准零成本补边门、局部预算、后复合的充分范围、F3 原逆与普通逆区别；凹 C¹ 替代的四倍界仅属全窗。三个积分例和稠密不规则势均核完整图、原目标及零端；C452 的唯一完整真残差、交错尺度、两步终止、归一最小性、右极限/非减/BV 排除及无法补统一 δ 均逐式成立。固定图势未授全数据类，正尺度严格与零驻定分开，正初值尾极限和缩窗边界已明确。无未关闭致命异议，C452 升为 derived-checked。

- [x] `S05.06` 是否允许非幂次、对数修正、振荡模函数？
  - **裁决** Proved
  - **结论** 允许，且无须先把原模变成幂函数或连续非减函数。原 Φ、原真残差 ψ、预设 φ 和派生 Θ 各按自己的合同使用。C451 原对数模给准确逆的全窗夹界与 β>1 的真实及指定统一类长度门；C424 的对数缺陷余量另属其可比类。原稠密非单调 ψ 直接得 b=t/3、有限势与认证目标，C428 signed 振荡由统一比例和步帽给有限长度。原数据许可不替代正性、严格吸收、原目标、覆盖留域和计算条件；包络可能丢积分/目标证书，最小前缀保上确界的范围及势凹化另核。
  - **证据** [NG1–NG5](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-nonpower-gauge-acceptance)、[C451 与 LG.e15a–b](../topics/dd2/nonpower_rates.md#dd2-log-half-order)、[IP1–IP2](../canonical/dd2_function_hypotheses.md#fh-irregular-psi-potential)、[C428](../canonical/dd2_function_hypotheses.md#fh-oscillatory-phi-example)、[C424](../canonical/dd2_power_defect_finite_length.md#dd2-vanishing-budget)、[IC1–IC6](../canonical/dd2_function_hypotheses.md#fh-integral-computation)。
  - **复核** 三席先各完成四项实际自检，分别独立重建对数完整模型、原非单调残差域及包络范围，再逐式复读 NG1–NG5、LG.e15a–b、C451 身份、F148、地图和本答卷。准确 χ 与比较 w、β=1 等号、两图全部纤维及各自零集、C424 小窗/三角/目标均核准。原下确界取到、含零域及零前缀、实际目标、严格 δ 与全窗积分推出支付已明确；零驻定、覆盖和位置预算独立。C428 全部前像及逐尺度锐性不授同图，负支吸收等界与几何长度分开；NG5 全域主函数、严格逆和 C420 完整见证核原目标损失，前缀数值/端点/整窗及势凹化区别成立。发现的字面转义和推导前提表述已修正复读，无未关闭实质异议。

- [x] `S05.07` 是否可以弱化当前的可积性假设？
  - **裁决** Proved
  - **结论** 必须分对象：原 F3 的非增可积主函数、直接积分及共同普通逆窗的和函数逆积分同敛散，删包络写法不是实质可积性弱化。C453 保原 F1 和原逆域不变，以 P 与 q 的混合势真正删除 F2；完整连续剪切满足 F1/F3 而无 F2，原 P 单独不能支付。C454 对任意含零原域 ψ、正准确 bψ 的零缺陷完整统一类证明积分充要，并扩至保严格吸收的固定非正下界；不能在这些同类中允许原积分发散。正锚、更强目标、固定图或附加结构可避开该必要性；C424 放宽的是统一耗散余量，不是基准积分。各目标、全图与局部预算保各自合同。
  - **证据** [WI1–WI5](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-integrability-weakening-acceptance)、[FI1–FI2 的准确等价](../topics/dd2/original_f_conditions.md#dd2-original-integrability-equivalence)、[C453 完整证明与剪切](../topics/dd2/original_f_conditions.md#dd2-original-f1-without-f2)、[C454 原域与完整壳链](../topics/dd2/irregular_zero_defect_length.md#dd2-irregular-zero-defect-length)、[稀疏模及范围](../topics/dd2/irregular_zero_defect_length.md#dd2-irregular-length-scope)、[NI1–NI5](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-integral-necessity-acceptance)、[C453](../../CLAIMS.md#c453)、[C454](../../CLAIMS.md#c454)。
  - **复核** 三席各先完成四项实际数学自检，再独立攻击原 F3 等价、F1 三分支新支付及原非单调模必要性；逐式复读 FI1–FI24、IZ1–IZ20、WI1–WI5、C453/C454 身份、E765–E766、地图与本答卷。原逆仅需 R/2 评价范围，先降距再评价 q(a)，零端主函数可无有限零值，共同小窗比较与完整窗预算分开。剪切的完整同胚、真实残差、原目标、尾常数和 P/吸收失败均核准。好壳移位与剔项、原域近极小、各输出唯一或桥/辅助双前像、首壳辅助、闭图及精确零集、同图真实发散和任意小坏初点逐项成立；不授全部选择失败。固定非正吸收、原目标资格、稀疏点值积分反例和正锚/C424 边界均保范围。发现的零点括号和全类措辞已修复复读；历史原式只核现存转录并独立证明，无未关闭实质异议。两新身份升为 derived-checked。
- [x] `S05.08` 是否存在具有有限长度、却不满足当前候选势函数判据的例子？
  - **裁决** Proved
  - **结论** 存在，且至少五层须分开。松模的恒等算子已有例；C456 在精确原幂模、全域连续单值和凸近端中仍使所有正可测有效步下界积分发散，而实际尾长恰为 tₖ。C453 的指定 P 与和函数逆积分有限却不能支付实际步，混合势有效。C457 的原锚、原模和最大目标按尺度都精确，所有真实轨道由角度状态预算支付，却无任何有限非负或共同下有界距离势；C278 则另排除全部有限实值距离势。完整同图、零尺度、原目标及真实续接各自核验，固定好图不推翻 C420/C454 的统一类必要性。
  - **证据** [FC1–FC5 的五层判别](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-finite-length-candidate-failures)、[C456 完整双图及凸最小化证明](../topics/dd2/finite_length_countermodels.md#dd2-sharp-gauge-finite-length-pair)、[C457 连续角度图与势障碍](../topics/dd2/angular_length_obstruction.md#dd2-angular-length-obstruction)、[C453 实际剪切](../topics/dd2/original_f_conditions.md#dd2-f1-mixed-potential-example)、[C278 的 JP41–JP46a 完整图](../canonical/unified_ppa_joint_certificates.md#ujc-distance-state)、[路径势存在判据](../canonical/unified_ppa_joint_certificates.md#ujc-distance-potential-existence)、[C456 身份](../../CLAIMS.md#c456)、[C457 身份](../../CLAIMS.md#c457)。
  - **复核** 三席已先完成四项实际数学自检，再独立重构精确幂模、原 F 条件和距离势量词；已逐式复读 FG1–FG19、AG1–AG20 与 FC1–FC5。全域同胚、完整真残差、原目标、零驻定、径向精确长度和旋转真实发散均无数学异议；角接缝、状态势、最坏尺度伪链与无下界实值支付函数分开。三席又实际复读 C456/C457、E768/E769、README、STATE、F148、canonical、MASTER 与本四栏；原 F 条件、C453 仅指定积分差失败、C278 固定图原目标和全实值否定范围均核准。角零约定、最大目标强制角 π、局部取等范围和正可测下界量词已明确；所有非阻塞索引细节已修，无未关闭致命异议。两新身份升为 derived-checked。
- [x] `S05.09` 是否可以建立最佳或近最佳的尾部长度包络？
  - **裁决** Sharp
  - **结论** 可以，但须保实际状态、精确尺度、原数据类和距离边池四种对象。C458 证明零缺陷连续非减原模的准确最坏全尾由同一个完整旋转从每个尺度达到；可积窗的原积分证书至多四倍，线性常数准确，严格逆、w=o(t) 且 I_w(R)<∞ 时给最佳首项2。C461 在原零前缀趋零的一般 ψ 上直接得平方递推尾上确界，以完整有限图保原域逼近，不声称端点达到。C460 对恰匹配缺陷的非几何目标给 Z_A 与 Z_A+Lt 夹界及慢收缩首项。C459 三个完整闭图排除逐轨有限、逐状态有限、逐尺度有限和零端统一预算之间的错误升级。共同支付、首出边留域、全尾与有限前缀、可计算合同各保范围。
  - **证据** [TA1–TA6 的对象、最优式与边界](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-optimal-tail-acceptance)、[TV1–TV3 的状态值和认证截断](../topics/dd2/tail_envelopes.md#dd2-optimal-tail-values)、[C458 的平方降幅、完整旋转和常数](../topics/dd2/tail_envelopes.md#dd2-zero-defect-optimal-tail)、[无额外正则性的原积分首项](../topics/dd2/tail_envelopes.md#dd2-sublinear-step-optimal-tail)、[C461 的原域与完整逼近](../topics/dd2/raw_tail_envelope.md#dd2-raw-gauge-optimal-tail)、[C460 匹配预算](../topics/dd2/tail_envelopes.md#dd2-matched-target-optimal-tail)、[C459 的三种完整图](../topics/dd2/tail_quantifier_obstructions.md#dd2-tail-quantifier-obstructions)、[精确身份](../../CLAIMS.md#c458)。
  - **复核** 三席已先各完成四项实际数学自检，再独立重建真实前缀值与量词、原图锐性、连续及非单调原模的平方降幅证明。已逐式冷读 TV、ZT、MT、QF、RT 和 TA1–TA6：无排序的实际降幅、有限总额相减、无穷非负换序、平台全部前像、非 AC 逆积分换元、辅助输入碰撞/窗外纤维及三种终止图均核准。原目标先认证、全尾不等于 N 步最优、匹配预算的可和性与加性误差已分清。三席又逐源复读实际四卡、E770–E773、README 导航及三条文件地图、STATE、F148、MASTER、canonical、core/nonpower 回链与本四栏。可续接只是状态值相等的充分条件、首出边的尺度域、近最佳及首项的可积窗、C460 可和性合取、C461 非减桥和主/辅助完整纤维均核准。相邻段落的定义与范围已校准，未使用外部优先权或数值试验作证明；无未关闭实质异议。C458–C461 升为 derived-checked。
- [x] `S05.10` 有没有不使用这类势函数、却能得到更强结论的证明机制？
  - **裁决** Proved
  - **结论** 有，须分指定积分、全部下有界距离势和全部状态势。平方降幅保同原数据可改指定积分常数，但C458/C461精确最优尾不能再降；C457/C278原生角度或位置给距离投影不能支付的真实有限尾。C463在有限维凸完整近端和非空完整极小集下给无误差界的尾界2C_n t_k，Hilbert凸二次反例阻止删除维数。C464在有限维、固定λ、x⁰∈dom f下，对proper-lsc下有界函数的全部全局极小近端选择轨道，以前驱比较自动补H3；该轨若有一个凹型KL聚点，再锁域得有限长与近端固定点；不要求域连续，不转授全部驻点resolvent或指定子目标。全锚Fejér加距离趋零仅保证点收敛，不能自动给长度。
  - **证据** [AM1–AM6的对象、比较和边界](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-alternative-mechanisms-acceptance)、[C463的SC1–SC5完整凸近端与维数反例](../topics/common_structure/compensation_methods_2.md#self-contracted-tail-boundary)、[C464的EK1–EK10自动H3与KL留域](../canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#exact-prox-kl-value-bridge)、[原状态最小支付](../topics/dd2/tail_envelopes.md#dd2-optimal-tail-values)、[角状态障碍](../topics/dd2/angular_length_obstruction.md#dd2-angular-length-obstruction)、[精确身份](../../CLAIMS.md#c463)、[一手位置](../LITERATURE.md#lit-dd2-alternative-length)。
  - **复核** 三席均先完成四项实际数学自检，再独立重建同数据最优限制、凸未来点几何及KL全局比较桥；已逐式冷读AM1–AM6、SC1–SC5、EK1–EK10及全部11源登记。原目标与真模、准确全尾与有限逼近、真实角状态与尺度伪链、阶梯总变差、Hilbert完整最小化和分块发散均核准。H3由前驱全局比较自证，KL先含首出步锁球再求和；新增真实驻点二周期区分定理不适用与结论为假。候选的统计范围、凹型KL聚点、指定目标识别、原设计导航及同维比较均已收紧。一手定理和PDF定位已核，无未关闭实质异议。远端并行C462/E774完整保留，本项两身份顺延C463/C464、E775/E776，数学身份未变。
- [x] `S05.F1` 定位作者原稿 F1 的精确版本并独立核验它如何吸收缺陷。
  - **裁决** Proved
  - **结论** 已定位509行原稿的登记指纹及d32b3f2中可读的精确存录版：原χ(u)=λψ⁻¹(u)，F1为D(t)≤χ(t/2)²/4。本轮未取得原附件字节，不声称逐字鉴定。令q(t)=χ(t/2)，在原严格增分支及q(t)≤t/2的窗口，用同一完整真残差先证s≥q，再由同锚能量得t²−a²≥s²/2。F3不参与此吸收。没有窗口前件时F1只在高输出分支直接吸收；低输出分支虽降距，C453完整剪切却使真实净余量比趋零。原1/4系数、参数、半尺度、零输入、原目标及覆盖留域均分别核，未把和函数逆或后续混合势改称原F1。
  - **证据** [原式身份、历史对象和F1A](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-f1-source-and-absorption)、[FA1–FA9完整原域证明与边界](../topics/dd2/original_f_conditions.md#dd2-original-f1-absorption)、[core来源记录](../topics/dd2/core.md#dd2-source)、[C453完整剪切](../topics/dd2/original_f_conditions.md#dd2-f1-mixed-potential-example)。
  - **复核** 三席均先完成四项实际数学自检，再独立重建原残差阈值、两分支、能量因子和剪切真实降幅；实际冷读全部八处正文与登记，另对读e554/d32两个Git对象。局部逆域及和值域、距离1-Lipschitz与同锚能量的不同来源、原完整纤维、窗口的使用、零输入/零输出、共同预设目标及真实最小缺陷均核准。源记录、现存转录与本轮推导分层，未将原件未取得改成数学反证，亦未声称原字节鉴定。无未关闭实质异议；仅签S05.F1，后续F2/F3/望远镜不预签。
- [x] `S05.F2` 定位作者原稿 F2 的精确版本并独立核验逆模条件及其作用。
  - **裁决** Proved
  - **结论** 现存Git转录的原F2是b_inv(u)=λψ⁻¹(u)=o(u)，普通逆定义在原零点连续严格增分支；来源层级沿用S05.F1，未新称原件字节鉴定。固定λ下它等价ψ(r)/r→∞和q(t)=b_inv(t/2)=o(t)，从而缩窗取得q≤t/2；实际窗口只需对应原分支ψ(r)≥λr，严格更弱。原组合在此窗先用真实ρ证s≥q，再用F1吸收，零/目标/覆盖等不由F2补足。两个逆的小o性质虽等价，点态渐近等价却被连续严格增插值反例否定。线性完整近端、C453剪切和C456旋转分别核F2非必要、该剪切删窗口仍有限长且指定原P不支付、F1+F2不保有限长；原模强弱、局部像及新位置预算均分开。
  - **证据** [F2A–F2B及来源与范围](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-f2-inverse-role-acceptance)、[FB1–FB8精确逆域、反例和完整边界](../topics/dd2/original_f_conditions.md#dd2-original-f2-role)、[原F1先步下界后吸收](../topics/dd2/original_f_conditions.md#dd2-original-f1-absorption)、[C453混合支付](../topics/dd2/original_f_conditions.md#dd2-original-f1-without-f2)、[C456完整旋转](../topics/dd2/finite_length_countermodels.md#dd2-sharp-gauge-finite-length-pair)。
  - **复核** 三席均先完成四项实际数学自检，独立重建逆模双向换元、窗口与两个逆的范围及反例；已逐源冷读FB1–FB8、F2A–F2B和全部七处正文与登记，并对读历史Git对象、C453、C456和C458。普通逆的值域、和函数的像、固定参数、零端双向换元、非严格窗口、插值反例节点及三完整模型均核准；没有把小o性质等价升级成点态渐近，没有把所选宽误差界误称强正则。新势的位置预算和来源层级保留，无未关闭实质异议；仅签S05.F2。
- [x] `S05.F3` 定位作者原稿 F3 的精确版本并独立核验被积函数和单调上包络条件。
  - **裁决** Proved
  - **结论** 可恢复Git转录的原F3为g(t)=t/[λψ⁻¹(t/2)]≤bar g(t)，存在同一正点有限非增主函数且零端可积；普通逆分支、半尺度、固定λ及原件未重新取得的来源界限均保留。原q非减使F3、P可积及最小非增上界可积等价，不使用F2；最小上界有准确两倍整窗比较，原连续q还使其积分正窗C¹、全窗AC、严格增凹。合法共同逆域内与和函数逆积分同敛散，不声称点态渐近。原g非增、主函数零点有限、固定大窗主函数逐尾常数均不是可随意加上的结论；连续尖峰说明删q保序会破等价。纯函数界与C456固定图长度边界各保范围。
  - **证据** [F3A–F3C及来源范围](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-f3-majorant-acceptance)、[FC1–FC5原式与边界](../topics/dd2/original_f_conditions.md#dd2-original-f3-role)、[FI1–FI2（式FI1–FI6，含FI3a）最小主函数与逆积分证明](../topics/dd2/original_f_conditions.md#dd2-original-integrability-equivalence)、[C456同模完整长度分离](../topics/dd2/finite_length_countermodels.md#dd2-sharp-gauge-finite-length-pair)。
  - **复核** 三席均先完成四项实际数学自检，独立重构原式量词、Tonelli支配、最小主函数与逆域比较；已逐源冷读FC1–FC5、FI1–FI6/FI3a、F3A–F3C及全部七处正文与登记，复对历史Git对象、PR4a–PR4b和C456完整模型。半尺度因子、正点有限与零端、整窗两倍锐性及四倍构造的不同对象、连续尾最大、差分而非点态支配均核准。三类纯函数反例的导数、端点、支撑、面积与发散已独立复算，C456限定任一正初距且零输入驻定。来源层级及函数/轨道范围未升级，无未关闭实质异议；仅签S05.F3。
- [x] `S05.TELESCOPE` 独立重构原 F1–F3 对应的同一步长度势、望远镜求和与局部留域，逐项注明可以省去的条件。
  - **裁决** Proved
  - **结论** 保可追溯原F1–F3、原普通逆与完整真残差，直接重构B=4P或4G：先以反证锁原残差域，证s≥q与a<t，再得s≤B(t)−B(a)。含首拟出界步的有限前缀先留域再调用覆盖，随后分证距离归零、有限长、Hilbert强极限及S∩U识别。原严格支付使非严格初始预算亦可按第一边余量处理；全窗覆盖加逐边最近锚可在另版本替代U内目标闭性，不能用沿途覆盖偷换。F2可换实际窗或共同线性q帽（新系数）；完全删帽的C453需自己预算。F3主函数与P可积等价，φ正则/和函数逆/全域ψ正则/图闭/残差取到均非本证明所需，但原目标、真实纤维、零驻定与可续留域前件各自保留。完整模型分别核删零、删吸收、首出域、边界限点和限点缺覆盖。
  - **证据** [TEL1–TEL2与分层验收](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-original-telescope-acceptance)、[FT1–FT15逐边、前缀、删项表及实际边界](../topics/dd2/original_f_conditions.md#dd2-original-telescope)、[原组合来源及旧中转路线](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-original-f1-f3)、[C453替代势合同](../topics/dd2/original_f_conditions.md#dd2-original-f1-without-f2)、[完整临界旋转](../canonical/dd2_function_hypotheses.md#fh-length-boundaries)。
  - **复核** 三席均先完成四项实际数学自检，独立重建支付、前缀、删项和完整边界；已逐源冷读FT1–FT15、TEL1–TEL2、旧§5.1中转回链及全部七处正文与登记，并复对历史Git对象、E0/Hilbert范围、C453、C456和临界旋转/零交换源。已纠正把全部ρ预放局部分支的错误推理；同锚、先a<t再评价势、P/G不同保序路径、首出边覆盖顺序、零/终止步和距离/点/位置三层分别核准。预算等号的第一边余量、相对闭性及局部零识别替代、K帽的新系数与预算均独立验算；五组实际边界保完整纤维、允许子图和指定目标的准确量词。无未关闭实质异议；仅签本项，S06不预签。

## §6 幂次情形是否已经完整分类？

- [x] `S06.01` `q>1`、`q=1`、`0<q<1` 的机制有什么本质区别？
  - **裁决** Proved
  - **结论** q是所选Hölder幂指数，不是原位移函数。非降输出所需\(u=\lambda K^{-1/q}t^{1/q}\)在规定Φ=−D≤0的自由闭目标类把准确非降门统一成max{u²/2,u(u−t)}：q<1零端走能量支，q=1由h=K/λ在1/2处换支，q>1走近锚步帽支。所有边χΣ下界另有三种尺度，不能当实际步等价。纯幂好门下q<1用平方净耗散，该统一积分证书在q>1/2给正幂凹势；q=1用DD1共同余量和线性步帽；q>1用B_D上帽、强输出模和t^β步尾，非临界可证点/距充分Q阶，而正缺陷临界仅保线性距离及几何尾。新完整好临界链实际距比r、点比r^(1/q)>0，全部图边保同幂数据和预设κ认证。M=0、signed正锚、更强目标、固定图和一般非幂模各保范围；q≤1/2的距离结论须先保证轨道合法续接。
  - **证据** [PM.A1及机制验收](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-power-regime-acceptance)、[PM1–PM8统一几何与轨道合同](../canonical/dd2_power_defect_finite_length.md#dd2-power-regime-mechanisms)、[PM9–PM12完整好侧线性链](../canonical/dd2_power_defect_finite_length.md#dd2-superlinear-critical-linear-chain)、[C399原目标及凹势](../canonical/dd2_power_defect_finite_length.md#dd2-power-explicit-rates)、[DD1完整临界图](../topics/dd2/dd1_recovery.md#dd1-critical-full-operators)、[C416身份及支持见证](../../CLAIMS.md#c416)。
  - **复核** 三席均先完成四项实际数学自检，再独立重构并逐源冷读PM1–PM12、PM.A1、C416原身份及两项支持登记、F145和全部八处实际正文与地图。复算两支非降门、φ=0根护栏、DD1临界函数、q→1的尺度次序、低q合法续接及M=0例外；重查临界链所有锚、全部前像、图闭性、精确零集、全覆盖、预设κ与图级r，并独立核非临界点Q桥及首出步尾预算。已修下界/实步、逐边/比例、固定图/统一类和链后缀量词；无未关闭实质异议。仅签S06.01，不预签端点、锐常数或最优率。
- [x] `S06.02` `q>1/2` 是否为有限长度的真正临界范围？
  - **裁决** Sharp
  - **结论** 是准确统一类的严格端点：固定任意K、λ、R，原Φ=0与纯幂ψ=Kρ^q，含二维、闭目标、完整真残差、同一最近输入锚及全距离窗覆盖时，全部对象的全部轨道有限长当且仅当q>1/2。准确积分和实际全域旋转分别证正反两侧；半阶步渐近于1/(ck)，更低幂步指数小于1，任意正初值无限长而点趋零。各负幂好门保对应长度预算，低幂坏例另以已认证的φ_D匹配原预算，不能沿用较紧φ₀认证。固定图无此必要性：同精确模径向凸近端的尾恰为t；一维任意闭S的非负锚本身就迫s=t−a。正锚、已认证的更强目标和非幂对数修正保各自范围；裸q>1/2在一般DD2仍不充分。
  - **证据** [PL.A1及范围验收](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-power-length-threshold-acceptance)、[PL1–PL14精确积分、完整双图与预设目标](../canonical/dd2_power_defect_finite_length.md#dd2-power-length-threshold)、[PL15一维任意闭目标](../canonical/dd2_power_defect_finite_length.md#dd2-one-dimensional-nonnegative-length)、[C420原充要范围与目标接口](../canonical/dd2_function_hypotheses.md#fh-zero-defect-target-integral)、[C456原精确模配对](../topics/dd2/finite_length_countermodels.md#dd2-sharp-gauge-finite-length-pair)、[C451非幂边界](../topics/dd2/nonpower_rates.md#dd2-log-half-order)。
  - **复核** 三席均先完成四项实际数学自检，独立重构正面积分/留域、完整反向/纤维与量词边界，再逐源冷读PL1–PL15、PL.A1、C420两支持卡、F148及全部八处实际正文/地图/四栏。复算Tonelli准确系数、首出步预算、q=1及q>1独立好门、旋转全部前像与每残差取等、νc²/2实际渐近、径向全局凸近端、φ_D认证及原φ₀的Sigma=0反向障碍；一维任意闭S等式、正锚非空例、零输入、无覆盖和无误差界各范围逐项核准。已修严格号的零尺度、全域反解与目标窗、渐近与等号及固定图/统一类误读；无未关闭实质异议。仅签S06.02，S06.03及后续不预签。

- [x] `S06.03` `q=1/2` 的反例是否满足全部算子与近端量词？
  - **裁决** Proved
  - **结论** 是：固定原F(y)=‖y‖Qy、H=U=Vψ=R²、λ=K=1、S={0}、Φ=D=0、ψ=√ρ，直接解a²+a⁴=t²并代回唯一完整近端；无选支、额外纤维或远根。全部输出ρ=s=a²，原模每个可达残差取等，唯一最近锚为0；先指定φ=T₂⁻¹再由原数据统一认证，本图逐步达到，任意距离R窗覆盖且不变。每个非零初值都有HE8调和下界，点趋0、s_k=ρ_k~1/k且平方步和=t₀²；零初值唯一驻定。原F1/F2通过而F3的4/t不积，比较尾亦发散，无统一κ；缺DD1的统一比例及DD2的可和前件，故没有反驳完整长度定理。更低幂仅局部松界，非负锚不等于全对单调。
  - **证据** [逐量词验收表](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-half-order-complete-acceptance)、[HE1–HE9原图反解及有限步证据](../canonical/dd2_power_defect_finite_length.md#dd2-half-order-complete-example)、[C456原同模配对](../topics/dd2/finite_length_countermodels.md#dd2-sharp-gauge-finite-length-pair)、[原F1–F3及支付合同](../topics/dd2/original_f_conditions.md#dd2-original-telescope)、[主定理A+B与可和前件](../topics/dd2/core.md#dd2-main-trajectory)。
  - **复核** 三席均先完成四项实际数学自检，独立反解原图、重建实际轨道并攻击预设目标/完整纤维/局部量词，再逐源冷读HE1–HE9、逐量词表、C399支持、F148及全部八处实际正文/地图/四栏。复算非负半径唯一、逆矩阵范数与代回、全部残差域、Sigma=0、每个方向/零输入/任意R、有限k倒数夹界、实际平方和及增量渐近；原F1–F3、C401积分和所有合法比较函数的不可和性分别核准。修复集合值近端与单值逆记号、输出残差索引、旋转/比较函数重名和邻节定义，明确旧低幂记录不属本次签收。无未关闭实质异议；仅签S06.03，不预签S06.04及后续。

- [x] `S06.04` `q<1/2` 是否存在更强的失败机制？
  - **裁决** Proved
  - **结论** 有。对任意0<q<1/2及K,λ,R>0，原Φ=0、全域ψ=Kρ^q及先认证的φ₀=T_c⁻¹合同下，完整连续剪切使任意正初距轨道沿仿射零线无界漂移；C465的另一连续完整图使所有正初距轨道有界却以零面内整圆为强聚点集。两个图全域唯一近端、完整真残差、全部输入/输出、零驻定和距离窗均已核，最高局部幂恰为q。实际步/残差/距离趋零且平方步可和，累计长度~常数乘N^((1−2q)/(2(1−q)))。半阶本已有这两种定性点失败，严格的新比较是半阶Φ0全类任意N步前缀至多O(logN)；剪切另有SF5精确有限前缀有界误差。闭凸S与有界性不够；全锚、一维非负锚、有限目标、有限维真凸全局prox的正面范围分别保留。原F3不成立，故未反驳完整DD1或DD2的可和轨道结论。
  - **证据** [四层范围与逐项证据](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-subhalf-strong-failures-acceptance)、[SF1–SF9完整剪切及半阶全类比较](../canonical/dd2_power_defect_finite_length.md#dd2-subhalf-strong-failures)、[C465的BC1–BC15全域圆族](../topics/dd2/relaxation.md#dd2-subhalf-bounded-circle)、[原半阶圆族C447-A](../topics/dd2/relaxation.md#dd2-bounded-circular-ppa)、[一维非负锚PL15](../canonical/dd2_power_defect_finite_length.md#dd2-power-length-threshold)。
  - **复核** 三席均先读原合同并完成四项实际自检，分别独立重构无界剪切、有界相位圈及半阶全类比较，再逐源冷读十处实际正文、身份、图边、地图和四栏。SF5有限前缀误差、SF8截尾二进块、完整逆与零面、正负初高、给定K/λ缩放、最高幂及首次相位越界逐式复算；修正早期弦长正弦绝对值、负高度表述、锚内积与锚位置混称、依初值圆心及直接破Fejér的阈值。E777仅以D01/D04定义为承重输入，C447保为构造先例而非合取前件；K有效不冒称最优。原F3/χ/比较尾与位置窗边界已分别核清，无未关闭实质异议；仅签S06.04，不预签后续。

- [x] `S06.05` `pq=2` 时的尖锐常数是什么？
  - **裁决** Sharp
  - **结论** 令c=λK^(−1/q)、L=K/λ。固定原Φ=−Mt^(2/q)、ψ=Kρ^q的含二维自由闭目标完整类，共同小窗所有正边严格下降的准确门是M<c²/2（0<q<1）、M<T(L)（q=1）、M<c²（q>1），T(L)=(1−L)/L²于L≤1/2，1/(2L²)于L≥1/2。严格侧q>1/2配各自覆盖/留域预算给全选择有限长与点收敛，q≤1/2只降距门仍不保证长度或点收敛。每个固定的等号/坏侧参数均有一个完整图，在其任意小尺度保有持续坏轨道；q>1的M=c²甚至超过精确尺度门，不能统称等号非增。若真正预设φγ=t−γt^(2/q−1)（q<1,γ>0），准确小窗条件为M+γ<c²/2；预设κt（q>1）则M<c²κ^(2/q)，两者等号失败且有完整原图证据。q=1的预设κ仍保M≤Σ_L(κ)及κ≥L/√(1+L²)。正向可用更强signedΦ；反向不转授固定图、指定目标几何或凸最小化子类，q→1与零端缩窗一般不交换（q↑1侧在L≥1/2时数值相同）。
  - **证据** [精确常数与量词验收](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-critical-power-constants-acceptance)、[CK1–CK10三支及指定曲线证明](../canonical/dd2_power_defect_finite_length.md#dd2-critical-power-constants)、[DD1每个坏系数的完整实际图](../topics/dd2/dd1_recovery.md#dd1-exact-supercritical-failure)、[C416同图全部坏尺度](../canonical/dd2_power_defect_finite_length.md#dd2-superlinear-power)、[原分段补偿](../topics/dd2/core.md#dd2-main-theorem)。
  - **复核** 三席先完成四项实际自检，分别冷启动重建次线性/线性/强幂瓶颈，再逐源核CK1–10、原D1K/C416/PL/SF、三条身份支持、失败路线及全部八处实际终稿和四栏。复算同锚双门、K/λ换参、L=1/2合锚、q→1极限例外、原signed步根和零输入；完整坏图每个参数、输出纤维/残差、局部EB与全域同胚、首出边预算及45/64位置窗均核。CK7负导数、CK8实际半径与同边取等、CK9次项、CK10两步终止独立核准；明确公式CK3的降距门与指定目标门不互换，跨参数各选一图、低半阶长度/点失败另有原证据。无未关闭实质异议；只签S06.05，不预签后续分区或最优率。

- [x] `S06.06` `pq>2` 是否能够进一步削弱？
  - **裁决** Proved
  - **结论** 能。原纯幂预算的自由闭目标完整类可将pq>2放宽到pq=2且M低于c²/2、T(K/λ)、c²三支常数；M=0时任何p。M>0的pq<2不能普遍加入，新C466在固定闭仿射零线、F处处非空、完整真界取等及全选择任意小位置盒不变下，使所有正初距轨道有界而恒距、恒正步、不收敛且无限长。q>1/2的好门结合相应覆盖/位置预算给有限长与点；q≤1/2即M=0或pq>2也没有这两种统一保证。若保原缺陷函数形状，还可用C424的明确子类：λ=K=1、1<m=1/q<2、先给严格增φ，w=H−H∘φ满足正性/上帽/同壳可比，D=(t^(2m)−w)/2；准确长度积分∫u^(m+1)/w。D/t^(2m)可趋1/2而有限长：幂余量门m+γ<2，临界对数门β>1。此为另一个有附加前件的函数分支，不把纯幂门变成非严格，不宣称任意signedD分类。预设φ仍先经原Σ认证；固定图的好坏不由所选幂标签反判。
  - **证据** [完整验收与范围](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-power-condition-weakening-acceptance)、[WR1–WR10参数与原目标接口](../canonical/dd2_power_defect_finite_length.md#dd2-power-condition-weakening)、[C466的AF1–AF7完整纤维与真实周期](../canonical/dd2_power_defect_finite_length.md#dd2-affine-subcritical-cycle)、[C424原余量充要与实际图](../canonical/dd2_power_defect_finite_length.md#dd2-vanishing-budget)、[D1S11准确单项常数仍非固定图必要](../topics/dd2/dd1_recovery.md#dd1-pointwise-strict-boundaries)。
  - **复核** 三席先独立重构，再复读九处实际正文/登记、E778与四栏；核准三支严格系数、M=0和q≤半阶边界，WR3连续严格增目标/同壳可比/全空间完整覆盖、WR6首出边支付与幂/对数反向。AF1–AF7的全部前像、处处非空原纤维、精确q/K、0<p<2/q、全选择小盒不变和确有二周期逐式核准；全选择不收敛未改称全部周期。D1S11最小单项常数与有界残差换幂均另核，必要性不转授更强固定Φ、紧目标或受限图类。无未关闭实质异议；只签S06.06及C466，不预签下一项。

- [x] `S06.07` 是否存在使当前指数条件成为必要条件的明确算子子类？
  - **裁决** Proved
  - **结论** 存在。C468固定同一H=R²×R²、S=R²×{0}，只取F连续单值、完整I+λF全域同胚的结构类，子类对任意预算非空。先选与M无关的严格连续非减φ*，再按∀M>0∀R>0∃r(M,R)∀认证F排序，准确共同降距门为pq>2；相同量词的实际有限长并点收敛门为pq>2且q>1/2。半径依M但不依F；反向在一个认证R₀内保同图任意小失败。C467把q>1坏侧加强为连续单值原图、唯一完整近端对合、全域真EB和任意小位置窗内真实二周期。固定M仍允许临界好系数与M=0，不能删∀M；单点q>1则任意p>0可由真实s≤t+a得有限长，无须乘积门。各坏图及低半阶长度图保原完整真残差/覆盖，长度反向在好乘积区还保已认证的同一φ*；不把固定图或更紧目标据此反判。
  - **证据** [完整范围验收](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-power-necessary-subclasses-acceptance)、[C468/SN1–SN10的双向与单点证明](../canonical/dd2_power_defect_finite_length.md#dd2-power-necessary-subclasses)、[C467/CI1–CI8完整连续图](../canonical/dd2_power_defect_finite_length.md#dd2-affine-continuous-involution)、[PL7–PL14真模匹配有限/无限长度](../canonical/dd2_power_defect_finite_length.md#dd2-power-length-threshold)、[CK8精确临界好图](../canonical/dd2_power_defect_finite_length.md#dd2-critical-power-constants)。
  - **复核** 三席先独立重构后逐读九处实际正文/登记、图边与四栏；CI1–8的正部延拓、完整唯一原根、真ρ、K最小/最高q、全部零输入及同图不变位置窗均核准。SN3先∃预设φ*再∀M∀R∃r∀F、一个R₀反证和三支先目标后预算、半阶实际级数逐式通过；固定M用WR1共同保证，CK8另作固定图证据，未混用。单点旁支的B_D→0、真正s≤t+a、含首出边支付及线性尾常数独立复算；E780补C430承重，C401只正侧，PL反向保全纤维而非凭积分发散。无未关闭实质异议；只签S06.07/C467/C468，未预签下一项。

- [x] `S06.08` 在 `p,q` 固定时，能否刻画最优收敛速率？
  - **裁决** Sharp
  - **结论** 能，须固定M、K、λ、原Φ=−Mt^p、ψ=Kρ^q及自由闭目标完整类。C469给最坏一步M_D，C470给准确尾W=Σc[M_D^(j+1)]^(1/q)；对每个初距，一个完整图的同一轨道在全部k同时达到距离M_D^k和有限侧点/尾W(M_D^k)，并保原认证φ。好门内q<1距离最佳指数q/[2(1−q)]，1/2<q<1点/尾指数(2q−1)/[2(1−q)]及RT精确常数；q≤1/2无共同点或长度保证。q1三量的准确R底数κ*，距离/尾Q比κ*；q>1非临界Q阶ω=qβ，距离系数h b*^q、点/尾系数b*h^β；正缺陷好临界τ=sqrtM/c，距离R底数τ^q，点/尾R底数τ。C471另核临界点Q锐门τ<1/3、τ<1/2时最佳limsup比τ/(1−2τ)，并给q1连续完整图反驳一概R→Q。坏门没有共同趋零率；必要性不转授固定图、指定目标几何、连续单值子类或更紧额外φ。
  - **证据** [完整速率合同与裁决](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-power-optimal-rates-acceptance)、[C469的GR1–GR8完整逐步实现](../topics/dd2/power_rates.md#power-greedy-realization)、[C470的WT1–WT6精确尾及首出预算](../topics/dd2/power_rates.md#power-exact-tail)、[RT1–RT8全部准确率](../topics/dd2/power_rates.md#power-sharp-rates)、[C471的QB1–QB8点Q边界](../topics/dd2/power_rates.md#power-point-q-boundaries)。
  - **复核** 三席先完成实际四项自检并独立重构，再逐读OR1–QB8、三卡、E781–E783和全部九处实际终稿/四栏。核准两支全部候选锚最近性、完整F/J闭性/纤维/零/全距窗、每初距一个图同时全部k取等；WT2人工补零正部和与含首出边支付、BR分支及可和相对修正、RT全部准确常数逐式通过。QB3稀疏变号全锚距离、跨图无界系数、q1全域逆/原φ=.99与27/305复算通过。提交前补自足两严格门、统一首项支配及有限W/低半阶范围，三席再次核准；无未关闭实质异议，只签S06.08/C469–C471，未预签后续。

- [x] `S06.09` 是否能够构造达到速率上界的算子？
  - **裁决** Sharp
  - **结论** 能。固定S06.08的原纯幂数据好门及自由闭目标完整类，C469对每个小正初距构造一个完整闭F和同一无限轨道，全部k精确达到距离M_D^k；q>1/2还同时达到真实尾/点W(M_D^k)及RT所有已声明最佳常数、Q阶和R底数。FX1–FX2将S上全部投影原值、正链唯一值、其余空值逐点列出，反代穷尽所有近端根；真残差、精确零集、全域近端覆盖、零驻定、全部选择的原数据及距离窗均保持。图可依t₀，不能每步换图，也不宣称∃F∀连续初距。坏参数仅凭原Φ/ψ有真实恒距图、无共同趋零率；低半阶好门达到距离率而点逃逸/长度∞；强幂好临界最佳点Q比另由C471变号链达到，无有限共同系数处用一族图。原认证φ不改名，局部有限W仍先用严格预算排首出；反向不转授指定S/连续单值等额外类。旧PR剪切保指数身份；严格低L步帽的旧能量等号措辞修正为正能量余量，不改旧命题。
  - **证据** [逐区构造验收](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-power-rate-attainment-acceptance)、[GR2–GR8同图全轨](../topics/dd2/power_rates.md#power-greedy-realization)、[FX1–FX2全部原纤维与近端根](../topics/dd2/power_rates.md#power-complete-fibers)、[RT1–RT8实际速率常数](../topics/dd2/power_rates.md#power-sharp-rates)、[QB2–QB5点Q取等](../topics/dd2/power_rates.md#power-point-q-boundaries)、[旧PR完整剪切](../canonical/dd2_power_defect_finite_length.md#dd2-sublinear-power-rates)。
  - **复核** 新三席先做实际四项自检，独立重构锚链/图/真实率，再逐读十处实际终稿、身份支持、E781和四栏。FX完整半空间纤维反代、S外唯一链值/空值、闭图线性同胚、全部原根与选择逐式通过；GR5不依D/s单调的相邻距离比较、有限积点/逃逸、预设φ、严格首出及零输入分别核准。RT全部常数与Q/R、同初距同图∀k、QB另一变号图/跨图系数边界及旧PR仅指数均独立复算；低L锚距能量等号和真实a余量同时写清，L1–6/C413身份不变。无未关闭实质异议；只签S06.09，不预签后续。

- [x] `S06.10` 是否能够从一般函数判据直接恢复幂次分类，而不是分别重复证明？
  - **裁决** Equivalent / Recovered
  - **结论** 能，须保原预设φ。GF3从一般Σ直接给原目标的两预算，GF6的D<max{g(t)²/2,g(t)[g(t)−t]}代纯幂即恢复M0、pq>2及三种好临界系数。新增C472固定连续非减D和全域连续严格可逆原ψ，以H*=min{B²−t²+µ²,2D}的单调性给任意混支的准确W=Σg(µ^(j+1))及同一步s+W(a)≤W(t)；同一完整图实现全部k取等/无限长反向。再代BR标量渐近，统一恢复q>1/2有限长门与全部已声明准确距离/点/尾包络，无需分别重证各幂区长度。点Q抵消另C471；原目标各端点另GF3，强结构类反向另C468。C401/C419默认吸收、C420含平台零缺陷、原F1–F3与粗B复合和各保原范围，不以一个较窄积分证书冒称完整DD2。
  - **证据** [本项完整裁决](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-functional-power-recovery-acceptance)、[GF1–GF6原目标反演](../topics/dd2/functional_power_recovery.md#functional-power-target)、[GT1–GT8一般混支全尾及完整原图](../topics/dd2/functional_power_recovery.md#general-monotone-defect-exact-tail)、[PC1–PC4直接幂次恢复](../topics/dd2/functional_power_recovery.md#functional-power-classification)、[CB1–CB2原证书范围](../topics/dd2/functional_power_recovery.md#functional-power-certificate-boundaries)、[C472身份](../../CLAIMS.md#c472)。
  - **复核** 三席先做实际四项自检并独立重构，随后逐读十一处实际GF–CB正文、C472、E784、地图、旧文桥与四栏。GF3预算/原逆端点、H*单调配对支付、W同敛散及零/∞端、含首出边严格预算、全部原纤维/近端根和每初距同图全k取等逐式通过；GT8同轨无限换支复算。PC原目标下阶、固定M与逐M缩窗、BR标量非循环、点Q/R、C419默认交点/C420平台及原F1–F3和粗B范围均核准。无未关闭实质异议；只签S06.10/C472，不预签S06.ABOVE及后续。

- [x] `S06.ABOVE` 针对原协议的幂次误差界，在 \(pq>2\) 区域按 \(q\) 分区验收距离、点与有限长度结论。
  - **裁决** Sharp
  - **结论** 固定原协议Φ≥−Mt^p、a≤Kρ^q及pq>2，统一缩窗后全部受检正边严格降距，完整合法无限轨道距离趋0；更紧预设φ仍须单独认证。0<q<1可先给φ=t−γt^(2/q−1)、0<γ<c²/2：距离最佳阶q/[2(1−q)]，仅q>1/2有统一点/长度，W~2t^(2−1/q)/[(2−1/q)c]。q1给统一κ与有限长，准确三量R底数κ₀=L/√(1+L²)，点Q不一概提升。q>1给ω=qβ>1的距离/点/尾Q阶，β=1于M0或p≥2，β=p/2于M>0、2/q<p<2，准确W~b_*t^β。低半阶有完整连续单值、固定仿射零集的实际剪切点逃逸/长度∞，亦有单点旋转点趋0但无限长；故pq>2不单独保证点/长度。原下界含0才自动驻定；局部全选择续接先用有限支付严格排首出，低半阶需另有留域。更强Φ保充分性，最坏性属Φ=−D自由完整类；M0的p标签退出，不预签其他指数区。
  - **证据** [本项逐区裁决](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-power-supercritical-acceptance)、[AB1–AB9显式小窗/同一步支付/完整反例](../canonical/dd2_power_defect_finite_length.md#dd2-power-supercritical-classification)、[C470准确率](../topics/dd2/power_rates.md#power-sharp-rates)、[C472混支准确尾](../topics/dd2/functional_power_recovery.md#general-monotone-defect-exact-tail)、[完整原纤维与所有近端根](../topics/dd2/power_rates.md#power-complete-fibers)。
  - **复核** 新三席先完成真实四自检、独立重构，再逐读六处实际AB正文、审计、四栏、C470支持、README及STATE，并回核BR/RT/QB、GT及PL/PR/SF完整原图。θδ小窗/原φ、δs²与凹幂支付、准确W和有限窗P的常数差别、q1可和相对修正及点R/Q、强幂β三支和真实步Q逐式核准。AB9完整逆、两符号锚积、全部真ρ/距离窗和实际水平发散，以及单点旋转点/长分离均复算；E0允许𝒥/全J、零初值、原R、signed正向及严格首出后覆盖已核。无未关闭实质异议，只签S06.ABOVE，不预签后续。

- [x] `S06.CRITICAL` 在 \(pq=2\) 区域逐分支证明临界常数、严格侧和等号侧的结论与构造。
  - **裁决** Sharp
  - **结论** 固定p=2/q，c=λK^(−1/q)、L=K/λ、α=2−1/q、τ=√M/c；反向取含二维的自由闭目标完整类。准确逐尺度非降门Δ=max{c²t^(2/q)/2,c²t^(2/q)−ct^(1+1/q)}给三种共同严格系数：q<1的M<c²/2、q1的M<T(L)、q>1的M<c²。前两种名义等号仍a≤t却有完整恒距轨道；强幂名义等号已超Δ，连a≤t也不普遍保。严格侧q<1仅q>1/2有统一点/有限长，W~ct^α/[α(c²/2−M)]；q1的µ=κ_Mt、W=κ_Mt/[L(1−κ_M)]准确；强幂M>0的距离R底数τ^q、点/尾R底数τ及W~√M t^(1/q)/(1−τ)，点Q另需τ<1/3。强幂M0转为Q阶q、W~t。预设φ的次线性/强幂常数等号均因下阶失败，线性Σ_L预算等号允许。CK6/D1K/C416给每个临界或越界M的一个固定完整坏图及任意小不变窗；C467另保强幂固定仿射与连续单值对合。原Φ≥−D只正向、反向按Φ=−D明示类；全部正面含零、覆盖及严格首出预算，低半阶须另保合法续接/留域。坏参数不反判每个固定图，C444临界两步终止保留。
  - **证据** [本项完整裁决](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-power-critical-acceptance)、[CT1–CT5临界逐区合同](../canonical/dd2_power_defect_finite_length.md#dd2-power-critical-classification)、[CK1–CK10端点与原目标](../canonical/dd2_power_defect_finite_length.md#dd2-critical-power-constants)、[D1K6–D1K8线性全M完整失败](../topics/dd2/dd1_recovery.md#dd1-exact-supercritical-failure)、[C416强幂完整周期](../canonical/dd2_power_defect_finite_length.md#dd2-superlinear-power)、[C467连续完整对合](../canonical/dd2_power_defect_finite_length.md#dd2-affine-continuous-involution)、[C470/C471准确率与点Q](../topics/dd2/power_rates.md#power-sharp-rates)。
  - **复核** 新三席先完成真实四自检和独立重构，再逐读六处实际CT/审计/四栏/C416/地图/状态，并回核CK、D1K、C416/CI、BR/RT/QB、GT及AB9/PL7/C444。Δ两支、强幂名义等号的显式完整扩张、各M的最小实际缺陷或有效预算、全部原根/真ρ/零/同图不变窗逐式核准。γ*与W首项、线性两支准确κ/W、τ的距离R与点尾R、点Q锐门和跨图无界系数、M0切支均复算；原φ的两负下阶/线性闭端、signed正向、含二维反向、允许𝒥/全J、首出前缀及固定M/全M量词相互一致。最新范围/符号/扩张补丁三席复读通过，无未关闭实质异议，只签S06.CRITICAL。

- [x] `S06.BELOW` 在 \(pq<2\) 区域逐分支验收正面结果、失败范围和实际近端反例。
  - **裁决** Sharp
  - **结论** 固定pq<2，正M下三种q都有D/Δ→∞；自由完整类准确三帽µ̂>t，故无统一a≤t，更无仅靠该数据的距归零、点或有限长保证。持续失败由C466一个全q闭完整图给出：固定仿射S、原F处处非空、真幂模取等、a=t、s=c t^(1/q)，c²R^(2/q−p)≤M时所有原边合法；同图原点任意小不变盒内全部正轨有界而不收敛、长度∞，存在精确二周期但不称所有路径最终同一周期。SN-C另保固定R⁴仿射/连续单值/完整同胚反向。仍有B/能量根/原模三项单步界，t→0时s、ρ、a统一趋0；外帽B不能删。M0则p退出：已合法无限或全空间覆盖的轨道距离全部q趋0，只有q>1/2有统一点/长度；正面准确W及局部严格预算沿旧合同。更强原Φ≥0、同精确模径向好图、固定单点q>1或q1且L<1/2另有明确正面。新C473在本项正M下给固定单点准确µsp及Psp=t+2Σµsp^j，一个完整连续单值图在原R₀保持数据、全小初距全k取等；最小点界为t。目标强幂系数C_A>h严格，线性κ≥L/(1−L)含等号。必要性按Φ=−D及注明类，不能判每个更强signedΦ/固定图；原φ不替换，反例违反严格φ并非否定完整DD2。
  - **证据** [本项完整裁决](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-power-subcritical-acceptance)、[BL1–BL5全部分类与外帽精确例](../canonical/dd2_power_defect_finite_length.md#dd2-power-subcritical-classification)、[AF1–AF7完整原F/J及全部实际轨道](../canonical/dd2_power_defect_finite_length.md#dd2-affine-subcritical-cycle)、[SN-C连续结构反向及SN-D正面](../canonical/dd2_power_defect_finite_length.md#dd2-power-necessary-subclasses)、[GF2原三帽](../topics/dd2/functional_power_recovery.md#functional-power-target)、[完整自由单边实现](../topics/dd2/core.md#dd2-geometry)、[M0准确率与尾](../topics/dd2/power_rates.md#power-sharp-rates)、[C473单点准确下降/尾与完整同图](../topics/dd2/singleton_subcritical.md#singleton-subcritical-exact)、[C473身份](../../CLAIMS.md#c473)。
  - **复核** 三席先实做四自检并独立重构，再逐读八处实际BL/SP正文、原图、C466支持/C473身份、E785、地图与四栏。三帽及外帽准确例、AF/SN完整根/真ρ/全部轨道/小窗量词、M0合法轨和局部门均核准；C473小根隔离、慢桥保原R₀全部输入、同图全小初距全k、最小实际尾与点界t、原φ两端点和实际尾Q逐式通过。正尺度、零边、开U及U_R覆盖的最后限定也逐处实读。无未关闭实质异议；只签S06.BELOW及C473，不预签TAIL。

- [x] `S06.TAIL` 独立复核 \(\alpha=2-1/q\) 的实际总长度估计，明确 \(q\) 的范围、常数选择、局部不变性及边界。
  - **裁决** Sharp
  - **结论** 记c=λK^(−1/q)。原α=2−1/q凹幂尾在1/2<q<1、M0或pq>2或pq=2且M<c²/2的完整合同内成立。明确选0<b<c、δ∈(0,1]及共同R，使(b/c)^q+bR^(1/q−1)≤1、2Mt^(p−2/q)≤(1−δ)b²；实际s≥bt^(1/q)、δs²≤t²−a²给C=2/(αδb)和同一步支付。原φγ先给再核γ≤δb²/2。C399-v1保严格预算；另立C399-v2，用正边余量η=δb³t^(3/q−2)/4给初值x⁰∈U_R且Ct₀^α≤dist也能有限前缀先留域后覆盖，全部允许轨道留U_R、极限在S∩U、实际尾≤Ct_k^α、点≤尾，零/终止另处理。不得转授任意势或任意同形C，完整投影有等号首出反例。准确零端C*=c/(αγ*)、α指数由C470及同图锚链达到；M0实际旋转的尾严格>C*t^α，首项不能当全窗常数。q≤半阶有点0而无限长完整旋转；q1另线性，q>1因真实总尾≥t且径向恰t，Ct^(2−1/q)统一式失败。原F1–F3与一般积分各保原系数/域/吸收，不改旧版本。
  - **证据** [本项完整裁决](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-power-tail-acceptance)、[TL1–TL6显式常数/首出/完整边界](../canonical/dd2_power_defect_finite_length.md#dd2-power-tail-acceptance)、[原C399及有限前缀](../canonical/dd2_power_defect_finite_length.md#dd2-power-defect)、[C399-v2身份](../../CLAIMS.md#c399-v2)、[C470准确首项与指数](../topics/dd2/power_rates.md#power-sharp-rates)、[完整PL7旋转及实际级数](../canonical/dd2_power_defect_finite_length.md#dd2-power-length-threshold)、[原FT1–FT4合同](../topics/dd2/original_f_conditions.md#dd2-original-telescope)。
  - **复核** 三席先实做四自检、独立重构，再逐读七处实际TL正文、C399-v1支持/v2身份、E786、审计、地图与四栏。b/δ/R、原目标γ、完整真ρ和同锚、η共同余量、首出边先支付再覆盖、零/终止、全允许轨道及极限S∩U逐式核准；任意同形势首出与准确W限点边界、C/C*/W分层、全部q和缺陷端点、原F1–F3系数和积分域均有完整证据。初值域、正γ、小窗、径向零定义及积分指数范围的最后补行也逐处复读。无未关闭实质异议；只签S06.TAIL与C399-v2，不预签§7。

## §7 DD2 是否真正扩大了可处理的算子类？

- [x] `S07.01` 是否存在 DD2 成立、DD1 不成立的算子？
  - **裁决** Strict Extension
  - **结论** 存在，而且DD2包括有限实际长度与点收敛。固定任意q∈(1/2,1)、K>0、H=R²、S0，取完整连续单值F(y)=K^(−1/q)||y||^(1/q−1)Qy、F0=0。对每个固定λ>0，先指定φλ=t/(1+c²t^(2/q−2)/4)、c=λK^(−1/q)，在c²R^(2/q−2)≤1用原Φ0、完整ψ=Kρ^q核原Σ；计算µ另解a²+c²a^(2/q)=t²且正尺度µ<φ（零处均0）。完整根唯一全覆盖，零/中心球不变；原F1–F3及实际同一步凹幂支付给全部轨道finiteL和点0。DD1不成立由任意小同窗实际a/t→1排所有κ<1，不仅是某充分门失败；a/ρ→∞另排全部有限线性真EB。换任意有限固定λ仍如此，每正轨亦非Q/R线性距/点率。旧负锚λ1,q3/4例补全域排根与R2^-14的预设目标/Σ/尾12t^(2/3)，正输出Hölder界严格、K1只为最小共同系数，旧取等误述已纠正。C456-v1的m≥2不变；不预断旧RLEB等其他类。
  - **证据** [本项完整裁决](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-dd1-operator-separation-acceptance)、[DS1–DS5预设目标/全部根/真轨及DD1排除](../topics/dd2/operator_separation.md#dd2-dd1-strict-operator-separation)、[DS6负锚校准](../topics/dd2/operator_separation.md#dd2-negative-anchor-calibration)、[同对象DD1到DD2映射](../topics/dd2/dd1_recovery.md#dd1-dd2-assumption-map)、[C474身份](../../CLAIMS.md#c474)、[原F1–F3长度合同](../topics/dd2/original_f_conditions.md#dd2-original-telescope)。
  - **复核** 新三席先实做四自检并独立重构，随后逐读八处实际DS正文、canonical负锚桥、C474/E787、审计、README/FileMap、STATE与四栏。完整原纤维/全域根、预设φ与计算µ、原Σ及F1–F3、全实际轨道尾与非Q/R率、任意小共同窗及每个有限固定λ的DD1排除逐式核准；C442零副证书、存在共同κ的量词、正尺度/集合类型、负锚严格真模与最小共同系数的最后补行也复读通过。无未关闭实质异议，只签S07.01。
- [x] `S07.02` 是否存在 DD2 成立、旧完整 RLEB 不成立的算子？
  - **裁决** Proved
  - **结论** 固定旧当前P1–P4、C02-v2/v3/C09直接版、S19一般可逆统一能量及当前线性能量。C474主族任意q∈(1/2,1)、K>0的同一完整F，对每个有限固定λ及任意共同开零窗，全小输出覆盖迫任何旧Ψ≥Kρ^q，准确锚反射=t迫Ω≥t；旧直接商至少Kλ^(−q)t^(q−1)→∞，旧能量A/V下界趋1而sup≥1，所有允许模/缩窗均不能救这两门。裸完整全对RL却有最佳全域线性系数sqrt(1/q)，真EB、Dini、覆盖和域均可成立。DD2保预设φ和原Σ、F1–F3与全轨finiteL；q2/3,Kλ1给明确F=sqrt(||y||)Qy、φ=t/(1+t/4)、尾≤4·2^(3/4)sqrt(t_k)。C209非统一比较尾在q≤2/3失败、q>2/3成功，C212锚定壳层处理全主族，故未宣称一切历史方法失效或全部类包含。
  - **证据** [本项完整裁决](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-old-rleb-separation-acceptance)、[RS1–RS7原合同/全对几何/任意模排除/后续边界](../topics/dd2/operator_separation.md#dd2-old-rleb-separation)、[C475身份](../../CLAIMS.md#c475)、[旧一般能量R03](../rleb_ppa.md#r03)、[一般反射C09](../canonical/general_modulus_dynamics.md#gm-data)、[C212锚定版与范围](../../CLAIMS.md#c212)。
  - **复核** 三新席先实做四自检、独立重构，再逐读八处实际RS正文、C475/E788、审计/四栏、README/FileMap、STATE与R03桥。S18/S19原包同一能量成员及当前P1–P4/线性能量的三套预算、全对cutoff与存在同锚、完整小输出/真残差及两类图值帽、所有旧模/普通逆域、全域最佳sqrt(m)、正初距与零驻定逐式核准；C209小覆盖窗及非减外推的两区、C212同Id全锚壳层旧正面均独立复算。最终来源路径、AΩ定义、原域和摘要补行全部实际复读通过，无未关闭实质异议，只签S07.02；不授全部历史方法排除或公开新颖性。
- [x] `S07.03` 是否存在非单调算子，满足 DD2 但不满足经典单调性路线？
  - **裁决** Proved
  - **结论** 存在完整连续单值模型，且原J在任何小零邻域、每个固定SPD范数都实际两点扩张。保C474主族q∈(1/2,1)及每个有限固定λ，另保负锚F₋=−||y||y+||y||^(1/3)Qy的λ1/R₋2^-14原DD2；全部根、完整真ρ、预设φ/Σ、原F1–F3、零/覆盖和全轨finiteL均核准。选W本征方向y₁=r e₁,y₂=(r/2)e₂，两个原图的加权单调积严格负，实际输入/输出平方差负首项压过正平方项；欧氏负图r≤2^-15直接落原窗。任何γ>0的单调A若固定W预条件近端保这两边，其图必须包含(y_i,(λ/γ)WF(y_i))而违单调，故同J的极大单调/凸prox及普通非扩张/平均路线均排。量词是每W/每窗有点对，DD2证书仍欧氏。主零锚0仍非全对单调，负图锚−a³仍可距离下降；C212旧壳层及局部weak-Minty边界保留，不排一切证明或变度量/非线性改写。
  - **证据** [本项完整裁决](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-nonmonotone-operator-acceptance)、[NM1–NM6完整两图/固定SPD/实际扩张/替代排除](../topics/dd2/operator_separation.md#dd2-nonmonotone-complete-operators)、[DS1–DS6原DD2全根和实际长度](../topics/dd2/operator_separation.md#dd2-dd1-strict-operator-separation)、[C476身份](../../CLAIMS.md#c476)、[原负锚规范与桥](../canonical/dd2_power_defect_finite_length.md#dd2-negative-anchor-separation)。
  - **复核** 三新席先实做四自检、独立重构，再逐读八处实际NM正文、C476/E789、审计四栏、README/FileMap、STATE与原负锚桥及最后补行。已独立核两套完整原图/全部根/真残差、预设φ/Σ和原F1–F3/实际尾、W本征选择与负积及正平方项、显式欧氏窗、任意共同窗和正帽、唯一根的覆盖约束、任意γ及多值A的两图点必要关系、凸函数固定二次项、C212与局部weak-Minty边界；无未关闭实质异议，只签S07.03，不升级其他算法、原度量迁移或公开新颖性。
- [x] `S07.04` 是否存在只有 Hölder 误差界、没有线性度量次正则性的算子？
  - **裁决** Proved
  - **结论** 平面算子 \(F(y)=\sqrt{\|y\|}\,Qy\) 取四分之一转 \(Q\)、步长 1。唯一零点是 0，完整真残差为 \(\|y\|^{3/2}\)，故最大局部 Hölder 指数为 \(2/3\)，任意有限常数的局部线性度量次正则性均失败。每个输入有且仅有一个近端根，所有小输出都由小输入达到。在闭单位球上原 DD2 能量支认证预设目标 \(\varphi(t)=t/(1+t/4)\)，球内任意初值的实际尾长至多 \(4\,2^{3/4}\sqrt{t_k}\)，迭代点趋 0。
  - **证据** [完整裁决及计算](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-holder-only-acceptance)、[C474-v1 的全根、原补偿与尾长证明](../topics/dd2/operator_separation.md#dd2-dd1-strict-operator-separation)。
  - **复核** 复算矩阵逆与半径递推，核对完整真残差、全部小输出的覆盖、局部指数的反向极限、预设下降曲线所在补偿支、零边、单位球不变性及实际尾长，并与 C474-v1 已独立复核的一般族逐项对照。
- [x] `S07.05` 是否存在非孤立零点集实例？
  - **裁决** Proved
  - **结论** 在 \(\mathbb R^2\times\mathbb R\) 取 \(F(v,w)=(\sqrt{\|v\|}\,Qv,0)\)，步长 1、\(Q\) 为四分之一转。完整近端全域唯一，精确零集 \(\{0\}\times\mathbb R\) 无孤立点。在距离不超过 1 的整个管内，原 DD2 的 \(2/3\)-Hölder 模和零锚能量支保证指定下降，所有轨道有限长并趋于 \((0,w_0)\)。任何零点附近均无线性真误差界。
  - **证据** [非孤立零集上的完整近端与尾长证明](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-nonisolated-zero-acceptance)、[平面全根和原补偿](../topics/dd2/operator_separation.md#dd2-dd1-strict-operator-separation)。
  - **复核** 将完整近端方程分解为平面矩阵方程和轴向恒等式，从原纤维核对真残差、唯一性和零集。核对同一输入锚、管不变性、全部轨道的尾长以及固定轴向坐标时的线性界反例。
- [x] `S07.06` 是否存在多值预解式实例？
  - **裁决** Proved
  - **结论** 一维闭图算子 \(F(-1)=(-\infty,1]\)、\(F(1)=[-1,\infty)\)，其余值为空。步长 1 的完整预解式在整个实线上有定义，在输入 0 有两个输出。原 DD2 取 \(\Phi=0,\psi(\rho)=\rho,\varphi(t)=3t/4\)，逐一认证所有输出。所有轨道至多一步到零集，实际总长度恰为初距。
  - **证据** [两条完整原图、两个输出及 DD2 分段核验](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-multivalued-resolvent-acceptance)。
  - **复核** 从原图逐个解近端包含式，完整输出纤维的真残差均为零。核对输入 0 的两个最近锚、实际步长、能量支余量及每个零输入的驻定性。
- [x] `S07.07` 是否存在非凸零点集实例？
  - **裁决** Proved
  - **结论** 一维非凸零集 \(S=\{-1,1\}\) 上存在闭图算子，步长 1 的完整近端在任意输入返回所有最近锚与输入的中点。取 \(\Phi(t)=t^2/4,\psi(\rho)=\rho,\varphi(t)=t/2\)，所有合法边恰达原 DD2 的距离和步长界。每个正初距轨道从未提前终止，仍以半速率逐步靠近所选锚，实际总长度为初距。
  - **证据** [非凸零集、全根、原补偿边界与实际有限长](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-nonconvex-zero-acceptance)。
  - **复核** 枚举两条原图的全部近端根，核对精确零集、匹配的输入与输出锚、完整残差与分段交界取等。在输入 0 两种选择上分别核对驻留的一侧、几何降距和实际尾长。
- [x] `S07.08` 是否存在真正利用非线性 `\Phi` 形状的实例，而不是只把它压成一个常数？
  - **裁决** Sharp
  - **结论** 在步长 1、闭球半径 \(1/4\) 下，平面径向旋转的完整唯一近端恰达到 \(A(t)=t(1-t)\)，且完整真误差界取 \(L=1\)。原锚定预算为 \(-\Phi(t)=t^2/2-2t^3+t^4\)，在每个正尺度恰达原 DD2 能量补偿预算。任何共同缩窗的常数二次包络都至少为临界 \(1/2\)，失去对同一目标的认证。正初距轨道趋零，实际长度发散。
  - **证据** [非线性原锚、全根与逐尺度取等](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-nonlinear-anchor-acceptance)、[C400 的完整关系实现](../topics/dd2/core.md#dd2-trajectory)。
  - **复核** 用完整逆映射和余弦定理核对唯一根、真残差及有符号内积，验证分段及等号。核对任意缩窗的最佳常数仍达临界，并由倒数递推给出实际总长度发散。
- [x] `S07.09` DD2 的函数型补偿是否在某些算子类中比所有常数型包络更强？
  - **裁决** Strict Extension
  - **结论** 对同一平面零集、步长、完整真残差与输入锚，在任意零窗内，覆盖 S07.08 原图的任何常数包络都须有 \(L\ge1\) 和 \(\sigma\ge1/2\)。每组这样的常数都容许完整唯一的 \(60^\circ\) 旋转近端，其全部正距轨道距离恒定。原函数补偿却逐尺度认证 \(A(t)=t(1-t)\) 和实际点趋零。S07.04 则另证 Hölder 模覆盖无线性误差界而实际有限长的完整图。
  - **证据** [覆盖所有共同常数包络的旋转反例](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-function-vs-constant-acceptance)、[原 DD1 量词及其 DD2 恢复映射](../topics/dd2/dd1_recovery.md#dd1-dd2-assumption-map)。
  - **复核** 重算两个常数的必要下界、旋转原纤维的真残差和精确锚耗损，在同一任意小窗核对真实恒距轨道。旧严格门的正向恢复保留其覆盖与留域条件。
- [x] `S07.10` 是否存在旧方法无法处理、而 DD2 能证明有限长度的实际模型？
  - **裁决** Proved
  - **结论** 一致线性观测的非凸退化饱和损失回归提供实际模型，包括冗余三点相对位置观测。选原文给定的正步长后，近端全域唯一。在每个解附近，完整线性误差界以及 DD1 的统一距离比均失败。DD2 的原 Hölder 模和零锚预算在同一步上支付实际步长，使任意初值的原轨道有限长并趋向其在仿射解集上的投影。对同样的零锚数据，粗比较级数发散。
  - **证据** [模型裁决、旧门失败及实际尾长](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-structured-finite-length-acceptance)、[全部根、显式常数与三点数据](../topics/dd2/top_tier_track3_holder.md#track-3-2)。
  - **复核** 从原模型重核强凸近端、真残差幂、非凸性及输入与输出的共同投影。核对在同一实际图上无线性界、无统一距离比，以及零锚粗级数发散但同一步积分势支付实际长度。保留正锚与 KL 信息的各自适用范围。
- [x] `S07.EXAMPLES` 逐一核验关键实例的完整定义、参数、零点集、工作域、所有合法输出、失效的旧假设及新结论。
  - **裁决** Verified
  - **结论** 已逐一核验 §7 所用的主 Hölder 族、负锚图、非孤立零集、两种非凸投影、变角与固定旋转，以及退化饱和回归。每个实例的工作域、全部原近端根、完整纤维残差、旧条件的失效范围和实际轨道结论均可定位。
  - **证据** [关键实例总验收及逐项完整证明入口](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-key-examples-acceptance)。
  - **复核** 逐图核对完整性、参数窗与零输入，区分有证据的无限长、有限长和恒距三种实际轨道。各模型只承担已验证的原问题和比较合同。

## §8 哪些结论不能进一步加强？

- [x] `S08.01` 一般严格下降是否必然产生有限长度；
  - **裁决** Refuted
  - **结论** 平面完整连续单值图在零点附近预设并达到 \(A(t)=t/(1+t)\)，完整真残差等于输出距离。正初距轨道严格降距且趋零，但实际位移为 \(s_k=(t_0^{-1}+k+1)^{-1}\)，总和发散。
  - **证据** [全根、准确补偿和实际调和位移](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-strict-descent-infinite-length-acceptance)、[C400 完整径向构造](../topics/dd2/core.md#dd2-trajectory)。
  - **复核** 独立解出真实半径和位移递推，核对线性完整真误差界、严格下降、球内留域及正尺度原补偿取等。
- [x] `S08.02` Hölder 误差界是否足以保证有限长度；
  - **裁决** Refuted
  - **结论** 四分之一转 \(Q\) 给平面完整算子 \(F(y)=\|y\|Qy\) 的精确半阶真误差界。步长 1 的全域唯一近端零锚缺陷，正初距严格下降并趋零，但实际位移 \(s_k=t_{k+1}^2\) 至少有调和阶下界，实际总长度发散。
  - **证据** [半阶完整矩阵反解、DD2 分段及长度反例](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-holder-infinite-length-acceptance)、[原半阶端点完整证据](../canonical/dd2_power_defect_finite_length.md#dd2-half-order-complete-example)。
  - **复核** 由全根半径递推直接求出倒平方增量，验证真实长度下界。检查原纤维误差等号、零边、全图覆盖及任意中心球不变性。
- [x] `S08.03` 零点锚定次单调性是否足以保证 Fejér 单调性；
  - **裁决** Refuted
  - **结论** 平面算子 \(F(u,v)=(-v,v)\) 的单位步完整近端在水平零集上有全域零最近锚缺陷，并将到零集的距离减半。但输入 \((0,2v)\) 到输出 \((v,v)\) 时，离固定零点 \((-2v,0)\) 的平方距离从 \(8v^2\) 增至 \(10v^2\)；任意小窗皆有此反例。
  - **证据** [完整根、最近锚与固定零点的同边反例](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-nearest-anchor-not-fejer-acceptance)、[全锚 Fejér 的充分条件](../topics/dd2/relaxation.md#dd2-all-anchor)。
  - **复核** 直接核对原图、全域唯一根、真残差、原 DD2 能量支和固定零点距离增量，并以缩放验证局部量词。
- [x] `S08.04` 约化收敛是否足以保证完整 shadow 收敛；
  - **裁决** Refuted
  - **结论** \(P=\operatorname{diag}(1,0)\)、\(A(u,v)=(u,v^2-1)\) 的完整影子在每个约化输入 \(z\) 恰有 \((z/2,\pm1)\) 两个。约化轨道几何趋零且有限长，实际物理单位步交替使用两支时具有不同的两个范数聚点，没有弱极限。
  - **证据** [全部影子、真实约化轨道与物理交替轨道](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-reduced-convergence-shadow-counterexample)、[物理恢复条件及不同拓扑的反例](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 从原预条件方程直接解出核分量及约化分量，核对约化 DD2、完整真残差、两个原零点及二者的同一投影。
- [x] `S08.05` 正则性是否会自动传递到所有约化算子；
  - **裁决** Refuted
  - **结论** \(A(u,v)=(u/(1+v^2),0)\) 在每个物理零点附近都有局部线性误差界。对 \(P=\operatorname{diag}(1,0)\)，完整约化输出及输入算子的非零纤维都能沿核方向使图值趋零。它们的真残差为零，非零点到约化零集的距离为正，故局部误差界无法自动传递。
  - **证据** [两个完整约化图的同一反例及修复条件](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-reduced-regularity-counterexample)、[原全纤维传递公式](../topics/dd2/pppa_recovery.md#dd2-pppa-gauges)。
  - **复核** 逐纤维解出原预条件方程，分别取输入与输出完整图值的下确界，核对约化的精确零集、原条带估计和远端 lift 对局部量词的影响。
- [x] `S08.06` 一个函数型补偿判据是否必然具有反向必要性；
  - **裁决** Refuted
  - **结论** 对有限维固定剪切算子 \(F(u,n)=(2n,n/4)\)，单位步全部真实输出恰满足 \(a=4t/5\)。完整真残差模及原锚定下界均逐边取等，但对目标 \(4t/5\) 的原 DD2 补偿预算为 \(28/25\)，小于实际缺陷比 \(12/5\)。因此该判据在固定图上无需成立，原二维自由单边类的锐性仍成立。
  - **证据** [同一固定图、两项紧数据与准确比较](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-functional-necessity-counterexample)、[锐性的原量词](../topics/dd2/core.md#dd2-main-theorem)。
  - **复核** 直接反解原近端方程，核对唯一根、精确零集、原锚和真残差。代入真实目标的分段归一量，比较准确预算并核对原轨道几何收敛和有限尾长。
- [x] `S08.07` 有限长度是否必然伴随某种固定收敛阶；
  - **裁决** Refuted
  - **结论** 存在一维全域连续单值完整近端，原 DD2 补偿取等且实际总长度等于初距。任意小正初距轨道满足 \(t_k=1/\log(e^{1/t_0}+k)\)，点误差慢于所有固定的正代数阶，从而也无线性率。
  - **证据** [完整算子、实际长度支付与精确对数轨道](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-finite-length-no-fixed-rate-acceptance)、[原 DD2 补偿分支](../topics/dd2/core.md#dd2-main-theorem)。
  - **复核** 用严格递增的半径与步长函数核全域逆和原真模，验证补偿在能量支边界取等，再分别算出实际尾长与点误差速率。
- [x] `S08.08` 改变松弛参数后，原来的 DD2 条件是否仍然充分。
  - **裁决** Refuted
  - **结论** 单位步原算子 \(N_{\{0\}}\) 的完整影子恒为零，未松弛 DD2 从任意输入一步到解。改取 \(\alpha=2\) 后原迭代在两个非零点间交替。即使令 \(\alpha_k=2-2^{-k-2}<2\) 且步长和发散，非零初值的距离仍趋于正数。
  - **证据** [完整原算子、前向图、固定与变松弛反例](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-relaxation-counterexample-acceptance)、[新参数下的耗散与长度门](../topics/dd2/relaxation.md#dd2-adaptive-length)。
  - **复核** 分别核实未松弛影子、真实松弛更新及正无穷乘积，指出旧数据不控制可和地趋零的松弛余量。保持余量的正向定理由新参数另行核验。
- [x] `S08.ROTATION` 严格复核原二维旋转反例，核对所有近端与算子量词。
  - **裁决** Verified
  - **结论** 复核固定 \(60^\circ\) 旋转和 \(A(t)=t/(1+t)\) 的调和下降。完整原算子和预解式全域单值，精确零集为原点。窗内每个正初距轨道范数趋零、实际长度发散。固定角的实际步长 \(s^2=t^2+a^2-ta\) 与后来的变角匹配构造不同。
  - **证据** [原固定角的全域实现、真残差及分段预算](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-original-planar-rotation-acceptance)、[C400 的固定角来源与变角证明](../topics/dd2/core.md#dd2-trajectory)。
  - **复核** 对照 C400 首次入库文本，重构全域逆并逐边计算原真残差与缺陷。用真实半径递推和实际步长级数验证严格降距与无限长度，分别核对两种角度的补偿等号。
- [x] `S08.POWER` 严格复核非单调幂次例子，核对完整真残差与轨道。
  - **裁决** Verified
  - **结论** 原负锚幂次算子在任意小窗均非单调，完整近端全域唯一，真残差是 \(a^{4/3}\sqrt{1+a^{4/3}}\)。在 \(R=2^{-14}\) 内，原 DD2 认证预设下降且原 F1–F3 成立。实际正初距轨道有限长并趋零，距离渐近于 \((k/3)^{-3/2}\)，实际步长渐近于 \(9/k^2\)。
  - **证据** [完整根、原真残差和真实轨道的幂次复核](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-original-nonmonotone-power-acceptance)、[DS6 的原幂次模型](../topics/dd2/operator_separation.md#dd2-negative-anchor-calibration)。
  - **复核** 重算径向映射的全域严格增性、唯一矩阵反解、局部真模与原缺陷。核对原补偿和尾势的不同证据，再由倒幂实际增量的极限校准距离、步长和真实尾长。
- [x] `S08.BOUNDARY` 给八个猜想补齐实际边界攻击，保存已反驳版本的精确反例及失败机制。
  - **裁决** Verified
  - **结论** 八个无条件猜想均有已核的实际反例和失败机制。固定角、变角与负锚幂次的完整根和实际轨道分别保留，正向结论按必要的长度、图纤维、恢复或松弛前件注明范围。
  - **证据** [八条精确反例、失败机制与有效边界](FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-eight-boundaries-acceptance)。
  - **复核** 逐项确认原猜想的量词及其完整反例，核实反例中满足的前件和实际缺失的结论，另核半阶与正缺陷常数的临界见证。

## §9 约化前向表示是否真正完成？

- [x] `S09.01` 在什么条件下存在 `P=CC^*` 的有效分解？
  - **裁决** Proved
  - **结论** 对实 Hilbert 空间上的有界自伴半正定非零 \(P\)，存在从 Hilbert 约化空间有界同构到 \(\operatorname{ran}P\) 且满足 \(P=CC^*\) 的因子，当且仅当 \(P\) 有闭值域。闭值域下在 \(\mathcal R=\operatorname{ran}P\) 取 \(C=\iota_{\mathcal R}(P|_{\mathcal R})^{1/2}\)，其伴随从原空间满射到 \(\mathcal R\)。
  - **证据** [分解的完整证明、原文定位和非闭值域边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-closed-range-factorization-acceptance)。
  - **复核** 对照 Alcantara v1 §2.2 的原空间和式 (2)–(3)，独立核对限制算子的满射、平方根与逆、伴随和乘积。以非闭值域对角算子区分代数平方根和有界恢复。
- [x] `S09.02` 约化空间如何定义？
  - **裁决** Proved
  - **结论** 约化空间是带继承 Hilbert 内积的闭值域 \(\mathcal R=\operatorname{ran}P\)。输入与影子分别由 \(C^*\) 投到 \(z=C^*x\) 与 \(w=C^*y\)。它与赋予 \(P\)-范数的商空间 \(\mathcal H/\ker P\) 等距，完整物理原像相差核向量。选定目标的像与完整零集的像须分别取自原集合。
  - **证据** [约化坐标、商范数与原文公式](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-reduced-space-acceptance)。
  - **复核** 核对伴随映射的核与满射性、商范数等式和物理值域分量的反解，并直接检查带权有限维例中的投影与约化坐标。
- [x] `S09.03` 原始近端关系怎样精确转化为约化前向迭代？
  - **裁决** Proved
  - **结论** 对 \(q=z-w\)，物理方程等价于存在 \(y\) 满足 \(C^*y=w\)、\(Cq\in A_{\mathcal R}(y)\)，亦即 \(q\in G(w)\)。因此完整约化影子为 \(J_G(z)\)，完整前向图为 \(I-J_G=J_{G^{-1}}\)，物理松弛步投影为 \(z^+=z-\alpha q\)。每个完整约化图值有物理 lift，轨道续接另需覆盖。
  - **证据** [原方程、并行复合、全部 lift 与实际松弛步](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-reduced-forward-graph-acceptance)、[C404 的完整关系与误差传递](../topics/dd2/pppa_recovery.md#dd2-pppa-gauges)。
  - **复核** 对照 Alcantara v1 命题 4.1–4.2，从同一原方程双向消元，验证空纤维和多值纤维均保留，并区分原文轨道覆盖条件与局部逐输入图恒等式。
- [x] `S09.04` 约化映射何时单值、多值、局部有定义？
  - **裁决** Proved
  - **结论** 完整前向图的定义域为 \(\{z:Cz\in\operatorname{ran}(P+A)\}\)。在非空纤维上，全部物理影子相差核向量恰等价于约化单值，出现不同 \(C^*\) 像恰给多值。局部覆盖要求工作窗落在定义域内，实际无限续接须另核留域。并行复合与前向图的单值性彼此不能推出。
  - **证据** [完整定义域、纤维判据及三个精确边界例](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-reduced-domain-fibers-acceptance)。
  - **复核** 逐输入比较物理影子、其约化像和前向值，直接解原图方程核对满域、局部域及多值分支。对照原文 admissibility 的准确量词。
- [x] `S09.05` 约化零点集与原始零点集之间究竟是什么关系？
  - **裁决** Proved
  - **结论** 完整图上 \(\operatorname{zer}F=\operatorname{zer}G=C^*(\operatorname{zer}A)\)。给定约化零点，原零 lift 恰是其中投影回同一约化点的物理影子。选定原目标的约化像可严格小于完整约化零集，同投影的两个原零点不能由约化变量区分。
  - **证据** [零集等式、目标严格包含及核方向的原像](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-reduced-zero-set-acceptance)。
  - **复核** 对照 Alcantara v1 式 (26)–(27)，直接用 \(q=0\) 双向验证，另核值域限制保零及删去全部零边的子图边界。
- [x] `S09.06` 目标集经 `C^*` 映射后是否闭合？
  - **裁决** Proved
  - **结论** 闭目标的约化像一般不闭，全域影子覆盖也不足。闭双曲线 \(uv=1\) 给缺失零点的约化像。若每条收敛的约化目标列有有界的物理目标原像，则有限维闭目标或 Hilbert 弱序列闭目标的约化像闭合。
  - **证据** [全域覆盖下的闭性反例与有界原像充分条件](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-projected-closedness-acceptance)。
  - **复核** 直接核对双曲线的零集、约化像及所有输入的覆盖，分别以强、弱收敛子列核验两个充分条件，区分目标 lift 与仅沿实际轨道的 shadow。
- [x] `S09.07` 投影算子何时存在？
  - **裁决** Proved
  - **结论** 非空有限维闭集或非空 Hilbert 弱序列闭集有最近点，非空 Hilbert 闭凸集的最近点唯一。一般范数闭集没有这一保证。若用近似锚替代最近点，须另有同一列锚的方向内积下极限证据才可得到原能量不等式。
  - **证据** [最近点存在、非闭性以外的取距反例及能量传递](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-reduced-nearest-anchor-acceptance)。
  - **复核** 使用极小化列核对强、弱极限与范数下半连续性，计算 \(\ell^2\) 离散闭集对原点的不取距，独立检查平方展开中方向内积的下极限符号。
- [x] `S09.08` 原始次单调性函数如何传递到约化空间？
  - **裁决** Proved
  - **结论** 用物理 \(P\)-距离和匹配的最近锚，原锚定内积与约化锚定内积完全相等，原有符号函数逐边原样传递。若原假设是普通物理输出范数上的 \(-D_0\)，可在有匹配影子恢复界的窗内得到约化下界 \(-D_0(Kt)\)。完整约化结论须覆盖每个受检图值的物理 lift。
  - **证据** [有符号锚条件的等距传递、逆向和原范数入口](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-reduced-anchor-defect-acceptance)。
  - **复核** 从 \(P=CC^*\) 直接核算内积与距离，检查锚的选择范围、升降量词及恢复界施用的同一个输入锚。
- [x] `S09.09` 原始正则性函数如何传递到约化空间？
  - **裁决** Proved
  - **结论** 约化输出真残差为沿完整物理原像纤维的 \(C^{-1}\) 图值范数下确界。物理 \(P\)-距离的全纤维误差模 \(\psi\) 传为 \(\psi(M_C\,\cdot)\)，普通物理距离的全纤维入口再乘 \(M_C\)。逆向直接控制的是 \(P\)-距离，局部物理入口则需完整小图值的近原像覆盖。
  - **证据** [完整残差恒等式、模函数换算和逆向条件](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-reduced-residual-transfer-acceptance)。
  - **复核** 从完整图重新取下确界，核对 \(m_C,M_C\) 的方向、连续性和输入输出残差位置。用远端核原像反例检验局部升降的失败量词。
- [x] `S09.10` 在投影、核空间及非满射情形下，是否存在失效机制？
  - **裁决** Proved
  - **结论** 目标投影可非闭，同一约化值可有多个物理核原像，远端原像可破坏完整残差估计。\(P+A\) 非满可使近端只在约化小窗有定义；非闭值域下即使原物理近端处处唯一，\(C^*\) 仍可能无法覆盖候选约化空间。
  - **证据** [投影、核空间、两种非满射的精确见证](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-reduced-projection-kernel-obstructions)。
  - **复核** 分别解出反例的原方程、目标像与真残差。对非闭值域对角例逐项核对所选序列有平方可和、其原像须为常数列及候选影子确实为空。
- [x] `S09.11` 传递结论是否仍保留一般非线性模函数？
  - **裁决** Proved
  - **结论** 连续非减的普通非线性误差模可保留，经范数换算后成为 \(c_1\psi(c_2\rho)\)。约化输入与输出界互传通常须加线性位移项，局部 Hölder 可吸收它；一般模的逆函数和缺陷吸收须按换算后的实际函数核验。
  - **证据** [一般函数的双向传递及准确线性常数反例](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-general-reduced-modulus-acceptance)、[完整物理纤维传递公式](../topics/dd2/pppa_recovery.md#dd2-pppa-gauges)。
  - **复核** 在同一完整约化边上作两向三角估计，再在相应纤维趋近真残差，重算正负线性模型的最优常数与 Hölder 吸收。
- [x] `S09.12` 是否可以恢复 Alcantara 的已知二次参数版本？
  - **裁决** Equivalent / Recovered
  - **结论** 原值域图的二次半单调性逐式恢复 Alcantara v1 Lemma 4.3 的矩阵换算，再恢复 Proposition 3.4 的输入与输出两个线性误差界余量。正定、全锚和工作窗条件逐项保留，物理影子恢复另需原定理的条件。
  - **证据** [矩阵换算、两条二次余量及原文定位](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-alcantara-quadratic-recovery-acceptance)。
  - **复核** 直接展开 \(C^*(y-x_*)=d-q\)，核对约化矩阵、\(1+2\tau\) 的符号及两种误差界的不同位置，按原定义纠正审计中 \(U\) 项的加号。
- [x] `S09.SOURCE` 逐式核对 Alcantara 原文的空间、逆算子、预条件器和约化表示，注明版本和位置。
  - **裁决** Verified
  - **结论** 已对照 arXiv:2611.20523v1 原 PDF 的定义 2.1、§2.2 及 §4.1–§4.5 对应公式，核实闭值域分解、物理影子、并行复合、逆算子的预解式、值域受限图及二次参数换算。
  - **证据** [原文版本、印刷页或公式号与仓库对象映射](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-alcantara-source-acceptance)。
  - **复核** 核对两边的定义域与陪域、原影子映射和 DD2 锚定函数的记号差异、逆号的位置，以及图等式与原轨道全域约定的不同量词。
- [x] `S09.DOMAINS` 逐式核对约化表示的定义域、图对应、完整或允许纤维以及适用量词。
  - **裁决** Verified
  - **结论** 已逐式核对闭值域分解、物理影子、并行复合、完整约化预解式、前向图、允许子关系及局部传递。原图恒等式保留空值与多值，实际续接、完整误差界和极限恢复各有明确的额外量词。
  - **证据** [逐关系类型、定义域、完整纤维和允许纤维核验表](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-reduced-domain-audit)。
  - **复核** 用原方程双向重构约化边与物理 lift，检查所选线性图值与完整真残差的反例，核对局部窗口、图覆盖和原始有限维定理的使用前提。

## §10 Shadow recovery 是否能够形成独立的完整定理？

- [x] `S10.01` 约化极限如何与原始零点联系？
  - **裁决** Proved
  - **结论** 约化极限若由闭目标与距离趋零识别，或由完整图值趋零及零值 demiclosedness 识别，则属于 \(C^*(\operatorname{zer}A)\)，有非空原零点切片。约化点强收敛且图值趋零时，物理迭代和影子的值域分量同趋 \(P_{\mathcal R}^{-1/2}z_\infty\)。原零点及实际影子的核分量需分别核验。
  - **证据** [约化极限、零 lift 和物理值域极限](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-shadow-limit-zero-lift-acceptance)、[非闭投影的实际边界轨道](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 分别检查强收敛下的值域反解与弱收敛下的零值闭性量词，并用完整零集等式核对原零 lift 存在，避免将它当成实际影子的唯一性或收敛。
- [x] `S10.02` 为什么有界 recovery 不自动意味着完整 shadow 收敛？
  - **裁决** Refuted
  - **结论** 全域有界恢复、原算子连续且约化轨道几何收敛时，物理影子仍可在同一原零纤维的两个核分量之间交替。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-bounded-lift-not-convergence)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 对每个有界输入集检查两根的公共上界，直接验证原单位步、约化几何率及实际影子的两个不同聚点。
- [x] `S10.03` 为什么 demiclosedness 不自动保证极限唯一？
  - **裁决** Refuted
  - **结论** 零值 demiclosedness 确认每个弱聚点为原零点。它与同投影的多个原零点相容，无法单独赋予原零纤维唯一性。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-demiclosedness-not-uniqueness)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 分别核对原算子和约化算子的零值闭性、同一投影的两条零边和交替选择的实际聚点。
- [x] `S10.04` 如何保证所有弱聚点落在正确的 fiber？
  - **裁决** Proved
  - **结论** 约化点弱收敛、同一实际边的约化残差强趋零且原值域图在零值 demiclosed 时，任一实际影子弱聚点都属于正确的原零纤维。有界影子保证弱聚点存在。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-shadow-cluster-fiber-acceptance)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 沿任意弱收敛的物理子列同时取伴随映射和原图值的极限，核对投影与原零点识别来自同一子列，并分开聚点存在与所有聚点的归属。
- [x] `S10.05` fiber 不唯一时能得到什么最强结论？
  - **裁决** Proved
  - **结论** 有界实际影子的非空弱聚点集全部位于正确纤维，任何包含纤维的弱开集最终覆盖轨道。有限维另有到该纤维的范数距离趋零。一般空间及多零 lift 情形不能统一升级为范数趋距或单点收敛。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-nonunique-shadow-fiber-acceptance)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 用有界子列分别证明弱邻域结论和有限维范数趋距，复核非唯一核分量交替和无限维单位基反例各自阻挡的升级。
- [x] `S10.06` 在什么条件下获得强收敛？
  - **裁决** Proved
  - **结论** 在零值闭图识别下，实际影子相对范数紧和正确零纤维唯一，或固定原零点的一点消失恢复模与约化范数收敛，可保证影子范数收敛。无限维中的有界唯一影子还不够。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-strong-shadow-convergence-acceptance)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 用任意子列抽取与一点恢复给出两条独立的强收敛证明，逐条区分沿轨条件与所有影子条件，并复核 Hilbert 单位基反例。
- [x] `S10.07` Lipschitz recovery 是否保证 shadow 的有限长度，而不仅仅是收敛？
  - **裁决** Proved
  - **结论** 沿实际相邻输入的二点 Lipschitz 界可直接传递约化有限长度和尾界。一点 Lipschitz 界只直接给点误差，存在唯一且强收敛的物理影子长度发散的完整反例。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-shadow-lipschitz-length-acceptance)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 对真实约化和物理轨道分别求和，核对原反例的全域唯一影子、锚定上界以及交替核分量导致的实际调和步长。
- [x] `S10.08` Hölder recovery 是否也能保留有限长度？若不能，缺少什么？
  - **裁决** Proved
  - **结论** 二点 Hölder 恢复只有在实际约化增量的对应模可和时才直接给出影子长度保证。每个指数 0<β<1 都有连续原算子、唯一且二点 β-Hölder 恢复、约化有限长而物理影子无限长的实例。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-shadow-holder-length-acceptance)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 核对可见逆算子的全域性、倒幂渐近、插值对任意两点的 Hölder 界、物理影子全根及实际核增量级数。
- [x] `S10.09` DD2 的尾部误差率能够传递多少？
  - **裁决** Proved
  - **结论** 约化尾势经一点恢复模给出实际物理影子的点误差；二点恢复和增量可和性另给物理长度尾。原松弛迭代的对应上界由受控参数下的一阶几何卷积给出。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-shadow-tail-transfer-acceptance)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 验证一点代入、二点求和及松弛误差递推，分别比较约化尾长、物理点误差与物理长度，核对恢复界作用于同一实际选择。
- [x] `S10.10` 哪些 recovery 条件可以从算子结构本身验证？
  - **裁决** Proved
  - **结论** 可由原值域图的二次半单调关系、约化块强正定与核块的独立下界推出一点 Lipschitz 恢复。若同样矩阵控制适用于任意两条原图边之差，可进一步推出二点 Lipschitz 恢复。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-shadow-structural-recovery-acceptance)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 对照 Alcantara v1 Theorem 4.11，逐式核对 Young 常数、值域反解、核方向下界与两点版本所需的全图量词。
- [x] `S10.11` 有限维情况下哪些假设可以自动化简？
  - **裁决** Proved
  - **结论** 有限维可用零值图闭性与有界性给范数子列，已知约化极限时局部有界恢复只需在极限附近成立。全域逐点局部有界可由紧闭包有限覆盖升级为有界集恢复。唯一性与长度速率仍需单独证据。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-shadow-finite-dimensional-recovery-acceptance)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 检查有限维中强弱序列拓扑一致、尾轨局部有界的量词、紧闭包覆盖及多物理零 lift 的实际反例。
- [x] `S10.12` 是否存在更弱而仍然充分的恢复机制？
  - **裁决** Proved
  - **结论** 实际影子有界和沿实际图点的零值弱闭性足以替代全域版本完成零纤维识别。即便正确零纤维不唯一，若实际轨道到其每个点的距离均收敛，仍可证明物理影子的弱极限唯一。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-shadow-weaker-orbit-mechanisms-acceptance)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 核对减弱后的逐轨量词，以平方距离差筛除两个弱聚点，再用有界子列论证整列弱收敛，保留范数收敛的额外前件。
- [x] `S10.R01` projected convergence；
  - **裁决** Verified
  - **结论** 若约化输入范数收敛且所用约化图值趋零，则投影影子与投影原迭代具有同一范数极限。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-shadow-limit-zero-lift-acceptance)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 沿实际边使用 w=z−q 和有界值域逆，分别识别约化坐标与物理投影。
- [x] `S10.R02` projected zero identification；
  - **裁决** Verified
  - **结论** 与闭约化目标的距离趋零或完整约化图的零值 demiclosedness，分别给投影零点识别。由完整零集等式得到至少一个原零 lift。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-shadow-limit-zero-lift-acceptance)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 核查非闭目标逃逸反例及零值极限所用的实际图值，区分投影零点与物理影子极限。
- [x] `S10.R03` bounded recovery；
  - **裁决** Verified
  - **结论** 局部有界恢复对输入邻域的全部影子给共同界，实际轨道只需尾段有界以抽弱聚点。即使全域有界恢复也不保证完整影子收敛。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-bounded-lift-not-convergence)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 对照全域有界映射和沿轨选择的量词，核对两个完整、有界且可交替的原影子。
- [x] `S10.R04` weak shadow convergence；
  - **裁决** Verified
  - **结论** 有界实际影子的弱聚点在正确原零纤维，若切片唯一则整列弱收敛。纤维多值时，额外的逐轨距离极限条件亦可筛选唯一弱极限。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-shadow-cluster-fiber-acceptance)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 核对零值 demiclosedness、投影极限、同一步图值和任意弱子列，结合 S10.12 区分纤维唯一与实际弱极限唯一。
- [x] `S10.R05` strong shadow convergence；
  - **裁决** Verified
  - **结论** 在足够的轨道零点识别条件下，实际影子相对范数紧且正确零纤维唯一，或固定原零点的一点消失恢复模，分别保证影子范数收敛。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-strong-shadow-convergence-acceptance)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 核对有限维紧性路径与 Hilbert 空间中的恢复模路径，排除仅由有界和唯一性直接升级范数收敛。
- [x] `S10.R06` Lipschitz recovery；
  - **裁决** Verified
  - **结论** 固定原零锚的一点 Lipschitz 恢复传递点误差；实际相邻影子的二点 Lipschitz 恢复传递有限长度。全输出量词在相同输入也成立的二点界可推出该窗内单值。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-shadow-lipschitz-length-acceptance)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 分别验证关于一个锚的距离界、关于同一轨道相邻两点的差分界，以及允许选择之间的量词差异。
- [x] `S10.R07` nonlinear/Hölder recovery；
  - **裁决** Verified
  - **结论** 一点消失模给物理点收敛和点误差。二点非线性或 Hölder 恢复需模化的约化增量可和才给出长度；严格低于 1 的 Hölder 指数存在全域近端唯一的反例。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-shadow-holder-length-acceptance)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 复用 S10.08 的原图和实际 Hölder 差分，核验在同一真实轨道上约化增量可和、模化增量却发散。
- [x] `S10.R08` shadow finite length；
  - **裁决** Verified
  - **结论** 完整物理影子的有限长来自二点恢复或沿轨的可和实际差分。投影影子另有 w^k=z^k−q^k 的差分公式；若松弛一致有正下界，约化迭代有限长便可支付相应投影影子长度。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-shadow-lipschitz-length-acceptance)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 对照 C404 式 (5) 及物理长度式 (8)，核准图值的可和条件并区分实际物理影子和投影影子的度量。
- [x] `S10.R09` tail-error transfer。
  - **裁决** Verified
  - **结论** 一点恢复模将约化 DD2 尾界传为实际影子点误差界，二点条件传递真实长度尾。受控松弛下的物理迭代点误差由已验证的影子点误差上界作几何卷积。
  - **证据** [完整证明与边界](FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-shadow-tail-transfer-acceptance)、[原物理影子恢复](../topics/dd2/pppa_recovery.md#dd2-pppa-recovery)。
  - **复核** 重核三种尾界的对象和范数，保留模函数与卷积参数，不用一点尾界代替实际物理长度。
- [ ] `S10.SCOPES` 逐条注明九类恢复的对象为实际 shadow、投影 shadow 或指定 recovery selection，独立核验局部有界性、Lipschitz 与全选择量词。

## §11 双重残差和正则性传递是否真正形成新结论？

- [ ] `S11.01` 两种残差是否定义在不同位置？
- [ ] `S11.02` 两者是否存在严格的图对应？
- [ ] `S11.03` 原算子误差界是否蕴含辅助算子误差界？
- [ ] `S11.04` 反向蕴含何时成立？
- [ ] `S11.05` 线性、Hölder、一般 gauge 三类误差界如何分别传递？
- [ ] `S11.06` 两种残差能否共同产生严格更强的下降包络？
- [ ] `S11.07` 是否存在一个误差界很弱、另一个误差界很强的实际算子？
- [ ] `S11.08` 能否建立直接可检验的联合补偿判据？
- [ ] `S11.09` 该判据能否恢复 DD1 和 Alcantara Proposition 3.4？
- [ ] `S11.10` 有哪些传递结论只依赖代数恒等式，哪些依赖闭图、局部可逆或正则性？
- [ ] `S11.GRAPH` 交出双残差与正则性传递的精确逻辑关系图，给每个箭头附条件、证明或反例。

## §12 DD2 是否能够提供真正完整的迭代分析？

- [ ] `S12.01` 能否得到 Fejér 或 quasi-Fejér 型估计？
- [ ] `S12.02` 能否建立实际步长的有限长度？
- [ ] `S12.03` 能否得到残差平方可求和？
- [ ] `S12.04` 能否得到残差的一般非线性可求和估计？
- [ ] `S12.05` 能否得到 best-iterate 收敛率？
- [ ] `S12.06` 能否得到 ergodic 收敛率？
- [ ] `S12.07` 能否得到 pointwise 残差率？
- [ ] `S12.08` 能否建立明确的复杂度界？
- [ ] `S12.09` 哪些速率是尖锐的？
- [ ] `S12.10` 哪些收敛结论需要附加有界性或紧性？
- [ ] `S12.11` 什么时候可以得到 Q-linear、R-linear、次线性或超线性收敛？
- [ ] `S12.12` 哪些结论能够在没有统一 A 的情况下继续成立？
- [ ] `S12.RATES` 逐个区分迭代点、零集距离、残差、best-iterate 与 ergodic average 的速率对象、量词及边界。

## §13 自适应松弛与非精确算法是否完成？

- [ ] `S13.01` 松弛参数的真实可行区域是什么？
- [ ] `S13.02` 如何从一般 `\Phi` 推导对应能量不等式？
- [ ] `S13.03` 是否存在显式的自适应选择规则？
- [ ] `S13.04` 当 `\alpha_k\to0` 或接近边界时会发生什么？
- [ ] `S13.05` 是否需要统一正下界？
- [ ] `S13.06` 哪些结论对超松弛仍然成立？
- [ ] `S13.07` 一般下降函数是否能够在松弛迭代中保持？
- [ ] `S13.08` 有限长度是否仍然成立？
- [ ] `S13.09` 可求和误差、相对误差以及不可求和误差分别允许到什么程度？
- [ ] `S13.10` 是否能够保留原来的收敛速率和 shadow recovery？
- [ ] `S13.11` 是否可以构造误差条件不充分的严格反例？
- [ ] `S13.12` 是否存在比既有自适应规则更宽的可行参数区域？
- [ ] `S13.VERSIONS` 分别登记精确算法与非精确算法的 Claim 版本并核对二者的假设、输出和误差量词。

## §14 Chambolle–Pock、Douglas–Rachford 等应用是否真正落地？

- [ ] `S14.01` 原始问题是什么？
- [ ] `S14.02` 算子分裂如何定义？
- [ ] `S14.03` DD2 应施加在哪个算子或哪个约化变量上？
- [ ] `S14.04` 如何验证非线性次单调性？
- [ ] `S14.05` 如何验证非线性正则性？
- [ ] `S14.06` 如何计算或估计补偿函数？
- [ ] `S14.07` 近端或分裂子问题是否良定？
- [ ] `S14.08` 约化有限长度是否成立？
- [ ] `S14.09` 原始变量和对偶变量是否都收敛？
- [ ] `S14.10` 是否有完整 shadow recovery？
- [ ] `S14.11` 能否得到残差与收敛速率？
- [ ] `S14.12` 与原有算法定理相比，是否获得严格更弱的假设、更强的结论或新的可验证模型？
- [ ] `S14.CP` 汇总并复核 Chambolle–Pock 对原 §14 十二问的逐项具体验证。
- [ ] `S14.DR` 汇总并复核 Douglas–Rachford 对原 §14 十二问的逐项具体验证。
- [ ] `S14.THEOREM` 提交至少一个具有完整对象、条件与证明的实际算法应用定理及可核算子实例。
- [ ] `S14.APPLICABILITY` 逐一验收其余被声称覆盖的算法。仅有候选机制的算法按原协议列为潜在应用。

## §15 我们究竟恢复了哪些已有理论？

- [ ] `S15.01` 原论文真正证明了什么？
- [ ] `S15.02` 精确假设是什么？
- [ ] `S15.03` 我们的哪个定理可以恢复它？
- [ ] `S15.04` 恢复是完全的，还是只恢复其某个特殊结论？
- [ ] `S15.05` 哪些假设无法恢复？
- [ ] `S15.06` DD2 是否真的给出了严格推广？
- [ ] `S15.07` 如果只是另一个充分条件，如何证明两者不可比较？
- [ ] `S15.08` 是否存在实际算子证明严格分离？
- [ ] `S15.09` 哪些数学机制相同，哪些机制不同？
- [ ] `S15.10` 是否存在更早的等价结果？
- [ ] `S15.L01` Luke–Tam 的次单调性及 PPA 收敛结果；
- [ ] `S15.L02` 旧 RLEB 的非线性 RL 主定理；
- [ ] `S15.L03` Alcantara 2026 的普通 PPA、约化前向和 shadow 理论；
- [ ] `S15.L04` 既有 Hölder metric subregularity 理论；
- [ ] `S15.L05` gauge 型误差界与非线性下降理论；
- [ ] `S15.L06` 相关的 KL、Lyapunov、有限长度及分裂算法理论。

## §16 DD2 的新颖性必须拆分验收

- [ ] `S16.A` 新公式。是否只是已有等式的代数改写？
- [ ] `S16.B` 新定理。是否在精确量词和假设下产生此前没有得到的结论？
- [ ] `S16.C` 新刻画。是否真正建立了必要、充分、尖锐或可反解的结构关系？
- [ ] `S16.D` 新算子类。是否严格包含旧理论未覆盖的算子？
- [ ] `S16.E` 新收敛机制。是否摆脱了统一线性收缩，并获得独立的有限长度证明？
- [ ] `S16.F` 新算法应用。是否解决了此前算法定理无法处理的具体模型？
- [ ] `S16.G` 新方法。四点几何是否带来了传统能量估计没有捕获的真实约束？
- [ ] `S16.H` 新临界现象。二次缺陷、Hölder 指数、有限长度阈值是否具有独立的尖锐数学意义？

## §17 每条重要定理必须通过哪些审查？

- [ ] `S17.01` 对象是否良定；
- [ ] `S17.02` 量词是否正确；
- [ ] `S17.03` 所有隐含假设是否已经列出；
- [ ] `S17.04` 边界情况是否遗漏；
- [ ] `S17.05` 空输出或空图导致的真空成立是否排除；
- [ ] `S17.06` 定理引用的全部适用条件是否满足；
- [ ] `S17.07` 局部条件能否沿轨道持续使用；
- [ ] `S17.08` 是否出现循环证明；
- [ ] `S17.09` 能否用低维算子构造反例；
- [ ] `S17.10` 能否用非单调、多值、非孤立零点集攻击；
- [ ] `S17.11` 证明是否混淆必要性与充分性；
- [ ] `S17.12` 最优性是否有独立取等或逼近构造；
- [ ] `S17.13` 计算实验能否复现；
- [ ] `S17.14` 是否存在另一条独立证明路线；
- [ ] `S17.15` 是否存在尚未解决的致命 objection。
- [ ] `S17.REVIEW` 按具体 Claim 版本保存独立重推、反例攻击和 15 项审查结果，逐一裁决所有仍成立的致命异议及其影响。

## 第八部分 · 28 个深层问题

- [ ] `Q01` DD1 与 DD2 的最强共同数学结构是什么？
- [ ] `Q02` DD2 是否能够定义一个真正统一的补偿泛函？
- [ ] `Q03` 这个泛函是否具有天然的逆映射或对偶描述？
- [ ] `Q04` 能否定义最优正则性强度或最优次单调性缺陷？
- [ ] `Q05` 这种最优性是否仅在特定函数类中成立？
- [ ] `Q06` DD1 的分段结构在一般函数情形中如何体现？
- [ ] `Q07` 是否存在新的分段、相变或临界函数？
- [ ] `Q08` 一般函数补偿能否完整刻画某一类 PPA 算子的下降行为？
- [ ] `Q09` 固定线性收缩究竟可以削弱到什么程度？
- [ ] `Q10` 在什么意义下有限长度是比统一 A 更弱的目标？
- [ ] `Q11` 是否存在一般函数条件下有限长度的最优判据？
- [ ] `Q12` 有限长度与残差可求和之间有哪些必要关系？
- [ ] `Q13` 哪些非线性收敛率可以由补偿函数直接计算？
- [ ] `Q14` 是否存在不能用通常幂次衡量的收敛机制？
- [ ] `Q15` 如果未来放弃有限长度，现有 DD 框架能保留多少数学信息？
- [ ] `Q16` 约化 PPPA 在什么条件下完整继承 DD2？
- [ ] `Q17` 哪些条件会在降维中丢失？
- [ ] `Q18` 原空间与约化空间的函数指标能否双向传递？
- [ ] `Q19` Shadow recovery 的最弱可验证机制是什么？
- [ ] `Q20` 一般函数补偿在 primal-dual 算子中是否具有组合规律？
- [ ] `Q21` 是否可以建立可复用的 DD2 splitting calculus？
- [ ] `Q22` 是否存在具体应用证明这种 calculus 超过现有定理？
- [ ] `Q23` 哪些结论已经尖锐？
- [ ] `Q24` 哪些临界边界仍没有算子构造？
- [ ] `Q25` 哪些候选命题已经被反例否定？
- [ ] `Q26` 哪些路线只是证明技术不足，而不是命题错误？
- [ ] `Q27` 还有哪些尚未发现的几何约束可能改善当前边界？
- [ ] `Q28` 最终真正限制 DD2 继续推广的数学障碍是什么？

## 第九部分 · 10 项强制交付物

- [ ] `D01` Canonical Theorem Statements。包括 DD1、DD2、有限长度、约化传递、shadow recovery、算法应用等真正已经证明的结果。
- [ ] `D02` 完整证明。每个结果给出独立可审查的证明，而非证明概要。
- [ ] `D03` Dependency Graph。明确每个定理依赖哪些定义、引理、文献事实和附加假设。
- [ ] `D04` Counterexample and Sharpness Atlas。系统整理有效反例、边界构型、严格分离例子及其攻击目标。
- [ ] `D05` Literature Comparison Matrix。逐项比较旧 RLEB、Luke–Tam、Alcantara 以及其他相关理论。
- [ ] `D06` Operator-Class Inclusion Map。明确不同理论所处理算子类的严格包含、非严格包含和不可比较关系。
- [ ] `D07` DD Functional Compensation Map。展示 `\Phi,\psi`、下降函数、有限长度势函数、残差和收敛率之间的真实数学关系。
- [ ] `D08` Algorithm Transfer Dossier。完整记录从普通 PPA 到约化 PPPA，再到 shadow recovery 和分裂算法的传递条件。
- [ ] `D09` Reproducible Experiments。若使用计算实验，保存代码、参数、精度、版本、随机种子及实际输出。实验只能作为证据，不能替代证明。
- [ ] `D10` Research Frontier Report。明确剩余的 proof obligations、致命障碍、竞争机制与下一阶段最有价值的问题。

## 最终六问

- [ ] `Z01` 我们现在到底证明了什么？ 给出 DD1、DD2 及全部推广结果的精确数学结论，而不是概念描述。
- [ ] `Z02` 我们究竟理解了什么？ 说明次单调性、正则性、下降模函数、有限长度及算法恢复之间真实的数学机制。
- [ ] `Z03` 我们究竟推广了什么？ 严格展示相对于旧 RLEB、Luke–Tam、Alcantara 和其他相关文献的恢复、严格推广、不可比较关系与新增算子类。
- [ ] `Z04` 我们究竟能处理什么算法？ 明确哪些普通 PPA、预条件 PPA、原始—对偶及分裂算法已有完整定理，哪些仍只有候选机制。
- [ ] `Z05` 我们的边界究竟在哪里？ 给出尖锐界、反例、不可推出性质以及尚未解决的 proof obligations。
- [ ] `Z06` 如果继续研究，最值得突破的是什么？ 必须依据已经确认的数学事实提出下一阶段真正有信息价值的问题，而不是机械增加定理数量。

## 总目标与项目验收复核

- [ ] `META.STATES` 按第十部分复查全部成果的数学状态，保留真值、范围和可靠性边界。
- [ ] `META.CLAIMS` 核实每个重要 Claim 都有原协议列出的 Exact Statement、Objects、Domain、Quantifiers、Assumptions、Conclusion、Dependencies、Evidence、Counterevidence、Status 和 Related Files。
- [ ] `META.PERSISTENCE` 复核第十一部分的可恢复性，从远端 main 与研究地图重建已验收结果，核查逐项提交、持久化与证据定位。
- [ ] `META.GOAL` 用可复核的数学证据直接回答原协议开篇的核心问题，交代统一理论的成立范围、严格新结果、既有机制和已证明的障碍。
