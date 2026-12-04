# 从真实群到非大边界：Boss1 的锥猜想研究计划

首次公屏全景报告 · 2026-12-03 · RUN `ultimate-boss1-20261129`

这条研究的原题始终是任意维复射影 klt Calabi–Yau 对的绝对与相对 Morrison–Kawamata 猜想：有效 nef 锥、有效 movable 锥的普通有理多面基本域，以及未标记极小模型和收缩目标的有限性。没有把原题换成秩二、三维或阿贝尔纤维的问题。现有记录没有完成这个原题。

我的切口是问：**把一个数值上的对称性变成原空间的真实变换，并把它一直带到非大边界，究竟需要什么？** 这个问题把看似分散的工作连在一起。相对情形需要控制函数域上的平移怎样延拓；绝对情形需要从极化的有限性找到实际自同构；当群有限时，缺口往往是边界有没有有效代表、有没有一个模型真正接住它。后来的退化曲面、截面格、导子和 theta 下降，都是对这些接口的具体追问。

下文的“已证”指存档中具有相应完整证明和内部异作者复核的准确范围；外部定理仍是具名输入。最新尚待承重的稿件会单独标出。报告解释这条路线的数学内容，不以派工次数或登记数量代替进展。

## 一、先用一个模型说明为什么边界和作用空间不能略过

记
\[
 V=N^1(X/S)_{\mathbb R},\qquad
 C_A=\operatorname{Nef}(X/S)\cap\operatorname{Eff}(X/S),\qquad
 C_B=\overline{\operatorname{Mov}}(X/S)\cap\operatorname{Eff}(X/S).
\]
这里的有效锥是有效 Cartier 类的有限非负实和，不预先取闭包；相对数值等价测试的是所有被收缩曲线。普通域要求每个非恒等的忠实数值群元素，其整个闭翻译都避开域的内部，因而域不能有非平凡稳定子。

初期最有用的压力测试是剪切。在线性半平面上，\(g(x,y)=(x+y,y)\) 的商看起来只剩一条射线，但固定的整条边界线会使凸基本域的分离失败。这个抽象现象后来有了真实几何对应：在 Kawamata 的椭圆三维例子上，我们重新算出完整相对群和锥；实际有效 movable 锥有普通域，而整个闭 movable 锥的有理包只有弱域，任何有限指数子群都不能得到普通域。另一四维例子在非 \(\mathbb Q\)-阶乘底上真的有有效可动直线及平移位移，却仍有普通域。它说明“有线性部分”不是反例，必须检查商作用是否忠实、升回来的锥是否有效，以及全部实边界点。

还有一个更早的表述障碍：所构造的非 \(\mathbb Q\)-阶乘 klt 六维对有一个保持原边界系数的伪对合，把无基点 Cartier 素除子送到非实 Cartier 的 Weil 素除子。因此原题若在全部非 \(\mathbb Q\)-阶乘源上直接使用 Cartier 空间，甚至要先说明全 PsAut 如何作用。后来给出内在 Weil 数值空间及 Cartier 切片的修正，并在该例中验证；这不是对任意源的桥已经完成。

这些检验改变了选路：我们不再从几何泛纤维的格群直接跳到总空间，也不从弱域直接宣布普通域。闭锥、有理包、实际有效锥，三个对象必须逐个处理。[1]

## 二、相对路线的核心：把有效 Picard 纤维写成真实平移的像

先在连通射影态射、正规准射影底、\(\mathbb Q\)-阶乘 klt 总空间的范围工作，保留原实边界。设 \(k=\mathbb C(S)\)、\(F=X_\eta\)。有两个不同的问题：\(F\) 的真实 \(k\)-变换能否延拓；以及总空间的数值类在泛纤维上丢掉了什么。

第一个问题有一个很干净的双向迭代论证。将边界在保持系数相等关系的有理仿射空间内有理化，取工作对的有理多典范形式 \(\Phi\)。对保持泛纤维对的变换 \(g\)，有 \(g^*\Phi/\Phi=r_g\in k^*\)，于是对总空间上任一有中心的除子赋值，
\[
 A((g^i)_*v)=A(v)+i\,v(r_g)/m\qquad(i\in\mathbb Z).
\]
klt 使左侧对正负所有整数都为正，故斜率只能为零。再固定有限个对数差异数不大于一的例外赋值，连同其各自底中心上有限个源素除子，得到一个真正延拓为总空间伪自同构的有限指数子群。有限指数不能普遍改成等号，Kummer 纤维上的二挠平移给出了不延拓的检验例。

第二个问题不能简写成“核都是竖直除子”。令 \(T\subset V\) 为竖直素除子张成的空间，\(L=V/T\)，\(R=N^1(F)_{\mathbb R}\)。实际泛纤维线丛给出
\[
 0\longrightarrow U\longrightarrow L\xrightarrow{\pi}R\longrightarrow0,
 \qquad U_{\mathbb Q}=\operatorname{Pic}^0(F)(k)_{\mathbb Q}/K_0,
\]
其中 \(K_0\) 是总空间相对数值平凡类的实际泛纤维限制。我们另造了光滑椭圆三维例子：所有竖直除子的相对类为零，但一个水平、泛纤维次数零的除子仍在例外曲线上有负交。它否定“泛纤维数值核由竖直类生成”的捷径，并未否定外部文献的泛纤维轨道结论。

真正可用的是连通自同构阿贝尔簇 \(H\) 的轨道 Picard 映射
\(u_D(h)=h^*D-D\)。用一个 ample 类归一化，得到依赖数值参数 \(d\) 的有理自伴随算子族 \(T_d\)，有效参数对应半正定算子。关键补丁是证明 \(K_0\) 对完整相关有理端同态代数不变；为此构造真实的 \(k\)-态射，再在解消图上用两种符号的负性引理保住相对数值平凡性。这些辅助态射并没有被冒充成伪自同构。

随后得到一条决定性等式。存在一个同时适用于全部面的有理截面 \(s\)，使
\[
 p(C_B)\cap\pi^{-1}(d)=s(d)+\operatorname{im}T_d. \tag{1}
\]
直觉上，有效类的 degree-zero 扭曲恰好来自真实平移，而非任意 Picard 扭曲。若 \(d=\sum a_i d_i\)、\(a_i>0\)，半正定性给
\(\ker T_d=\bigcap_i\ker T_{d_i}\)。在这个共同核上，有效且数值平凡的限制必须是平凡线丛。反方向把一个实平移向量写成整数单位立方体顶点的凸组合，每个顶点都是实际群元素的幂。删掉零系数后重做同一论证，便覆盖降秩边界；没有拿内部的结论做未经证明的连续延伸。[2]

## 三、从覆盖到普通域：有限不等式怎样穿过降秩面

式 (1) 还不是基本域。实际延拓平移在 \(U\) 中形成满格 \(\Lambda\)，余下的核是它的有限扩张。调整截面后，平移中心集合 \(\mathcal S\) 是有限个 \(\Lambda\) 陪集。对泛纤维的一个有理多面室，考虑
\[
 2\langle m,w\rangle\le\langle m,T_dm\rangle\qquad(m\in\mathcal S). \tag{2}
\]
它表示：在 \(U/\ker T_d\) 的正定距离下，零是最近的轨道中心。

这里最值得移植的是有限性证明。取参数室的有理生成元 \(d_i\)，令 \(q_i(m)=\langle m,T_{d_i}m\rangle\)，同时清分母。各 \(q_i\) 非负，而其和正定。在模 \(2\Lambda\) 的每个剩余类内，用 Dickson 引理只保留坐标逐项极小的整数元组；每个元组又只有有限个格代表。对未保留的 \(m\)，选同余的 \(b\) 逐项不增，写
\[
 m=(m+b)/2+(m-b)/2.
\]
平行四边形恒等式使两个新向量的总范数严格下降，并且两条不等式相加推出原不等式。因此一份有限列表同时控制整个参数室，而非给每个参数各选一份列表。

降秩面上，对核内格向量的正负两条不等式迫使 \(w\perp\ker T_d\)，正好落回式 (1) 的有效纤维。最近点存在，因为该核有理，投影格仍离散。最后只剩有限稳定子，按一个有理线性函数的有限轨道取最大值再切割，得到普通域。

升回 \(V\) 还需支付竖直核。一般证明使用一条真正的 ample scaling 射线：若 \(g\) 只造成竖直位移 \(t\)，则 \(g^ia=a+it\)。同一小参数区间的标记好模型及实际截面代数先迫使 \(g\) 正则；正负迭代的 nef 极限再给 \(\pm t\) nef，故 \(t=0\)。没有从一参数有限性推断任意多参数 geography。

这给出的全维相对结论是一个**联合条件定理**：必须同时有相应纤维维数的有效 klt 好模型，以及实际 \(k\)-泛纤维 movable 锥的多面覆盖，才能推出实际相对 A、B 和 Li 范畴内两种未标记有限性。nef 部分由有限个标记 ample 室得到；目标有限性则把一个实际半丰除子的截面代数带到固定模型，再按有理 nef 室的有限个面分类。两个数值等价的不同线丛没有被直接认作同一截面环。以点为底时，第二项本来就是绝对轨道输入，所以这个定理没有暗中证明一般绝对猜想。[2]

这里两类有限性分别问：允许不抽取除子的双有理标记后，有多少种弱模型；从这些弱模型出发，又有多少种正规连通收缩目标。两者都忘掉标记，按相应的同构类计数。固定一个源的收缩有限，尚未回答所有弱模型的目标是否有限。

## 四、已经落地的高维子类，和绝对问题的另一道门

阿贝尔 torsor 泛纤维使上述两项条件可用既有定理核实，得到没有纤维维数、不规则度或相对 movable 线性部分限制的 klt 子类定理。其增量在实际 \(k\)-群、实有效边界、有限指数平移格和 Li 的弱模型目标接口；阿贝尔算术锥定理与好模型结果属于借用的输入。

我们又走了一步绝对化：若绝对 klt 实 Calabi–Yau 对的 \(-K_X\) 半丰，且实际反典范收缩的几何泛纤维是阿贝尔簇，则得到绝对 A、B 和两种有限性。关键不是把相对数值空间等同绝对空间。先固定一个相对好模型，在它的半丰像上加入足够大的底 ample 扭曲，使伴随类全局半丰；随后才选小边界参数，用同支撑好模型定理回到原伴随类。另一边在有限生成算术域的实际 Picard 空间用有限平移立方体覆盖，再回到复数域上的全局 geography。

这条定理已扩展到几何泛纤维具有指定有限准 étale 乘积覆盖的情形：阿贝尔因子、光滑 K3 因子，以及正文允许的光滑 IHS 因子。最后一类逐因子要求属于 \(K3^{[n]}\)、广义 Kummer、OG6、OG10 类型，或指定 spread 的很一般复成员满足 \(b_2\ge5\) 或 Picard 数一，且其闭 movable 锥中没有非零有理 BBF 各向同性类；不能改写成任意 hyperkähler 纤维。它们都要求实际反典范半丰收缩，不能移除这一条件。[3]

另一道绝对入口来自 ample 整格点。固定体积的轨道有限性不等于整个锥的基本域；还需要控制整 ample 凸包顶点的顶自交，并处理有理 nef 类的数值效性。有限 ample 整帧判据把这件事做成可检验的几何实现条件：若格变换把一整帧送入 nef 锥，且其和的顶自交有统一界，则只落在实际系数保持自同构群的有限多个陪集中。无穷多个正幂通过测试时，一个正幂才被迫来自真实自同构。

在 Lorentz 二次型幂的交多项式下，适当壁法向量界能控制顶点；除子型壁可由横截曲面伴随约束，某些四维小收缩曲面可由余法丛 Chern 界约束。但小收缩壁的一般界和各向同性非消没仍未付。早期二元三次 Pell 数据通过了若干格与 Hodge 数值测试，却没有几何实现。我们随后利用相邻 flop、Riemann–Roch、jet 和实际曲线族排除其中的精确数值型。这段失败教会我：一个漂亮的 Pell 作用既不自动几何，也不是反例。[4]

## 五、秩二把困难压成端点，但两种端点要分开

零边界三维的一个重要贡献是：在绝对射影 \(\mathbb Q\)-阶乘 klt、\(K_X\equiv0\)、\(\rho=2\) 下，闭 nef 两边有理。证明的困难在假想无理非大射线：选单侧最佳逼近的 Cartier 记录，Riemann–Roch 把三次体积和 Chern 线性项放在同一尺度；jet 不分离产生有界次数覆盖曲线，两种数值不同的曲线族再在同一个记录除子中迫出过多素曲面。奇异推广使用固定源 Weil 格的统一分母及指数一覆盖，但始终在原秩二平面计数，并未假设覆盖保 Picard 数二。这一步本身不赋予有理零体积边界有效代表。

非零有效边界在任意维提供额外方向 \(d=[-K_X]=[\Delta]\)。减小边界跑非伪有效 MMP，在第一次数值仍为二的非小收缩处，扫过除子或全空间的曲线给 movable 锥一个支撑泛函。这识别的是原标记上的**相反** movable 端点。由此得到这整个绝对子类的实际 A、B；固定源收缩最多四类。模型有限性的唯一剩余型是非大 movable 反典范端点是否在某个 SQM 上 nef。通过维数五及 \(\kappa(-K_X)\ge\dim X-3\) 的具名存在定理可付掉；一般高维仍是一个有效 klt 扰动对的模型存在问题。[5]

后来 MRC 路线又排除了一大片残余情形。令 \(b\) 为所有连通有限准 étale 覆盖的光滑双有理模型之最大有理连通商的基底维数的最大值。若 \(b>0\)，实际乘积覆盖和秩二限制迫使反典范方向本身半丰，得到任意维的 A+B+C，且每个非抽取弱模型都与原源同构。这不仅包含正增广不规则度。合并前面的维数和 Iitaka 范围，尚未解决的这一支可以限制为 \(b=0\)、\(n\ge6\)、\(0\le\kappa(-K_X)\le n-4\)，以及仍未找到 nef 小修改的非大 movable 反典范端点；每个连通有限准 étale 覆盖的光滑模型都须有理连通。这个转向改变了继续研究的对象，并非又计算了一个例子。[5]

为什么又转向有界极化？在固定 \(X\) 的闭 movable 锥有理多面时，若某标记 SQM 有 ample 整 Cartier \(A\) 且 \(A^n\le V\)，其变换 \(D\) 属于原源固定离散 Weil 格。各有理 facet 上，内部格点距壁至少一，所以有固定 \(\epsilon>0\) 使 \(D-\epsilon H\) 仍可动。可动体积不等式
\[
 \operatorname{vol}(M+sH)\ge s^nH^n+n s^{n-1}H^{n-1}M
\]
遂给 \(H^{n-1}D\) 的线性 \(V\) 界。次数控制范数，故只有有限个标记类；同一个实际除子的 Veronese 截面环恢复同一个标记模型。

这证明的是“**给定体积界则有限**”。在上述秩二非零边界残余类，所有模型的最小 ample 整顶自交统一有界、标记 SQM 有限、端点在某 SQM 上 nef、原实边界未标记弱模型有限，四者等价。没有给出所缺的上界。接近端点的斜率 \(t\) 还迫使极化体积至少 \(c/t\)；在一个已解决的乘积例子上也可见这种增长，所以随手选的极化变大不能否定“最小值有界”。实际行列式 flip 家族把端点做成生成的，并算出指定六维三个弱模型的最小次数 \(18,54,180\)，是这个接口的正检验。[6]

接下来，素除子正规化上的固定 ample 扭曲增长，把端点问题推向伴随与截面提升。在实际光滑反典范铅笔、Iitaka 维数一、光滑整余维二**方案**基中心 \(Z\) 下，若 \(K_Z\) 非伪有效，或任一正 plurigenus 非零，则 Demailly–Hacon–Păun 延拓可压掉多余增长，给出实际小半丰端点。我们逐步处理节点、\(A_2\)、指定 klt 中心和孤立 hypersurface 奇点；普通高重点的 trace 与环境平行向量场带来排除。但 degree 一、二的简单椭圆中心确实存在于原光滑秩二四维铅笔中。它们不是可一概排除的坏奇点，后来成为完整 scroll 与商模型的起点。[7]

## 六、Chern-null 线：当时的反例候选，后来合成改变了什么

独立线追踪过这样一个尖锐假想：光滑单连通射影三维、\(K_X\equiv0\)、\(\rho=2\)，有有理 nef \(L\) 满足
\[
 L^3=c_2(X)L=0,\qquad L^2\not\equiv0. \tag{3}
\]
当时 nef 有理性已经把注意力引到实际效性。式 (3) 若有有限实有效表示，可在同一有限支撑上有理化，再用三维 log abundance 得到 genus-one 收缩。秩二迫使所有纤维等维；Oguiso 的既有 \(c_2\)-收缩障碍及基的指数盖纯性却禁止它。因此式 (3) 的实现必然数值无效。两类真实数值群又有限；实际锥含趋于 \(L\) 的 ample 点而遗漏 \(L\)，不闭，有限个闭多面锥的翻译不可能覆盖。这是条件性反例机制，绝不是已经找到三维反例。

独立线进一步假定相反边已有实际 K3 铅笔，研究它能否承载这样的 \(L\)。四次、六次和原始平方八的排除不是只检查光滑纤维：必须同时控制原重纤维、非正规退化、basepoint 和 Picard 跳跃。一个可复用机制是先用垂直切丛的相对判别式不等式，迫使原纤维约化正规且仅有孤立 hypersurface 奇点；原 Milnor 总额为 \(48\)，有一个二重值时为 \(36\)。另由阈值与 Milnor 的比较得到正的半稳定 Hodge 次数，排除全部等周期分支。之后才能把特定 K3 模空间有效行列式截面沿实际 Hilbert 平滑片延伸，并以其负的全局线丛次数矛盾。

平方十则进入分裂 \(V_5\) Mukai 包络。所选基次数三方程有一个原体积形式迹的单零点。正规性、判别式次数 \(84\) 及切向次数 \(47\) 把局部所需接触压到 \(204+\mu_X(x)\)。同一提升 \(A=L_0+nF\) 的原七列和二十二列截面格必须同时满足
\[
 \ell_1=7(n-1),\qquad \ell_2=44n-25. \tag{4}
\]
只满足一个格或只找到一个形式零体积赋值都不够；另一个原函数域素因子若也是零体积，或原纤维有错误重数，就已失败。这个组合排除了约化首支、若干二重曲线及整组原系数族。最新已复核 I38 处理移动尖点的全部指定三十二系数，下一残余参数是 \(c=-27/8,\gamma=-1/3\) 的特殊轴；其它首 jet、包络和紧致实现并未由这些局部计算穷尽。[8]

现在必须说明一次真正改变判断的后来输入。存档的三维合成接受 Boss3 A13 的**同一实际多截面、两侧统一有界轴**，Boss1 A20 又对其三维重建作了专门核查。这个输入可为每条已给有理 nef 射线造数值有效代表。升到指数一盖及 terminalization 后，写 \(P=f^*L\)、\(Q=r(P+tJ)\)，两侧实际有效 Weil 轴满足
\[
 D_1-D_2\sim\pm eP,\qquad Q^2D_i\le C.
\]
若 \(\nu(L)=2\)，整交数 \(P^2D_i\) 因 \(r\to\infty\) 必为零；若 \(\nu(L)=1\)，固定正体积窗使 \(r^2t\to\infty\)，故 \(PJ D_i=0\)。推下后至少一轴非零；原秩二平面的相关非零泛函以 \(\mathbb RL\) 为核，给 \(L\) 的正有效有理代表，再用三维丰沛得到半丰数值代表。

因此，在接受这份准确双轴输入的合成中，式 (3) 已由“必无效”和“有有效代表”的冲突排除，三维秩二绝对 A 得到补齐。这里借用了 Boss3 的承重构造，不能把整项归为 Boss1 新证明；也不能把独立隔离线仍在做后继局部题，误写成 Main 对同一反例的判断没有变化。保留这些 K3 工具的理由，是它们给出独立几何压力测试和可迁移的退化控制，而不是重新宣称该合成内仍有一个已知可能的反例。

更不能把这个结论推到闭 movable 锥的全局外端。单个 nef 室的边有理且有效，不意味着所有小修改的并已接住两个极限端点。现有三维合成中，无限忠实数值 PsAut 分支可用秩二双曲作用及既有三维锥分解得到 B 和有限性；有限群分支仍要求两个**全局 movable 外端各自在某个 SQM 上 nef**。这是当前最清楚的主线缺口之一。[9]

## 七、升到四维后，为什么最终要计算导子和 Cartier 邻域

四维尝试沿用同一双轴的思想，但必须保存量词。所证高维步以准确三维共同双轴及其测量成员伴随大性为输入，在终端 \(\mathbb Q\)-阶乘、\(K_X\sim0\)、\(P^4=0\)、nef 维数四的尾项上，固定辅助整数以后再取足够晚的 \(Q=a(P+tJ)\)。九维双槽 Frobenius 行列式给 Seshadri 上界，五维实际槽的移动核须先按参数微分再限制到实际成员，才能得到一个真实整四维多截面和两侧轴
\[
 D_0-D_\infty\sim eP,\qquad Q^3D_i\le60(1/256)^4.
\]
两轴必须来自同一成员，不能把两个独立的数值估计拼起来。Picard 数二时它给数值效性；尚不等于原指定线丛有截面，更不等于一般四维丰沛。[10]

继续向半丰推进时，我们研究一个额外的几何入口：若已有实际 nef Cartier 素除子 \(T\equiv\lambda P\)，就研究其正规化 \(V\) 与导子 \(D\)。这不是由数值效性自动得到的条件；一个有效代表的素分量也不自动是 Cartier。伴随线是 \(K_V+D\)，在双曲面中心还保留真实法线范数
\(\operatorname{Nm}(N_{D/V})=K_Z\otimes\varepsilon\)，其中 \(\varepsilon\) 是排序二覆盖的符号线。丢掉这个二挠会制造假的嵌入。分裂水平双支在原四维曲面切片上被 Hodge 指标定理排除；连通排序需要检查重纤维的 Cartier 半纤维以及方案纤维的等变 Euler 迹，负 Hodge 符号也被排除。正属情形和若干标记循环情形可用实际低次连接映射证明半丰。混合导子即使解出 Picard 范数，也可能被其真实二次曲线判别除子挡住。

其中选定的交叉三次夹合来自 \(w^3=(z^2-1)/z\)。这里转入一个另有假设的几何子问题：A34/A35 的紧致命题固定 \(\nu(T)=2\)，并不继承上文尾项的 nef 维数 \(n(P)=4\)。数值维数 \(\nu\) 与 nef 维数 \(n\) 必须区分。已复核 A34 构造了实际射影中央夹合，计算法线乘积由 \(dz/z\) 实现并保留换支负号，证明单位 Cartier 首微分为零，且同一首邻域可延到二阶。对于另行假定存在的射影终端、\(\mathbb Q\)-阶乘、秩二四维紧致环境，且 \(K_X\sim0\)、给定实际 nef Cartier 素除子 \(T\)、\(\nu(T)=2\) 和原光滑横截双中心，它排除正增广不规则度、K3×K3 或不可约辛覆盖，只留下严格 Calabi–Yau 四维类型。

最新 A35 **仍是待完整承重的作者稿**。它给二元四次代数环境
\[
 u^2=(S+c\tau A^2B)^2-4\tau U^2A^2B,
\]
沿实际奇异曲线解消后，中间光滑图为 \(x=hr,y=hl,\tau'=rl\)。稿件据此构造兼容全阶参考邻域，计算固定首阶后的二阶选择六维、能延到三阶者恰为一个五维仿射超平面；某个标准分歧喷射给实际非零障碍值 \(27\)，所以不能用障碍群维数代替实际类计算。

该稿另证明一个条件性紧致结论：在上一段紧致假设、特别是 \(\nu(T)=2\) 下，三次和四次截面可提升；同次比有非恒定剩余 \(X^3\)，另一个函数沿 \(T\) 正赋值，两者代数独立，遂有 \(\kappa(X,T)=\nu(T)=2\)，从而半丰并有一般阿贝尔曲面的曲面收缩。这会排除额外满足 \(n(T)=4\) 的同一候选，却不排除 \(n(T)=2\) 的紧致实现，也不构造这种实现。非参考邻域的四阶括号误差、代数化和后一种严格 Calabi–Yau 紧致存在仍是各自问题。此处得到的是对指定几何的条件性约束，不是一般四维尾项的统一解答。[11]

## 八、完整商模型让“真实群与目标”成为能逐项算清的对象

简单椭圆中心的 scroll 并没有止于局部奇点。它们给实际光滑四维 \(U\)、两条真实素边界 \(P_b,P_c\)、\(-K_U=\xi-H\) 及完整二元环 \(\mathbb C[b,c]\)。指定反典范 flip 后的另一模型与非 \(\mathbb Q\)-阶乘壁目标都能由完整截面环识别。把它与椭圆幂相乘，再按有限平移和四维对合自由商，便得到可完全检验的高维绝对与任意固定底相对例子。

困难在这里换了形式：极化的平移不变性不等于真正下降。把第 \(i\) 个椭圆平方上的整极化写成对称矩阵 \(\left(\begin{smallmatrix}a_i&b_i\\b_i&c_i\end{smallmatrix}\right)\)。B34 的两个非同源非 CM 椭圆平方上，两个二挠生成元分别有非交换 theta 提升，但其外积的总交换子可以相消。真实下降格不是分别要求两块下降，而是
\[
 a_1,b_1,a_2,b_2,c_2\equiv0\pmod2,\qquad a_1+a_2\equiv0\pmod4,
\]
\(c_1\) 自由，指数为 \(64\)。所有次数、四个总字符，以及真实连接核上的挠与非挠扭线都保存在分次代数中。否则某些看似可缩的数值核并不产生所声称的映射。

另一个可迁移教训是：**目标 Albanese 同构还没有认出目标**。对投影后的原周期格 \(\Lambda\)，真实 Albanese 周期为 \(\Lambda_z=\Lambda+\mathbb Zh_a+\mathbb Zh_b\)；非平凡纤维扭曲还记住 \(\mu(h_a)=1,\mu(h_b)=0\) 的连接二次场。两个 rank-one 椭圆投影可以有同一 \(\Lambda_z\)，却有不同 \(\ker\mu\)。目标同构既须有双向周期格等式，也须保持这个字符。对一个给定非连通底，最后那条有限 Stein 尾的具体域包含还会改变允许的同构；不能只报连通 Stein 底上的群。

在准确 B34 八维作用中，这些比较给出 \(77\) 个未标记连通正则目标、\(3\) 个弱目标、\(2\) 个 \(\mathbb Q\)-阶乘对数极小模型，以及每个原固定底和有限尾上的实际群、普通域和计数。普通实边界保留半正定形式的有理 radical；二元室 \(b\ge0,a\ge b,c\ge b\) 配合第一块 \(a\ge2b\) 给实际群的分离。

后续 B35 的双剪切作用和 B36 的互补核作用各有新原始周期数据，分别提出 \(92\)、\(98\) 个正则目标；它们在最新快照仍待完整不同作者承重，不能当作 B34 的已批准加强。B35 的任意椭圆幂限制族同样待核。数字变化源于换了作用及字符，不是同一空间的有限性逐轮变强。B36 同椭圆 \(E^4\) 后继已有混合 theta 格指数 \(1024\) 与分式导数，较高保留秩还在后继任务中。[12]

## 九、现在怎样继续，哪些工具可被其他路线直接取用

若我面对的是相对不规则性，我会先实际构造式 (1) 的 Picard 纤维与延拓格，再核查全部降秩 radical；若只有商锥覆盖，式 (2) 的有限最近点不等式可以接手，但其全部几何输入必须先成立。若我面对非大模型端点，我会先判断是否能在同一源得到有界实际双轴，或在实际素除子上压低固定 ample 扭曲增长；单一体积不变量与单个邻域模型都不足。若我需要区分商的收缩目标，我会同时保存周期格、连接字符场和最后有限尾，而不只比较目标数值空间。这三种机制分别解决群实现、边界效性、目标识别，合起来才可能接近 A+B+C。

最新保存记录为独立 I38、informed-a A35、informed-b B36 已返回；I37/I38/A34/B34 的完整正式副本已有准确复核与登记。I39、A36、B37 的记载只定位后继委托，不在此宣称旧代理仍在线或已经完成。它们分别针对特殊第一 jet 轴、非参考四阶 Cartier 障碍与 B35 承重、同椭圆混合高秩与 A35 承重。

整条主线仍需要新思想的地方，是一般几何纤维的真实轨道覆盖、有效好模型的全维输入、有限数值群下未落入任何室的全局 movable 外端，以及原题非 \(\mathbb Q\)-阶乘表示和非连通态射的准确桥接。所读三维合成提供一个特别明确的下一题：在一个真实有限数值 PsAut 的零边界秩二三维上，证明两个全局外端分别落入实际 nef 室，或找出阻止落室的几何机制。这个题不能用“每个现有 nef 室已经解决”回答。

## 文献与存档入口

以下引用为本报告实际读取的主干；外部结果的版本、证明和复核范围以各正文具名引用为准。原始任务为 `MKC-ULTIMATE`，原题哈希见 [research-spec.json](../../research-spec.json)。

1. [定义](../../state/definitions.md)、[普通域与表示精度](../../state/formulation_precision.md)、[几何表述障碍](../../state/geometric_formulation_obstructions.md)、[Weil 表示与 Cartier 切片](../../state/weil_movable_representation_and_cartier_slices.md)。
2. [阿贝尔泛纤维 klt 定理](../../state/abelian_generic_klt_cone_domains.md) §§2–8；[一般条件 operator 定理](../../state/general_klt_relative_conditional_domains.md) §§1–8。关键超边 `mkc-general-klt-conditional-contribution` 保留两项共同前提。
3. [反典范阿贝尔绝对化](../../state/anticanonical_abelian_absolute_domains.md) §1–3；[阿贝尔–K3 乘积覆盖](../../state/anticanonical_abelian_k3_quotient_absolute_domains.md)；[指定 IHS 扩展](../../state/anticanonical_abelian_ihs_quotient_absolute_domains.md)。
4. [绝对整帧与 Pell 原稿 A3](../../../../research/workspaces/ultimate-boss1-20261129/informed-a/round003.md)；[独立算术与三维记录 I6–I11](../../../../research/workspaces/ultimate-boss1-20261129/independent/journal.md)；[奇异秩二 nef 有理性](../../state/rank_two_klt_threefold_nef_rationality.md)。
5. [非零边界秩二定理](../../state/nonzero_boundary_rank_two_domains.md) §§4–7；[MRC 与移动射线](../../state/nonzero_boundary_mrc_and_moving_rays.md) 定理 1、§7；[三维非消没与数值维数一](../../state/threefold_nonvanishing_and_nu1_geometry.md)。
6. [有界极化与端点等价](../../state/bounded_polarization_marked_models_and_rank_two_endpoint.md)；[行列式 flip](../../state/determinantal_anticanonical_flip_and_model_minimum_degrees_v2.md)；[实际标记泛纤维极化](../../state/marked_generic_polarizations_and_crepant_refinements.md)。
7. [反典范铅笔基中心](../../state/anticanonical_pencil_base_nonvanishing_and_endpoints.md)；[孤立 hypersurface trace](../../state/anticanonical_isolated_hypersurface_log_canonicity.md)；[度一、二椭圆 scroll](../../state/anticanonical_degree_one_two_elliptic_scrolls.md)。
8. [Chern-null 条件障碍](../../state/chern_null_rank_two_geometry.md) §§1–4；[原 K3 纤维正规性与变动](../../state/k3_fibre_normality_period_variation_and_degree_eight.md) §§1–3；[三次弧与截面格](../../state/k3_cubic_arc_section_lattices_and_excess_contact_v2.md)；[最新 I38](../../state/k3_first_jet_triple_offsets_and_exceptional_axis.md)。
9. [三维秩二合成](../../state/rank_two_threefold_cone_synthesis.md) 全文，尤其 §§3–5；[Boss1 双轴聚焦复核 A20](../../../../research/workspaces/ultimate-boss1-20261129/informed-a/review_threefold_bounded_signed_axes_r20.md)；其中 Boss3 A13 是借用的核心输入。
10. [三维测量成员伴随大性](../../state/threefold_adjoint_bigness_from_bounded_axes.md)；[四维单点阶尾项](../../state/fourfold_one_point_multiplicity_from_bounded_axes_v2.md)；[九维固定项行列式](../../state/ninefold_frobenius_determinant_fixed_fourfold_term.md)；[五维槽与四维同轴 V2](../../state/fivefold_slot_multiplicity_and_fourfold_signed_axes_v2.md)。
11. [Cartier 半纤维与 Hodge 符号](../../state/fourfold_cartier_half_fibres_and_hodge_signs.md)；[A34 交叉 Cartier 邻域](../../state/fourfold_crossed_cartier_neighbourhoods_and_holonomy.md) §§1–4；[待承重 A35](../../../../research/workspaces/ultimate-boss1-20261129/informed-a/crossed_quartic_ambient_and_third_cartier_defect_r35.md) §§2、6–8。
12. [B34 联合 theta 与字符场](../../state/joint_theta_descent_and_projected_character_fields.md) §§3–10；[待承重 B35](../../../../research/workspaces/ultimate-boss1-20261129/informed-b/doubly_sheared_original_targets_and_finite_tails_r35.md)；[待承重 B36](../../../../research/workspaces/ultimate-boss1-20261129/informed-b/complementary_kernel_original_targets_and_character_fields_r36.md)。
13. 路线恢复依据：[Main journal](../../../../research/workspaces/ultimate-boss1-20261129/main/journal.md)、[独立线 journal](../../../../research/workspaces/ultimate-boss1-20261129/independent/journal.md)、[informed-a journal](../../../../research/workspaces/ultimate-boss1-20261129/informed-a/journal.md)、[informed-b journal](../../../../research/workspaces/ultimate-boss1-20261129/informed-b/journal.md)及[109 次返回的准确快照](../../../../research/workspaces/ultimate-boss1-20261129/main/round036_109_completed_four_publications_checkpoint.md)。最新派工 notes 见 `research/runs/ultimate-boss1-20261129/run.json` 所列四份记录。

**报告身份说明。** 本文由一名从空白上下文开始的子代理，根据上述已经保存的 Boss1 原题、工作日志、最新 notes、关键证明和超边重建并独立综合写成；它不是仍在线 Boss1 本人的发布，也没有绑定或修改 Boss1 的真实研究身份、RUN 或数学登记。各具体证明的原作者与借用来源保留在所引正文中。
