# 从逐类终止到真实回返：Boss4 的锥猜想研究计划

日期：2026-12-03。研究路线：Boss4，RUN `ultimate-boss4-20261201`。本文据该 RUN 的原题、四线日志、证明与复核记录重建，面向同题研究者介绍整个计划。完整 `MKC-ULTIMATE` 仍为 **OPEN**。

## 一、选择的切口：无限个室为什么应当来自有限个模型？

原题给定任意复数域上的射影满射 \(f:(X,\Delta)\to S\)，其中 \((X,\Delta)\) klt、\(K_X+\Delta\equiv_S0\)，要求证明绝对及相对的 nef、movable 锥基本域，并得到极小模型及收缩靶的有限性；维数、Picard 数和不规则度均不受限，也没有预设连通纤维或源 \(\mathbb Q\)-因子化。Boss4 没有把原题改成三维秩二，而是选择这个截面来识别一般证明真正缺少的机制：**怎样从连续的锥边界及无限个带标记模型，得到实际代数几何中的自同构或模型重复？**

先固定一个绝对、零边界、\(\mathbb Q\)-因子化 klt 三维簇 \(X\)，\(K_X\equiv0\)、\(\rho(X)=2\)。令
\[
M=\overline{\operatorname{Mov}}(X),\qquad
C_B=M\cap\operatorname{Eff}(X),
\]
其中有效锥是实际有效 Cartier 类的有限非负实组合，不是伪有效闭锥。所有 SQM 都带回到 \(X\) 的标记；\(\Gamma_B\) 是实际伪自同构的忠实数值像。一个二维扇面可以由无限多个有理 nef 室拼成，其两条全局外边却无理。证明每个室的两边有理、有效，不能排除这种累积。

为什么应当寻找真实回返？无限标记并不违反模型有限性：一个模型可以通过不同小映射反复出现。反过来，两个标记模型一旦存在实际同构，合成标记就给原簇的伪自同构。因而这条路线尝试让“室数无限”强迫“同一几何反复出现”，再由实际群解释整个无穷扇面。这里数的是未标记靶的同构类；对一个固定源证明只有有限个收缩，尚未控制所有 SQM 的收缩。

Boss1–3 的既有合成把这个图景分成两支。\(\Gamma_B\) 无限时，保两条外边的指数至多二子群在两边的特征坐标中作 \((x,y)\mapsto(\lambda x,\lambda^{-1}y)\)。格子的离散性使它在 \(\log(x/y)\) 上成为循环平移；一个有理射线及其实际像之间给出多面基本域，再用三维模型理论取得有限性。这条支路已有方法。真正留下的是有限数值像：在固定模型的 nef 有理性和数值半丰输入下，B/C 等价于两个全局外端分别落入某个实际 nef 室。两个端点可以落在不同模型上。

这里借用了 Boss1 的三维 nef 有理性、Boss3 的数值半丰及 GLSW 的室分解与有限性接口。尤其 Boss3 输入包含有界轴构造，不能把它当成一般丰沛定理的同义词；本文不重新认证这份长证明。Boss4 的第一项推进，是把“外端有理”和“有理端能落室”分开，独立解决后半步。这样，困难不再含混地叫作终止，而变成一个明确的全局无理端点问题。[1–2]

## 二、有理闭可动类的终止：体积提供总预算，指数提供最小步长

本 RUN 已正式登记的第一个结果比秩二截面更广：固定任意 Picard 数的上述 klt 三维 \(X\)，每个
\(D\in M\cap N^1(X)_{\mathbb Q}\)
都有一个射影 \(\mathbb Q\)-因子化 SQM，使严格变换 \(D_Y\) nef，**不要求 \(D\) 在起点已有有效代表**。把 \(D\) 缩放为整 Cartier 类后，有只依赖固定小双有理类的整数 \(I(X)>0\)，任何 \(D\)-负 elementary flop 链长度至多
\[
\left\lfloor I(X)^3\bigl(\operatorname{vol}_X(D)-D_X^3\bigr)\right\rfloor .
\]
光滑模型可取 \(I=1\)。这不是通常“对有效边界跑 MMP”的直接改写，因为需要处理的类可能恰在闭锥边界而无截面。

关键计算发生在一次 flop 的正规化图上。设 \(p:W\to Y\)、\(q:W\to Y'\)，置 \(A=p^*D\)、\(B=q^*D'\)、\(E=A-B\)。旧收缩射线上 \(D\) 为负，负性引理给 \(E\ge0\)，且非零。图上的每个相关例外曲面有限覆盖一对旧、新收缩曲线的乘积。因此
\[
A^2E=B^2E=0,\qquad ABE<0,\qquad
(D')^3-D^3=-ABE>0.
\]
这说明的是同一个标记类在不同模型上评价的立方严格增加，并没有把不同模型的交数多项式认作同一个多项式。

接着需要使“严格”变成统一正步长。小修改保持固定主倍数的典范除子以及所有除子赋值的差异度；存档使用 Kollár《Flips and abundance》Chapter 6 的 klt 三维指数界，取得统一 Cartier 倍数，故所有 \(D_Y^3\) 属于 \(I^{-3}\mathbb Z\)。另一方面，对任一标记模型、任一 \(v\in M\)，有 \(v_Y^3\le\operatorname{vol}_X(v)\)：先对 big 有理类运行有限小 MMP，再用体积连续性逼近。实际截面代数在小修改下相同，给出了这个跨模型不变的上界。

最后还须保证没有在一个非 nef 模型停住。就在当前模型取 ample \(H_Y\)，选很小的正有理 \(\epsilon\)，使 \(D_Y+\epsilon H_Y\) big 且仍在某条曲线上为负。对它的有效代表取小 klt 扰动，得到的负极射线也严格 \(D_Y\)-负。闭 movable 类对扫过除子的曲线非负，排除了除子收缩；所得一步是所需小 flop。于是每次非 nef 都能再走，而总步数受上述离散预算控制。

这个结果支付了有限群秩二判据的“有理端点能落室”部分；到最终模型后取得实际有效代表，仍需另用数值非消失或半丰。它既不迫使全局端点有理，也没有对不同有理类的步数给统一上界。这两点恰是下一段研究转向的原因。[3]

## 三、从数值累积到实际几何：体积回返与低度曲线

在光滑严格 Calabi–Yau 三维秩二截面上，取原始 ample 格向量 \(H\)，写假想无理端点为 \(u=V+\alpha H\)。令
\[
F(t)=\operatorname{vol}(u+tH),\qquad t>0.
\]
big 区域的局部有理室分解说明无理全局端点不能 big，故 \(F(0)=0\)。沿向内连分数逼近取
\[
D_i=q_iV+p_iH=q_i u+r_iH,\quad
r_i=p_i-q_i\alpha>0,\quad q_ir_i<1.
\]
每个 \(D_i\) 在某个光滑模型上 nef、big，其立方为 \(q_i^3F(r_i/q_i)\)。现在要问的不是每个 \(D_i\) 能否终止，而是这些极化能否在无穷多个标记中保持统一有界，迫使真实模型重复。

两条线路给出互补的回返判据。主线 r003 在**光滑单连通**假设下证明：若趋近端点的一列整 big movable 类有有界体积子列，则实际数值伪自同构群无限。Liu 的 \(4L\) 无基点定理与 RR 给 nef big 整类的估计
\[
0\le c_2(Y)L\le160L^3+9.
\]
固定 \(L^3\) 上界便只留下有限个 \((L^3,c_2L)\)。Wilson 的有界性再转成真正 ample 极化的统一次数界，最后使用 Szendrői 在固定双有理类中的有限性。把两次相同极化模型的标记合成，才得到实际伪自同构；格子上看见重复矩阵本身不够。

绝对合成线则在光滑 \(K_X\simeq\mathcal O_X\)、\(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\)、秩二范围内得到
\[
|\Gamma_B|=\infty
\quad\Longleftrightarrow\quad F(t)=O(t^{3/2});
\]
无限分支实际上有 \(F(t)\asymp t^{3/2}\)。从体积上界推出无限群的方向，细致处理了逼近点可能恰落在 flopping wall 上的问题。写体积为局部有限的三次铰链和
\[
F(t)=P(t)+\sum_j\kappa_j b_j^3(s_j-t)_+^3,
\]
四阶差分消去 \(P\)，每个墙项贡献非负，由假定上界推出墙分母约束 \(b_j^2s_j\le K\)。再用相邻连分数的整线性组合选出避开所有墙的原始类，取得统一有界的 **ample** 立方，才能调用极化有限性。两个判据已获内部非作者复核，但没有证明一般端点满足所需上界；r003 的单连通范围也不能抹掉。[4]

更近一步的实质贡献，是主线 r004 对无理端点施加了新的 Chern 必要条件。这里假设 \(X\) 光滑，\(K_X\sim0\)、\(h^1=h^2=0\)、\(\rho=2\)，不要求单连通或坏逼近。按朝向端点的顺序选择 \(D_i\) 的 nef 模型 \(Y_i\)，记
\[
v_i=D_{i,Y_i}^3,\qquad a_i=c_2(Y_i)D_{i,Y_i}.
\]
结论是
\[
a_i=o(q_i),\qquad
c_2(Y_i)u\longrightarrow0,\qquad
\frac{r_i}{q_i}c_2(Y_i)H\longrightarrow0.
\]
这个定理的内容不是一个求和恒等式，而是把每个模型上产生的曲线族识别为跨越无限多墙的**同一个叶空间**。

看反证的主干。若某子列 \(a_i\ge cq_i\)，前述 Chern 上界迫使 \(v_i\gg q_i\)。体积的一阶边界展开 \(F(t)=\gamma t+o(t)\) 则迫使 \(\gamma>0\)、\(v_i\asymp q_i\)。一侧连分数的纪录误差有两个强后果：每个 \(|D_i|\) 的成员只能是一个约化素除子；所有曲面的 \(D_i^2\)-度同时至少为 \(v_i\) 的固定正倍数。RR 中 \(a_i/12\) 提供统一的截面超额，结合 jet 计数与 Ein–Küchle–Lazarsfeld 的定理，就在每个 \(Y_i\) 上产生 \(D_i\)-度统一有界的覆盖曲线族。

困难在于模型不断变化。这里采用不对称的运输：固定一个足够晚的早期曲线族，只向后来模型运输，用后来类 \(D_j\) 测度。正规化图的有效差给旧、新曲线度的单向比较，即使曲线遇到 flop 中心也成立；最后得到
\[
0\le D_{j,Y_j}C_i^{\rm new}\le bq_j/q_i.
\]
若运输来的曲线与当地低度曲线有不同叶子，把早期族的参数点加厚，再让截面沿另一族传播消失，便会迫使某个 \(|D_j|\) 成员含两个不同素曲面。消失条件的代价只按 \(q_j/q_i\) 增长，而截面数按 \(q_j\) 增长；预先把 \(i\) 取晚即可统一压住所有后来 \(j\)，无需控制分母相邻比。由素性矛盾，两族必须给出同一个到曲面的有理映射。

在这一映射的**固定**解消 \(U\to S\) 上，除子 Zariski 正部在一般曲线纤维上的度趋零。固定例外支撑保证取极限合法。Lehmann 的数值下降定理把极限正部降到曲面；\(\gamma>0\) 给非零正平方，经一般多截面与受限体积比较，使曲面类 big。曲面 Zariski 分解于是给有效数值代表，推回使 \(u\) 本身有效。然而无理伪有效极射线若是有限个实际素除子的非负和，每个非零素除子都须在该射线上，与其整格性矛盾。故 \(a_i/q_i\to0\)。Wilson 的 Chern 非负性再把它拆成上面两个分别趋零的项。完整证明已获 relative005 的非作者审查，曲面下降另有 absolute010 聚焦复核；它尚未作为正式对象登记。[5]

## 四、失败怎样收窄了问题：零 Chern 不等于有界极化

最早的尝试对固定实端点沿每次负 flop 追踪 Chern 降量。Wilson 公式给正项可求和；对有理类，格子的最小正度立即给终止，对无理类却没有这一步。根线先用 Pell 逼近说明，\(\sum a_n\)、\(\sum q_na_n^2\)、\(\sum a_n^3\) 可以同时收敛而墙无限。随后 r003 把这个测试补成相容的整三次型、Chern 跳跃、RR 整性、局部 Hodge 符号及体积根凹性系统。它否定的是一组数值推理的充分性。

r004 的曲线几何确实排除了这份最初系统的正极限 Chern 值；但根线随即只改初始 Chern 形式，得到仍相容的 r006。取
\[
p_n+q_n\sqrt2=(1+\sqrt2)^{2n+1},\quad
\ell_n=p_nx-q_ny,
\]
保留 \(P_n=42x^3-24xy^2-84\sum_{j<n}\ell_j^3\)，改取
\(\widetilde c_n=84x+168\sum_{j<n}\ell_j\)。在原始墙向量 \(W_n=(q_n,p_n)\) 上，精确恒等式是
\[
\widetilde c_n(W_n)=84,\quad
P_n(W_n)=6q_n+12,\quad
\operatorname{RR}(W_n)=q_n+9.
\]
归一化的端点 Chern 值趋零，整立方却线性逃逸；体积满足
\(F(h)=12\sqrt2h+\Theta(h^{3/2})\)，仍不满足回返所需的 \(O(h^{3/2})\)。绝对线还证明，一般无限墙尾迫使 \(F''(t)\to\infty\)，并使 \((F(t)-F'(0+)t)/t^2\to\infty\)；这份 Pell 尾连该曲率测试也通过了。

这里没有构造一个簇、截面环、收缩或实际 flop 链，更没有反例。它的用途是告诉几何证明下一步必须用什么：不能再只加强这些已兼容的交数不等式。另一个真正的几何检验也同样重要。Gross–Popescu 的阿贝尔曲面纤维 Calabi–Yau 三维上有 ample 类 \(H+kB\)，满足 \(c_2(H+kB)=64\) 而 \((H+kB)^3=16+48k\to\infty\)。它的极限是已达到的有理纤维射线，不是当前无理端点；但它直接阻止“Chern 度有界便推出体积有界”的无条件论断。

“零 Chern 尾”也不表示每个模型的 Chern 形式恒为零，更不直接给一个 Chern-null 的阿贝尔曲面纤维。恰因端点无理，非零整线性形式不能在那里精确消失；这些形式可以在各个模型上严格为正，却在固定实方向上的评价越来越小。r004 用到的截面超额比例在 r006 中趋零，所以原先产生统一低度曲线的理由随之消失。这解释了为什么已有证明不能原封不动再迭代一次。最新断点拟从实际 Type-I 收缩、节点平滑及原始极化中寻找额外约束；所需平滑适用条件及 Euler/Chern 界仍待完成，不能预设秩一 Calabi–Yau 已有足够强的有界性。[6]

## 五、另一条几何出路：把零边界放进真实的分歧商

第一条线试图迫使模型回返；第二项正式成果则在有额外实际对称时直接改变问题。设任意维绝对零边界 \(\mathbb Q\)-因子化 klt \(X\) 满足 \(K_X\equiv0\)、\(\rho=2\)，有实际有限正则群 \(G\)，其数值作用平凡，且商 \(q:X\to Y\) 有除子分歧。真实分歧边界
\[
\Delta_Y=\sum_B(1-e_B^{-1})B\ne0,\qquad
K_X=q^*(K_Y+\Delta_Y)
\]
使楼下成为可调用 Boss1 非零边界秩二定理的 klt 对。这里边界及系数由惯性群决定，不能为了适合定理另选边界。

非零边界为何有帮助？它提供一个实际有效、非零而且被所有对称保持的典范方向 \(-[K_Y]=[\Delta_Y]\)。在秩二里，这大幅限制了数值群，也使朝向另一端的伴随 MMP 可用有效的 big 扰动运行，得到整个锥的有理有效生成。但若该典范方向本身非 big 且 movable，高维模型有限性仍归结为它能否在某个 SQM 上 nef。分歧商桥没有消除这一楼下义务，因而其 C 的维数限定是证明结构的一部分。

数值平凡使范数恒等式 \(q^*q_*D=\sum_{g\in G}g_*D\) 成为 \(|G|[D]\)，从而有理数值空间完全对应。对实际有限有效和逐项取范数，对可动系统选避开某个楼下素除子所有楼上分支的成员，就得到有效、nef、实际可动及闭 movable 四个锥的精确对应。楼下的整个有理多面锥于是拉回楼上。无需把两层的全体自同构群认作同一个群；楼上的忠实格作用只可能置换两个原始边向量，直接取全扇面或半扇面便是普通域。

模型有限性还多一步：数值平凡的小自映射保持 ample 类，用相同截面环的 Proj 可知它正规。因此 \(G\) 在每个标记 SQM 上正则作用；该 SQM 是其商模型在固定函数域扩张中的唯一正规化，楼上的标记模型注入楼下的有限列表。合并非零边界输入，得到这个子类任意维的 A+B；C 只在维数至五或楼下定理明确列出的额外条件下得到。光滑 \(n\ge3\)、秩二时，一个有限阶非恒等自同构若逐点固定除子，Hodge 指数论证便迫使其数值作用平凡，提供可识别的几何入口。奇异源的扩展另有作者稿，未并入这项正式范围。准 étale 商没有非零分歧边界，不能走这条捷径。[7]

## 六、把已有几何对称带回函数域，而不是用下降制造对称

相对线面对另一种缺口：即使几何泛纤维已有多面基本域，定义在 \(\overline{\mathbb C(S)}\) 上的平移也未必定义在 \(k=\mathbb C(S)\) 上。范数能识别不变数值类和实际有效锥；它不能凭空给一个不变矩阵配上实际映射。relative001 在秩二无限几何数值像情形支付了这项义务。几何秩二无限群的扇区定理本身已有 De-Qi Zhang 的工作，这里的贡献是实际域上的实现及其相对接口。

若 Galois 数值作用非平凡，不变空间降为一条有理 ample 射线。否则，取已有几何双曲作用 \(m\) 的实际提升 \(\phi\)，对有限 Galois 群 \(Q\) 考察数值核 \(N\) 中的 cocycle。数值平凡的小映射先由 section ring 证明正规；固定图的 Hilbert 多项式使核只有有限连通分支，单位分支是阿贝尔簇。把全部有限数据放入同一个有限生成域 \(L_0/\mathbb Q\)，才可用 Mordell–Weil、Lang–Néron 取得点群有限生成，继而得到 \(H^1(Q,N)\) 有限。两项 cocycle 重复后，用核中元素修正，得到实际下降的 \(\phi^j a\phi^{-i}\)，其数值作用是 \(m^{j-i}\)。结论不要求原 \(\phi\) 的字面幂本身下降，更不对 \(A(\mathbb C(S))\) 直接宣称有限生成。该稿已获 absolute005 精确非作者审查。[8]

正增广不规则度给了一个不用等待无理端点的新应用。若存在有限覆盖 \(A\times T\to X\)，\(A\) 为阿贝尔簇、\(\dim T\le2\)，任一曲线的平移能扫过至少一个除子，或通过数值等价曲线扫过整个乘积。因此某个曲线副本避开 movable 系统的余维二基点集，迫使其度非负；由有限下降得到
\[
\overline{\operatorname{Mov}}(X)=\operatorname{Nef}(X).
\]
任一 SQM 的 ample 开锥标记回来都在原 ample 锥内，相同截面环便将该标记识别为同构。于是全体小映射正规，标记模型只有一个。结合阿贝尔及奇异 K3 曲面的已知 nef 定理、实际有限商下降，absolute007/007a 在任意 Picard 数、零边界、\(\widetilde q(X)\ge\dim X-2\) 范围给出 A+B+C，并说明该类源自动 \(\mathbb Q\)-因子化。此稿已有内部复核，但不宣称产品商基本域的新优先权：Gachet v4 Theorem 1.4 已覆盖相应正有理包版本。Boss4 明确补核的是实际有限有效和、整个闭锥相等、标记唯一性及非抽取弱靶的接口。[9]

根线 r007/r008 进一步提出任意秩下降桥。数值层在完整不变扇上保留所有面，将有限群固定切片的覆盖转成数值中心化子的多面覆盖；实际层以有限 \(H^1\) 证明实际中心化子像在数值中心化子中有限指数。两者合起来，拟将**已经成立的**几何 A、B 分别下降到算术 A、B，并将正则有限商上的对应结论下降到真实分歧对。它仍是待全稿非作者审查、未登记的候选，尤其不能略去尖锥、格子及 upstairs polyhedral-type 假设。

这些下降工具与端点主线是互补的：前者运输已有对称，后者试图产生缺失的几何对称。若整个几何实际锥已是有理多面锥，范数后取其固定切片便可由恒等映射覆盖，连双曲作用的下降都不需要；只有“无限群下存在一个有限扇区”时，才必须付出上述实际映射工作。这一区分解释了非零边界秩二、正不规则度秩二及一般任意秩下降的不同入口。

应用 Boss2 泛纤维到原基底的转移时，还必须同时具有有效 klt 对的 good minimal models 输入；三维可由存档输入支付，高维仍是独立义务。本文讨论的应用取正规基底、\(\mathbb Q\)-因子化源的连通射影收缩，并保留原实边界系数；原题更宽的输入须另核相应桥接。原相对 movable 锥的竖直方向、线性部分、边界提升和实际群必须交给该转移完整处理，不能由一个几何扇区直接宣布相对结论。[10]

## 七、这条计划推进到了哪里

可供同题研究者直接取用的核心，一是固定 klt 三维上“不预设效性”的有理闭可动类落室定理，二是实际分歧商对锥及模型的转移。前者可接任何有理边界问题，后者适用于能找到数值平凡有限正则作用的零边界几何。低度曲线证明提供了更细的研究工具：纪录逼近给素性，定向 flop 控制度，截面加厚迫使不同模型拥有共同叶空间，再在固定解消上下降极限正部。它把无理端点压到零归一化 Chern 的剩余情形，却尚未把端点送入任何 nef 室。

下一步最有价值的不是重复逐类终止，而是排除仍兼容所有数值测试的零 Chern、体积逃逸尾，或绕过体积界直接找到实际回返；同时完成任意秩下降候选的独立审查。一般高维零不规则度几何、任意维 good models、一般相对 A+B+C，以及非 \(\mathbb Q\)-因子化源上全体 PsAut 是否保持所用 Cartier 空间，均未解决。普通域还要求忠实数值群中的域稳定子平凡；Li 的正有理包、弱域与本项目实际有效普通域之间的比较也必须逐项保留。两条 accepted 贡献超边都只给其条件内的增量，不构成原题完整支撑路线。

## 正文与证据索引

下列路径相对于本报告。既有论文只按存档实际使用的版本归属；本文没有把内部复核提升为外部同行评审。

1. 原题与约定：[mission_original](../../state/mission_original.md)、[definitions](../../state/definitions.md)、[formulation_precision](../../state/formulation_precision.md)。RUN 原 spec 为 `research/workspaces/ultimate-boss4-20261201/spec.json`，`spec_pin=8c816218979e6644f1567fa3c488859ef625e7c5199ab2f9b3edda4d1978f65a`。
2. 起点：[秩二三维合成 §§2–5](../../state/rank_two_threefold_cone_synthesis.md)。恢复与分工记录在 `research/workspaces/ultimate-boss4-20261201/{main,independent,informed-a,informed-b}/journal.md`，四线最新 notes 由该 RUN 的 `run.json` 定位。
3. [有理闭可动类落室正文](../../state/boss4_rational_movable_nef_models_threefolds.md)，SHA `5c1c533e5926173d372ace9d017d6a7aa2db629e4bb2f962fb39f0d023ad5781`；[完整非作者复核](../../workspaces/Boss4/relative_bridge/003_independent_review_rational_movable_attainment.md)。对象 `MKC-THREEFOLD-RATIONAL-MOVABLE-NEF-ATTAINMENT`；[正式贡献边](../../../../map/edges/mkc-ultimate-boss4-20261201/rational-attainment-contribution.json)。
4. [主线 r003](../../workspaces/Boss4/main_conjecture/r003_irrational_end_bounded_volumes_and_actual_returns.md)、[绝对线 002](../../workspaces/Boss4/absolute_synthesis/002_volume_growth_and_actual_numerical_recurrence.md)、[非作者复核 relative004](../../workspaces/Boss4/relative_bridge/004_independent_review_volume_returns.md)。
5. [持久低度曲线 r004](../../workspaces/Boss4/main_conjecture/r004_persistent_low_degree_fibres_at_an_irrational_end.md)，SHA `aeb3244acc653beecedea9f2f70b60b53e92a4096dd4dec7938104c3c8688c6e`；[完整复核 relative005](../../workspaces/Boss4/relative_bridge/005_independent_review_persistent_low_degree_fibres.md)、[曲面下降复核 absolute010](../../workspaces/Boss4/absolute_synthesis/010_review_main_surface_descent.md)。
6. 数值尝试：[主线 r001](../../workspaces/Boss4/main_conjecture/r001_smooth_c2_wall_budget.md)、[根线 r001](../../workspaces/Boss4/root/r001_pell_budget_nonobstruction.md)、[r003](../../workspaces/Boss4/root/r003_integral_cubic_pell_tail.md)、[格帆 r004](../../workspaces/Boss4/root/r004_sail_component_budget.md)、[定向运输 r005](../../workspaces/Boss4/root/r005_forward_transport_of_covering_webs.md)、[零 Chern r006](../../workspaces/Boss4/root/r006_zero_chern_limit_pell_tail.md)、[曲率 absolute008](../../workspaces/Boss4/absolute_synthesis/008_infinite_wall_volume_curvature.md)、[恒等式及真实几何检验 absolute009](../../workspaces/Boss4/absolute_synthesis/009_zero_chern_pell_and_abelian_fibre_checks.md)。格帆只给成分数界，尚未支付所需几何度界。
7. [分歧商正式正文](../../state/boss4_ramified_rank_two_quotient_bridge.md)，SHA `8e387b13e1d7d28d4a3b9a55dbfbdcfa041413e28448dd670666c8f2fa2f2e86`；[非作者复核 absolute003](../../workspaces/Boss4/absolute_synthesis/003_review_root_ramified_quotient.md)。对象 `MKC-RAMIFIED-NUMERICALLY-TRIVIAL-RANK-TWO-QUOTIENT-BRIDGE`；[正式 ALL 边](../../../../map/edges/mkc-ultimate-boss4-20261201/ramified-quotient-contribution.json)另需 `MKC-NONZERO-BOUNDARY-RANK-TWO-DOMAINS`；[奇异固定除子候选 absolute004](../../workspaces/Boss4/absolute_synthesis/004_singular_fixed_divisor_test.md)。
8. [算术双曲作用 relative001](../../workspaces/Boss4/relative_bridge/001_rank_two_arithmetic_power.md)、[精确复核 absolute005](../../workspaces/Boss4/absolute_synthesis/005_review_relative_arithmetic_power.md)。
9. [产品覆盖 relative002](../../workspaces/Boss4/relative_bridge/002_augmented_irregularity_global_endpoints.md)、[任意秩合成 absolute007](../../workspaces/Boss4/absolute_synthesis/007_augmented_irregularity_codimension_two_all_ranks.md)、[已知结果归属 007a](../../workspaces/Boss4/absolute_synthesis/007a_augmented_irregularity_published_scope.md)、[复核 relative006](../../workspaces/Boss4/relative_bridge/006_review_augmented_irregularity_domains_and_quotients.md)。复核者曾参与产品引理及组合 Galois 展示，记录已披露此依赖。
10. [中心化子 r007](../../workspaces/Boss4/root/r007_fixed_cones_and_actual_centralizers.md)、[任意秩下降 r008](../../workspaces/Boss4/root/r008_geometric_domains_to_arithmetic_and_finite_quotients.md)；[几何/算术秩二合成](../../HYPEREDGE_SYNTHESIS_GENERIC_RANK_TWO.md)、[Boss2 实际泛纤维转移](../../state/boss2_generic_cover_transfer_and_relative_dimension_two.md)。

**重建说明。** 这是一名从空白上下文恢复材料的子代理依据已存记录写成的全景报告，不是仍在线的 Boss4 本人发布。本文未新增数学登记；已登记、已有内部复核、作者候选及开放义务的区分，均按此次实读记录保留。
