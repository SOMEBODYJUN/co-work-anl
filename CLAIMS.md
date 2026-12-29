# Claim Ledger · 精确身份与证据

本页的“稿内证明”指可阅读的证明文本，不代表全部已重新独立验真；“内部审计”也不是外部同行评审或优先权确认。对同一编号的量词、域、假设或结论作任何改变，须另立版本。依赖和合取关系见 [超边图](research/HYPERGRAPH.md)；原稿路径与版本见 [SOURCES.md](research/SOURCES.md)。C01–C08 保留初始身份；后续版本按新的精确对象逐项进入，历史同号不得直接合并。

## C01 · 全图 RL 的 Cayley 坐标

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain**：非空关系 \(F:H\rightrightarrows H\)，实 Hilbert 空间 \(H\)，\(\lambda,L>0\)，\(0<\gamma<1\)。在**每一对**图点 \((x,v),(y,w)\) 上有 \(\|(x-y)-\lambda(v-w)\|\le L\|(x-y)+\lambda(v-w)\|^\gamma\)，当且仅当 \(D=\{x+\lambda v:(x,v)\in\operatorname{gph}F\}\) 上 \(C(x+\lambda v)=x-\lambda v\) 良定且为 \(L\)-Hölder；反向图重建为 \(((p+C(p))/2,(p-C(p))/(2\lambda))\)。若 \(D=H\) 则图在**同一固定参数**下 maximal。
- **Dependencies / Evidence**：图点求和、求差和同输入唯一性；[9/23 TeX Lemma `cayley`](history/sources/次单调论文研究/最新成果/Holder_RL_Formal_Manuscript.tex) 直接给出双向证明。反向“任何极大图必满域”的同常数扩张已在 [HE-EXTENSION](research/canonical/holder_extension.md#he-extension) 从 Hilbert 雪花正性及[一手 Kirszbraun 引文](research/LITERATURE.md#lit-alm-2021)单独重写。
- **Objections / Status / Scope**：`derived-checked` 仅针对剪切代数及已核的同常数扩张条件；只说固定参数的 graph-maximal，绝不等同于极大单调；局部图块须重新声明量词。

## C02 · 9/18 局部 RLEB–PPA 收敛（原稿版本）

- **Status**：`candidate`。

- **Exact Statement / Objects / Domain**：\(X=\mathbb R^n\)，\(F:X\rightrightarrows X\)，\(\lambda>0\)，非空闭 \(S\subset F^{-1}(0)\)，图块 \(\mathcal G\)、开域 \(U\)、\(0<\gamma\le1\)、\(L\ge0\)、\(R,\bar t>0\)，非减 \(\psi(0)=0\) 且原点连续，\(0<\kappa<1\)。A1：\(U_R\) 上局部 range coverage 且每个输入有图块中的最近零点；A2：\(\mathcal G\) 在尺度 \(R\) 满足 all-pairs RL；A3：实际输出上的 \(d(y,S)\le\psi(r_F(y))\) 及 gauge domain；A4：对 \(0<t\le R\)，\(\psi((t+Lt^\gamma)/(2\lambda))\le\kappa t\)。初值还需 \(d_0\le R\) 和 \(\mathcal L(d_0)=\tfrac12[d_0/(1-\kappa)+Ld_0^\gamma/(1-\kappa^\gamma)]<\operatorname{dist}(x^0,X\setminus U)\)。
- **Conclusion**：唯一的**局部** \(J_{\mathcal G}\) 轨道无限继续、留域、有限长度、收敛到 \(S\) 中一点；\(d(x^k,S)\le\kappa^kd_0\)，且 \(\|x^\infty-x^k\|\le\tfrac12[\kappa^kd_0/(1-\kappa)+L\kappa^{\gamma k}d_0^\gamma/(1-\kappa^\gamma)]\)。允许多选择版本改用每个合法 transition 的共同 anchored 估计，不能把多值图与单值局部 \(J\) 混同。
- **Dependencies / Evidence**：C01 的局部形式、一步能量和 \(s\le(d+Ld^\gamma)/2\)、真实输出残差、A1–A4、归纳留域；[9/18 原投稿 ZIP 的 `sections/theorem_spine.tex`](history/sources/次单调论文研究/分类集研究/RLEB_LT_operator_space_research_asset_v1/RLEB_LT_operator_space_research_asset_v1/06_RELATED_MANUSCRIPT_ASSETS/source_inputs/RLEB_PPA_submission_assets_2026-09-18.zip)。
- **Objections / Status / Scope**：`candidate`：有稿内证明及内部语义核对，尚未重审全部证明。\(r_F\) 为全部输出纤维的 inf；没有额外证明 \(J_{\mathcal G}=J_{\lambda F}\) 时，不得把定理写成全算子完整 resolvent 结论。旧稿中的数值兼容常数不能代替实际收缩率。

<a id="c02-v2"></a>
## C02-v2 · 同图块单值局部 RLEB–PPA 条件定理

- **Status**：`derived-checked`，仅针对以下单值图块版本；C02 原稿的其他身份保持 `candidate`；本轮真残差多选择版本单独登记为 C02-v3。
- **Exact Statement / Objects / Domain / Quantifiers**：在 \(\mathbb R^n\) 固定同一 \(F,\mathcal G,S,U,\lambda,L,0<\gamma\le1,R,\bar t,\psi,\kappa\)，其中 \(S\subset F^{-1}(0)\) 非空闭、\(U\) 开、\(\psi:[0,\bar t]\to[0,\infty)\) 非减、\(\psi(0)=0\) 且在零连续、\(0<\kappa<1\)。对每个 \(x\in U_R=\{x\in U:d(x,S)\le R\}\)，同一图块有 proximal 输出和最近零锚 \((p,0)\)；该图块的每个适用输入点对满足尺度 \(R\) 的全对 RL；每个实际输出满足完整真残差 EB；\((R+LR^\gamma)/(2\lambda)\le\bar t\)，且全部 \(0<t\le R\) 有 \(\psi((t+Lt^\gamma)/(2\lambda))\le\kappa t\)。对每个 \(x^0\in U_R\) 再要求 \(\mathcal L(d_0)<\operatorname{dist}(x^0,\mathbb R^n\setminus U)\)。则唯一图块轨道无限继续、留在 \(U_R\)、有限长并收敛到 \(S\)；\(d_k\le\kappa^kd_0\)、\(s_k\le(\kappa^kd_0+L\kappa^{\gamma k}d_0^\gamma)/2\)，到极限的尾界为 \(\mathcal L(\kappa^kd_0)\)。其中 \(\mathcal L(d)=\tfrac12[d/(1-\kappa)+Ld^\gamma/(1-\kappa^\gamma)]\)。
- **Dependencies / Evidence**：[R01 代数与 R02 归纳证明](research/rleb_ppa.md#r02-proof) 从同图块零锚、平行四边形、真实输出 EB、严格预算和 Euclidean 完备性逐步重建；[C136](research/canonical/solution_selection_rates.md#ss-rleb-ball) 再加共同球条件才给统一尾与极限选择模。历史原稿仅是来源线索。
- **Counterevidence / Objections / Scope**：局部单值只对 \(\mathcal G\) 有效；完整 \(J_{\lambda F}\) 可在同输入有额外分支，需在共同可达输入上另证全纤维一致。多选择 extension、能量分支 R03 及一般 Dini 版本不从本版本自动获得；本状态也不判新颖性。

<a id="c02-v3"></a>
## C02-v3 · 真残差与最近零锚下的全部允许近端选择

- **Status**：`derived-checked`，仅限本版本；不整体升级 C02 历史原稿，不认证新颖性。
- **Exact Statement / Objects / Domain / Quantifiers**：Euclidean X=Rⁿ，n≥1；F:X⇉X，λ>0，非空闭 S⊂zerF，U开；R,bart>0，L≥0，0<γ≤1，0<κ<1；有限非减 ψ:[0,bart]→[0,∞)，ψ(0)=0且零点连续。同一个允许关系在每个 U_R={x∈U:d(x,S)≤R} 上非空且包含于完整 J；每个允许输出 y 各有 p∈P_S(x) 满足 ||2y−x−p||≤Ld(x,S)^γ。实际输出满足完整真残差 EB d(y,S)≤ψ(r_F(y))，评价窗 (R+LRγ)/(2λ)≤bart；全部 0<t≤R 满足 ψ((t+Ltγ)/(2λ))≤κt。每个初值还须 ℒ(d0)<dist(x0,X∖U)，ℒ(t)=½[t/(1−κ)+Ltγ/(1−κγ)]。
- **Conclusion**：全部允许选择无限继续、留在 U_R、有限长并收敛到 S∩U；距离≤κᵏd0，步长≤½(κᵏd0+Lκγᵏd0γ)，尾≤ℒ(dk)≤ℒ(κᵏd0)。共同常数不要求共同极限。全对图块版为较强验证特例。
- **Evidence / Dependencies**：[自足陈述与有限前缀证明](research/canonical/true_residual_selection_rleb.md#trs-theorem)、[核心独立复核](发表成果整理/最终核心独立审查.md)、[正文主定理2.5](发表成果整理/RLEB/sections/theorem_spine.tex)。真残差与 C185 所选值 EB 的边界及完整多值见证均在规范页给出。
- **Scope / Objections**：完整 PPA 的所有输出须在全部使用输入上取允许关系=完整 J。Luke–Tam 的覆盖前提可按同域截断图复用；最近锚、真 EB、兼容、留域独立。既有允许转移收敛机制未被声称首创。闭图、唯一性、Hölder 与高阶真 EB 不自动提供输入邻域，见 [F16](FAILED_ROUTES.md#f16)。

<a id="c03"></a>
## C03 · 全局双向 simultaneous shadow

- **Status**：`derived-checked`；原全图 Hilbert 身份、同一正反影子、σ 族常数与任意维数统一最优性均有独立完整证明。
- **Exact Statement / Objects / Domain / Quantifiers**：实 Hilbert H，允许无限维及非可分；非空完整关系图满足固定 λ,L>0、0<γ<1 的全对全尺度 RL。R=L^{1/(1−γ)}。存在一个强单调双 Lipschitz 同胚 A:H→H，对每个原图点同时有 ‖v−A(x)‖≤R/(√2λ)、‖x−A⁻¹(v)‖≤R/√2。更一般每个 0<σ<1 有同一个 Aσ 及 GSH-3/10/11/13 的半径与常数；σ=√γ 最小化显示半径。
- **Definitions / Dependencies / Evidence**：[GSH-1–22 全部证明](research/canonical/global_shadow.md#gsh-object) 将任意指标集 ℓ²(D) 提升、任意 Hilbert 间同常数 Lipschitz 扩张的准确接口、双 Banach 反演、全图交叉配对和正则单纯形双向下界展开。C03 不依赖有限 QP 的 C19、graph-maximal、原图闭或 C04 的满纤维。[来源 S23 §3](history/sources/次单调论文研究/最新成果/Holder_RL_Formal_Manuscript.tex) 仅作同身份溯源。
- **Counterevidence / Scope**：1/√2 是所有有限维共同常数的最优因子，不决定每个固定维数最优值或 conditioning 锐性。保留指定图锚的不同命题由 [GSH-19–22](research/canonical/global_shadow.md#gsh-anchor) 另证最优因子 1；不能把它与无锚结论合并。逐图点界不提供原纤维非空、局部 RL 推广、真实逆分支选择稳定或外部新颖性。新增[结构先行攻击](research/novelty/2026_10_09/structure_prior_art.md)：弱双向影子为旧 Lipschitz 逼近加 Cayley 推论，精确 cross 为经典 Kirszbraun 提升推论；不能称新扩张原理。锐同底点表述的全球优先性仍未核。

<a id="c04"></a>
## C04 · 有限维完整纤维分类

- **Status**：`derived-checked`；原固定参数有限维双向分类在 FF1–27 完整重构并独立逐式接收，未扩大必要性的维数。
- **Exact Statement / Objects / Domain / Quantifiers**：固定 n≥1、λ,L>0、0<γ<1、R=L^{1/(1−γ)}。在 Rⁿ 的固定参数 graph-maximal 全尺度 RL 关系中，K 能作为某个关系的完整 F⁻¹(0)，当且仅当 K 非空紧且 diam K≤R；完整 F(0) 的对应门为 diam K≤R/λ。每个这样的关系对全部输入/输出有非空紧纤维；反向是每个合法 K 分别存在某个关系，不同时任意指定一个关系的两种纤维。
- **Definitions / Dependencies / Evidence**：[FF1–27 全部证明](research/canonical/finite_fiber_classification.md#ff-object) 给同参数 Cayley 极大性、显式有限维 Brouwer 闭球满射、properness/闭图/usc、完整纤维直径；Hilbert 投影短证明、凸包余量、全对正 bump、正权一致级数与无额外 fixed point；最后完整双向 pullback。原 S23 finite_geometry/margin/fixedset/fibers 仅溯源。该证明显式导入已声明前件的 Brouwer；不以 degree 摘要作为证明。
- **Counterevidence / Scope**：任意 Hilbert 空间上的紧 K 同常数 fixed-set 实现与双向实现是已证充分性；每个关系的纤维非空紧必要性只在有限维。实现图极大性允许最小 Hölder 常数小于参数上界 L，包括 singleton。R_K 的像只包含于闭凸包，未声称满射该凸包。graph-maximal 不是极大单调，不授予 PPA 真 EB、收敛、回缩、degree 数值或外部先行性。[Goebel2016先行桥](research/novelty/2026_10_09/structure_prior_art.md)已覆盖严格直径余量的紧固定集实现，候选差别收紧到精确最小 Hölder 预算和边界达到性；正式附件 Lipschitz 单值 F 加强本轮未接收。

## C05-v1 · 原关系局部值域的有限数据拓扑证书（9/25 稿候选）

- **Status**：`candidate`，仅保留 PDF 原稿的精确候选身份；C05-v2 的条件证明不是对原稿逐行验收。

- **Exact Statement / Objects / Domain**：\(F:\mathbb R^n\rightrightarrows\mathbb R^n\)，完整闭非空零集 \(S=F^{-1}(0)\)；\(\lambda,L>0\)，\(0<\gamma<1\)，\(q\gamma>1\)，\(\kappa>0\)，\(\phi(r)=(r+Lr^\gamma)/2\)、\(c=\kappa\lambda^{-q}\)。指定的实际 proximal 对应 \(T(p)\) 在相关窗满足 \((p-y)/\lambda\in F(y)\)、\(\|p-y\|\le\phi(d(p,S))\)、\(d(y,S)\le c\|p-y\|^q\) **对每个** \(y\in T(p)\)。两个非空紧有限多面体 \(A,B\) 且 \(A\subset\operatorname{int}B\)；\(T\) 在 \(A\) 某邻域 upper semicontinuous，且该邻域每个值非空紧 Čech-\(\mathbb Q\)-acyclic；经验证有限样本定义的包络在 A／B 的 collar 满足 PDF (8.4)：\(\sup_Au_E\le u\)、\(\inf_{B\setminus\operatorname{int}A}g_E\ge m>0\)、\(\phi(u)<d(A,B^c)\)、\(\alpha=c\phi(u)^q<m\)。\(H^j(B;\mathbb Q)\to H^j(A;\mathbb Q)\) 对每个 j 满射，且 \(\chi(A)\ne0\)。
- **Conclusion**：\(B(0,(m-\alpha)/\lambda)\subset F(\operatorname{int}A)\)；更一般地，\(\sup_A\|h\|<(m-\alpha)/\lambda\) 的连续 \(h:A\to\mathbb R^n\) 有 \(x\in\operatorname{int}A\) 满足 \(h(x)\in F(x)\)、\(d(x,S)\le\kappa\|h(x)\|^q\)。
- **Dependencies / Evidence**：[9/25 PDF §8 Theorem 8.1](history/sources/次单调论文研究/最新成果/2026_09_25_siopt_combined_candidate.pdf)；有限样本包络及另需整窗条件的 collar 已独立重算为 [C70-v1](research/canonical/finite_sample_collar.md)，其后 Vietoris–Begle 与有理 morphism Lefschetz theorem 仍是 C05 的拓扑链。[LIT-GRN-2002](research/LITERATURE.md#lit-grn-2002) 已逐项核一手 [6, Theorem 6.2] 的 retract、Vietoris span、紧 morphism \(\subset CAC\) 与 Lefschetz 数导入；这只关闭引文适用门。
- **Objections / Status / Scope**：**PDF-only 来源候选**：原稿整条新增模块没有按其原有条件逐行审计；后来 C05-v2 的独立条件证明也适用于本 v1 的幂参数范围，但它不是原稿审计或来源版本确认。全文明言它不从全图 RL 自动推出；有限观测不证明整窗 (8.1)–(8.2) 或 \(T\) 的存在、usc 和 acyclicity。稿件的紧度量值 Čech cohomology/homology 等价及其余包络推理继续按明示范围核，不因外部定理导入核验而自动升级 C05。

## C05-v2 / LR-RANGE · 去除超临界幂条件的整窗条件定理

- **Status**：`derived-checked`，仅指下述全部整窗假设给定后的条件推导；原生模型的这些假设尚未认证。

- **Exact Statement / Objects / Domain / Quantifiers**：保持 C05-v1 的同一完整 \(F:\mathbb R^n\rightrightarrows\mathbb R^n\)、非空闭 \(S=F^{-1}(0)\)、\(\lambda,L,\kappa>0\)、\(0<\gamma<1\)、两个非空紧有限多面体 \(A,B\) 且 \(A\subset\operatorname{int}B\)、指定 \(T\) 的全部整窗输出 (8.1)–(8.2)、独立核定的非空有限样本与 (8.4) 四项 collar、usc 非空紧有理 Čech-acyclic 值、每阶 \(b^*\) 满射及 \(\chi(A)\ne0\)。**仅把 \(q\gamma>1\) 改为 \(q>0\)**，仍取 \(c=\kappa\lambda^{-q}\)。则对每个 \(\lambda\|h\|_{\infty,A}<m-\alpha\) 的连续 \(h:A\to\mathbb R^n\)，有 \(x\in\operatorname{int}A\) 满足 \(h(x)\in F(x)\)、\(d(x,S)\le\kappa\|h(x)\|^q\)；尤其 \(B(0,(m-\alpha)/\lambda)\subset F(\operatorname{int}A)\)。所有数字、集合、对应及样本须属于同一实例。
- **Definitions / Dependencies / Evidence**：[LR-OBJECT/THEOREM](research/canonical/local_range_without_supercriticality.md#lr-theorem) 在 [C70-v1](research/canonical/finite_sample_collar.md) 度量链之后，核紧图、Vietoris–Begle、线段与扰动同伦、上同调满射和 [LIT-GRN-2002](research/LITERATURE.md#lit-grn-2002) 的 coincidence 导入。9/25 PDF §8 是 C05-v1 的来源，不是本版本原文；本版本为新增 derived-checked 条件推导。[LR-FEASIBLE](research/canonical/local_range_without_supercriticality.md#lr-feasible) 给 \(q\gamma=1/2\) 的全项实例，排除删条件后 vacuous 的解释。
- **Counterevidence / Objections / Status / Scope**：有限样本仍不能认证指定 \(T\) 在整个窗的非空、usc、acyclic 或 (8.1)–(8.2)；实际原生问题可能无法生成合适的 (8.4)。外部拓扑导入适用门已核，但整条候选的文献新颖性、原生模型和其它定理推广未审。删去 \(q\gamma>1\) 是数学身份变化，不回写 C05-v1 的来源事实；若未来出现 Čech/CAC 的承重异议，应降回候选并隔离拓扑结论。

## C06 · 固定紧 T-only 图卡的内生观测

- **Status**：`derived-checked`；本仓库已从对象定义重构完整 proper/quotient 证明并作独立逆向审读，范围仅为此固定紧源 T-only 图卡。

- **Exact Statement / Objects / Domain**：非空紧 \(K\subset\mathbb R^d\)，非空闭 \(S\subset K\)。令 \(X=\{T\in C(K,K):T|_S=I,\ T^n\to\Pi_T\text{一致},\Pi_T(K)\subset S\}\)，全时间度量 \(d_{\mathrm{all}}^K(T,U)=\sup_{n\ge0}\|T^n-U^n\|_K\)。定义 \(w_n(T)=\max\{\sup_{k,\ell\ge n}\|T^k-T^\ell\|_K,\ \sup_{k\ge n,x\in K}d(T^kx,S)\}\)：第一项看**所有尾部两迭代差**，不是仅相邻步差。令 \(m_j=\sup_{\|x-y\|\le2^{-j}}\|(2T-I)x-(2T-I)y\|\)。则 \(\Phi:X\to c_0\times c_0\)，\(T\mapsto(w,m)\) 连续 proper；其实际像闭 Polish，非空精确纤维紧/Baire，映射到像 perfect/quotient。
- **Dependencies / Evidence**：[CT-OBJECT/PROPER](research/canonical/compact_t_observation.md#ct-proper) 的闭迭代嵌入、共同模与尾预算、Arzelà–Ascoli、全时间收敛和闭映射证明；两路独立条件/反例审读。历史 [9/20 `06_math_audit.md` §1](history/sources/次单调论文研究/分类集研究/RLEB_LT_operator_space_research_asset_v1/RLEB_LT_operator_space_research_asset_v1/01_CANONICAL_HANDOFF/mathematician_handoff/06_math_audit.md) 仅定位来源。
- **Objections / Status / Scope**：\(X\ne\varnothing\) 当且仅当 \(S\) 是 \(K\) 的回缩像；空 \(X\) 时非空纤维结论无实例。proper/quotient 不推出 category-preserving；局部 \(T\) 不代表完整全局 \(F\)，也不证明总体规模比较。

## C07 · 原 Baire／多孔性比较量尺的塌缩报告

- **Status**：`source-report`；缺失的原证明不能由来源总账的“verified”标签替代。

- **Exact Statement / Objects / Domain**：9/21 包报告在其先前定义的完整图 Polish／普通 \(C^0\) 与动力度量 \((X_D,d_{\rm dyn})\) 中，正 Hölder 类受共同粗糙化影响；特别 \(\mathcal R_D\subseteq\mathcal H_+\in\sigma\mathcal P^-(X_D,d_{\rm dyn})\)，所以 \(\mathcal R_D\setminus(\mathcal L_D\cup\mathcal M_D)\in\sigma\mathcal P^-\subseteq\sigma\mathcal P^+\)。\(\sigma\mathcal P^-\) 是包内的 σ-lower-porous 类。**域 \(D\)、全部图卡与孔隙常数须在原证明恢复后冻结，不由此摘要补造。**
- **Dependencies / Evidence**：[9/21 `02_VERIFIED_CORE.md` §6](history/sources/提纯总账_2026-09-21_v0.9/02_VERIFIED_CORE.md) 与 [`03_NO_GO_LEDGER.md` N05、N08、N10](history/sources/提纯总账_2026-09-21_v0.9/03_NO_GO_LEDGER.md)；v0.9 区分 V-A/V-B、SOURCE-MISSING。
- **Objections / Status / Scope**：**历史总账报告，尚非本仓库重构的原孔隙证明**；I-097–099 原审计和 I-102 正式表示稿未在盘点文件名中找到。总账另标 SOURCE-MISSING 的 I-001/I-002/I-003–005/I-059/I-075 已以原包或展开件恢复，但这不能替代 N10 原证明。旧目标“差集非 σ-upper-porous”只在其所指空间中被报告为假，不是所有合理量尺均失败。 有限维AW固定输入前身与一致拓扑Hölder前身现分别有[C179](research/canonical/attouch_wets_fixed_input_thinness.md#aw-object)/[C180](research/canonical/uniform_holder_thinness.md#uht-object)的自足受限证明；不把这两个不同母空间的结论合并为本条动态孔隙定理。

## C08-v1 · 解选择稳定性（修订身份）

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain**：一族在共同区域有轨道与统一尾界的 \(T\)，满足局部 \(\|Tx-Ty\|\le H\|x-y\|^\gamma\)，\(0<\gamma<1\)。若 \(\|T^kx-\Pi(x)\|\le M\sigma^k\) 对全体初值和 \(k\ge0\) 一致成立，则 \(\|\Pi(x)-\Pi(y)\|\le C(\log\log(1/\delta)/\log(1/\delta))^\beta\)，\(\beta=\log(1/\sigma)/\log(1/\gamma)\)；若统一尾界 \(M e^{-c_0\nu^k}\)，\(\nu>1\)，则是 \(C e^{-c(\log(1/\delta))^\alpha}\)，\(\alpha=\log\nu/\log(\nu/\gamma)\)，足够小 \(\delta=\|x-y\|>0\)。修订包给完整 proximal 的显式半代数例说明即使点误差 Q-二次，\(\Pi\) 也无需正阶 Hölder。
- **Dependencies / Evidence**：[SS-TRANSFER 独立证明](research/canonical/solution_selection_rates.md#ss-transfer) 给出有限前缀的共同局部尺度闭合及两种平衡指数；来源 [原 `research_note.md` §1–4](history/sources/次单调论文研究/正式后的研究/research_note.md)、[修订审计 ZIP](history/sources/次单调论文研究/分类集研究/RLEB_LT_operator_space_research_asset_v1/RLEB_LT_operator_space_research_asset_v1/06_RELATED_MANUSCRIPT_ASSETS/solution_selection_revised_v1_delivery.zip)，9/21 `02_VERIFIED_CORE.md` §4。
- **Objections / Status / Scope**：抽象模传递部分 `derived-checked`，原修订包的内部审计是来源证据。一般 RLEB 推论只能直接用于局部 \(J_{\mathcal G}\)，或另加共同轨道区域 \(J_{\lambda F}=J_{\mathcal G}\)；旧稿无条件升级完整 resolvent 的版本已失效。固定解点的 anchored Hölder calmness 与邻域中任意两初值的 Hölder 连续性不同。具体二次模型另立 C115/C116，不把来源中两个例子混成同一对象。

<a id="c09"></a>
## C09 · 9/19 一般模 RL 的 Dini 点收敛（新增版本）

- **Status**：`derived-checked`；GM1–18 在原有限维同图块量词下完整重构并独立逐式接收。

- **Exact Statement / Objects / Domain / Quantifiers**：\(X=\mathbb R^n\)，\(F:X\rightrightarrows X\)，非空闭 \(S\subset F^{-1}(0)\)，同图块 \(\mathcal G\)，\(U\) 开、\(R,\bar t,\lambda>0\)，连续非减 \(\omega:[0,R]\to[0,\infty)\)、\(\omega(0)=0\)、非减 \(\psi:[0,\bar t]\to[0,\infty)\)，\(\psi(0)=0\) 且在原点右连续、\(0<\kappa<1\)。对**每个** \(x\in U_R\) 假设图块输入覆盖与最近解点 \((p,0)\in\mathcal G\)；对**每对**图点在输入尺度 \(R\) 有 \(\|\Delta u-\lambda\Delta v\|\le\omega(\|\Delta u+\lambda\Delta v\|)\)；在全部实际输出有真实 \(r_F\) EB；\((R+\omega(R))/(2\lambda)\le\bar t\)；对每个 \(0<t\le R\) 有 \(\psi((t+\omega(t))/(2\lambda))\le\kappa t\)；且 \(\int_0^R\omega(t)dt/t<\infty\)。
- **Conclusion**：若 \(d_0\le R\) 且 \(d_0/[2(1-\kappa)]+\frac12\sum_{j\ge0}\omega(\kappa^jd_0)<d(x^0,X\setminus U)\)，则唯一图块轨道全程存在、有限长并收敛于 \(S\)；\(d_k\le\kappa^kd_0\)，步长与尾界按同一模级数。量词不自动覆盖完整 \(J_{\lambda F}\)。
- **Dependencies / Evidence / Objections / Status / Related Files**：[GM1–18 完整证明](research/canonical/general_modulus_dynamics.md#gm-data) 给一步真残差评价域、Dini/采样等价、连续长度函数和严格剩余预算归纳；9/19 S19 thm:modulus-dini 仅作溯源。C02 是幂次版，C09 改变模与额外条件，不能覆盖旧编号。

<a id="c10"></a>
## C10 · 完整对数接缝的 Dini 边界

- **Status**：`derived-checked`；GM26–39 给每个固定正参数的完整双支、全对模、真残差和动力边界证明。

- **Exact Statement / Objects / Domain / Quantifiers**：对**每个** \(a>0\)，\(\ell_a(0)=0\)，在 \(0<t\le e^{-a}\) 为 \([\log(e/t)]^{-a}\)，以后用接点切线延伸。\(F_a(\xi,y)=\{(-\ell_a(4y),3y),(-\ell_a(4y),-5y)\}\) 当 \(y\ge0\)，其余空。步长 1，\(S=\mathbb R\times\{0\}\)。
- **Conclusion**：完整 \(J_a(p,q)=(p+\ell_a(|q|),|q|/4)\)，整图有非幂次模 \(\Omega_a(t)=\sqrt{(t+2\ell_a(t))^2+9t^2/4}\) 且真实残差在 \(y\ge0\) 为 \(r_{F_a}(\xi,y)=\sqrt{\ell_a(4y)^2+9y^2}\)，域外为 \(+\infty\)。对每个 \(|q_0|>0\) 距离按 \(4^{-k}\) 收缩，轨道有限长且收敛于一点当且仅当 \(a>1\)；若 \(a\le1\)，切向坐标趋 \(+\infty\)。
- **Dependencies / Evidence / Objections / Status / Related Files**：[GM26–39 完整证明](research/canonical/general_modulus_dynamics.md#gm-log-object) 重构切线延拓凹性/次可加、完整正负支反演、跨支全对模、真残差与逆 gauge、小尺度兼容和正负初值长度；S19 thm:logarithmic-seam 只溯源。必要性只对**此族**，不是“非 Dini 必发散”的一般断言。

<a id="c11"></a>
## C11 · 统一尾给连续极限回缩

- **Status**：`derived-checked`；同一 C09 前件下 GM19–25 的精确预算、开域、共同尾及显式局部同伦完整重构。

- **Exact Statement / Objects / Domain / Quantifiers**：固定 C09 的 \(X=\mathbb R^n\)，其整套局部假设在 \(U_R\) 成立，置 \(\ell_\omega(r)=r/[2(1-\kappa)]+\frac12\sum_{j\ge0}\omega(\kappa^jr)\)，\(\mathcal O=\{x\in U:d(x,S)<R,\ell_\omega(d(x,S))<d(x,X\setminus U)\}\)。
- **Conclusion**：\(\mathcal O\) 开且正向不变，包含 \(S\cap U\)；每个 \(x\in\mathcal O\) 的极限 \(\Pi(x)\) 构成连续回缩 \(\mathcal O\to S\cap U\)，所以 \(S\cap U\) 为 Euclidean neighborhood retract。局部可缩的明确量词是：每个 p 及其相对邻域 V 存在更小 W⊂V，使包含 W→V 在 V 内同伦于常值 p；未声称 W 本身可缩或强形变回缩。
- **Dependencies / Evidence / Objections / Status / Related Files**：[GM19–25 完整证明](research/canonical/general_modulus_dynamics.md#gm-retraction) 用 s+ℓω(d⁺)≤ℓω(d) 得前向不变，在整个 O 上用同一 ℓω(κᵏR) 尾；线段后复合 Π 给局部同伦。S19 prop:limit-retraction 只溯源；不需增加完整纤维等式或 S=F⁻¹(0)。C04 的任意紧零集实现未附 C11 假设；Cantor 型零集不能在相应点满足整套条件。

## C12-v0 · 随机推论的原 Polish 措辞

- **Status**：`refuted`，仅针对将 Polish 理解为拓扑可完备、而所指定度量不必完备的精确版本。
- **Exact Statement / Objects / Domain / Quantifiers**：S19 thm:stochastic-rleb 取 \((\mathsf X,d)\) “Polish”、闭 \(S\)、适应过程 \(X_k\)，记 \(D_k=d(X_k,S)\)、\(s_k=d(X_{k+1},X_k)\)；过程留在 \(0\le D_k\le R\) 的不变域、非减 Dini \(\omega\)、\(0<\kappa<1\)，逐路径 \(s_k\le(D_k+\omega(D_k))/2\) 和 \(\mathbb E[D_{k+1}\mid\mathcal F_k]\le\kappa D_k\)。原结论为 \(\sum s_k<\infty\) 且 \(X_k\to X_\infty\in S\) 几乎处处。
- **Counterevidence / Scope**：若 Polish 只保证拓扑可完备，极限在 \(S\) 的结论**错误**。\((0,2)\) 的通常距离、闭 \(S=\{2^{-n}:n\ge1\}\)、确定性 \(X_k=2^{-(k+2)}+4^{-(k+2)}\)、\(\omega(t)=4\sqrt t\)、\(R=1/16,\kappa=1/4\) 满足前件而 \(X_k\to0\notin\mathsf X\)。有限长度求和部分不受影响。[H06](research/holder_structure.md#stoch)、[F07](FAILED_ROUTES.md#f07)。

## C12-v1 · 给定度量完备的修补推论

- **Status**：`derived-checked`，覆盖 H06 中独立写出的截断、Dini 求和、Tonelli 有限长度及指定度量完备后的空间内极限证明；原稿未据此自动改版。
- **Exact Statement / Objects / Domain / Quantifiers**：在**给定度量 \(d\) 完备**的 \((\mathsf X,d)\) 上取非空闭 \(S\)，适应过程 \(X_k\)，\(D_k=d(X_k,S)\)、\(s_k=d(X_{k+1},X_k)\)。假设过程留在 \(0\le D_k\le R\) 的不变域、\(\omega\) 非减且 Dini、\(0<\kappa<1\)，逐路径有 \(s_k\le(D_k+\omega(D_k))/2\)，并且 \(\mathbb E[D_{k+1}\mid\mathcal F_k]\le\kappa D_k\)。则 \(\sum_k s_k<\infty\)，\(X_k\to X_\infty\in S\) 几乎处处。
- **Dependencies / Evidence / Scope**：[H06](research/holder_structure.md#stoch) 的截断阈值、Dini 求和与 Tonelli 给有限长度；指定度量完备给 Cauchy 极限，闭 \(S\) 给极限归属。仅拓扑 Polish 的 C12-v0 被反例否定，不得混成同一假设集。修补不代表原稿其它随机断言或外部先行性已验收。

## C13 · 冻结面 CRSC 与 MSCQ（锥旁支）

- **Status**：`candidate`；内部证明包和承重步骤已有核读，完整退化分支与外部定理适用门仍待独立审查。

- **Exact Statement / Objects / Domain / Quantifiers**：有限维 \(X,E\)、闭尖满维 nice 凸锥 \(C\)、\(C^1\) 映射 \(G\) 在 \(\bar x\) 满足 \(G(\bar x)=0\)。设 \(A=DG(\bar x)\)，\(\mathfrak F=F_{\min}(\operatorname{Im}A\cap C)\)，\(H=\mathfrak F^\perp\)，\(S_{\mathrm{dual}}=\operatorname{span}(C^*\cap\mathfrak F^\perp)\)。假设 \(A^*C^*\) 闭、存在 \(\bar x\) 的开邻域使 \(\operatorname{rank}(DG(x)^*|_H)\) 对其中每个 \(x\) 恒定，且参考面 \(\mathfrak F\) amenable。闭像与邻域常秩前件即这里列明的两项。
- **Conclusion**：冻结秩夹逼使面稳定，经共同法向流形与切向修正，存在邻域和 \(\kappa<\infty\)，对其中每个 \(x\) 有 \(d(x,G^{-1}C)\le\kappa d(G(x),C)\)。此为**当前单系统参考面**的条件结论。另对固定 proper nice 锥，“每个在顶点冻结 CRSC 的 \(C^1\) 系统均 MSCQ”与**整个锥每个面 amenable** 等价；逆向测试是各面的线性嵌入。单个参考面 amenable 不蕴含全锥的普遍结论。
- **Dependencies / Evidence / Objections / Status / Related Files**：[cone_markov §1](research/cone_markov.md)，S14C 主稿及 CM-C 证明包。内部审计与承重步骤重读；正式版文献和退化常数分支待独立核。该锥距离残差不是 \(r_F\)，不能自动迁移 RLEB。

## C14 · 紧 Markov 同步残差的 exact-zero 门槛

- **Status**：`derived-checked`；原 a.e. 连续量词下的整条紧性、取得、下半连续和严格 gauge 证明已在 CG1–CG7 独立重构。

- **Exact Statement / Objects / Domain / Quantifiers**：非空紧状态集 \(G\subset\mathbb R^d\)，任意概率噪声域上联合可测的随机自映射；存在同一个可测满概率噪声集，使其中每个 \(T_\xi:G\to G\) 在整个 \(G\) 连续。独立新噪声定义核 \(P\)，保留原不变律集合 \(\mathcal I\ne\varnothing\) 假设；其非空性另由 Cesàro 证明。\(\Psi(\mu)^2=\inf_{\pi\in\mathcal I}\inf_{\eta\in\operatorname{Opt}_{W_2}(\mu,\pi)}\int\mathbb E\|(x-T_\xi x)-(y-T_\xi y)\|^2d\eta\)；两侧**同噪声**，内层必须为该两边缘的平方成本最优耦合。
- **Conclusion**：在该紧连续设置下，极小值取得、\(\Psi\) 下半连续，且 \(\Psi^{-1}(0)=\mathcal I\) 当且仅当存在严格一般 gauge \(\rho\) 使 \(d_{W_2}(\mu,\mathcal I)\le\rho(\Psi(\mu))\) 对每个概率律成立。没有自动幂次或速率兼容。
- **Dependencies / Evidence / Objections / Status / Related Files**：[CG1–CG7 完整证明](research/topics/random_markov/compact_residual_boundaries.md#crb-general-gauge) 给核和同步成本的有界控制收敛、全部目标的联合最优计划闭性、取得/lsc、严格包络及两个方向；CM-M Theorem 1 仅作来源。此共同噪声异常集量词不能换成逐状态异常集；\(\Psi\) 表示依赖，不是 \(W_2(\mu,\mu P)\)，也不从本条推出上半连续、幂次界或速率兼容。

## C15-v1 · 固定有限状态的顶点判定

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：固定有限状态几何、随机映射与概率，C14 的同一 \(\Psi\)；枚举最优运输对偶 tight-edge 图产生的有限计划多面体，令 \(\mathcal V\) 为全部顶点，\(E(\mu)=d_{W_2}(\mu,\mathcal I)^2\)，\(R\cdot v\) 为同步残差成本。
- **Conclusion**：\(\Psi^{-1}(0)=\mathcal I\) 当且仅当每个 \(v\in\mathcal V\) 且 \(R\cdot v=0\) 的行边缘在 \(\mathcal I\)，当且仅当存在 \(B<\infty\) 对**所有**律有 \(E(\mu)\le B\Psi(\mu)^2\)；最佳平方系数为 \(\max_{v:R\cdot v>0}E(r(v))/(R\cdot v)\)，空集最大值 0。
- **Dependencies / Evidence / Objections / Status / Related Files**：[FS-CELLS/THEOREM](research/topics/random_markov/finite_state_certificate.md#fs-theorem) 独立重建 LP 对偶有限 tight-edge 分支、完整耦合与凸目标顶点证明；[FS-HOFFMAN](research/topics/random_markov/finite_state_certificate.md#fs-hoffman) 用非空零面的 Hoffman 界及空零面的紧性提供另一个非锐存在性证明，状态 `derived-checked`。[cone_markov CM-FINITE](research/cone_markov.md#m-fin) 是早期摘要，来源 CM-M Theorem F。此处 \(G\) 有有限个互异点，\(R\) 由同噪声成本给定，\(\mathcal I\) 遍历所有不变律；没有暗加最近不变律或混合性。只针对固定数据，不承诺多项式算法、动力收敛或无限状态推广。

## C16 · 匹配公共接口下的 LT→RLEB 能量证书

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：有限维完整原图且全域单值 \(T=J_{\lambda F}\)，\(\lambda>0,\tau\ge0,\rho>0\)，同一非空闭目标 \(S\subset F^{-1}(0)\)、同域最近零锚、同一 coverage/测试域/真实残差、gauge 评价域和留域接口；公共 all-pairs LT 假设 \(\operatorname{Lip}(2T-I)\le\sqrt{1+4\tau}\)、\(d(u,S)\le\rho r_F(u)\) 和 \(2\tau(\lambda+\rho)^2<\lambda^2\)。
- **Conclusion**：在此接口中取 \(\gamma=1,L^2=1+4\tau,\psi(t)=\rho t\)，能量分支的 \(q_E=(1+2\tau)\rho^2/(\rho^2+\lambda^2)<1\)，故公共 LT 证书类包含于相应 RLEB 能量证书类。不是完整 LTT 框架全部版本的包含，也不保存最佳常数或最大域。
- **Dependencies / Evidence / Objections / Status / Related Files**：R03 的能量式及归一化代数，[operator_space §2](research/operator_space.md)，S20 OS-H §3.2。状态 `derived-checked` 只针对上述匹配接口的代数转换；不推出两类在自然母空间的大小差异。\(\rho=0\) 时 \(\alpha(t)=t/\rho\) 无定义，若有退化 EB 须另列版本；signed \(\tau\) 不由此条覆盖。

## C17 · 固定紧 T-only 图卡的 proper \(\Phi\)（C06 的范围细化）

- **Status**：`derived-checked`（直接引用 C06 的同一规范证明）；范围细化不另立较强定理。

- **Exact Statement / Objects / Domain / Quantifiers**：C06 的非空固定紧 \(K\)、闭 \(S\subset K\) 和全时间度量空间 \(X\)；尾 \(w_n\) 同时看所有 \(k,\ell\ge n\) 的迭代差与到 \(S\) 距离，反射模 \(m_j\) 看输入尺度 \(2^{-j}\) 的 \(2T-I\)。
- **Conclusion**：\(\Phi=(w,m):X\to c_0^2\) 连续 proper，像闭 Polish，非空精确纤维紧；这与 C06 同一数学身份，是释义细化，**不另造较强定理**。
- **Dependencies / Evidence / Objections / Status / Related Files**：[CT-PROPER](research/canonical/compact_t_observation.md#ct-proper) 与 [operator_space §3](research/operator_space.md#phi)；S20 OS-A §1 只作溯源。Arzelà–Ascoli 需紧参数集在 \(c_0\) 中的一致趋零预算；proper/quotient 不推出 category-preserving，局部图卡不恢复完整全局 \(F\)。

<a id="c18"></a>
## C18 · 有限维固定窗口的全纤维值域覆盖

- **Status**：`derived-checked`；FC1–12 完整重构并独立接收，限定于全尺度同参数关系、全部纤维与显示窗口。
- **Exact Statement / Objects / Domain / Quantifiers**：固定 n≥1、λ,L>0、0<γ<1，R=L^{1/(1−γ)}。全局 graph-maximal RL 关系 F 取任意图锚 (x₀,v₀)；每个 r>R 有唯一 h(r)∈(0,r) 解 r−h=L(r+h)^γ。则对每个 v∈B(v₀,h(r)/λ)，整个非空 F⁻¹(v)⊂B(x₀,r)，因此该输出球⊂F(B(x₀,r))。固定窗版本另取任意 U,W⊂Rⁿ 与非空全尺度 RL 图 G⊂U×W，在该同窗中相对 graph-maximal，锚属于 G、B(x₀,r)⊂U、B(v₀,s)⊂W、r>R、s>0；则每个 v∈B(v₀,min{s,h(r)/λ}) 的整个非空 G⁻¹(v) 在该输入球，且等于任一同参数 completion 的对应完整纤维。
- **Definitions / Dependencies / Evidence**：[FC1–12](research/canonical/full_fiber_coverage.md#fc-object) 展开最大根定位、严格增性、有限维 Brouwer 全目标满射、同参数 completion 与窗口限制身份、全纤维全称界，以及一维 C(p)=L(p₊)^γ 同对象的半径与严格门锐性。C04 的 [FF-COERCIVITY](research/canonical/finite_fiber_classification.md#ff-coercivity) 另给同一全值域证明；来源 S23 lem:rho/coverage/window/coveragesharp 只溯源。
- **Counterevidence / Scope**：统一半径不可提高，r≤R 下没有全类统一的正中心输出球；不声称每个指定关系最佳半径相等。不是任意非相对极大子图、仅局部测试 RL 的覆盖，亦不认证 S25 指定整窗拓扑 T。全部纤维身份只授予列出的目标球，未认定窗口外完整关系相等；外部新颖性未核。

<a id="c19"></a>
## C19 · 有限样本的全局一致二次规划影子

- **Status**：`derived-checked`；仅限下列固定有限样本及已认证条件，完整自足证明已独立重构和攻击；其有限证明不依赖 C03/C04/C18。

- **Exact Statement / Objects / Domain / Quantifiers**：固定 \(n,m\ge1,\lambda,L>0,0<\gamma<1\)，有限 \(m\) 个 \(\mathbb R^n\) 图样本，\(p_i=x_i+\lambda v_i,c_i=x_i-\lambda v_i\)，固定 \(0<\sigma<1\) 和 S23 的 \(M_\sigma,a^2=M_\sigma/2\)。对所有样本对有 \(\|c_i-c_j\|^2\le\sigma^2\|p_i-p_j\|^2+M_\sigma\)。按 [FD-1–3 规范定义](research/canonical/finite_data_proxy.md#fd-object) 的 \(Q,d(q),\Delta_m\) 定义唯一 QP 最小解 \(\theta(q)\) 与 \(N_m(q)=V\theta(q)\)。
- **Conclusion**：同一个 \(N_m:\mathbb R^n\to\mathbb R^n\) 全局 \(\sigma\)-Lipschitz，对每个 \(i,q\) 有 \(\|c_i-N_m(q)\|^2\le\sigma^2\|p_i-q\|^2+a^2\)；其 Cayley 代理 \(A_m\) 为强单调双 Lipschitz 同胚，对全部**样本点**有统一正反误差。对未知原图点还须 C20-v2 的同图、同尺度参数 coverage。
- **Dependencies / Evidence / Objections / Status / Related Files**：严格凸 QP、有限抬升插值、双变分不等式、两次 contraction 及强单调代数，完整证明 [FD-1–12](research/canonical/finite_data_proxy.md#fd-qp)。独立 reviewer 先从规范陈述重建加权/VI 证明，再核 S23 thm:finite_qp 的同一身份，逐式攻击本页正文；审查范围见 [本次记录](research/audit/BLIND_RECEIPT_2026-10-05_QP.md)。不依赖 C03/C04 或无限图 Kirszbraun 扩张；全球定义的代理不等于全球认证原关系，外部先行性未核。

<a id="c20-v1"></a>
## C20-v1 · 局部 RL 不限成对尺度的错误扩写

- **Status**：`refuted`。
- **Exact Statement / Objects / Domain / Quantifiers**：旧总账把 C19 的样本与未知图点放在“完整或明确图块 RL”内，要求未知 Cayley 参数距某样本至多 \(\delta\)，却**没有**要求两点属于同一已认证图块、\(\delta\) 落入局部 \(\mathrm{RL}(\lambda,\gamma,L;R_0)\) 的输入对尺度；仍声称 \(\lambda\|v-A_m(x)\|\le K_\delta\) 及后续全纤维界。
- **Counterevidence / Scope**：[F36](FAILED_ROUTES.md#f36) 的两点完整图在 \(R_0=1\) 上满足局部全对 RL，未知参数距样本为 \(\delta=2\)，但实际代理偏差为 100，超过旧公式的 \(K_2\)。此反例只否定这次规范总账的无尺度扩写，不否定 S23 全图全尺度原稿。局部图块外完整纤维的同图门另见 [C20-v2](#c20-v2)。

<a id="c20"></a>
<a id="c20-v2"></a>
## C20-v2 · 同图同尺度的参数覆盖与三项误差

- **Status**：`derived-checked`；在 C19 全部样本兼容、同图同尺度、完整非空纤维的全称 coverage 及独立反演误差证书下，FD-13–18 全链已独立重构。

- **Exact Statement / Objects / Domain / Quantifiers**：先继承 C19 的全部样本对兼容条件（局部 RL 不自动认证远距样本对）；C19 样本与每个待认证未知图点均属于**同一个**完整 RL 图或指定图块，且该点的 Cayley 参数 \(p=x+\lambda v\) 与某个样本参数 \(p_i\) 满足 \(\|p-p_i\|\le\delta\) **并在 RL 成对尺度内**：全尺度版自动满足，局部 \(\mathrm{RL}(\lambda,\gamma,L;R_0)\) 版以 \(\delta\le R_0\) 为充分门，亦可逐对直接验证 \(\|p-p_i\|\le R_0\)。置 \(b=L\delta^\gamma\)，\(K_\delta\) 为 [Q02](research/range_finite_data.md#q-cover) 的显式正根上界。若结论指向完整 \(F^{-1}(v)\)，该非空纤维的**每个图点**还必须属于同一 RL 图且逐个满足该覆盖和尺度门。对反演目标 \(v\) 的观测 \(\widetilde v\) 有 \(\|\widetilde v-v\|\le\eta\)，代理求值 \(\widehat x\) 须有 \(e_x\ge\|\widehat x-A_m^{-1}(\widetilde v)\|\) 的独立证书。若以候选参数 \(q\) 计算，取 \(\widehat x=q-\lambda\widetilde v\)，已认证的 \(e_N\ge\|\widehat N(q)-N_m(q)\|\) 还须和固定点残差合并，方得 \(e_x=(\|q-2\lambda\widetilde v-\widehat N(q)\|+e_N)/(1-\sigma)\) 的可用上界。
- **Conclusion**：每个被覆盖图点有 \(\lambda\|v-A_m(x)\|,\|x-A_m^{-1}(v)\|\le K_\delta\)；覆盖整个纤维才得对应 Hausdorff singleton 界。对每个 \(x\in F^{-1}(v)\)，\(\|x-\widehat x\|\le K_\delta+\lambda(1+\sigma)\eta/(1-\sigma)+e_x\)。可行 QP 解的 Frank–Wolfe gap \(G\) 仅给 \(\|V\widehat\theta-N_m(q)\|\le\sqrt G\)；取 \(\widehat N(q)=V\widehat\theta\) 才可置 \(e_N=\sqrt G\)，且还需上述固定点残差。浮点 gap 需验证容差。
- **Dependencies / Evidence / Objections / Status / Related Files**：C19、**同一可用尺度内的成对**原图 Hölder、同输入/同输出交叉估计、逆代理 Lipschitz 常数。[range_finite_data Q02/Q03](research/range_finite_data.md)，S23 thm:covered、cor:coveredfibers、prop:evaluation、cor:totalerror 只作溯源；[本次审查](research/audit/BLIND_RECEIPT_2026-10-05_QP.md) 独立重建正根、gap、反演与噪声链。完整规范证明 [FD-13–18](research/canonical/finite_data_proxy.md#fd-cover) 已独立逐式复核；全图全尺度是原稿身份，局部版是 C20-v2 原已固定的同图同尺度范围，身份未改变。\(\delta\)-网的获得和维数复杂度不自动保证；[F36](FAILED_ROUTES.md#f36) 阻断漏尺度版本。

## C21 · 有限总查询的全空间信息障碍

- **Status**：`derived-checked`，只对正文的确定性有限点查询模型和全空间误差结论；其余 oracle 模型另立问题。

- **Exact Statement / Objects / Domain / Quantifiers**：\(n\ge1,L>0,0<\gamma<1\)。对**任何**仅有限次（可自适应）点查询未知全局 \(L\)-Hölder \(C:\mathbb R^n\to\mathbb R^n\)、随后输出单值 \(A\) 且不再访问 oracle 的确定性程序，存在允许的 \(C\) 使 \(A\) 对其 RL 关系没有全空间统一有限正向纤维误差。
- **Dependencies / Evidence / Counterevidence / Status / Related Files**：零图的有限查询集 \(E\) 与 \(C_1(p)=L d(p,E)^\gamma e\) 给同 transcript 而远端偏差无界。[range_finite_data Q04](research/range_finite_data.md)，S23 prop:information。稿内反例与本轮推理核读。结论不覆盖固定紧域、持续 oracle、随机保证或已知解析映射；它是精确查询模型的障碍。

## C22-v1 / RP-EB · 有限维不一致二次近端的条件律误差界

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：固定有限维欧氏空间 \(H\)、有限个正权重 \(p_i\)、\(\lambda>0\)，每支 \(T_i=\operatorname{prox}_{\lambda f_i}\)，其中 \(f_i(x)=\langle x,H_i x\rangle/2-\langle b_i,x\rangle\)、\(H_i=H_i^*\succeq0\)、\(b_i\in\operatorname{range}H_i\)。逐步使用与当前状态独立、同分布的新索引。令 \(U=\cap_i\ker H_i,V=U^\perp\ne\{0\}\)；在 \(V\) 上 \(A_i=(I+\lambda H_i)^{-1}\)、\(c=\sqrt{\lambda_{\max}(\sum_i p_i A_i^*A_i|_V)}<1\)。对**每一个固定** \(\nu\in\mathscr P_2(U)\) 和**所有**守恒边缘为 \(\nu\) 的 \(\mu\in\mathscr M_\nu\)，用同一条件距离 \(\mathsf W_\nu^2=\int W_2(\mu_u,\eta_u)^2d\nu\) 及**完整混合核** \(P\) 的真实 law-step 残差 \(\mathcal R_\nu(\mu)=\mathsf W_\nu(\mu,\mu P)\)。
- **Conclusion**：活跃核有唯一 \(\pi\in\mathscr P_2(V)\)，所有联合有限二阶矩不变律恰为 \(\{\nu\otimes\pi:\nu\in\mathscr P_2(U)\}\)。置 \(E_\nu(\mu)=\mathsf W_\nu(\mu,\nu\otimes\pi)\)，则 \((1-c)E_\nu\le\mathcal R_\nu\le(1+c)E_\nu\)，\(E_\nu(\mu P^k)\le c^kE_\nu(\mu)\)，且 \(\sum_{k\ge0}\mathsf W_\nu(\mu P^{k+1},\mu P^k)\le\mathcal R_\nu(\mu)/(1-c)\)。
- **Definitions / Dependencies / Evidence**：[规范证明 RP-OBJECT→RP-GAP→RP-CONTRACTION→RP-EB](research/canonical/random_proximal.md#rp-eb) 给矩阵谱隙、同步耦合、不变律分类和三角不等式。9/14 [历史相关性感知报告](research/canonical/random_proximal.md#rp-object) 是来源线索；本轮重算关键步骤。标量子族证明统一 EB 系数 \(1/(1-c)\) 的类内尖锐性。
- **Counterevidence / Objections / Status / Scope / Related Files**：本轮推导 `derived-checked`，未核外部优先权。不能把 \(\mathcal R_\nu\) 换成逐支推前残差、同步 OT 缺陷、物理步长或普通联合 \(W_2\) 的同名量词。\(V=0\)、无限维、权重或参数随守恒坐标变化均是新版本义务。历史脚本运行仅属有限观察；精确路径和输出在[审计](research/audit/SOURCE_RECONSTRUCTION_AUDIT.md)。

## C23-v1 / RP-BRANCH · 分支残差的零集边界

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：有限个 firmly nonexpansive \(S_i:H\to H\)，每支有固定点，所有 \(p_i>0\)；对**每一个** \(\mu\in\mathscr P_2(H)\)，\(\sum_i p_i W_2(\mu,(S_i)_\#\mu)^2=0\) 当且仅当 \(\mu(\cap_i\operatorname{Fix}S_i)=1\)。\(H\) 是有限维欧氏空间；该命题不要求 \(S_i\) 为同一个目标的近端。
- **Dependencies / Evidence**：firm nonexpansiveness 的定点平方不等式，分别积分并利用有限二阶矩与推前律相等。[规范证明](research/canonical/random_proximal.md#rp-branch)；标量不一致双近端给混合不变律存在而分支残差严格正的实例。
- **Counterevidence / Status / Scope / Related Files**：本轮 `derived-checked`；对象是逐支残差的零集，不能推出混合核不变律的零集判据。若取消每支固定点或换成同步缺陷，必须另立版本。[反例与尖锐例](research/canonical/random_proximal.md#rp-scalar)。历史 C11 复合次正则与现 C11 回缩同号，均不得占用 C22/C23 身份。

## C24-v1 / EX01 · 旋转 resolvent 收缩不蕴含强单调

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：在 \(\mathbb R^2\) 取 \(K(x_1,x_2)=(-x_2,x_1)\)，固定任意 \(\omega,\lambda>0\)，\(F=\omega K\)。完整 \(J_{\lambda F}=(I-\lambda\omega K)/(1+(\lambda\omega)^2)\) 在全空间的 Lipschitz 常数为 \((1+(\lambda\omega)^2)^{-1/2}<1\)，但 \(\langle x-y,Fx-Fy\rangle=0\) 对**全部** \(x,y\) 成立，故无正强单调常数。反射 \(2J-I\) 是等距映射，固定步长全图 RL \(\gamma=1\) 的锐常数为 1；任意 \(0<\gamma<1\) 的无界全图 RL 无有限常数。
- **Definitions / Dependencies / Evidence**：完整原图、同一步长及全对尺度；直接矩阵反演和正交范数计算，见[规范例卡 EX01](research/canonical/example_atlas.md#ex01)，历史别名 GX-004。
- **Counterevidence / Status / Scope / Related Files**：`derived-checked`；只否定没有额外假设的 “完整 J 严格收缩 ⇒ F 强单调”。\(r_F(x)=\omega\|x\|\) 的真 EB 与此失败并存；变步长或有界尺度必须另标范围。

## C25-v1 / EX02 · 正紧对角的任意趋零 gauge 障碍

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：在 \(H=\ell^2\)，\((Fx)_n=x_n/n\) 满域，\(S=\{0\}\)、\(r_F(x)=\|Fx\|\)。对**任意** \(\psi:[0,\varepsilon)\to[0,\infty)\) 满足 \(\psi(t)\to0\) 当 \(t\downarrow0\)，**不存在** \(C,\delta>0\) 使 \(\|x\|\le C\psi(r_F(x))\) 对所有 \(\|x\|<\delta\) 成立。与此同时 \(F\) 严格单调、1-cocoercive、极大单调；每个固定 \(\lambda>0\) 的完整 PPA 对每个初值强收敛到 0，但每个有限迭代的算子范数 \(\|J_{\lambda F}^k\|=1\)。
- **Dependencies / Evidence**：固定 \(0<t<\delta\) 用 \(x=te_n\) 让真残差 \(t/n\to0\)；逐坐标乘子 \(n/(n+\lambda)\) 及受控尾部证明逐点收敛。[规范例卡 EX02](research/canonical/example_atlas.md#ex02)，历史别名 GX-009。
- **Counterevidence / Status / Scope / Related Files**：`derived-checked`；无限维尾方向是障碍，有限维截断不属于同一 Claim。没有统一 EB 不推出某条特定轨道不收敛；也不反驳加闭值域等前提后的命题。

## C26-v1 / EX03 · 三次映射的三种精确模

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：\(F:\mathbb R\to\mathbb R, F(x)=x^3\)，\(S=\{0\},r_F(x)=|x|^3\)。固定目标 \(q=1/3\) EB 对全部 \(x\) 恒等且最佳常数 1；两变量 \(|x-F^{-1}(y)|\le2^{2/3}|Fx-y|^{1/3}\) 对全部 \(x,y\) 成立，且最佳局部和全局常数均 \(2^{2/3}\)。对每个固定 \(\lambda>0\)，算法残差 \(G_\lambda=I-J_{\lambda F}\) 的固定目标 \(q=1/3\) **局部常数下确界**为 \(\lambda^{-1/3}\)，但该值在任何含非零邻点的固定邻域不取到。
- **Dependencies / Evidence**：\(4(a^2+ab+b^2)-(a-b)^2=3(a+b)^2\ge0\) 且 \(a=-b\) 取等；\(p=u+\lambda u^3\) 直接算 \(G_\lambda(p)=\lambda u^3\)。见[规范例卡 EX03](research/canonical/example_atlas.md#ex03)，历史别名 GX-021。
- **Counterevidence / Status / Scope / Related Files**：`derived-checked`；\(F\)、\(G_\lambda\) 与 \(\eta F\) 是不同观察对象。固定目标与移动目标的常数不能互换；\(q<1\) 的逆 Hölder 不等于普通 Lipschitz 强正则。原卡其他属性尚未逐项重写。

## C27-v1 / PD-STEP · 固定同图换步的单射门

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：固定 Hilbert 关系的指定图块 \(\Gamma\)，若在 \(\lambda>0\) 下全对 RL 使旧 Cayley \(C:D_\lambda(\Gamma)\to H\) 良定，对**任意指定**新步长 \(\eta>0\) 置 \(t=\eta/\lambda,\alpha=(1+t)/2,\beta=(1-t)/2\) 与 \(Q=\alpha I+\beta C\)。新 Minty 输入域恰为 \(Q(D_\lambda)\)；相同图块在新步长具有单值 Cayley **当且仅当** \(Q\) 单射，此时 \(C_\eta=(\beta I+\alpha C)\circ Q^{-1}\)。若旧 \(C\) 为 \(L\)-Lipschitz 且 \(m=\alpha-|\beta|L>0\)，新映射在新自然域的 Lipschitz 常数至多 \((|\beta|+\alpha L)/m\)。
- **Dependencies / Evidence**：同一图点的正反射二坐标线性变换，矩阵行列式 \(t>0\)；下界 \(\|\Delta Q\|\ge m\|\Delta x\|\)。[PD-STEP 证明及尖锐反例](research/canonical/parameter_dictionary.md#pd-step)；历史 GX-015 只作来源别名。
- **Counterevidence / Status / Scope / Related Files**：`derived-checked`；\(C(s)=\operatorname{sgn}(s)|s|^\gamma\) 表明 \(\eta>\lambda\) 可折叠，\(\eta<\lambda\) 可变 Lipschitz 且失去所有全局次线性指数。即使单射，另须核新目标输入的 coverage；这不是对不同关系缩放或取逆的陈述。

## C28-v1 / PD-TIED · 线性 RL 与 tied 双参数的精确等价

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：固定同一图块、步长 \(\lambda>0\)、全部指定配对及其尺度，\(L\ge0\)，\(a=u-u',b=v-v'\)。对每一对，\(\|a-\lambda b\|\le L\|a+\lambda b\|\) 当且仅当 \(\langle a,b\rangle\ge\mu\|a\|^2+\rho\|b\|^2\)，其中 \(\theta=(1-L^2)/(2(1+L^2)),\mu=\theta/\lambda,\rho=\lambda\theta\)。有限 \(L\ge0\) 的精确范围为 \(-1/2<\theta\le1/2\)，上端 \(L=0\) 被包含。
- **Dependencies / Evidence / Status**：平方展开、分母正性及反向同一步；[PD-TIED](research/canonical/parameter_dictionary.md#pd-tied) 直接证明，`derived-checked`。若 \(L>1\)，\(\mu,\rho<0\) 不可删负项；完整独立二参数类不等同这条 tied 曲线。命名和先行性另核。

## C29-v1 / PD-SCALE · 有界降指数与无界反向障碍

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：固定同一 Cayley 输入域 \(D\)、同一 \(C:D\to H\)。若 \(0<\Delta<\infty\)且\(\operatorname{diam}D\le\Delta\)，\(0<\gamma_1\le\gamma_2\le1\) 且 \(C\) 是 \((L_2,\gamma_2)\)-Hölder，则它在同一域是 \((L_2\Delta^{\gamma_2-\gamma_1},\gamma_1)\)-Hölder。无界 \(D\) 上没有这条一般包含：\(C(s)=s\) 的更小指数全局失败；\(C(s)=\operatorname{sgn}(s)|s|^\gamma\) 在零点对更大指数、无穷远对更小指数失败。
- **Dependencies / Evidence / Counterevidence / Status**：尺度幂代数及相反数给凹幂的全局锐常数 \(2^{1-\gamma}\)，见[PD-SCALE](research/canonical/parameter_dictionary.md#pd-scale)；`derived-checked`。单点域真空，局部下界配对只给远离对角线的估计，不冒充邻域 Lipschitz。

## C30-v1 / PD-RESIDUAL · 完整最小残差的推理方向

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：任意关系 \(F\) 的非空零集 \(S\)，\(r_F(u)=\inf_{v\in F(u)}\|v\|\)，固定合法步 \(x=u+\lambda v\)。总有 \(r_F(u)\le\|v\|\)。若有限 \(\psi:[0,\eta_\psi)\to[0,\infty)\) 非减、所选 \(\|v\|<\eta_\psi\)，**已有**对实际输出的 \(d(u,S)\le\psi(r_F(u))\) 才可推出 \(d(u,S)\le\psi(\|v\|)\)；反向不成立。若对该纤维**每个** \(v\) 有 \(d(u,S)\le\kappa\|v\|^q\)，\(q>0\)，取 inf 可得真残差幂 EB；一般非减 gauge 需额外右连续性或实际下确界可取。
- **Dependencies / Evidence / Counterevidence / Status**：infimum 定义及趋近序列；\(F(u)=\{u,u^2\}\) 选 \(v=u\) 时有选中值线性界，而在零附近 \(r_F(u)=u^2\) 不支持真线性 EB。[PD-RESIDUAL](research/canonical/parameter_dictionary.md#pd-residual)，`derived-checked`。零点、输出窗口与空纤维约定随新问题重新固定；不能从算法步长推回完整图条件。

## C31-v1 / PA-WHOLE · 合法块收缩与整条轨道

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：X=R^n，非空闭 S、开 V、块长 m、半径 r,η>0；对每个 V 中距离 S≤r 的块起点、每个合法前缀和每个允许转移，都有可延拓合法词及非减前缀距离界 D_{w,j}、步位移界 G_{w,j}。所有 w,j<m,t∈[0,r] 有 D_{w,j}(t)<η；统一终点包络 Θ(t)=sup_w D_{w,m}(t)≤κt，0≤κ<1；统一块位移 G(t)=sup_w Σ_j G_{w,j}(t) 满足 H(t)=Σ_{q≥0} G(κ^q t)<∞。
- **Conclusion / Scope**：若 x₀∈V、d₀≤r 且 H(d₀)<dist(x₀,X\V)，每条合法轨道都可无限延拓并留在 V，块端点 d(x_{qm},S)≤κ^q d₀，整轨道总长≤H(d₀)，收敛到 S 中一点。量词为每条实际选择，不是存在一条。
- **Definitions / Dependencies / Evidence**：[PA-DEF、PA-WHOLE 完整证明](research/canonical/path_atlas.md#pa-whole)；闭 S、指定度量完备、实际前缀 coverage、统一可求和预算。状态 derived-checked；由 9/09 札记重新推导，外部先行性未核。
- **Counterevidence / Objections / Related Files**：终点收缩不管中间留域；非平凡周期不满足可求和步长。原札记周期推论不能作为本 Claim 的推论。[F12](FAILED_ROUTES.md#f12)。显式 M1 映射的捕获半径已在 [C38](research/topics/path_dynamics/m1_capture.md#m1-capture) 独立重算；历史原生多值循环方程与该映射的身份桥仍未证明。[F23](FAILED_ROUTES.md#f23)。

## C32-v1 / PA-POWER · 无限合法词的统一性门

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：固定 m，对每个合法词 w=(σ₀,…,σ_{m−1}) 逐边有 d_{j+1}≤c_{σ_j}d_j^{α_{σ_j}}，正系数与正指数。则 d_m≤C_w d₀^{A_w}，其中 A_w=Π_j α_{σ_j}，C_w=Π_j c_{σ_j}^{Π_{ℓ>j}α_{σ_ℓ}}。有限词集的全体 A_w>1 给共同小半径；无限词集的一组充分条件是 inf_w A_w>1 与 sup_w C_w<∞，由这组条件可对预设 0<κ<1 给统一小半径收缩。
- **Dependencies / Evidence / Status**：逐次代入及 m=1、A_j=1+1/j、C_j=1 的反例见 [PA-POWER](research/canonical/path_atlas.md#pa-power)；状态 derived-checked。
- **Counterevidence / Scope**：A_w<1 只说明分离上界不能证收缩；联合路径仍可能有限捕获。A_w=1 还要统一控制 C_w。[F12](FAILED_ROUTES.md#f12)。

## C33-v1 / PA-CYCLES · 相位极限独立陈述

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：确定性周期映射 T₀,…,T_{m−1}；C=T_{m−1}∘⋯∘T₀，P_j=T_{j−1}∘⋯∘T₀。若某初值另已证 C^q x₀→x̄₀∈Fix C，且每个 P_j 在 x̄₀ 连续，则 x_{qm+j}→P_j x̄₀；整轨道收敛当且仅当这些相位极限相等。
- **Dependencies / Evidence / Status / Related Files**：[PA-CYCLES](research/canonical/path_atlas.md#pa-cycles) 直接使用连续性；状态 derived-checked。T(x)=1−x 有 Fix T²≠Fix T，表明块固定点不是原算法固定点。该命题不由 C31 的有限总长定理推出。[F12](FAILED_ROUTES.md#f12)。

## C34-v1 / CS-TRANSFER · 局部目标集合一致性

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：有限连续 f:ℝⁿ→ℝ；在 B_α(x̄) 有 f≥f(x̄)，且每个 Γ=zer ∂f 中 B_ς(x̄) 的点满足 f(y)≤f(x̄)。指定 S⊆Γ 且包含全部局部极小点。对每个 0<R<min(α,ς) 及每个 x∈B_{R/4}(x̄)，d(x,S)=d(x,Γ)=d(x,{f≤f(x̄)})。
- **Dependencies / Evidence / Status**：局部三集合一致、球外距离隔离、Fermat 及局部极小的二阶必要条件；[CS-TRANSFER](research/canonical/composite_subregularity.md#cs-transfer) 完整证明。状态 derived-checked；历史复合 C11 是来源别名，与现 C11 不同。
- **Counterevidence / Scope**：S 若随意缩小到一个零点，f(x,y)=x² 即失败；仅 x̄∈Θ₂ 不替代局部最小，f=−x⁴ 为反例。目标集合的身份先于残差界。

## C35-v1 / CS-EB · 满行秩复合真实残差界

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：c:ℝⁿ→ℝᵐ 在全域连续，且在闭球 B̄_R(x̄) 的开邻域 C^{1,1}，Dc 的 β-Lipschitz 预算；A=Dc(x̄) 满行秩，σ₀=σ_min(A)>βR，σ=σ₀−βR>0，J=||A||+βR，r=R/[2(1+J/σ)]。φ:ℝᵐ→ℝ 有限凸，C=argmin φ 非空、c(x̄)∈C；f=φ∘c，S=c^{-1}(C)，F=∂f。对每个 z∈c(B_R) 外层有 d(z,C)≤Ψφ(d(0,∂φ(z)))，Ψφ 非减并趋零。则对每个 x∈B_r(x̄)，d(x,S)≤σ^{-1}Ψφ(r_F(x)/σ)，且局部 Γ=Θ₂=S。全域连续性保证 S 闭，与 C36 最近零点步骤使用的同一前提一致。
- **Dependencies / Evidence / Status**：[CS-EB](research/canonical/composite_subregularity.md#cs-eb) 分开证明满秩切片修复的闭球自映射、凸链式规则、最小奇异值对全部次梯度的下界。状态 derived-checked；外部先行性未审。
- **Counterevidence / Scope**：c(x)=x²,φ(z)=z²/2 使原生线性 EB 不传递为复合线性 EB；秩亏版本是独立开放问题。若外层幂增长 r_{∂φ}(z)≥m₀d(z,C)^a，才取得 q=1/a 与 K=σ^{-1-1/a}m₀^{-1/a}。历史验证脚本不是证明。

## C36-v1 / CS-PROX · 复合的局部 RL 与近端轨道

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：保留 C35 全部前提，再对每个 z∈c(B̄_R)、每个 w∈∂φ(z) 设 ||w||≤M。令 h=βM、λ>0、λh<1。对每对 u,u'∈B_R 和每个 v∈F(u),v'∈F(u')，有〈u−u',v−v'〉≥−h||u−u'||²，故同图块、同 λ 的全对 RL 指数 1、常数 (1+λh)/(1−λh)。每个 x∈B_{R/2} 有唯一 B_R 内局部近端输出，x∈B_{r/2} 则输出在 B_r；不声称完整 J_{λF} 无其他球外纤维。
- **Conditional convergence / Evidence**：再加 Ψ_F(bd)≤κd 对 0≤d≤δ，b=1/[λ(1−λh)]、0<κ<1，以及 d₀≤δ、||x⁰−x̄||+d₀/[(1−λh)(1−κ)]<r/2，才有每条该局部轨道 d_k≤κ^kd₀、有限总长、极限在 S。[CS-PROX](research/canonical/composite_subregularity.md#cs-prox) 的弱凸、最近零点、覆盖和位置预算证明；状态 derived-checked。
- **Objections / Scope**：满秩 EB 单独不提供轨道结论；删除乘子上界或留域、把局部输出升级完整 resolvent 均是新 Claim。

## C37-v1 / CS-MODEL · 曲面上幂与非幂的不同速率

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：c(s,t)=t−(s_+)²，S={(s,(s_+)²):s∈ℝ}；对连续严格增无界 η、η(0)=0 取 φ(z)=∫₀^{|z|}η(u)du，F=∂(φ∘c)。每点 r_F=η(|c|)√(1+4s_+²)，d((s,t),S)≤η^{-1}(r_F)。η(u)=u^a、0<a<1 时，幂 q=1/a 的最佳常数 1；η(u)=u log(e/u) 于 0≤u≤1、随后 η(u)=u 时有趋零 gauge η^{-1}(r)∼r/log(1/r)，但任何 q>1 的幂 EB 失败。
- **Dependencies / Evidence / Status**：[CS-MODEL](research/canonical/composite_subregularity.md#cs-model) 逐点公式、竖线锐性和标量近端方程；状态 derived-checked。对后一模型保持 C36 的全部 λh<1、gauge 兼容和严格留域预算；每条非驻定局部轨道的集合距离和实际点误差均超线性，且每个固定 p>1 的下一步误差/当前误差^p 比值趋∞。[CS-Q1–4](research/canonical/composite_subregularity.md#cs-model-q)用完整近端坐标、真实距离线性化和同轨道长度尾补足一般轨道证明；不是仅由竖线例外推。
- **Objections / Scope**：这里 c 为 C^{1,1} 而非 C²；源文的其他真多值变体未纳入本命题，外部新颖性未审。

## C38-v1 / M1-CAPTURE · 显式外层映射的两步捕获

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：在 Euclidean \(\mathbb R^2\)，令 \(c=2/3\)、\(f(r)=\operatorname{sign}(r)[3(|r|-c)_+/2]^{1/3}\)、\(T(z_1,z_2)=(z_1-f(z_1-3z_2),0)\)、\(Z=[-c,c]\times\{0\}\)、\(z_*=(c,0)\)、\(R=1/(96\sqrt {10})\)。对**每个** \(z\in B_R(z_*)\)，\(T^2z\in Z=\operatorname{Fix}T\)，以后轨道固定。不存在分支选择量词；这是明确给出的单值 \(T\) 的命题。
- **Definitions / Dependencies / Evidence**：同一状态的 \(s=a-3b\) 与 \(h=(3s_+/2)^{1/3}\)，先证明第一步在 \((-c,c+R)\times\{0\}\)，再对第一步超出 \(c\) 的量 \(0<\delta<R\) 直接计算第二步。[对象和完整证明](research/topics/path_dynamics/m1_capture.md#m1-capture)；历史 9/09 多步札记 §5 只作来源线索。
- **Counterevidence / Objections / Status / Scope / Related Files**：`derived-checked`，仅此映射与球；原生多值 `Sign` 广义方程、它的全部允许选择、完整 resolvent 和真正残差尚未恢复，不能用此条给它们认证。[未闭桥](research/topics/path_dynamics/m1_capture.md#m1-obligation)。外部新颖性未审。

## C39-v1 / M1-SHARP · 同一映射的锐一步距离收缩

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：保留 C38 的**同一** \(T,Z,z_*,R\)。对每个 \(z\in B_R(z_*)\)，\(d(Tz,Z)\le(3/\sqrt {10})d(z,Z)\)。常数 \(3/\sqrt {10}<1\) 为这个球上统一距离因子的最小值：\(z_t=(c+3t,t)\)、\(t\downarrow0\) 实现该距离比。
- **Definitions / Dependencies / Evidence**：用完整活动关系 \(s=a-3b\) 而不是分别放大两个标量模；分 \(s\le0\) 和 \(s>0\) 的代数证明在 [M1-SHARP](research/topics/path_dynamics/m1_capture.md#m1-sharp)。`derived-checked`；历史较晚的旗舰架构札记 §2 指出这项修正，本轮重新核算。
- **Counterevidence / Objections / Scope / Related Files**：这**不**直接给出全对 RL、真残差 EB 或局部无限轨道留域；C38 独立地给有限捕获。旧例仍可说明独立最坏标量组合失真，却不能作为“一步距离收缩不存在”的反例。[F14](FAILED_ROUTES.md#f14)。

## C40-v1 / CI-IDENTIFY · 真多值次梯度的局部一步识别

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：在 \(\mathbb R^2\) 固定 \(c(s,t)=t-(s_+)^2\)、\(\nu>0\)、连续严格增无界 \(\eta:[0,\infty)\to[0,\infty)\) 且 \(\eta(0)=0\)，令 \(\phi_\nu(z)=\nu|z|+\int_0^{|z|}\eta(u)du\)、\(F_\nu=\partial(\phi_\nu\circ c)\)、\(S=c^{-1}(0)\)。在 S 上 F 的纤维为 \(Dc^T[-\nu,\nu]\) 而且真多值，在 S 外 \(r_{F_\nu}\ge\nu\)。任取 \(0<R<1/2\)，令 \(M=\nu+\eta(R+R^2),h=2M,r=R(1-2R)/4\)，固定 \(\lambda>0\) 且 \(\lambda h<1\)。对**每个** \(x\in B_{r/2}(0)\) 满足 \(d(x,S)<\lambda\nu(1-\lambda h)\)，唯一基点在 \(B_R(0)\) 的局部近端输出 \(y\) 属于 S，随后相同局部规则固定于 y。
- **Definitions / Dependencies / Evidence**：[CI-OBJECT 和 CI-IDENTIFY 完整计算](research/topics/composite_regular/cusp_identification.md#ci-identify)；需要 [C36](research/canonical/composite_subregularity.md#cs-prox) 的**局部** coverage、满秩、全部乘子界和同图步长估计。其外层 gauge 可取 \(\eta^{-1}((q-\nu)_+)\)。状态 `derived-checked`，从历史复合稿 §5.3 的观察补上输入半径、步长和真实残差门。
- **Counterevidence / Objections / Scope / Related Files**：图多值不等于局部近端输出多值；没有核远端完整 resolvent，也不处理秩亏或所有初值。与一般 Hölder–RL 路线的优劣和外部新颖性未核。

## C41-v1 / OT-MAXIMA · 弱分离缺失时二阶目标 EB 的障碍

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：对 \(f(0)=0\)、\(f(x)=e^{-1/x^2}(2+\sin(1/x^4))\) \((x\ne0)\)，令 \(\Gamma=\{f'=0\}\)、\(\Theta_2=\{x\in\Gamma:d^2 f(x\mid0)(w)\ge0\ \forall w\}\)。存在 \(x_k\downarrow0\) 使 \(f'(x_k)=0,f''(x_k)<0\)，故 \(d(x_k,\Theta_2)>0\)。对**任意** \(\Psi\) 满足 \(\Psi(0)=0\)，不存在包含 0 的邻域使 \(d(x,\Theta_2)\le\Psi(|f'(x)|)\) 在整个邻域成立。
- **Definitions / Dependencies / Evidence**：[OT-MAXIMA](research/topics/composite_regular/oscillating_target.md#ot-maxima) 的 \(u=x^{-4}\) 区间变号及负二阶导证明；\(f\in C^\infty\)，0 是严格全局极小点但近邻驻点函数值为正。状态 `derived-checked`；历史复合稿 §6.2 是来源线索。
- **Counterevidence / Objections / Scope / Related Files**：只否定没有目标一致/弱分离前件时**到完整 \(\Theta_2\)** 的误差界；不否定到 \(\Gamma\) 的界或 [C34](research/canonical/composite_subregularity.md#cs-transfer) 在完整前提下的正向结论。[F15](FAILED_ROUTES.md#f15)。

## C42-v1 / PS-RATE · 幂次剪切的可达速率校准

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：\(0<\gamma<1\)、\(q>1/\gamma\)、\(\alpha=\gamma q>1\)，在 \(\mathbb R^2\) 固定 \(\lambda=1\) 与 \(J(t,z)=(t+|z|^\gamma,P_\alpha z)\)，\(F=J^{-1}-I\)、\(S=\mathbb R\times\{0\}\)。对全部 \((s,u)\)，\(d((s,u),S)\le r_F(s,u)^q\)，而 \(q\) 在 \(u\to0\) 不可增大。对全部 \(0<|z|<1\) 的实际轨道一步，有 \(d(J(t,z),S)=d((t,z),S)^{\gamma q}\)，且 \(d(Jx,S)/\|x-Jx\|^q\to1\) 当 \(|z|\downarrow0\)。每个**有界**且含法向邻域的输入矩形上反射 \(2J-I\) 有全对 \(\gamma\)-Hölder 界，此指数不能增大。
- **Definitions / Dependencies / Evidence**：[PS-OBJECT、PS-RATE 与有界窗口证明](research/topics/path_dynamics/power_shear.md) 直接反演完整图、比较真残差、算沿法向比例和切向位移预算；状态 derived-checked，历史 GX-071 / 9/01 foundations §9.2 是来源别名。
- **Counterevidence / Objections / Scope / Related Files**：无界全图不继承次线性全对 RL；整个有界矩形不自动不变，单条轨道需正切向余量。只证明 \(\gamma q\) 在此反向校准族**可达到**，不是普适精确速率、必要条件或有界窗最优 RL 常数。[C43](research/topics/path_dynamics/oscillatory_shear.md) 是不同对象的保守指数对照。

## C43-v1 / OS-SCALING · 粗全对指数与双边实际阶分离

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：在 \(\mathbb R^2\) 固定 \(q>1,0<\gamma<1,\beta=q/\gamma-1\)，\(h(0)=0,h(x)=|x|^q\sin(|x|^{-\beta})\) 非零时，\(J(x,y)=(P_qx,P_qy+h(x))\)，\(F=J^{-1}-I,\lambda=1\)。对**全部** \(z\)，\(2^{-1-q/2}\|z\|^q\le\|Jz\|\le\sqrt5\|z\|^q\)。对足够小的球内全部非零轨道，局部零集为 \(\{0\}\)，距离有统一双边 \(q\)-阶；完整 \(F\) 的真实残差有局部 \(q\)-EB 而无任何更大幂指数。反射 \(2J-I\) 在每个有界输入窗为全对 \(\gamma\)-Hölder，在含零邻域无更高指数。
- **Definitions / Dependencies / Evidence**：[OS-OBJECT / SCALING / REFLECTION](research/topics/path_dynamics/oscillatory_shear.md) 的双边范数、局部固定点、两尺度 Hölder 与相位极值序列的直接证明；状态 derived-checked，来源别名 GX-072 / 9/01 foundations §9.3。
- **Counterevidence / Objections / Scope / Related Files**：实际阶 \(q>\gamma q\) 说明全对最坏指数可能保守，不反驳 C42 的可达构造；归一化 Q 因子未证明有极限。零集只在原点附近孤立，完整图在其他远端仍有零点；无界全图次线性 RL 不成立。外部先行性未核。

## C44-v1 / DE-ESCAPE · 自然 Minty 域上一步尺度不等于收敛阶

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：取 \(0<\alpha<1,\beta>0,0<\delta<1,\lambda=1,D=[-\delta,\delta]\)，\(C(0)=0,C(x)=P_\alpha(x)[2+\sin(|x|^{-\beta})]\) 非零时，\(J=(I+C)/2\) 仅在 D 定义，\(\operatorname{gph}F=\{(Jx,x-Jx):x\in D\}\)。\(S=\operatorname{zer}F=\{0\}\)。对**每个**非零初值 \(x_0\in D\)，迭代 \(x_{k+1}=Jx_k\) 有有限的首次 \(x_k\notin D\)；一步 \(r_+=\Theta(r^\alpha)>r\)。零点锚定反射最大指数为 \(\alpha\)、局部常数 3；全对反射最大指数为 \(\alpha/(\beta+1)\)。对所有充分小非零输出 u 的完整纤维，\(d(u,S)/r_F(u)\to1\)，线性 EB 常数的缩域下确界 1，任何 \(q>1\) 幂 EB 失败。
- **Definitions / Dependencies / Evidence**：[DE-OBJECT / EXPONENT / ESCAPE / RESIDUAL](research/topics/path_dynamics/domain_escape.md) 的两尺度证明、单调半径与多原像一致残差比；状态 derived-checked，历史 GX-073 / 9/01 foundations §9.4 是来源别名。
- **Counterevidence / Objections / Scope / Related Files**：只给原关系**自然域**内轨道的有限逃逸，不谈未定义延拓后的动力；不能由一步指数声称收敛。把选中残差比提升到真实 infimum 依赖所有原像一致趋零及非空紧纤维；改变 D 须另立版本。外部先行性未核。

## C45-v1 / IZ-PPA · 孤立零点上指定分支的上阶

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：实 Hilbert 空间 \(H\)、\(\lambda>0,q>1,\rho>0\)，\(p\in S=F^{-1}(0)\) 局部孤立。指定单值 \(T:V\to H\)，每个 \(x\in V\) 都有 \(Tx\in J_{\lambda F}(x)\)，\(T(p)=p\)。存在 \(V_0\subset V\)、输出球 U 和 \(\eta>0\)，使每个 \(x\in V_0\) 的 \(Tx\in U,\|(x-Tx)/\lambda\|<\eta\)，且这些输出满足真实 EB \(\|Tx-p\|\le\rho r_F(Tx)^q\)、\(\rho\eta^{q-1}\le\lambda/2\)。则 \(\|Tx-p\|\le\rho(2/\lambda)^q\|x-p\|^q\)。若闭输入球 \(\overline B(p,\delta)\subset V_0\) 且 \(C_q\delta^{q-1}<1\)，其中 \(C_q=\rho(2/\lambda)^q\)，该球内每条由 T 生成的轨道留域、趋 p，满足 \(r_{k+1}\le C_qr_k^q\)。
- **Definitions / Dependencies / Evidence**：[IZ-GERM/FIBERS/PPA](research/canonical/isolated_zero_flatness.md#iz-ppa) 给逐图点剪切、真实残差方向、小步门、球不变与完整归纳。状态 derived-checked；旧 RL_foundations §7.1–7.5 是来源，现版本明确输出 EB 的残差窗口和所有输入的分支门。
- **Counterevidence / Objections / Scope / Related Files**：这是 upper \(q\)-order，不含正 Q 因子；只对指定 T，不升级为完整多值 resolvent 的全部选择。选中图值的幂界不能无条件倒推真实 EB，见 [IZ-FIBERS 双值反例](research/canonical/isolated_zero_flatness.md#iz-fibers)。外部优先性未核。

## C46-v1 / IZ-FACTOR · 精确因子的额外归一化门

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：在 C45 的不终止轨道上令 \(w_k=(x^k-x^{k+1})/\lambda\)。如果另有 \(\|x^{k+1}-p\|/\|w_k\|^q\to\mu\in(0,\infty)\)，则 \(\|x^{k+1}-p\|/\|x^k-p\|^q\to\mu/\lambda^q\)。
- **Definitions / Dependencies / Evidence**：[IZ-FACTOR](research/canonical/isolated_zero_flatness.md#iz-factor) 的三角双边界与 \(q>1\)；derived-checked，从旧 §7.6 重新核算。
- **Counterevidence / Objections / Scope / Related Files**：归一化极限是额外假设，C45 的上界自身不产生它；不对有限终止或完整 resolvent 的其他分支声称正因子。

## C47-v1 / DC-GAP · GX-074 的独立 coverage 障碍

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：在 \(\mathbb R\) 令 \(K=\{0\}\cup\{1/n:n\ge1\}\)、\(\lambda>0\)、\(F(u)=\{0\}\) 对 \(u\in K\)，域外空值；\(S=K\)。完整紧图在全部图点对上对**每个** \(0<\gamma\le1\) 满足 \(\mathrm{RL}(\lambda,\gamma,1)\)，常数 1 在整个 K 上锐；全部有限残差输出有 \(d(u,S)=r_F(u)=0\)。但是自然输入域恰为 K，任何以 0 为心的开球均不被覆盖。
- **Definitions / Dependencies / Evidence**：[DC-OBJECT/GAP](research/topics/path_dynamics/discrete_coverage.md#dc-gap) 逐对计算 Cayley、完整纤维、EB 的作用域与域外无步；derived-checked，旧 GX-074 / foundations 注 1.5 是来源。
- **Counterevidence / Objections / Scope / Related Files**：若把目标换成 \(\{0\}\)，在 \(1/n\) 上真 EB 就失败；不能偷换目标以声称更强结论。反例只否定从 RL 和有限残差 EB 推出输入 coverage，不否定额外假设 coverage 的 PPA 定理。[F16](FAILED_ROUTES.md#f16)。

## C48-v1 / NA-DRIFT · 输出锚距离与最近点漂移的包络

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：实 Hilbert 空间，非空 \(S\subset F^{-1}(0)\)、固定 \(\lambda>0\) 与指定 \(J:D\to H\) 的每个 \(x\in U\subset D\)，取 \(y=Jx\)、\(w=(x-y)/\lambda\in F(y)\)。对整个 \(0<d(x,S)\le r_0\) 家族，假设 \(P_S(x),P_S(y)\ne\varnothing\)。置 \(r_x=d(x,S),a(x)=d(x,P_S(y)),\delta(x)=d(P_S(x),P_S(y))\)。对每个 x，\(r_x\le a(x)\le r_x+\delta(x)\le3a(x)\)，相应非负上包络满足 \(\mathcal A(r)\le\chi(r)\le3\mathcal A(r)\)。
- **Definitions / Dependencies / Evidence**：[NA-OBJECT/DRIFT](research/canonical/nonisolated_alignment.md#na-drift) 用任意近似实现两集合间 infimum 的点对证明；derived-checked，从旧 foundations §8.1 重写。非空实际距离趋零时 \(\mathcal A(r)\le Kr^\theta\) 必有 \(\theta\le1\)。
- **Counterevidence / Objections / Scope / Related Files**：未声称投影集合间最近点对取到；定义本身不保证锚包络有幂界。若投影集合不保证非空，用 NA-APPROX 的另一陈述，不把两种前提混写。

<a id="c49-v1"></a>
## C49-v1 / NA-COMPOSE · 旧幂包络的未限制指数版本

- **Status**：`refuted`，只针对旧幂包络推论的 gauge 定义域；逐点 NA-3 的真 EB 合成未被否定。
- **Exact Statement / Objects / Domain / Quantifiers**：在 C48 的实 Hilbert 指定分支、完整真残差与有限非减 \(\psi:[0,\eta_\psi)\to[0,\infty)\) 等 C49-v2 基本前提下，允许任意实 \(\theta\) 且 \(\mathcal A(r)\le Kr^\theta\)，仅检查端点 \((2K/\lambda)r_0^\theta<\eta_\psi\)，便对**每个** \(0<r\le r_0\) 写 \(\psi((2K/\lambda)r^\theta)\) 为输出上界。
- **Counterevidence / Related Files**：[F38](FAILED_ROUTES.md#f38) 的 \(\theta=-1\) 例满足端点门而右端在更小 r 超出 gauge 定义域。正指数必须是额外假设，见 C49-v2；这不是一般 NA-3 的反例。

<a id="c49-v2"></a>
## C49-v2 / NA-COMPOSE · 非孤立零集的条件 gauge 合成

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：在 C48 同一全体输入家族上，要求每个实际步 \(t=\|w(x)\|<\eta_\psi\)，输出的真实 EB \(d(Jx,S)\le\psi(r_F(Jx))\)，\(\psi\) 有限非减且 \(\psi(t)=o(t)\)，全部达到的 t 有 \(\psi(t)\le\lambda t/2\)。若 \((2/\lambda)[r_x+\delta(x)]<\eta_\psi\)，则 \(d(Jx,S)\le\psi((2/\lambda)a(x))\le\psi((2/\lambda)[r_x+\delta(x)])\)。若另取 **\(K>0,\theta>0\)**，对全部 \(0<r\le r_0\) 有 \(\mathcal A(r)\le Kr^\theta\) 且缩域使 \((2K/\lambda)r_0^\theta<\eta_\psi\)，则输出距离包络至多 \(\psi((2K/\lambda)r^\theta)\)；\(\psi(t)=\rho t^q\) 时为上指数 \(\theta q\)。
- **Definitions / Dependencies / Evidence**：[NA-COMPOSE](research/canonical/nonisolated_alignment.md#na-compose) 的 \(|a(x)-\lambda t|\le d(Jx,S)\) 是承重引理；同一实际输出的真 infimum 与 gauge 单调性给结论。状态 derived-checked，旧 §8.2 的近锚界重算。
- **Counterevidence / Objections / Scope / Related Files**：这是指定 J 的逐点/包络上界，未给全轨道留域、完整 resolvent 任意选择或指数最优。旧 C49-v1 在 \(\theta<0\) 时右端越过 gauge 域，见 [F38](FAILED_ROUTES.md#f38)。无 proximinality 用 [NA-APPROX](research/canonical/nonisolated_alignment.md#na-approx) 的正容差和额外预算；不得省略。外部先行性未核。

<a id="c50-v1"></a>
## C50-v1 / NA-SHARP · 旧固定小步推出 \(B=1/\lambda\) 的版本

- **Status**：`refuted`，只针对从固定小步窗口推出归一化常数；同序列三个正比值的乘积恒等式保留。
- **Exact Statement / Objects / Domain / Quantifiers**：在 C48/C49 的指定分支和 \(\psi=o(t)\)、\(\psi(t)\le\lambda t/2\) 的实际步窗下，取 \(r_n\downarrow0\) 且 \(a_n/r_n^\theta\to A>0,t_n/a_n\to B>0,s_n/t_n^q\to C>0\)；不要求 \(t_n\to0\)，仍断言 \(B=1/\lambda\)。
- **Counterevidence / Related Files**：[F38](FAILED_ROUTES.md#f38) 的 \(\theta=0,t_n\to5/4\) 例给 \(B=5/4\ne1\)（\(\lambda=1\)）。修补版 C50-v2 显式要求步长趋零；乘积极限在旧版中也成立。

<a id="c50-v2"></a>
## C50-v2 / NA-SHARP · 同序列饱和才能得到 \(\theta q\) 见证

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：在 C48 的同一序列 \(x_n\) 上，令 \(r_n=d(x_n,S)\downarrow0,a_n=a(x_n),t_n=\|w(x_n)\|,s_n=d(Jx_n,S)\)。若 \(a_n/r_n^\theta\to A>0,t_n/a_n\to B>0,s_n/t_n^q\to C>0\)，则 \(s_n/r_n^{\theta q}\to CB^qA^q\)；同序列双边 \(\asymp\) 前提给双边阶。在 C49-v2 的小步超线性 EB **且 \(t_n\to0\)** 下，必有 \(B=1/\lambda\)；若 \(\theta>0\) 且上述正比值极限成立，步长趋零自动成立。
- **Definitions / Dependencies / Evidence**：[NA-SHARP](research/canonical/nonisolated_alignment.md#na-sharp) 的比值乘积及 C49-v2/NA-COMPOSE 在 \(t_n\to0\) 下的步长误差 \(o(t_n)\)；derived-checked，从旧 §9.1 重算。
- **Counterevidence / Objections / Scope / Related Files**：分别在不同序列取得两个最坏指数不足以给 \(\theta q\) 的锐性；C49 的上界不自动提供此序列或正 Q 因子。GX-071 只是一个具体可达构造，不代表普适必要性。

## C51-v1 / MA-REFLECT · 输出近锚的渐近反射

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：实 Hilbert 空间、\(\lambda>0,S\subset F^{-1}(0)\) 非空，任意实际图点 \((y,w)\)、\(0<t=\|w\|<\eta\)，真残差输出 EB \(d(y,S)\le\psi(r_F(y))\)，\(\psi\) 有限非减且 \(o(t)\)。逐点选 \(p\in S\) 满足 \(\|y-p\|\le d(y,S)+e(t)\)，\(e(t)\ge0,e(t)=o(t)\)，\(e(t)>0\) 时不需投影取到，\(e(t)=0\) 时需取到。置 \(x=y+\lambda w,\widehat x=y-\lambda w,\delta_t=(\psi(t)+e(t))/(\lambda t)\)。当 \(\delta_t<1\) 有 MA-1 的双边反射比及相对缺陷界；沿任何 \(t_n\to0\) 的合法序列，比值趋 1。
- **Definitions / Dependencies / Evidence**：[MA-OBJECT/REFLECT](research/canonical/moving_anchor_reflection.md#ma-reflect) 以同一图点和 p 的三角双边界直接证明；derived-checked，从旧 foundations §6.1 重算。
- **Counterevidence / Objections / Scope / Related Files**：p 可随图点移动；不能改成固定零点、所有图点对的 reflector 模，或集合距离收缩。[MA-LIMIT](research/canonical/moving_anchor_reflection.md#ma-limit) 给完整具体反例；外部先行性未核。

## C52-v1 / MA-POWER · 移动锚幂型缺陷

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：在 C51 的同一图点和 p 上，若 \(q>1,\rho,c\ge0\)、真 EB \(d(y,S)\le\rho r_F(y)^q\)、\(\|y-p\|\le d(y,S)+c\|w\|^q\)，令 \(A=\rho+c\)。当 \((A/\lambda)\|w\|^{q-1}\le1/2\)，有 \(\|\widehat x-(2p-x)\|\le2^{q+1}A\lambda^{-q}\|x-p\|^q\)。
- **Definitions / Dependencies / Evidence**：[MA-POWER](research/canonical/moving_anchor_reflection.md#ma-power) 的 \(\|x-p\|\ge\lambda\|w\|/2\) 和缺陷恒等式；derived-checked，从旧 §6.2 重算。
- **Counterevidence / Objections / Scope / Related Files**：常数为充分界，未证最优；\(A=0\) 的零缺陷单独由恒等式得出。结论只相对逐点 output-near p，不提供 branch existence、全对 RL 或 PPA 留域。

## C53-v1 / NB-LOCAL · 近似零点锚下指定分支的有限长度

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：实 Hilbert \(H\)、完整 \(F\)、\(S=F^{-1}(0)\ne\varnothing\)、\(\bar x\in S\)、\(U=B(\bar x,R)\)、\(\lambda>0,L\ge0,0<\gamma\le1,\delta>0\)。指定 **同一个** \(T:U\to H\) 对每个 \(x\in U\) 都有真实近端图值 \((Tx,(x-Tx)/\lambda)\)（NB-B）；对每个 \(x\in A_\delta=\{x\in U:d(x,S)\le\delta\}\)，**包括零距离输入**，有一列 \(p_n\in S\) 满足 \(\|x-p_n\|\to d(x,S)\) 且逐项满足 \(\|2Tx-x-p_n\|\le L\|x-p_n\|^\gamma\)（NB-A），且每个实际输出满足真全纤维残差窗口 \(r_F(Tx)<\eta\)、\(d(Tx,S)\le\psi(r_F(Tx))\)（NB-E）。其中 \(\psi:[0,\eta)\to[0,\infty)\) 有限非减、零点连续、\(\psi(0)=0\)；\((\delta+L\delta^\gamma)/(2\lambda)<\eta\)，\(c=\limsup_{t\downarrow0}\psi((t+Lt^\gamma)/(2\lambda))/t<1\)。记 \(\Phi(t)=\psi((t+Lt^\gamma)/(2\lambda))\)，选 \(c<\theta<1\) 和使 \(\Phi(t)\le\theta t\) 的 \(0<\delta_\theta\le\delta\)。对每个 \(x^0\in U\)、\(r_0=d(x^0,S)\le\delta_\theta\)，**再要求** \(\|x^0-\bar x\|+\frac12[r_0/(1-\theta)+Lr_0^\gamma/(1-\theta^\gamma)]<R\)（NB-2）。则指定轨道全程合法、\(r_k\le\theta^kr_0\)、总长度至多 NB-2 中的方括号半值、趋于 \(S\) 且有该预算的尾界；并有 \(U\cap\overline S=U\cap S\).
- **Definitions / Dependencies / Evidence**：[NB-OBJECT/NB-LOCAL](research/canonical/named_branch_local.md#nb-local) 从逐图点恒等式、真残差方向、全家族量词和 Hilbert 完备性独立证明；旧 foundations §4 是来源。状态 derived-checked，文献先行性未核。
- **Counterevidence / Objections / Scope / Related Files**：A 只是 anchored，不是全对 RL；没有最近点、全局闭 \(S\) 的要求。不能将指定 \(T\) 的结论升级为完整 \(J_{\lambda F}\) 的任意选择；若 A 排除零距离输入，局部闭性及极限归属的论证失效。需对完整纤维另证统一条件。

## C54-v1 / NB-POWER · 幂次上界与退化端点

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：在 C53 同一 \(F,T,U,S\) 和所有输出窗口假设下令 \(\psi(t)=\rho t^q\)，\(\rho,q>0\)。当 \(0<\gamma<1,L>0\)，充分门是 \(\gamma q>1\)，或 \(\gamma q=1\) 且 \(\rho(L/(2\lambda))^q<1\)；当 \(\gamma=1\)，充分门是 \(q>1\)，或 \(q=1\) 且 \(\rho(1+L)/(2\lambda)<1\)；当 \(L=0\)，不论打印的 \(\gamma\)，充分门是 \(q>1\)，或 \(q=1\) 且 \(\rho/(2\lambda)<1\)。每种情况还需缩半径及 C53 的实际初值留域预算；结论是相应一步 upper order、C53 有限长度，以及临界系数的 ratio limsup 上界。
- **Definitions / Dependencies / Evidence**：[NB-POWER](research/canonical/named_branch_local.md#nb-power) 对 C53 的 \(\Phi(r)\) 分别展开并核退化参数；derived-checked，与 R03 的非退化门槛相容，但 C53 的对象与量词不同。
- **Counterevidence / Objections / Scope / Related Files**：指数低于 1 时此上界不判定收敛或发散；系数只为该证明证书的充分量，不是一般必要界。Upper order 不给双边精确阶或正 Q 因子；\(L=0\) 时不能沿用 \(\gamma q\) 标签。

## C55-v1 / NB-OSCILLATION · 锚定线性 RL 不推出全对线性 RL

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：在 \(\mathbb R,\lambda=1\) 取 \(T(0)=0,T(x)=x[3/10+(1/10)\sin(x^{-2})]\)（\(x\ne0\)），完整定义 \(F(y)=\{x-y:T(x)=y\}\)。对唯一 \(S=\{0\}\) 及每个输入，A 以 \(\gamma=1,L=3/5\) 成立，且真 EB 为 \(|y|\le(2/3)r_F(y)\)，故 C53 的 \(\Phi(r)=(8/15)r\)；但任何零邻域上此完整图的全对 \(\gamma=1\) RL 均失败。
- **Definitions / Dependencies / Evidence**：[NB-OSCILLATION](research/canonical/named_branch_local.md#nb-oscillation) 以 \(1/5\le a(x)\le2/5\) 控制所有原像的真残差，并以 Cayley 导数沿明确序列无界证明不蕴含；新构造，derived-checked。
- **Counterevidence / Objections / Scope / Related Files**：只排除全对线性指数，不排除其他较弱 Hölder 指数。不能以这个例子的完整 \(J_F=T\) 反推任意原关系的完整 resolvent 同一性；外部优先性未核。

## C56-v1 / AV-BRIDGE · 全对图块到指定锚接口

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：实 Hilbert \(H\)、完整 \(F\)、\(S=F^{-1}(0)\ne\varnothing\)、\(G\subset\operatorname{gph}F\)、\(\lambda>0\)。若 \(G\) 对任意两图点满足同一 \(L\ge0,0<\gamma\le1\) 的全对 RL，\(U\subset M_+(G)\)，且对 active set \(A\subset U\) 的每个输入 \(d(x,S_G)=d(x,S)<\infty\)，其中 \(S_G=\{p\in S:(p,0)\in G\}\)，则图块唯一指定分支在 \(U\) 上存在；对所有 \(x\in A\) 可取近似最近 \(p_n\in S_G\) 满足 C53 的锚界，且反射在 \(U\) 的任意两输入间有全对 Hölder 模。
- **Definitions / Dependencies / Evidence**：[AV-OBJECT/BRIDGE](research/canonical/all_pairs_verifier.md#av-bridge) 使用剪切单射、覆盖、同图块零锚及距离 infimum 重算旧 foundations §3.1；derived-checked。若要调用 C53，另加对实际输出的真残差 E、兼容和初值留域预算。
- **Counterevidence / Objections / Scope / Related Files**：不要求 \(S_G=S\)，但保距离的 (AV-2) 不可凭 RL 与 coverage 删除，见 C57。完整 \(J_{\lambda F}\) 的任意输出还需对完整输入纤维排他；不提供全局 closedness 或算法不变性。

## C57-v1 / AV-GAP · 失去零锚保距离的完整关系反例

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：\(H=\mathbb R,\lambda=1,F(y)=\{0,y\}\)、\(G=\{(y,y):y\in\mathbb R\}\)。全图块任意两点以 \(L=0\) 满足每个 \(0<\gamma\le1\) 的 RL，且 \(M_+(G)=\mathbb R\)，但完整 \(S=\mathbb R\)、\(S_G=\{0\}\)，对每个 \(x\ne0\) 有 \(d(x,S_G)=|x|>0=d(x,S)\)。指定 \(T(x)=x/2\) 不固定这些零距离输入；完整 \(J_F(x)\) 还同时含 \(x\) 与 \(x/2\)。
- **Definitions / Dependencies / Evidence**：[AV-GAP](research/canonical/all_pairs_verifier.md#av-gap) 直接计算全部图值、自然域、反射与零集；新反例，derived-checked。
- **Counterevidence / Objections / Scope / Related Files**：否定“全对图块 RL + coverage 自动产生 C53 的 A”及“图块单值自动给完整排他”，不是对 C56 的反例；其 (AV-2) 不成立。即使真输出 EB 在本例成立，仍不能替代零锚保距离。

## C58-v1 / CG-CLOSURE · 闭图与自然 Minty 域的闭性

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：实 Hilbert 空间 \(H\)、\(\lambda>0\)、非空图块 \(G\subset H\times H\)；存在 \(R>0\) 及有限 \(\omega:[0,R)\to[0,\infty)\)，满足 \(\omega(0)=0\)、\(\lim_{t\downarrow0}\omega(t)=0\)，且对 **每一对** Minty 输入差小于 \(R\) 的图点有 \(\|\Delta M_-\|\le\omega(\|\Delta M_+\|)\)。则 \(D=M_+(G)\) 上 Cayley \(C\) 单值并唯一连续延拓至 \(\overline D\)；图的闭包是该延拓的 Cayley pullback。特别地，\(G\) 闭 iff \(D\) 闭；**若另有 \(G\) 闭且 \(D\) 在整个 \(H\) 稠密**，才有 \(D=H\)。
- **Definitions / Dependencies / Evidence**：[CG-OBJECT/CLOSURE](research/canonical/closed_graph_minty_domain.md#cg-closure) 从同一图块的剪切逆映射、近对角线模和 Hilbert 完备性独立证明，derived-checked。旧 foundations §1.1–§1.4 只是坐标与闭性例的来源；该闭域定理不是旧稿状态的升级。
- **Counterevidence / Objections / Scope / Related Files**：闭图单独不足以 coverage，\(G=[0,1]\times\{0\}\) 有完整反例；稠密但不闭也不足，\(G=\mathbb Q\times\{0\}\subset\mathbb R^2\) 的自然域是 \(\mathbb Q\ne\mathbb R\)，并满足模 \(\omega(t)=t\)。后一项由空白接收审查发现总账抄漏合取前提，规范证明与 E102 原已正确。没有零点消失模时闭域亦不保闭图。一般跳跃模只保证延拓/闭性，不声称闭包在跳跃尺度仍保同一模。图块结论不排除完整关系中图块外的纤维；文献先行性未核。[CG-BOUNDARY](research/canonical/closed_graph_minty_domain.md#cg-boundary)。

## C59-v1 / RW-POSITIVE · 一般 gauge 的窗口到邻域转换

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：实 Hilbert \(H\)、完整 \(F:H\rightrightarrows H\)、\(S=F^{-1}(0)\ni\bar u\)、真残差 \(r_F=d(0,F(u))\)。有限非减 \(\psi:[0,\eta)\to[0,\infty)\)、\(\psi(0)=0\)、原点连续。若存在 \(U\ni\bar u\)、\(0<\delta<\eta\)，对 **每个** \(u\in U\) 且 \(r_F(u)<\delta\) 有 \(d(u,S)\le\psi(r_F(u))\)，并且 \(\psi(\delta)>0\)，则在 \(V=U\cap B(\bar u,\psi(\delta))\) 对 **每个** \(r_F(u)<\eta\) 的 \(u\) 成立同一界。若 gauge 另有全域非减延拓，可将无窗口量词扩大至全部可评价的有限残差（空纤维按 \(+\infty\) 约定）。
- **Definitions / Dependencies / Evidence**：[RW-OBJECT/POSITIVE](research/canonical/residual_window_bridge.md#rw-positive) 用 \(d(u,S)\le\|u-\bar u\|\) 与阈值以上的 gauge 单调性直接证明；derived-checked。旧 foundations 定义0.4 只给正幂特殊情形；本页一般充分门为独立推导。
- **Counterevidence / Objections / Scope / Related Files**：正阈值不是普遍必要条件；没有它时闭图完整关系也可窗口版真而邻域版假，见 [RW-FLAT](research/canonical/residual_window_bridge.md#rw-flat)。有限定义域外 \(\psi(r_F(u))\) 无定义，不能把受限可评价量词暗写成所有 \(u\)；文献先行性未核。

## C60-v1 / DR-TAN · 切触线与抛物线的算法残差

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：\(C=\mathbb R\times\{0\},D=\{(s,s^2):s\in\mathbb R\}\subset\mathbb R^2\)，\(U=\{(a,b):b>-1/2\}\)，\(T=I-P_C+P_DR_C\)、\(G=I-T\)。\(P_DR_C\) 在整个 \(U\) 单值，\(S=G^{-1}(0)=\{(0,b):b>-1/2\}\)。对原点附近 **所有** \(z=(a,b)\in U\)，若 \(a=s+2s(s^2+b)\)，则 \(d(z,S)=|a|\le(1+2|b|+2s^2)\|Gz\|^{1/2}\)；半阶局部最优模为 1，任何 \(q>1/2\) 的相同目标幂 EB 失败。不存在原点邻域上统一 \(\rho<1\) 的 \(d(Tz,S)\le\rho d(z,S)\)。
- **Definitions / Dependencies / Evidence**：[DR-TAN](research/topics/examples/dr_tangency_transversality.md#dr-tangent) 从全管唯一投影及 \(G=(2s(s^2+b),-s^2)\) 重算；\(z_s=(s,-s^2)\) 达成半阶模 1 和一步距离比 1。状态 `derived-checked`；来源为 9/01 ZIP `work/c_gx066_077.md` GX-069，详见正文哈希。
- **Counterevidence / Objections / Scope**：这是算法残差，不是 \(N_C+N_D\) 的 EB；\(D\) 非凸、投影唯一只在所列管上。管不变不保证每条轨道留在某个小邻域或有指定渐近率。文献优先性未核。

## C61-v1 / DR-TRANS · 横截线的精确线性模

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：\(C,D\subset\mathbb R^2\) 为过原点且夹角 \(0<\theta<\pi/2\) 的直线；全空间同一 \(T=I-P_C+P_DR_C\)、\(G=I-T\)。令 \(c=\cos\theta,s=\sin\theta\)，某旋向的 \(Q_\theta\) 使 \(T=cQ_\theta\)、\(G=I-cQ_\theta\)。对 **所有** \(z,z'\)，\(\|Gz-Gz'\|=s\|z-z'\|\)；\(G^{-1}\) 全局 Lipschitz、MR/MSR 精确模 \(1/s\)，\(\|T^kz\|=c^k\|z\|\) 对每个 \(k\ge0\)。
- **Definitions / Dependencies / Evidence**：[DR-TRANS](research/topics/examples/dr_tangency_transversality.md#dr-transverse) 的平面反射复合和奇异值恒等式；状态 `derived-checked`。来源为同一 9/01 ZIP GX-070，不将它和 C60 当作同一算子的改参。
- **Counterevidence / Objections / Scope**：法锥和 \(N_C+N_D\) 的定义域和残差不同；横截构造不能给任意两集合的普遍模。外部先行性未核。

<a id="c62-v1"></a>
## C62-v1 / PS-FIBER-IDENTITY · 只核有限纤维的旧推论

- **Status**：`refuted`；这是旧 C62 复合陈述中漏量词的纤维等式，不反驳平稳律吸收主定理。
- **Exact Statement / Objects / Domain / Quantifiers**：在下列 C62-v2 的同一有限维、固定 \(\lambda>0\)、proper Borel \(f\) 与支持完整全局近端纤维的 Borel 核条件下，仅要求“每个**有限多值** \(P_\lambda f(x)\) 的不同成员均获正选择概率”，便断言对**所有** \(x\in\operatorname{dom}f\)，\(A_K=\{x:P_\lambda f(x)=\{x\}\}\)。无穷纤维未受这一前提约束。
- **Counterevidence / Related Files**：[F37](FAILED_ROUTES.md#f37) 和 [PS-ABSORPTION](research/topics/random_markov/proximal_selection_seam.md#ps-absorption) 的 \(f(y)=-y^2/2\) 紧区间例在 \(x=0\) 有无穷纤维而 \(K(0)=\delta_0\)。主等价 \(\pi K=\pi\iff\pi(A_K)=1\) 未失败；修补版另立 C62-v2。

<a id="c62-v2"></a>
## C62-v2 / PS-ABSORPTION · 固定全局近端的平稳律吸收

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：有限维 \(\mathbb R^n\)、\(\lambda>0\)、同一个 proper Borel \(f:\mathbb R^n\to(-\infty,+\infty]\)。对每个 \(x\in\operatorname{dom}f\)，全局最小解集合 \(P_\lambda f(x)\ne\varnothing\)；Borel 核 \(K(x,P_\lambda f(x))=1\)。令 \(A_K=\{x\in\operatorname{dom}f:K(x,\{x\})=1\}\)。对 **每个** 支撑于 \(\operatorname{dom}f\) 的概率律 \(\pi\)，\(\pi K=\pi\) 当且仅当 \(\pi(A_K)=1\)，不要求 \(f\) 可积或二阶矩。附加**每个**完整纤维 \(P_\lambda f(x)\) 均有限且其每个成员获正选择概率，才有 \(A_K=\{x:P_\lambda f(x)=\{x\}\}\)。
- **Definitions / Dependencies / Evidence**：[PS-ABSORPTION](research/topics/random_markov/proximal_selection_seam.md#ps-absorption) 以同律下有界严格递增 \(\arctan f\) 避免 \(\int|f|\) 的隐藏门，再用平方罚项的严格下降。`derived-checked`；来源 9/14 非乘积近端稿 §3，已重构而非继承标题。
- **Counterevidence / Objections / Scope**：仅对同一个目标的**全局**近端最小解和域内平稳律；非凸 limiting-subdifferential 的完整 resolvent 可含非最小驻点，随机切换目标亦另需证明。旧 C62-v1 只核有限纤维即断言完整吸收点身份，已由 [F37](FAILED_ROUTES.md#f37) 反驳；主吸收等价保留。外部新颖性未核。

## C63-v1 / PS-SEAM · 闭近端图与非不变极限的 law-step 障碍

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：\(\lambda=1,H=\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right),b=(3,3)\)，\(f(y)=\tfrac12y^THy-b^Ty+4\mathbf1_{y\ne0}\)，\(Q=H+I\)、\(t(x)=Q^{-1}(b+x)\)、\(g(x)=\tfrac12(b+x)^TQ^{-1}(b+x)\)。完整全局近端图按 \(g<4,=4,>4\) 分别为 \(\{0\},\{0,t(x)\},\{t(x)\}\)；在 tie 各支选概率 \(1/2\) 的核 \(K\) 有唯一平稳律 \(\delta_0\)。沿 \(v=(1,1),a_0>1\) 的真实轨道 \(a_k=1+(a_0-1)4^{-k}\) 有有限总长度却趋向非平稳 \(\delta_v\)。对 **每个** \(W_2\) 邻域 \(B_r(\delta_0)\)，存在固定 \(\epsilon>0\) 与 \(\mu_k=(1-\epsilon)\delta_0+\epsilon\delta_{a_kv}\) 全部在邻域，使 \(W_2(\mu_k,\mu_kK)\to0\) 而 \(W_2(\mu_k,\delta_0)\to\sqrt{2\epsilon}>0\)；故该完整邻域上不存在任何零点消失的 law-step gauge EB。
- **Definitions / Dependencies / Evidence**：[PS-SEAM/NO-EB](research/topics/random_markov/proximal_selection_seam.md#ps-example) 的全图比较、C62 吸收律和射线上显式最优运输；历史 V10 的有理有限恒等式本轮复跑只作观察。`derived-checked`；来源 9/14 非乘积近端稿 §5，外部优先性未核。
- **Counterevidence / Objections / Scope**：零残差仍恰为不变律；问题是**一致消失模**和核的接缝连续性。闭多值图不保证所选核 Feller；这不是 C22/C23 的不一致随机二次近端，亦不是同步 OT \(\Psi\)。

## C64-v1 / SL-LIFT · M1 显式映射的新完整 Sign 图实现

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：\(c=2/3\)、\(A(h)=c\operatorname{Sign}(h)+2h^3/3\)，\(\operatorname{Sign}(0)=[-1,1]\)。新关系 \(F_{\rm lift}(u,v)=\varnothing\) 当 \(v\ne0\)；当 \(v=0\)，其**全部**值是 \(\{(h,q):u+h-3q\in A(h)\}\)。对每个 \(z=(p,q)\in\mathbb R^2\)，完整单位步长 resolvent \(J_{F_{\rm lift}}(z)=\{(p-f(p-3q),0)\}=\{Tz\}\)，自然 Minty 域全为 \(\mathbb R^2\)，零集为 \([-c,c]\times\{0\}\)。对 \(0<\delta<1\)，\(r_{F_{\rm lift}}(c+\delta,0)=\delta/3\) 且到零集距离 \(\delta\)，端点线性 EB 常数 3 锐利；左端对称。
- **Definitions / Dependencies / Evidence**：[SL-INCLUSION/GRAPH/ZERO](research/topics/path_dynamics/m1_sign_lift.md#sl-inclusion) 从 Sign 单调包含的三分支唯一反演并对全部残差纤维取 infimum；`derived-checked`。这是**新构造**，可将 C38/C39 对显式 \(T\) 的结论调用到此新关系的完整 resolvent。
- **Counterevidence / Objections / Scope**：历史多步 §5 只给外层 \(T\) 与来源声明，不给原生循环方程全部允许分支；本构造绝不认证历史原生图身份。另一同名 M1/SO-06 是不同算子。新图在指定端点输入窗口的全对 RL 另见 C65；无界全图、历史算法路径对应及外部优先性仍未核。

## C65-v1 / SL-RL · 新 Sign 图端点局部最大全对指数

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：在 C64 **同一个新完整图**上固定 \(\lambda=1,c=2/3\) 和 Minty 输入窗口 \(U=B_\rho((c,0))\)，\(0<\rho<\min\{1/2,c/(2\sqrt{10})\}\)。对所有输入均在 U 的**任意两**图点，有全对 \(\gamma=1/3\) Hölder–RL，常数 \(L_\rho=(2\rho)^{2/3}+2(3/2)^{1/3}10^{1/6}\)；任何包含端点输入的正半径球上、\(\gamma>1/3\) 均失败。
- **Dependencies / Evidence**：[SL-RL](research/topics/path_dynamics/m1_sign_lift.md#sl-rl) 从完整 \(J_F=T\)、\(C(p,q)=(p-2f(p-3q),-q)\)、立方根不等式与端点 \(x_t=(c+t,0)\) 逐项重算；独立逆向检查常数与球的正侧条件。`derived-checked`。
- **Counterevidence / Objections / Scope**：局部全对图块，不称无界域相同指数/常数；只对新构造 C64，不授给历史原生循环方程。端点真残差线性与全对指数 \(1/3\) 不否定 C39 通过同一活动关系得到的一步严格收缩。

## C66-v1 / IS-OP · 身份与平方并图的真残差锐半阶

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：\(F(x)=\{x,x^2\}\) 在 \(\mathbb R\) 上为完整关系，\(S=\{0\}\)；每个 \(0<|x|<1\) 的 \(r_F(x)=x^2\)、\(d(x,S)=|x|\)。固定目标局部半阶 EB 的收缩邻域最优模为 1，任意指数 \(q>1/2\) 失败。最近逆点 \(d(0,F^{-1}(y))=|y|\) (\(|y|<1\)) 是不同量词；全部局部逆像的最优阶仍仅 \(1/2\)。
- **Dependencies / Evidence**：[IS-OP](research/topics/examples/identity_square_branch_union.md#is-operator-eb) 重算完整算子及逆纤维；9/01 ZIP `work/c_gx066_077.md` 的 GX-068 是来源线索。`derived-checked`。
- **Counterevidence / Objections / Scope**：不能把最近逆点线性律当所有原像的线性 calm；同一完整图的两变量半阶 MR 现见 C92，二参数 semimonotonicity 全区域现见 C95，均不改变本固定目标 Claim 的量词。历史 VI 标签与外部先行性未审。

## C67-v1 / IS-STEP · 同一并图的指定步与完整步残差

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：固定 \(\lambda>0\)，完整 \(J_{\lambda F}(p)\) 含身份根 \(p/(1+\lambda)\)，当 \(p\ge-1/(4\lambda)\) 另含平方根的近根与远根（\(p=0\) 远根 \(-1/\lambda\)）。指定身份选择 \(J_1\) 的 fixed-point EB 精确线性模 \((1+\lambda)/\lambda\)；完整最小步残差 \(r_J(p)=\inf_{u\in J(p)}|p-u|=\lambda p^2(1+o(1))\)，故收缩邻域最优半阶模 \(1/\sqrt\lambda\)，所有更高幂次失败。
- **Dependencies / Evidence**：[IS-STEP](research/topics/examples/identity_square_branch_union.md#is-resolvent) 解一元二次方程并比较完整纤维中的三类根，`derived-checked`。
- **Counterevidence / Objections / Scope**：指定分支的线性轨道不能升级成完整多值 J 的任意选择定理；本地锐常数指邻域收缩下确界，不声称固定邻域端点常数取到。

## C68-v1 / IS-RL · 同输入跨支碰撞排除全对模

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：对 C66 的完整图及任何固定 \(\lambda>0\)，任意零邻域存在不同两图点 \((x,x)\)、\((y,y^2)\)，其中 \(0<y<1\)、\(x=(y+\lambda y^2)/(1+\lambda)\)，满足同一 Minty 输入而 Cayley 输出不同。因此包含完整局部两支的图块对任意 \(\gamma>0\) 无有限全对 Hölder–RL 常数，完整 J 也不是局部单值。
- **Dependencies / Evidence**：[IS-RL](research/topics/examples/identity_square_branch_union.md#is-collision) 的同输入零分母计算，`derived-checked`。
- **Counterevidence / Objections / Scope**：不否定任何一条指定单支可能有良好模；与 C67 的残差分离相关但不是由半阶 EB 自动推出。

## C69-v1 / SME-ENVELOPE · 硬支持下非线性证书的锐矩提升

- **Status**：`derived-checked`，证据强度限于该条所列独立推导；适用范围与未闭义务见下。

- **Exact Statement / Objects / Domain / Quantifiers**：\(1\le p<\infty,R>0,\ 0\le t\le R\)，连续非减 \(\varphi:[0,R]\to[0,\infty)\) 且 \(\varphi(0)=0\)；对所有概率空间和所有 \(0\le D\le R\) a.s.、\(\|D\|_p\le t\) 的随机变量取最坏 \(\|\varphi(D)\|_p\)。置 \(g(z)=\varphi(z^{1/p})^p\)，精确 p 次方等于 \(\operatorname{cav}g(t^p)\)，每个 \(t\in[0,R]\) 可由至多两个幅度达到。幂次 \(\varphi(u)=Au^\alpha\) 时得 \(At^\alpha\) (\(\alpha\le1\)) 或 \(AR^{\alpha-1}t\) (\(\alpha\ge1\))；同一个 D 上逐点复合 \(S\le CD^\gamma,D_+\le KS^q\) 的临界 \(\gamma q=1\) 先复合提升为 \(KC^qt\)，分开取两个锐包络给 \(KC^qR^{1-\gamma}t^\gamma\)，比值 \((R/t)^{1-\gamma}\) 只对 \(0<t\le R\) 陈述，且两层 gauge 的输入支持需匹配。
- **Dependencies / Evidence**：[SME-ENVELOPE/POWER](research/topics/random_markov/scalar_moment_envelope.md#sme-envelope) 的紧区间均值集、凹包络、两点极值与同一变量复合；[SME-SUPPORT](research/topics/random_markov/scalar_moment_envelope.md#sme-support) 另证仅小 \(L^p\) 距离无法替代逐点硬支持。`derived-checked`，9/14 质量稀释独立审计 §4 是来源。
- **Counterevidence / Objections / Scope**：上确界对**所有概率律**，不是指定原生耦合的可实现最优值；真实随机 PPA 的合法耦合、目标边缘与更新核须另证。分开聚合的损失不是物理轨道发散。

## C70-v1 / FSC-ENVELOPE-COLLAR · 有限样本包络与整窗内域余量

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：非空闭 \(S=F^{-1}(0)\subset\mathbb R^n\)、\(\lambda,L,c>0\)、\(0<\gamma<1,q>0\)、\(\phi(r)=(r+Lr^\gamma)/2\)。非空有限样本中**每个** \((p_i,y_i)\) 是实际 proximal 对，独立验证 \(\|p_i-y_i\|\le\phi(d(p_i,S))\)、\(d(y_i,S)\le c\|p_i-y_i\|^q\)。定义 \(\rho_i=\phi^{-1}(\|p_i-y_i\|)\)、\(e_i=c\|p_i-y_i\|^q\)、\(g_E(z)=\max_i(\rho_i-\|z-p_i\|)\)、\(u_E(z)=\min_i(\|z-y_i\|+e_i)\)，则**所有** \(z\in\mathbb R^n\) 有 \(g_E(z)\le d(z,S)\le u_E(z)\)。再给非空紧 \(A\subset\operatorname{int}B\)、紧 B，指定 \(T(p)\) 对每个 \(p\in A\) 非空，且以上两估计对**每个** \(y\in T(p)\) 均成立；若 \(\sup_Au_E\le u\)、\(\inf_{B\setminus\operatorname{int}A}g_E\ge m>0\)、\(\phi(u)<d(A,B^c)\)、\(\alpha=c\phi(u)^q<m\)，则对所有 \(p\in A,y\in T(p)\)：\([p,y]\subset B\)、\(y\in\operatorname{int}A\)、\(d(y,A^c)\ge m-\alpha\)。任意 \(\lambda\|h\|_{\infty,A}<m-\alpha\) 的连续扰动沿 \(y+t\lambda h(y)\) 留在内域。
- **Dependencies / Evidence / Status**：[FSC-ENVELOPE/COLLAR](research/canonical/finite_sample_collar.md#fsc-envelope) 给 1-Lipschitz 双包络和 shell 边界的逐式证明；9/25 PDF §8 印刷页 20–21，(8.1)–(8.4)、(8.7) 为来源。`derived-checked` 仅针对度量分析层；有限覆盖误差预算也在正文。输出可为完整 resolvent 的指定子关系。
- **Counterevidence / Objections / Scope**：样本验证不能建立整窗全称条件、非空/usc/acyclic \(T\)。内域余量不提供 \(p=y+\lambda h(y)\) 的 coincidence 或 \(F(\operatorname{int}A)\) 值域球；C05 仍需多面体、拓扑条件和外部定理。该分析链不要求 \(q\gamma>1\)，不能将 C05 的其它前提一并删去。

## C71-v1 / LC-OT · 惰性四循环的锐同步运输误差界

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：固定 \(G=(0,1,3,4)\)、循环 \(T:0\to1\to3\to4\to0\)、\(0<p<1\)，每步概率 \(1-p\) 取 Id、概率 \(p\) 取 T；唯一不变律 \(\pi=(1/4)^4\)。\(C_{ij}=|g_i-g_j|^2\)、\(R_{ij}=p[(g_i-Tg_i)-(g_j-Tg_j)]^2\)。对 **所有** \(\mu\in\Delta_4\)，\(\Psi(\mu)^2=\min_{\eta\in\operatorname{Opt}_C(\mu,\pi)}R\cdot\eta\)，则 \(\Psi^{-1}(0)=\{\pi\}\)、\(W_2(\mu,\pi)\le\sqrt{13/p}\Psi(\mu)\)，系数对这个完整四点律空间最优。
- **Dependencies / Evidence / Status**：[LC-OBJECT/SHARP](research/topics/random_markov/lazy_cycle_ot.md#lc-sharp) 从唯一有序最优耦合、零成本交换、矩阵 \(C-(13/p)R\) 的符号抵消及取等律独立证明。状态 derived-checked，来源为 9/14 有限状态分类稿 §10.2；不继承其余一般结论和优先权声明。
- **Counterevidence / Objections / Scope**：同一输入 \(\mu^+=(1/2,1/4,0,1/4)\) 去掉输入对目标的 **OT 最优性** 后有松弛残差零而真实 \(\Psi^2=p/2\)；见 [LC-RELAX](research/topics/random_markov/lazy_cycle_ot.md#lc-relax)。此例不证明任意有限模型必需点态位移签名分离，也不给变动 \(p\) 的统一常数；随机核相同但残差表示或耦合集改变是另一命题。

## C72-v1 / DS-EB · 对角线竖支图的残差量词分离

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：完整闭关系 \(F(0)=A=\{0\}\cup\{1/n:n\ge1\}\)、\(F(x)=\{x\}\) (\(x\ne0\))，\(S=F^{-1}(0)=\{0\}\)。对所有 \(x\in\mathbb R\)，真 \(r_F(x)=|x|=d(x,S)\)，线性 EB 精确模 1。对所有右端 \(y\) 的完整逆像均有 \(|x|\le|y|\)；但 \(h(y)=d(0,F^{-1}(y))\) 不满足任何零邻域上 \(h(y)\le K\psi(d(y,F(0)))\)，其中 \(K<\infty\)、\(\psi(t)\to0\)；取 \(y\to1/n\) 而不在 \(A\) 给反例。
- **Dependencies / Evidence / Status**：[DS-EB](research/topics/examples/diagonal_spike_relation.md#ds-eb) 逐纤维公式与目标序列独立证明；9/01 ZIP GX-075 仅为观察来源。derived-checked。
- **Objections / Scope**：固定零目标、全部逆像的 \(|y|\) 界和右端到 \(F(0)\) 的两变量 MR 是不同残差；后者失败专指以零为参考的目标邻域。外部先行性未核。

## C73-v1 / DS-PPA · 完整近端每条合法路径的锐收敛

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：在 C72 同一完整 \(F\) 上，固定任意 \(\lambda>0\)、\(\tau=(1+\lambda)^{-1}\)。对每个 \(p\in\mathbb R\)，完整 \(J_{\lambda F}(p)=\{\tau p\}\cup(\{0\}\text{ if }p\in\lambda A)\)、\(\operatorname{Fix}J=\{0\}\)、真最小步 \(r_J(p)=(1-\tau)|p|\)。对每个初值和 **每条** 无限合法选择路径 \(p_{k+1}\in J(p_k)\)，\(|p_k|\le\tau^k|p_0|\)、\(\sum_k|p_{k+1}-p_k|=|p_0|\)、\(p_k\to0\)。最坏统一因子 \(\tau\) 及全域步 EB 模 \((1+\lambda)/\lambda\) 均锐。
- **Dependencies / Evidence / Status**：[DS-PPA](research/topics/examples/diagonal_spike_relation.md#ds-ppa) 解完整方程并列出两种选择，保号望远镜求和；derived-checked。
- **Objections / Scope**：每条实际路径的结论不能用来反推完整图全对 RL；零重置只在离散输入，始终取对角分支实现锐因子。

## C74-v1 / DS-RL · 锚定最优与全对全模失败并存

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：C72 同一完整图，任意固定 \(\lambda>0\)，每图点相对 \((0,0)\) 有 \(|u-\lambda v|\le|u+\lambda v|\)，最优零锚常数为 1。对任意原点完整图邻域，存在趋零的两图点 \((0,c_n)\)、\((\lambda c_n/(1+\lambda),\lambda c_n/(1+\lambda))\)，其 Minty 输入同为 \(\lambda c_n\) 而 Cayley 输出不同；故每个 \(\omega(0)=0\) 的完整全对模均失败，尤其任何 Hölder–RL。
- **Dependencies / Evidence / Status**：[DS-RL](research/topics/examples/diagonal_spike_relation.md#ds-rl) 的碰撞和端点竖支取等，derived-checked。
- **Objections / Scope**：闭图、全输入 coverage、C72/C73 两种真线性 EB 和全选择线性收敛的合取仍不修复同输入非单值；这不攻击全对 RL 的充分收敛定理。

## C75-v1 / DS-QUADRATIC · 同图的精确二参数区域

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：仍在 C72 的全部完整图点对上，以 \(a=\Delta u,b=\Delta v\) 定义 \(ab\ge\mu a^2+\rho b^2\)。全域有效参数区与原点任意完整图邻域的局部有效区均精确为 \(\mu<0,\rho<0,\mu\rho\ge1/4\)，包含边界；单参数 hypo/cohypo 下模均为 \(-\infty\)。
- **Dependencies / Evidence / Status**：[DS-QUADRATIC](research/topics/examples/diagonal_spike_relation.md#ds-quadratic) 用跨支差实现任意斜率并核二次式最大值；derived-checked。
- **Objections / Scope**：该区亦是一般实差的负负正定门，本例的意义在于局部所有斜率可由趋零图点实现；不推出其它例卡的 semimonotonicity 区。

## C76-v1 / HP-FIXED · 分段抛物映射的半阶固定目标与线性最近逆点

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：完整 \(\Theta:\mathbb R^2\to\mathbb R\)，\(\Theta(a,b)=a+b^2\) 当 \(a\ge0\)，否则 \(a-b^2\)，欧氏范数，参考 \(((0,0),0)\)。对所有 \((a,b)\)，\(|\Theta(a,b)|=|a|+b^2\)，零集仅原点；局部固定目标 \(d((a,b),S)\le|\Theta(a,b)|^{1/2}\) 的最高幂指数为 \(1/2\)、该指数锐模 1。对所有 \(0<|y|<1/2\)，完整逆纤维的**最近**点距 \(d(0,\Theta^{-1}(y))=|y|\)，线性 HREG/UHREG 锐模 1；整纤维的 centered inverse calmness 只有半阶最大指数。
- **Dependencies / Evidence / Status**：[HP-FIXED](research/topics/examples/hemiregular_piecewise_parabola.md#hp-fixed) 列出正负完整纤维和取等序列，`derived-checked`；Uderzo Example 2.3 只提供对象及定性 HREG/非 MR，一般锐模是本库重算。
- **Counterevidence / Scope**：最近逆点不代表所有逆点；\(\Theta\) 不在同一 Hilbert 空间自映射，PPA/Cayley/RL 不适用，图在参考点不局部闭。

## C77-v1 / HP-MR · 共同窗口两变量锐半阶 MR

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：对 C76 同一完整 \(\Theta\) 和全部 \(|a|,|b|,|y|\le1/4\)，\(d((a,b),\Theta^{-1}(y))\le|\Theta(a,b)-y|^{1/2}\)。最大两变量幂指数 \(1/2\)，局部锐模 1。对任何小正 \(y\)，完整逆纤维在零附近非单点，故不存在任何强逆局部单值化。
- **Dependencies / Evidence / Status**：[HP-MR](research/topics/examples/hemiregular_piecewise_parabola.md#hp-mr) 分同号、异号及负目标开放端点的全部情形证明；`derived-checked`，不调用局部闭图外部定理。
- **Counterevidence / Scope**：原点连续不保证任何邻域内图局部闭；零目标线性 MR 已由 \((0,t)\) 反证。不同维数对象不得赋予全对 RL 身份。

## C78-v1 / AV-OP · 绝对值次梯度的残差跳跃与逆像钉住

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：完整 \(F=\partial|\cdot|:\mathbb R\rightrightarrows\mathbb R\)，\(S=\{0\}\)。对每个非零 \(x\)，真残差 \(r_F(x)=1\)，而 \(r_F(0)=0\)；固定目标局部线性 EB 的可行系数下确界为 0。对每个 \(|y|<1\)，完整 \(F^{-1}(y)=\{0\}\)，故局部逆 Aubin、强度量正则及两变量 MR 的系数下确界亦为 0。
- **Dependencies / Evidence / Status**：[AV-OP](research/topics/examples/absolute_value_subgradient.md#av-operator) 全纤维及邻域量词直接计算，`derived-checked`；来源 GX-077 仅观察别名。
- **Counterevidence / Scope**：下确界 0 不表示在含非零输入的某固定邻域内可取系数 0；残差小于 1 的窗口是只含零点的真空范围，不与全邻域误差界混同。

## C79-v1 / AV-PROX · 同图近端步残差锐模 1

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：对 C78 同一完整关系，固定每个 \(\lambda>0\)，全输入 \(J_{\lambda F}(p)=\operatorname{sgn}(p)(|p|-\lambda)_+\)。在全部 \(|p|<\lambda\)，\(\operatorname{Fix}J=\{0\}\)，且 \(d(p,\operatorname{Fix}J)=|p-J(p)|=|p|\)，局部步残差线性 EB 锐系数 1、一步进入零点。全图反射 \(2J-I\) 的 Lipschitz/全对线性 RL 锐常数 1；无界全图的任何 \(0<\gamma<1\) 有限 Hölder 常数失败。
- **Dependencies / Evidence / Status**：[AV-PROX](research/topics/examples/absolute_value_subgradient.md#av-prox) 完整解近端包含式及分段反射证明，`derived-checked`。
- **Counterevidence / Scope**：原算子残差局部系数下确界 0 不转移到近端步残差；全域步 EB 不成立，局部 \(\gamma<1\) 可继承界不表示全图次线性 RL。
- **S04.06 评价点与缩放补证**：[残差验收](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-residual-zero-acceptance)仅用同一完整 AV1–AV3 计算变参数 \(\lambda_k=2^{-k-1}\) 的有限长趋零轨道及固定 \(\lambda=1,\alpha=1/2\) 的松弛轨道；前者原输出残差恒为 1，后者影子残差为零而更新点残差恒为 1。它们分别说明参数缩放与评价点的边界，不改变本卡每个固定参数的完整近端公式。

## C80-v1 / FS-REGULARITY · 有限状态同步残差平方的连续分片仿射性

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：固定有限互异状态 \(G=\{g_1,\ldots,g_N\}\subset\mathbb R^d\)、有限随机自映射与权重、同噪声成本 \(R\)、平方欧氏运输成本 \(C\)、**全部**不变律 \(\mathcal I\)，以及 C15 (FS2) 的原始嵌套最优耦合残差 \(\Phi=\Psi^2\)。对**全部** \(\mu,\mu'\in\Delta_N\)，存在依赖固定系统的 \(L<\infty\)，使 \(|\Phi(\mu)-\Phi(\mu')|\le L\|\mu-\mu'\|_1\)；\(\Phi\) 是有限连续分片仿射函数，且 \(|\Psi(\mu)-\Psi(\mu')|\le\sqrt L\|\mu-\mu'\|_1^{1/2}\)。不以 C15 的 exact-zero 判据为前提。
- **Dependencies / Evidence / Status / Related Files**：[FS-REGULARITY](research/topics/random_markov/finite_state_certificate.md#fs-regularity) 的最大耦合成本估计、固定系数最优计划多面体 Hoffman 界、有限 LP 分支细分；[LIT-HOFFMAN-1952](research/LITERATURE.md#lit-hoffman-1952) 逐条件导入。来源 9/14 有限状态稿 §6，但证明由本库重写；`derived-checked` 限固定有限数据。§5 的 [FS-HOFFMAN](research/topics/random_markov/finite_state_certificate.md#fs-hoffman) 是同一 C15 存在性结论的独立非锐证明，不改变 C15 身份。
- **Counterevidence / Objections / Scope**：\(\Phi\) 未被证明凸；嵌套最小化本身不能保证连续性。\(L\) 不跨核或状态集统一，\(\Psi\) 的半阶是可用上模而未宣称各模型均锐；此正则性单独不蕴含 \(\Phi^{-1}(0)=\mathcal I\) 或 EB/动力收敛。原稿先行性与无限状态推广未核。

## C81-v1 / SIN-PHASE · 正值正弦图的完整步长三相

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：完整 \(F(x)=2+\sin x:\mathbb R\to\mathbb R\)，每个固定 \(\lambda>0\)，Minty \(g_\lambda=x+\lambda F(x)\)，反射 \(c_\lambda=x-\lambda F(x)\)。对 \(0<\lambda<1\)，完整 \(J=g_\lambda^{-1}\) 全域单值且全图线性全对 RL 锐常数 \((1+\lambda)/(1-\lambda)\)。\(\lambda=1\) 全域仍单值；在每个 \(x_0=(2m+1)\pi\) 的缩参数窗，全对最高局部指数 \(1/3\)，该指数常数下确界 \(4\sqrt[3]3\)；**只固定基点** \(x_0\) 的下确界为 \(2\sqrt[3]6\)。任意 \(\lambda>0\) 的无界全图 \(0<\gamma<1\) 失败；\(\lambda=1\) 全图线性亦失败。\(\lambda>1\) 完整图出现同输入不同反射输出，对任何零消失全图模都失败。
- **Dependencies / Evidence / Status / Related Files**：[SIN-PHASE](research/topics/examples/positive_sine_phase.md#sin-phase) 的割线、全体临界端点的积分界 (SN4)、对称取等序列与显式同输入碰撞；`derived-checked`，来源 ZIP GX-064 的同对象观察，CCA-M08 将旧 `C-DISAGREE` 精化为 `C-REFINE`。
- **Counterevidence / Scope**：完整自然输入域有 coverage，但 \(\lambda>1\) 无全图单值；正规局部分支未被碰撞反例否定。锐常数是缩窗系数**下确界**，不是预定窗口取到值；全图次线性失败与局部临界半阶/三分之一阶不得混写。\(S=F^{-1}(0)=\varnothing\)，没有零目标 PPA 定理可由此调用。

## C82-v1 / SIN-TARGET · 非零目标的锐固定目标半阶

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：对 C81 同一完整 \(F\)，参考 \((\bar x,\bar y)=(\pi/2,3)\)，\(x\) 仅在 \(\bar x\) 的局部窗，完整逆纤维 \(F^{-1}(3)\)。固定目标 EB \(d(x,F^{-1}(3))\le K|F(x)-3|^q\) 的最高指数 \(q=1/2\)，该指数缩窗锐系数下确界 \(\sqrt2\)；较低正指数下确界 0，较高指数无有限系数。任何要求目标 \(y\) 在 3 的**双侧邻域**且对全部近输入成立的正指数两变量 MR 失败，因为 \(y>3\) 有空逆像。
- **Dependencies / Evidence / Status / Related Files**：[SIN-TARGET](research/topics/examples/positive_sine_phase.md#sin-target) 的完整逆像及 \(1-\cos h\sim h^2/2\)；`derived-checked`，来源同一 GX-064 的非零目标观察。
- **Counterevidence / Scope**：C81 的临界 \(x_0\) 对应输出 2，而本 Claim 的目标是 3；\(F^{-1}(0)=\varnothing\)。[SIN-BOUNDARY](research/topics/examples/positive_sine_phase.md#sin-boundary) 逐步证明每条完整近端选择路径趋 \(-\infty\)，因此不能把两个局部锐指数当零点收敛证书。外部新颖性未核。

## C83-v1 / BS-PHASE · 有界平方完整图的 Minty 端点相变

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：\(F(x)=\{x^2\}\) 仅在 \([-1,1]\)，其余为空；每个固定 \(\lambda>0\) 对**整个**完整图所有点对求 RL 锐模。\(0<\lambda<1/2\) 时自然输入域上完整 \(J\) 单值，全图线性锐常数 \((1+2\lambda)/(1-2\lambda)\)。\(\lambda=1/2\) 仍单值，全图最高 Hölder 指数 \(1/2\)，该指数锐常数 \(2\sqrt2\)，低于半阶的锐常数见 (BS5)，高于半阶失败。\(\lambda>1/2\) 有同输入跨图点碰撞，无零消失全对模。
- **Dependencies / Evidence / Status / Related Files**：[BS-PHASE](research/topics/examples/bounded_square_minty.md#bs-phase) 以完整区间的割线 (BS2)、可实现点对约束 (BS3)–(BS5) 和对称折叠重算；`derived-checked`。来源 ZIP GX-065 的此观察，旧 PASS 标签不是证据。
- **Counterevidence / Scope**：临界全图半阶来自 **\(x=-1\) 端点**，在零点邻域线性 RL 缩窗常数下确界为 1；自然输入域有限，不能声称满实输入或把端点半阶当作零点局部半阶。

## C84-v1 / BS-ZERO · 同图零残差半阶及临界两侧合法路径

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：对 C83 同一 \(F\)，完整算子真残差 \(r_F(x)=x^2\) 在 \([-1,1]\)，\(S=\{0\}\)，故固定零目标局部 EB 最高指数 \(q=1/2\)，锐缩窗系数 1。固定 \(\lambda=1/2\)、完整 \(J\) 和实际自然输入域 \([-1/2,3/2]\)：每个 \(0<p_0<3/2\) 的唯一无限路径 \(p_{k+1}=J(p_k)\) 满足 \(kp_k\to2\)；每个 \(-1/2\le p_0<0\) 仅有有限条合法步，最终离开自然输入域。
- **Dependencies / Evidence / Status / Related Files**：[BS-ZERO](research/topics/examples/bounded_square_minty.md#bs-zero) 的完整残差恒等式、逆图迭代和有界单调反证；`derived-checked`。零目标观察取材于 GX-065，正/负路径是本仓库新增推导。
- **Counterevidence / Scope**：双侧目标 MR 因负目标空逆像失败。全图半阶 RL 和零点真 EB 可在零点小窗合取；但全图半阶的**锐性见证**在左端点，零点局部 RL 可线性，且半阶相乘只得 \(q\gamma=1/4\)，不满足收缩兼容门。负侧轨道又失去不变域，故不能从两个半阶数字声称统一局部收敛。

## C85-v1 / SR-GEOMETRY · 受限负平方根图的锐成对常数

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：完整受限关系 \(F_U(x)=\{-\sqrt x\}\) 当 \(0\le x\le1/16\)、其余为空，单位步长；对图中任意**两**点，图差 \(a=\Delta x,b=\Delta v,d=a+b,r=a-b\)。最小有效非负 LT \(ab\ge-\tau d^2\) 常数 \(\tau=2\)，全对线性 \(|r|\le L|d|\) 锐 \(L=3\)，cohypomonotone \(ab\ge-\rho b^2\) 锐 \(\rho=1/2\)。任意原点右图窗无有限 \(ab\ge-\rho a^2\) 的 hypomonotone 常数。
- **Dependencies / Evidence / Status**：[SR-GEOMETRY](research/topics/examples/restricted_root_graph.md#sr-geometry) 以参数 \(s,t\in[0,1/4]\) 的全部图点割线和逼近端点重算；`derived-checked`。来源 GX-032 仅作为线索，成员定位见逐源表。
- **Counterevidence / Scope**：只用于受限图和单位步长；不授给母图 \(F_\infty(x)=-\sqrt x\) (\(x\ge0\)) 的完整 resolvent。历史命名及外部优先性未核。

## C86-v1 / SR-ESCAPE · 受限真二次 EB 不给第二步

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：对 C85 同一完整受限 \(F_U\)，自然输入域 \(D_U=[-3/16,0]\)，每个非零 \(p\in D_U\) 唯一输出 \(J_{F_U}(p)=t(p)^2>0\notin D_U\)。全部图输出的真残差 \(r_{F_U}(x)=\sqrt x\)，\(S_U=\{0\}\)，故固定零目标 \(d(x,S_U)=r_{F_U}(x)^2\) 的最高局部幂 2、系数 1；\(p\uparrow0\) 的锐一步比值 \(J(p)/|p|^2\to1\)，但无任何非零两步合法路径。
- **Dependencies / Evidence / Status**：[SR-ESCAPE](research/topics/examples/restricted_root_graph.md#sr-escape) 的完整逆图根、自然域和全输出残差直接证明；`derived-checked`。
- **Counterevidence / Scope**：一步模与真 EB 是有效结果；没有输入不变域，不能称“二次收敛”。若改回完整母图，输入域、纤维及命题身份均变。

## C87-v1 / SR-PARENT · 半直线母图的完整远支

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：定义**另一个**完整关系 \(F_\infty(x)=\{-\sqrt x\}\) 当 \(x\ge0\)、其余为空；固定 \(\lambda=1\)，完整自然域 \([-1/4,\infty)\)，\(-1/4\le p\le0\) 的全部输出为 \(t_\pm(p)^2\)，\(p>0\) 仅为 \(t_+(p)^2\)，\(p<-1/4\) 为空。\(J_{F_\infty}(0)=\{0,1\}\) 阻断所有零消失全对 RL；任何非零合法初始输入的每条完整近端路径在第一步后为唯一正路径并趋 \(+\infty\)，零初值可恒零或稍后逃逸。
- **Dependencies / Evidence / Status**：[SR-PARENT](research/topics/examples/restricted_root_graph.md#sr-parent) 完整二次根及逐步差分证明；`derived-checked`。母图身份来自原 GX-032 的第一句，全部路径是本库新增推导。
- **Counterevidence / Scope**：受限图 \(\Gamma\) 的公式只对其短支与短域成立；不得把受限 \(L=3\)、二次一步或零目标路径结论移植给母图。旧稿的 LT 外部调用及先行性另审。

## C88-v1 / LCR-SHARP · 同一四状态核的表示相关同步 OT 模

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：固定 \(G=(0,1,3,4)\)、循环 \(T\)、每个 \(0<p<1\)、同一个 \(P_p=(1-p)I+pT_\#\)、唯一不变律 \(\pi\) 与平方距离成本 \(C\)。另定义一次噪声中的四个逐状态独立 Bernoulli\((p)\) 开关；对**每个** \(\mu\in\Delta_4\)，仅在 \(\operatorname{Opt}_C(\mu,\pi)\) 上对其同噪声位移成本取最小 \(\Psi_{\rm ind}^2\)。于是 \(\Psi_{\rm ind}^{-1}(0)=\{\pi\}\)，且 \(W_2^2(\mu,\pi)\le[13/(p(7-6p))]\Psi_{\rm ind}(\mu)^2\)，系数全律空间锐。共同开关表示的对应锐平方系数为 C71 的 \(13/p\)。
- **Dependencies / Evidence / Status / Related Files**：[LCR-OBJECT/SHARP](research/topics/random_markov/lazy_cycle_representations.md#lcr-sharp) 的全部成本、两项无交叉抵消界及取等计划独立证明；C71 提供同对象 \(C\le13A\) 的已核引理。`derived-checked`；这是本库新增表示和命题，不是历史 C71 的来源报告。
- **Counterevidence / Scope**：核和平稳律相同不代表同步成本相同；i=j 时两分支必须使用同一个噪声，不能套独立输入公式。结论限此四点几何、固定 \(p\) 与 OT 最优计划；不推出随机轨道的收敛率或跨表示统一残差。

## C89-v1 / NT-QUADRATIC-SHARP-STEP · 非 tied 二参数图的精确 Cayley 球

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：实非零 Hilbert 空间、固定 \(\lambda>0,\mu,\rho\in\mathbb R\)、非空完整关系图或指定图块 \(\Gamma\)。对**任意两**图点以 \(a=\Delta x,b=\Delta v\) 要求 \(\langle a,b\rangle\ge\mu\|a\|^2+\rho\|b\|^2\)。令 \(m=\lambda\mu,s=\rho/\lambda,A=1+m+s,B=m-s,\Delta=1-4\mu\rho\)。另记 \(d=a+\lambda b,r=a-\lambda b\)。无参数门时它等价于 \(A\|r\|^2+2B\langle d,r\rangle\le(1-m-s)\|d\|^2\)；若 \(A>0,\Delta\ge0\)，则等价于 \(\|r+(B/A)d\|\le(\sqrt\Delta/A)\|d\|\)，自然域上的 Cayley 单值，普适锐反射和近端 Lipschitz 上界分别为 \((|B|+\sqrt\Delta)/A\) 与 \((|1+2s|+\sqrt\Delta)/(2A)\)。\(\Delta>0\) 时此类统一保证单射的锐步长门是 NT9 的开区间；端点 \(A\le0\) 存在完整碰撞图。
- **Dependencies / Evidence / Status / Related Files**：[NT-QUADRATIC/SHARP/STEP](research/canonical/non_tied_cayley.md#nt-quadratic) 的配方、完整 Minty 域线性取等图和端点反例逐项证明。来源是 9/01 ZIP `work/a_monotonicity.md` §2.1 精确单元，哈希和另一字节相同 checkpoint 见正文；`derived-checked` 限数学推导，文献新颖性未核。
- **Counterevidence / Scope**：反射一个未平移的 Lipschitz 常数不能恢复非 tied 交叉项；只在图块得图块近端单值，不产生完整 \(J_{\lambda F}\) 的 coverage、排他或真残差 EB。\(\Delta<0\)、\(A\le0\) 不套平方根上界。

## C90-v1 / NT-TRANSFORM · 二参数图到单调图的双射

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：对 C89 的同一全对图及任意 \(\Delta=1-4\mu\rho>0\)，不另要求步长门，令 \(t=\sqrt\Delta,\nu=2\mu/(1+t),\xi=\rho/t,w=v-\nu x,z=x-\xi w\)。全部图点的线性双射 \((x,v)\mapsto(w,z)\) 将 C89 二参数图条件等价地送到单调图条件，并在整个 \(H\times H\) 保图包含；全局同 \((\mu,\rho)\) 图极大当且仅当变换图极大单调。
- **Dependencies / Evidence / Status / Related Files**：[NT-TRANSFORM](research/canonical/non_tied_cayley.md#nt-transform) 的逆公式和 \(\langle\Delta w,\Delta z\rangle=t^{-1}(\langle a,b\rangle-\mu\|a\|^2-\rho\|b\|^2)\) 直接证明；同一 9/01 ZIP §2.1 为来源，`derived-checked`。
- **Counterevidence / Scope**：\(\Delta=0\) 时该变换因 \(1/t\) 无定义；不得用 C91 的零判别式扩张范围替代。这里的极大性是全图、同参数的包含极大，不是局部极大或未经变换的普通极大单调。

## C91-v1 / NT-MAXIMAL · 非 tied 图极大性与满 Minty 输入域

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：固定 C89 的实 Hilbert 空间和 \(\lambda,\mu,\rho\)，假设 \(A>0,\Delta\ge0\)；对每个非空、完整或图块视作**独立完整图对象**的全对二参数图 \(\Gamma\)，全局同参数图极大当且仅当其 Minty 自然域 \(D=H\)。每个这样的图可在保持相同参数下扩张到满域；\(\Delta=0\) 亦在范围内。
- **Dependencies / Evidence / Status / Related Files**：[NT-MAXIMAL](research/canonical/non_tied_cayley.md#nt-maximal) 将 C89 的平移 Cayley \(\sqrt\Delta/A\)-Lipschitz 映射用已核 [HE-EXTENSION](research/canonical/holder_extension.md#he-extension) 的 \(\gamma=1\) Hilbert 同常数扩张后反剪切；反向用同输入唯一性。`derived-checked`；同一 9/01 ZIP §2.1 满域句是来源种子。
- **Counterevidence / Scope**：不从局部窗口图极大推出全空间 coverage；对完整母关系的指定子图作极大扩张是新对象，不能把原关系域外纤维一并认证。满域也不产生零点、真残差 EB 或近端动力收敛。

## C92-v1 / IS-MR · 身份与平方完整并图的两变量半阶 MR

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：完整 \(F(x)=\{x,x^2\}:\mathbb R\rightrightarrows\mathbb R\)。对每个 \(0<\delta\le1/3\)、所有 \(|x|,|y|<\delta\)，\(d(x,F^{-1}(y))\le d(y,F(x))^{1/2}\)，共同窗口系数 1 取等、最大局部指数 \(1/2\)；对**系数恰为 1 的对称开窗口**最大半径为 \(1/3\)。对 \(|u|,|v|<\delta\)、全部 \(z\in F^{-1}(u)\cap(-\delta,\delta)\) 又有 \(d(z,F^{-1}(v))\le|u-v|^{1/2}\)，系数锐 1；完整逆像不存在原点单值局部化。
- **Dependencies / Evidence / Status / Related Files**：[IS-MR](research/topics/examples/identity_square_branch_union.md#is-mr) 从完整逆纤维逐正负目标和身份/平方残差重算；来源 9/01 ZIP `work/c_consistency_audit.md` §CCA-M14 的半阶观察，本库另证最大对称窗口。`derived-checked` 限此对象和共同窗口；证据不是有限计算。
- **Counterevidence / Objections / Scope**：C66 固定目标真残差、C67 完整近端最小步、(I3) 最近逆点线性律与本两变量 MR 量词不同。半阶逆 Aubin 不给线性 MR，也不等于单值局部化；C68 同图全对 RL 仍因同输入碰撞失败。二参数区域现另由 C95 核定；外部优先性未核。

## C93-v1 / BN-GEOMETRY · 闭球完整法锥的两参数图与全域反射

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：每个 \(m\ge1\)、\(B=\{x\in\mathbb R^m:\|x\|\le1\}\)、完整 \(F=N_B\)，每个 \(\lambda>0\) 满全输入 \(J_{\lambda F}=P_B,R=2P_B-I\)。对**全部图点对**，\(\langle a,b\rangle\ge\mu\|a\|^2+\rho\|b\|^2\) 当且仅当 \(\mu\le0,\rho\le0\)；反射全域线性 RL 锐 \(L=1\)，任何无界全对 \(0<\gamma<1\) 的有限 Hölder 常数失败。
- **Dependencies / Evidence / Status / Related Files**：[BN-GEOMETRY](research/topics/examples/ball_normal_cone.md#bn-geometry) 直接用法锥不等式、完整投影与 firm nonexpansiveness；`derived-checked`。来源 9/01 ZIP `work/c_gx066_077.md` GX-067 仅作对象线索。
- **Counterevidence / Scope**：图上的 \(\mu=\rho=0\) 不表示强单调或正 cocoercive；有界输入窗可继承低指数，不可转述成全域低指数。其它历史 VI 标签和外部先行性未核。

## C94-v1 / BN-REGULARITY · 法锥真空 MSR 与扰动逆像不稳定

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：对 C93 同一完整 \(N_B\)，每个 \(\bar x\in B\) 的参考 \((\bar x,0)\)，\(S=B\)。固定零目标的真残差 EB/MSR 可行系数下确界为 0，因为域内残差和距离同时为零、域外残差为 \(+\infty\)；逆关系 ordinary calm 的局部系数亦为 0。对任意这样的参考点，全部正指数的两变量 Hölder MR 与固定输入 hemiregularity 失败；inverse Aubin 失败；SMSR/isolated calm 因零点不孤立而失败。
- **Dependencies / Evidence / Status / Related Files**：[BN-REGULARITY](research/topics/examples/ball_normal_cone.md#bn-regularity) 分球内、\(m=1\) 边界、\(m\ge2\) 边界逐目标构造；`derived-checked`，只属 GX-067 选定单元。
- **Counterevidence / Objections / Scope**：零系数是域/大零集机制，不能作为非真空正残差增长，也不能推目标扰动稳定。若将零目标改为球心或边界是不同命题；历史其它性质及优先权待审。

## C95-v1 / IS-SEMIMONO · 身份平方完整并图的精确二参数区域

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：对 C66 的同一完整关系 \(F(x)=\{x,x^2\}\)，在全图或原点处同时含两支的任意共同小图点窗，对**所有两图点**要求 \(ab\ge\mu a^2+\rho b^2\)。精确参数集合 \(\Sigma(F)=\{(\mu,\rho):\mu<0,\rho<0,\mu\rho\ge1/4\}\)；全部实数割线斜率在每个共同原点窗可实现，故局部不能扩大区域。每个 \(\lambda>0\) 与有效参数对均有 \(A=1+\lambda\mu+\rho/\lambda\le0\)、\(\Delta=1-4\mu\rho\le0\)，无一满足 C89/C91 的 \(A>0,\Delta\ge0\) 联合门。
- **Dependencies / Evidence / Status / Related Files**：[IS-SEMIMONO](research/topics/examples/identity_square_branch_union.md#is-semimono) 的跨支斜率实现、全实二次多项式极小与 AM–GM；[C89](research/canonical/non_tied_cayley.md#nt-quadratic) 的参数定义。来源 9/01 ZIP `work/c_gx066_077.md` GX-068 的区域观察，现独立重算；`derived-checked`，已做独立敌对复核。
- **Counterevidence / Objections / Scope**：边界 \(\mu\rho=1/4\) 包含在内；\(A=0\) 仅在该边界的配平步长。此签名区域不提供非负 hypomonotone/cohypomonotone 单项模，也不能压倒 C68 的同输入跨支碰撞。C92 的两变量半阶 MR 与全对 RL 失败共存；VI 标签与外部先行性另核。

## C96-v1 / BNI-MINTY · 有界负恒等图的全对步长相变

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：完整实关系 \(F(x)=\{-x\}\) 对 \(|x|\le1\)，其余为空。每个固定 \(\lambda>0\)，任意两图点、同一 \(\lambda\)：若 \(\lambda\ne1\)，自然输入域 \(D_\lambda=(1-\lambda)[-1,1]\)，完整 \(J(p)=p/(1-\lambda)\)，完整反射 \(C(p)=(1+\lambda)p/(1-\lambda)\)。全图线性 RL 锐常数 \((1+\lambda)/|1-\lambda|\)，每个 \(0<\gamma<1\) 的锐常数 \(2^{1-\gamma}(1+\lambda)|1-\lambda|^{-\gamma}\)。\(\lambda=1\) 时 \(D_1=\{0\},J_F(0)=[-1,1]\)，同输入不同输出排除任意零消失全对模。完整真残差在 \(|x|\le1\) 为 \(r_F(x)=|x|=d(x,\{0\})\)，域外为 \(+\infty\)；此处只作固定零目标 EB。
- **Dependencies / Evidence / Status / Related Files**：[BNI-MINTY](research/topics/examples/bounded_negative_identity.md#bni-minty) 由全部完整图点剪切重算，来源 9/01 ZIP `work/c_gx066_077.md` GX-066；`derived-checked`，无外部定理调用。
- **Counterevidence / Scope**：低于一阶的常数使用图直径 2；换成无界母图即是新对象。\(\lambda=1\) 的残差 EB 不产生输入覆盖；不能拼接不同步长的纤维。

## C97-v1 / BNI-PATH · 同图全部合法近端路径的步长分类

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：C96 的同一完整关系，每个固定 \(\lambda>0\)、每个 \(p_0\in D_\lambda\)、每条每步输入留在 \(D_\lambda\) 的近端路径。\(0<\lambda<2,\lambda\ne1\) 的每个非零初值有限步越域；\(\lambda=1\) 唯一无限合法路径恒零；\(\lambda=2\) 的非零初值二周期；\(\lambda>2\) 所有初值的唯一无限路径以锐因子 \((\lambda-1)^{-1}\) 有限长趋零。同一 \(\lambda>2\) 的反射线性模却是 \((\lambda+1)/(\lambda-1)>1\)。
- **Dependencies / Evidence / Status / Related Files**：[BNI-PATH](research/topics/examples/bounded_negative_identity.md#bni-path) 的闭式迭代、自然域检查和边界分类；依赖 C96 的完整 \(J\) 纤维，`derived-checked`。来源 GX-066 的图公式为线索，步长全路径分类由本库推导。
- **Counterevidence / Scope**：有限步越域不等于发散的无限合法轨道；\(\lambda>2\) 的动力稳定不能倒推反射收缩，也不反驳含 \(L<1\) 等额外前提的定理。

## C98-v1 / SB-INVERSE · 斜旋转法锥的完整逆像与全域锐半阶

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：\(K=\begin{psmallmatrix}0&1\\-1&0\end{psmallmatrix}\)，\(B\subset\mathbb R^2\) 为闭单位盘，完整 \(F=K+N_B\)。对全部目标 \(y\in\mathbb R^2\)，\(F^{-1}(y)=\{G(y)\}\)，其完整显式公式为 (SB1)。任意图点对满足 \(\|x-z\|^2\le2\|u-v\|\)；因此对**全部** \(u,v\in\mathbb R^2\) 与 \(0<q\le1/2\)，\(\|G(u)-G(v)\|\le2^{1-q}\|u-v\|^q\)。对全部 \(x\in B,y\in\mathbb R^2\)，\(\|x-G(y)\|\le2^{1-q}d(y,F(x))^q\)。两式的全域系数锐，每个 \(q>1/2\) 在边界附近失败。
- **Dependencies / Evidence / Status / Related Files**：[SB-INVERSE](research/topics/examples/skew_ball_inverse.md#sb-inverse) 的全纤维求逆、三类图点配对及边界取等；来源 9/01 ZIP `work/c_gx053_065.md` GX-058 的对象和边界观察，锐全域结论为本库新增推导；`derived-checked`，无外部定理调用。
- **Counterevidence / Scope**：两变量 MR 限 \(x\in B\)，避免盘外无值残差与零系数语义；这是原算子的逆映射与 MR，不是 Cayley 反射 RL。其它旧属性和外部先行性未核。

## C99-v1 / SB-BOUNDARY · 非零边界目标的局部锐半阶

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：对 C98 同一完整图，每个单位 \(\bar x\) 取 \(\bar y=K\bar x\ne0\)。固定目标 \(F^{-1}(\bar y)=\{\bar x\}\) 且对**全部** \(x\in B\) 有 \(\|x-\bar x\|^2\le2d(\bar y,F(x))\)。在 \((\bar x,\bar y)\) 共同邻域，固定目标 MSR、两变量 MR、逆映射 Hölder 的半阶系数下确界均为 \(\sqrt2\)；\(q<1/2\) 的局部系数下确界为 0，\(q>1/2\) 失败。全局 \(q\le1/2\) 的取等发生在对径点，与局部锐见证分开。
- **Dependencies / Evidence / Status / Related Files**：[SB-BOUNDARY](research/topics/examples/skew_ball_inverse.md#sb-boundary) 的同一完整法向射线 \(z_\theta,v_\theta\) 同时取最近残差与逆像距离；依赖 C98 的上界，`derived-checked`。
- **Counterevidence / Scope**：\((0,0)\) 的局部图为可逆旋转，普通线性 MR/MSR 系数 1；边界非零目标的半阶不能移植为零目标正则性。低幂零局部下确界不能写成非平凡邻域中系数 0 的可达界。

## C100-v1 / BNS-MINTY · 有界负平方完整图的全对步长相变

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：实完整关系 \(F(x)=\{-x^2\}\) 当 \(0\le x\le1/2\)、其余为空；固定每个 \(\lambda>0\)，对**全部**两图点且同一步长：\(0<\lambda<1\) 的完整 Minty 自然域为 \([0,1/2-\lambda/4]\)，单值且全图线性 RL 锐常数 \((1+\lambda)/(1-\lambda)\)；\(\lambda=1\) 的自然域 \([0,1/4]\)，单值但全图临界指数 \(1/2\) 锐常数 2，低指数锐值为 (NS5)；\(\lambda>1\) 有完整图同输入跨点碰撞，排除任意零消失全对反射模。
- **Definitions / Dependencies / Evidence / Status / Related Files**：[BNS-OBJECT/MINTY](research/topics/examples/bounded_negative_square.md#bns-minty) 从所有区间点对、可实现差值和端点序列重算；来源是 9/01 ZIP `work/c_gx053_065.md` 的 GX-053 选定观察；`derived-checked`，不调用外部定理。
- **Counterevidence / Scope**：全图半阶锐性发生在 \(1/2\) 端点，不是零点局部指数；临界 \(J\) 只在自然域定义；局部缩图的 RL 与完整母图的全对条件是不同命题。[1980/1981作者版本的限定Spingarn命名](research/canonical/spingarn_author_definitions.md#sp-gx-match)已核；正式刊本对应、其余VI分类和外部先行性仍未核。

## C101-v1 / BNS-ZERO-PATH · 真零残差与临界合法路径越域

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：C100 的同一完整图，\(S=\{0\}\)；对每个域内 \(x\)，\(d(x,S)=r_F(x)^{1/2}\)，固定零目标的最大局部幂次 \(q=1/2\)，系数 1 锐。固定 \(\lambda=1\)，对**每个** \(p_0\in[0,1/4]\) 和每一步在自然域的完整近端路径：零路径恒零；每个正初值的唯一合法路径只能有限步延续，随后输出越出自然输入域。
- **Definitions / Dependencies / Evidence / Status / Related Files**：[BNS-ZERO](research/topics/examples/bounded_negative_square.md#bns-zero) 的完整残差恒等式、严格递增与极限反证；路径依赖 C100 的完整 \(J\) 纤维；`derived-checked`。来源 GX-053 仅提供图和 EB 线索，逐路径结论为本库推导。
- **Counterevidence / Scope**：正目标逆像为空，固定目标 EB 不提供两变量 MR；全图半阶乘真 EB 半阶既不产生收缩门，也不提供负输入 coverage 或正侧留域；有限合法路径越域不是发散的无限合法轨道。

## C102-v1 / SCD-INVERSE · 斜等距加紧正对角的锐逆像与非 rectangularity

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：实 \(H=\ell^2\)，完整全域单值线性 \(F=D+B\)，\(D(x_n)=(x_n/n)\)、\(B\) 为两两坐标的正交斜旋转。\(F\) 有界双射，\(\|F^{-1}\|=1,\|F\|=3/2,S=\{0\}\)；对全部 \(x,y\in H\)，\(d(x,F^{-1}(y))\le\|Fx-y\|\) 的系数全局及逐参考点局部锐。\(F\) 严格且极大单调、paramonotone，但强单调与正 cocoercivity 模均为零，并非 rectangular（存在 \(x\in\operatorname{dom}F,v\in\operatorname{ran}F\) 使 \(\inf_z\langle x-z,v-Fz\rangle=-\infty\)）。
- **Definitions / Dependencies / Evidence / Status / Related Files**：[SCD-INVERSE](research/topics/examples/skew_compact_diagonal.md#scd-inverse) 的全部块奇异值、完整逆图、双侧单调极大性证明和谐和级数反例；`derived-checked`。9/01 ZIP `work/c_gx053_065.md` GX-059 为对象来源；非 rectangularity 已用直接见证重证，无须旧稿 BWY 等价引文。
- **Counterevidence / Scope**：有限维截断的正 cocoercivity 不可对维数取统一下界；这是逆映射 MR，而非全对反射的严格收缩。外部先行性和同稿其它 GX 未审。

## C103-v1 / SCD-PROX · 完整近端严格收缩与锐非严格反射

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：C102 同一完整图，对每个固定 \(\lambda>0\)，\(J_{\lambda F}\) 全空间单值且 \(\|J_{\lambda F}^m\|=(1+\lambda^2)^{-m/2}\) 对全部整数 \(m\ge0\)；全域合法轨道几何有限长趋零。同参数反射 \(R=2J-I\) 的全图 all-pairs 线性 RL 锐常数为 1，无界全图任何 \(\gamma<1\) 的有限 Hölder 常数失败。
- **Definitions / Dependencies / Evidence / Status / Related Files**：[SCD-PROX](research/topics/examples/skew_compact_diagonal.md#scd-prox) 的完整块逆、能量恒等式和高块锐性序列；依赖 C102 的统一奇异值下界；`derived-checked`，近端的精确收缩与全部幂为本库补出的结论。
- **Counterevidence / Scope**：全图反射模 \(L=1\) 不推出慢轨道；近端收缩不能倒推反射 \(L<1\)。改变原图为紧对角 \(D\) 或有限维块截断后是新对象。

## C104-v1 / VO-GAUGE · Volterra 完整图与无统一消失 gauge

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：实 \(H=L^2(0,1)\) 上全域完整 \(Vx(t)=\int_0^t x(s)\,ds\)，\(S=\{0\}\)、真残差 \(r_V(x)=\|Vx\|\)。其逆纤维恰是满足 \(y\in H^1,y(0)=0\) 时的 \(\{y'\}\)，否则为空；值域稠密非满。\(V\) 极大单调但非严格、非 paramonotone、非 rectangular。对任意 \(\eta>0\)、在 \([0,\eta)\) 上右极限为零的非负 gauge \(\psi\)，任意 \(C,\delta>0\)，存在 \(\|x\|<\delta,\|Vx\|<\eta\) 使 \(\|x\|>C\psi(\|Vx\|)\)；不要求 \(\psi\) 单调。
- **Dependencies / Evidence / Status / Related Files**：[VO-OBJECT/GRAPH](research/topics/examples/volterra_integration.md#vo-graph) 从积分分部、显式直线见证与高频余弦直接推导；来源 9/01 ZIP work/c_gx053_065.md GX-060，`derived-checked` 限本对象。无 BWY 外部调用。
- **Counterevidence / Scope**：这是固定零目标原算子真残差的统一邻域障碍；点态近端轨道仍可强收敛。稠密值域不等于满值域，伴随 GX-061 的其它观察未核。

## C105-v1 / VO-PROX · 全域近端强收敛而无统一有限步收缩

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：C104 同一完整图，每个固定 \(\lambda>0\)，\(J_\lambda=(I+\lambda V)^{-1}\) 全 \(H\) 单值；对所有图点对，全图 all-pairs 线性 RL 锐 \(L=1\)，取等的零均值条件在图点差上。每个整数 \(k\ge1\) 有 \(\|J_\lambda^k\|_{\rm op}=1\)，每个非零输入逐次严格缩短，且对每个 \(p\in H\)，\(J_\lambda^kp\to0\) 强收敛。对近端**输入**步残差 \(g_\lambda(p)=\|p-J_\lambda p\|\)，任何右极限零 gauge 的统一局部 EB 同样失败。
- **Dependencies / Evidence / Status / Related Files**：[VO-PROX](research/topics/examples/volterra_integration.md#vo-prox) 用完整 Volterra 逆、能量式、高频方向及 \(\operatorname{ran}V\) 稠密证明；`derived-checked`。来源 GX-060 已给完整逆像、值域及显式 resolvent；全部有限幂与强收敛是本库新增推导。
- **Counterevidence / Scope**：严格逐点缩短不等于算子范数小于 1；强收敛不声称每条轨道有限长度。步残差与 C104 的原算子输出真残差是不同对象；无界全图的 \(\gamma<1\) RL 不从 \(L=1\) 继承。

## C106-v1 / NC-BRANCH · 负三次完整图碰撞与受限图块反射

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：实全域完整 \(F(x)=-x^3\)，每个 \(\lambda>0\) 的完整 \(J_{\lambda F}(0)=\{0,\pm\lambda^{-1/2}\}\) 导致所有正指数全图零消失 all-pairs RL 失败。另固定 \(M>0,3\lambda M^2<1\)，只在 \(G_M=\{(x,-x^3):|x|\le M\}\) 上，Minty 输入覆盖 \(D_M=[-M(1-\lambda M^2),M(1-\lambda M^2)]\)，该图块单值且全对线性反射最小常数为 \((1+3\lambda M^2)/(1-3\lambda M^2)\)。
- **Dependencies / Evidence / Status / Related Files**：[NC-OBJECT/BRANCH](research/topics/examples/negative_cubic_branch.md#nc-branch) 的完整三根和两图点割线计算；来源 9/01 ZIP work/c_gx053_065.md GX-054，`derived-checked`。
- **Counterevidence / Scope**：图块的锐常数不授予完整 \(J\)；完整图的远根不因缩小输入球消失。参数 \(\lambda\) 和 \(M\) 固定在同一图块，旧卡其它二参数分类未核。

## C107-v1 / NC-REGULARITY · 负三次残差、逆像与受限路径

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：C106 同一完整图 \(S=\{0\}\)，对全部 \(x\)，\(d(x,S)=r_F(x)^{1/3}\)，固定零目标最大局部幂 \(1/3\) 锐系数 1；完整逆像两目标 \(1/3\)-Hölder 锐全局与原点局部系数 \(2^{2/3}\)。对 C106 的**受限** \(T_M\) 的每个非零合法初值，逐步留在 \(D_M\) 的路径只能有限步延续；零路径恒零。
- **Dependencies / Evidence / Status / Related Files**：[NC-REGULARITY](research/topics/examples/negative_cubic_branch.md#nc-regularity) 的完整真残差、立方差和单调路径反证；`derived-checked`。残差与逆像模也可由已核 EX03 的 \(x^3\) 经符号变换得出；路径和完整图碰撞需另算。
- **Counterevidence / Scope**：受限路径越域不表示完整多值近端每条路径都如此；固定目标系数 1 不等于两目标系数。全图碰撞、局部图块估计与零目标 EB 不能拼成完整 PPA 收敛证书。

## C108-v1 / IP-MINTY · 孤立零图点与极点支的全步长完整纤维

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：实数空间、固定 \(0<\varepsilon<1\)，完整关系 \(F(0)=\{0\},F(x)=\{-1/x\}\) 对 \(0<x\le\varepsilon\)、其余为空；定义域 \([0,\varepsilon]\) 连通、完整图闭但零图点孤立。对每个固定 \(\lambda>0\)，\(D_\lambda=(-\infty,\varepsilon-\lambda/\varepsilon]\cup\{0\}\)；当 \(\lambda\le\varepsilon^2\) 时 \(J_{\lambda F}(0)=\{0,\sqrt\lambda\}\)，故任何零消失全对 RL 失败；当 \(\lambda>\varepsilon^2\) 时完整 J 单值、全图锐线性 RL 为 \((\lambda+\varepsilon^2)/(\lambda-\varepsilon^2)\)，锐近端 Lipschitz 模为 \(\varepsilon^2/(\lambda-\varepsilon^2)\)，全图次线性幂 RL 仍失败。
- **Dependencies / Evidence / Status / Related Files**：[IP-MINTY](research/topics/examples/isolated_pole_relation.md#ip-minty) 从全部图点与完整纤维重算，`derived-checked`；来源 9/01 ZIP `work/c_gx053_065.md` GX-055 及同包 `work/b_monotonicity_gaps.md` MGB-05，仅对象和旧断言作线索。
- **Counterevidence / Scope**：\(\lambda<\varepsilon^2\) 有零输入球却同输入碰撞；\(\lambda>\varepsilon^2\) 全对线性模成立却无零输入球。历史“disconnected domain”应为“disconnected graph”；仅限输入的局部 hypomonotonicity 失败与乘积图窗仅有零点的真空条件不得混同。历史命名与先行性未核。

## C109-v1 / IP-RESIDUAL-PATH · 残差逃逸、空目标纤维与路径留域

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：对 C108 的同一完整关系和 \(S=\{0\}\)，每个 \(q>0\)、全部 \(0<x\le\varepsilon\) 有 \(d(x,S)/r_F(x)^q=x^{q+1}\)；固定零目标的每个正幂局部 EB 系数下确界为 0，非退化输入窗不以系数 0 取到。每个充分小的非零目标的完整逆像为空，所以两变量 MR/SMR 均失败。对**每个** \(\lambda>0\) 及每条完整 J 的逐步合法路径，唯一无限路径是恒零路径；任一非零初值及从零迟后选极点支的路径均有限步离自然输入域。
- **Dependencies / Evidence / Status / Related Files**：[IP-RESIDUAL/PATH](research/topics/examples/isolated_pole_relation.md#ip-residual) 由完整残差、逆纤维和逐步输入递增预算证明，依赖 C108 的全部 J 纤维；`derived-checked`。来源 GX-055 只报告固定目标与 LT 观察，路径分类为本库新增推导。
- **Counterevidence / Scope**：\(\lambda>2\varepsilon^2\) 时完整 J 在其自然域锐 Lipschitz 模小于 1，仍非自然域自映射；输出小残差窗口仅见零图点，不能借固定目标零系数断言附近非零轨道收敛。域外 \(+\infty\) 不作 \(0\cdot\infty\) 运算。

## C110-v1 / RS-FIBERS-RL · 算术阶梯的完整近端纤维和锐全对门槛

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：实完整关系 \(F_\delta(0)=\{0\}\)、\(F_\delta(x)=\{\operatorname{sgn}(x)c(x)\}\) 对 \(0<|x|<\delta<1/2\)，\(c=1\) 于有理数、\(c=2\) 于无理数，其余点空。对**每个固定** \(\lambda>0\)，完整 \(J\) 的四个非零输入簇和每个纤维由 (RS4)–(RS6) 给出，\(D_\lambda\cap(-\lambda,\lambda)=\{0\}\)。全图全对线性 RL 当且仅当 \(\lambda>\delta\)，锐 \(L=(\lambda+\delta)/(\lambda-\delta)\)；\(0<\lambda\le\delta\) 时任何零消失反射模失败。若 \(0<\lambda<\delta\)，有理步长的完整 J 单值但不连续，无理步长在重叠窗有精确多值碰撞；临界步长单值却有不兼容的遗漏端点极限。
- **Dependencies / Evidence / Status / Related Files**：[RS-OBJECT/FIBERS/RL](research/topics/examples/rational_irrational_staircase.md#gx056-fibers) 以四个算术水平及全部图点对直接证明，`derived-checked`；来源 9/01 ZIP `work/c_gx053_065.md` GX-056，同字节早期 checkpoint 仅是重复证据。历史较松的 \((1+2\delta)/(1-2\delta)\) 是非锐安全界。
- **Counterevidence / Scope**：图在零图点附近的**输入输出联合窗**局部闭、在非零图点不局部闭；这不提供零点输入球或近端连续性。次线性全图常数只由有界尺度继承，未核锐值；历史命名和外部先行性未核。

## C111-v1 / RS-RESIDUAL-PATH · 阶梯的真残差与所有合法路径

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：对 C110 同一完整图，\(S=\{0\}\)，任意 \(q>0\) 与 \(0<\eta\le\delta\)，在 \(|x|<\eta\) 的固定零目标真残差 EB 最小系数是 \(\eta\)，故缩窗下确界 0；邻近非零目标的完整逆像为空，MR/SMR 失败。对每个 \(\lambda>0\)，完整近端**最小步残差** \(s_\lambda(p)=d(p,J_{\lambda F}(p))\) 在自然域上给锐 \(|p|\le(1+\delta/\lambda)s_\lambda(p)\)。每条从非零合法输入出发的完整 J 路径都有限步终止、不能达到零；从零唯一无限路径恒零；\(\lambda\ge\delta\) 时每个非零输入恰有一步。
- **Dependencies / Evidence / Status / Related Files**：[RS-RESIDUAL/PATH](research/topics/examples/rational_irrational_staircase.md#gx056-residual) 的全纤维、取等序列及每步位移 \(\ge\lambda\) 证明；依赖 C110 的完整纤维，`derived-checked`。原稿 GX-056 的真残差与全对模为线索，最小步锐系数和算术路径边界由本库推导。
- **Counterevidence / Scope**：真残差跳跃的零系数下确界与 C78/C79 的绝对值次梯度相似，但此图缺完整目标纤维与近零输入覆盖；步残差、MR 和路径不能由残差跳跃类比转授。端点 \(\pm\delta\) 未包含，C110 已证明非零图点不局部闭；历史二参数区仍待核。

## C112-v1 / PS-ZERO-PATH · 负平方与阶梯完整乘积的残差和路径

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：实 Euclidean \(\mathbb R^2\)，固定 \(0<\delta<1/2\)，完整乘积 \(F=A\times B\)，其中 \(A(x)=-x^2\) 于 \([0,1/2]\)、\(B\) 是 C110 的有理/无理阶梯，域外均为空，\(S=\{(0,0)\}\)。对**所有**有限真残差点，\(d(z,S)\le r_F(z)^{1/2}\)，系数 1 全域与局部锐，最大局部幂 \(1/2\)；任意小正第一目标或非零小第二目标逆纤维为空，故双变量 MR/SMR 失败。对每个固定 \(\lambda>0\) 的完整乘积 \(J_{\lambda F}=J_{\lambda A}\times J_{\lambda B}\)，任意非零逐步合法初值的每条路径只可有限步延续；唯一无限路径恒零。
- **Dependencies / Evidence / Status / Related Files**：[PS-OBJECT/ZERO-EB/RESOLVENT/PATH](research/topics/examples/product_splice.md#gx057-object) 的完整逆纤维、分量自然域和两坐标位移直接证明，依赖 C100/C101 与 C110/C111 的分量身份但逐乘积验证；`derived-checked`。来源 9/01 ZIP `work/c_gx053_065.md` GX-057，路径全分类及全域 EB 量词由本库加证。
- **Counterevidence / Scope**：全域半阶零目标 EB 的锐点在零轴；临界全对半阶锐点在第一坐标右端，不能拼作零点收敛。目标逆像缺失与完整自然输入留域是独立障碍，域外残差无穷不作字面零系数乘法。

## C113-v1 / PS-RL-PHASE · 完整乘积的全图步长相变

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：C112 同一完整图，对每个固定 \(\lambda>0\)、**全部**两图点：若 \(0<\lambda\le\delta\)，阶梯给输入差趋零而反射差不消失；若 \(\delta<\lambda<1\)，全图线性 RL 的锐 \(L^*=\max\{(1+\lambda)/(1-\lambda),(\lambda+\delta)/(\lambda-\delta)\}\)；\(\lambda=1\) 的最大全图幂次为 \(1/2\)；\(\lambda>1\) 第一坐标给精确 Minty 碰撞。全图无有限 hypo 或 cohypomonotone 模，分别由不同坐标见证；自然域和全部 J 纤维为两分量的直积。
- **Dependencies / Evidence / Status / Related Files**：[PS-RESOLVENT/RL-PHASE](research/topics/examples/product_splice.md#gx057-rl-phase) 的全部图点对、Euclidean 直积与取等分量证明，`derived-checked`；C100/C110 是分量证书，乘积量词另证。
- **Counterevidence / Scope**：\(\lambda<\delta\) 有理时 J 可以单值而全对消失模仍失败；\(\lambda>1\) 的乘积远支不可因只看临界局部图窗而删除。两个图几何失败的机制各在不同坐标，不能说一个常数对整个乘积成立。

## C114-v1 / PS-SHARP-WINDOW · 临界全乘积锐常数与图邻域分离

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：C112 同一完整图，固定 \(\lambda=1\)。**完整乘积全部图点对**的锐半阶系数 \(L_{1,1/2}^{\rm full}\) 满足 [PS-P15](research/topics/examples/product_splice.md#gx057-sharp-product-half) 的精确单变量最大式，且 \(L_{1,1/2}^{\rm full}\ge\sqrt{265/(4\sqrt{257})}>2\)。在临界图点 \(((1/2,0),(-1/4,0))\) 同时限制第二**输出**到 \(|v_2|<1\) 的非退化端点图窗，锐半阶系数为 2；只限制第一输入到任意固定端点窗且第二输入到任意小非零窗、保留全部输出时，锐系数严格大于 2，但双窗缩小的系数下确界仍为 2。
- **Dependencies / Evidence / Status / Related Files**：[PS-SHARP/WINDOW](research/topics/examples/product_splice.md#gx057-sharp-product-half) 的第二坐标类型分解、第一坐标端点优化与全部取等极限；精确 \(H_\delta\) 驻点多项式、阈值由符号微分另核，`derived-checked`。来源 GX-057 原稿仅给图邻域系数 2 和未定的完整乘积模，(P15) 是本库新增推导。
- **Counterevidence / Scope**：固定图窗的 2 不是仅限输入窗或完整乘积的常数；曲线尖锐处位于右端点，不是零点局部证书。不能用分量锐常数的最大值替换乘积半阶模，也不能从固定目标半阶 EB 推断路径存在。

## C115-v1 / SSQ-FULL-CERT · 完整二值半代数关系的共同局部收敛证书

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：实 \(\mathbb R^3\)，固定 \(\lambda=1\)，完整闭图二值关系 \(F\) 如 [SS-Q1](research/canonical/solution_selection_rates.md#ss-quadratic-object)，\(S=\mathbb R^2\times\{0\}\)。对**全部**输入，完整 \(J_F=T\) 是单值全域，具体为 (SS-Q3)。对每个固定 \(0<R_0<1\) 和每个有限比较尺度 \(D>0\)，图块 \(0\le y\le R_0^2\) 的**任意两**图点在输入对距离 \(\le D\) 有 \(\gamma=1/2,L=2\sqrt2+(1+4R_0)\sqrt D\) 的全对 RL；所有实际输出的全纤维真残差满足 \(d(u,S)=y\le r_F(u)^4\)。同一个预先固定 \(R=\min\{R_0/2,8/(2\sqrt2+2+4R_0)^4\}\) 给 \(\kappa=1/2\) 严格兼容、完整 coverage、零锚和不变 collar。对全部初值 \(|r_0|<1\) 轨道有限长收敛；在每个 \(V_{R_0}\) 上有对全部初值与 \(k\ge0\) 一致的 \(M_0e^{-c_0 2^k}\) 点尾。
- **Dependencies / Evidence / Status / Related Files**：[SSQ-FULL/CERT/TAIL](research/canonical/solution_selection_rates.md#ss-quadratic-full) 从全部两值图纤维反演、负输入、接点、全对图块、真正最小残差和固定半径逐项证明；`derived-checked`，另经独立逆向审查。来源 SS1 修订 ZIP `research_note.md` 定理 4；旧 S03 仅为摘要。C08 的抽象 SS-TRANSFER 对该共同尾可调用，但模型身份另立。
- **Counterevidence / Scope**：\(|r_0|\ge1\) 不收敛；逐轨道 Q-二次起点可依初值而变，统一的是超几何点尾。图块全对比较尺度 \(D\)、输出 collar 和完整 J 纤维排他不能省，改变参数/关系或仅选一支是新命题。先行性未核。

## C116-v1 / SSQ-BAD-SELECTION · Q-二次点误差与最优根对数选择模并存

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：对 C115 同一完整 \(T\)，每个非驻定收敛初值的实际点误差满足 \(\lim_{k\to\infty}e_{k+1}/e_k^2=1\) 若 \(p_0\le0\)，若 \(p_0>0\) 则为 \(1/\sqrt2\)；这是**每条轨道**的渐近，而非共同进入时间。固定任意足够小 \(0<r_0\le R\) 后，比较 \(x_0=(0,0,r_0),x_\varepsilon=(0,\varepsilon,r_0)\)，\(\varepsilon\downarrow0\)，其极限差有匹配的 \(e^{-C\sqrt{\log(1/\varepsilon)}}\) 上下阶，排除在原点任意邻域的正阶两点 Hölder，亦排除比根对数指数 \(1/2\) 更大的统一伸缩指数。每个有限步 \(T^k\) 半代数，但 \(\Pi\) 在原点任意开邻域非半代数。
- **Dependencies / Evidence / Status / Related Files**：[SSQ-TAIL/SELECTION/NONSEMIALGEBRAIC](research/canonical/solution_selection_rates.md#ss-quadratic-tail) 的饱和时刻上下界、分离的 overshoot 与尾项、逐轨道极限以及代数多项式反证；依赖 C115 的完整对象和共同局部证书，`derived-checked`，另经独立逆向审查。来源 SS1 定理 4 和 §5.1；非半代数的证明不依赖外部增长引理。
- **Counterevidence / Scope**：比较轨道使用相同固定 collar 的 \(r_0\le R\)，不能事后令半径依 \(\varepsilon\) 改变；坏的是**两初值**选择，不否定相对单个固定解点的 anchored calmness，也不否定别的结构条件下的好极限映射。外部新颖性未核；SS1 定理 2/3 已分别另立 C137/C138，359–448 行一般几何族另立 C139，§5.2 三角动力学条件另立 C140；另一超线性族见 C141 的限定 `derived-checked` 版本。

## C117-v2 / SS-GROWTH · 双支 signed-Schur 的表示图证书

- **Status**：`derived-checked`。前驱身份范围见 [SS-VERSION-RECOVERY](research/canonical/signed_schur_growth.md#ss-version-recovery)：来源 S19-SG-v1 不等于未恢复的 C117–C119-v1 卡；当前只调用本 v2。

- **Exact Statement / Objects / Domain / Quantifiers**：有限维 \(\mathbb R^{n-1}\times\mathbb R\)、固定 \(\lambda>0\) 和两支 \(g_\pm:Q=\overline B_R\times[0,T]\to\operatorname{gph}F\)。参数化在 \(Q\) 的开邻域有 \(C^1\) 延拓，**图包含只在 \(Q\) 上**。同一 \(Q\) 的 (SS-2)–(SS-5) 公共接缝、强单调切向导数、Schur 导数界、相反定向凸严格增长及 \(0<r<\mu R-HT\) 合取，给每个 \(z\in B_r,t\in[0,T]\) 的唯一内点切向反演、开输入领圈 (SS-9) coverage、所表示图在切向输入球内无碰撞；该范围**任意两**图点的反射差由 (SS-10)/(SS-11) 控制，模在零点消失。
- **Dependencies / Evidence / Status**：[SS-OBJECT/GROWTH](research/canonical/signed_schur_growth.md#ss-object) 的 Brouwer 内点、隐函数、同支凸增量、跨支预算和剪切恒等式经独立重构与敌对审查，`derived-checked`。仅在另外核 (SS-13) 后于领圈 \(U\) 识别所需完整 \(J_{\lambda F}\)；该条件不转移 \(U\) 外的图点，也不产生真残差 EB、零锚、兼容或留域。
- **版本与反证边界**：S19 原 `thm:signed-schur-growth` 若把“邻域内取图值”作字面强假设，抽象定理可由本版推出，但其平方根原生例在负参数的延拓不满足该读法；本版不默改原命题。失去相反定向、同支增长凸性、切向一致性或完整纤维排他各有[独立反例](research/canonical/signed_schur_growth.md#ss-attacks)。

## C118-v2 / SS-POWER-JET · 幂次预算、匹配改善及最优指数门

- **Status**：`derived-checked`。前驱身份范围见 [SS-VERSION-RECOVERY](research/canonical/signed_schur_growth.md#ss-version-recovery)：来源 S19-SG-v1 不等于未恢复的 C117–C119-v1 卡；当前只调用本 v2。

- **Exact Statement / Objects / Domain / Quantifiers**：在 C117 的**切向输入均位于 \(B_r\)** 的表示图块上，若 \(h_\sigma=c_\sigma t^p,p>1\)，输入直径 \(\le D\) 的全对指数为 \(1/p\)，有效常数是 (SS-24)/(SS-25)；\(p=1\) 有 (SS-26)。不同幂次只比较预算 (SS-27)，不能伪造更高阶 Schur 导数。若同一个修正切向输入 \(z\) 的两支输出匹配至 \(Et^p\)，以共同增长下界 \(c=\min\{c_+,c_-\}>0\) 调用 (SS-30)/(SS-31) 改善跨支预算。若另有固定 \(z_0\) 的 \(O(t^p)\) 输入法向上界与 \(\Omega(t)\) 输出差下界，\(1/p\) 是最大全对指数；\(p>1\) 时已识别的单值近端在接缝不 calm。
- **Dependencies / Evidence / Status**：[SS-POWER/JET/EXPONENT](research/canonical/signed_schur_growth.md#ss-power) 的二维 Hölder 预算、同修正坐标匹配和双边弧证据独立证明，`derived-checked`；\(K_z=0\) 的主系数有 (SS-28) 取等。原参数的同位导数比较、单点 Taylor 阶或仅 (SS-5) 均不足替代附加门。

## C119-v2 / SS-SQRT · 完整平方根图的证书与锐性

- **Status**：`derived-checked`。前驱身份范围见 [SS-VERSION-RECOVERY](research/canonical/signed_schur_growth.md#ss-version-recovery)：来源 S19-SG-v1 不等于未恢复的 C117–C119-v1 卡；当前只调用本 v2。

- **Exact Statement / Objects / Domain / Quantifiers**：固定完整 (SS-33)、\(\lambda=1\)、\(0<r<R-2T\)，在 \(U=(-r,r)\times(-4T^2,4T^2)\) 的全部完整图纤维等于两支 (SS-34)；给 \(\gamma=1/2\) 的 (SS-38) 和同输入匹配后 (SS-39) 常数，收缩领圈的最优渐近系数 2 与最大指数 \(1/2\)。同一完整关系零集 \(S=\mathbb R\times\{0\}\) 的真实**最小**残差另给锐系数 \(1/4\) 的平方界 (SS-41)。
- **Dependencies / Evidence / Status**：[SS-SQUARE-ROOT](research/canonical/signed_schur_growth.md#ss-square-root) 对法向输入 \(\pm4y\) 的全部纤维反演和两支图值最小化独立证明，`derived-checked`；固定领圈的 (SS-38)/(SS-39) 不声称是其最小常数。图包含仅在 \(t\ge0\)；不能作为 S19 可能的“延拓邻域也须在图内”读法的实例，不能由此直接宣布 PPA 收敛或先行性。

## C120-v1 / VAD-GRAPH · 伴随 Volterra 的方向端点与等距身份

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：实 \(H=L^2(0,1)\) 全域完整 \(V^*x(t)=\int_t^1x(s)ds\)，与 C104 的 \(V\) 通过 \(Uf(t)=f(1-t)\) 满足 \(V^*=UVU\)。全部逆纤维仅在 \(y\in H^1,y(1)=0\) 为 \(\{-y'\}\)，否则为空。完整图极大单调但非严格、非 paramonotone、非 rectangular；任意局部球及残差窗内，固定零目标的任何右极限零 gauge 真残差 EB 失败。
- **Dependencies / Evidence / Status / Related Files**：[AV-OBJECT/GRAPH](research/topics/examples/adjoint_volterra.md#av-object) 的换元、积分分部、直接 rectangular 见证和高频余弦；来源 Z07 GX-061 与 CCA-M10 分别作为方向观察及共轭核对，`derived-checked`。C104 是同一等距例型，不能作独立相位样本重复计数。
- **Counterevidence / Scope**：空逆纤维还否定目标邻域的两变量 MR；旧卡“全部标签通过”不是对未拆属性、外部 BWY 归属或先行性的验收。

## C121-v1 / VAD-PROX · 完整伴随近端的点态强收敛与统一障碍

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：C120 同一完整图，每个固定 \(\lambda>0\) 的全域单值 \(J_{\lambda V^*}=UJ_{\lambda V}U\) 有显式反向积分核；全图全对线性 RL 锐 \(L=1\)，无界全图任意 \(0<\gamma<1\) 不存在有限常数。每个有限整数 \(k\ge1\) 的算子范数 \(\|J^k\|=1\)，但每个固定 \(p\) 的 \(J^kp\to0\) 强收敛，且每个非零输入单步范数严格缩短。近端输入步残差的任意局部右极限零 gauge EB 也失败。
- **Dependencies / Evidence / Status / Related Files**：[AV-PROX](research/topics/examples/adjoint_volterra.md#av-prox) 先核全部完整纤维与核公式，再用酉共轭传递 C105 的能量、稠密值域及高频证明；`derived-checked`。来源 GX-061 只给近端公式及 RL 标签，有限幂与点态极限属本库推导。
- **Counterevidence / Scope**：全图常数的取等条件在**图点差**零均值，不能改写成任意输入差。原算子真残差、近端输入步残差及逐点收敛是三个不同断言；有界输入窗的次线性继承不等于无界全图证书。

## C122-v1 / PR-CAYLEY · 完整旋转族的唯一奇点与锐全对尺度

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：实 \(\mathbb R^2\) 全域完整 \(Q_\theta=\cos\theta I+\sin\theta K\)，\(-\pi\le\theta\le\pi,\lambda>0\)。令 \(\Delta=1+2\lambda\cos\theta+\lambda^2,N=1-2\lambda\cos\theta+\lambda^2\)。唯一奇点 \(Q=-I,\lambda=1\) 时自然域 \(\{0\}\)，完整 \(J(0)=\mathbb R^2\)；否则 \(J,R\) 全域线性单值，\(\|J\|=\Delta^{-1/2}\)，反射锐线性模 \(\ell=\sqrt{N/\Delta}\)。在任意 Minty 输入对距不超过 \(R>0\) 的窗内，\(0<\gamma\le1\) 的最小全对常数为 \(\ell R^{1-\gamma}\)；无界全图次线性失败，唯 \(Q=I,\lambda=1\) 的零反射例外。
- **Dependencies / Evidence / Status / Related Files**：[PR-CAYLEY](research/topics/examples/planar_rotation_family.md#pr-cayley) 用矩阵逆、所有可实现差距与完整奇点纤维直接证明，`derived-checked`；来源 Z07 旋转族第 765–839 行。D02 尺度是输入对距，不是球半径。
- **Counterevidence / Scope**：仅在 \(\Delta>0\) 的同参数 signed LT 锐数为 \(-\lambda\cos\theta/\Delta\)，若只允许非负 \(\tau\) 则为 \(\max\{0,-\lambda\cos\theta/\Delta\}\)；仅在 \(\cos\theta\ge0\) 时截为 0。不能把二者写成同一个常数。Voisei v2 Example43的归属/编号已核，见[LIT-VOISEI-2024](research/LITERATURE.md#lit-voisei-2024)；优先性仍未审。

## C123-v1 / PR-CYCLIC · 循环阶与两张取样角的可保留结论

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：C122 同一完整图，所有整数 \(n\ge2\) 的精确循环门是 \(|\theta|\le\pi/n\iff\cos\theta\ge\cos(\pi/n)\)，成立时图也极大 \(n\)-循环单调。GX-062 \(Q_{\pi/3}\) 最高 3 阶、GX-063 \(Q_{\pi/4}\) 最高 4 阶；正强单调及 cocoercivity 系数分别 \(1/2,1/\sqrt2\)，完整逆像的普通 MR/MSR/SMR/SMSR 系数均为 1。两角 \(\ell<1\)，全部近端路径由完整全域相似变换给精确有限长度。
- **Dependencies / Evidence / Status / Related Files**：[PR-CYCLIC/TWO-ANGLES](research/topics/examples/planar_rotation_family.md#pr-cyclic) 的离散 Fourier 模对角化、全图极大性双侧扰动和完整逆纤维；`derived-checked`。来源 Z07 第 840–908 行分别核入，外部 Voisei 归属不承重。
- **Counterevidence / Scope**：来源 GX-063 第 902–905 行“循环阶不能由标量强单调模还原”在此旋转族内被 (PR7) **修正**：\(\mu=\cos\theta\) 正好决定所有循环阶。两角只证明相同逆像条件数 1 不决定循环阶；不把该族内关系推广为一般算子定理。

## C124-v1 / SB-GEOMETRY · 斜旋转法锥的图几何

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：在实 \(\mathbb R^2\) 取单位闭盘 \(B\)、\(K=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\) 和完整 \(F=K+N_B\)。对**全部**图点对，(SB6) 的内积非负；图单调、rectangular 而非 paramonotone，正强单调及正 cocoercivity 系数均不存在。Rectangular 的固定点量词是 \(\xi\in\operatorname{dom}F=B,\eta\in\operatorname{ran}F\)，不得扩到盘外 \(\xi\)。
- **Definitions / Dependencies / Evidence / Status / Related Files**：[SB-GEOMETRY](research/topics/examples/skew_ball_inverse.md#sb-geometry) 从全部法向射线计算；极大性是另一个依赖 C125 全域 Minty 输入的结论。`derived-checked`，来源 Z07 `work/c_gx053_065.md` GX-058 第 476–504 行；BWY arXiv v1 Proposition 3.4 / Example 3.5（作者站稿 Proposition 3.6 / Example 3.7）的对象归属已按 [LIT-BWY-2012](research/LITERATURE.md#lit-bwy-2012) 核验，优先权另核。
- **Counterevidence / Scope**：两个不同内点配对为零，排除正系数；内点 \((x,Kx),(0,0)\) 的交叉图点 \((x,0)\) 不存在。Rectangular、paramonotone、C98/C99 的逆像模与 C125 的反射模是不同性质，不从任一标签无条件转授另一项。

## C125-v1 / SB-PROX · 全部近端纤维和锐全图 RL

- **Status**：`derived-checked`。

- **Exact Statement / Objects / Domain / Quantifiers**：C124 的**同一个完整** \(F\)，任意固定 \(\lambda>0\) 与每个 \(p\in\mathbb R^2\)。完整 \(J_{\lambda F}(p)\) 单值满域且由 (SB8) 的内/外两式给出，分界 \(\|p\|=\sqrt{1+\lambda^2}\) 连续一致；结合 C124 单调性，\(F\) 极大单调。对全部输入对 \(R_\lambda=2J_{\lambda F}-I\) 非扩张，锐全图 \(\mathrm{RL}(\lambda,1,1)\) 常数 1；无界全图不存在有限的 \(0<\gamma<1\) 幂常数。
- **Definitions / Dependencies / Evidence / Status / Related Files**：[SB-PROX](research/topics/examples/skew_ball_inverse.md#sb-prox) 逐法向参数反演、完整纤维及 (SB9) 全对恒等式，`derived-checked`；来源同一 GX-058 第 520–537 行。C124 的图单调性用于反射上界，两个内点给常数 1 取等。
- **Counterevidence / Scope**：\(\|Jp\|\le1\) 且 \(R_\lambda p=2Jp-p\) 给无界尺度障碍；有界输入对距窗口可另继承小指数。完整反射 RL 不代表 C98/C99 的 MR，亦不提供小于 1 的统一反射因子或一般 RLEB 动力证书。

<a id="c126"></a>
## C126-v1 / MR-MOMENT · 全有限支撑律的精确矩门

- **Status**：`derived-checked`，本页的两点必要性与矩单调性充分性已重构；外部先行性未核。
- **Exact Statement / Objects / Domain / Quantifiers**：在可测状态集 \(E\) 上取有限非负函数 \(e,c\)、\(1\le p,r<\infty,q>0,0\le K<\infty\)，存在共同零点 \(s\) 和 \(e(a),c(a)>0\) 的 excursion。对**每个有限支撑概率律** \(\mu\)，\(\|e\|_{L^p(\mu)}\le K\|c\|_{L^r(\mu)}^q\) 当且仅当对**每个** \(x\in E\) 有 \(e(x)\le Kc(x)^q\) 且 \(pq\le r\)。Markov 推论另以 \(\mathbb R^d\) 为核和 \(W_p\) 的母空间，固定闭目标支持 \(S\subset\mathbb R^d\)、**全部**目标不变律组成的 \(\mathcal I\subset\mathscr P_p(S)\)、\(\pi\in\mathcal I\) 且 \(\pi P=\pi\)、在 \(\pi\) 上消失的状态残差及某 \(a\in\mathbb R^d\) 的 \(P(a,\cdot)\) 远离 \(S\) 的正 \(p\) 阶矩；若在 \(\mathscr P_p(\mathbb R^d)\) 中 \(\pi\) 的**整个** \(W_p\) 邻域（含 \((1-\varepsilon)\pi+\varepsilon\delta_a\)）有 \(d_{W_p}(\mu P,\mathcal I)\le K\|c\|_{L^r(\mu)}^q\)，则 \(pq\le r\) 必要。仅在 \(\mathscr P_p(S)\) 相对邻域调用须另有 \(a\in S\)。
- **Definitions / Dependencies / Evidence**：[MR-MOMENT](research/topics/random_markov/moment_recoupling.md#mr-moment) 给 Dirac、两点小质量律、矩单调性和 Markov 更新混合的证明。原 CM-M Proposition M 是线索；计算或近端算法身份不是证明前提。
- **Counterevidence / Scope**：没有共同零点或正输出 excursion 时，必要性不由此证明；在 law-space 中换成不在平稳律消失的物理残差也改变命题。\(r\ge pq\) 只消除这项矩障碍，不自动构造原生合法耦合或点态证书。

<a id="c127"></a>
## C127-v1 / MR-RECOUP · 同一近极小 OT 对上的条件线性 EB

- **Status**：`derived-checked`，同一耦合上的 Hilbert 三角式已重构；原生模型验证回耦损失仍是开放门。
- **Exact Statement / Objects / Domain / Quantifiers**：紧欧氏状态集、联合可测随机自映射及指定**同一随机表示**，非空不变律集 \(\mathcal I\)，\(d(\mu)=d_{W_2}(\mu,\mathcal I)\)。在指定律类 \(\mathcal A\) 上对所有 \(\mu\) 有 \(d(\mu P)\le c_0d(\mu)\)、\(0\le c_0<1\)。对每个 \(\mu\) 存在原 \(\Psi\) 定义所要求的输入 \(W_2\)-最优、同噪声对 \((\pi_j,\eta_j)\)，\(D_{\eta_j}\to\Psi(\mu)\)，且同一个 \(0\le\chi<\infty\) 满足 \(\Delta_{\eta_j}=A_{\eta_j}-d(\mu P)^2\le\chi D_{\eta_j}^2\)。则对所有该律类的 \(\mu\)，\(d(\mu)\le(1+\sqrt\chi)\Psi(\mu)/(1-c_0)\)。同一对上的另一门 \(\Delta_{\eta_j}\le\sigma^2d(\mu)^2,c_0^2+\sigma^2<1\) 给系数 \(1/(1-\sqrt{c_0^2+\sigma^2})\)。
- **Definitions / Dependencies / Evidence**：[MR-RECOUP](research/topics/random_markov/moment_recoupling.md#mr-recoupling) 明确定义 \(D_\eta,A_\eta,\Delta_\eta\) 与 \(\Psi\)，逐对使用 Minkowski 和输出边缘 \(\pi P=\pi\)，再在同一 inf 的近极小序列取极限。
- **Counterevidence / Scope**：独立于 C126 的矩门；收缩单独不控制回耦损失，非最优输入运输及条件刷新残差 \(\mathcal R\) 不能替换 \(D_\eta\)。系数仅充分，原生随机多值近端的合法耦合尚未验收。

<a id="c128"></a>
## C128-v1 / SC-BAIRE · σ-紧度量空间的 Baire 诊断

- **Status**：`derived-checked`；双向证明由规范定义重构，并经独立逆向检查。
- **Exact Statement / Objects / Domain / Quantifiers**：任意度量空间 \(Z=\bigcup_{n\ge1}K_n\)，其中每个 \(K_n\) 紧，不要求嵌套。\(Z\) 为 Baire 当且仅当 \(\bigcup_n\operatorname{Int}_ZK_n\) 在 \(Z\) 中稠密。
- **Dependencies / Evidence**：[SC-OBJECT/PROOF](research/canonical/sigma_compact_baire.md#sc-proof) 证明每个紧层闭、正向的开 Baire 子空间反证、反向的稠密开局部紧 Baire 子空间转移；不需历史审计的未写前提。
- **Counterevidence / Scope**：该式只测试**已给定且覆盖同一 \(Z\)** 的紧层；不证明算子类实际有这类覆盖，也不证明 \(\Phi\) 保纲、目标类余稠或总体规模比较。单个局部紧点不必落在某个指定 \(K_n\) 的内部。

<a id="c129"></a>
## C129-v1 / CR-BINARY · 守恒边缘二进制刷新残差的锐界

- **Status**：`derived-checked`；条件耦合、五项等价、退化端点与最佳系数已从规范证明独立逆向核验，外部先行性未核。
- **Exact Statement / Objects / Domain / Quantifiers**：固定标准 Borel \(U\) 与概率边缘 \(\nu\)、有限 \(X=\{0,1\}^m\)、可测 \(b_i(u)\in(0,1),p_i(u)>0\) 且 \(\sum_i p_i(u)\le1\) 几乎处处。对**全部**固定边缘律 \(\mathscr M_\nu\) 使用仅在同一 \(u\) 内运输的 \(\mathsf W_\nu\)、条件重抽样残差 \(\mathcal R\) 和目标 \(\pi_\nu(du,dx)=\nu(du)\beta_u(dx)\)，其中 \(\beta_u=\bigotimes_i\operatorname{Bern}(b_i(u))\)。\(a_*={\rm ess\,inf}_u\min_i p_i(u)\)。精确零集为 \(\{\pi_\nu\}\)，它是此律类唯一不变律。\(a_*>0\) 当且仅当该整个律类有统一线性 \(\mathsf W_\nu/\mathcal R\) EB，当且仅当对目标距离有统一一步严格收缩、某固定块严格收缩或统一相对几何率。最佳 EB 系数 \(a_*^{-1/2}\)，每个固定 \(k\ge1\) 的最佳到目标因子 \((1-a_*)^{k/2}\)，在任意正半径完整目标球仍锐。若 \(a_*=0\)，每条律仍趋于目标，但每个固定 \(k\) 最坏因子为 1。
- **Definitions / Dependencies / Evidence**：[CR1–CR5](research/topics/random_markov/conditional_refresh.md#cr-binary-object) 固定对象、条件 Bernoulli 顺序耦合、条件 Jensen、同步更新及单坐标扰动见证；来源 CM-M Theorem 6 有证明文本，本页不以其 PASS 标签为证据。
- **Counterevidence / Objections / Scope**：\(\mathcal R\ne\Psi\)；结论不赋予不同随机表示、普通联合 \(W_2\) 的最佳必要模，或任意两律间的 Lipschitz 因子。审查限固定边缘的有限 bit 对象，未核外部文献优先性。

<a id="c130"></a>
## C130-v1 / CR-GAUSSIAN · Gaussian Gibbs 条件残差的锐界

- **Status**：`derived-checked`；保持同一两边缘的条件耦合、有限性、谱不等式和局部锐性经独立逆向核验。
- **Exact Statement / Objects / Domain / Quantifiers**：\(Q\in\mathbb R^{m\times m}\) 对称正定、\(\beta=N(m_0,Q^{-1})\)、\(p_i>0,\sum_i p_i=1\)、\(D=\operatorname{diag}(p_i/Q_{ii})\)、\(\zeta=\lambda_{\min}(Q^{1/2}DQ^{1/2})>0\)。每步按 \(p_i\) 使用 \(\beta\) 的全条件律刷新第 \(i\) 位；对**全部有限二阶矩律** \(\mu\)，以 \(Q\) 二次成本的 \(W_{2,Q}\) 和一维条件运输定义的 \(\mathcal R_Q\) 有 \(W_{2,Q}(\mu,\beta)\le\zeta^{-1/2}\mathcal R_Q(\mu)\)、\(W_{2,Q}(\mu P,\beta)\le\sqrt{1-\zeta}\,W_{2,Q}(\mu,\beta)\)。前一系数全局且每个完整正半径目标球上锐；后一因子只称有效。\(\beta\) 是该律类唯一不变律，\(\mathcal R_Q^{-1}(0)=\{\beta\}\)。
- **Definitions / Dependencies / Evidence**：[CR6–CR10](research/topics/random_markov/conditional_refresh.md#cr-gaussian-object) 分开指定目标条件均值/方差、同噪声投影收缩、使用独立均匀数保持两边缘的条件运输迭代及最小特征向量平移见证。来源 CM-M Theorem 8 有证明文本；本轮空白逆向审查逐项重核可测分位数、边缘与锐性，不把来源 PASS 当作证明。
- **Counterevidence / Objections / Scope**：没有守恒 \(\nu\) 或二进制 \(\mathsf W_\nu/\mathcal R\)；不把 EB 系数的锐性转授给收缩因子，也不推出原同步 \(\Psi\) 的 EB、随机近端 PPA 或外部新颖性。

<a id="c131"></a>
## C131-v1 / OS-TOWER · 紧源统一有限长度塔

- **Status**：`derived-checked`；规范正文给出从精确塔不等式到同固定集和一致极限的自足证明。
- **Exact Statement / Objects / Domain / Quantifiers**：非空紧度量 \(K\)，连续 \(T,U:K\to K\)；\(T\) 的每条轨道有限长，\(V_j(x)=\sum_{k\ge j}d(T^{k+1}x,T^kx)\)，且 \(L_j=\sup_K V_j\to0\)。此统一尾已使各 \(V_j\) 连续。对**全部** \(x\in K,j\ge0\)，有 \(d(Ux,x)+V_0(Ux)\le V_0(x)\)、\(V_j(Ux)\le V_{j+1}(x)\)。则 \(S=\operatorname{Fix}T=\operatorname{Fix}U\ne\varnothing\)，\(U\) 的第 \(n\) 步之后全尾长 \(\le V_n(x)\le L_n\)，\(U^n\) 一致收敛至连续回缩 \(\Pi_U:K\to S\)。
- **Dependencies / Evidence**：[OS-TOWER 证明](research/operator_space.md#os-tower-proof) 的固定集、望远镜式及紧完备一致极限；来源 OS-R §1 A.2 是线索而非补前提。
- **Objections / Scope**：逐点有限长度不蕴含统一尾；塔不等式并不生产丰富 \(U\) 族，亦不证明观测映射保纲或总体 RLEB/LT/极大单调规模比较。

<a id="c132"></a>
## C132-v1 / OS-FIBER-EB · 新定义紧输入源的完整纤维 EB

- **Status**：`derived-checked`；对紧逆纤维的真残差极小值及同输入反演已在规范层证明。
- **Exact Statement / Objects / Domain / Quantifiers**：实赋范空间 \(E\) 的非空紧 \(K\)、连续 \(U:K\to K\)、非空 \(S=\operatorname{Fix}U\)、\(\lambda>0\)，非降 \(\psi:[0,\infty)\to[0,\infty)\)。若每个 \(x\in K\) 有 \(d(Ux,S)\le\psi(\|x-Ux\|/\lambda)\)，从头定义 \(F_{U,K}(u)=\{(x-u)/\lambda:x\in K,Ux=u\}\)（无原像则空），则完整近端的自然输入域恰为 \(K\)、\(J_{\lambda F_{U,K}}(x)=\{Ux\}\) 在 \(K\) 上，\(F_{U,K}^{-1}(0)=S\)，且**每个** \(u\in U(K)\) 有 \(d(u,S)\le\psi(r_{F_{U,K}}(u))\)，其中 \(r_{F_{U,K}}(u)=\min_{Ux=u}\|x-u\|/\lambda\)。
- **Dependencies / Evidence**：[OS-FIBER-EB 证明](research/operator_space.md#os-fiber-eb) 的紧纤维极小值；若原 \(\psi\) 不满足 D04 的零点/原点连续约定，(OS6) 从紧子水平集构造 \(\phi\le\psi\) 的 D04 型内生 gauge，并保留真残差界。C131 可另外生成符合其固定集条件的 \(U\)，但本条作为条件引理不依赖塔。来源 OS-R §1 A.3 只作溯源。
- **Objections / Scope**：在紧源上不需假设原 \(\psi\) 连续即可取得最小值；不能把新关系的结论转给有域外输入或额外逆纤维的原关系。已保证输入自然域 \(K\) 的 coverage，**没有自动的环境开邻域 coverage**、统一兼容或总体规模结论。

<a id="c133"></a>
## C133-v1 / OS-SUCCESSOR · 连续轨道后继选择的共同尾

- **Status**：`derived-checked`，仅对**已给定**的连续后继选择证明性质；没有非平凡选择定理。
- **Exact Statement / Objects / Domain / Quantifiers**：非空紧度量 \(K\)，连续 \(T:K\to K\)，\(e_n=\sup_{x\in K,k,\ell\ge n}d(T^kx,T^\ell x)\to0\)。给定连续 \(U:K\to K\)，对**每个** \(x\) 有 \(Ux\in\overline{\{T^mx:m\ge1\}}\)。则 \(U^nx\in\overline{\{T^mx:m\ge n\}}\)，对所有 \(m\ge n\) 有 \(d(U^mx,U^nx)\le e_n\)；\(\operatorname{Fix}U=\operatorname{Fix}T\ne\varnothing\)，\(U^n\) 一致收敛到连续回缩。
- **Dependencies / Evidence**：[OS-SUCCESSOR 自足证明](research/operator_space.md#os-successor-proof) 的闭尾集前向包含、周期点门和统一 Cauchy 极限；来源 OS-R §1 A.4 仅作溯源。
- **Objections / Scope**：\(U=T\) 是平凡选择；没有其它连续选择的存在、自由度或母空间位置定理。共同 Cauchy 尾不是长度尾，真全纤维 EB 若需调用必须另合取 C132 的**新关系**条件。原关系和总体大小比较不随此条关闭。

<a id="c133-v2"></a>
## C133-v2 / OS-SAME-LIMIT · 后继选择保持原极限回缩

- **Status**：`derived-checked`；在 C133-v1 的同一全部前提下新增**极限身份与误差界**，不是对来源旧陈述的静默扩写。
- **Exact Statement / Objects / Domain / Quantifiers**：保持 C133-v1 的非空紧 \(K\)、连续 \(T,U\)、共同 Cauchy 尾 \(e_n\to0\)，以及对每个 \(x\) 的正时刻轨道闭包选择。令 \(\Pi_T=\lim_nT^n\)，则对**每个** \(x\in K,n\ge0\)，\(d(U^nx,\Pi_Tx)\le e_n\)，故 \(\Pi_U=\Pi_T\)；C133-v1 的同固定集和回缩结论仍成立。
- **Dependencies / Evidence**：[OS8](research/operator_space.md#os-successor-proof) 由 C133-v1 的 \(U^nx\in A_n(x)\)、同一 \(\Pi_Tx\in A_n(x)\) 与 \(\operatorname{diam}A_n(x)\le e_n\) 直接推出；新版本来自独立空白逆向证明，来源 OS-R §1 A.4 不承担新增结论。
- **Objections / Scope**：只对**已存在的**连续后继选择；没有构造具有规模意义的新选择、长度尾或原算子真 EB，更没有保纲性。

<a id="c134"></a>
## C134-v1 / OS-ISOMETRY · 紧满射非扩张的等距性

- **Status**：`derived-checked`；规范正文给出紧等度连续迭代与满射回代的证明。
- **Exact Statement / Objects / Domain / Quantifiers**：任意非空紧度量空间 \(K\)，满射 \(h:K\to K\) 满足 \(d(hx,hy)\le d(x,y)\) 对全部 \(x,y\)。则 \(d(hx,hy)=d(x,y)\) 对全部点对成立。
- **Dependencies / Evidence**：[OS-ISOMETRY 证明](research/operator_space.md#os-isometry-proof) 的 Arzelà–Ascoli 相对紧迭代、近单位幂和满射代换；来源 OS-R §6 F.2 仅作溯源。
- **Objections / Scope**：结论只对同一个紧域上的满射全局非扩张映射；未排除轨道点对约束、非满射、非紧域的粗糙变换，也不证明 category-preserving 或 LT/RLEB 总体规模。

<a id="c135"></a>
## C135-v1 / OS-SPECTRUM · 闭预算关系的紧步长谱上半连续

- **Status**：`derived-checked`，仅限抽象闭预算关系的拓扑引理；LT、direct、energy 的预算块闭性和穷尽性尚未在共同中立母空间认证。
- **Exact Statement / Objects / Domain / Quantifiers**：任意拓扑空间 \(X\)，每个 \(j\ge1\) 的紧实步长区间 \(I_j=[1/j,j]\)，给**分别指定**的 \(C\in\{\mathrm{LT},\mathrm{direct},\mathrm{energy}\}\) 与乘积闭集 \(B_{C,j}\subset X\times I_j\)。对每个 \(G\in X\)，\(\Sigma_{C,j}(G)=\{\lambda\in I_j:(G,\lambda)\in B_{C,j}\}\) 为紧集或空集；多值谱（允许空值）上半连续，\(P_{C,j}=\{G:\Sigma_{C,j}(G)\ne\varnothing\}\) 闭。**仅当**某认证存在谓词恰为 \(\bigcup_{j\ge1}P_{C,j}\) 时，它是 \(F_\sigma\)。
- **Dependencies / Evidence**：[OS9 条件证明与下半连续反例](research/operator_space.md#os-spectrum-proof)：紧参数上的闭集投影闭，同一结论应用于避开谱的紧集；\(X=\mathbb R,B=X\times\{0\}\cup\{(0,1)\}\) 的非空纤维仍无下半连续。来源 OS-R §7 G.1–G.2 仅是线索，其损坏的公式字节没有复制。
- **Counterevidence / Objections / Scope**：各认证的完整图、coverage、真实全纤维 EB、留域及参数预算能否在选定拓扑下成为闭关系，须分别证明；必要闭块不能当作等价认证。没有下半连续、谱开窗、保纲、尖锐描述复杂度或总体规模结论。改变对象拓扑或证书穷尽条件须立新版本。

<a id="c136"></a>
## C136-v1 / SS-RLEB-BALL · 局部 RLEB 整球共同尾与完整近端门

- **Status**：`derived-checked`，是已独立重构的单值图块 [C02-v2](#c02-v2) 与 SS-TRANSFER 的条件合成；不把原 C02 的其余稿件范围或具体原关系的全部完整近端分支升级。
- **Exact Statement / Objects / Domain / Quantifiers**：在同一有限维 Euclidean \(E\) 中固定 R01/R02 的 \(F,\mathcal G,S,U,U_R,\lambda,R,L,0<\gamma<1,\psi,\kappa\)，保留**全部**图块覆盖、每输入最近零锚、全对 RL、每个实际输出的完整真残差 EB、gauge 定义域与严格直接兼容。取 \(\bar x\in S\cap U\)、\(B_\rho(\bar x)\subset U\) 和 \(0<\varepsilon\le R\) 且 \(\varepsilon+\mathcal L(\varepsilon)<\rho\)。令 \(W=U_R\cap\overline B_{\varepsilon+\mathcal L(\varepsilon)}(\bar x)\)，\(H=(R^{1-\gamma}+L)/2\)。对**每个** \(x\in B_\varepsilon(\bar x),k\ge0\)，图块轨道在 \(W\)，并有 \(\|J_\mathcal G^kx-\Pi_\mathcal G(x)\|\le H\varepsilon^\gamma\kappa^{\gamma k}/(1-\kappa^\gamma)\)；同球的极限映射有 SS-T2 中 \(\beta=\log(1/\kappa^\gamma)/\log(1/\gamma)\) 的两点模。**充分地，再加** \(J_{\lambda F}(u)=\{J_\mathcal G(u)\}\) 对所有 \(u\in W\)，便把全部轨道与模授予完整 PPA；只在所有球初值的可达输入上逐纤维核同一性也足够。若同球全部实际输出另满足 \(d_{k+1}\le Kd_k^\nu\)、\(K>0,\nu>1\)，缩 \(\varepsilon\) 使 \(K^{1/(\nu-1)}\varepsilon<1\)，则有 SS-B5 的统一超几何尾与 SS-T3 的 \(\alpha=\log\nu/\log(\nu/\gamma)\) 两点模。
- **Dependencies / Evidence**：[SS-B1–B5 自足推导](research/canonical/solution_selection_rates.md#ss-rleb-ball) 从 [C02-v2 的 R01/R02 自足证明](research/rleb_ppa.md#r02-proof) 取同一局部图块及严格留域，再以 [SS-T1–T3](research/canonical/solution_selection_rates.md#ss-transfer) 的共同尾传递；SS1 来源 §1 Corollary 1 的 105–171 行是重写线索。
- **Counterevidence / Objections / Scope**：逐初值尾常数不足以得同球极限模；只在初值球上检查完整纤维相等不足以保证漂移后的轨道。闭完整 \(F(y)=\{y,-y\}\) 与对角图块显示完整 \(J_F(0)\) 可含远支。增长条件仅在真实输出与同一留域下提供附加速率，不蕴含无条件完整 PPA 或总体类别比较。

<a id="c137"></a>
## C137-v1 / SS-GEOMETRIC-CAP · 完整二支图的几何尾与证书分层

- **Status**：`derived-checked`，范围为本对象的完整纤维反演、全对局部模、真 EB、固定兼容半径及共同几何尾；§3 的同图配对下界另立 C138，外部原创性未审。
- **Exact Statement / Objects / Domain / Quantifiers**：在 \(E=\mathbb R^3,\lambda=1\) 固定 [GC-1](research/canonical/selection_geometric_cap.md#gc-object) 的完整闭半代数二支关系；\(S=\mathbb R^2\times\{0\}\)，完整 \(J_F=T\) 在全部输入上唯一且由 (GC-2) 给出。对每个 \(R>0\)，同一完整图在输入对尺度 \(R\) 满足 \(\mathrm{RL}(1,1/2,L_R;R)\)，\(L_R=2\sqrt2+3\sqrt R/2\)；半阶最大、渐近最佳常数为 \(2\sqrt2\)，不声称每个固定 \(R\) 的 \(L_R\) 最小。完整真残差有 \(d(u,S)\le r_F(u)^2/4\)，系数渐近最优。固定 \(0<R<[2(4-2\sqrt2)/5]^2\) 和 \(\bar t\ge(R+L_R\sqrt R)/2\) 后，\(\psi(t)=t^2/4\) 可在 \([0,\bar t]\) 调用，直接兼容常数 \(\kappa_R=(\sqrt R+L_R)^2/16<1\)；全部输入轨道仍直接满足 \(d(Tx,S)=d(x,S)/4\)，每个 \(|r_0|\le R,k\ge0\) 具有 (GC-8) 的共同点尾，故 SS-T2 可取 \(\sigma=1/2,\beta=1\) 的上界。
- **Dependencies / Evidence**：[完整三段反演、全对图与尾界的逐式证明](research/canonical/selection_geometric_cap.md#gc-object)；GC-3 的全对反射模经 GC-3a 给同一完整 \(T\) 的 \(H_R=(\sqrt R+L_R)/2\) 单步半阶模，和显式共同尾**合取**后才调用 SS-TRANSFER。C02-v2 只用于另一个固定小半径的严格证书链；实际轨道率由显式 \(T\) 单独算得。来源 SS1 `research_note.md` §2 定理 2 的 181–293 行只作定位。
- **Counterevidence / Objections / Scope**：负输入选中残差较大一支，EB 必须用全部输出纤维的最小值；\(\kappa_R\) 与实际 \(1/4\) 不等，固定半径不受 \(R\downarrow0\) 的极限替代。本版本的共同尾只给上界；同模型配对锐阶另立 [C138](#c138)，§5.2 应用或全部参数族不纳入。

<a id="c138"></a>
## C138-v1 / SS-GEOMETRIC-SHARP · 几何 cap 图极限选择的匹配劣化

- **Status**：`derived-checked`，仅对显示的同一完整关系和同一配对族的首次切换证明；不判文献原创性。
- **Exact Statement / Objects / Domain / Quantifiers**：固定 C137 的完整 \(F\) 和全域唯一 \(T=J_F\)。对**每个固定** \(0<r_0<1\)，比较 \(x_0=(0,0,r_0)\)、\(x_\varepsilon=(0,\varepsilon,r_0)\)。存在仅依赖 \(r_0\) 的 \(c,C,\varepsilon_0>0\)，使全部 \(0<\varepsilon<\varepsilon_0\) 的完整轨道极限满足 \(c\log\log(1/\varepsilon)/\log(1/\varepsilon)\le\|\Pi(x_\varepsilon)-\Pi(x_0)\|\le C\log\log(1/\varepsilon)/\log(1/\varepsilon)\)。故在此配对处没有任何正阶两点 Hölder 模；它匹配 C137/SS-T2 的 \(\beta=1\) 上阶。若称这是同一个 RLEB 固定半径证书**内**的见证，另选 \(0<r_0\le R<[2(4-2\sqrt2)/5]^2\)；一般 \(r_0<1\) 的动力结论不要求该半径。
- **Dependencies / Evidence**：[GS-1–6 首次切换和精确饱和尾](research/canonical/selection_geometric_sharpness.md#gs-sharp) 从 C137 的同一完整 \(T\) 逐步重建，并保持 \(t2^{-N}=\Theta(N)\) 的两侧门；SS1 来源 §3 定理 3 的 294–358 行只是线索。快速独立逆向审查的范围及异议见本轮接收记录。
- **Counterevidence / Objections / Scope**：只声称匹配阶，不声称归一化比值收敛；不能把 \(r_0\) 随 \(\varepsilon\) 改变还沿用同一常数，也不把 C115/C116 的 Q 二次坏选择当作此下界证明。任意 \(\gamma,q\) 几何族另见 C139；§5.2 与全球优先权不由本条证明。

<a id="c139"></a>
## C139-v1 / SS-PARAMETER-FAMILY · 任意幂指数的完整二支几何尾族

- **Status**：`derived-checked`，仅对固定 \(0<\gamma,q<1\)、\(A,B>0\) 的显示关系、全对证书、严格半径及指定配对的双边阶；文献先行性未核。
- **Exact Statement / Objects / Domain / Quantifiers**：在 Euclidean \(\mathbb R^3,\lambda=1\)，[PF-1](research/canonical/selection_parameter_family.md#pf-object) 定义的完整闭二支 \(F\) 有 \(S=\mathbb R^2\times\{0\}\)，且**每个**输入的完整近端单值为 \(T(z,p,r)=(z+A|r|^\gamma,p+B\min\{p_+,|r|\}^\gamma,q|r|)\)。任意固定 \(R>0\) 的全对输入尺度证书为 \(L_R=2\sqrt{A^2+B^2}+(1+2q)R^{1-\gamma}\)，渐近最佳系数为 \(2\sqrt{A^2+B^2}\)；完整真残差给 \(d(u,S)\le q(r_F(u)/A)^{1/\gamma}\)。若另取 \(B/A<\sqrt{q^{-2\gamma}-1}\)、固定 \(R^{1-\gamma}<[Aq^{-\gamma}-\sqrt{A^2+B^2}]/(1+q)\) 并保证 gauge 评价域，则直接兼容 \(\kappa_R<1\)。全部 \(|r_0|\le R\) 初值有共同 \(q^{\gamma k}\) 点尾。对固定 \(0<r_0<1\) 的 \((0,0,r_0),(0,\varepsilon,r_0)\)，极限差为 \(\Theta[(\log\log(1/\varepsilon)/\log(1/\varepsilon))^\beta]\)，\(\beta=\gamma\log(1/q)/\log(1/\gamma)\)；若同证书内调用，另选 \(r_0\le R\) 及上述严格门。
- **Dependencies / Evidence**：[PF-1–12 自足推导](research/canonical/selection_parameter_family.md#pf-object) 独立重算完整纤维、真残差、同一参数的兼容与首次切换；快速独立逆向核参数范围与不等式。C137/C138 恰为 \(\gamma=1/2,q=1/4,A=B=1\) 的特例；原 SS1 359–448 行只作定位。
- **Counterevidence / Objections / Scope**：\(q\) 是实际法向率，\(\kappa_R\) 是更保守的证书率；本条不证明把证书率固定等于 \(q\) 的更窄类锐，也不证明每个固定 \(R\) 的 \(L_R\) 最小。图半代数只在有理 \(\gamma\) 这里被声明；§5.2 的不同三角动力学充分条件另见 C140，另一超线性参数族另立 C141，已按 SF-1–12 的范围独立接收；外部原创性仍未审。

<a id="c140"></a>
## C140-v1 / SS-TANGENTIAL-DECAY · 衰减切向敏感度的混合稳定性

- **Status**：`derived-checked`，仅对指定的全切向域三角动力学和一致常数；原生完整近端表示及外部先行性未核。
- **Exact Statement / Objects / Domain / Quantifiers**：固定 \(m\ge1,0<R<\infty,0<q<1,C,H,\eta>0,0<\gamma\le1\)，令 \(T(a,r)=(a+B(a,r),qr)\) 在 \(\mathbb R^m\times[0,R]\) 上，\(B(a,0)=0\)，对**每个** \(a,b,r,s\) 有 \(\|B(a,r)-B(b,r)\|\le Cr^\eta\|a-b\|\) 与 \(\|B(a,r)-B(a,s)\|\le H|r-s|^\gamma\)。全部轨道有限长，极限 \(\Pi(a,r)=(\Pi_a(a,r),0)\)；同球共同点尾由 (TC-3) 控制，且 \(\|\Pi_a(a,r)-\Pi_a(b,s)\|\le e^{CR^\eta/(1-q^\eta)}[\|a-b\|+H|r-s|^\gamma/(1-q^\gamma)]\)。在有界输入对尺度 \(D\) 上才可合并为纯 \(\gamma\)-Hölder；\(\gamma=1\) 时全局 Lipschitz。
- **Dependencies / Evidence**：[TC-1–5 离散乘积及统一尾证明](research/canonical/selection_tangential_condition.md#tc-proof)；来源 SS1 §5.2 608–641 行只作定位，快速独立审查核指数与常数。[TC 反向边界](research/canonical/selection_tangential_condition.md#tc-boundary) 证明 C139 的尖点切向增量对固定正法向不能满足所需 Lipschitz 门，C137 是特例。
- **Counterevidence / Objections / Scope**：\(\gamma<1\) 时 \(\Pi_a(a,0)=a\) 阻止无界全域上的纯 \(\gamma\)-Hölder；切向子域版本须另证轨道留域。C137/C139 缺此**充分**门不说明别的条件不能给好选择，也不认证一般曲面、耦合法向或原始签名 Schur 图块的稳定性。

<a id="c141"></a>
## C141-v1 / SS-SUPERLINEAR-FAMILY · 任意超线性法向尾的完整二支图

- **Status**：`derived-checked`，仅限 SF-1–12 固定参数完整关系、图块证书与显示的共同尾及配对指数；[10/05 可追溯空白复读](research/audit/BLIND_RECEIPT_2026-10-05.md)重建了完整纤维、最小真残差、尺度/半径、首次切换和 overshoot，未发现受检证明的致命异议。旧有“两轮”审查的逐项记录未随仓库保存，不能据此扩大受检范围。外部先行性、其它原生关系的纤维桥及全库审查仍未核。
- **Exact Statement / Objects / Domain / Quantifiers**：Euclidean \(\mathbb R^3\)、\(\lambda=1\)、固定 \(0<\gamma<1,\nu>1,A,B>0\)。[SF-1](research/canonical/selection_superlinear_family.md#sf-object) 给完整闭二支关系，零集 \(S=\mathbb R^2\times\{0\}\)，对**每个**输入有完整单值 \(J_F=T\) 如 SF-2。对固定 \(0<R_0<1,0<D<\infty\)，完整输出 collar \(0\le y\le R_0^\nu\) 的任意图点对若输入对距 \(\le D\)，有 \(\mathrm{RL}(1,\gamma,L_{R_0,D};D)\) 的 SF-3 证书；全图真实残差给 \(d(u,S)\le(r_F(u)/A)^{\nu/\gamma}\)。存在仅依赖固定参数与 \(R_0\) 的充分小 \(0<R\le R_0\)，使全域 gauge、同图零锚、完整覆盖和 SF-5 的 \(\kappa_R<1\) 同时成立。对全部 \(|r_0|\le R_0\) 有共同 \(Me^{-c\nu^k}\) 点尾；每个 \(0<|r_0|<1\) 的逐轨道点误差满足 SF-7 的确切 Q-\(\nu\) 比值。对每个固定 \(0<r_0<1\) 的 \((0,0,r_0),(0,\varepsilon,r_0)\)，当 \(\varepsilon\downarrow0\) 时，极限差夹在两个 \(e^{-c(\log(1/\varepsilon))^\alpha}\) 型界之间，\(\alpha=\log\nu/\log(\nu/\gamma)\)。若要把配对放在**同一个**严格证书内，另选 \(r_0\le R\)；有理 \(\gamma,\nu\) 才声明半代数。
- **Definitions / Dependencies / Evidence**：[SF-1–12 的完整反演、全部图值最小残差、兼容、共同尾及双侧首次切换](research/canonical/selection_superlinear_family.md#sf-object)；C02-v2 只用于已经另外核过的固定严格证书，C08/SS-TRANSFER 只传共同尾上界，配对下界在本页独立重算。\(\nu=2,\gamma=1/2,A=B=1\) 给 C115/C116 的同图特例。SS1 修订包 `research_note.md` 557–582 行仅为来源定位。
- **Counterevidence / Objections / Scope / Related Files**：\(\kappa_R\) 不是实际法向率；共同尾与 Q-\(\nu\) 比值的统一起点不能混写。SF-11 分开估计 overshoot \(p_N\) 与饱和尾，不把前者误估为 \(O(r_N^\gamma)\)。本条不覆盖 \(|r_0|\ge1\) 的收敛，也不转移到任意原生多值方程；外部先行性未核。来源去向见 [逐单元表](research/audit/UNIT_DISPOSITIONS.tsv)。

<a id="c142"></a>
## C142-v1 / OS-COMPACT-BARRIER · 紧图不可能是极大单调完整图

- **Status**：`derived-checked`；显式加点证明的独立空白复读范围见[10/05 接收记录](research/audit/BLIND_RECEIPT_2026-10-05.md)，旧有审查的逐项记录未随仓库保存。
- **Exact Statement / Objects / Domain / Quantifiers**：对任意**非零实 Hilbert 空间** \(H\) 和任意非空紧集 \(G\subset H\times H\)，\(G\) 不是极大单调关系的完整图；若它单调，存在与其中全部图点构成严格正内积的一个新图点，故可真单调扩张。特别地，任意非空紧 \(K\subset H\)、连续 \(U:K\to K\)、\(\lambda>0\) 从 (OS3) 定义的完整 \(F_{U,K}\) 不是极大单调，无需 C132 的 \(S\)、步界或 gauge 前提。
- **Definitions / Dependencies / Evidence**：[OS-COMPACT-BARRIER 的 (OS6a)](research/operator_space.md#os-compact-barrier) 从两个坐标的一致界直接构造 \(u=(a+1)e,v=te\)，对任意图点严格满足单调加点不等式。C132 的 (OS3) 给出应用所需紧图；证明不导入 Minty 满值定理，也不将 C132 的 EB 误当成单调性。
- **Counterevidence / Objections / Scope / Related Files**：零维空间不在量词内；若 \(G\) 不单调，结论更直接。只排除**紧图本身**充当极大单调关系，不排除一个更大的共同母空间同时容纳紧图及非紧极大单调图，也不排除加点延拓；一旦加点，完整近端和真最小残差须重核。见 [F41](FAILED_ROUTES.md#f41)；不从此推出 RLEB/LT/极大单调的总体规模比较。

<a id="c143"></a>
## C143-v1 / CM-NO-POWER · 紧可数模型的快率与所有正幂 EB 失败

- **Status**：`derived-checked`；限定于下述同一完整对象，规范逐式重构和独立有理证书复核；不认证来源整篇或新颖性。
- **Exact Statement / Objects / Domain / Quantifiers**：[B5–B6](research/topics/random_markov/compact_residual_boundaries.md#crb-object) 固定紧可数实状态集、每块四点、明确映射 T 与恒等/主动概率 7/8、1/8；不变律集遍历全部平稳律，Ψ 使用全部不变目标和每对边缘的完整平方成本最优计划、同一个噪声。对每个输入律 μ，原 Ψ 恰以不变律集为零集并有严格一般 gauge；d(μP)²≤(3125/3267)d(μ)²。同一显式 Πμ=(T#μ+T#²μ)/2 是极限，统一 C、r₀=√(7/8) 对全部 μ、全部 k 给相对几何尾及律空间有限长度。与此同时，对每个 q>0、K≥0、r>0，在 δ₀ 的 r 球内都有同一系统的 ν 使 d(ν)>KΨ(ν)^q。
- **Definitions / Dependencies / Evidence**：[B13–B20 全域运输证书](research/topics/random_markov/compact_residual_boundaries.md#crb-global-transport)、[B21 exact-zero](research/topics/random_markov/compact_residual_boundaries.md#crb-exact-zero)、[B22–B24 全律统一率](research/topics/random_markov/compact_residual_boundaries.md#crb-rate)、[B25–B28 同序列发散](research/topics/random_markov/compact_residual_boundaries.md#crb-no-power)。来源 CM-M Lemma 3/Theorem 4 仅作溯源，不以脚本 PASS 代替证明。
- **Counterevidence / Scope**：不排除一般 gauge、不反驳固定有限状态 C15、不宣称样本路径有限长度或常数锐。B29–B30 另在完整相对状态邻域上固定有效 almost-firm 参数，只排除其指定严格兼容公式，不排除其它速率证明；对应 CM-M Corollary 5。

<a id="c144"></a>
## C144-v1 / CM-FALSE-ZERO · 原同步 OT 残差的投影假零

- **Status**：`derived-checked`；仅限下述完整正方形对象与原始最优计划域，两个锚点和目标距离已逐式重构。
- **Exact Statement / Objects / Domain / Quantifiers**：G=[0,1]²，T_j(x,y)=(x,j)，每步独立公平 j∈{0,1}。全部不变律为 ν⊗β，β=(δ₀+δ₁)/2；任意 μ 一步平稳，原 Ψ(μ)=W₂(μ_y,β)，其零集 ZΨ 是所有第二边缘 β 的律，且 d_W₂(μ,ZΨ)=Ψ(μ)。对每个 0<t<1/2，μ_t=[δ_(1/2−t,0)+δ_(1/2+t,1)]/2 趋于 π̄=δ_(1/2)⊗β，Ψ(μ_t)=0 而 d_W₂(μ_t,全部不变律)=W₂(μ_t,π̄)=t>0。
- **Definitions / Dependencies / Evidence**：[B31 完整定义及最优提升](research/topics/random_markov/compact_residual_boundaries.md#crb-false-zero-object)、[B32–B33 所有不变目标的下界](research/topics/random_markov/compact_residual_boundaries.md#crb-false-zero-witness)。最近锚 π̄ 和实际极限 μ_tP 各有合法输入最优零残差计划；同共同噪声复合及本文明确定义的逐步位移代价仍为零。来源 CM-M Theorem 2，仅作溯源。
- **Counterevidence / Scope**：任何零处取零的局部不变集 gauge 都失败；到 ZΨ 的线性界却以系数 1 成立。此对象是原始 OT 残差假零，与 C71 删除输入最优约束后的假零不同；不改变条件刷新残差或原算子 r_F。

<a id="c145"></a>
## C145-v1 / BIT-ENVELOPE · 非均匀单 bit 的最小非降模与精确律长度

- **Status**：`derived-checked`；BIT1–18 从同一标量核独立重构；核心可测实现、原子阈值强对偶、端点和精确步长已有另一路逐式复核，最终空白接收的实际范围另记。
- **Exact Statement / Objects / Domain / Quantifiers**：标准 Borel 守恒变量 \(u\) 的固定概率边缘 \(\nu\)，可测 \(0<a(u)\le1\)、\(0<b(u)<1\)。以概率 \(a(u)\) 重抽目标 Bernoulli\((b(u))\)，否则保留 bit；全部条件律 \(\mu_r(du,dx)=\nu(du)\operatorname{Bern}(r(u))(dx)\)，\(r:U\to[0,1]\) 可测，以保持 \(u\) 的 \(\mathsf W_\nu\) 比较。\(h=|r-b|\)、\(M=\max(b,1-b)\)、\(E^2=\int h\)、\(\mathcal R^2=\int ah\)。全律最小非降模恰为 \(\phi(t)^2=\sup_{0\le h\le M,\int ah\le t^2}\int h=\inf_{\ell\ge0}[\ell t^2+\int M(1-\ell a)_+]\)，原问题取得，\(\phi(0)=0\) 且原点连续，最终饱和。对每个初律及 \(k\ge0\)，law-step 平方恰为 \(\mathcal R_k^2=E_k^2-E_{k+1}^2=\int a(1-a)^kh\)；精确律长度为该量平方根的级数，允许∞。全初律最大绝对误差平方为 \(\sup_\mu E(\mu P^k)^2=\int M(1-a)^k\to0\)。
- **Definitions / Dependencies / Evidence**：[BIT1–18 独立正文](research/topics/random_markov/one_bit_envelope.md#bit-object) 给全幅度可测实现、有限测度分位与原子填充对偶、全部初律的精确更新，另给 \(a(u)=u^p\) 的饱和幂模与长度阈值 \(p<1\)，以及 \(a(u)=e^{-1/u}\) 的每个局部正幂 EB 失败；公平 bit 的指定补空间谱身份与最小有界余项也独立证明。现存 CM-M Theorem 7 只作来源，不扩写 C129/C130 身份。
- **Counterevidence / Scope**：\(t=0\) 对偶 inf 未必在有限乘子取得；\(\phi\) 不是全局严格增 gauge。绝对共同尾不等于统一相对几何率；律长度不等于样本路径长度。此条件残差的精确能量等式不移植到多 bit、Gaussian 或原同步 \(\Psi\)。原生连续随机映射实现、弱 Poincaré 文献对照与新颖性另核。


<a id="c146"></a>
## C146-v1 / AGM-GRAPH · 同一 AGM 编码的完整纤维与锐真残差

- **Status**：`derived-checked`，限本页直接完整反演与残差证明；不判先行性。
- **Exact Statement / Objects / Domain / Quantifiers**：欧氏 R²、λ=1，P=[0,∞)²，D={(s,t):s≥t≥0}；G(a,b)=((a+b)/2,√ab)。完整 F=G⁻¹−I 在 D 给 (AGM2) 全部两值、域外空。图闭且半代数，零集 S={(h,h):h≥0}，完整自然输入域恰 P，J_F(p)={G(p)} 对每个 p∈P、域外空。每个 u=(s,t)∈D 的完整真残差为 (AGM5)，d(u,S)≤r_F(u)/√2，系数全域最优且轴上取等。
- **Dependencies / Evidence**：[AGM1–6 逐项证明](research/topics/examples/arithmetic_geometric_mean.md#agm-graph)；关系恒等式直接证明，BMW 只作标准身份的已核文献接口。
- **Objections / Scope**：输入 P 与输出 D 不同，不授予整个 R² 满输入；空纤维不以0·∞处理。绝对值延拓是另一完整关系。

<a id="c147"></a>
## C147-v1 / AGM-SELECTION · 共同几何尾与轴处非任意 Hölder 极限

- **Status**：`derived-checked`，AGM7–16 的直接递推、完整路径及多项式证明；精确渐近常数另以已核 Brent 公式为外部前件。
- **Exact Statement / Objects / Domain / Quantifiers**：对每个固定 R>0，C146 的 G 在 W_R=[0,R]² 自映射且完整路径唯一。全部 p∈W_R,n≥0 有 ‖Gⁿp−Π(p)‖≤|p₁−p₂|2⁻ⁿ；Π=(M,M) 为连续回缩，单步半阶安全系数 H_R=√(3R/√2)。M(1,ε)=Θ(1/log(1/ε)) 由 AGM10–11 直接证明；每个固定 0<c<R 的 (c,0) 处 Π 无任何正阶 Hölder 模，任一相对邻域限制不半代数。固定正下坐标 b₀>0 时实际点误差 eₙ₊₁≤eₙ²/(4b₀)，系数不跨轴统一；轴轨道恰 (c2⁻ⁿ,0)。若另调用 Brent 1976 印刷245–246页 (4.16)–(4.18)，则 M(1,ε)∼π/[2log(1/ε)]。
- **Dependencies / Evidence**：[AGM7–16](research/topics/examples/arithmetic_geometric_mean.md#agm-selection) 的差递推、有限乘积界与非零多项式首项；[可选 Brent 接口](research/LITERATURE.md#lit-brent-1976)。
- **Objections / Scope**：同窗共同几何尾不等于共同超几何尾，正初值Q二次不可授予坏参考轴；有界输入位置窗不是仅输入对距窗。Cox指定Th1.1及正数门已核；本条闭轴和坏模由本页直接证明。

<a id="c148"></a>
## C148-v1 / AGM-COMPATIBILITY · 完整直接编码的严格兼容障碍

- **Status**：`derived-checked`，同窗反射下界、实际输出真EB与非减gauge的直接反证。
- **Exact Statement / Objects / Domain / Quantifiers**：固定 C146 同一完整关系及每个 R>0 的 W_R，C=2G−I。任意固定 0<c<R，全部充分小 δ>0 的同窗输入 (c,δ),(c,0) 强制 ω(δ)≥√(cδ)。任何在全部实际输出上提供真EB的非减 ψ:[0,η)→[0,∞) 满足 ψ(h)≥h/√2（0<h<min(η,R/2)）。每当兼容求值有定义，ψ((δ+ω(δ))/2)/δ≥√c/(2√2√δ)→∞；否则已缺求值域。因此不存在同窗全对模与该真EB gauge满足任何固定 κ<1 的小尺度直接兼容。
- **Dependencies / Evidence**：[AGM17–21](research/topics/examples/arithmetic_geometric_mean.md#agm-compatibility)；反射半阶确实可用，否定不是缺一个上界。失败路线 [F42](FAILED_ROUTES.md#f42)。
- **Objections / Scope**：只排除此对象此窗的直接编码；不排除换变量、提升、新关系或不含轴的另一窗。C147动力结果不经严格兼容推得。

<a id="c149"></a>
## C149-v1 / ST-LIPSCHITZ · 共同增量的 Hölder 极限与辅助迭代接口

- **Status**：`derived-checked`，ST1–6规范证明；两篇已核先例和本页去有界性推导分开。
- **Exact Statement / Objects / Domain / Quantifiers**：非空完备度量空间 X，k>1 的全域 k-Lipschitz 自映射 L，c>0、0<ρ<1；每个 x,n≥0 有 d(Lⁿ⁺¹x,Lⁿx)≤cρⁿ。全部轨道极限 R_L 是到Fix L的连续回缩，尾≤cρⁿ/(1−ρ)；0<δ=d(x,y)<1 时 d(R_Lx,R_Ly)≤[1+2c/(ρ(1−ρ))]δ^θ，θ=log(1/ρ)/(log k+log(1/ρ))。有界X另得全域幂界。辅助版本在完备有界X固定连续T、p>1的p-Lipschitz u、0<A<1、B>0及全部x的ST5；只沿uⁿ收敛，给到FixT=Fixu的回缩及θ=log(1/A)/(log p+log(1/A))。
- **Dependencies / Evidence**：[ST1–6](research/canonical/selection_truncation_prior_tools.md#st-lipschitz) 的有限前缀加两条尾与floor估计；[一手先例](research/LITERATURE.md#lit-common-tail) 的准确版本/辅助对象。
- **Objections / Scope**：辅助u不是T；有界空间先例不被冒称无界原定理。BL00原命题及全球先行性未核；Hölder单步的非幂包络另由C08/SS-TRANSFER承担。

<a id="c150"></a>
## C150-v1 / GX053-GEOMETRY · 负平方的图缺陷、扩图与端点目标

- **Status**：`derived-checked`，NS7–10直接计算；历史Spingarn命名不纳入。
- **Exact Statement / Objects / Domain / Quantifiers**：完整F(x)=−x²在[0,1/2]，域外空。非负hypo锐缺陷1，无有限cohypo；打印的锚/双移动一阶商趋0。NS8给真包含本图的全域1-hypo图，故原图不是该明定类别的极大图。0<λ<1的非负LT锐τ=λ/(1−λ)²，λ≥1无有限τ。固定目标(1/2,−1/4)在输入窗[1/2−η,1/2]、0<η≤1/2的MSR/SMSR锐线性系数1/(1−η)，缩窗下确界1但固定非退化窗不取1；最大固定目标幂1。双侧目标正幂MR/SMR皆因空纤维失败。
- **Dependencies / Evidence**：[图几何](research/topics/examples/bounded_negative_square.md#bns-geometry)、[端点目标](research/topics/examples/bounded_negative_square.md#bns-endpoint)；C100/C101原身份不扩大。
- **Objections / Scope**：固定端点目标不是零目标；缩窗模不当作固定窗系数。普通非单调与1-hypo可扩性分别证明。

<a id="c151"></a>
## C151-v1 / GX054-GEOMETRY · 负三次的全图缺陷与非零逆稳定

- **Status**：`derived-checked`，NC5–9完整纤维及局部目标证明。
- **Exact Statement / Objects / Domain / Quantifiers**：完整全域F=−x³无有限全图hypo/cohypo；每个M>0的[−M,M]图块hypo锐3M²，任意零邻域无有限cohypo。每个λ>0完整J(p)恰三次方程全部实根，自然输入全R；完整碰撞排除有限LT。3λM²<1时图块τ锐3λM²/(1−3λM²)²。每个x₀≠0,y₀=−x₀³，完整逆G=−∛y在不含零的目标窗Vη=[y₀−η,y₀+η]、0<η<|y₀|，锐Lipschitz系数Kη=1/[3(|y₀|−η)^(2/3)]；全部x∈Uη=G(Vη)、y∈Vη给MR/SMR，缩窗模1/(3x₀²)。
- **Dependencies / Evidence**：[NC5–7](research/topics/examples/negative_cubic_branch.md#nc-geometry)、[NC8–9](research/topics/examples/negative_cubic_branch.md#nc-nonzero)；C106/C107零点与图块路径另保留。
- **Objections / Scope**：全图、图块和非零局部目标不混同；完整J非空不推出单值。

<a id="c152"></a>
## C152-v1 / GX058-ZERO · 斜旋转法锥的真零残差与四种局部模

- **Status**：`derived-checked`，SB10–11完整法向纤维证明。
- **Exact Statement / Objects / Domain / Quantifiers**：C98/C124同一完整F=K+N_B，零集{0}；每个x∈B有r_F(x)=‖x‖=d(x,{0})，固定零目标全域MSR/SMSR锐系数1。对任意0<ε<1的共同窗‖x‖,‖y‖<ε，完整F(x)={Kx}、F⁻¹(y)={−Ky}，‖x+Ky‖=‖Kx−y‖，MR/SMR/MSR/SMSR局部锐系数均1。每个λ>0的signed及非负LT锐系数0。完整图非线性关系，因其输入投影B不是线性子空间。
- **Dependencies / Evidence**：[SB10–11](research/topics/examples/skew_ball_inverse.md#sb-zero)；边界法向配对的最小范数直接计算。
- **Objections / Scope**：C99非零边界目标的半阶稳定不被原点线性模覆盖；τ=0不证明正强模或正cocoercivity。

<a id="c153"></a>
## C153-v1 / GX059-UPSTREAM · 对角值域与有限截断的属性边界

- **Status**：`derived-checked`，GP3–4及显式有限块计算。
- **Exact Statement / Objects / Domain / Quantifiers**：实ℓ²完整D(xₙ)=(xₙ/n)，ranD={y∈ℓ²:(nyₙ)∈ℓ²}稠密真且非闭；cocoercivity锐1并rectangular。它不继承C102完整F=D+B的非rectangular性。截取F前K二坐标块：强单调锐1/(2K)、‖F^(K)‖=3/2、逆锐1且rectangular，安全正cocoercivity2/(9K)；无维数统一正强模。有限D截断满射。
- **Dependencies / Evidence**：[GP3–4](research/topics/examples/gx059_065_property_completion.md#gxp-diagonal) 完成平方及块奇异值。
- **Objections / Scope**：D的非闭值域不是D+B的值域；有限维证书不恢复无限维正强模。

<a id="c154"></a>
## C154-v1 / GX059–063-DEFECTS · 非负缺陷与 signed τ 分型

- **Status**：`derived-checked`，同一完整对象的单调配对与锐极限。
- **Exact Statement / Objects / Domain / Quantifiers**：GX059 D+B、GX060 V、GX061 V*的非负hypo缺陷0；每个固定λ>0的signed τ下确界亦0，前者由高块极限，后两者由零均值非零方向。平面旋转Qθ的非负hypo缺陷max(0,−cosθ)；GX062/063两角signed τ<0但非负τ=0，原C122/C123锐式不改变。
- **Dependencies / Evidence**：[非负缺陷](research/topics/examples/gx059_065_property_completion.md#gxp-nonnegative-defects) 与已有完整图证明。
- **Objections / Scope**：非负缺陷0不否定正强单调，signed τ和非负violation不得互换。

<a id="c155"></a>
## C155-v1 / GX064-COMPLETION · 正值正弦的VI类、全纤维与普通SMR

- **Status**：`derived-checked`，GP5–7及类型/空纤维证明。
- **Exact Statement / Objects / Domain / Quantifiers**：完整F=2+sinx在R按PD-GEOMETRY的VI点对定义pseudo且quasi而非普通单调。GP5给每个v∈[1,3]的全部周期逆纤维，域外空。非负hypo锐1、无有限cohypo；0<λ<1的τ锐λ/(1−λ)²。cos x̄≠0时完整局部逆在同一个U中单值且所有附近目标可达，ordinary SMR缩窗模1/|cos x̄|。目标3的固定半阶与双側目标空纤维/下侧两支失败仍按C82。
- **Dependencies / Evidence**：[完整纤维与VI](research/topics/examples/gx059_065_property_completion.md#gxp-sine-inverse)、[缺陷](research/topics/examples/gx059_065_property_completion.md#gxp-sine-hypo)、[局部逆](research/topics/examples/gx059_065_property_completion.md#gxp-sine-regular-points)。
- **Objections / Scope**：原算子目标与Minty临界输入不同；零集为空，不能新增零集PPA结论。

<a id="c156"></a>
## C156-v1 / GX065-COMPLETION · 有界平方的VI分离及亚临界完整近端

- **Status**：`derived-checked`，GP8–11直接全部解与符号计算。
- **Exact Statement / Objects / Domain / Quantifiers**：完整F=x²在[−1,1]、域外空，VI类quasi而非pseudo；GP8给全部原纤维，非负hypo锐2且无有限cohypo。0<λ<1/2时完整自然输入域[λ−1,λ+1]，J恰GP9显示加号根分支，τ锐2λ/(1−2λ)²；域外无输出。0<|x̄|<1时ordinary SMR缩窗模1/(2|x̄|)。零目标的固定半阶、负目标空逆像及两侧路径边界不改变C84。
- **Dependencies / Evidence**：[GP8](research/topics/examples/gx059_065_property_completion.md#gxp-square-inverse)、[GP9–10](research/topics/examples/gx059_065_property_completion.md#gxp-square-subcritical)、[GP11](research/topics/examples/gx059_065_property_completion.md#gxp-square-regular-points)。
- **Objections / Scope**：非零参考点须内点，域端点不获得双侧目标coverage；完整有界图不可当全实线映射。

<a id="c157"></a>
## C157-v1 / SELECTION-INTERFACE-BOUNDARIES · 锚、集合距离与选择模

- **Status**：`derived-checked`，两个完整自映射的直接证明。
- **Exact Statement / Objects / Domain / Quantifiers**：实线有理点x/2、无理点0的完整单值T满足零点锚averaged和全域线性步残差EB，全部轨道趋零，但任意0邻域不满足任何正阶全对Hölder单步模。实平面T(x,0)=(x,0)、T(x,y)=(sgn y,0)（y≠0），在U=[−1,1]²留域；FixT=R×{0}，集合距离一步归零、残差EB系数1、T²=T，第一步起共同点尾零，极限选择Π=T却在原点不连续。
- **Dependencies / Evidence**：[SL完整见证](research/canonical/selection_literature_boundaries.md#sl-witnesses)。外部锚/Th4对象边界在同页，直接证明不依赖文献证明。
- **Objections / Scope**：只证接口不蕴含；没有把见证编码成完整PPA，不认证SS1同图RL或严格兼容，更不反驳SS-TRANSFER的全对前提。

<a id="c158"></a>
## C158-v1 / QUASI-MEAN-TAIL-BOUNDARY · 安全共同尾与精确式阻断

- **Status**：`derived-checked`；P16精确印刷公式身份另为`primary-checked`。
- **Exact Statement / Objects / Domain / Quantifiers**：固定K>0、正整数k≥1、共同S_K(I)生成元和初始直径上界R<∞，SL3的指数直径半减与局部平方递推给同一初值类共同实际点尾A exp(−c2^n)；常数依赖冻结的K/R/k，不要求输入位置有界。合法f1=t,f2=exp t、K=1的直径递推log cosh(d/2)在固定N、小d处，解析阻断P16 v1 Th2/正式Th3.3的分母e^{KD}−1精确上界及v1 Th3相应精确近似式。
- **Dependencies / Evidence**：[SL3–SL5及解析证书](research/canonical/selection_literature_boundaries.md#sl-p16)；P16版本/印页在LITERATURE。
- **Objections / Scope**：不否定不变表示F=φ∘M，也不否定安全定性共同尾；AGM轴边界不能冻结K。刊本逐式对应以文献卡实际核得状态为准。

<a id="c159"></a>
## C159-v1 / GD-BOUNDARY · 同 gauge 跨 Minty 坐标失败

- **Status**：`derived-checked`，GD-1–7 的完整显式计算。
- **Exact Statement / Objects / Domain / Quantifiers**：实标量、固定 λ=1，t₀=1/2、tₙ=2^(−2ⁿ)，ψ:[0,1/2)→[0,∞)取ψ(t)=tₙ² 对 tₙ≤t<tₙ₋₁、n≥1，ψ(0)=0。ψ 有限非减且 o(t)，完整紧图 Γ={(0,0)}∪{(−tₙ²,tₙ):n≥1} 的零集 {0}，所有有限真实残差点满足 |y|=ψ(r_F(y))。完整 resolvent 在 D={0}∪{tₙ−tₙ²:n≥1} 唯一；每个零点 graph germ 和每个有限 C 均有 |J_Fx|>Cψ(|x|)，而全 D 上 |J_Fx|≤ψ(2|x|)。ψ(2sₙ)/ψ(sₙ)→∞，sₙ=tₙ/2。
- **Dependencies / Evidence**：[完整 gauge、图和证明](research/canonical/gauge_dilation_boundary.md#gd-theorem)；带重标度正向门为 [IZ-GERM](research/canonical/isolated_zero_flatness.md#iz-germ)。补足最终 foundations §7.2 的阶梯见证。
- **Objections / Scope**：D 不含零点的输入邻域，不认证局部全输入 PPA；ψ 在正点不连续，不反驳额外要求正点连续 gauge 的版本。只证明固定同一 gauge 的失败，不否定重标度 gauge 或额外 dilation 控制。

<a id="c160"></a>
## C160-v1 / QA-TAIL-SELECTION · 正则拟算术均值的共同尾与选择界

- **Status**：`derived-checked`，QA1–13 自足证明；指定原文事实另为 `primary-checked`。
- **Exact Statement / Objects / Domain / Quantifiers**：开区间 I、k≥1、K>0、全部生成元 fᵢ∈C²(I)、fᵢ′处处非零、fᵢ″局部有界变差、|fᵢ″/fᵢ′|≤K；完整均值映射 T=(fᵢ⁻¹(k⁻¹∑ⱼfᵢ(xⱼ)))ᵢ。先固定 D>0 和 X_D={x∈Iᵏ:diam x≤D}；令 α=(3+7e)/3、0<ℓ<1/α、q=αℓ、N=max(0,ceil log₂[(e^(KD)−1)/(e^ℓ−1)])。全部 x∈X_D 的唯一对角极限 Π(x)=M(x)1 满足全部 n≥N 的 ‖Tⁿx−Πx‖∞≤diam Tⁿx≤(αK)⁻¹q^(2^(n−N))；全文给全部 n≥0 的共同 A exp(−b2ⁿ) 界。同一凸域的全部初值对满足 ‖Πx−Πy‖∞≤exp[2(e^(KD)−1)]‖x−y‖∞。实际点误差对全部n≥N仅授共同 Q二次上界 eₙ₊₁≤4αKeₙ²，不宣称逐轨道锐因子。
- **Dependencies / Evidence**：[QA-OBJECT](research/canonical/selection_quasi_arithmetic_boundary.md#qa-object)、[非负起步共同尾](research/canonical/selection_quasi_arithmetic_boundary.md#qa-uniform-tail)、[同域两初值界](research/canonical/selection_quasi_arithmetic_boundary.md#qa-selection)。直接 Jensen、Taylor 和全部导数乘积证明不依赖 P16 打印尾公式。原文版本与反例接口见 [规范一手接口](research/canonical/selection_primary_interfaces.md)。
- **Objections / Scope**：D=0 的对角族、K=0 的仿射族另行处理，均不代入 log0 或 1/K。AGM 只在固定正闭窗局部化，K=1/a 不移到含轴窗。未编码完整 PPA 关系或授予 RL、真实 EB、严格兼容与新颖性；任意连续 φ属于复合 φ∘M，不代表 M 可任意粗糙。

<a id="c161"></a>
## C161-v1 / CS-TRANSFER-LSC · 扩展实值函数的局部目标距离转移

- **Status**：`derived-checked`，自足证明及独立逐式复读。
- **Exact Statement / Objects / Domain / Quantifiers**：proper lsc f:ℝⁿ→(−∞,+∞]，x̄∈dom f；在 B_α(x̄) 有 f≥f(x̄)，且每个 y∈Γ∩B_ς(x̄) 有 f(y)≤f(x̄)，Γ=zer ∂f、∂ 为 limiting 次微分。指定 S⊂Γ 且包含所有局部极小点。任取 0<R<min(α,ς)，全部 x∈B_{R/4}(x̄) 有 d(x,S)=d(x,Γ)=d(x,{f≤f(x̄)})。以有限值 stationary 点上的实际二阶次导数定义 Θ₂，则 S=Θ₂ 可用。
- **Dependencies / Evidence**：[CS-TRANSFER-LSC](research/canonical/composite_subregularity.md#cs-transfer-lsc) 证明局部三个集合一致，再以共同点 x̄ 及球外距离隔离证明三个全局距离相等；局部极小的 regular Fermat 条件与非负差商直接写明。
- **Objections / Scope**：C34-v1 的有限连续身份保持不变；此较宽版本不赋予扩展实值复合链式规则、近端 coverage 或轨道结论。距离相等不需要三个集合闭或投影存在；用于后续投影时须另核闭性。外部先行性未核。

<a id="c162"></a>
## C162-v1 / CS-CLARKE · 两种 Clarke PSD 替代标准的反例

- **Status**：`derived-checked`，显式公式及独立逐式复读。
- **Exact Statement / Objects / Domain / Quantifiers**：实标量 a=11/10，g(0)=0、g(x)=x²(a+sin log|x|) 于 x≠0。g∈C^{1,1} 且零点强极小；∂_C g′(0)=[2a−√10,2a+√10] 同时含正负数，而每个 w 有 d²g(0|0)(w)=2(a−1)w²。−g 在零点严格极大，∂_C(−g)′(0) 仍含正数，实际二阶次导数为 −2(a+1)w²。
- **Dependencies / Evidence**：[CS-CLARKE](research/canonical/composite_subregularity.md#cs-clarke) 直接计算 g′、g″、全部相位聚值、导数 Lipschitz 界及达到差商下确界的序列。
- **Objections / Scope**：要求全部 Clarke Hessian PSD 会漏掉真实极小点；要求存在 PSD 会纳入上述极大点。只反驳把这两种标准等同于实际 Θ₂ 的身份，不反驳局部极小的二阶必要条件或附加假设下的二阶充分条件。外部先行性未核。

<a id="c163"></a>
## C163-v1 / PA-LIFT · 全部合法块末点的完整反向编码

- **Status**：`derived-checked`，集合关系的双向代数证明及独立复读。
- **Exact Statement / Objects / Domain / Quantifiers**：X=ℝⁿ，固定长度 m≥1 及块边界相位/记忆规则；B_m(x) 枚举从 x 出发的全部合法长度 m 路径末点。对 Λ>0 定义 F_{m,Λ}(y)={(x−y)/Λ:x∈X,y∈B_m(x)}。在全部输入上完整 J_{ΛF_{m,Λ}}=B_m，zer F_{m,Λ}=Fix B_m，包含空纤维。对 U⊂X、L>0、γ>0，输入位于 U 的全部图点对 AP-RL 等价于全部 y∈B_m(x)、y′∈B_m(x′)、x,x′∈U 的 ‖2(y−y′)−(x−x′)‖≤L‖x−x′‖^γ；因此每个输入至多一个末点。
- **Dependencies / Evidence**：[PA-LIFT](research/canonical/path_atlas.md#pa-lift) 对全部纤维双向替换 v=(x−y)/Λ，不靠指定选择；同输入代入给唯一性。
- **Objections / Scope**：还须另证 U⊂dom B_m 才称 U 上单值映射；末点唯一不保证内部路径唯一。F_{m,Λ} 是新定义关系，不自动等于原生生成关系。B_m=T^m 须完整合法路径枚举；Fix T^m 与 Fix T 及到全局目标的距离各自另核。不同相位/记忆、增广状态或度量必须重新声明。

<a id="c164"></a>
## C164-v1 / PA-CAPTURE · 首块有限进入与后续驻定的分层结论

- **Status**：`derived-checked`，有限前缀归纳及独立复读。
- **Exact Statement / Objects / Domain / Quantifiers**：保留 PA-DEF 的 X,S,V,m 与真实合法转移，给初值 x₀∈V、t₀=d(x₀,S)。首块所有合法前缀均有距离/位移界 D_{w,j},G_{w,j}，在 V 中且距 S<η 的每个可达前缀有下一步，每个允许转移可延成合法完整词。全部 j<m,w 有 D_{w,j}(t₀)<η；L₀=sup_wΣ_{j<m}G_{w,j}(t₀)<dist(x₀,X\V)。若全部合法完整路径末点在 S，则每条轨道能构造到 m，首块留在 V，总长≤L₀，并在至多 m 步进入 S。若每个目标点另有至少一步且全部允许后继等于自身，则以后恒定，极限在 S∩V，总长仍≤L₀。
- **Dependencies / Evidence**：[PA-CAPTURE](research/canonical/path_atlas.md#pa-capture) 的有限归纳及吸收集上两点往返反例；RL 只是步界的一种生产方式，并非本结论所需。
- **Objections / Scope**：吸收性只保持已存在的后续路径在 S，不能代替后续 coverage、驻定、留域、有限长或点收敛。另行规定首次进入即停也可有限停机；这与继续迭代后驻定是两种明确算法含义。内部某步进入 S 不能省掉剩余边的吸收条件。

<a id="c165"></a>
## C165-v1 / CS-LOCAL-TARGET · 同一复合数据上的局部零集替换

- **Status**：`derived-checked`，距离隔离及最近点证明经独立复读。
- **Exact Statement / Objects / Domain / Quantifiers**：保持 C35/CS-EB 的全部同一数据、Γ=zer ∂f、S=c⁻¹(argmin φ)、R,σ,J,r。若闭集 T⊂Γ 满足 T∩B_R(x̄)=S∩B_R(x̄)，则全部 x∈B_{R/4}(x̄) 有 d(x,T)=d(x,S)。J≥σ 给 r≤R/4，故 C35 在 B_r 的 EB 保持同一 gauge/常数。另保持 C36 的全部前提时，x∈B_{r/2} 的任意 p∈P_T(x) 满足 ‖p−x̄‖≤2‖x−x̄‖<r，故为同图块零锚；C36 的轨道结论和留域预算可同样使用 T。
- **Dependencies / Evidence**：[CS-LOCAL-TARGET](research/canonical/composite_subregularity.md#cs-local-target) 以同一球内目标及共同点隔离球外距离，闭性提供投影及极限入集。
- **Objections / Scope**：这是替换的充分条件，不是所有替换的必要条件。保留 T⊂Γ 时，S∩B_R⊂T 已强迫局部相等；删去 T⊂Γ 后，单向包含不足。不能遗漏局部零点、把同域 EB 变成缩小目标的未经证明的 EB，或授予完整 J_F 的全部球外纤维身份。

<a id="c166"></a>
## C166-v1 / OP-PROFILE · 完整图残差剖面的同 gauge 门

- **Status**：`derived-checked`。
- **Exact Statement / Objects / Domain / Quantifiers**：实Hilbert空间H，完整F，任意输出窗V，非空闭S，有限非减ψ:[0,∞)→[0,∞)。B(t)=sup{d(u,S):u∈V,v∈F(u),‖v‖≤t}，空sup0。B≤ψ逐点等价于全部图值界；有限真残差EB推出二者。反向总得d(u,S)≤ψ(r_F(u)+)，每个有限残差取到或ψ在该值右连续时才由本工具得到同ψ的真EB；不是必要条件宣告。
- **Definitions / Dependencies / Evidence**：[OP1–5完整证明](research/canonical/operator_profile_tools.md#op-profile)及强闭ℓ²完整图反例由独立Astra从定义重算。有限维闭纤维取到的充分门明确；有限gauge上端点另核。
- **Counterevidence / Scope / Related Files**：仅原点连续和Hilbert闭图不足，反例r=1不达且ψ正点右跳。此是图值到inf桥，不与C59窗口缩域混同；不认证RL、coverage、算法留域或总体比较，外部新颖性未核。

<a id="c167"></a>
## C167-v1 / OP-COMPACTNESS · 同一紧对象块的闭约束相容性

- **Status**：`derived-checked`。
- **Exact Statement / Objects / Domain / Quantifiers**：固定非空紧拓扑对象块𝒦，固定闭子集C_i⊂𝒦(i≥1)，全部交非空当且仅当每个前N项交非空。用于严格认证须在同一实际对象块内预先固定可保留的闭余量条件。
- **Definitions / Dependencies / Evidence**：[OP6及两个边界反例](research/canonical/operator_profile_tools.md#op-compactness)为紧开覆盖证明，独立重构。
- **Counterevidence / Scope / Related Files**：非紧𝒦=ℝ、C_i=[i,∞)或非闭C_i=(0,1/i)均失败；随N改块/退化余量不满足条件。有限可行、闭性、原生身份、全部图点升级须另证；不是总体比较或实际拼接定理。

<a id="c168"></a>
## C168-v1 / OP-HOLE · 鲁棒越界见证与相对孔洞

- **Status**：`derived-checked`。
- **Exact Statement / Objects / Domain / Quantifiers**：固定紧度量K、非空闭S⊂K，𝔛⊂C(K,K)配一致度量，M≥0；A_M由所有x的d(Tx,x)≤Md(x,S)定义。若U∈𝔛在某x_*有余量a>0，则相对球B𝔛(U,a/2)避开A_M。若另有同c∈(0,1)对所有声明中心T和全部足够小r构造同𝔛中的U,a，使d∞(T,U)+cr≤r且a≥2cr，则B𝔛(U,cr)⊂B𝔛(T,r)\A_M。
- **Definitions / Dependencies / Evidence**：[OP7–9三角证明](research/canonical/operator_profile_tools.md#op-hole)；独立审查同时攻击全中心/全小尺度量词及实际母空间保持门。
- **Counterevidence / Scope / Related Files**：一个鲁棒见证不保证统一孔洞；别的对象度量需独立控制评价误差。本条不认证历史σ-upper/lower-porosity定理，也不提供同尾完整对象构造、LT统一必要常数或总体比较。

<a id="c169"></a>
## C169-v1 / FINITE-POLYHEDRAL-TARGET · 多面体目标的锐嵌套OT证书

- **Status**：`derived-checked`。
- **Exact Statement / Objects / Domain / Quantifiers**：固定N≥1个互异Euclidean状态、平方距离成本C、固定R≥0且零对角、非空紧凸多面体J⊂Δ_N。对全部μ，Φ_J取外层全部J、内层实际两边缘的C最优计划的最小R成本；E_J=d_W2(μ,J)²。对正规化运输对偶全部tight-edge分支F_k^J及全部顶点V_J，exact-zero Φ_J^-1(0)=J、零R顶点的行边缘在J、全simplex有限线性W2 EB三者等价。
- **Conclusion**：最小平方系数B*=max_{v∈V_J,Rv>0}E_J(rv)/(Rv)，空最大值0；各非空零面上的有限LP可判定目标成员资格。有理C,R及目标约束给有理B*，K*=√B*未必有理。不要求exact-zero时，Φ_J仍全域Lipschitz且连续有限PWA。
- **Dependencies / Evidence**：[FSC1–4及完整证明](research/topics/random_markov/finite_state_completion.md#fsc-polyhedral)；完整计划并、凸E、零顶点及锐下界重构；正则性明确调用C80规范FS9–FS10和已核Hoffman接口，锐证书不依赖Hoffman。来源LF325–327，补目标非空门。
- **Counterevidence / Scope**：J不自动是平稳律集，R不自动有随机映射表示；不承诺多项式算法、跨系统统一系数、动力收敛或非凸目标。不能删除输入最优性或把外层只限E最近目标。C15在J=I时是特例，C80是平稳目标的正则性特例。

<a id="c170"></a>
## C170-v1 / FINITE-SUPPORT-IDENTIFICATION · 三状态支撑识别与最近目标分离

- **Status**：`derived-checked`。
- **Exact Statement / Objects / Domain / Quantifiers**：完整G=(0,1,2)，确定T=(0,1,0)，全部律μ=(a,b,c)∈Δ3；平方Euclidean运输成本和同映射同步位移残差，外层遍历完整I={(q,1−q,0)}、内层C最优。对全部μ，E=c、Φ=4c、锐K=1/2。
- **Conclusion**：0与1位移签名相同，故不存在全状态R≥c0C的正系数，但原残差仍精确识别完整I。c>0时最近目标(a,b+c,0)与实际一步极限(a+c,b,0)不同。两个状态的R_xy=0迫使每个正概率映射恒等，故三状态在“存在位移碰撞而I是真子集”的意义下最小。
- **Dependencies / Evidence**：[FSC5–6完整证明](research/topics/random_markov/finite_state_completion.md#fsc-support)逐全部目标和耦合算R成本，目标支撑给C下界，显式计划取到；两状态自映射完整枚举。
- **Counterevidence / Scope**：这个例子的识别只靠目标支撑，不需OT限制；C71另证明真正依赖OT的例子。最小状态数仅针对明确碰撞条件，不是所有有限状态模型分类。不同目标、law-step或条件残差不由本结果覆盖。

<a id="c171"></a>
## C171-v1 / LAZY-CYCLE-RATE-COMPATIBILITY · 四循环的真实几何率与标量兼容障碍

- **Status**：`derived-checked`。
- **Exact Statement / Objects / Domain / Quantifiers**：同C71完整模型G=(0,1,3,4)，循环T，独立新噪声以(1−p,p)选择(I,T)，p∈(0,1)，π公平律，原输入最优同步Ψ与普通W2。γ_p=√((1−p)²+p²)。对全部μ及全部k≥0，W2((P_p^T)^kμ,π)≤4·2^(1/4)γ_p^(k/2)W2(μ,π)。
- **Conclusion**：对全部状态对的E(output差²)+τE(位移差²)≤(1+ε)input差²，任意τ>0的最小非负ε恰为p(15+25τ)。任一π邻域内连续严格递增、ρ(0)=0的可逆局部EB gauge均不可能与同一有效τ,ε使指定式θ(t)²=(1+ε)t²−τ[ρ^-1(t)]²<t²对所有充分小t>0成立。邻接质量族给ρ(r)≥2r/√p，但该式要求ρ(r)<r/(5√p)。
- **Dependencies / Evidence**：[全初律率证明](research/topics/random_markov/finite_state_completion.md#fsc-lazy-rate)、[六对精确参数及局部障碍](research/topics/random_markov/finite_state_completion.md#fsc-compatibility)；Fourier谱、W2²与TV双界、零和范数比较、全部六状态对、唯一有序局部计划。补[全局锐点径向缩放的反算](research/topics/random_markov/finite_state_completion.md#fsc-cell-grid)：前半段平方比3/p而非13/p。
- **Counterevidence / Scope**：C71的线性EB和本条真实收敛仍成立；只阻断显示的特定标量公式及全状态pointwise参数，未排其它metrics/residuals/measure-level dissipation。ρ仅非降时必须另定义广义逆，本条不代猜。p=1不属几何率结论；换同核随机表示也须重算R。该公式外部论文归属仍deferred，直接数学反证不依赖它。

<a id="c172"></a>
## C172-v1 / OP-POWER · 双侧实际剖面的 direct 幂门

- **Status**：`derived-checked`。
- **Exact Statement / Objects / Domain / Quantifiers**：固定λ>0、0<γ≤1、p>0，所有足够小t,r有正常数双侧界a_Mt^γ≤M(t)≤b_Mt^γ及a_Br^p≤B(r)≤b_Br^p；B为C166同一剖面。对bλ(t)=(t+M(t))/(2λ)，存在固定κ∈(0,1)的全小尺度B(bλ(t))≤κt在γp>1成立、γp<1不可能；γp=1须保系数。
- **Definitions / Dependencies / Evidence**：[OP10–11](research/canonical/operator_profile_tools.md#op-power)逐项双侧幂比较；端点c/λ正好可跨1。
- **Counterevidence / Scope / Related Files**：只有上界阶不提供必要性；真实PPA还需同图/零锚、C166真残差桥、coverage与留域。该函数复合的门不是普适实际轨道阶或完整算子类大小结论。

<a id="c173"></a>
## C173-v1 / CF-GIBBS · 有限相关Gibbs的条件比较与两律收缩

- **Status**：`derived-checked`；有限平稳配对、边缘保持、Neumann比较和显式加权范数证明独立重建。
- **Exact Statement / Objects / Domain / Quantifiers**：X={0,1}^m，m≥1，β为X上的严格正概率律（所有β(x)>0且Σ_(x∈X)β(x)=1），p_i>0，Σp_i≤1，实际随机坐标核按β的full conditional刷新，余概率恒等。非负C、c_ii=0，对全部x,y满足TV(β_i(.|x_-i),β_i(.|y_-i))≤Σ_j c_ij 1_(x_j≠y_j)，ρ(C)<1。对全部概率律μ及任意w>0，r_i=E_μTV(μ_i(.|X_-i),β_i(.|X_-i))，E_w²为加权Hamming最优成本，D_cond,w²=Σp_iw_ir_i。有E_w²≤wᵀ(I-C)^-1r≤K_w²D_cond,w²，K_w²=max_i [wᵀ(I-C)^-1]_i/(p_iw_i)。零集{β}。令B=I-D_p+D_pC，取wᵀ=1ᵀ(I-B)^-1、θ=max_j(w_j-1)/w_j∈[0,1)，则对全部两律μ,η，W_w(μP,ηP)≤√θ W_w(μ,η)。β为唯一不变律。纤维积分只在共同w,K,θ和可测门下成立。
- **Definitions / Dependencies / Evidence**：[CF1–CF5](research/topics/random_markov/conditional_refresh_interfaces.md#cfi-gibbs-object)。条件比较保持同一两边缘的Cesàro平稳配对；收缩权重直接由v=(I-C)^-1 1和加权范数得，无未列外部M-matrix定理调用。
- **Counterevidence / Objections / Scope**：C条件只充分，不声称必要；K_w、θ不声称锐，收缩不是对任意权重；残差为条件TV/Hamming接口，不是Ψ；共同纤维常数不能由逐点有限性推得。外部优先权未核。
- **Related source**：上述519 LF原件§4 270–321。独立敌对审计原件不在此范围。

<a id="c174"></a>
## C174-v1 / CF-COMPACT · 可数连续刷新与锐期望能量常数

- **Status**：`derived-checked`；实际映射的连续性、概率合法性、全纤维能量与最佳常数逐项计算。
- **Exact Statement / Objects / Domain / Quantifiers**：K=({0}∪{2^-n:n≥1})×{0,1}⊂R²。对n,j映射仅在第n纤维将bit置j，概率a_n/2，a_n=2^(-n²-4n-4)，余概率恒等；每步独立。全部映射连续，表示可数。固定ν(2^-n)=2^-n、ν(0)=0，全固定边缘律的公平目标π唯一不变，D_cond²=Σ2^-n a_n|r_n-1/2|，E²=Σ2^-n|r_n-1/2|。最小非降模与精确law-step/积分尾按C145成立；最大绝对误差平方为(1/2)Σ2^-n(1-a_n)^k→0，任意正半径完整条件目标球上无任何正幂EB。同时全部z,z'∈K，同一随机映射T下E[||Tz-Tz'||²+||(z-Tz)-(z'-Tz')||²]≤(1+ε*)||z-z'||²的最小ε*=129/4096（α=1/2约定）。
- **Definitions / Dependencies / Evidence**：[CF6–CF10](research/topics/random_markov/conditional_refresh_interfaces.md#cfi-compact-object)，条件gauge/律长度依赖C145指定单bit接口；常数按同纤维/异纤维异bit/同bit三类全部计算，最坏在n=1,m=2同bit。
- **Counterevidence / Objections / Scope**：来源17/256仍有效但非最优；这里有限地图实现未宣称，不能移植到原Ψ。固定ν不含0，未说全K不变律唯一；不同ν和极限纤维是其它不变类。外部先行性未核。

<a id="c175"></a>
## C175-v1 / CF-TYPED-BOUNDARIES · 条件残差与同步能量及联合拓扑的分离

- **Status**：`derived-checked`；有理数OT上下界、条件概率及显式同边缘运输独立重算。
- **Exact Statement / Objects / Domain / Quantifiers**：第一对象为二bit公平乘积、等概率随机坐标刷新、μ=(1/2,0,1/4,1/4)按00,01,10,11排列：μP=(5/16,3/16,5/16,3/16)，E²=1/4，E+²=1/8，D_cond²=1/4，因此E+²+D_cond²≤E²失败；同一同步坐标/新bit配对的输出+位移差能量恒等式仍成立。边缘公平对角律的坐标边缘距离皆零但D_cond²=1/2，任一刷新即目标。第二对象冻结ν=Leb([0,1])、一步完整公平bit刷新：每个长1/N小区间左半确定0右半确定1的μ_N满足条件Wν²=D_cond²=1/2而普通W2(μ_N,ν⊗fair)≤1/(2N)→0。所有同ν两律普通W2≤条件Wν。另对C144同一两原子μ_t，原Ψ=0而D_cond=1/√2，故该族不存在D_cond≤KΨ的有限K。
- **Definitions / Dependencies / Evidence**：[CF11–CF13](research/topics/random_markov/conditional_refresh_interfaces.md#cfi-boundary-object)，C144只供应已证明的原输入最优Ψ身份和两原子见证。条件拓扑反例显式保持同一ν；三模型在正文分别声明。
- **Counterevidence / Objections / Scope**：不否定C129/C130的条件EB，不否定实际同步配对能量；不把D_cond当Ψ或一般law-step。跨ν不直接定义Wν，绝对尾不等于相对率。没有通用非线性RL结论。

<a id="c176"></a>
## C176-v1 / CONDITIONAL-REAL-PRODUCT · 有限实坐标乘积刷新的条件误差界

- **Status**：`derived-checked`，CF15 的可测分位数、条件混合与实际核证明经独立重构及本轮协调复核；本次补全既有正文/图关系的身份登记。
- **Exact Statement / Objects / Domain / Quantifiers**：固定整数 m≥1、β_i∈𝒫₂(ℝ)、β=⊗ᵢβ_i，以及 p_i>0、Σᵢp_i≤1。核 P 以概率 p_i 独立重抽第 i 坐标为 β_i，余概率保持。对全部 μ∈𝒫₂(ℝᵐ)，以标准Borel常规条件律定义 d_i²=∫W₂(μ_i(·|x₋ᵢ),β_i)²dμ₋ᵢ 和 D_cond²=Σᵢp_id_i²，a_*=minᵢp_i。全部条件成本可测且有限，并有 W₂(μ,β)²≤Σᵢd_i²≤D_cond²/a_*、W₂(μP,β)²≤(1−a_*)W₂(μ,β)²。因此残差零集恰为{β}，β是𝒫₂内唯一不变律，且 W₂(μPᵏ,β)≤(1−a_*)^(k/2)W₂(μ,β)。a_*=1时k=0另取因子1。
- **Definitions / Dependencies / Evidence**：[CF15完整自足证明](research/topics/random_markov/conditional_refresh_interfaces.md#cfi-real-product)：一维共同分位数的可测性、截断/层积分最优性、条件混合保持同β_i第二边缘及顺序耦合给第一界；共享实际重抽给收缩。仅导入标准Borel常规条件概率分解和基本积分事实，不借有限bit的最优常数迁移。
- **Counterevidence / Objections / Scope / Related Files**：这是有限个实坐标、同一个乘积目标和核上的有效常数，不声明锐性、相关非乘积目标、任意纤维或一般Ψ界。D_cond不等于law-step或同步输入最优OT残差Ψ；普通联合W₂是本对象的距离，不与守恒变量下的条件距离混用。来源519LF去向在[条件修复审计](research/audit/CONDITIONAL_REPAIR_FULL_COVERAGE.md)；既有图E273不改变数学范围，新颖性未核。

<a id="c177"></a>
## C177-v1 / NG-GERM · 固定零点连续自映射的germ商：非Polish而仍Baire

- **Status**：`derived-checked`。
- **Exact Statement / Objects / Domain / Quantifiers**：X={f∈C([0,1],[0,1]):f(0)=0}配一致拓扑，f~g iff某ε>0使二者在[0,ε]相等，Q=X/~配商拓扑。每类在X稠密，Q至少两点且仅空集/全空间为开集；故非T0/T1/Hausdorff/Polish，但Q仍Baire。
- **Definitions / Dependencies / Evidence**：[NG-GERM完整证明](research/canonical/topological_repair_obstructions.md#tr-germ)；近0连续凸拼接保持值域和固定0并一致逼近任意g；每类稠密使非空开饱和集必为全体；平凡拓扑直接核Baire。
- **Counterevidence / Scope / Related Files**：不移植为历史完整图/收敛动力/全时间拓扑或所有germ商；否定非Hausdorff⇒非Baire的过宽读法，不否定全部比较方案。 外部新颖性未核。

<a id="c178"></a>
## C178-v1 / NG-CLOSED-REPAIR · 两个闭集不保证局部线性相交误差界

- **Status**：`derived-checked`。
- **Exact Statement / Objects / Domain / Quantifiers**：R²中A=R×{0}、B={(t,t²):t∈R}闭且A∩B={0}；对任意r>0和有限κ≥0，存在0<||z||<r使d(z,A∩B)>κ(d(z,A)+d(z,B))，右端换成max亦失败。
- **Definitions / Dependencies / Evidence**：[NG-CLOSED-REPAIR完整证明](research/canonical/topological_repair_obstructions.md#tr-intersection)；z=(t,0)有相交距离t、d(z,A)=0、d(z,B)≤t²，取0<t<r且κt<1。
- **Counterevidence / Scope / Related Files**：只排除闭性单独供应线性相交界；不构造历史fixed-E纤维/父层/1/3修补或Foran递归。距离不达直接复用C166，不计本Claim新结论。 外部新颖性未核。

<a id="c179"></a>
## C179-v1 / AW-FIXED-INPUT · 有限维宽闭图空间的一步可解薄性

- **Status**：`derived-checked`。
- **Exact Statement / Objects / Domain / Quantifiers**：固定E=R^d、d≥1，全部非空闭完整关系图配AW1距离函数拓扑。固定λ>0,p0∈E，{F:JλF(p0)≠∅}是Fσ第一纲集，补集稠密。另固定非空闭真S⊊E并在zerF=S的相对AW空间中取p0∉S，同样成立；每个有界输出紧切片的hit类相对闭且无处稠密。
- **Definitions / Dependencies / Evidence**：[AW1–AW9及完整证明](research/canonical/attouch_wets_fixed_input_thinness.md#aw-object)；定量有限网逼近误差≤2δ+2^(-R)，保留整个无界S锚、扰网点避输入切片与固定对角线、线性Lλ的完整AW同胚。证据为自足重建及独立逐式复算；源前身LF117–155与历史审查报告分开。
- **Counterevidence / Scope / Related Files**：固定S版本p0∈S时可解类为整个相对空间；预定可数步长的并仍第一纲，但存在任意实步长不能据不可数并推出。相对已良定算法子层也不能自动传薄性。未预设单值、满域、单调、收敛或Polish/Baire；不证明无限维AW、轨道理想、σ孔隙、统一常数或总体RLEB–LT–极大单调比较；C07动态报告仍独立未闭。全球先行性未核。

<a id="c180"></a>
## C180-v1 / UNIFORM-HOLDER-THINNESS · 精确固定集连续母层中的正 Hölder 薄性

- **Status**：`derived-checked`。
- **Exact Statement / Objects / Domain / Quantifiers**：固定有限维实赋范E、非空紧凸K且int_E K非空、非空闭真子集S⊊K且int_E(K\S)非空、非空𝔛={T∈C(K,K):FixT=S}，赋相对一致拓扑。非空S在请求的紧凸非空𝔛情形由Brouwer固定点定理推出，故明列不补额外对象限制。对全部固定α>0、0≤M<∞，全K全部对的M-Hölder-α块闭且无处稠密。所有正Hölder映射恰由H_(1/m,n)、m,n≥1可数耗尽，故第一纲；𝔛本身完全可度量/Baire，因此其补集稠密Gδ。
- **Explicit Interfaces / Conclusion**：同T、同K若存在0<γ≤1、0≤L<∞、R>0，使全部距离≤R的点对满足||2Tx−x−2Ty+y||≤L||x−y||^γ，则全域γ-Hölder预算可取max{(D^(1−γ)+L)/2,D/R^γ}，D=diamK。若同T全部点对满足||ΔT||²+τ||Δ(I−T)||²≤(1+ε)||Δx||²、τ,ε≥0，则T为√(1+ε)-Lipschitz。两种明定不等式的存在参数并类均在本𝔛第一纲。
- **Definitions / Dependencies / Evidence**：[UH1–UH14、UH-B及自足证明](research/canonical/uniform_holder_thinness.md#uht-object)；闭球位移δ、局部凸混合μρ值域余量、双cutoff、幅度预算和反三角cusp比值全部显式，兼容完备度量证明Baire门。来源05_obstruction_audit.md §7.1 LF400–404、§1 LF13–50、有限维门LF390；07_stage_synthesis.md B1 LF97–104。完整源枚举另见[专用审计](research/audit/UNIFORM_HOLDER_FULL_COVERAGE.md#uht-audit-source)。
- **Counterevidence / Scope / Related Files**：K=[−1,1],S=K的单点恒等层反驳删除离S开区域门；同K,S={0},e_0=2,e_n=0(n≥1)的共同尾层只有T=0，全部Hölder且在自身非第一纲，故不自动下传收敛/全时间/共同尾子层。未核全部无速率收敛类的类别、具体原生RLEB/LT认证类是否满足同图同域接口，也未授予AW/germ/变步长/极大单调总体比较、严格包含或比例。全球先行性和历史审查行为未核。

<a id="c181"></a>
## C181-v1 / L1-STATIONARY-SMOOTHING · ℓ¹的平稳链平方平滑

- **Status**：`derived-checked`；固定外部332实数主定理的承重链已在本库逐式重构。
- **Exact Statement / Objects / Domain / Quantifiers**：每个n,t≥1、每个n阶随机矩阵A、每个平稳概率π（允许零分量，不要求可逆）、每组x_i∈ℓ¹(ℝ)，存在y_i∈ℓ¹，使Σπ_i||x_i−y_i||₁²+tΣπ_i a_ij||y_i−y_j||₁²≤3024Σπ_i(t⁻¹Σ_(s=1)^t A^s)_ij||x_i−x_j||₁²。故可逆范围的metric Markov cotype2常数≤12√21。
- **Definitions / Dependencies / Evidence**：[LM1–LM4完整证明](research/canonical/l1_markov_extension.md#lm-proof)：有限二元编码、平坦三次函数、四次势余量108、几何停止与平稳Cesàro比较28。外部固定版本与SHA见[LIT-OAI-CATALOG-2026](research/LITERATURE.md#lit-oai-catalog-2026)；平稳非可逆范围原稿Remark5.1已给，不称本库新颖性。
- **Counterevidence / Scope / Related Files**：退化相同数据、零π与t=1包含；y_i自由选择，不是指定算法输出、原线性子空间中的点或真实残差EB。复数推论、Lean实际覆盖与全球先行性未验收；C181显示的实数承重链有本页自足重构；独立接收与外部复核的实际范围分别以审计记录为准。概率值域需C182的显式回缩并损失常数。

<a id="c182"></a>
## C182-v1 / L1-HOLDER-COMPLETION · 扩张、概率值域与放宽预算的关系完成

- **Status**：`derived-checked`；C181与Mendel–Naor一手扩张接口的全部对象条件已核，三个转接分别证明。
- **Exact Statement / Objects / Domain / Quantifiers**：存在统一K≥1，对全部实Hilbert源、0<γ≤1，以及全部任意度量源、0<γ≤1/2，任意子集上的L-Hölder ℓ¹值数据都可全域扩张，系数≤KL。若原值域为可数或有限概率单纯形Δ，扩张可保持Δ且系数≤2KL。另对ℓ¹⇉ℓ¹完整非空关系、固定λ,L>0及0<γ≤1/2、全图全尺度RL，存在包含原图的完成关系，完整近端在全部ℓ¹非空单值，且在新预算(λ,γ,KL)下图极大。
- **Definitions / Dependencies / Evidence**：[LM-EXTENSION/LM-SIMPLEX/LM-CAYLEY](research/canonical/l1_markov_extension.md#lm-extension)；C181、[Mendel–Naor Theorem1.11/Corollary1.13](research/LITERATURE.md#lit-mn-extension)、Hilbert雪花、ℓ¹=c₀*及均值W₂重心；任意度量源的半阶Markov type2直接路径证明，显式2-Lipschitz概率回缩和完整图代数。
- **Counterevidence / Scope / Related Files**：K未取1，故不反推原预算图极大必满域；γ>1/2的任意度量源未证。概率回缩不保固定边缘/不变律/W₂；完成可改变零集、逆纤维与真残差，没有自动RLEB证书或Banach能量恒等式。全球先行性未核。

<a id="c183"></a>
## C183-v1 / INFINITE-FIBER-OBSTRUCTION · 单点零集的无限维空纤维

- **Status**：`derived-checked`；完整对象、固定集及空纤维均由显式坐标证明。
- **Exact Statement / Objects / Domain / Quantifiers**：每个λ,L>0、0<γ<1，在实ℓ²存在非空闭完整关系F，全图全尺度满足同参数RL、固定参数图极大、完整J_λF在全部ℓ²非空单值、完整zerF={u_*}，但F(ae₁)=∅且F⁻¹(ae₁/λ)=∅。a与u_*按IF5–6。Cayley全域L-Hölder且√2-Lipschitz，明确不是非扩张。
- **Definitions / Dependencies / Evidence**：[IF1–IF6](research/canonical/infinite_fiber_boundary.md#if-counterexample)：单位球径向投影与右移；A和−A均无不动点；平移缩放匹配每组参数；完整FixC坐标递推给唯一零点。图极大由全Minty输入直接证明，不借未验收外部328。
- **Counterevidence / Scope / Related Files**：仅否定C04有限维必要性的无条件无限维推广，即使另加非空单点零集亦失败；[F47](FAILED_ROUTES.md#f47)。不反驳有限维C04、全局影子C03或另具真EB/兼容的C02。外部先行性未核；IF1–IF6有本页自足坐标证明；独立接收范围以明确记录为准，不倒推未记录的历史审查。

<a id="c184"></a>
## C184-v1 / NONEXPANSIVE-WEAK-FIBERS · 任意Hilbert的非空弱紧纤维

- **Status**：`derived-checked`；Hilbert压缩正则化与弱极限证明自足。
- **Exact Statement / Objects / Domain / Quantifiers**：任意实Hilbert H、固定λ,L>0、0<γ<1、全域L-Hölder且非扩张C:H→H，以IF1定义完整F_C。则I±C均满射；每个完整正向/逆向纤维非空、范数闭凸有界、弱紧，直径分别≤L^(1/(1−γ))/λ与L^(1/(1−γ))。范数紧性在无限维即使同门下也可失败。
- **Definitions / Dependencies / Evidence**：[IF-NONEXPANSIVE与IF-NOT-COMPACT](research/canonical/infinite_fiber_boundary.md#if-nonexpansive)；次线性增长给共同不变球，r_n(±C+b)压缩、不动点弱子列与消失缺陷给满射；严格凸给固定集凸，Hilbert反身给弱紧。球投影的完整零纤维给非范数紧反例。
- **Counterevidence / Scope / Related Files**：额外非扩张门不可由Hölder单独推出，C183明确击中；不声称一般反身Banach结果，不给指定轨道点收敛、EB、兼容或极限回缩，不升级外部328。有限维C04任意紧零集实现不受此凸性子类结论约束。外部先行性未核。

<a id="c185"></a>
## C185-v1 / ALLOWED-TRANSITION · 允许多选择的共同证书与有限长度

- **Status**：`derived-checked`；限于下列允许转移身份，原 C02 的其它候选版本不整体升级。
- **Exact Statement / Objects / Domain / Quantifiers**：固定 X=ℝⁿ、n≥1、F:X⇉X、λ>0、非空闭 S⊆zerF、开 V、η>0，以及 A⊆{(x,y,v):x=y+λv,v∈F(y)}。对全部 x∈V 且 d(x,S)<η，A(x)非空；每个允许(y,v)存在其自己的最近锚z∈P_S(x)，有||(y−z)−λv||≤ω(d(x,S))及d(y,S)≤ψ(||v||)，其中ω:[0,η)→[0,∞)、ψ:[0,∞)→[0,∞)有限非减且零点为0。另对全部这些转移有d(y,S)≤κd(x,S)、0<κ<1。定义B(t)=(t+ω(t))/2，H(t)=ΣⱼB(κʲt)∈[0,∞]。任意x⁰∈V、d₀<η且H(d₀)<d(x⁰,X\V)、H(d₀)<∞，其全部允许选择轨道均无限合法、留在V、有限长、收敛于S∩V；dₖ≤κᵏd₀、总长≤H(d₀)、点尾≤H(dₖ)≤H(κᵏd₀)。
- **Definitions / Dependencies / Evidence**：[AT1–AT8 完整证明与实际幂半径](research/canonical/allowed_transition_local.md#at-theorem)：三角恒等式给步长，非减B及严格预算逐步保证留域与coverage，完备性和闭目标给极限；独立空白复算含零距离、H域及小半径量词。0<γ<1、ω=Lt^γ、ψ=Ks^q时实际β(r)公式、临界iff与距离Q/点R率分开；缩窗后只对d≤r认证。
- **Counterevidence / Objections / Scope / Related Files**：EB仅对允许的所选值，不等于完整真残差；F(y)={y,3y}与选择y=x/4满足全部前件，却不能以连续ψ(s)=s/3获得真残差EB，见[F48](FAILED_ROUTES.md#f48)。不要求单值图块或全对RL，不提供完整J_{λF}所有选择的身份；若需该结论，须使允许集包含全部相关完整纤维并逐选择核前件。自然屈服三角原图现由C191/C193恢复；锐性可达族及来源执行状态仍各有deferred；[150 LF全文去向](research/audit/CORE_TRANSITIONS_FULL_COVERAGE.md#at-source)。外部新颖性未核。

<a id="c186"></a>
## C186-v1 / RELATIVE-HOLDER-THINNESS · 矩形一步回缩正Hölder类自第一纲

- **Status**：`derived-checked`；限于下列固定矩形一步层，不推所有回缩或原生RLEB母空间。
- **Exact Statement / Objects / Domain / Quantifiers**：在Euclidean平面固定K=[−1,1]×[0,1]、S=[−1,1]×{0}，M={T∈C(K,S):T|S=I}配一致距离。对全部α>0、0≤M₀<∞，H_{α,M₀}={T∈M:||Tz−Tw||≤M₀||z−w||^α对全部z,w∈K}在H₊=∪_{α>0,M₀<∞}H_{α,M₀}的相对一致拓扑中闭且无处稠密；H₊非空、自第一纲。全部A⊆H₊在环境H₊中第一纲，不声明A自身第一纲。该M中Tⁿ=T(n≥1)、FixT=S、极限Π_T=T，固定一步共同零尾的全时间距离恰为一致距离。
- **Definitions / Dependencies / Evidence**：[RH1–RH11完整证明](research/canonical/relative_holder_thinness.md#rht-object)：全域可数Hölder块，离底边的值域余量与双cutoff，较低β<α尖点仍留H₊且退出固定α块。独立空白Astra和父代理复算同一类扰动、反三角下界、共同尾及完整图代数；没有从C180宽层薄性限制到子层。RH10另给同λ紧完整F_{T,K}，在K上完整J={T}、域外空，domF=S且输出真残差0。
- **Counterevidence / Objections / Scope / Related Files**：单点{P}在自己拓扑非第一纲；K=[−1,1],S={0}唯一回缩T=0反驳任意K,S推广。来源把H₊称为全部RLEB成员的等价仍须同对象gauge、direct/energy及边界coverage认证。无总体比较、一般全时间孔隙或任意步长结论；[202 LF全文去向](research/audit/RELATIVE_HOLDER_COVERAGE_2026_10_07.md)。外部新颖性未核。

<a id="c187"></a>
## C187-v1 / NP-PHYSICAL · 零距离物理证书强制吸收

- **Status**：`derived-checked`；实际独立证明范围见正文。
- **Exact Statement / Objects / Domain / Quantifiers**：有限维Borel核K，X的律为π且πK=π，实际转移满足L(X⁺∣X)=K(X,·)。若同一概率实现的参考Y满足E‖X−Y‖²=0及‖2X⁺−X−Y‖≤ω(‖X−Y‖) a.s.、ω(0)=0，则X⁺=X a.s.及K(x,{x})=1 π-a.e.。固定相同(X,X⁺)联合律、L2参考距d_j→0及反射L2上界Ld_j^γ（L有限、γ>0）同样足够。点态幂界经Jensen自动给此L2界仅对0<γ≤1。m步版本只强制K^m(x)=δ_x；支持合同只给输入属于自己的prox纤维。
- **Definitions / Dependencies / Evidence**：[完整对象和证明](research/canonical/global_proximal_selection.md#npr-physical)，零距离代入、条件化、L2三角/Jensen，及非Dirac平稳链的km时刻事件相关。没有调用未核外部定理；源LF49–116。
- **Counterevidence / Objections / Scope**：平稳性只是指定应用，零距代入本身无需它；不禁止使用移动参考的另一残差，也不否定律收敛。m步可以保留整除m的确定周期；若改变物理联合律，近似参考结论不自动成立。外部优先权和一般原生回耦未核。

<a id="c188"></a>
## C188-v1 / NP-ANCHORED · 共同全局极小点的线性锚界

- **Status**：`derived-checked`。
- **Exact Statement / Objects / Domain / Quantifiers**：任意proper目标f_i、每个全局极小点p、每个λ>0、每个x和每个存在的全局近端最小解x⁺∈P_λf_i(x)，有‖x−x⁺‖≤‖x−p‖、‖x⁺−p‖≤2‖x−p‖、‖2x⁺−x−p‖≤3‖x−p‖。对共同全局极小集S中每个p同时成立；仅在最近点存在时才写p∈P_S(x)。不需f_i凸或x在其有效域内。
- **Definitions / Dependencies / Evidence**：[NP3完整证明](research/canonical/global_proximal_selection.md#npr-common-minimizer)，只用与全局极小点的目标比较及三角不等式；源LF172–192。扩展值集合指标写δ_A=0/+∞，与组惩罚的数值特征函数区别。
- **Counterevidence / Objections / Scope**：这是锚比较，不是全对Lipschitz或Fejér/收敛定理。两点集指标的最近投影在中点两侧跳跃且可增大到指定极小点的距离。没有声称最优常数或新颖性。

<a id="c189"></a>
## C189-v1 / NP-NOISE · 几乎处处唯一近端与密度卷积

- **Status**：`derived-checked`。
- **Exact Statement / Objects / Domain / Quantifiers**：n有限、λ>0、f proper lsc，h=λf+‖·‖²/2；开集U上h*有限且P_λf(x)对每个x∈U非空，则P_λf在U Lebesgue-a.e.单值。每个已认证由U支撑且对Lebesgue绝对连续的条件输入律，使任意Borel全局prox tie政策产生相同输出律。对C63同一二维完整图，任意Borel支持政策k和L1概率密度p，K_p(x,A)=∫k(u,A)p(u−x)du与tie政策无关，并且对全部有界Borelφ满足|K_pφ(x)−K_pφ(y)|≤‖φ‖∞‖p(·−x)−p(·−y)‖1，所以强Feller。
- **Definitions / Dependencies / Evidence**：[a.e.唯一证明](research/canonical/global_proximal_selection.md#npr-ae-singleton)和[卷积证明](research/canonical/global_proximal_selection.md#npr-convolution)。先每个prox最小解给凸共轭支撑不等式，再用一维凸左右斜率异常点可数及Fubini证明唯一；L1矩形阶梯逼近证明平移连续。未使用未核Gribonval–Nikolova或HLS全文。源LF378–418。
- **Counterevidence / Objections / Scope**：不声称所有噪声绝对连续、无噪prox处处单值或全局Lipschitz。K_p是改变输入机制的新核；不由强Feller推不变律存在、唯一、速率或RL–EB。有限维与h*有限/非空门不可省。

<a id="c190"></a>
## C190-v1 / NP-SUPPORT · 坐标稀疏二次目标的全部支撑分类

- **Status**：`derived-checked`。
- **Exact Statement / Objects / Domain / Quantifiers**：n有限、H=Hᵀ≻0、b任意、κ>0、λ>0，f(y)=yᵀHy/2−bᵀy+κ‖y‖0。置Q=H+λ⁻¹I、c=b+λ⁻¹x，对全部J⊂{1,…,n}，(T_Jx)_J=Q_JJ⁻¹c_J、J外为0，V_J=κ|J|−c_JᵀQ_JJ⁻¹c_J/2；空支撑约定T∅=0,V∅=0。完整P_λf(x)恰为最小V_J的全部T_Jx，每个获胜候选精确支撑J，故全纤维非空有限。均匀或任一Borel逐成员正概率政策的吸收点恰为x^J_J=H_JJ⁻¹b_J、J外0的候选中活动坐标全非零且V_J(x^J)<V_I(x^J)对每个I≠J成立者。全部平稳概率律恰为该有限吸收集的支持律。
- **Definitions / Dependencies / Evidence**：[NP10–NP12双向证明](research/canonical/global_proximal_selection.md#npr-finite-support)。平方完成及删零活动坐标省κ证明全部获胜输出；有限连续得分比较给Borel；实际证明全部纤维有限后调用C62-v2，再求完整固定点方程。源LF420–445。
- **Counterevidence / Objections / Scope**：非严格胜分只说明一个prox固定点，不能保证全支撑随机政策吸收。不得只检查已经有限的纤维；本命题实际证明每个完整纤维有限。组ℓ0 C63与坐标ℓ0本命题是不同完整对象；无限维、其它目标或概率政策不继承。

<a id="c191"></a>
## C191-v1 / SN-A-COMPLETE · 支撑函数与法锥原图的两条独立证书

- **Status**：`derived-checked`；完整原关系、投影与凸近端、法向逆、全对模和真EB由SN1–12独立重构，并经全文复算。
- **Exact Statement / Objects / Domain / Quantifiers**：固定Euclidean R^m×R^r，m,r≥1；D⊂R^m非空紧凸，f∉D，d_D=dist(f,D)>0，R_D=max_D‖f−v‖；C⊂R^r非空闭凸含0，(M+Mᵀ)/2≽aI，a,b,λ>0、0<α<1。SN6定义完整F_A，零集恰S_A=R^m×{0}；完整J_{λF_A}在全部输入非空单值，由SN7给出。每个δ>0，全部图点对在Minty输入对距≤δ时满足RL(λ,α,Lδ;δ)，Lδ=δ^(1−α)+2λbR_D(1+λa)^(−α)。完整真残差满足d(u,S_A)≤(bd_D)^(−1/α)r_F(u)^(1/α)，域外空纤维按扩展值处理。若R_Dk^α<d_D，SN10给同δ/r严格兼容及完整RLEB实例。独立于该匹配门，任意初值的完整轨道都有限长，SN12给所有尾：距离Q因子上界k=(1+λa)^−1，点误差R因子上界k^α。圆盘与多面体为同一定理实例；圆盘τ≥0,y0>0的完整解析轨道见SN-CIRCLE。
- **Definitions / Dependencies / Evidence**：[完整定义、凸几何及SN6–9](research/canonical/support_normal_natural_class.md#sn-triangular)、[同实例临界半径](research/canonical/support_normal_natural_class.md#sn-compatible)、[独立直接尾](research/canonical/support_normal_natural_class.md#sn-direct)。所用投影、支撑面、凸近端和法向VI逆均在正文初等证明；原件528LF只作来源。
- **Counterevidence / Objections / Scope**：RL是有输入对尺度的全图证书，不是无界全尺度次线性模。d_D与R_D不能互换，严格匹配不是动力必要条件。C={0}允许，但C193的非calm/二次锚障碍须另加C≠{0}。未认证外部接触/塑性论文或某完整工程模型身份；不主张新颖性。

<a id="c192"></a>
## C192-v1 / SN-B-COMPLETE · 反馈原图的全输入存在、小条带唯一及全部选择收敛

- **Status**：`derived-checked`；SN13–16、全域标量中间值证明与三输出反例已完整重构、全文复算。
- **Exact Statement / Objects / Domain / Quantifiers**：Euclidean R^m×R，m≥1；D,f,d_D,R_D,b,λ,α如C191，另固定全局ℓ-Lipschitz a(t)≥a0>0。完整F_B如SN13，域为y≥0，零集恰R^m×{0}，同一完整真残差EB仍成立。对每个输入，全部近端纤维非空紧；当输入法向ξ≤0时唯一输出(p,0)。设k=(1+λa0)^−1，Q>0，θ=αλ²bR_Dℓk^(α+1)Q^α<1、β=λℓk²Q，则完整纤维在E_Q={ξ_+≤Q}唯一；其完整输入片图块G_Q在任意对距δ内有SN15全对RL常数。R_Dk^α<d_D时先缩Q再缩δ/r得到同窗严格兼容。对全部初值、每个完整近端选择，实际递推0≤y_{j+1}≤k(y_j)_+与切向步界给SN12全域有限长度及到某个零点的点尾；不要求θ<1。SN-B三输出例证明全域唯一和全图零消失RL不能自动得到。
- **Definitions / Dependencies / Evidence**：[完整反馈原图与全部证明](research/canonical/support_normal_natural_class.md#sn-feedback)；复用正文SN3–5支撑函数近端比较。全域存在是从相同原方程补出的独立推导，未假称原稿已经给出。
- **Counterevidence / Objections / Scope**：条带单值与全域存在/全部选择收敛为不同量词；负初值须取正部，且一步归零后驻定。反馈法向并不自动在联合变量上全对部分单调，正文有−7配对。只能调用已证递推，未授予未定义PSM或外部模型身份。

<a id="c193"></a>
## C193-v1 / SN-ANCHOR-BOUNDARY · 非退化自然类的最优指数及固定二次锚障碍

- **Status**：`derived-checked`；明确SN17的逐图点序列、最佳指数及C={0}例外已独立证明和全文复算。
- **Exact Statement / Objects / Domain / Quantifiers**：固定C191同一完整F_A并另加C≠{0}，或固定C192的完整F_B。在每个解输入(p,0)的相应唯一局部近端与反射上，最大局部Hölder幂指数恰为α；任何γ>α的锚界、因而全对界都失败，尤其不calm。对每个解锚ū和每个固定有限矩阵V，不存在图邻域使全部完整图点都满足SN17：〈u−ū,w*〉≥−〈w*,Vw*〉。这包含每个固定有限τ≥0的V=τI。反之若C191取C={0}，完整J(p,ξ)={(p,0)}、反射(p,−ξ)均1-Lipschitz，SN17以V=0、τ=0成立；不能删除非零门。C191/C192的独立法向加切向有限长度证明始终保留。
- **Definitions / Dependencies / Evidence**：[sn-failures](research/canonical/support_normal_natural_class.md#sn-failures)在同一原图选择趋零全部合法图点，以投影分离给负的α+η阶配对和2α阶残差平方；近端非calm则使用实际完整纤维。来源摘要LF21漏门，在本次原子表明确superseded。
- **Counterevidence / Objections / Scope**：仅排除精确SN17及确实推出有限calmness的前提组合，不据名称排除所有weak-Minty、partial、变度量或almost-averaged理论，不作先行性结论。[光滑筛选辅助引理](research/canonical/support_normal_natural_class.md#sn-smooth)另明定双侧局部逆与同一C^1零流形，给DG(p)可逆及局部Lipschitz；不为任何KKT模型自动认证这些门。
# C194–C196 · 次问题的完整对象接口

## C194 · 退化预条件的完整压缩纤维与实际覆盖

- **Status**：`derived-checked`；SP1–SP3 自足代数证明及独立空白增量接收。
- **Exact Statement / Objects / Domain / Quantifiers**：实 Hilbert H,H′、有界线性满射 C:H→H′、Q=C*C，任意完整 A:H⇉H。置 T_Q(x)={y:Q(x−y)∈A(y)}、F_red=(CA⁻¹C*)⁻¹；完整 J_Fred(p)=C(A+Q)⁻¹C*p，步长固定1。
- **Conclusion**：T_Q 全输入非空、ranQ⊂ran(A+Q)、J_Fred 全输入非空三者等价；zerF_red=C(zerA)，||Cx||²=〈x,Qx〉。压缩等式包括空/多值纤维，不能改成闭值域或选定分支。
- **Evidence / Scope**：[SP1–SP3](research/canonical/secondary_problem_interfaces.md#sp-preconditioned)；同页明确非单射 C 不认证核方向收敛或唯一输出。有限输入精确检查只作校验，不替代证明。

## C195 · 凸退化子问题的值域与实际取到性

- **Status**：`derived-checked`；SP4 的双向凸次梯度证明及空白增量接收。
- **Exact Statement / Objects / Domain / Quantifiers**：实 Hilbert H、proper lsc 凸 f、 bounded self-adjoint Q⪰0、a∈H。a∈ran(∂f+Q) 当且仅当 f(y)+〈y,Qy〉/2−〈a,y〉在 H 上实际取得最小值。
- **Evidence / Scope**：[SP4](research/canonical/secondary_problem_interfaces.md#sp-attainment) 的凸线段 t↓0 推导；不能将下确界存在或值域闭包归属换成取到性，不认证一般非凸扰动。

## C196 · 同一非孤立零集的零残差扰动仍可失去高阶 EB

- **Status**：`derived-checked`；SP5–SP6 的完整向量关系证明及空白增量接收。
- **Exact Statement / Objects / Domain / Quantifiers**：q>1，H=R²，S=R×{0}，a_q(t)=sign(t)|t|^(1/q)，F₀(s,t)={(0,a_q(t))}，h(s,t)=(0,t−a_q(t))，H₂(s,t)={0,h(s,t)}。G₁=F₀+h，G₂=F₀+H₂ 均为完整闭图关系、全域非空，并与 F₀ 有同一零集 S。
- **Conclusion**：d(x,S)=r_F₀(x)^q，r_H₂≡0；但对0<|t|≤1，两种 G 的真残差均为|t|，d/r_G^q=|t|^(1−q)→∞，故无局部 q-EB。零值扰动残差本身不能控制所有扰动值的破坏作用。
- **Evidence / Scope**：[SP5–SP6](research/canonical/secondary_problem_interfaces.md#sp-perturbation)；q=1 边界不具有此发散，不把原标量 H→R 例直接授予 PPA，也未声称G仍最大单调或算法发散。

<a id="c197"></a>
## C197-v1 / LR-GPPA-PHYSICAL · 核坐标线性收敛不保证原轨道点收敛

- **Status**：`derived-checked`；仅为明定对象的完整初等反例。
- **Exact Statement / Objects / Domain / Quantifiers**：H=R²，完整单值 F(x₁,x₂)=v(x₁,x₂)=(x₁,0)，η=ε=1。零集 S={0}×R，pair 为 ε-adaptively strongly monotone，ran v=ran(ηF+v)，F⁻¹ 在0全局 R-Lipschitz 常数1。全部 k≥0 的合法完整 GPPA 轨道 x_k=(2⁻ᵏ,(−1)ᵏ) 到 S 距离 Q-线性下降且 v(x_k)→0，但原轨道不点收敛、长度无限。
- **Definitions / Dependencies / Evidence**：[完整对象、全图条件及逐 k 证明](research/literature_refresh_2026_10_08.md#lr-gppa-physical)；只用原 GPPA 更新定义和初等代数，有限 Fraction 校验不是无限轨道证明。外部 Theorem 2 只作比较对象，不作为本反例的真值依赖。
- **Counterevidence / Objections / Scope**：不反驳 GPPA 原稿已述核坐标 / 集合距离结论；不证明与 RLEB 的总体类包含或不可比。增加核反演控制或选择条件后的物理点收敛另核；失败接口见[F49](FAILED_ROUTES.md#f49)。与 C194 的非单射压缩边界同机制，未升级 C02 或任何外部全文。
- **已核接口补充**：[C199](#c199) 给同一完整非单调自然子类全部普通轨道的合法 GPPA 核和精确物理桥。因此本反例不能充当所有 RLEB 实例均避开 GPPA 的证明；特定完整双支同轨道排除另见 [C200](#c200)。

<a id="c198"></a>
## C198-v1 / LR-HOLDER-REFERENCE · 全局 Hölder–RL 不自动给保距扩张的参照门

- **Status**：`derived-checked`；全部点对 Hölder 性与指定两点反证在正文完整证明。
- **Exact Statement / Objects / Domain / Quantifiers**：H=R²，h(t)=min{1,max{0,t}}，C(p)=(√h(p₁),0)，完整 gphF={((p+C(p))/2,(p−C(p))/2):p∈H}。同一 F 满足 λ=L=1、γ=1/2 的全图全尺度 Hölder–RL；但 C 在 p=(1/100,0),q=0 的输出距1/10大于输入距1/100。因此将 C 本身作参照，Ciosmak 2607.17672v1 Theorem1.1 的 k=1 参照条件失败。
- **Definitions / Dependencies / Evidence**：[完整图、全称估计与两点反证](research/literature_refresh_2026_10_08.md#lr-holder-reference)；平方根差及 clipping 的 Lipschitz 估计，Minty输入同一 p。外部充要定理未作为本两点反证的依赖，只核其准确条件。
- **Counterevidence / Objections / Scope**：只阻断一般 C 的直接参照代入；不否定 C03 影子，不排除另选参照 / 附加条件导入，不认证影子定理新颖性。见[F50](FAILED_ROUTES.md#f50)；外部全部应用与全球先行性仍未核。

<a id="c199"></a>
## C199-v1 / AUG-GPPA-OVERLAP · 非单调非 calm 自然子类的真实 GPPA 物理重合

- **Status**：`derived-checked`；全图边界、完整纤维及不变量桥的直接证明，专篇与独立攻击互核。
- **Exact Statement / Objects / Domain / Quantifiers**：H=R²，a,c,λ,h>0，0<α<1；完整 F(t,y)={(-cy^α,ay+n):n∈N_R+(y)} 对y≥0，域外为空。q=(1+λa)⁻¹、K=λc q^α/(1−q^α)，普通完整 T(t,y)=(t+λc(qy_+)^α,qy_+)。取 v(t,y)=(h/λ)(−K(y_+)^α,y_+)，ε=min{λc/(hK),λa/h}>0；完整 pair 为ε-ASM、F⁻¹全局R-Lipschitz常数1/a、完整 warped纤维为R×{qy_+}，全输入coverage。
- **Conclusion**：每条完整普通PPA轨道均是同一F、同一物理变量的合法GPPA选择。对y₀≥0，一步不变量I=t_k+Ky_k^α给预先固定零锚x*=(I,0)，且v(x_k)−v(x*)=(h/λ)(x_k−x*)；GPPA v1 Theorem2(a)的核率遂给物理R-linear及有限长。y₀<0一步驻定。另选R使R^(1−α)<λc(1−q^α)时，全部C02-v2严格门成立；具体α=2/3,a=7,c=2,λ=1,h=3/10,R=1/8可核ε=10,L_R=3/2,κ=1/(2√2)。
- **Definitions / Dependencies / Evidence**：[综合精确实例](research/comparisons/2026_08_gppa_nfb/COMPARISON.md#gppa-overlap)、[专篇§5](research/comparisons/2026_08_gppa_nfb/gppa_review.md)、[独立物理桥](research/comparisons/2026_08_gppa_nfb/independent_attack.md)、[Fraction复算](research/comparisons/2026_08_gppa_nfb/gppa_check.py)；C191同一单点支撑数据及完整边界法锥保留。外部导入严格限v1 Theorem2(a)已列的全图ASM、非空零集及coverage，不借未核历史参考定理。
- **Counterevidence / Objections / Scope**：该F非单调、T在零法向非calm；这些标签不排除GPPA。warped纤维比普通纤维大，不是完整算法相等，任意warped选择未必保持不变量。一般C191/C192核分类与全球先行性未闭。

<a id="c200"></a>
## C200-v1 / AUG-GPPA-TWO-BRANCH · 完整双支普通轨道不能由任意 ASM 核保持

- **Status**：`derived-checked`；不预设核连续性的全图证明、同支局部Lipschitz推导与分割攻击独立核验。
- **Exact Statement / Objects / Domain / Quantifiers**：C137完整cap F:R³⇉R³、普通λ=1；在η≤0两值为f₊(y)=(-2√y,0,3y)、f₋(y)=(-2√y,0,-5y)，完整其它区域与边界保持GC-1。普通唯一轨道自(0,−1,1/64)满足η_k=−1,y_k=4⁻ᵏ/64,ξ_{k+1}−ξ_k=√y_k；R=1/16给全部严格RLEB门。
- **Conclusion**：不存在任何h>0、ε>0、任意单值v:R³→R³，使完整(F,v)满足ε-ASM且该同一普通物理轨道成为GPPA选择；即使每步允许另选完整F的另一图值也不可能。同y同支强迫切向核折叠，同支给正轴局部Lipschitz，完整跨支给正常核差O(|Δy|²)，细分迫其恒定，但更新正常值须为h·3y或−h·5y非零。对正轴局部Lipschitz且间隙>0的共同切向双支剖面同证明成立，故也排除C141在p₀≤0、0<r₀<1的指定正法向轨道，以及C10全部a>0的非驻定正法向轨道。
- **Definitions / Dependencies / Evidence**：[完整排除](research/comparisons/2026_08_gppa_nfb/COMPARISON.md#gppa-barrier)、[专篇§6–7](research/comparisons/2026_08_gppa_nfb/gppa_review.md)、[独立攻击§5](research/comparisons/2026_08_gppa_nfb/independent_attack.md)；C137 GC-1–6认证同一完整F的RL、真残差及普通纤维，C141/C10正文认证其指定完整双支及普通轨道。有限计算仅核具体常数/步，分割证明承担任意核量词。
- **Counterevidence / Objections / Scope**：不是“F无合格核”：常量核可一步跳入zerF，但不保持此轨道。局部版本须保留切向开片、连通正法向区间及完整两支。本v1证明只处理ASM；无正则性配对单调加强另登[C204](#c204)，不改变本版本身份。删支/换图、F+εv正则化、任意lift不被本证明排除。尤其[C205–C207](#c205)已给保零集子关系的原轨道导入，故不能以本障碍声明其收敛无法借GPPA证明；总体类大小与全球先行性仍开放。

<a id="c201"></a>
## C201-v1 / AUG-NFB-ANCHOR · 任意同空间 NFB 拆分的原图必要二次锚

- **Status**：`derived-checked`；solution-anchored平方配方及各完整图失败序列经专篇和独立攻击核验。
- **Exact Statement / Objects / Domain / Quantifiers**：实Hilbert H、完整F=A+C；S有界自伴强单调、β>0、ρ>−β；C全局β-cocoercive w.r.t.S，A在每个(z,−Cz)、z∈zerF上ρS⁻¹-comonotone。对每个零锚z和每个(x,f)∈gphF，必有〈x−z,f〉≥q||f||²_{S⁻¹}，q=βρ/(β+ρ)。因此V=max{0,−q}S⁻¹固定有界PSD给〈x−z,f〉≥−〈f,Vf〉。
- **Conclusion / Quantifiers**：任何候选拆分均生成这样的固定V，且推导与M/τ/θ无关。非退化C193（C191法向集合非{0}，C192原非退化数据）、C137、C141指定完整图及C10每个a>0违反每个固定有限V的局部二次锚，故不存在任何满足NFB v1 Assumption3.1的同空间完整A+C分解、任何合法固定度量或核。C141可在η≤0选任意ξ零锚、y=ε、ξ位移ε^δ，0<δ<γ/ν；负配对阶γ/ν+δ小于残差平方阶2γ/ν，正常正项阶1+1/ν更大，故同样失败。
- **Definitions / Dependencies / Evidence**：[平方配方与自然类失败](research/comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-necessary)、[NFB专篇N4–N8](research/comparisons/2026_08_gppa_nfb/nfb_review.md)、[独立攻击§4](research/comparisons/2026_08_gppa_nfb/independent_attack.md)、[精确SPD校验](research/comparisons/2026_08_gppa_nfb/nfb_check.py)；引用原文(2.1)/(2.3)/Assumption3.1(iii)，无需误用全对Proposition3.3。
- **Counterevidence / Objections / Scope**：固定有界度量及ρ>−β是必要门；不排除变度量、别的算法、只保零集或任意lift。C191退化法向集合{0}是投影重合，不能删非零门。NFB结论不是被反驳，反例恰违反其前件；全球先行性未判。

<a id="c202"></a>
## C202-v1 / AUG-NFB-OVERLAP · 非单调普通 PPA 与 NFB 的完整同一子类

- **Status**：`derived-checked`；完整线性图、全部算法等式/初始化及原文下降系数精确复算和独立审查。
- **Exact Statement / Objects / Domain / Quantifiers**：H=Rⁿ，完整F=−Id，普通λ=3，J_{3F}=−Id/2；NFB v1取A=F,C=0,S=Id,M=Id/3,τ=3,θ=1,u₀=0,ζ=0,ζ_M=1/3,ρ=−11/10,μ=1/10,β=100。完整(M+A)可逆、完整图闭、μ+ρ=−1使解锚半单调成立、ρ>−β及所有步长门成立，原式(3.8)下降系数约0.2655881361644759>0。
- **Conclusion**：全部x₀下NFB Algorithm3.7逐步等于同一完整普通PPA，Theorem3.10(ii)覆盖其唯一零点物理R-linear及随附有限长度；C02-v2以γ=1,L=2,ψ(s)=s,κ=1/2又满足全部严格门。二维纯旋转F=K、普通λ=1也有source rate证书μ=1/4,ρ=−1/4,β=τ=θ=1,S=M=Id,ζ=0,u₀=0，完整下降系数1/3；此为C24收敛结论覆盖，因本库该参数直接兼容等1，不称严格C02重合。
- **Definitions / Dependencies / Evidence**：[综合重合](research/comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-overlap)、[专篇§6完整参数与四种算法实例](research/comparisons/2026_08_gppa_nfb/nfb_review.md)、[独立攻击§3](research/comparisons/2026_08_gppa_nfb/independent_attack.md)、[复算](research/comparisons/2026_08_gppa_nfb/nfb_check.py)。原文Assumption3.1、(3.8)及Theorem3.10(ii)全部门已在使用处明列；有限步检查辅助一般线性归纳。
- **Counterevidence / Objections / Scope**：普通PPA还可在非零C和适当memory初始化下与NFB相等，不能把C=0,θ=1,τM=S误写成所有实例必要条件。物理几何尾自动有限长，不能单独创新；source(i)有限维weak=strong但没有自动几何率/有限长。不是对全部非单调图的包含或全球新颖性判断。

<a id="c203"></a>
## C203-v1 / AUG-NFB-STANDARD-LIFT · 标准完整 primal–dual lift 的二次锚压缩

- **Status**：`derived-checked`；逐图值lift、product零锚及固定矩阵压缩直接证明经独立交叉审查。
- **Exact Statement / Objects / Domain / Quantifiers**：实Hilbert H,G，L:H→G有界线性；完整原图逐值等于F=A+C+D+L*BL。标准product总关系K(z,v)=((A+C+D)z+L*v,B⁻¹v−Lz)满足NFB v1 Assumption3.1。每个(z,f)∈gphF可选v∈BLz使((z,v),(f,0))∈gphK；每个s∈zerF可选product零锚(s,v*)。
- **Conclusion**：若I_H:f↦(f,0)，则C201在product空间给〈z−s,f〉≥q〈f,Qf〉，Q=I_H^* S_prod⁻¹I_H固定有界正定；因此原图有固定有界PSD二次锚V=max{0,−q}Q。C201列明的局部失败完整对象，因而也不能通过此标准full-graph product拆分满足原文§4收敛前件。
- **Definitions / Dependencies / Evidence**：[精确lift门](research/comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-lift)、[NFB专篇N9–N11及§4逐结果条件](research/comparisons/2026_08_gppa_nfb/nfb_review.md)、[独立攻击IA-N2](research/comparisons/2026_08_gppa_nfb/independent_attack.md)。外部Notation4.1与Theorem4.10归约3.10的全图量词已核；固定非对角product度量有限检查不代替一般证明。
- **Counterevidence / Objections / Scope**：源全图锚界不要求lift变量靠近零锚；若另立局部lift定理，需新增近锚全图lift门。只保零集、残差不等(f,0)、非线性变坐标、任意别的lift或算法的排除均未获。满足某个product算法也不自动证明投影逐步等原普通PPA；本条排除在此前已经生效。

<a id="c204"></a>
## C204-v1 / AUG-GPPA-PAIR-BV · 无核正则性的完整标量双支同轨道障碍

- **Status**：`derived-checked`；根证明、两名独立接收者的总变差分割重构与边界复算均支持下述精确陈述。
- **Exact Statement / Objects / Domain / Quantifiers**：同一完整C137 cap在η≤0,y>0的两支为(-2√y,0,3y)、(-2√y,0,-5y)。任意有限单值v:R³→R³只满足全部原图点对的〈Δf,Δv〉≥0；不加连续、可测、局部有界、Lipschitz或正ASM常数。其正常分量在整个η≤0,y>0片恒定。因此普通λ1、初值(0,-1,1/64)的非驻定轨道不能满足任何逐步正h_k的GPPA更新，即使允许另选完整F图值。
- **Definitions / Dependencies / Evidence**：[PM1–PM9](research/comparisons/2026_08_gppa_nfb/pair_monotone_barrier.md#pm-proof)；同高对支迫正常核只依赖y，加权同支迫第一核分量非增，跨支给|Δv_normal|≤C|Δy||Δv_first|，网格宽度×有限总变差→0。此证明允许端点/内部跳跃，完整两支和连通区间为承重门；精确Fraction只核有限代数。
- **Generalization / Quantifiers**：[PM-PROFILE](research/comparisons/2026_08_gppa_nfb/pair_monotone_barrier.md#pm-profile) 在切向产品片W×连通正区间I，共同标量切向值(-cφ(y),0)、c>0、φ严格递增且局部Lipschitz、连续异号正常值a₊>0>a₋下成立。跨支加权迫单调性，无正常导数符号门。由规范定义核C141的η≤0,0<y<1及C10每个a>0的指定非驻定正尾；不外推任意向量剖面。
- **Counterevidence / Objections / Scope**：这是同完整F配对核表示的障碍，包含源T1/T2，不证明F无合格核，也不排删支、正则化或任意lift。[C205–C207](#c205)保零集子关系恰能导入上述指定原轨道的收敛，因此不得以本障碍认证收敛新颖性或不可由GPPA证明。C200-v1原ASM陈述保持原身份。

<a id="c205"></a>
## C205-v1 / AUG-GPPA-CAP-RESTRICTION · 保零集正支的 cap 原轨道 GPPA 导入

- **Status**：`derived-checked`；独立反向构造、GPPA专篇接收与根代数复核完成。
- **Exact Statement / Objects / Domain / Quantifiers**：从C137完整F仅删负支，定义完整F₊(ξ,η,y)={(-2√y,-D_y(η),3y)}对y≥0、域外空。zerF₊=zerF=R²×{0}，全部法向输入r≥0的完整J_F₊=J_F，r<0则J_F₊为空。取v=(-2√y₊,0,y₊)、h1。完整pair为1-ASM，F₊⁻¹在0全局R-Lipschitz1/3；完整warped输出为R×(-∞,0]×{r₊/4}若r>0，否则整零片，故所有输入覆盖。
- **Conclusion / Quantifiers**：对原F每个η₀≤0,r₀≥0的普通轨道，预先I=ξ₀+2√r₀、x*=(I,η₀,0)给v(x_k)=x_k-x*，每步为该子关系GPPA选择。源v1 T2(a)给同一原物理序列的R-linear上界与随附有限长。r₀<0的原负支首步之后可导入同一正尾，I=ξ₀+2√|r₀|；r₀=0驻定。
- **Definitions / Dependencies / Evidence**：[完整删支关系与源门](research/comparisons/2026_08_gppa_nfb/sol61_branch_restriction.md#br-cap)、[专篇独立接收](research/comparisons/2026_08_gppa_nfb/sol61_gppa_audit.md)；配对内积=4(Δ√y)²+3(Δy)²≥||Δv||²。有限检查只验证参数、纤维及桥，不代替全图证明。
- **Counterevidence / Objections / Scope**：源率上界1/√3不自动给原精确1/2锐率；η₀>0通常不是此核的原普通选择。它保全零片和指定盆地/尾的原轨道，却改变完整图和负输入完整算法；不反驳C200/C204。但它确实反驳“cap指定轨道的收敛无法借GPPA合法导入”。全球先行性与统一一般定理比较未闭。

<a id="c206"></a>
## C206-v1 / AUG-GPPA-SUPERLINEAR-RESTRICTION · 小窗正支及 clip 尾和核的原轨道导入

- **Status**：`derived-checked`；独立构造及专篇、根接收核全部ASM/coverage/物理桥前件。
- **Exact Statement / Objects / Domain / Quantifiers**：固定C141的0<γ<1,ν>1,A,B>0，0<R<min(1,ν^(-1/(ν-1)))，任意h>0。完整G为正支(-Ay^(γ/ν),τ_{y^(1/ν)}(η)-η,y^(1/ν)-y)在0≤y≤R^ν的全切向图，域外空；零片不变。b(y)=clip(y,0,R)，E(y)=Σ_{j≥0}y^(γν^j)，v=(-hAE(b(y)),0,hb(y))全空间有限。K_R=Σ_{j≥1}ν^jR^(γ(ν^j-1))<∞，m_R=R^(1-ν)/ν-1>0，则全pair为ε-ASM，ε=min(1/(hK_R),m_R/h)>0；G⁻¹全局R-Lipschitz1/m_R。任意输入r的warped正常输出b(r)^ν、第二切向可选η≤0，全部输入覆盖。
- **Conclusion / Quantifiers**：对原完整F每个η₀≤0,0<r₀≤R的普通轨道，I=ξ₀+AE(r₀)和E(r)-E(r^ν)=r^γ给v(x_k)-v(I,η₀,0)=h(x_k-(I,η₀,0))，每步为G-GPPA选择。源T2(a)给同一物理轨道的几何上界与有限长。每个η₀≤0,0<|r₀|<1的原轨道最终进入此固定窗，有限前缀后同结论。
- **Definitions / Dependencies / Evidence**：[完整构造、导数级数与源门](research/comparisons/2026_08_gppa_nfb/sol61_branch_restriction.md#br-superlinear)；在图高y≤R^ν，E对φ=y^(γ/ν)的导数级数一致收敛，差比≤K_R，正常差乘积≥m_R(Δy)²。全部源适用门由此重构，不借原轨道已经收敛作前提。
- **Counterevidence / Objections / Scope**：η₀>0不由此物理桥控制；截断及正支子关系改变完整原图。T2的较弱几何上界不自动给C141精确Q-ν/共同超几何尾、两点选择模及锐下界。C204同完整图障碍仍成立，但不能阻止此导入；一般自然类与全球先行性未闭。

<a id="c207"></a>
## C207-v1 / AUG-GPPA-LOG-RESTRICTION · 可和对数正支的 T1 及额外物理长度桥

- **Status**：`derived-checked`；独立全图构造、积分尾比较、专篇及根接收完成。
- **Exact Statement / Objects / Domain / Quantifiers**：固定C10每个a>1的规范ℓ_a，完整F_{a,+}(t,y)={(-ℓ_a(4y),3y)}在y≥0、域外空，保原零线，非负输入的完整普通J与原F_a同。E_a(y)=Σ_{j≥0}ℓ_a(4^-j y)，E_a(0)=0；v=(-E_a(y₊),y₊)、h1。完整pair配对单调但此核没有任何正ASM常数；全部warped输入覆盖，正常输出r₊/4，逆像在0全局R-Lipschitz1/3且图闭。
- **Conclusion / Quantifiers**：对每个原正初值r₀>0，预先I=t₀+E_a(r₀)，E_a(r)-E_a(r/4)=ℓ_a(r)给v(x_k)=x_k-(I,0)。源T1(c)给正常距趋零；E_a在0连续给同一原物理点收敛。额外正切向尾和与正常望远镜给总物理长度≤E_a(r₀)+r₀。负初值首步后导入正尾，I=t₀+E_a(|r₀|)；零初值驻定。
- **Definitions / Dependencies / Evidence**：[完整对数导入](research/comparisons/2026_08_gppa_nfb/sol61_branch_restriction.md#br-log)；对小y，A=log(e/y),b=log4有A^(1-a)/(b(a-1))≤E_a(y)≤A^-a+A^(1-a)/(b(a-1))，证明有限性、0连续与a>1门，且ASM内积比∼b(a-1)/A→0。有限截断数值不证明无限尾，其尾由此积分严格控制。
- **Counterevidence / Objections / Scope**：有限长来自额外尾和恒等式和坐标单调性，不是源T1单独结论；定制核已编码Dini可和门，不表示外文直接给了本库一般模定理、精确尾或锐选择模。a≤1时E_a对每个正y发散，本构造不存在。原完整双支的C204障碍不变；不能用它断言正面收敛在GPPA外。

<a id="c208"></a>
## C208-v1 / GP-FULL · 广义 PPA 的完整核关系与残差类型

- **Status**：`derived-checked`；完整定义恒等式及独立接收，外部先行性未核。
- **Exact Statement / Objects / Domain / Quantifiers**：实 Hilbert H，固定完整 F:H⇉H、全域单值 v:H→H、λ>0；Q=ran v、A(z)=∪_{v(x)=z}F(x)，图块 Γ 是所声明物理图块的精确像。完整 GPPA 的核输出正好是完整 J_{λA}，没有删纤维；每个核输出有原物理代表。
- **Conclusion**：zer A=v(zer F)、r_A(v(x))≤r_F(x)；核 coverage 只需 Q 上成立。完整核全对反射模在同输入强制核输出/所选值唯一，不强制物理纤维唯一。
- **Definitions / Dependencies / Evidence**：[NGK-1](research/comparisons/2026_08_gppa_nfb/gppa_nonlinear_kernel_theorem.md#ngk-object)逐向证明；[融合入口](research/canonical/generalized_ppa_modulus.md#gpm-objects)；[本轮独立审查](research/audit/GPPA_MODULUS_RECEPTION_2026_10_09.md)。
- **Counterevidence / Scope / Related Files**：非单射核的残差不等式可严格；Q 与 v(zer F) 不自动闭/开/完备，图块不自动等于完整图。核本身不必须单调；逐步变核不是本 Claim。

<a id="c209"></a>
## C209-v1 / GP-MODULUS · 一般模广义 PPA 的三分支能量、有限长度及源 T2 包含

- **Status**：`derived-checked`；空白重建和正文独立读证，严格限本页条件；全球先行性未核。
- **Exact Statement / Assumptions / Quantifiers**：C208 对象，非空闭 Z⊂zer A、开 U、R>0，E={z∈Q∩U:d(z,Z)<R} 的全部 coverage 与 Z 全零锚；同图输入对距≤R 的连续非减零消失反射模 ω；全部实际输出的完整 r_A 真 EB ψ，在选中残差窗口 B(R)/λ≤t̄ 内，ψ 连续严格增。B=(t+ω)/2、C=(t²+ω²)/2、M=ψ(t̄)、g=ψ⁻¹、V=t²+λ²g²。可选锚耗散 a 给 W=V+2λa。
- **Conclusion**：一步 d₊²+s²≤C(d)、s≤B(d)、r_A≤s/λ≤t̄、V(d₊)≤C(d)，可选 W(d₊)≤d²；取 direct 与合法截断 V⁻¹/C、W⁻¹/d² 的最小上界 τ。全窗 τ<t、Hτ(r)=∑B(τʲr) 可和及严格初值留域预算，给全部图块核轨道构造、留域、有限长、闭 Z 中点极限与对应尾。τ≤κt 加 Dini 是充分门；独立能量门 R≤M、C≤qV、q<1 给另一个严格长度预算，不强制 Dini。
- **Source inclusion**：源 ASM 全图与 Q coverage 迫 Z=v(zer F) 单点，取 ω=t、ψ=s/ε、V=(1+λ²ε²)t²；每个 λε>0 都能量收缩，包含固定 v1 T2(a) 的全部核实例。锚 a=εt² 还给 (1+λε)⁻¹ 因子；这只是同前提初等加强。源物理 R-continuity 在其局部残差半径内输送集合距离，未控制非单射纤维。
- **Definitions / Dependencies / Evidence**：[NGK-2–7](research/comparisons/2026_08_gppa_nfb/gppa_nonlinear_kernel_theorem.md#ngk-data)、[完整稿](research/manuscripts/gppa_modulus/gppa_modulus.tex)、[审查](research/audit/GPPA_MODULUS_RECEPTION_2026_10_09.md)。平行四边形、真残差评价域、近极小锚和有限前缀留域独立证明；[有限复算](research/code/gppa_modulus/README.md)不是全称证明。
- **Counterevidence / Scope**：[F55](FAILED_ROUTES.md#f55)反驳孤立 direct 分支的源包含；完整物理轨道结论另用 C210。v1 整篇、所有正则化/改图/lift 不在包含结论。

<a id="c210"></a>
## C210-v1 / GP-PHYSICAL · 真物理 EB 桥、端点反演、复合 Dini 与回缩

- **Status**：`derived-checked`；GP1–27 的条件证明经独立读取，外部先行性未核。
- **Exact Statement / Assumptions**：固定 C208 完整数据；在同一实际输出领圈有真物理 EB 与向前零集距离模，可从 selected residual 的上界认证核距离收缩。另对全部实际端点有连续非减零消失逆/截面模 η，物理输出领圈先于留域认证；或只对允许转移给步界，并另证允许 coverage。
- **Conclusion**：全端点模把核有限长输送成物理 Cauchy 点收敛；最终属于 S 另需闭物理零目标+真 EB、闭图零极限门或 homeomorphic 完整拉回。物理有限长的充分包络门为 ∑η(B(τʲr))<∞，几何采样与 η∘B 的 Dini 等价。仅相邻允许转移模时，点收敛也需该可和步证书；连续模本身不够。强单调核提供 Lipschitz 逆，不自动 coverage/满射。共同严格物理预算+核连续性及唯一物理输出给连续极限回缩；homeomorphic 核回缩拉回只需核有限尾与目标留域。
- **Definitions / Dependencies / Evidence**：[GP1–27](research/comparisons/2026_08_gppa_nfb/gppa_physical_transfer.md#gp-data)、[NGK-8/9](research/comparisons/2026_08_gppa_nfb/gppa_nonlinear_kernel_theorem.md#ngk-physical)、[审查](research/audit/GPPA_MODULUS_RECEPTION_2026_10_09.md)。
- **Counterevidence / Scope**：C197 阻断无纤维控制的物理推断；C214/[F56](FAILED_ROUTES.md#f56)阻断核 Dini 自动物理有限长。全对 η(0)=0 迫单射；非单射只授予明示截面/转移政策。复合 Dini 不声称对任意松包络或个别轨道必要。

<a id="c211"></a>
## C211-v1 / GP-STRICT · 非线性强单调核下的完整双支严格扩展与任意精确 Q 阶

- **Status**：`derived-checked`；完整共轭、双支排除和精确阶经独立复核，外部先行性未核。
- **Exact Statement / Assumptions / Quantifiers**：固定完整 cap/C141 SF/C10 log 图 G，双射非线性 V_{σ,b,c}(ξ,η,y)=(σξ+c sin y,η,y+b tanh y)，σ=±1、b>0、0<c<1；F^V=G∘V，不改图值。σ=+1 为强单调核。完整 J^V=V⁻¹J_GV、全部跨支核 RL 与真残差精确保留；物理 EB 经 g_b⁻¹ 输送。
- **Conclusion**：这些完整关系满足一般模 GPPA 证书。SF 的全部 ν>1、0<γ<1、A,B>0 与足够小同窗下 q=ν/γ、qγ=ν>1；指定 η₀≤0、0<r₀<1 的轨道 rₖ₊₁=rₖ^ν，真实物理点误差 eₖ∼Arₖ^γ，eₖ₊₁/eₖ^ν→A^{1−ν}。可取任意 ν>2。完整公共递增切向剖面与连续异号两支迫任意源配对单调核正常分量恒定，故不能保持这些指定非驻定轨道，即使核不连续、每步任意正步长。
- **Definitions / Dependencies / Evidence**：[完整例子及 SE1–45](research/comparisons/2026_08_gppa_nfb/gppa_strict_extension_examples.md)、C137/C141/C10 对象、C204 的有限变差分割、[独立审查](research/audit/GPPA_MODULUS_RECEPTION_2026_10_09.md)。集中稿另独立证明二维简化完整 SF。
- **Counterevidence / Scope**：排除固定同一完整图、物理变量与算法，不排常量核存在、删支/换图/正则化/lift。C205–C207 保零集删支仍能导入原轨道收敛，homeomorphic 拉回可继续导入；不能声称所有合法证明均失败。一般 qγ 只给上界，精确 Q 阶仅在已匹配例子。源二次能量不是二次收敛阶上限。

<a id="c212"></a>
## C212-v1 / GP-SHELL · 配对单调与非线性弱 EB 的壳层长度证书

- **Status**：`derived-checked`；全时间壳层分割和固定核例子经独立复核，全球先行性未核。
- **Exact Statement / Assumptions**：C209 同图 coverage、闭 Z、零锚、真 EB 与合法窗口；全图 kernel-pair monotone（或全部所用锚对 monotone），0<d₀≤M。rⱼ=2⁻ʲd₀；d₀=0 单独吸收。
- **Conclusion**：Lsh=∑[rⱼ+rⱼ²/(λg(rⱼ/2))] 有限且小于初值留域距离时，核全部轨道留域、有限长并趋 Z。一壳内步平方望远镜，每个越壳步只记一次，跳过壳不收费。ψ=Ks^q 的 q>1/2 是充分门，非必要宣告。
- **Strict witness / Evidence**：完整 F(x)=sgn(x)|x|^p、v=Id、1<p<2，全 coverage、ψ=s^{1/p}、无正 ASM/线性 EB，普通轨道 xₖ∼[(p−1)λk]⁻¹⁄⁽ᵖ⁻¹⁾。同固定核 T2 假设类严格扩大。[NGK-6/10](research/comparisons/2026_08_gppa_nfb/gppa_nonlinear_kernel_theorem.md#ngk-shell)与独立审查。
- **Counterevidence / Scope**：源 T1 仍能证明该标量收敛；改核可恢复 ASM。[LM2012耗散+距离率的dyadic-time推论](research/novelty/2026_10_09/noncalm_coverage_followup.md)已给源合法范围的q>1/2有限长度，本阈值不列首创。原局部合同另用同Z递推/留域，不假定极大扩张保EB。ω=t 的 cutoff RL 只在受检点对等价 monotonicity，不等价未经 cutoff 的全图单调性。

<a id="c213"></a>
## C213-v1 / GP-INEXACT · 完整核输出误差的卷积与非线性物理误差管

- **Status**：`derived-checked`；GI1–13 与显式奇偶反例独立受检，全球先行性未核。
- **Exact Statement / Assumptions**：C208 完整 A，Z=zer A 非空闭，Q_R={z∈Q:d(z,Z)≤R} 的完整单值 T 与全部 coverage，d(Tz,Z)≤θd、||Tz−z||≤B(d)。实际 zₖ₊₁=Tzₖ+eₖ∈Q，||eₖ||≤Eₖ；所有递推 Dₖ≤R。
- **Conclusion**：Dₖ=θᵏD₀+∑_{j<k}θ^{k−1−j}Eⱼ 控制真距离，步界 B(Dₖ)+Eₖ。E≤δ 与 max(D₀,δ/(1−θ))≤R 给 limsup 距离≤δ/(1−θ)。E→0 给距离趋零；核点/长度另需 ∑[B(Dₖ)+Eₖ]<∞。物理输出误差 a 的实际向前模 τ 给 E=τ(||a||)；双射全域逆模 ρ 给物理管 ρ(τ(δ_x)/(1−θ))，必须同域预算。物理长度还需变换后步界可和。
- **Definitions / Dependencies / Evidence**：[完整定理及反例](research/canonical/gppa_inexact_modulus.md#gi-data)、[本轮审查](research/audit/GPPA_MODULUS_RECEPTION_2026_10_09.md)、[精确卷积反代](research/code/gppa_modulus/README.md)。
- **Counterevidence / Scope**：∑E 不自动使任意非线性 B 的步包络可和；持续交替误差 T=z/2 给两个极限且无限长。源 T4 的 F+εv 正则化、解偏移与极限全结论不在本 Claim 自动包含。

<a id="c214"></a>
## C214-v1 / GP-SPIRAL · 半阶逆核下的物理长度锐门及连续回缩

- **Status**：`derived-checked`；完整对象、两点反演模与无限轨道经独立逐式受检，全球先行性未核。
- **Exact Statement / Objects / Domain**：每个 a>1 的 ℝ³ 完整 G_a(w)={(-ℓ_a(4y),0,3y),(-ℓ_a(4y),0,-5y)}，y≥0；负 y 空。固定 λ=1，g(z)=exp(ic/|z|)z、g(0)=0，v=(g⁻¹ tangential,y)、F_a=G_a∘v，c>0；ℓ_a 为明示凹延拓。完整单值 warped coverage、核 RL、真残差与小窗严格兼容成立。
- **Conclusion**：g 及 g⁻¹ 的两点最佳零邻域 Hölder 指数为1/2（对零单点保径且 Lipschitz）；完整 log 核 Dini 门 a>1。取 yₖ=4⁻ᵏy₀、ρₖ=∑_{j≥k}ℓ_a(yⱼ)、xₖ=(g(-ρₖ),yₖ)，核有限长且物理点趋0；1<a<2 的物理步∼c(a−1)/k，长度无限。a=2 明确校准 c=π/(log4)² 仍无限；a>2 半径可和故有限长。此校准完整族的物理长度门恰 a>2，匹配半阶复合 Dini。全输入有显式连续极限回缩。
- **Definitions / Dependencies / Evidence**：[GP28–40 完整证明](research/comparisons/2026_08_gppa_nfb/gppa_physical_transfer.md#gp-spiral)、C10 凹剖面、[独立审查](research/audit/GPPA_MODULUS_RECEPTION_2026_10_09.md)。有限积分剩余界和弦长反代仅作佐证。
- **Counterevidence / Scope**：[F56](FAILED_ROUTES.md#f56)是 C210 无复合步门的障碍；[C219](#c219)已精确分类a=2任意c的共振，不能省略原校准。真残差公式只在非空 y≥0 纤维有限；全域零距离是 |y|。点/回缩不意味着物理有限长。

<a id="c215"></a>
## C215-v1 / GP-REFORM · 二维完整超线性族的正盆地线性共轭与坐标阶边界

- **Status**：`derived-checked`；主代理从完整关系独立重构、反算与边界审查，无新增子代理或外部同行审查；全球先行性未核。
- **Exact Statement / Objects / Domain / Quantifiers**：所有 ν>1、0<γ<1、A>0、0<ρ<1；完整二维 F(ξ,y) 的两个图值为 (-Ay^(γ/ν),±y^(1/ν)−y)，y≥0，负 y 空；λ=1，全部完整 J 为 T(ξ,r)=(ξ+A|r|^γ,|r|^ν)，S=ℝ×{0}。正盆地 V=ℝ×[0,ρ]，E(y)=∑y^(γν^j)、h(y)=1/log(1/y)、零值定义为0，H=(ξ+AE(y),h(y))。
- **Conclusion**：H 为 V 到 W=ℝ×[0,h(ρ)] 的 homeomorphism，HTH⁻¹=(I,u/ν)=J_K，K=(0,(ν−1)u) 定义于全 ℝ²。全域 w=(0,u) 使 (K,w) 全对 ASM 常数 ν−1、全部 warped coverage 与完整 inverse R-Lipschitz 成立；选择 I 保持输入输送同一原全部正盆地轨道，H 固定全部零点。负小初值保原一次首步后导入。物理有限长度由额外已证尾恒等回代；原误差精确 Q-ν 因子 A^(1−ν)，新坐标精确 Q-linear 因子1/ν。
- **Assumptions / Definitions / Dependencies**：上述完整二维对象独立定义；级数有统一几何余尾，不预先假设收敛。源 T2 只在新 K,w 上调用，明确核/物理桥。[完整证明](research/canonical/gppa_reformulation_boundary.md#grb-linearization)及[阶边界](research/canonical/gppa_reformulation_boundary.md#grb-orders)。与 C141 三维对象保持不同身份。
- **Evidence / Related Files**：显示的全部正常输入反演、tail shift、H 逆回代和 all-pairs ASM；[复算](research/code/gppa_scope/README.md)用两种 Decimal 精度和解析余尾反算，有限输出不证明一般量词。
- **Counterevidence / Scope**：H 非 Lipschitz，不能穿过双 Lipschitz 保真合同；没有将负输入第一步共轭成单调更新。否定此见证在任意合法改图下的不可导入性，不否定 C204/C211 同原完整图障碍，不反驳存在另一个不可导入实例的可能性。

<a id="c216"></a>
## C216-v1 / GP-REG · 正则化持续误差的原残差抵消、距离管与源 T4 包含

- **Status**：`derived-checked`；主代理完整重构，精确向量反代、源 PDF 公式目读与退化审查；首次接收无新增子代理审查；后续团队复核见新颖性报告，全球先行性未核。
- **Exact Statement / Objects / Domain / Assumptions**：任意实 Hilbert H、完整 F、全域 L-Lipschitz 核 v（L≥0）且 (F,v) 全图 pair-monotone；λ,ε>0、δ≥0；S=zer F 与 Sε=zer(F+εv) 非空，a=inf_S||v||；F⁻¹ 的 R-continuity 具有残差半径σ及非减ρ，ρ(0)=ρ(0+)=0。每条已存在合法 xₖ₊₁=hat xₖ₊₁+eₖ₊₁、||e||≤δ、v(xₖ)−v(hat xₖ₊₁)∈λ(F(hat xₖ₊₁)+εv(hat xₖ₊₁))。任意初值存在另加正则化 warped coverage。
- **Conclusion / Quantifiers**：正则化核零值cε唯一且||cε||≤a；q=(1+λε)⁻¹、Dₖ=||v(xₖ)−cε|| 满足Dₖ≤qᵏD₀+Lδ(1−qᵏ)/(1−q)。实际原图值fₖ₊₁有||f||≤Dₖ/λ+εa。b=Lδ(1+λε)/(λ²ε)+εa<σ 给limsup d(xₖ,S)≤δ+ρ(b+)；右连续可去+。δ=ε²给bε=Lε/λ²+Lε²/λ+εa，低于源印Bε=4Lε/λ²+3Lε²/λ+εa。L>0利用严格裕度恢复ρ(Bε)而不补正点连续；L=0直接用真实值−εc。每个小ε的合法轨道族给原源T4双极限0。
- **Definitions / Dependencies**：原图值在hat x而不是误差后的x；RS1–13保留所有完整纤维和物理误差。零锚抵消平方是独立证明，核卷积为C213机制的正则化特例。源2608.01584v1 Lemma3、T4仅作比较，不补存在门。[完整证明](research/canonical/gppa_regularized_stability.md#grs-data)。
- **Evidence / Related Files**：[抵消](research/canonical/gppa_regularized_stability.md#grs-proof)、[jump-gauge与T4包含](research/canonical/gppa_regularized_stability.md#grs-tube)、[Fraction枚举/反代](research/code/gppa_scope/README.md)、[本轮实际范围](research/audit/GPPA_PRIORITY_AUDIT_2026_10_09.md#gpa-receipt)。
- **Counterevidence / Scope**：不要求ρ正点连续；+不能无条件删。较小残差预算不保证有平台的ρ给严格较小距离管。不保证物理点或长度，不是逐步εₖ→0算法，不自动包含源T1、其它表示或整篇外文。C213原对象和原稿范围不被改写。[团队先行攻击](research/novelty/2026_10_09/stability_review.md)已核普通Id角有更早物理管，C216非全局最佳；有逆核时另接[C220](#c220)，无逆核时保留本原残差管。

<a id="c217"></a>
## C217-v1 / GP-SATURATION · 保真改写饱和后的存在性严格分离与全球先行性

- **Status**：`open`；全称先行性与改写饱和类比较均未证明，不能从C215反向宣布整体等价。
- **Exact Statement / Objects / Domain / Quantifiers**：待冻结实例空间I=(H,F,v,λ,U,政策P,目标输出O)及允许保真族ℛ；定义Importℛ(I,O)为存在R∈ℛ满足源定理并有严格O回代。目标为每个源实例由新理论处理，且存在一个新实例对所有R∈ℛ都不能导入同一O。全球先行性则逐个精确Claim检查此前同一或等价结果，不能用有限检索证明全世界不存在。
- **Assumptions / Definitions**：必须先固定全图/盆地/尾、原零集、完整选择、双Lipschitz或任意homeomorphism、升维/变核及物理回代门；当前任意ℛ尚未确定，因此不是已良定的总体定理。
- **Dependencies / Evidence**：C209固定核源T2包含，C204/C211同完整图障碍，C205–C207删支导入，C215全正盆地共轭，C216源T4稳定性补充；[量词合同](research/canonical/gppa_reformulation_boundary.md#grb-contract)与[有界先行检索](research/audit/GPPA_PRIORITY_AUDIT_2026_10_09.md#gpa-obligations)。
- **Counterevidence / Objections**：现有cap/SF/log收敛见证不足以证明任意改写不导入；“已有重合”不足以反驳存在其它非导入实例。一般gauge、warped kernel、标量尾和留域已有先行接口，不能单独作全球创新点。当前缺少共同类和穷尽回代规则。
- **Scope / Related Files / Next Action**：限固定核局部算法研究，不判正式全尺度结构稿。优先冻结双Lipschitz且保完整纤维的族，再寻找不导入见证；或对一般目标函数桥作逐定理反查，正文与审查入口如上。

<a id="c218"></a>
## C218-v1 / GP-ALMOST-BRIDGE · 输出真残差的步桥及非 calm 的双 Lipschitz 障碍

- **Status**：`derived-checked`；两次独立重构；最初薄相对域反例已修复复验，不承担全球新颖性。
- **Exact Statement / Objects / Domain / Quantifiers**：实 Hilbert H，同一关系 A、λ>0、非空闭 Z⊂zer A；同一图块有零锚与指定 E 的单值 proximal coverage。全部实际 y=Tz 满足完整真 EB ψ，s=||z−Tz|| 与 s/λ 在同一 gauge 窗。另取 C215 完整二维 SF 的正常输入 z_r=(ξ0,r)→p=(ξ0,0)，ν>1、0<γ<1、A0>0；负面域必须包含该正正常序列，双 Lipschitz H0 在这些输入/输出/锚上合法。
- **Conclusion**：d(z,Z)≤s+ψ(s/λ)，不需最小残差/最近零点取得；接相对步 EB 还须同目标 Fix T∩Λ 保距离。线性反射 L 给 α=1/2、ε=max{0,(L²−1)/2} 的平方 AA 界，所引 LTT-v2 的 ε<1 只允许 L<√3。SF 实际零锚比至少 A0r^(γ−1)→∞，双 Lipschitz 共轭给 (m/M) 倍下界；因此含该序列的域没有任何固定 α∈(0,1)、有限 violation 的 AA 证书。
- **Dependencies / Evidence**：[AB1–5 自足证明](research/canonical/gppa_almost_averaged_bridge.md#gab-data)、[源接口实读](research/novelty/2026_10_09/core_prior_art.md)、[独立复核及修复](research/novelty/2026_10_09/new_claim_review.md)、[独立总攻击](research/novelty/2026_10_09/independent_review.md)。
- **Counterevidence / Scope**：Λ=S 上 T=Id 是 averaged，故不量化任意薄相对域。有限环域斜率不修补整邻管门；不排换 warped 更新、额外核、任意目标函数/升维或一般 homeomorphism。正面残差与线性桥已有先行，不称首创；有限 Fraction 检查不担任全称证明。

<a id="c219"></a>
## C219-v1 / GP-SPIRAL-RESONANCE · 临界完整 GPPA 的整圈共振充要长度判据

- **Status**：`derived-checked`；两份独立审查分别重构全部相邻逆尾常数、径向主步与无限求和；全球优先性未核。
- **Exact Statement / Objects / Domain / Quantifiers**：保持 C214 的完整 a=2 对数双支 G2、λ=1 与双射 twist 拉回 F2,c=G2∘vc；c∈R，0<y0≤e^−2，h=log4、q=log(e/y0)/h>1、yk=4^−ky0、uk=k+q、ρk=h^−2Σj≥0(uk+j)^−2，指定合法完整轨道 xk=(gc(−ρk),yk)。
- **Conclusion**：核有限长、物理点趋零；物理长度有限当且仅当 ch²∈2πZ。非共振步∼2|sin(ch²/2)|/(h²uk)，共振步∼1/(h²uk²)。EM 余项与精确 tail-shift 给相邻 inverse-tail 误差≤701/(1800u⁴)；共振实际步≤h^−2u^−2+|c|u^−3+3yk/4，SR15 给显式剩余总长度预算。
- **Definitions / Dependencies / Evidence**：[SR1–15 完整证明](research/canonical/gppa_spiral_resonance.md#gsr-statement)、[独立敌对审查](research/novelty/2026_10_09/new_claim_review.md)、[独立总审](research/novelty/2026_10_09/independent_review.md)、[源几何先行及范围](research/novelty/2026_10_09/physical_prior_art.md)、[Decimal有限复算](research/code/gppa_novelty/README.md)。
- **Counterevidence / Scope**：只授予指定临界尾轨道，不分类任意初值或 twist 功率。c=0 是恒等核、最佳指数1；c≠0 的射线半阶已有 Fraser先行。原C214校准c=π/h²仍无限长，原身份不变；共振表明复合Dini是统一充分包络而非个别轨道必要门。

<a id="c220"></a>
## C220-v1 / GP-REG-INVERSE · 正则化固定零锚的真实输出逆核距离管

- **Status**：`derived-checked`；独立重构 RI1–12、jump-gauge、标量锐管；零维预算比较边界已修并复验。桥与组合，不称首创。
- **Exact Statement / Objects / Domain / Quantifiers**：沿用 C216 的完整 pair-monotone F,v、全域 L-Lipschitz v、S/Sε 非空、λ/ε>0、δ≥0、a=inf_S||v||、原点 R-continuity 半径σ与非减ρ；每条已存在真实物理误差轨道。追加逆 Lipschitz 门||x−y||≤||v(x)−v(y)||/m，m>0，及独立窗口εa<σ；局部版本须在所用 actual 或 hat 与所选sε的全部点对上预先认证。
- **Conclusion**：固定真实原值−εcε∈F(sε)给 d(sε,S)≤ρ(εa)，无需ρ正点右连续。actual门给 limsup d(xk,S)≤(Lδ/m)(1+1/(λε))+ρ(εa)；hat门给更紧 δ+Lδ/(mλε)+ρ(εa)。若C216的b<σ亦合法可与δ+ρ(b+)取min；若仅εa<σ合法仍能用本分支。δ(ε)→0且δ/ε→0给合法轨道族双极限0。
- **Definitions / Dependencies / Evidence**：[RI1–12 自足证明](research/canonical/gppa_regularized_inverse_branch.md#gri-data)、[源T3完整实读及锐子族](research/novelty/2026_10_09/stability_review.md)、[独立接收](research/novelty/2026_10_09/new_claim_review.md)、[复算说明](research/code/gppa_novelty/README.md)。Id核角恢复2606.01536v1/v2 §3 T3；[本次实际核六月v1](research/novelty/2026_10_09/gppa_source_priority_followup.md)，不是把九月版本当八月前先行。
- **Counterevidence / Scope**：全域门迫单射，不授予满射/coverage。只有actual点对认证不授予hat管；H={0}真实距离0，两预算仍合法但不比较大小。指定仿射对象RI11–12可取等且一般更低，不把本管称逐对象最佳；不推出点收敛/长度，也不改成一条逐步εk算法。

<a id="c221"></a>
## C221-v1 / GP-TAIL-LYAPUNOV · 前验标量尾势、完整 SF 的直接 C¹/KL 分界

- **Status**：`derived-checked`；TL1–24由不同审查者独立重建；先行性与数学成立分开。
- **Exact Statement / Objects / Domain / Quantifiers**：实Hilbert H，Q⊂H，非空闭Z⊂Q，开U，R>0，全部E=Q∩U∩{d_Z<R}输入的完整允许输出覆盖；全部输出满足d(y,Z)≤τ(d(z,Z))、||y−z||≤b(d(z,Z))。b、τ在[0,R]连续非减、零消失、τ(t)<t。初值r=d(z0,Z)<R的前验标量L(r)=∑b(τʲr)有限且严格小于d(z0,H∖U)。允许多值，不假定Q完备。
- **Conclusion**：L在[0,r]连续，Φ=L∘d_Z对每个输出有Φ(z)−Φ(y)≥||z−y||；显式不变集K={z∈Q:d_Z≤r,||z−z0||+Φ(z)≤L(r)}先保证coverage可续再保证全轨道留域、有限长并趋原Z∩U，尾≤L(τᵏr)。仅all-pairs RL的唯一连续核图另可延拓到clK满足完整域Caristi门；扩张不是Q外新GPPA覆盖。C209几何能量门R≤M、Cω≤qV、q<1也由B²≤Cω和未触发inverse cap给此标量尾≤√(qV(r))/(1−√q)。物理步势另需全部允许物理步模可和及C210目标/留域门。
- **Exact SF sector**：λ1，完整二维双支F(ξ,y)={(-A0y^(γ/ν),±y^(1/ν)−y)}，y≥0、负y空；ν>1、0<γ<1、A0>0、T(ξ,r)=(ξ+A0|r|^γ,|r|^ν)。γ≥ν/(2ν−1)时β∈[1+γ/ν,2γ]，同原坐标f=|r|^β在全signed collar满足ABS固定H1/H2、函数注意聚点H3和显式KLφ(s)=s^(1/β)，给全部轨道有限长/点收敛；等号成立。严格低γ时，在任何ℝ×(-ρ,ρ)上不存在对全部正输入/全部ξ满足固定正H1/H2的C¹目标，梯度输出覆盖与零线常值给指数矛盾。
- **Dependencies / Evidence**：[自足TL1–24](research/canonical/gppa_tail_lyapunov_bridge.md#gtl-data)、[独立范围](research/audit/PRIORITY_FOLLOWUP_RECEPTION_2026_10_09.md)、[实际先行导入](research/novelty/2026_10_09/noncalm_coverage_followup.md)。核接口保完整union真残差的合法评价窗；ABS只对显示SF sector合法，不以一般势代替KL/subgradient门。
- **Counterevidence / Scope**：不声称Caristi原文逐字给完整GPPA定理，不从一级势自动推出KL，不把C¹ no-go扩到一般lsc、其它坐标/metric、单轨道证书或有界切向collar。C218非calm/AA障碍与本正面旧KL导入并存。变步族需共同b/τ及全部coverage，固定λ不能自动推出。

<a id="c222"></a>
## C222-v1 / SHARP-LIP-REALIZATION · 任意 Hilbert 紧零集的精确 Hölder 预算和全域单值 Lip 原算子

- **Status**：`derived-checked`；SHLR1–21边界、反演、符号、D0和graph-max经不同审查者独立复核；精确发表优先未认证。
- **Exact Statement / Objects / Domain / Quantifiers**：任意实Hilbert H、非空紧K⊂H、λ>0、0<γ<1、0<η<1，D=diamK，Q=clconvK。存在全域单值Lipschitz F:H→H，zerF=K，LipF≤(1+η)/(λ(1−η))，sup||F−(Id−P_Q)/λ||≤ηD/λ。
- **Conclusion**：完整Cayley C的值域包含于Q、FixC=K、最小全域γ-Hölder常数恰D^(1−γ)。每个L≥D^(1−γ)、L>0的同(λ,L,γ)全尺度RL类内graF graph-maximal，包括D=L^(1/(1−γ))边界。D0用常值C与F(u)=(u−k0)/λ，逼近误差0。未声称原F强单调或极大单调。
- **Construction / Dependencies**：平方距离混合E(y)=−αd(y,K)²(y−k0)/D²、0<α≤min((1−γ)/6,η/3)，Hilbert凸包方差余量支付精确预算；R=(Id+E)∘P_Q、G=(Id+R)/2强单调/全域Banach反演、F=(G⁻¹−Id)/λ。完整p覆盖使同参数RL增加点被零输入差迫等同；参照符号必须为+(Id−P_Q)/λ。[完整正文](research/canonical/sharp_holder_lipschitz_realization.md#shlr-object)。
- **Evidence / Scope**：[接收记录](research/audit/PRIORITY_FOLLOWUP_RECEPTION_2026_10_09.md)、[正式TeX与旧构造比较](research/novelty/2026_10_09/structure_priority_followup.md)。旧Goebel2016混合未陈述平方距离精确边界；本次独立推导不倒归旧文。只给compactK充分实现，不把C04有限维必要性扩到无限维，不同时预设正向纤维。最小预算达到性不同于η→0极限保持固定集。


<a id="c223"></a>
## C223-v1 / CM-FIXED-POINT-FREE-NO-POWER · 无共同固定点与精确零集的快率反例

- **Status**：`derived-checked`；[FP1–FP21 自足证明及实际接收范围](research/topics/random_markov/fixed_point_free_no_power.md#fpf-theorem) 经两路独立逐门接收及精确有限复算；外部发表优先未核。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：固定一个紧可数 H⊂ℝ，每个 n≥1 的三点块为 t_n+δ_n{0,1,2−e_n}，另有原点，其中 t_n=2⁻ⁿ、δ_n=2⁻³ⁿ⁻¹⁰、e_n=δ_nⁿ；T 块内为 (1,0,1)，原点固定。G=H×{0,1}，四个 F_ij(x,z)=(T^i x,j)，p_0j=7/16、p_1j=1/16，每步新指标独立。原 Ψ 遍历全部不变目标及对应输入 W₂ 最优计划、同一指标；不存在共同固定点，Ψ⁻¹(0)=I；期望 almost-firm 以 α=1/2、τ=1、ε=45/64<1 在全部 G×G 成立。
- **Conclusion / Scope**：Πμ=[(T#μ_x+T#²μ_x)/2]⊗β、β=(δ₀+δ₁)/2 为不变极限；L=5/4，C=√2 L²(1+L²)、r=√(7/8) 对全部 μ 和 k≥0 给 W₂(μPᵏ,Πμ)≤Crᵏd_W₂(μ,I)。但同一 barπ=δ₀⊗β 的每个正半径球内，每个 q,K,a>0 都有 μ 使 W₂(μ,barπ)<a 且 d_W₂(μ,I)>KΨ(μ)^q。
- **Definitions / Dependencies / Evidence**：[FP2–FP8](research/topics/random_markov/fixed_point_free_no_power.md#fpf-source) 固定完整对象与源参数；[FP9–FP10](research/topics/random_markov/fixed_point_free_no_power.md#fpf-zero) 用位移单射与紧联合最优可行集取得证明 exact-zero；[FP11–FP16](research/topics/random_markov/fixed_point_free_no_power.md#fpf-rate) 从 T³=T 自足导出全部初律相对率及 k=0；[FP17–FP21](research/topics/random_markov/fixed_point_free_no_power.md#fpf-no-power) 对全部不变目标支撑给下界，合法输入最优见证有 d=(1−e_n)δ_n/√2、0<Ψ≤δ_nⁿ⁺¹/4。C143/C144 只提供构造动机，不作为正文缺失步骤的依赖。
- **Counterevidence / Objections / Related Files**：[F64](FAILED_ROUTES.md#f64) 记录完整 C143 直接乘刷新仍有假零的 fatal 机制及本例的中点删除修补。本条仅给统一相对 R-linear，不继承 C143 B8 的一步距离收缩；不反驳一般 gauge、不声明各分支单独 almost-firm、凸/连通 G 或样本路径收敛。[代码及实际有限结果](research/code/fixed_point_free_no_power/README.md) 仅为精确有限证据；无限量词由证明承担。


<a id="c224"></a>
## C224-v1 / SPARSE-AUTO-REGULARITY · 非零局部极小点的锐自动正则性

- **Status**：`derived-checked`；独立实读与重建，包括 p=3/2 四阶等号后的六阶排除。发表优先未认证。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：任意有限维 A∈R^(m×n)、b∈R^m、eta>0，A无零列，1<p≤3/2；Phi_p(x)=0.5||Ax−b||²+eta(||x||₁−||x||_p)，F=partial_lim Phi_p。对**每个非零局部极小点** xbar，I=supp xbar，所有 inactive j 有 |(Aᵀ(Axbar−b))_j|<eta，H_I=A_IᵀA_I−eta Hess||xbar_I||_p正定，因此 A_I满列秩、|I|≤rank A。无RIP/泛性/预设SOSC或EB。锐3/2仅指active-PD；C228分别给strict comp的1<p<2与support独立的全部有限p>1范围。
- **Definitions / Dependencies / Evidence**：[对象及完整证明](research/topics/sparse_recovery/automatic_regularity.md#sr-object)以Pearson平方恒等式和端点六阶展开自足证明；[实际有限复算](research/code/sparse_regularity/README.md)。C226给孤立性、强真残差线性EB和完整近端后果。
- **Counterevidence / Scope**：A无零列与c=Aᵀb是真前件；零列例、原点与非极小驻点明确分开。不将局部极小点定理提升为全部驻点/全部PPA极限或真实信号恢复。[文献已读范围与未闭门](research/LITERATURE.md#lit-sparse-automatic-threshold)不认证全局首创。

<a id="c225"></a>
## C225-v1 / SPARSE-SHARP-THRESHOLD · 3/2上侧的严格极小点退化族

- **Status**：`derived-checked`；全空间径向消元、正四阶下界、局部驻点孤立性均独立受检。
- **Exact Statement / Quantifiers**：对每个3/2<p<2，存在二维可逆A、b、eta=1和非零**严格局部极小点**xbar=(1,1)，active Hessian奇异。R=2^(1/p)，Gram径向/切向特征值alpha和beta=R(p−1)/2，c=Qxbar+(1−R/2)(1,1)，c4=−(p−1)(2p−3)(p+1)/24<0，alpha>beta²/(−4R c4)。真正径向极小化后 reduced目标为K t⁴+O(t⁶)，K=−R c4−beta²/(4alpha)>0。
- **Conclusion / Evidence**：[完整构造与全空间严格极小证明](research/topics/sparse_recovery/automatic_regularity.md#sr-sharpness)；对S=zerF的同一真残差，所有指数q>1/3的局部强EB均失败；先证明缩窗后唯一驻点，再比较距离。与C224共同认证(1,2)范围内自动active正定的锐阈值3/2。
- **Scope / Open**：不宣称全部p>3/2模型有统一指数1/3；固定p=7/4实例的匹配EB及实际fullPPA慢尾现由C227独立闭合；不将其扩大到此族全部p或全部上侧模型。径向极小化曲线不默认为PPA不变曲线，径向轴初值不可一并宣称慢尾。

<a id="c225-v2"></a>
## C225-v2 / SPARSE-SHARP-THRESHOLD-ALL-FINITE · 全部有限上侧指数的退化严格极小族

- **Status**：`derived-checked`；两组独立重建并交叉攻击 p=2、p>2 与大有限 p；不认证发表优先。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：对每个实数3/2<p<infinity，存在二维可逆A、b、eta=1和非零严格局部极小点xbar=(1,1)，同一least-squares Phi_p的active Hessian奇异。令R=2^(1/p)，beta=R(p−1)/2，c4=−(p−1)(2p−3)(p+1)/24，alpha0=3R(p−1)/(2(2p−3)(p+1))，任取alpha>alpha0；Q径向/切向谱为alpha,beta，A=Q^(1/2)，c=Qxbar+(1−R/2)(1,1)，b=A^(−T)c。
- **Conclusion / Definitions / Dependencies**：H谱{alpha,0}；正支撑邻域实解析径向IFT给h_*(t)=−beta t²/(2alpha)+O(t⁴)、V(h_*(t),t)=Kt⁴+O(t⁶)，K=−Rc4−beta²/(4alpha)>0。xbar局部唯一驻点，每个q>1/3的强真残差EB失败，缩球后同样排到完整zerF的该指数界。alpha=2alpha0给K=R(p−1)(2p−3)(p+1)/48。
- **Evidence / Related Files**：[完整v2证明](research/topics/sparse_recovery/automatic_regularity.md#sr-sharpness-all-p)、[独立接收与曲径机制](research/audit/SPARSE_THRESHOLD_RECEPTION_2026_10_09.md)、[精确Fraction/Decimal80复算](research/code/sparse_regularity/upper_family_verify.py)。与C224共同给全部有限p>1的锐active-PD阈值。
- **Version / Counterevidence / Scope**：只将C225-v1的存在量词3/2<p<2扩到全部有限p>3/2；v1的原陈述与证据保留。p=infinity不在范围；不把C226显式p<=3/2常数扩到上侧，不把C227固定实例matching EB/真实PPA尾推广到此全族或所有上侧模型。邻域依赖p，不声称统一指数或统一窗口。发表优先受重点原文及相关引用链正文缺口限制，见[有范围的优先裁决](research/audit/SPARSE_PRIORITY_AUDIT_2026_10_09.md#renewed-priority-check)；不以内部数学接收认证首创。

<a id="c226"></a>
## C226-v1 / SPARSE-COMPLETE-PROX · 可计算窗口、完整纤维与变步局部线性率

- **Status**：`derived-checked`；global subgradient界、全部远输出排除、独立coverage、explicit L_H与共同正步长区间均受检。属于自动结构后的定量后果，不自称独占机制。
- **Exact Statement / Dependencies**：C224同一模型与固定xbar，正文显示rho由active最小坐标、R、inactive严格余量delta、Gram行范数、h_min及Hessian Lipschitz上界计算，m=h_min/2（单active坐标可取Gram曲率）。M=||Qxbar−c||+||Q||rho/4+eta(sqrt(n)+n^(1/p−1/2))；0<lambda_min≤lambda_max、lambda_max M<rho/2，0<r<min(rho/4,lambda_min delta/2)，满support时省略delta门。
- **Conclusion / Objects / Quantifiers**：全部lambda∈[lambda_min,lambda_max]、全部输入z∈B_r(xbar)，**完整**J_(lambda F)(z)非空唯一且等于全球prox argmin，全部完整输出一步识别support/sign并留B_r，距离收缩因子≤(1+lambda_min m)^−1。任意该区间步长序列给唯一普通PPA及统一局部几何率。正文rho窗强真残差EB常数max(1/m,2rho/delta)，并给xbar孤立驻点与严格极小。
- **Evidence / Scope**：[自足完整近端证明](research/topics/sparse_recovery/automatic_regularity.md#sr-full-resolvent)、[共同区间](research/topics/sparse_recovery/automatic_regularity.md#sr-uniform-steps)、[代码范围](research/code/sparse_regularity/README.md)。先证明all-output唯一，再用prox全球极小存在取得coverage与等式。常数仅对固定数据/极小点，不对全部实例统一；保守半径不声称最佳，不授予任意初值到极小点或全局最优。


<a id="c227"></a>
## C227-v1 / SPARSE-QUARTIC-COMPLETE-DYNAMICS · 指定上侧实例的锐真残差与真实完整近端慢尾

- **Status**：`derived-checked`；两路独立重构与交叉审查已关闭所有显示数学义务；发表先行仍未认证。
- **Exact Statement / Objects / Domain / Assumptions**：固定p=7/4、eta=1、R=2^(4/7)、Q=R/16[[19,13],[13,19]]、xbar=(1,1)、c=(1+3R/2)(1,1)、A=Q^(1/2)、b=A^(−T)c；Phi=0.5||Ax−b||²+||x||₁−||x||_(7/4)，F=partial_lim Phi定义于全部R²。B={x=(1+h+t,1+h−t):|h|,|t|≤1/32}，U=闭B_(1/64)(xbar)。完整J始终允许全部R²输出。
- **Quantifiers / Conclusions**：B中xbar严格极小且唯一驻点，active Hessian谱{2R,0}；全部x∈B有||x−xbar||≤(512/R)^(1/3)r_F(x)^(1/3)，每个q>1/3的强局部真残差界失败；U上到全部zerF的距离等于||x−xbar||。全部0<lambda≤1/128和全部z∈U，完整J非空唯一、等于全局prox并留U。固定任一该lambda及任意x0∈U，真实完整PPA唯一并收敛；t0≠0时h_k/t_k²→−3/32、sqrt(k)|t_k|→sqrt(128/(13lambda R))、sqrt(k)||x_k−xbar||→16/sqrt(13lambda R)；t0=0时t_k=0、h_k=(1+2lambda R)^(−k)h0。
- **Dependencies / Mechanism / Evidence**：[自足证明](research/topics/sparse_recovery/sharp_instance_dynamics.md#sd-theorem)：复解析Cauchy余项证书→D≥R(h²+t⁴)/64；全域有界limiting penalty subgradient先排远输出；独立全局prox存在+局部prox Hessian正定→完整单值/等式；star恒等式留域；真实二维递推的非循环affine跟随→逆平方增量极限。它不调用C226的active-PD。审查见[完整近端与轨道](research/audit/SPARSE_COMPLETE_DYNAMICS_REVIEW_2026_10_09.md)及[阈值组交叉接收](research/audit/SPARSE_THRESHOLD_REVIEW_2026_10_09.md#sr-cross-dynamics)，复算见[代码说明](research/code/sparse_regularity/README.md)。
- **Counterevidence / Scope / Related Files**：临界曲线非PPA不变曲线，见[解析障碍](research/topics/sparse_recovery/sharp_instance_dynamics.md#sd-critical-not-invariant)及F66。几何径向轴单列；不宣称所有初值慢尾、任意变量步的同一常数、全部p>3/2统一指数、实际残差渐近常数或最佳窗口。可审阅集中稿见[论文源](research/manuscripts/sparse_regularity/sharp_sparse_regularity.tex)。

<a id="c228"></a>
## C228-v1 / SPARSE-WIDE-STRUCTURE · strict comp与support独立的独立范围

- **Status**：`derived-checked`；独立二阶重构与边界攻击通过，不认证新的发表优先。
- **Exact Statement / Objects / Quantifiers / Assumptions**：任意有限维least-squares Phi_p=0.5||Ax−b||²+eta(||x||₁−||x||_p)、eta>0、A无零列。对每个非零局部极小点，任意有限p>1均有A_supp(xbar)满列秩；若1<p<2，则全部inactive first-order inequalities严格。两个范围各自固定，3/2不是这两项的阈值。
- **Dependencies / Evidence / Conclusion**：[独立范围证明](research/topics/sparse_recovery/automatic_regularity.md#sr-wide-ranges)由active二阶PSD、norm Hessian精确径向核、c=Aᵀb的Euler排除，以及inactive t^p下降证明。无RIP、无SOSC、无预设EB。不同于C224的active-PD锐阈值。
- **Counterevidence / Scope / Related Files**：零列、原点、非极小驻点与不兼容任意线性项保留原例外；[独立重建](research/audit/SPARSE_THRESHOLD_REVIEW_2026_10_09.md)。已核2015 p=2先行，不将all-p机制包装为锐3/2发现；精确优先及范围见[文献审查](research/audit/SPARSE_PRIORITY_AUDIT_2026_10_09.md)。

<a id="c229"></a>
## C229-v1 / SPARSE-SEXTIC-BOUNDARY · 上侧六阶严格极小点的锐真残差指数1/5

- **Status**：`derived-checked`；两组独立重构并接收最终规范与英文转录，有限Fraction系数复算另列，不认证发表优先。
- **Exact Statement / Objects / Domain / Assumptions**：固定p=3、eta=1、R=2^(1/3)、Q=R/8[[5,−3],[−3,5]]、A=sqrt(R)/4[[3,−1],[−1,3]]、c=(1−R/4)(1,1)、b=2(1−R/4)/sqrt(R)(1,1)，故A可逆、AᵀA=Q、Aᵀb=c。原Phi=0.5||Ax−b||²+||x||₁−||x||₃、F=partial_lim Phi、S=zerF和r_F=dist(0,F(x))均在全部R²定义。
- **Quantifiers / Conclusions**：xbar=(1,1)为局部孤立驻点和严格局部极小，activeH谱{R/4,0}。存在a,C>0对全部||x−xbar||<a有||x−xbar||≤C r_F(x)^(1/5)；每个q>1/5和每个K,a>0均有该球内非零点违反q界。缩球后d(x,S)=||x−xbar||，故对完整stationary set同样匹配/锐。正坐标径向消元g(t)=−2t²−2t⁴+O(t⁶)，约化Phi差=Rt⁶/3+O(t⁸)，真残差沿g为sqrt(2)R|t|⁵(1+o(1))。
- **Definitions / Dependencies / Evidence**：[完整自足证明](research/topics/sparse_recovery/sextic_boundary.md#sx-data)的原模型、解析IFT、径向Taylor下界及S7二维匹配估计；[精确复算](research/code/sparse_regularity/sextic_boundary_verify.py)、[最终接收](research/audit/SPARSE_FINAL_RECEPTION_2026_10_10.md)。不依赖C227的残差或输出定义。
- **Counterevidence / Scope / Related Files**：位于C225族p=3、alpha=alpha0，不变更alpha>alpha0旧结论；直接排全部上侧统一matching1/3。此例常数仅局部存在，不声称显式完整近端盆地或任何真实PPA尾。作为核心3/2阈值的范围补证，不膨胀为新的首创中心。

<a id="c230"></a>
## C230-v1 / SPARSE-QUARTIC-KL · 指定四阶例的锐KL3/4与经典阶上界

- **Status**：`derived-checked`；独立重构最终规范/英文normal form、梯度转换、下降及标量barrier，无未闭数学义务。
- **Exact Statement / Objects / Domain / Quantifiers**：C227同一固定原least-squares模型、原F/r_F和xbar，不改任何数据。存在小邻域N与c_*>0使r_F(x)≥c_*[Phi(x)−Phi(xbar)]^(3/4)对全部x∈N成立；任意0≤theta<3/4的同形正系数局部界均失败。任一固定0<lambda≤1/128和任一x0∈U的已认证完整PPA，能量O(k^(−2))，点距O(k^(−1/2))，包括径向轴（只给上界）。
- **Definitions / Dependencies / Evidence**：[自足证明](research/topics/sparse_recovery/sharp_instance_dynamics.md#sd-kl)：exact analytic splitting和局部微分同胚，能量比较v²+t⁴、真实残差比较|v|+|t|³；曲线反向见证；C227完整globalprox/收敛使全部轨道永久进入小N，prox下降给e_k−e_(k+1)≥a_lambda e_(k+1)^(3/2)，barrier B/(n+1)²且B≥max(e0,36/a_lambda²)闭合阶。经典ABS的H1–H3和KL at cluster逐项映射见[一手比较](research/audit/SPARSE_PRIORITY_AUDIT_2026_10_09.md#final-submission-source-check)；此证明无需导入其收敛定理。
- **Counterevidence / Scope / Related Files**：KL常数只在可缩小N存在，不宣称整个显式B的新常数。经典KL确能处理此例的阶，不声称不可替代；该阶界不推出C227精确非轴常数，不排远完整输出，不将几何轴称为matching慢尾。[最终独立接收](research/audit/SPARSE_FINAL_RECEPTION_2026_10_10.md)。标准KL后果不作为独立发表创新。


<a id="c231"></a>
## C231-v1 / TOPOLOGICAL-COMPLETION · 吸引零簇的全局完成指数缺额

- **Status**：`derived-checked`；两位Astra逐段核TC1–TC11与一手指数接口，球/管换空间接口已显式补齐；发表优先未认证。
- **Exact Statement / Objects / Domain / Quantifiers**：任意有限维H=R^n、λ>0、非空紧C²无边界嵌入流形M、0<ρ<reach(M)、0≤θ<1；整管连续T固定M且d(Tp,M)≤θd(p,M)。C0=2T−Id在整管为L-Hölder、0<γ<1。任意全域有限同指数Holder常数Ĉ延拓C0；完整Fhat由全Minty输入参数化。
- **Conclusion / Scope**：完整Jhat=T_hat=(Id+Ĉ)/2，graph-maximal于固定新参数；全部固定集紧，管内恰M，管外额外紧簇K有指数1−χ(M)，局部M指数χ(M)。χ(M)≠1强制新增零点；若M为全部零集则χ(M)=1必要。多个不交吸引簇覆盖完整零集时Euler之和1。显示球面族恰加一个孤立补偿零点，q3真EB只在球面输出窗。
- **Definitions / Assumptions / Dependencies**：[TC1–TC3保真合同](research/canonical/topological_completion_balance.md#tcb-contract)与[LIT-BG-INDEX](research/LITERATURE.md#lit-bg-index)；光滑管独立形变回缩，不由C11普通回缩导出。全域次线性提供大紧球自映射，同常数延拓存在可用HE-EXT但必要性结论允许任意有限新常数。
- **Evidence / Related Files**：[完整证明和显式实例](research/canonical/topological_completion_balance.md#tcb-balance)、[TC7–TC11](research/canonical/topological_completion_balance.md#tcb-sphere)、[可复算代码](research/code/topological_completion/verify.py)与[结果](research/code/topological_completion/results.json)；有限计算只核算术/边界，不替代指数定理。
- **Counterevidence / Objections**：C231自身不证明χ=1充分性；C233已另闭连通管外/有限新常数分支，C236另闭逐分量缺额和锐零点数量。一般紧ENR未自动有同一不变紧管。输入管resolvent保真不保输出完整F纤维，也不自动继承真EB。局部RL、单轨道、非单射GPPA或无限维不能直接调用。原点是补偿repeller，不满足球面窗同一q3证书。不反驳C04任意紧纤维实现。

<a id="c232"></a>
## C232-v1 / TANGENTIAL-AREA · 完整PPA的二阶有向面积点收敛分类候选

- **Status**：`candidate`；完整对象与Abel草案经主代理重构、构造者最终核读并给显式余项；尚缺未参与构造的独立接收，一般原生判据/发表先行均开放。
- **Exact Statement / Objects / Domain / Quantifiers**：所有p>0、ω实数，R^4的T(w,z,r)=(w+d(r),z+0.5Im(conj(w)d(r)),r/(1+|r|))，d(r)=|r|^p exp(iω/|r|)、零值0。完整F=T^{-1}−Id定义于slab |r|<1且外部空值；λ1。对每个非零正负r0和每个切向初值，法向尾精确(t0+n)^{-1}。
- **Conclusion / Scope**：完整J_F=T全域单值、S=R³×{0}、真EB |r|≤||F||^{1/p}，0<p<2时matching。非2π共振时w收敛且z_N−0.25cot(ω/2)Σ(t0+n)^{-2p}有有限极限；预计由显示Abel界给全部点/长度分类。非π整数相位点收敛iff p>1/2；反向共线所有p>0点收敛；同向共线iff p>1；有限长度所有相位iff p>1。r0=0固定，另列。
- **Definitions / Dependencies / Evidence**：[TA1–TA5](research/canonical/tangential_area_seed.md#ta-object)、两次Abel和显式可和余项、[完整包含与相位复算](research/code/tangential_area/verify_area.py)及[结果](research/code/tangential_area/area_results.json)。经典Lie-bracket控制为机制祖先，未将其当新发现。
- **Counterevidence / Objections / Related Files**：不满足旧严格兼容门，不能作为其反例。sharp全对RL指数尚缺独立正文；发散轨道离开有界切向窗。一般系统高阶交换子、留域、状态依赖余项和扰动鲁棒性未闭。该编码例的正确性不自动证明一个新原生框架的价值。


<a id="c233"></a>
## C233-v1 / ZERO-PRESERVING-COMPLETION · 连通管外的 Euler 必要充分性

- **Status**：`derived-checked`；三路独立重构及最终正文接收；同常数与发表优先未认证。
- **Exact Statement / Objects / Domain / Quantifiers**：任意n≥2、λ>0、非空紧C²无边界嵌入M、0<ρ<reach(M)、指定整管连续T0逐点固定M且d(T0p,M)≤θd(p,M)，0≤θ<1；C0=2T0−Id为L-Hölder、0<γ<1。存在大球含整管于内部，其管外W连通。在该同一指定数据下，χ(M)=1 iff 存在某个有限新常数Lhat的全域γ-Hölder完成保持整管完整T与全部零集M；还可取Chat紧支撑。
- **Definitions / Dependencies / Conclusion**：[共享对象](research/canonical/zero_preserving_completion.md#zpc-data)、C231必要性、HE-EXT、Hopf degree-zero extension（紧连通定向W、全部诱导边界次数0，允许连续数据及不连通边界）。余维至少二保证W连通。没有全域单值F或全局吸引结论。
- **Evidence / Counterevidence / Scope / Related Files**：[完整证明](research/canonical/zero_preserving_completion.md#zpc-sufficiency)把内指数χ与外次数1相减，连续无零延拓经全域HolderCb和collar精确拼接提升；非Lip数据不漏接口。有限新Lhat存在不等于Lhat=L或统一/最佳常数。不连通W不能仅核总次数。[独立接收](research/audit/ZERO_PRESERVING_COMPLETION_REVIEW_2026_10_11.md)。

<a id="c234"></a>
## C234-v1 / RP2-COMPLETE-RLEB · 不可缩零流形的保真完成与锐三次真EB

- **Status**：`derived-checked`；完整前向纤维、法向公式和全称残差经三路攻击；有限几何复算另列。
- **Exact Statement / Objects / Quantifiers / Assumptions**：H=Sym_0(3)≅R5，Frobenius范数；M={qqᵀ−I/3:||q||=1}≅RP²，reach≥1/2，χ1但H1(Z)=Z/2。ρ=1/8，整个Nρ指定T0=Π+d²(Id−Π)。每个0<γ<1有C233保整管、保全部零集的有限新常数完成。固定任意λ>0和任一上述完成，完整F按Z1；任意y∈N_(ρ³)，r=d(y,M)^(1/3)，完整真残差恰(r−r³)/λ。
- **Conclusion / Scope**：d(y,zerF)≤[λ/(1−ρ²)]³r_F(y)³，任何q>3同窗EB失败；γ>1/3可缩尺度认证局部RLEB。全部整管初值的唯一完整PPA保持Π，r_k=r0^(3^k)，极限Πp0，总长r0。允许管外前像，但它们都不能降低残差。没有全域EB/全域兼容/全域收敛或全域F单值声称。
- **Dependencies / Evidence / Counterevidence / Related Files**：[自足矩阵模型与全部纤维证明](research/canonical/zero_preserving_completion.md#zpc-rp2)、C233、Hatcher RP² cellular chain；[代码及实际范围](research/code/zero_preserving_completion/README.md)。全域完成为存在式，不提供闭式Hopf延拓器；精确常数与发表先行仍开放。

<a id="c235"></a>
## C235-v1 / GLOBAL-ATTRACTION-RETRACTION · 严格投影管下全域距离趋零强迫可缩

- **Status**：`derived-checked`；自足有限覆盖/回缩证明，三路独立接收。
- **Exact Statement / Objects / Domain / Quantifiers**：共享对象下任意连续T:H→H保整个T0；若全部x∈H有d(T^k x,M)→0，则M可缩；非空紧无边界光滑M只能单点。不需点收敛、有限长、Hölder或单射。
- **Conclusion / Assumptions / Dependencies**：严格管前向不变、投影回缩、T逐点固定M为承重前提。紧凸球上的逐点有限进入由compactness给统一N，ΠT^N为真回缩，自足收缩M。正维闭流形模二顶同调非零调用Hatcher3.26。次线性有限全域Holder完成使全部轨道有界；若M非可缩且FixT=M，则存在永不入闭管的有界非收敛轨道，ω极限是无固定点的非空紧不变集，与闭管有正距离。
- **Evidence / Counterevidence / Scope / Related Files**：[证明及组合](research/canonical/zero_preserving_completion.md#zpc-global)。这是额外全局吸引合同，不反驳C233的保零完成；不声称周期或混沌，不把经典回缩机制称全球首次。[接收范围](research/audit/ZERO_PRESERVING_COMPLETION_REVIEW_2026_10_11.md)。

<a id="c236"></a>
## C236-v1 / SHARP-COMPLETION-COST · 分量缺额的锐新增零点数量

- **Status**：`derived-checked`；首次提交为主代理显示推导；后续已独立重构次数、模型、连通、拼接与完整图，见预算门接收记录；发表优先未认证。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：每一组C233共享整管数据，n≥2，但不要求W连通；固定整个C0、γ与λ，允许选择某个有限新常数，不预先给定上界。足够大球扣管得有限个W_j；边界内给D0/||D0||、外给p/R，按诱导定向算δ_j，总和1−χ(M)。任意位置q_j可在各分量内部指定。
- **Conclusion / Scope**：保整个局部完整J的全域γ-Hölder完成类中，管外新增有限零点的最小数量为#{j:δ_j≠0}，每个非零分量可恰一个点、指数δ_j。若全部新增点的T在邻域C¹且det(I−DT)≠0，最小数量为Σ|δ_j|，各分量点指数全同号。均可取Chat紧支撑并指定点位置。无新增零点iff全部δ_j=0；W连通时一般最小0/1、非退化最小|1−χ|。
- **Definitions / Dependencies / Evidence**：[SC1–SC7完整证明](research/canonical/sharp_completion_cost.md#scc-sharp)：C231局部指数/次线性外次数，逐分量degree下界，SC6任意整数单点模型及正则原像定向计数，去球后的连通性/Hopf全边界总次数零，HE-EXT和C233精确collar提升。完整图仍用Z1，不要求F单值。[有限复算](research/code/sharp_completion_cost/README.md)只是算术/局部模型检查。
- **Counterevidence / Objections / Related Files**：高指数一般孤立点不能当非退化点；允许新常数的计数不能当原常数结论。任意完成的外球须可增大，不能假定初始R包住全部新增点。指定位置可增大预算。没有全域EB/全域吸引或最优L声称；[F71](FAILED_ROUTES.md#f71)记录指数与数量混同。

<a id="c237"></a>
## C237-v1 / SINGLETON-EXACT-BUDGET · 单点严格球管的精确预算完成

- **Status**：`derived-checked`；主代理核投影构造、半范数双向界、径向收缩与零预算端点；后续独立证明审查已接收，见预算门记录；发表优先未认证。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：任意实Hilbert H，m∈H，ρ>0，N闭球；任意连续T0固定m且||T0p−m||≤θ||p−m||，0≤θ<1；固定0<γ<1，C0=2T0−Id，精确半范数L0=[C0]_(γ,N)<∞，允许0。固定任意λ>0。
- **Conclusion / Definitions / Scope**：Chat=C0∘P_N原样保整球，精确全域半范数L0且FixT={m}；所以保零完成的最小常数L*=L0并达到。全部x、k有||T^k x−m||≤max(θ,1/2)^k||x−m||。完整F按Z1，完整J=T。对每个预算L≥L0均为同预算完成；不要求T0 Lipschitz或半范数取到。
- **Dependencies / Evidence / Counterevidence / Related Files**：[SC8–SC11证明](research/canonical/sharp_completion_cost.md#scc-singleton)，Hilbert闭凸投影非扩张，整球限制给预算下界；管外T=T0(Px)+(x−Px)/2给径向界，不是两点Banach收缩。有限线性旋转/零预算/大输入复算见相邻代码。非凸光滑管不自动有全域连续非扩张投影，非单点χ1原常数问题继续开放。


<a id="c238"></a>
## C238-v1 / STRICT-SNOWFLAKE-LENS · 紧锚管外插值纤维的统一严格余量

- **Status**：`derived-checked`；主代理与预算代理独立推 Gaussian 方差下界，证明审查代理核常数与有限推论；不是发表优先认证。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：任意实 Hilbert H，非空紧 A⊂H，0<γ<1，L>0，C_A:A→H 全点对满足同L Hölder。每个 x∉A，d=dist(x,A)>0、R=max_A||x−p||；约束球交集含闭球半径 η=Lb/(R^γ+sqrt(R^(2γ)−b))，b=d^(2γ)/[4Γ(1−γ)(log4)^γ]。
- **Conclusion / Definitions / Dependencies**：任意有限 S⊂H∖A 有同预算全域延拓在全部 S 避免 C(x)=x；有限点值可取对整个A和全部新点对严格兼容，原锚统一余量正。HE-SNOW、HE-EXT、Hilbert闭凸投影，Gaussian PSD和Laplace积分在正文重构。
- **Evidence / Counterevidence / Scope / Related Files**：[BG1–BG7完整证明](research/canonical/completion_budget_gate.md#cbg-lens)、[独立接收](research/audit/COMPLETION_BUDGET_REVIEW_2026_10_11.md#cbr-new)、[有限复算](research/code/completion_budget_gate/README.md)。没有全域避零结论；固定G的雪花凸包投影复合确为同预算延拓，任意逐点中心则未必兼容。L=0、γ=1、非紧锚不在范围。[F72](FAILED_ROUTES.md#f72)限制普通有限点强迫路线。

<a id="c239"></a>
## C239-v1 / RP2-SYMMETRY-OBSTRUCTION · RP²整管完成的残余符号对称障碍

- **Status**：`derived-checked`；机制代理推导，证明代理独立核平面限制次数，价值代理与主代理核bias类型边界；经典机制不认证新颖。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：固定C234的H=Sym₀(3)、ρ1/8、整个三次法向T0和C0；任何全域有限γ-Hölder完成若对坐标符号共轭群K等变，必有管外固定点。γ∈(0,1)，允许任何有限新预算。
- **Conclusion / Definitions / Dependencies**：固定平面E有三个分离盘，局部指数各+1；限制位移在无穷远次数1，管外E内总次数−2。单个实对称矩阵B的同时SO3共轭协变模板仍受共轭K阻碍。若新增E内点有限，其E指数和−2；不宣称H指数−2。
- **Evidence / Counterevidence / Scope / Related Files**：[BG8–BG11](research/canonical/completion_budget_gate.md#cbg-symmetry)，C234谱投影，C231次线性次数，GS1982Lemma1.3明确经典固定子空间工具；[接收记录](research/audit/COMPLETION_BUDGET_REVIEW_2026_10_11.md)。双矩阵仅移除必要障碍；SO3有向向量Euler门通过未证存在，O3极向量仍受阻。没有“至少两个bias”结论；[F73](FAILED_ROUTES.md#f73)。

<a id="c240"></a>
## C240-v1 / FINITE-COMPLETION-CERTIFICATE · 给定预算保零完成的健壮有限网证书

- **Status**：`derived-checked`；预算代理与证明代理独立核三块覆盖、反向严格化和2Lδ^γ误差门；主代理重写全称合同。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：C233有限维整管合同(n≥2)，但不要求χ1或管外连通；固定γ∈(0,1)、L>0且全N数据半范数≤L，m∈M。R大于max{sup_N||p−m||,L^(1/(1−γ))}；s+Lsγ<2(1−θ)ρ，紧过渡域A={||x−m||≤R,dist(x,N)≥s}。
- **Conclusion / Definitions / Dependencies**：同L全域保整管保零完成存在，iff存在A的真实有限h网和值vi，全部原锚/新点对兼容且min||xi−vi||>h+Lhγ；亦iff存在N的真实δ网，使有限锚约束有2Lδγ严格缓冲，并保上述点对/位移门。A空用空证书。必要方向C238严格点值与真完成值小凸混，充分方向HE-EXT及外半径/薄collar/网三块排零。
- **Evidence / Counterevidence / Scope / Related Files**：[BG12–BG15全证明](research/canonical/completion_budget_gate.md#cbg-certificate)、[独立范围](research/audit/COMPLETION_BUDGET_REVIEW_2026_10_11.md#cbr-new)、[计算例边界](research/code/completion_budget_gate/README.md)。不是自动覆盖算法、RP²原预算解、γ=1/L=0/无限维有限网定理。普通样本、浮点可行和一个粗网失败不能代替证书或严格gap。L*=L0与端点达到在[BG16前沿](research/canonical/completion_budget_gate.md#cbg-next)分开。


<a id="c241"></a>
## C241 · 秩亏 Hamilton 的完整输入管 RLEB 与锐几何指数

- **Status**：`derived-checked`；规范证明独立重构，当前论文主链另经核心审查。不认证发表优先。
- **Exact Statement / Objects / Domain / Quantifiers**：X=R²×R²，f(x)=2|x1|^(3/2)/3，k(p)=2||p||^(3/2)/3，g=∇f，h=∇k且h(0)=0；完整 F(x,p)=(-h(p),g(x)+99p)，S={((0,s),0):s∈R}。λ=1，U=X，R=10^−6；G_R保留 Minty 输入 d(w,S)≤R 的全部图点。完整 J 在 X 全域非空单值；G_R在 U_R 与完整 J 相同，含全部最近零锚；每个输入对距≤R的完整图点对满足 RL(1,1/2,1/2;R)；全部实际输出真 EB d(y,S)≤3r_F(y)²，bart=1且窗口有效，全部0<r≤R直接兼容κ=1/4。
- **Conclusion**：每个初值d0≤R的完整轨道无限继续、保持同管、有限长度趋S，dk≤4^−kd0，尾≤(2/3)4^−kd0+(1/2)2^−k√d0。RL指数1/2和真EB幂2各自最优；显示尾为上界，不能由分开最优指数反推所有轨道恰为该率。自由轴轨道给距离因子1/100和点尾因子1/10的精确例子。
- **Evidence / Dependencies**：[H1–H15自足对象与证明](research/canonical/rank_deficient_hamilton_rleb.md#hrl-object)、[全对有限差分与真残差](research/canonical/rank_deficient_hamilton_rleb.md#hrl-proof)、[锐性与精确轨道](research/canonical/rank_deficient_hamilton_rleb.md#hrl-sharpness)、[核心独立审查](发表成果整理/最终核心独立审查.md)。允许转移定理C02-v3适用，全对验证推论也适用；规范页另直接证明收敛。
- **Scope / Objections**：L=1/2是有效常数，未声称最优。非零初始动量和非孤立零线包括在内。只排除明确的二次近端能量、固定零锚J-Lipschitz和有限二次Minty证书；不排除所有旧方法或任意非线性核。Maddison v1及LT正式版比较按各自阻尼、步长、p0与零集前提限定，见[版本映射](research/canonical/rank_deficient_hamilton_rleb.md#hrl-comparison)。

<a id="c241-v2"></a>
## C241-v2 · 同一秩亏 Hamilton 对象的新窗锚定简证

- **Status**：`derived-checked`；完整存在性、符号分支、原残差和同窗预算由独立解析重构及有理反算支持，不认证发表先行。
- **Exact Statement / Objects / Domain / Quantifiers**：保留C241-v1完整F、X、S、λ1，另固定U=X、R=10^−3、γ1/2、锚定L1/4、bar t1、psi(t)=3t²、κ1/16。完整J全空间唯一；每个同管输入的完整输出有P=||p||≤d²+d/100，最近零反射≤L√d；全部输出真实残差、评价窗和所有0<r≤R兼容成立。
- **Conclusion**：C02-v3给全部同管完整轨道有限长度趋S，dk≤16^−k d0，点尾≤(8/15)16^−k d0+(1/6)4^−k√d0；尾是上界。原指数锐性可由同一小测试点继承。
- **Definitions / Dependencies / Evidence**：[完整锚定推导](research/canonical/free_particle_rleb.md#fp-hamilton-salvage)，C241-v1的严格凸完整覆盖和C02-v3；[反算](research/code/free_particle_rleb/README.md)。
- **Counterevidence / Scope / Related Files**：不是同新窗的全对L1/4结果。原C241-v1全对身份保持；若主张全对，旧有限差分证明不能删。比较记录说明这是原非平凡优化应用的短证选择，不以维护原例为由否决新例。

<a id="c242"></a>
## C242-v1 · 三角系统的完整近端证书与可和漂移

- **Status**：`derived-checked`；自足解析证明、独立完整纤维审读及有限边界复算。不认证发表先行。
- **Exact Statement / Objects / Domain / Quantifiers**：Euclidean R²，λ=1，完整F(u,v)=(u,−√|u|)，S={0}×R；完整J_F(a,b)=(a/2,b+√(|a|/2))全域唯一。U=R²、R=1/16、γ=1/2、锚定L=√2、bar t=1、ψ(t)=t²、κ=3/4。每个同窗输入及其完整输出满足C02-v3全部前件；r_F(u,v)²=u²+|u|为完整真残差。
- **Conclusion / Scope**：认证条带内全部初值适用C02-v3；另由显式轨道对全空间初值证明有限长度及极限(0,b0+√|a0|/(√2−1))，总长≤|a0|+√|a0|/(√2−1)。a0≠0时法向因子恰1/2、点误差渐近因子恰1/√2，a0=0驻定。零线任一点邻域的最大Hölder指数1/2与最大真EB幂2。全对同尺度常数√2+√R与锚定L不同；不满足所用全尺度次线性界。
- **Definitions / Dependencies / Evidence**：[完整对象](research/canonical/triangular_rleb.md#tri-object)、[逐前件证明](research/canonical/triangular_rleb.md#tri-certificate)、[锐性与轨道](research/canonical/triangular_rleb.md#tri-sharp)，C02-v3。[有限复算](research/code/triangular_rleb/README.md)与[独立接受](发表成果整理/本轮重构/新结果独立审读.md)分别定位计算和解析范围。
- **Counterevidence / Objections / Related Files**：机制例不声称优化应用或平方根次正则性新颖；非紧零线不能调用C244。主稿替换C241的示例作用，C241数学身份及原证明保留在补充材料。

<a id="c243"></a>
## C243-v1 · 固定正定核的完整RLEB度量转移

- **Status**：`derived-checked`；完整坐标桥和全部输出独立重构，审查中的内积遗漏已关闭。
- **Exact Statement / Objects / Domain / Quantifiers**：X=Rⁿ，M=Mᵀ>0，λ>0，完整F、非空闭S⊂zerF和开U。J^M=(M+λF)⁻¹M；d_M、M最近点、M内积/范数及真双残差inf_{f∈F(y)}||f||_(M⁻¹)。对同一允许关系逐项以这些对象替换C02-v3全部前件，含同窗实际输出真EB、覆盖、锚定反射条件、所有0<r≤R的兼容和严格M预算。
- **Conclusion / Scope**：同样的全部合法选择无限延拓、留域、距离、有限长度和点尾结论在M范数成立；欧氏长度/尾至多M界除以√min eigM。不是原Id证书自动转移，也不含半正定、非线性、变核、松弛或误差版本。
- **Definitions / Dependencies / Evidence**：[完整陈述和Q桥](research/canonical/rleb_kernel_topology_interfaces.md#rkt-spd)，Q=M^(1/2)，G(z)=Q⁻¹F(Q⁻¹z)，逐输入/输出与真残差严格对应后调用C02-v3。[同一三角例的核边界](research/canonical/rleb_kernel_topology_interfaces.md#rkt-tri-kernel)、[有限复算](research/code/rleb_spd/README.md)、[独立审读](发表成果整理/本轮重构/新结果独立审读.md)。
- **Counterevidence / Objections**：同F正对角核全部轨道及小窗认证成立，非对角SPD [[1,1/2],[1/2,1]]零输入完整纤维含额外(-4/49,16/49)，锚条件失败。仅改范数而漏M内积的误写版本被M20、F=−30Id发散例反驳；本精确版本含内积，排除此例。退化核影子收敛不供应物理点结论。

<a id="c244"></a>
## C244-v1 · 局部RLEB供给吸引管的Euler后果

- **Status**：`derived-checked`；C02-v3到严格整管的桥、指数和全吸引回缩经独立审读，承重一手接口已核。
- **Exact Statement / Objects / Domain / Quantifiers**：X=Rⁿ，λ>0，完整J_{λF}=T全域处处存在单值；C=2T−I全尺度有限L*的γ* Hölder，0<γ*<1；完整S=zerF非空紧C²无边界嵌入流形。C02-v3的B1–B4对完整T、同一S、包含S的开U统一成立。
- **Conclusion / Scope**：χ(S)=1；额外全部x∈X有d(T^kx,S)→0时S只能单点。固定SPD版本须全域完整J^M、上述M全尺度界、完整S和局部M条件全部重新认证；Q坐标保持Euler/可缩性。这是C231/C235的准确接口，不包括Euler充分性、同预算完成、全域EB或自动全域吸引。
- **Definitions / Dependencies / Evidence**：[逐项桥与证明](research/canonical/rleb_kernel_topology_interfaces.md#rkt-euler)，C02-v3给投影管全点严格距离收缩；C231给局部χ与总指数1；C235给有限覆盖后ΠT^m真回缩，Hatcher3.26排除正维闭流形可缩。[独立审读](发表成果整理/本轮重构/新结果独立审读.md)重新读取Benjamin–Gottlieb §2.1与Hatcher指定页。
- **Counterevidence / Objections**：S为严格零子集、非紧、无全尺度次线性界或退化核均不能直接调用。圆—原点模型C=P_B(2x)保局部吸引圆但完整零集另含补偿原点；补偿点在吸引管之外，允许在圆盘内部。

<a id="c245"></a>
## C245-v1 / CONDITIONAL-LIPSCHITZ-BUDGET · 无零方向延拓到有限 Hölder 预算的条件桥

- **Status**：`derived-checked`（条件引理）；不认证 RP² 原预算达到，也不提供方向延拓的最优或可计算常数。
- **Exact Statement / Objects / Domain / Quantifiers**：固定 C233 的有限维共享对象，并另假定 \(D_0/C_0\) 在整管上 Lipschitz、边界方向数据 \(g\) 有限 Lipschitz 常数；取连通管外 \(W=\overline B_R\setminus\operatorname{int}N_\rho\)。边界方向 \(g=D_0/\|D_0\|\) 于内边界、\(g=p/R\) 于外边界。若给定 Lipschitz 单位方向延拓 \(e:W\to S^{n-1}\)，常数 \(K_e\)，以及正 Lipschitz 幅度 \(a\)，边界值为 \(\|D_0\|\) 和 \(R/2\)，常数 \(K_a\)、上界 \(A\)，则分片 (LB2) 给保整管、保全部零集的全域紧支撑完成，并满足 (LB1) 的带几何拼接因子 \(G_W\) 的 \(\gamma\)-Hölder 上界。
- **Conclusion / Dependencies**：\(D=ae\) 在管外处处非零；内外接缝分别精确复现 \(D_0\) 与 \(p/2\)，所以新增固定点被逐段排除。Lipschitz 到 Hölder 只用支撑直径 \(2R\) 的反算。依赖 C233 的边界次数为零合同，但本命题把方向延拓作为显式条件，不偷换为 Hopf 自动给出的数值预算。
- **Evidence / Counterevidence / Related Files**：[完整证明与 RP² 参数](research/canonical/lipschitz_obstruction_budget.md#lob-object)；[Fraction 复算](research/code/lipschitz_obstruction_budget/README.md)及 `results.json`。\(K_e\)、\(G_W\) 仍是必须另行构造或认证的对象；本 Claim 不能推出 \(L_*=L_0\)、端点达到或全局收敛。与 C240 的有限网证书互补：C245 先给出一个 Lipschitz 方向/幅度的预算接口，C240 负责固定预算下的真实覆盖余量。

<a id="c246"></a>
## C246-v1 · 自由幂次动能的完整非Lipschitz近端与临界全对证书

- **Status**：`derived-checked`；全图解析逆式、统一常数、锐指数和全部显式轨道经独立攻击与复算。不认证新颖性。
- **Exact Statement / Objects / Domain / Quantifiers**：X=R²、h(p)=sgn(p)√|p|、F(x,p)=(-h(p),15p)、完整S=R×{0}、λ1；完整J全域唯一T(a,b)=(a+h(b)/4,b/16)。U=X、输入R1/16、γ1/2、L1、bar t1、psi(t)=t²、κ1/2。同一L对完整图全部Minty输入对距≤R的全对RL及全部管内最近零锚成立；完整r_F²=|p|+225p²，全域EB及同窗兼容25/64<1/2成立。
- **Conclusion**：完整管内PPA适用C02-v3；独立全初值轨道p_k=16^−k b0、x_k=a0+h(b0)(1−4^−k)/3，极限(a0+h(b0)/3,0)，长度≤|b0|+√|b0|/3。零线附近T/C/极限映射最大指数1/2、真EB最大幂2。b0≠0距离精确因子1/16、点误差相邻比极限1/4。
- **Definitions / Dependencies / Evidence**：[完整对象与逐前件](research/canonical/free_particle_rleb.md#fp-object)、[全初值轨道](research/canonical/free_particle_rleb.md#fp-orbit)、[临界系数](research/canonical/free_particle_rleb.md#fp-critical)，C02-v3；[代码和结果](research/code/free_particle_rleb/README.md)。
- **Counterevidence / Scope / Related Files**：H=2|p|^(3/2)/3、势能0的阻尼自由粒子，是动力学机制而非非平凡优化。指定Lipschitz/二次证书失败不排除全部旧理论。一般c,Γ>0全对直接证书存在当且仅当Γ>1，锚定证书及实际动力对每个Γ>0成立；这些不是同一个阈值。零线非紧且C全尺度线性，不适用结构稿或C244。[采用比较](发表成果整理/非Lipschitz近端例独立比较.md)。

<a id="c247"></a>
## C247-v1 · 同一自由粒子的固定SPD全纤维符号分类

- **Status**：`derived-checked`；全部二次根、双残差、最近锚、新核同窗与发散反例经独立重构和有理反算。
- **Exact Statement / Objects / Domain / Quantifiers**：固定C246的同一完整F，λ1，M=[[A,C0],[C0,B]]>0，m=B−C0²/A、n=m+15、d=C0/A。完整算法M(w−y)=F(y)的全部输出由nt|t|+dt=mb、p=t|t|、x=a+d(b−p)+t/A给出。每个SPD均有全域coverage和FixJ_F^M=S；最近零点(a+db,0)，d_M=√m|b|，真双残差²=|p|/A+(d h(p)+15p)²/m。
- **Conclusion**：C0≥0完整映射全域唯一且全部轨道有限长趋S；C0>0时完整映射全域Lipschitz，并有新核全对/锚定共同1阶常数及同窗元组；C0=0保留非Lipschitz并可对每个正对角核构造同窗1/2锚证书。C0<0零输入有三输出且存在p_*=(−d/15)²、x_k=a0−kd/(15A)的完整发散轨道。
- **Definitions / Dependencies / Evidence**：[FP10–FP13全部纤维与正定核证明](research/canonical/free_particle_rleb.md#fp-metric)，C243仅作为经逐项重核后的验证器；[有限根与残差反算](research/code/free_particle_rleb/README.md)。
- **Counterevidence / Scope / Related Files**：M=[[1,-1/2],[-1/2,1]]零输入为0及±(128/3969,4/3969)。覆盖与固定点恒等并不保证零输入吸收或全部选择收敛。不认证任意变化M_k，也不把M双残差偷换为原Euclidean真残差。

<a id="c248"></a>
## C248-v1 · 工程化弱凸优化的离零点非Lipschitz完整prox

- **Status**：`derived-checked`，限于精确构造、整窗证书和解析轨道；示例作用与自然应用价值明确不升级。
- **Exact Statement / Objects / Domain / Quantifiers**：f(u)=16[(12/5)|u|^(5/4)−2|u|^(3/2)+(4/7)|u|^(7/4)]−u²/2+δ_[-1,1]；G=f+u²/2凸，完整F=∂G−I、S={0}、λ1。完整T(a)=sgn(a)[1−(1−min{|a|/16,1})^(1/3)]^4，全域唯一；真残差内点16(3t−3t²+t³)−t⁴（t=|u|^1/4）、端点15、域外∞。U=R、输入R16、γ1/3、L=2^(10/3)+2^(5/3)、bar t25、psi(s)=(s/15)^4、κ1/2，同一全对/锚定L和全部输出兼容成立。
- **Conclusion**：prox最大窗指数1/3，零点EB最大幂4，qγ4/3>1；全初值完整轨道趋0且总长度|a0|，零附近Q阶4、系数48^−4。
- **Evidence / Dependencies**：[完整定义、全部纤维与短证明](发表成果整理/非Lipschitz近端例独立比较.md#engineered-optimization)，C02-v3；[有限反算](research/code/free_particle_rleb/README.md)。
- **Counterevidence / Scope / Related Files**：非Lipschitz奇点在输入±16，离唯一零点远；极限映射恒0且prox在零附近Lipschitz，不能承担C246的零线非calm作用。内点残差可以大于15，但≤16，bar t25保持合法；不将端点值误当完整输出上界。此构造不推荐为正文自然应用。

<a id="c249"></a>
## C249-v1 · 物理空间 RLEB–GPPA 父定理

- **Status**：`derived-checked`；自足规范证明、主稿及规范迁移的独立审查已核，不认证发表先行。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：Euclidean Rⁿ、固定全域核v、完整F、λ>0、非空闭物理S⊂zerF与开U；对同一允许Jv全部输入及全部输出满足G1–G4、同一最近零锚前向a及反射ω、相邻物理位移h(d,核步)、同窗完整真rF误差界ψ；K=(a+ω∘a)/2、H=h(t,K(t))，全部0<t≤R有ψ(K(t)/λ)≤κt，Θ(R)=ΣH(κʲR)<∞且严格物理初值预算。
- **Conclusion / Scope**：全部允许轨道无限延拓、留UR、物理有限长度、极限在S∩U，距离κ几何上界和Θ物理尾界；v=Id,a=t,ω=Lt^γ,h=s准确恢复C02-v3，不新增旧PPA前件。
- **Definitions / Dependencies / Evidence**：[独立正文](research/canonical/physical_rleb_gppa.md#prg-object)，[整稿独立冷读](发表成果整理/GPPA主理论/整稿独立冷读.md)及[边界审查](发表成果整理/GPPA主理论/独立边界审查.md)。解析证明与相应标准库复算分开；运行入口见CODE_REGISTER本轮C249–C254。
- **Counterevidence / Objections / Related Files**：物理目标闭性与核目标闭性不同；不由核收敛推物理收敛，不涵盖时变核、非几何尺度、误差或松弛。完整关系下p∈S∩U与q∈S同核必为同点，但无需v全域单射。

<a id="c250"></a>
## C250-v1 · 一般核能量的物理收缩

- **Status**：`derived-checked`；自足规范证明、主稿及规范迁移的独立审查已核，不认证发表先行。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：保留C249的G1–G4、ΣH(κʲR)可和及严格预算；输出距离先由真EB限于[0,M0]、M0=ψ(bart)。在同一个G2最近锚下另有ρ(dy)≤||vy−vp||，全部受检输出g(dy)≤rF(y)。对所有t∈(0,R],q∈[0,M0]要求ρ(q)²+λ²g(q)²≤[a(t)²+ω(a(t))²]/2⇒q≤κt。
- **Conclusion / Scope**：替代C249直接兼容后得到相同全部物理收敛/长度/留域结论；ρ/g不需逆或连续。
- **Definitions / Dependencies / Evidence**：[独立正文](research/canonical/physical_rleb_gppa.md#prg-energy)，[整稿独立冷读](发表成果整理/GPPA主理论/整稿独立冷读.md)及[边界审查](发表成果整理/GPPA主理论/独立边界审查.md)。解析证明与相应标准库复算分开；运行入口见CODE_REGISTER本轮C249–C254。
- **Counterevidence / Objections / Related Files**：核平方第一项不是物理距离平方；无上述同锚下界不得机械移植物理能量。本文几何兼容门不宣称完整吸收C208–C209所有实例。

<a id="c251"></a>
## C251-v1 · 二次目标与四次 Bregman 核的准确三次率

- **Status**：`derived-checked`；自足规范证明、主稿及规范迁移的独立审查已核，不认证发表先行。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：Euclidean R²，f(t,s)=t²/2，h(t,s)=t⁴/4+s²/2，F=∂f，v=∇h=(t³,s)，任意λ>0、全部初值。完整唯一输出满足t³=y³+λy、s不变。
- **Conclusion / Scope**：所有初值趋(0,s0)，总长度恰|t0|，非驻定误差e(k+1)/e(k)³→1/λ。同目标二次核PPA因子1/(1+λ)。完整物理证书a(r)=r³、ω(q)=q、ψ(q)=q、允许边h(t,q)=q^(1/3)、H=r；R²<λ给C249同窗直接兼容。
- **Definitions / Dependencies / Evidence**：[独立正文](research/canonical/physical_rleb_gppa.md#prg-bregman)，[整稿独立冷读](发表成果整理/GPPA主理论/整稿独立冷读.md)及[边界审查](发表成果整理/GPPA主理论/独立边界审查.md)。解析证明与相应标准库复算分开；运行入口见CODE_REGISTER本轮C249–C254。
- **Counterevidence / Objections / Related Files**：核是homeomorphism而逆非Lip；这不等于近端映射非Lip。凸初等例不作为新颖性或非单调框架优越性证据。二维全端点逆模必须保留线性项。

<a id="c252"></a>
## C252-v1 · 弱凸优化中的吸引圆与补偿临界点

- **Status**：`derived-checked`；自足规范证明、主稿及规范迁移的独立审查已核，不认证发表先行。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：Euclidean R²，f(y)=−r²/6(r≤3/4)，f(y)=r²/2−r+3/8(r≥3/4)，F=∇f，λ=1。f为C¹、1/3弱凸，完整近端目标为2/3强凸且强制。
- **Conclusion / Scope**：完整T=(Id+P_B(2·))/2，完整零集单位圆加原点，极小点集是圆。全尺度任意γ∈(0,1)反射常数2；小管R1/4、L0、ψId、κ1/2对圆满足全部C02前件。圆指数0，原点排斥但平面指数1，补足全局指数。
- **Definitions / Dependencies / Evidence**：[独立正文](research/canonical/physical_rleb_gppa.md#prg-circle)，[整稿独立冷读](发表成果整理/GPPA主理论/整稿独立冷读.md)及[边界审查](发表成果整理/GPPA主理论/独立边界审查.md)。解析证明与相应标准库复算分开；运行入口见CODE_REGISTER本轮C249–C254。
- **Counterevidence / Objections / Related Files**：原点在吸引管外而可在圆盘内。并非任意核完成模型或Euler充分性；普遍性质由解析证明，有限强凸检查只为诊断。

<a id="c253"></a>
## C253-v1 · 线性真误差界下保留步长能量的收缩

- **Status**：`derived-checked`；自足规范证明、主稿及规范迁移的独立审查已核，不认证发表先行。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：C02-v3普通PPA同对象及B1–B3，γ=1、ψ(q)=Kq,K>0，评价窗(1+L)R/(2λ)≤bart；ρE²=(1+L²)/(2(1+(λ/K)²))<1，严格初值预算LE(d0)<d(x0,Uc)，LE=(1+L)r/(2(1−ρE))。
- **Conclusion / Scope**：替换原B4后所有允许选择留域、无限延拓、有限长且点收敛；距离因子ρE和LE尾。是C250取vId,a=t,ωLt,h=s,ρq=q,gq=q/K的特例。L1和极大单调完整覆盖/局部真EB恢复任意λ>0经典K/√(K²+λ²)。
- **Definitions / Dependencies / Evidence**：[独立正文](research/canonical/physical_rleb_gppa.md#prg-linear-energy)，[整稿独立冷读](发表成果整理/GPPA主理论/整稿独立冷读.md)及[边界审查](发表成果整理/GPPA主理论/独立边界审查.md)。解析证明与相应标准库复算分开；运行入口见CODE_REGISTER本轮C249–C254。
- **Counterevidence / Objections / Related Files**：与文献比较限同样实际输出真EB、同S/图/scale。恢复经典因子不是新首创；Luke正式Remark3分子未直接照抄，已读Leventhal。

<a id="c254"></a>
## C254-v1 · 局部 RLEB 零簇到全域指数平衡的桥

- **Status**：`derived-checked`；自足规范证明、主稿及规范迁移的独立审查已核，不认证发表先行。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：Euclidean Rⁿ，完整T=JλF全域存在单值，C=2T−Id全尺度γ*∈(0,1)有限反射界；非空紧C²无边界流形M⊂zerF，C02-v3的B1–B4对完整T和同一目标M/包含M开U统一成立。
- **Conclusion / Scope**：充分小投影管局部指数χ(M)，剩余完整零点指数1−χ(M)；χ(M)≠1强迫管外完整零点。M=zerF准确恢复C244-v1。
- **Definitions / Dependencies / Evidence**：[独立正文](research/canonical/rleb_kernel_topology_interfaces.md#rkt-local-index)，[整稿独立冷读](发表成果整理/GPPA主理论/整稿独立冷读.md)及[边界审查](发表成果整理/GPPA主理论/独立边界审查.md)。解析证明与相应标准库复算分开；运行入口见CODE_REGISTER本轮C249–C254。
- **Counterevidence / Objections / Related Files**：只用一步严格整管距离收缩，不要求每个初值另有预算。指数归一化/交换/可加由Benjamin–Gottlieb原文接口核定；不证明Euler充分、同预算完成或任意非线性核拓扑转移。

<a id="c255"></a>
## C255-v1 · 退化 perspective Bregman 的完整优化纤维与锐物理正则性

- **Status**：`derived-checked`；完整核/物理桥、所有边界和远输入、真残差、统一窗口、物理提升及锐正则性经独立重构。不认证公开优先；已撤回“旧零锚线性机制无法处理”的优势推荐。
- **Exact Statement / Objects / Domain / Quantifiers**：H=R²、D=R×[1/2,∞)，f(x,t)=x²/2+δ_D，完整F=∂f，完整S={0}×[1/2,∞)，λ4；h=x²/(2t)+(t−1)^4/4，v为PBG2全域clamp延拓，完整算法v(X)−v(Y)∈4F(Y)。核域Q={q+p²/2≥−1/8}、完整A=∪_{v(X)=z}F(X)、完整Z={0}×[−1/8,∞)。每个核输入有唯一完整输出，临界支q≤−1/8−p²/18时t⁺1/2、x⁺p/6，余下为PBG6唯一单调根。所有匹配输入z=v(X)∈Q与全部物理输出双向对应；真r_A=|p|t=r_F，不用法向选值残差。
- **Conclusion / Scope**：共同核窗U=R×(−1/16,1/16)、R1/128、γ1、L1、bar t1、ψ(s)=2s、κ1/2给完整C02-v3；初值2|p₀|<1/16−|q₀|严格留域。共同逆核3||Δz||^(1/3)提升全部物理长度/尾；认证窗极限(0,1+∛q₀)，非驻定真实Q因子q₀非零为(1+4t∞)^−1，q₀零为5^−2/3。物理prox在(0,1)邻域最佳两点指数1/2，极限选择最佳两点1/3，二者相对(0,1)点态指数2/3。
- **Definitions / Dependencies / Evidence**：[完整对象](research/canonical/perspective_bregman_gppa.md#pbg-object)、[全纤维](research/canonical/perspective_bregman_gppa.md#pbg-fibers)、[同窗](research/canonical/perspective_bregman_gppa.md#pbg-certificate)、[提升与锐性](research/canonical/perspective_bregman_gppa.md#pbg-lifting)；核认证依赖C02-v3和完整核桥定义，锐性另自足证明。[直接C249物理接口](research/canonical/perspective_bregman_gppa.md#pbg-physical-parent)另给物理U=R×(.75,1.25)、R10^−9、a2r、ωId、h3q^1/3、ψId、κ1/2及|t₀−1|≤1/8的严格统一预算，完整覆盖/所有输出/同物理最近锚逐项解析认证。[代码](research/code/natural_gppa/README.md)、[独立接收](发表成果整理/本轮应用例独立接收.md)。
- **Counterevidence / Objections**：核在(0,1)不强凸、指定v不pair monotone，物理目标H1失败；但旧firm零锚代数给d₊≤d/√5并接同一逆核长度，经典Bregman三点法也给所有合法初值点收敛。LT Assumption1(c)点态接口不等于Assumption2(d)(i)全图次单调。该原型不推荐为分析优势分离，其他零点t*≠1附近极限选择可Lip。

<a id="c256"></a>
## C256-v1 · 非凸幅值拟合的完整多分支 Hamilton 圆管收敛

- **Status**：`derived-checked`；完整中心/全零集、全空间覆盖、远纤维、全分支曲率界、同组证书、恰三输出及锐指数经独立解析审查。不认证一般相位恢复、公开首创或所有旧理论排除。
- **Exact Statement / Objects / Domain / Quantifiers**：X=R²×R²，V(x)=2| ||x||−1 |^(3/2)/3，k(p)=2||p||^(3/2)/3，h=∇k，完整F(x,p)={(-h(p),q+99p):q∈∂_CV(x)}，中心Clarke纤维为单位盘，完整S=(S¹∪{0})×{0}，λ1。ACH3双向给全空间全部近端纤维，连续强制目标证明所有输入覆盖，保留所有非极小驻点。U={1/2<||a||<3/2}、R10^−4；允许关系取完整J_F。
- **Conclusion / Scope**：共同γ1/2、L2/5、bar t1、ψ(t)=3t²、κ1/4，对所有U_R输入及全部输出给唯一最近输入零点锚、完整真残差EB、整窗兼容和严格长度预算ℒ(R)=61/15000<1/2−R。每条完整选择无限延拓、留U_R、有限长度趋圆，d_k≤4^−kd₀、点尾≤(2/3)4^−kd₀+(2/5)2^−k√d₀。任意圆零邻域存在ACH11恰三输出完整纤维，包括非极小驻点；锚指数1/2、完整prox相对固定圆零点的点态指数1/2、真实EB幂2均最大，不认证所有输入对的Hausdorff正则性。
- **Definitions / Dependencies / Evidence**：[完整对象与纤维](research/canonical/amplitude_circle_hamilton.md#ach-object)、[全分支曲率界](research/canonical/amplitude_circle_hamilton.md#ach-curvature)、[统一证书](research/canonical/amplitude_circle_hamilton.md#ach-certificate)、[三输出穷尽](research/canonical/amplitude_circle_hamilton.md#ach-three)、[锐性及具体旧合同](research/canonical/amplitude_circle_hamilton.md#ach-sharp)；调用C02-v3全部前件已独立供应。[复算](research/code/natural_gppa/README.md)、[接收范围](发表成果整理/本轮应用例独立接收.md)、[应用筛选](发表成果整理/应用优势导向的候选筛选.md)。
- **Counterevidence / Objections**：中心是真零点而在认证输入环域之外；零输入吸收只在使用圆管成立。完整全对RL、LT正式版必要式29与固定矩阵weak-Minty均在任意小圆零图窗失败。原机械能统一Euclidean二次H1失败；C259另给不借新曲率的更短完整机械能证明，撤回经典方法无法分析的强推荐。C261排任意共同C¹二次下降H1，但不排非二次能量。完整J多值及S含中心不满足C244接口；不自动转任意SPD、变核或全域收敛。一般输入无通用初等闭式J，全部分支极限可不同。

<a id="c257"></a>
## C257-v1 · 完整幅值 Hamilton 的锐正阻尼门与显式参数证书

- **Status**：`derived-checked`；全实参数coverage、零吸收分类、正参数全部纤维定位、同组完全显式半径、锐系数和真实负阻尼/二周期经独立解析审查。不认证最大半径或公开优先。
- **Exact Statement / Objects / Domain / Quantifiers**：固定C256势能、动能和完整Clarke G；对每个实Γ定义A=1+Γ、F_Γ(x,p)={(-h(p),q+Γp):q∈G(x)}，完整S=(S¹∪{0})×{0}、λ1。D1–2给所有真实残差和全空间全部纤维；每个实Γ均全域覆盖。圆零输入完整唯一吸收当且仅当Γ>0；没有Γ能使完整S所有零输入都吸收。
- **Conclusion / Scope**：每个Γ>0，D7/D11/D20给完全显式R_Γ>0，U={1/2<||a||<3/2}、γ1/2、c=A^1/4、L2A^−3/8、ψ(t)=ct²、bar t1、κ=(1+A^−1/2)/2，共同认证每个U_R输入及全部完整输出的最近锚、真实EB、整窗与严格预算。所有完整选择有限长留管趋圆；每个圆零邻域仍有恰三输出，包括非极小驻点。缩管最坏距离商极限恰1/A，最优渐近EB系数1、半阶锚常数2/√A；任意目标κ∈(1/A,1)也有D20改参证书。
- **Definitions / Dependencies / Evidence**：[完整参数对象](research/canonical/amplitude_circle_damping_threshold.md#damp-object)、[零输入分类](research/canonical/amplitude_circle_damping_threshold.md#damp-absorption)、[全纤维定位](research/canonical/amplitude_circle_damping_threshold.md#damp-localization)、[锐因子](research/canonical/amplitude_circle_damping_threshold.md#damp-sharp-distance)、[全显式元组](research/canonical/amplitude_circle_damping_threshold.md#damp-tuple)；依赖仅本页自足推导与C02-v3。[计算](research/code/natural_gppa/README.md)、[独立接收](发表成果整理/本轮应用例独立接收.md)。
- **Counterevidence / Objections**：Γ≤0从精确圆零输入已有额外完整输出；Γ>0中心零输入有整圈非零输出，Γ≥−2有精确全局二周期，小负Γ有旋转不收敛族。D18真EB分母由最终半径保证，不能只用R₀；大A定位必须同时保留两种δ界。Γ↓0显式充分半径O(Γ²)与1<A≤4中心出现上界R_center∼Γ/√5有未优化间隙。结论不是全域收敛、任意固定SPD、变核或所有负Γ轨道发散。

<a id="c258"></a>
## C258-v1 / SIMPLICIAL-SPHERE-BUDGET-CERTIFICATE · 有限单纯形球值方向证书

- **Status**：`derived-checked`（条件证书引理）；不认证 RP² 实际剖分、边界 collar 或原预算端点。
- **Exact Statement / Objects / Domain / Quantifiers**：给定多面体模型 \(|K|\) 到目标域 \(W\subset\mathbb R^n\) 的边界保持双 Lipschitz 参数化 \(\Phi\)，以及 \(|K|\) 的有限仿射顶层三角剖分 \(\mathcal T\)。每个顶点值 \(y_v\in S^{n-1}\)，每个单纯形给定单位半球见证 \(u_\sigma\) 和余量 \(\eta_\sigma>0\)，满足所有顶点内积 \(\langle u_\sigma,y_v\rangle\ge\eta_\sigma\)。若边界数据经 \(\Phi\) 拉回后恰等于归一化重心插值的边界迹，则该插值经 \(\Phi^{-1}\) 推回为全域球值 Lipschitz 延拓，并有 \(K_e\le C_\Phi G_\mathcal TQ_\mathcal T/\eta_\mathcal T\)。
- **Conclusion / Dependencies**：证明只用重心坐标梯度、公共半球给出的凸组合下界和归一化映射导数界；跨单纯形使用显式内在路径常数 \(G_\mathcal T\)。若 collar 参数化的物理 Lipschitz 常数为 \(L_\Psi\)，则内部迹常数可取 \(K_{\widehat g}\le L_\Psi C_\Phi G_\mathcal TQ_\mathcal T/\eta_\mathcal T\)。若边界只在顶点匹配，必须另给 collar 同伦及其常数，不能把离散迹偷换成 C245 的精确整管数据。
- **Evidence / Counterevidence / Related Files**：[C258 正文](research/canonical/simplicial_sphere_budget_certificate.md#ssc-object)；[二维/五维复算](research/code/simplicial_sphere_budget_certificate/README.md)及 `results.json`。RP² 的实际多面体参数化、三角剖分、半球余量、边界 collar 和与 \(L_0\) 的比较仍开放；该上界是支持性有限接口而非原预算锐界，有限样本或随机赋值不构成该证书。

<a id="c259"></a>
## C259-v1 · 完整幅值Hamilton的经典机械能正面证明

- **Status**：`derived-checked`；两位独立读者重建完整远纤维、标量负导数Bregman差与全政策能量归纳。不认证公开优先。
- **Exact Statement / Objects / Domain / Quantifiers**：C256/C257同一完整F_Γ、S、λ1、h(p)=p/√||p||，E=V+k，不删任何驻点输出。Γ99时同原U_R,R10⁻⁴；原输入中心及所有远支先解析排除，不用ACH5。
- **Conclusion / Scope**：Γ99所有完整输出E₊≤E/100、d₊<.06d，全部政策留原管、有限长度趋圆。每个Γ>0也有共同小能量窗和几何能量收缩、全政策有限长度；未优化其半径/率。
- **Definitions / Dependencies / Evidence**：[完整经典证明](research/canonical/amplitude_classical_energy.md#eca-fixed99)、[全正Γ证明](research/canonical/amplitude_classical_energy.md#eca-positive-damping)，仅原对象、标量凸性、凸动能、Young/闭图紧性；[计算](research/code/natural_advantage/README.md)、[独立接收](发表成果整理/应用优势继续筛选.md)。
- **Counterevidence / Scope**：撤回C256/C257作为经典方法无法分析的强推荐；原锐多支、EB/锚与显式参数证书仍有效。原能量二次H1失败与此非二次正面证明相容；没有证明某篇旧发表定理直接包含算法。

<a id="c260"></a>
## C260-v1 · 全维正交反馈不确定性的完整RLEB收敛

- **Status**：`derived-checked`；全域/allK定位、完整残差inf、共同常数、连续多值及sharp族经两位独立冷读。不认证硬件映射、性能或公开首创。
- **Exact Statement / Objects / Domain / Quantifiers**：任意n≥2，Cⁿ实化，||u||1，V=2||zz*−uu*||_F^{3/2}/3、k=2||p||^{3/2}/3。完整𝓕={(−h(p),g(z)+10p+e):e⊥_R g,||e||≤5||g||}，S=(phaseorbit∪0)×0，λ1；每步任意选择全部反馈和全部隐式根。OF4真残差球投影，OF5全空间全部纤维、e0强制子问题coverage。
- **Conclusion / Scope**：U={dist(a,M)<.5},R10⁻¹²,γ.5,L1.5,ψ1.1t²,bar t1,κ.75，同一最近零锚/完整真EB/整窗/严格预算控制所有U_R初值和全部轨道有限长度趋phase。全纤维最坏缩管距离因子√26/11，sharp半阶锚2√(√26/11)、EB2最优渐近系数1；点态prox/锚最佳指数1/2，EB最大幂2。某任意小管内完整纤维连续多值并含非极小e0支。
- **Definitions / Dependencies / Evidence**：[OF1–19自足证明](research/canonical/orthogonal_feedback_rleb.md#ofr-object)，C02-v3或C249的准确Id特例；[复算](research/code/natural_advantage/README.md)、[接续独立接收](发表成果整理/应用优势继续筛选.md)。
- **Counterevidence / Scope**：完整中心零输入非吸收，R不称最大半径。固定SPD位置势场、fixed-Minty/LT二次合同失败；C261给更广C¹二次下降障碍。共同机械能仍可借同批新几何收缩。模型是明确反馈设计原型，校准完整数据可谱分解，不是计算更快或现成光学算法；任意变化GPPA核未认证。

<a id="c261"></a>
## C261-v1 · 完整圆弦动力学排除任意共同C¹单状态ABS-H1/H2

- **Status**：`derived-checked`；两位读者独立核一般Γ、全部辅助前驱、积分余项与共同窗量词。
- **Exact Statement / Objects / Domain / Quantifiers**：Cⁿ×Cⁿ,n≥1,||u||1,M=phasecircle，S=(M∪0)×0，F(c,p)={(−h(p),Γp)}对c∈M，Γ≥0,A1+Γ。U={dist(a,M)<.5},0<R≤min(.01,1/A)，完整J=(I+F)⁻¹；O开包含U_R∪J(U_R)。不存在E∈C¹(O)、α>0、有限β≥0，逐每个w∈U_R及每个y∈J(w)同时满足E(w)−E(y)≥α||w−y||²与||∇E(y)||≤β||w−y||。
- **Conclusion / Scope**：任意共同C¹单状态ABS二次下降/相对误差合同不可能；固定SPD或统一正上下界变化能量度量亦不能修复。完整算法不改变。
- **Definitions / Dependencies / Evidence**：[SKO1–4与完整域认证](research/canonical/smooth_kl_full_relation_obstruction.md#sko-theorem)、[度量推论](research/canonical/smooth_kl_full_relation_obstruction.md#sko-metric)，仅实际phase前驱、C¹动量积分与双端零值。ABS原合同事实见[LITERATURE](research/LITERATURE.md#lit-smooth-kl-obstruction)。
- **Counterevidence / Scope**：不排非光滑、单条轨道、记忆或非二次能量，也不排C259/C260正面机械能收缩。不是否定整个ABS nonsmooth theorem或全球首创认证。

<a id="c261-v2"></a>
## C261-v2 · 共同C¹单状态二次下降H1本身已不可能

- **Status**：`derived-checked`；另立强化版本；两位独立读者核双向圆弦和纯动量FTOC余项，不回写v1量词。
- **Exact Statement / Objects / Domain / Quantifiers**：保留C261-v1全部对象、Γ/R/O、原算法与完整全输出量词；不要求H2。不存在E∈C¹(O)、α>0对每个合法转移有E(w)−E(y)≥α||w−y||²。
- **Conclusion / Scope**：H1自身迫使E|M常数，而双向真实圆弦的能量差/P趋±Γ⟨∇_pE(c0),ic⟩，不能两侧都为正。固定或统一非退化能量范数同样不可能。
- **Definitions / Dependencies / Evidence**：[SKO5–6强化证明](research/canonical/smooth_kl_full_relation_obstruction.md#sko-h1-only)。第一阶段θ阶推出圆上常数，第二阶段只沿动量积分给o(P)，未把全state o(θ)误作o(θ²)。[独立接收](发表成果整理/应用优势继续筛选.md)。
- **Counterevidence / Scope**：仍不排nonsmooth E、记忆、删支后算法、单政策能量或非二次下降。C260完整RLEB证书与共享新几何的能量正面并存；公开优先未查定。


<a id="c261-v3"></a>
## C261-v3 · 强链式非光滑共同单状态ABS-H1/H2障碍

- **Status**：`derived-checked`；两位ultra独立核selected limiting值、共同零测集、真实前驱与O到全空间截断桥。
- **Exact Statement / Objects / Domain / Quantifiers**：C261-v1同一F/S/Γ/R/U/O和完整全部输入/输出。E:O→R有限局部Lipschitz，沿每条AC曲线对全部limiting次梯度在一个共同零测集外满足SKO7。不可能共同α>0、有限β≥0逐输出同时成立二次下降H1和存在受步长线性控制的limiting次梯度H2。
- **Conclusion / Scope**：涵盖有限局部Lipschitz可定义及局部Whitney C¹分层单状态能量；固定或统一正上下界SPD能量范数亦无效，原J保持。C261-v2的H1-only结论仍只称C¹。
- **Definitions / Dependencies / Evidence**：[SKO7–9、完整窗与文献桥](research/canonical/smooth_kl_full_relation_obstruction.md#sko-nonsmooth)，导入仅既有强链式法则及limiting⊂Clarke；圆弦反证为本库推导。[一手接口](research/LITERATURE.md#lit-stratified-chain-rule)、[独立接收与范围反例](发表成果整理/非光滑能量合同独立接收.md)。
- **Counterevidence / Scope**：真实E=dS满足C260完整H1但不能H2；较弱非tame稠密平台能量无KL，C262更强构造甚至有KL并满足完整ABS，说明CR前件不可删。不排任意非locLip/lsc、记忆、非二次下降或单政策能量，不作全ABS排除或公开首创认证。


<a id="c262"></a>
## C262-v1 · 完整反馈的非可定义人工KL–ABS正面桥

- **Status**：`derived-checked`；两位ultra独立核Fréchet双向符号、limiting最小范数、真EB-H2、KL及H3。
- **Exact Statement / Objects / Domain / Quantifiers**：C260-v2完整F/S/J、λ1、U、R10⁻⁴及全部输入/输出。枚举(0,R)有理数r_j，Ω为半径2^(-j-6)r_j的稠密区间并，φ(t)=∫0^t[√s 1Ω+1Ωc]ds，E=φ(dS)全域有限非负locLip。
- **Conclusion / Scope**：phase正距离处dist(0,∂L E)=√d；完整H1 α.9、selected H2 β√1.1、零簇处KL指数1/2及H3均成立，ABS Theorem2.9可以导入同一完整算法。
- **Definitions / Dependencies / Evidence**：[AK1–6完整证明](research/canonical/artificial_kl_energy_bridge.md#akb-theorem)，依赖C260新全输出距离/真EB几何与原ABS条件定理；[双审](发表成果整理/非光滑能量合同独立接收.md)。稠密积分构造及次微分证明为本库推导，公开优先未认证。
- **Counterevidence / Scope**：E不满足强链式、不可定义，不反C261-v3；禁止宣称排除整个ABS或所有locLip KL能量。构造是比较边界，不是自然应用候选，也不是旧论文无需新几何即可分析本模型的证据。


<a id="c260-v2"></a>
## C260-v2 · 正交工作恒等式扩大完整共同窗及指定模式覆盖

- **Status**：`derived-checked`；独立重建正交work/全维投影、三轮同输出bootstrap、原真inf、全部zero及指定模式Brouwer覆盖。
- **Exact Statement / Objects / Domain / Quantifiers**：C260-v1同一完整F/S/J、λ1、U，R改为10⁻⁴；γ1/2、L3/2、ψ1.1t²、bar t1、κ3/4保持。对全部输入和全部根先全域定位，再OF20–22正交work逐层180d→36d→d→.5d。每步预定有界固定skew矩阵或连续状态律另有全域coverage，所有输出嵌入同一完整J。
- **Conclusion / Scope**：最近输入锚留域、trueinfEB、全窗兼容及严格预算均成立，全部政策有限长度留域趋phase；d₊≤.501d。v1身份保留，锐渐近√26/11与指数保留。
- **Definitions / Dependencies / Evidence**：[OF20–26与完整模式算法](research/canonical/orthogonal_feedback_rleb.md#ofr-large-window)、[第三轮双审](发表成果整理/反馈应用第三轮独立接收.md)、[复算](research/code/natural_advantage/README.md)。
- **Counterevidence / Scope**：不称最大盆域、任意不连续状态律覆盖、被动gyroscopic力或现成硬件映射。原union真残差与模式残差只满足ρ_F≤ρ_K，不能相等替换。共同能量正面仍成立；C262禁止全ABS排除。


<a id="c263"></a>
## C263-v1 · 全正交反馈完整phase零纤维的锐参数门

- **Status**：`derived-checked`；独立全n解析核必要门、所有实A反算及临界纤维穷尽。
- **Exact Statement / Objects / Domain / Quantifiers**：n≥1、τ≥0、A∈R，CG1完整F、S、λ1；每个phase零c，完整J(c,0)为单点恰当且仅当A>m(1+τ²)，m2/(3√3)。CG2为完整零纤维的双向代数身份；A>0另有全输入coverage。
- **Conclusion / Scope**：临界A=m(1+τ²)完整纤维恰固定锚与CG4两支η±τ（τ0合并）；全部非phase方向解析排除。τ5真门Γ>26m−1≈9.00740466595，正Γ或A>√26不足。
- **Definitions / Dependencies / Evidence**：[CG1–4及全临界纤维](research/canonical/orthogonal_feedback_critical_gate.md#ofc-threshold)，只既证全域cubic锚、orth/球条件和闭式反算；[第三轮独审](发表成果整理/反馈应用第三轮独立接收.md)、[Python](research/code/natural_advantage/README.md)。
- **Counterevidence / Scope**：这是phase零吸收门，不是全空间coverage全参数门或全部轨道收敛门；中心仍非吸收，局部sharp距离门另立。任意变化GPPA度量与全域收敛没有由此授予，公开首创未认证。


<a id="c264"></a>
## C264-v1 / RP2-EXPLICIT-COMPLETION · RP² 固定整管的显式保零完成与有限预算

- **Status**：`derived-checked`；实际公式、物理余量、全对常数、完整纤维与接缝经构造/几何独立攻击及主代理重构。公开先行性未认证。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：H=Sym0(3)的Frobenius范数，M=qqT−I/3，固定整个N1/8及C234的T0=Pi+d²(Id−Pi)，任意固定lambda>0。按EC3、EC7–10选择一个有向旋转轴、内外collar和正幅度，得到全域C。
- **Conclusion / Scope**：C紧支撑于B2，完整J=(Id+C)/2原样保整个T0，完整zerF恰M；Ke≤188、LipC≤3025/64，对每个0<gamma<1有[C]gamma≤4^(1−gamma)3025/64，半阶预算≤3025/32。内raw向量实际最小余量恰1/4，管外B2内位移至少63/512；保原输出全纤维真残差由C234 Z11另核。
- **Definitions / Dependencies / Evidence**：[共同对象与实际构造](research/canonical/rp2_explicit_completion.md#rec-construction)、EC4/5法向弦与交换子、[有限闭覆盖粘接](research/canonical/rp2_explicit_completion.md#rec-gluing)、C234完整图身份；[独立接收](research/audit/RP2_EXPLICIT_COMPLETION_REVIEW_2026_10_12.md)、[复算](research/code/rp2_explicit_completion/README.md)。
- **Counterevidence / Objections / Related Files**：不要求C239被排除的符号等变模板；固定轴生成元提供有向结构。此预算是保守上界，不证明L*=L0或严格gap，不授全域吸引、F单值或最优Ke；方向幅度须共同核查。C258一般有限证书用途保留。

<a id="c265"></a>
## C265-v1 / RP2-EXACT-LOCAL-BUDGET · RP² 三次整管反射数据的精确 Hölder 半范数

- **Status**：`derived-checked`；预算代理推导、几何代理独立攻击全部退化与族参数、主代理重构固定B单调证明。数字只作反算支持。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：H/M同C234，每个0<rho≤1/8，在整个Nrho定义T0=Pi+d²(Id−Pi)、C0=2T0−Id；每个0<gamma≤1，取所有不同输入的全对差商。
- **Conclusion**：[C0]gamma,Nrho=(sqrt2+2rho(1−2rho²))/(sqrt2−2rho)^gamma；由两正交秩一基点的向内法向端点达到。固定rho1/8、gamma1/2的L0=(sqrt2+63/256)/sqrt(sqrt2−1/4)≈1.5351441898897367。
- **Definitions / Dependencies / Evidence**：[EC16–22完整证明](research/canonical/rp2_explicit_completion.md#rec-exact-budget)，EC5真实法向弦、EC18径向平方恒等式及固定B后关于A单调；C234投影单值；[独立审查](research/audit/RP2_EXPLICIT_COMPLETION_REVIEW_2026_10_12.md)、[参数及达等反算](research/code/rp2_explicit_completion/README.md)。
- **Counterevidence / Scope / Related Files**：精确原数据半范数不是全域保零完成常数；gamma1仅计算本紧管Lipschitz常数，不扩大全尺度次线性定理。C264给L0≤L*≤3025/32，但L*=L0、严格gap和端点达到仍开放。没有用随机优化结果证明全对上界或公开新颖性。

<a id="c266"></a>
## C266-v1 · 任意闭零集的完整平方几何 KL–ABS 桥

- **Status**：`derived-checked`；任意闭集 inward-ray、medial-axis、多最近点、全部limiting值下界与最小值取得经独立规范全文冷读。公开优先未认证。
- **Exact Statement / Objects / Domain / Quantifiers**：有限维非空闭S，0<R<1，D⊂{d≤R}，完整J每输入非空且全部输出留D；同κ<1,C>0,D_*>0逐全部转移满足d₊≤κd、s²≤Cd、d₊≤D_*s²。同一个固定人工E=φ(dS)，稠密小区间上φ'=√t、外部1。
- **Conclusion / Dependencies / Evidence**：E全域finite连续1-Lip、最小limiting norm恰√d（0<d≤R），统一H1/H2/KL1/2与全部政策H3，导入ABS Theorem2.9。[C266平方版](research/canonical/generic_power_kl_bridge.md#gpk-v1)、[闭集证明](research/canonical/generic_power_kl_bridge.md#gpk-subgradient)、[接收](发表成果整理/本轮模型筛选独立接收.md)及[复算](research/code/model_selection_limits/README.md)。
- **Counterevidence / Scope**：桥依赖先认证完整几何和前向不变；有限长度已经由幂步长求和给出，不是旧论文先验供应应用。ordinary固定下界λ可由真EB2转接第三式，λ↓0不自动；不授一般GPPA物理转接、任意无限维或整个KL排除。

<a id="c266-v2"></a>
## C266-v2 · 一般完整幂几何的人工 KL 桥与自然距离幂子区

- **Status**：`derived-checked`；加权微区间包括a<1、R端点跨窗、指数角点和全部H1/H2/H3经独立全文重建；实幂固定structure条件已修。
- **Exact Statement / Objects / Domain / Quantifiers**：保留有限维非空闭S及完整非空前向J；0<γ≤1,q>0,qγ≥1，b1/q、a=min(2γ,1+b)、θ=b/a≤.5；同窗d₊≤κd、s²≤Cd^(2γ)、d₊≤c r_F^q、r_F≤s/λ_*，λ_*>0。R<1另使t^b≤a t^(a−1)。
- **Conclusion / Dependencies / Evidence**：[PK1–12](research/canonical/generic_power_kl_bridge.md#gpk-contract)构造同一finite连续proper-lsc E，最小limiting norm恰d^b，H1α=(1−ε−κ^a)/C、H2β=c^b/λ_*、统一KLθ与全部H3。2γ≥1+1/q时直接E₀=d^(1+1/q)供应合同，无需人工区间。[精确可定义性门](research/canonical/generic_power_kl_bridge.md#gpk-distance-power)、[接收](发表成果整理/本轮模型筛选独立接收.md)、[复算](research/code/model_selection_limits/README.md)。
- **Counterevidence / Scope**：γ<.5的人工E一般在零边界非locLip，不能作为C261-v3范围反例。GPPA必须另供应物理r_F≤s/λ_*，不把kernelstep当physicalstep。自然距离幂在给定结构可定义要求该结构也定义此幂；q rational/S半代数可保持半代数。只给充分后验桥，不排qγ<1或门外其他能量，不认证工业自然性/公开优先。

<a id="c267"></a>
## C267-v1 · 完整global-min prox的解点calm阻断与Bregman零纤维门

- **Status**：`derived-checked`；比较不等式、smooth nonfirm反例、非孤立乘积、Bregman支持等号与度量反算独立核；局部父定理必要门已修为p∈S∩U。
- **Exact Statement / Objects / Domain / Quantifiers**：proper-lsc f有非空S_min和有限f_*；任意固定λ>0的完整Euclidean global argmin Tλ，全输入非空紧、全部输出s²+2λ(f(y)−f_*)≤d_Smin(x)²。对每个固定p∈S_min有sup_y||y−p||≤2||x−p||。
- **Conclusion / Dependencies / Evidence**：不能提供global-min解点的点态非calm机制；不等于firm、所有输入对Lip或完整stationary关系。convex C¹ h的完整Bregman argmin在p的纤维恰S_min∩v⁻¹(vp)。完整GPPA的C249输入吸收要求p∈S∩U的核纤维无其他S点。[OP1–5](research/canonical/optimization_proximal_limits.md#opl-argmin)、[metric范围](research/canonical/optimization_proximal_limits.md#opl-metric)、[接收](发表成果整理/本轮模型筛选独立接收.md)和[复算](research/code/model_selection_limits/README.md)。
- **Counterevidence / Scope**：S_min通常不等于zer∂f，Hamilton额外momentum tilt、退化Bregman和非uniform metric不在OP2阻断范围。正定族若无统一上下界不可宣称共同calm/长度；一般时变核收敛仍未认证。不是排除全部自然优化nonLip例。

<a id="c268"></a>
## C268-v1 · Fenchel–Young优化的完整非单射核与必要物理纤维修正

- **Status**：`derived-checked`；完整闭式J、fullS/trueEB、全符号根界、同一最近物理锚及全部C249常数独立重构。
- **Exact Statement / Objects / Domain / Quantifiers**：R²，f=3|x|^(4/3)/4+s⁴/4−xs，完整F=∇f、S={(c³,c)}，v=(x,0)，λ2、输入域全空间；完整GPPA与完整Bregman argmin同为唯一(a,cuberoot a)。
- **Conclusion / Dependencies / Evidence**：全域真实EB d≤r_F，Uall、Rbar t1、a/ω/ψId、κ.5、h(t,q)=3t^(1/3)，Θ=3t^(1/3)/(1−2^(-1/3))完整认证C249。映射原点最佳点态1/3；所有轨道一步到S并驻定，精确物理长度|b−cuberoot a|。[FY1–6](research/canonical/optimization_proximal_limits.md#opl-fenchel)、[证书](research/canonical/optimization_proximal_limits.md#opl-fenchel-certificate)、C249和[复算](research/code/model_selection_limits/README.md)。
- **Counterevidence / Scope**：核位移恒0而physicalstep可非0，排η(Δv)纯inverse提升，h的d项真实必要。自然优化来源但为一次consistency结构例，直接解已闭，不作为强应用优势。充分EB1不是sharp最大幂宣告，输出全零残差不创造sharp指数。其他S点局部Lip，非全尺度统一1/3。

<a id="c269"></a>
## C269-v1 · 向量Fenchel–Young完整stationary GPPA的全空间经典正面

- **Status**：`derived-checked`；两种独立证明及实际规范全文冷读覆盖allλ/allinput/allroot、穿0secant、正常误差收缩与物理可和尾。
- **Exact Statement / Objects / Domain / Quantifiers**：任意n≥1，f=3||x||^(4/3)/4+||s||⁴/4−⟨x,s⟩，F=∇f，h=||x||²/2+||s||⁶/6，v=(x,||s||⁴s)，S={(||c||²c,c)}；任意固定λ>0，完整GPPA全输入coverage且保留真实非极小根。
- **Conclusion / Dependencies / Evidence**：fullroot max M不增；N=a−B(b)、q=B(r)−B(s)≠r_F，N=(I+λA⁻¹+λD)q，A≤3M²I、D≥3/(5M²)I，ρ_M=(1+14λ/(15M²))⁻¹。所有完整轨道有限长度并趋S，全S零纤维singleton，VF9给明确1/3与1/5两几何尾。[VF1–9](research/canonical/vector_fenchel_classical.md#vfc-object)、[接收](发表成果整理/本轮模型筛选独立接收.md)、[复算](research/code/model_selection_limits/README.md)。
- **Counterevidence / Scope**：原目标二次H1确失败，不妨碍短经典secant/逆模正面，故淘汰强优势推荐。率依有界初值，不授非紧S上的统一全局ρ、全部轨道闭式或任意时变度量。此证明为本轮推导，不假称已发表同式定理，不认证公开优先。

<a id="c270"></a>
## C270-v1 · 耦合Gram核矩阵回归的完整物理证书与显式极限

- **Status**：`derived-checked`；两种独立全域/局部证明、实际规范全文冷读核完整三次唯一根、nearest锚、原真EB、inverse模和读出指数；不认证公开优先。
- **Exact Statement / Objects / Domain / Quantifiers**：m≥2，X=R^(m×2),Z=[a b]，f=.5||a||²、F=[a0]、完整S={[0b]}、r_F=d=||a||；h=tr((ZᵀZ)²)/4、v=ZZᵀZ。完整GPPA=唯一全局Bregman argmin，任意λ>0全输入coverage。
- **Conclusion / Dependencies / Evidence**：λ10,U||b||<2,R10⁻⁶,bar t1,a_scale5t,ω/ψId,κ.5,hphys2q^(1/3)，ΘR<.167；同一物理最近P=[0b]全部G1–G5及strictbudget认证，特别d₀≤R,||b₀||≤1。极限[0,B3⁻¹(k₀)]，k₀=(a₀·b₀)a₀+||b₀||²b₀，读出两点1/3锐。一步prox两点至少有1/3上界，指数>3/7不可能，全3/7上界未闭。[GR1–10](research/canonical/gram_regression_gppa.md#grg-object)、C249、[接收](发表成果整理/本轮模型筛选独立接收.md)、[复算](research/code/model_selection_limits/README.md)。
- **Counterevidence / Scope**：fixed-zero仍calm，不能替代C241根noncalm角色。指定BSTV2017强凸核前件失败，但经典firm+逆核已有全λ全初值有限长度，局部原f也满足ABS；只作免指定前件的自然定量应用，不作强独占优势。Gram文献背景含正二次项，与本纯Gram算法不同；添加σ项会改变不变量和真实读出，不自动授任意变化度量。

<a id="c271"></a>
## C271-v1 · 仿射跨轴调节的完整鲁棒近端、经典正面和度量反例

- **Status**：`derived-checked`；多位ultra独立重建真实标量逆、P0伪根修补、同窗全纤维、真inf、sharp族、全域机械能及SPD全部zero根，最终实际规范全文冷读绑定于接收回执。
- **Exact Statement / Objects / Domain / Quantifiers**：X=R²×R²，g=sgnr√|r|、h(p)=p/√||p||且h0；完整F={(−h,10p+g(e_n+δe_t)):δ∈[−1,1]}，完整S={(s e_t,0)}、λ1、全空间输入。固定signedgain全输入恰一根，由AC2真实Φδ逆给完整纤维；原union全参数连续紧纤维，非collapse时真实多值。连续状态gain另Brouwer给每input根，全部嵌入原J。
- **Conclusion / Dependencies / Evidence**：Uall,R10⁻⁴,γ.5,L1,ψ1.6ρ²,bar t.006,κ.5；同物理nearest、原unionρ公式、全窗K(R).00505/compat.40804和严格预算，全部原J政策局部有限长度。sharp缩管√2/11、锚渐近2sqrt(√2/11)、EB最大幂2/渐近coef1、解点prox最佳.5；自由轨道闭式，初始静止固定gain终点a_t−δa_n。C¹共同平方H1不可能，locLip strong-CR共同H1/selected-H2亦不可能；C266人工KL边界保留。[AC1–12](research/canonical/affine_crosstalk_rleb.md#acr-object)、C02-v3、[本轮接收](发表成果整理/本轮模型筛选独立接收.md)、[有限复算](research/code/model_selection_limits/README.md)。
- **Classical positive / Scope**：AC10不借新锚几何，原机械E全域Δ≥B^(3/2)/9+5P^(3/2)/6，所有有限初值、全部切换/完整政策eventual几何能量和全物理finite length。设计任务功能更清楚，但仍正交反馈Hamilton的仿射特例，不是新机制/现成设备/困难优化solver，不能作经典无法分析的强主例。全对RL、全输入对Hausdorff指数、每positiveΓ充分性和公开优先未认证。
- **Counterevidence / Parameter / Metric**：另绑定FΓ：A1+Γ>0完整zero吸收，A0无全输入coverage，A<0 AC12两条远曲线；Γ≤0的自由轨道/normal二周期实际否定全域结论，不仅凭不吸收推不收敛。原F换固定SPD M后Fix仍S且coverage，完整zero fiber却恰0及±(88/1849,0,4/1849,0)，pt1/400每步位置增1/20是真合法漂移。任意PD/时变核不默认保留结论。

<a id="c272"></a>
## C272-v1 · 法向增长类的完整驻点平坦核验证与物理阶

- **Status**：`derived-checked`；两位独立重构、实际规范全文冷读、主代理复核与反算；外部首创性未认证。
- **Exact Statement / Objects / Domain / Quantifiers**：有限维N×T，m>1，lambda/mu>0，B≥0，f全域C1且f(0,z)=0、u·grad_u f≥mu||u||²、||grad_z f||≤B||u||²。F=grad f，完整S={0}×T，v=(||u||^(m−1)u,z)，完整J=(v+lambdaF)^−1v，全空间所有输入/全部驻点根。
- **Conclusion / Dependencies**：coercive存在+全root r_+^m+lambda mu r_+≤r^m、tangentstep≤lambda B r_+²给非空紧完整纤维、zero吸收与全域finite length。NG6–9同物理nearest/trueEB/共同显式半径/物理h逐项认证C249。C2近实际极限时法向及full-point双边m阶，scalar系数1/(lambda A_infty)。
- **Evidence**：[独立规范证明](research/canonical/normal_growth_flat_kernel.md#ngf-object)、[同组证书](research/canonical/normal_growth_flat_kernel.md#ngf-certificate)、[实际全文接收](research/audit/STRUCTURAL_VERIFICATION_REVIEW_2026_10_13.md)、[复算](research/code/structural_verification/README.md)。weightedresidual A(z)原始充分入口及任意近S多驻点/nonminimum输出例均自足。
- **Counterevidence / Scope**：[局部条件的zero远根反例及omegaId失败](research/canonical/normal_growth_flat_kernel.md#ngf-boundaries)。一般C1只给m阶上界，不给每个成员匹配下界或vector单个scalarlimit。直接收缩证明更短，C2 EB/Morse–Bott/KL几何已有；不称全经典排除、时变核保留或额外未知zero推断。
- **Novelty development evidence**：[NG13–16完整经典桥](research/canonical/normal_growth_flat_kernel.md#ngf-classical-full)对全C1/全部驻点根给共同E=||u||²的ABS合同，整个SPD二次子类同算法普通PPA+已核增长Thm3.6给物理m上阶；NG12原f合同亦通过。[发展审查](research/novelty/2026_10_13/c272_development_review.md)、[新增反算](research/code/novelty_development/README.md)和[接收](research/audit/NOVELTY_DEVELOPMENT_REVIEW_2026_10_13.md)只增证明/比较证据。一般非凸全类字面优先未决；机制贡献权重下调，不改v1身份或数学状态。

<a id="c273"></a>
## C273-v1 · 非零原始数据Gram GPPA的完整证书与锐解点2/3

- **Status**：`derived-checked`；两位代理实际完整证明复核、主代理重构和缩放方程反算；公开先行性未认证。
- **Exact Statement / Objects / Domain / Quantifiers**：R^(m×2),m≥2,c≠0，f_c=.5||a−c||²，F_c=[a−c,0]，S_c={[c,b]}，v=ZZ^TZ原中心不平移；每lambda>0全输入完整J唯一。物理窗U||b||<B,R<||c||，L=3[(||c||+R)²+B²],eta=(||c||−R)²及q_lambda=L/lambda+(L/eta)sqrt(L/lambda)≤kappa<1。
- **Conclusion / Dependencies**：完整Bregman comparator全root→same物理nearest、trueEB等号、h=C_Hsqrt(d)、严格Theta budget认证C249。对每个p=[c,0]、每lambda>0全邻域点态指数恰2/3、解点noncalm；原f统一全邻域欧氏平方H1失败。
- **Evidence**：[对象/完整纤维](research/canonical/native_gram_structural.md#native-gram-object)、[可算共同证书](research/canonical/native_gram_structural.md#native-gram-certificate)、[锐上/下界](research/canonical/native_gram_structural.md#native-gram-exponent)、[接收](research/audit/STRUCTURAL_VERIFICATION_REVIEW_2026_10_13.md)、[代码](research/code/structural_verification/README.md)。unitc/B1/R1e−8/lambda1e4/kappa.25使q<.148,ThetaR<.000627。
- **Counterevidence / Scope**：[同算法全lambda/全初值经典finite-length及slice零读出](research/canonical/native_gram_structural.md#native-gram-classical)更强；[每单轨道eventual原f ABS正面](research/canonical/native_gram_structural.md#native-gram-eventual)保留。统一邻域H1失败不等于轨道eventual失败；2/3点态不是twoinput最优或精确轨道阶。对象不同于C270，不关闭其3/7上界问题，也不认证noninjective核或Euler未知zero。
- **Novelty development evidence**：[NG29–33](research/canonical/native_gram_structural.md#native-gram-dual-ppa)将完整全输入算法精确化为普通对偶PPA，整dualball强单调与1/3逆提升恢复global物理长度，极限恰Bregman投影；BBC全类pointconvergence亦逐项核。通用Schatten逆与Puiseux幂机制已有；同模型锐composite2/3在已读来源尚未匹配，仍仅是模型级优先候选。[发展报告](research/novelty/2026_10_13/c273_development_review.md)及[复算](research/code/novelty_development/README.md)。不改v1/不作新矩阵恢复或全经典排除主张。

<a id="c274"></a>
## C274-v1 · 混合幂核自动验证、显式极限与分层锐物理阶

- **Status**：`derived-checked`；Astra独立推导、另一代理实际全文冷读、主代理重构与有限反算；公开优先未认证。
- **Exact Statement / Objects / Domain / Quantifiers**：有限维N×T，1<p<q,q>2，lambda/mu>0；g proper-lsc mu强凸且0∈∂g(0)，F=∂g×0，完整S={0}×T，h=(||u||^q+||z||^q)^(p/q)/p，v=grad h；全域完整GPPA与完整convexBregmanargmin同一单点。
- **Conclusion / Dependencies**：任意原始g给真infEB、same physicalnearest omegaId及条带||z||>b的C249明确h/半径/strictbudget；更强全域allinput长度与闭式切向极限。gC2近0且初始切向非零，fullpoint与tail锐q−1阶；quadratic SPD时active最低特征值给精确系数。
- **Evidence**：[完整规范](research/canonical/mixed_power_kernel_structural.md#mixed-power-object)、[自动证书](research/canonical/mixed_power_kernel_structural.md#mixed-power-certificate)、[全域不变量](research/canonical/mixed_power_kernel_structural.md#mixed-power-global)、[锐分层](research/canonical/mixed_power_kernel_structural.md#mixed-power-rate)、[接收](research/audit/STRUCTURAL_VERIFICATION_REVIEW_2026_10_13.md)与[复算](research/code/structural_verification/README.md)。
- **Counterevidence / Scope**：p2且切向0时确为普通PPA线性，不授整个S的统一q−1阶；nonsmooth可有限识别，sharp只限smooth非终止子类。属于经典凸Bregman，BBC前件通过，不称经典不能分析或fixedzero noncalm；不是C273原生非零数据对象。
- **Novelty development evidence**：[(29)–(34)完整约化](research/canonical/mixed_power_kernel_structural.md#mixed-power-reduction)保全部输出的切向部分对偶，整个SPD二次子类精确欧氏PPA及旧增长定理恢复q−1上阶，中心层另限域；显式极限是仿射Bregman投影，BBC全类pointconvergence通过。[Astra发展审查](research/novelty/2026_10_13/c274_development_review.md)与[反算](research/code/novelty_development/README.md)。长度/谱常数属定量扩展，其精确公开优先未决；不改v1/数学状态或非光滑g范围。


<a id="c275"></a>
## C275-v1 · 非精确 PPA 的真实图停止余量与完整输出有限长度

- **Status**：`derived-checked`；Astra 独立推导及实际正文冷读、另一位数学反审、主代理重构和有限反算。公开优先与自然应用优势未认证。
- **Exact Statement / Objects / Domain / Quantifiers**：有限维 X，固定 F 与 lambda>0，完整 S=zer F 非空闭。明定 G⊂gph F 且包含 S×{0}；全图版本 G=gph F。有限非减零连续模 omega/psi，B=(Id+omega)/2，Q(u)=inf{t≤rho:u≤B(t)}。U 开、U_R={x∈U:d(x,S)≤R}；所有 U_R 输入有精确 G 种子。对全部 G 图点/全部 S 锚，在 Minty 输入距锚≤rho 时有 IG4；真实 EB 检查所有 G 输出上 r_F≤bart 的点，不能限于尚未证明的留域。
- **Assumptions / Algorithm**：0<theta<1，0<kappa0<kappa<1；ubar≤min(lambda bart,B(rho))、B(R)≤ubar、R+theta Q(ubar)≤rho、psi(u/lambda)≤kappa0 Q(u)。全部接受输出是 G 上 e=x−y−lambda w、u=lambda||w||≤ubar、||e||≤min(theta Q(u),Q(u)−psi(u/lambda)/kappa) 的所有 y；不取最小图值或精确分支。
- **Conclusion**：精确种子通过规则，完整接受关系处处非空；每个输出给 0≤Q(u)−||e||≤d(x,S) 和 d(y,S)≤psi(r_F(y))≤psi(||w||)≤kappa[Q(u)−||e||]；零输入仅输出自身。H/Theta 取 IG6，Theta(R)<∞ 且严格初值预算 IG7 时，所有政策留在 U_R、有有限物理长度并趋 S∩U，尾界 IG8。
- **Definitions / Dependencies / Evidence**：[IG1–14 独立正文](research/topics/inexact_ppa/real_graph_stopping.md#igs-object)、[全部输出证明](research/topics/inexact_ppa/real_graph_stopping.md#igs-theorem)、[实际接收](research/audit/INEXACT_PPA_REVIEW_2026_10_13.md)、[复算](research/code/inexact_ppa/README.md)。C249 是动机，不把仅精确输出的 G2 自动当本页更广图点前件；跳跃模逆不假定下确界达到。
- **Scope / Counterevidence**：算法不用未知 d 或精确解误差，但需真实图见证、先认证的模及局部管。有限内层接受另条件为真实图对趋于严格帽内的非零输入精确种子；没有内层算法复杂度、近似图 oracle 或浮点零检测定理。幂次推论 IG14 明定 0<gamma≤1；仅是充分条件。GPPA 推导草案不升级，非单射核物理提升仍须另证。[先行性/正面经典恢复](research/LITERATURE.md#lit-inexact-precision)和[独立价值判定](research/novelty/2026_10_13_inexact/final_value_review.md)否定仅凭非单调/非精确包装计新收敛原理。

<a id="c276"></a>
## C276-v1 · 临界 Hölder 非精确完整关系的锐精度边界

- **Status**：`derived-checked`；锐反例作者与 Astra 独立评判实际冷读、主代理重构及 Fraction/Decimal100/binary64 反算；国际精确优先未认证。
- **Exact Statement / Objects / Domain / Quantifiers**：lambda,a>0，0<gamma<1，0<b<1，p=1/gamma；固定完整单值 F(v,z)=lambda^−1(−a|z/b|^gamma,(1−b)z/b)，完整 S=R×{0}，全空间唯一 J(s,t)=(s+a|t|^gamma,bt)。完整真实 EB psi(r)=b(lambda/a)^p r^p、全对 RL 模 omega(r)=r+2ar^gamma，两幂均最佳。全部接受真实图输出保留 IF26 的区间并；误差 E≤eta u^q、残差帽 u≤W(T)，eta≥0、q>0、T>0，W(t)^2=a²|t|^(2gamma)+(1−b)²t²。
- **Conclusion / Critical frontier**：对 q≥p，所有 d(x0,S)≤T 初值与所有完整接受政策有限长并收敛至 S，当且仅当 eta H_q(T)<1−b；H_q(T)=T^(gamma q−1)[a²+(1−b)²T^(2−2gamma)]^(q/2)。等号已有合法恒距切向发散轨道。零吸收当且仅当 eta H_q(T)<1，不能替代收敛门。
- **Power / Remote**：q<p 时任意 eta>0/任意小帽都有任意近零点的合法逃逸和发散政策。q=p 的小帽临界 eta*=(1−b)/a^p，等号失败；用 E≤hateta psi(||w||) 时 hateta*=(1−b)/b。q>p 时每个有限 eta 可缩小帽认证。没有帽的纯幂准则，对每个 q>0、eta>0 都有从 S 开始的合法发散政策；这说明本局部证书需远端排除，非断言此特定帽对每个算法必要。
- **Definitions / Dependencies / Evidence**：[完整 F/J/S 和 IF27 精确轨道](research/topics/inexact_ppa/sharp_precision_frontier.md#isp-object)、[IF26 完整接受纤维与锐帽门](research/topics/inexact_ppa/sharp_precision_frontier.md#isp-frontier)、[幂次分界](research/topics/inexact_ppa/sharp_precision_frontier.md#isp-power)、[零吸收/跨符号/远端](research/topics/inexact_ppa/sharp_precision_frontier.md#isp-remote)、[接收](research/audit/INEXACT_PPA_REVIEW_2026_10_13.md)、[双复算](research/code/inexact_ppa/README.md)。
- **Scope / Classical positive**：这是诊断机制例，不是自然困难应用。有限局部亚单调/逆亚单调/零锚 weak-Minty 常数均被解析否定，仅排除这些前件。精确算法有 IF27 的 Hölder 共轭至普通线性单调 PPA，不能据此排除经典方法；原坐标完整内层误差政策不会自动被该变换保留。一般 gamma p>1 的充分讨论不是注册的普遍锐必要结论；不能将 q≥p 推广为通用必要精度。


<a id="c277"></a>
## C277-v1 · 完整普通 PPA 的有限原生状态联合证书

- **Status**：`derived-checked`；Astra 实际全文冷读 JP1–JP9、逐式重构及根代理复核；公开先行性未认证。
- **Exact Statement / Objects / Domain / Quantifiers**：有限维 X、固定完整 F、lambda>0、完整闭非空 S=zerF，U开、R>0。每个 U_R 输入有完整 J 输出，且每个实际输出能在同一个输入最近零锚上代入明定的有限原图证书；局部真 EB 的评价窗在加入 EB 之前独立关闭。状态 chi:X→{1,…,L} 固定，E_ij(t) 包含全部实际状态转移的(q=d(y,S),s=||x−y||)，没有删支。
- **Assumptions / Conclusion**：共同连续非减 tau:[0,R]→[0,R]、tau0=0、tau(t)<t；全部 E_ij 满足 q≤tau(t)。有限非负 Wi、Wi0=0，全部 E_ij 满足 s+Wj(q)≤Wi(t)。初值 Wi0(d0)<dist(x0,Uc)。每条完整政策无限延拓、零输入驻定、留 U_R、距离≤tau^k(d0)、物理总長≤Wi0(d0)并趋 S∩U。尾界由当前状态势给出，显示趋零模另须势的零连续/单调资格。
- **Definitions / Dependencies / Evidence**：[有限证书语法](research/canonical/unified_ppa_joint_certificates.md#ujc-object)、[有限前缀后端](research/canonical/unified_ppa_joint_certificates.md#ujc-theorem)、[状态父版本 JP47–50](research/canonical/unified_ppa_joint_certificates.md#ujc-state-theorem)、[接收](research/audit/UNIFIED_PPA_REVIEW_2026_10_14.md)、[代码](research/code/unified_ppa/README.md)。PSD 是安全外松弛；半代数保秩/QE不承诺实用复杂度。
- **Scope / Counterevidence**：充分编译而非所有次单调类的完备定理；不自动供coverage、原图数据、物理GPPA提升或runtime停止。只回收 C208/C249 对应有限维/fullzero/物理桥子类，旧壳层机制保留。C278否定只用距离状态的完备版本；有限原生状态自动生成仍open。望远镜/Caristi/Fejér机制经典，不认证新收敛原理。

- **S05.01 的存在性补证**：[JP18/PE1–PE4](research/canonical/unified_ppa_joint_certificates.md#ujc-distance-potential-existence)把已有最小非负上解写成自足的有限路径等价：在同一个域内尺度边集上，每个起点的全部有限路径成本有共同有限上界，当且仅当存在支付全部边的有限非负距离势。零点归一、外包络与精确投影、统一势与逐算子势的量词分开。这里只抽取 JP18 的标量证明，不削弱本卡完整图、共同曲线、覆盖及定位结论的前件，不另登记同义 Claim。

<a id="c278"></a>
## C278-v1 · 独立一步包络与径向联合状态的两级信息障碍

- **Status**：`derived-checked`；原作者及独立 Astra 逐行冷核，根代理反算完整关系；公开优先未认证。
- **Exact Statement / First object**：完整 R关系 F(y)={y,y³}、lambda1、S0、rF=min(|y|,|y|³)，全输入完整 J={x/2,g(x)}，g+g³=id。全部政策有限长且总長恰|x0|；在每个0<R≤1，任意合法独立一步上界 tauhat/bhat 的可定义迭代都令 Σ bhat(tauhat^k(t0))=∞ 对每t0>0。联合长度W(t)=t成立。
- **Exact Statement / Second object**：完整 R²图 F((0,u))={(u+u³,xi):xi∈R}、其余空，lambda1、S0、dom上真r=|u+u³|。图闭半代数、全input J=T=(0,g(x1))，T²0，每闭球不变，所有轨道长度≤3||x0||。其精确一步距离—步长外关系含(g(t),sqrt(t²+g(t)²))，因虚假反复拼接成本不可和，不存在任何有限的仅距离长度势W认证全部该关系。两原生状态以W0=3t,W1=t修复同算法。
- **Definitions / Dependencies / Evidence**：[JP32–40](research/canonical/unified_ppa_joint_certificates.md#ujc-one-step-loss)、[JP41–46](research/canonical/unified_ppa_joint_certificates.md#ujc-distance-state)、[独立完整证明](research/novelty/2026_10_14_unified/independent_review.md#ir-distance-state-refutation)、[复算](research/code/unified_ppa/README.md)。
- **Scope / Counterevidence**：严格排的是两种信息压缩和其尾和/势门，不排经典一维顺序、其他Lyapunov、改进原图再认证或整体C208。第二对象原F不是全定义域，但完整PPA全输入，这是明确允许对象。仅距离完备性宽版已refuted；有限原生状态完备性另open。

- **S05.01 的 DD2 对接**：[JP46a](research/canonical/unified_ppa_joint_certificates.md#ujc-distance-state)对本卡第二个同一完整图给 $\lambda=1,U=H,\psi(r)=r,\Phi(t)=-2t^2$ 的全窗 E0，指定 $\varphi(t)=g(t)$ 由固定图直接认证。两步终止的实际统一预算仍不能支付精确投影关系的虚假无限拼接；这不是把原松下界的自由预算认证为该目标。原模型、零集、纤维和 C278 结论未更换。

<a id="c279"></a>
## C279-v1 · 仿射物理目标的 raw LMI 与全域非线性扰动认证

- **Status**：`derived-checked`；独立实际全文冷读 RC1–32、根代理重构；公开新颖性未认证。
- **Exact Statement / Raw object**：有限维、普通完整PPA、固定lambda>0，S=s0+kerN⊂zerF，N正交法投影；同输入最近锚。每个完整输出给提升z∈L、a=Az,w=Bz,e=(A+lambdaB)z，原图 zᵀQi z+Ri(z)≥0，signed Ri≤eta_i(||e||) 在同一块认证。alpha_i≥0及 kappa0²EᵀE−AᵀNA−Σalpha_iQi⪰_L0 推 d(y,S)²≤kappa0²d(x,S)²+Σalpha_i eta_i(d(x,S))；物理step LMI同理。
- **Exact Statement / Robust subclass**：全域F(y)=Dy+Ecal(y)，Ecal usc非空compact convex，每e∈Ecal(y)满足||e||≤epsilon||y||。sigma_min(I+lambdaD)>lambda epsilon 给完整J全input非空；所有根||y||≤||x||/[sigma_min(I+lambdaD)−lambda epsilon]。另epsilon<sigma_min(D)给完整S0及trueEB K=1/[sigma_min(D)−epsilon]；分母>1给全政策global finite length/zero吸收。
- **Evidence / Dependencies**：[RC-A/LMI](research/canonical/unified_ppa_raw_calculus.md#urc-lmi)、[RC-P完整coverage](research/canonical/unified_ppa_raw_calculus.md#urc-uncertainty)、RC25–26有理LMI、[接收](research/audit/UNIFIED_PPA_REVIEW_2026_10_14.md)、[代码](research/code/unified_ppa/README.md)。Kakutani的compactconvex/usc/selfmap均映射；所有远根由原方程下界控制。
- **Scope / Counterevidence**：LMI是充分S-procedure，不授无损；一般仿射子目标用于C277时另核fullS。和/逆/拉回保分解及锚，残差须重新取inf。diag(-1,.01),lambda3恢复锐100/103及全epsilon<.01扰动。非凸uncertainty不能默认Kakutani；不是argminprox、不默认其它SPD/变化核。逆图临界高阶正耗散+局部true linearEB仍可无限長，故长度门不可删。

<a id="c280"></a>
## C280-v1 · 方向与混合 Hilbert 核预算的同参数完整覆盖

- **Status**：`derived-checked`；独立实际全文冷读与根代理核正测度、商空间及完整纤维条件；公开优先未认证。
- **Exact Statement / General profile**：实Hilbert、lambda>0、非空全对图；Minty差z、反射差c。固定有界线性A、可逆有界Q0、有限个有界线性Pj:H→Hj（Hj为Hilbert空间），以及phi_j(s)=a_js+∫(1−exp(−ts))mu_j(dt)，a_j≥0、mu_j非负Borel、∫min(1,t)mu_j<∞。全对预算||Q0(c−Az)||²≤Σphi_j(||Pjz||²)有保持全部原参数的fullMinty扩张；该固定类graph-maximal iff full input，完整J单值。
- **Matrix corollary**：有限维全对(M0,R0)矩阵半单调，M=lambdaM0,R=R0/lambda,Q=I+M+R≻0,D=M−R,H=I−M−R+DQ^-1D⪰0。精确完成平方与商ranH^.5给同(M0,R0)完成，允许H奇异、无交换假设。H有负方向时同类极大只覆盖直线的RC19反例，故门不可删。
- **Full fiber conclusion**：有限维generalprofile另phi_j(s)=o(s)、I±A可逆，fullMinty同类极大图的原F(x)及F^-1(w)全部纤维非空compact、完整zerF非空compact；两物理坐标映射总degree分别sgn det(I±A)。全inputPPA不自动吸引这些zeros。
- **Dependencies / Evidence**：[UC14–24](research/canonical/unified_ppa_coverage.md#uc-hilbert-profile)、[正逆fibers/degree](research/canonical/unified_ppa_coverage.md#uc-full-fibers)、[矩阵RC15–19](research/canonical/unified_ppa_raw_calculus.md#urc-matrix)、[HE已核外部接口](research/canonical/holder_extension.md#he-extension)、[接收](research/audit/UNIFIED_PPA_REVIEW_2026_10_14.md)、[代码](research/code/unified_ppa/README.md)。
- **Scope / Counterevidence**：负型核/Hilbert/Kirszbraun机制经典；不是任意gauge，C281精确否定宽版。完成不保预指定zero集、trueEB、势函数或位置依赖restoring；critical direction barrier只在fullC及独立原始前件下另成立，不由extension自动保持。无限维正逆纤维紧/非空不在本结论。

<a id="c281"></a>
## C281-v1 · 良好近线性联合预算的极大完整图仍可缺 Minty 输入

- **Status**：`derived-checked`；独立全文冷读UC4–13及根代理精确反算；公开优先未认证。
- **Exact Statement / Objects**：每n≥1、lambda>0，定义f(W)=sqrt(1+2W)−1 (W≤3/2)，否则2W/3，D(r,s)=[r²+s²−f(r²+s²)]/2。D连续对称非负、D≤(r²+s²)/6、D(q,q)<q²；原图预算<Delta y,lambda Delta w>≥−D精确等价反射模omega(t)=t sqrt[1+min(t²,1)]，有限非减原点连续且≤sqrt2 t。
- **Conclusion / Complete model**：固定Minty域Z×R^(n−1)、C(k,u)=(sqrt2 k,u)。Cayley反构的完整闭F在该固定D全图类已经graph-maximal；完整S={0}×R^(n−1)，非空纤维true r=|beta x1|、beta=−(3−2sqrt2)/lambda，extended-real全域EB K=lambda(3+2sqrt2)。零输入驻定；J在每个非整数第一输入坐标为空。相邻锚两个反射球不交排所有可添加输入。
- **Evidence / Dependencies**：[完整自足UC4–13](research/canonical/unified_ppa_coverage.md#uc-maximal-hole)、[复算](research/code/unified_ppa/README.md)、[接收](research/audit/UNIFIED_PPA_REVIEW_2026_10_14.md)。平方差核非负型的精确三点值3/8。
- **Scope / Counterevidence**：反驳一般原点消失gauge或GU1良好包络+同预算极大性⇒fullMinty的宽版；不反驳C280/Hölder特定预算或假设domF全域的额外类。omega不凹/非次可加、∞不sublinear；不能扩大反驳范围。放宽到sqrt2t可完成，但改变原预算身份。

<a id="c282"></a>
## C282-v1 · 原始法切场的完整曲管认证与半阶临界

- **Status**：`derived-checked`；Astra实际完整冷审、root重构空球/degree、初版指数范围错误已修；公开优先未认证。
- **Exact Statement / Objects**：紧非空C²无边界M、正常管/reach下界rho；完整F定义在闭R管、管外空。每图w分为输出最近点处normal a、tangent b，<a,n>≥m||n||²，||a||≤L||n||，||b||≤C||n||gamma；0<m≤L，C≥0，gamma∈[.5,1]，至少一连续图模式。完整S=M，true rF≥m d。
- **Same parameters / Conclusion**：(1+lambdaL)R<rho，E_R=lambda²C²/[2(rho−(1+lambdaL)R)]，E_R R^(2gamma−1)<lambda m。alpha=1+lambda m−E_R R^(2gamma−1)>1。所有d(x,M)<R输入有完整输出；全部根d(y,M)≤d(x,M)/alpha，step≤lambdaL d/alpha+lambdaC(d/alpha)^gamma，zero全部驻定、同管留域、所有政策finite length/趋M。coverage用wholehomotopy边界下界，不预设输出小chart。
- **Critical / Mechanism**：gamma>.5可缩窗；gamma=.5的类级严格门m>lambdaC²/(2rho)，圆临界等号失败；未补偿gamma<.5双侧小管内侧输入coverage失败。另固定设计lambda圆弦精确补偿给每个0<gamma<1完整多值正面；这是不同原图，非任意步长/自然应用普遍结论。
- **Evidence / Dependencies**：[UC1–10](research/canonical/unified_ppa_curved_geometry.md#ucg-tube)、[圆临界攻击](research/canonical/unified_ppa_curved_geometry.md#ucg-critical)、[精确补偿](research/canonical/unified_ppa_curved_geometry.md#ucg-compensation)、UC28–29原物理C249/C250标量压缩排除、[代码](research/code/unified_ppa/README.md)、[接收](research/audit/UNIFIED_PPA_REVIEW_2026_10_14.md)。
- **Scope / Counterevidence**：完整的是本页闭管图或明确允许子关系，不授更大全域原图远根排除。多值图不自动有连续单值J/Euler接口。普通reach、degree机制经典；原生全域曲目标屏障/自然应用优势仍open。C=0曲率项消失才可单独去gamma门。

<a id="c283"></a>
## C283-v1 · co-hypo 真图停止的完整输出预算及类级锐端点

- **Status**：`derived-checked`；独立全文冷读UI13/UI14a–c/UI34–38与根代理核量词；公开优先未认证。
- **Exact Statement / Objects**：有限维F、完整闭非空S=zerF、U开、K/R/Wbar>0、lambda>2rho≥0，G⊂gphF含S×0；全图版本G=gphF。全部G图点/全部S锚<y−p,w>≥−rho||w||²。trueEB d(y,S)≤K rF(y)认证全部候选输出在rF≤Wbar；U_R每输入有精确G种子，R≤sqrt(c)Wbar，c=lambda(lambda−2rho)>0。
- **Algorithm / Conclusion**：全部接受输出w∈G_y，W=||w||≤Wbar，E=||x−y−lambda w||≤sigma W，0≤sigma<sqrt(K²+c)−K。全种子通过，所有输出d(y,S)≤kappa d(x,S)、step≤C d(x,S)，kappa=K/[sqrt(K²+c)−sigma]<1，C=(lambda+sigma)/(sqrt c−sigma)；严格C d0/(1−kappa)<dist(x0,Uc)给留域/零吸收/全部policyfinite length。
- **Sharp / Oracle / Evidence**：K≥rho且K>0时旋转完整F=(−rhoI+sqrt(K²−rho²)K90)^−1给严格阈值等号的真实恒范数不收敛政策，可缩放任意帽；不是diagonal本身锐阈值宣告。[UI8–14c](research/canonical/unified_ppa_inexact_interfaces.md#uic-cohypo)、[同点有证书membership UI34–37及邻近图点UI38的另一允许关系](research/canonical/unified_ppa_inexact_interfaces.md#uic-membership)、[接收](research/audit/UNIFIED_PPA_REVIEW_2026_10_14.md)、[代码](research/code/unified_ppa/README.md)。
- **Scope / Counterevidence**：运行不调用未知d/J但需真实图或明确membership证书；帽及候选域不能从旧精确输出自动借。innerfinite另sigma>0、严格帽、逼近非零图见证；精确种子存在不是oracle复杂度。relativeerror/energy机制经典，generalRL恢复C275不重新计新原理。一般GPPA物理提升另核。

<a id="c284"></a>
## C284-v1 · 固定与移动投影核的物理误差锐门及一致 SPD 反例

- **Status**：`derived-checked`；独立实际全文冷审UI23–33e，root提供并重构SPD反例，Fraction反算通过；公开优先未认证。
- **Exact Statement / Algorithm**：F=Id on R^n、完整S0、rF(y)=||y||，lambda>0、P正交投影(含0)。完整接受关系所有y满足||Px−Py−lambda y||≤sigma lambda||y||，sigma∈[0,1)。每input精确种子Px/(1+lambda)供应coverage；allerror方向保留。
- **Fixed / Moving conclusion**：固定P所有sigma<1皆物理finite length/趋0；有kerP时sigma1允许零输入逃逸。任意moving Pk的锐一步physical因子1/Lsigma，Lsigma=1+lambda−sigma lambda 当sigma≤lambda/(1+lambda)，否则sqrt[(1+2lambda)(1−sigma²)]。sigma<sqrt[2lambda/(1+2lambda)]给统一allpolicyfinite length；n≥2含rank1全类在等号有合法恒范数旋转，不授n1/满秩子类同一sharp必要性。
- **Independent exact SPD refutation**：R²、F=I+3K90 strongmono、lambda.1、完整S0,true r=sqrt10||y||。令Mk=.1I+.9 P_span{xk}，全exact metric更新Mk(x−y)=lambda F(y)唯一y=(20I−30K90)x/31，gain²1300/961>1；Mk谱始终{1,.1}，每fixedMk算法谱半径²10/31<1。故任意moving uniformSPD+strongmono+e0仍不能推出收敛。
- **Evidence / Dependencies**：[UI23–33](research/canonical/unified_ppa_inexact_interfaces.md#uic-projections)、[movingsharp](research/canonical/unified_ppa_inexact_interfaces.md#uic-moving)、[UI33a–e](research/canonical/unified_ppa_inexact_interfaces.md#uic-moving-spd)、[独立反算](research/novelty/2026_10_14_unified/independent_review.md#ir-moving-spd-refutation)、[代码](research/code/unified_ppa/README.md)、[接收](research/audit/UNIFIED_PPA_REVIEW_2026_10_14.md)。
- **Scope / Counterevidence**：物理lifting由本模型完整图方程推导，不是任意singularkernel的自动推广。Px0而x非zero时只接受精确zero，任意非zero逼近不能finiteinner；模型用可检查zero分支修复，一般oracle仍open。变化核的宽安全版已refuted；带明确跨步控制的原图非线性停止仍open。

<a id="c285"></a>
## C285-v1 · 最近零锚线性 PPA 的精确一步因子及局部收敛门

- **Status**：`derived-checked`。两个子代理分别重构极值与临界反例，主代理逐个核了完整关系、真残差、截断和趋零尺度。公开优先性待核。
- **Exact Statement / Objects / Domain**：有限维欧氏最近零锚、固定 \(\lambda>0\)、非空闭 \(S\subset\operatorname{zer}F\)、同一允许关系及覆盖。每步反射界 \(Lt\)，真实输出误差界 \(d(y,S)\le Kr_F(y)\)，其中 \(L\ge0,K>0,t=d(x,S)\)。保留 \(B(R)/\lambda\le\bar t\) 及初值严格预算约定。令 \(b=(1+L)/2,\eta=\lambda/K\)。
- **Conclusion / Quantifiers**：每个允许输出有 \(d(y,S)\le mt\)，其中 \(m=\min\{b,b/\eta,\sqrt{(1+L^2)/(2(1+\eta^2))}\}\)。正距离输入存在须 \(b\ge\eta/(1+\eta)\)。在可行域上，允许关系类（甚至完整闭图近端）在维数至多二达到此因子。保证类内全部允许选择局部收敛的严格门为 \(L<\sqrt{1+2\eta^2}\) 当 \(0<\eta\le2\)，为 \(L<2\eta-1\) 当 \(\eta>2\)。两支等号均有任意小不收敛输入。若零点局部孤立且 \(\eta>2\)，缩邻域后任意有限 \(L\) 都有因子至多 \(1/(\eta-1)\)。
- **Definitions / Dependencies / Evidence**：[一步联合包络及严格实例](research/canonical/rleb_sharp_linear_frontier.md#rsl-envelope)、[三支达到](research/canonical/rleb_sharp_linear_frontier.md#rsl-factor)、[完整反例与留域](research/canonical/rleb_sharp_linear_frontier.md#rsl-threshold)。用 C02-v3 的有限前缀证明控制留域，保留 C253 能量项并补几何可行与锚距半和界。后两项的最小值是候选 A 的线性上界。一般模包络在同一合同中给充分性。
- **Counterevidence / Scope**：C253 作为充分条件仍有效。高 \(\eta\) 的必要性用允许多值、非孤立零集。二维旋转不能宣告固定一维锐性，最近锚反例也不能宣告全对或连续单值子类的同一最优门。
- **External evidence / Novelty（2026-11-20）**：[DD1 六路先例核查](research/novelty/DD1_PRIOR_ART_2026-11-20.md) 用 \(L=\sqrt{1+4\sigma},\eta=1/\rho\) 给出 DD1 固定二次包络与本版本的对应。Alcantara arXiv:2611.20523v1 Remark 3.5 已明写根式能量分支；同文步长界及更早半单调 resolvent 常数可重建另一充分分支。完整分段锐门与本类临界反例未在本次所读外部来源定位，公开优先继续未决；内部数学状态和本版本量词不变。
- **DD1 当前符号下的复核**：[D1S2–D1S8](research/topics/dd2/dd1_recovery.md#dd1-critical-full-operators)用反射系数 \(c_\sigma=\sqrt{1+4\sigma}\)、\(\eta=1/L_{\rm DD}\) 重构两个临界完整图，直接核锚积、全纤维、精确零集、全部覆盖与任意小不变窗。原反射参数 \(L\) 与当前 \(L_{\rm DD}=\ell/\lambda\) 不混用；这是 S03.06 的实际等号失败证据，维数和受限目标范围不变。
- **成文位置**：[DD1 英文正文](发表成果整理/DD/sections/dd1.tex)在扩张例之后，以当前 \(L_{\rm DD}\) 写出两支临界不收敛构造及完整真残差、全覆盖和任意小不变邻域的证明；本版本身份、状态和公开优先性判断保持不变。
- **S03.GATE 的全坏侧补证**：[D1K1–D1K8](research/topics/dd2/dd1_recovery.md#dd1-final-calibrated-gate)补全旧反射参数与当前二次预算的精确换名。每个当前 \(\sigma\ge T(L_{\rm DD})\) 均有实际最小缺陷为 \(\sigma\)（因而实际反射比为 \(\sqrt{1+4\sigma}\)）的持续合法旋转／二周期，完整真残差、精确零集和全选择不变窗直接核查；不是只把临界例的声明常数放大。当前给定的误差界系数 \(\ell=K\) 只需有效，固定图和一维的必要性范围不因补证扩大。

<a id="c286"></a>
## C286-v1 · 固定核 GPPA 的物理局部指数与原值域条件桥

- **Status**：`derived-checked`。
- **Exact Statement / Objects / Domain**：有限维欧氏空间、固定核 \(v\)、步长 \(\lambda>0\)、非空紧 \(M\subset F^{-1}(0)\)。完整 \(J^v_{\lambda F}\) 在共同近邻内连续单值，记为 \(T\)，且逐输入 \(d(Tx,M)\le\kappa d(x,M)\)，\(0<\kappa<1\)。
- **Conclusion / Quantifiers**：局部物理指数等于 \(M\) 的有理 Čech Euler 数。各阶秩有限且仅有限阶非零。C249 条件供统一尾和 ENR；全局连续完整扩展和边界无固定点另给管外指数差额。若 \(D_v=v-v\circ T\) 连续、在边界上非零且与物理差内积非负，两次数相等。非零次数时，边界最小核差除以 \(\lambda\) 给原值域开球与连续扰动余量。
- **Dependencies / Evidence**：[固定核 GPPA 的物理局部指数与原值域条件桥](research/canonical/gppa_physical_local_index.md)。子代理独立构造，主代理复算陷获多面体、Čech 稳定像、环境指数及完整反例。Benjamin–Gottlieb §2.1 指数性质，Wendl Theorem 43.25 紧对连续性。
- **Counterevidence / Scope**：局部指数无需有限物理长度。相同核和完整 \(T\) 可有不同原值域，即使核线性单调、物理指数为正。多值情形需另核上半连续性、无环性及指数接口。公开先行性待核。

<a id="c287"></a>
## C287-v1 · 紧零簇的非 Dini 绕行与多项式有界可定义有限长度

- **Status**：`derived-checked`。
- **Exact Statement / Objects / Domain**：任意连续、非减、凹、零处取零且 Dini 积分发散的 \(\omega\)，任意 \(\lambda>0,\ 0<q<1\)。另给独立正面：在同一多项式有界 o-minimal 实域结构中可定义的闭目标、输入域及实际允许图，有覆盖、\(\kappa<1\) 距离收缩和统一趋零步界。
- **Conclusion / Quantifiers**：构造全域连续单值 \(F\) 和同胚完整 \(J_{\lambda F}\)，在单位圆小闭不变管上满足指定最近零锚 \(\omega\)、同窗真残差误差界及直接兼容，并有精确距离比 \(q\)。全部非零距离管内轨道无限长且聚点集为整圆。正面：可定义实际位移上包络有幂上界，给全部选择局部有限长度、点收敛和几何点尾。
- **Dependencies / Evidence**：[紧零簇的非 Dini 绕行与多项式有界可定义有限长度](research/canonical/rleb_dini_geometry.md)。子代理独立构造，主代理核单步窗、反演、发散累角和控制实际包络。可定义增长导入 van den Dries–Miller 1994 §1.3。
- **Counterevidence / Scope**：仅证给定凹非 Dini 模的最坏类；未要求全对 RL 或单轨模必要性。正面同时保留统一趋零步界及严格几何收缩。C10 对数直漂与 C214/C219 核输运保持原身份。公开先行性待核。

<a id="c287-v2"></a>
## C287-v2 · 同一给定非 Dini 模的局部全对 RL 紧圆绕行

- **Status**：`derived-checked`；主代理独立重构旋转差分、常数预算、同窗量词及内部兼容模；未参与构造的 reviewer 重新核对了割线斜率、\(\theta\) 的两点估计、\(R<1/2\) 最近零簇和局部 pair gate。公开先行性仍待核。
- **Exact Statement / Objects / Domain**：给定连续、非减、凹 \(\omega\)（\(\omega(0)=0\)、\(\int_0^{r_0}\omega(t)\,dt/t=\infty\)）、\(\lambda>0\)、\(q\in(0,1)\)。存在同一全局连续单值 \(F=(J^{-1}-I)/\lambda\) 与全局同胚完整预解式 \(J\)，零集为 \(\{0\}\cup S^1\)。取 \(R<1/2\) 足够小，\(U_R=\{x:d(x,S^1)\le R\}\)（其中 \(S^1\) 是该管的最近零簇），并定义局部全对门 \(\mathrm{RL}_\omega(R)\)：对所有 \(x,x'\in U_R\) 且 \(\|x-x'\|\le R\)，令图点为 \((Jx,(x-Jx)/\lambda)\) 与 \((Jx',(x'-Jx')/\lambda)\)，要求反射差满足
  \[
  \|[2J-I]x-[2J-I]x'\|\le\omega(\|x-x'\|).
  \]
- **Conclusion / Quantifiers**：同一构造还满足 \(d(Jx,S^1)=q\,d(x,S^1)\)，并保留 C287-v1 的真实残差 EB、最近零锚 RL、coverage、严格初值预算、每条非零轨道无限长及整圆聚点集。具体地，取 \(K=20\)、\(\Omega=\omega-Kt\)、\(b=\Omega/4\)、\(m=2b/\sqrt{1+b^2}\)，则 \(2m+(9+8q)t\le\omega(t)\)，从而得到 \(\mathrm{RL}_\omega(R)\)。同时定义内部模
  \[
  \widehat\omega(t)=2m(t)+(13+4q)t\le\omega(t),
  \qquad \widehat B(t)=\frac{t+\widehat\omega(t)}2=m(t)+(7+2q)t,
  \]
  缩小窗口使 \(H(t)=m(t)-(1+q)t\) 严增且 \(H(ct)\ge\widehat B(t)\)（任意固定 \(1<c<1/q\)），则 \(\psi(s)=qH^{-1}(\lambda s)\) 给出同窗真残差和直接兼容。故这里严格区分：给定 \(\omega\) 是全对 RL 的同模上界，\(\widehat\omega\) 是 RLEB 动力学的较小内部模；不声称同一个 \(\omega\) 自动满足半和兼容。
- **Dependencies / Evidence**：[C287-v2 规范证明](research/canonical/rleb_dini_geometry.md#rdg-winding) 的 §1A；\(\|p-p'\|\le4\delta\)、\(\|R_t-R_{t'}\|\le m(\delta)\)、\(t'\|R_t-R_{t'}\|\le\delta\) 给 \(\|[2J-I]x-[2J-I]x'\|\le2m(\delta)+(9+8q)\delta\)。凹非 Dini 割线斜率给 \(\Omega,m,H\) 的局部单调性及 \(H(ct)\ge\widehat B(t)\)；Dini 发散减去线性项后仍发散，故整圆绕行和无限长度保留。独立审查记录见 `research/audit/C287_V2_REVIEW_2026-11-14.md`。
- **Counterevidence / Scope**：\(\mathrm{RL}_\omega(R)\) 是局部同尺度图块断言，不是对整个全局图、任意输入尺度或环带外的全对模。\(F\) 通过同胚反演构造，未要求单调、次微分或自然凸优化来源。全对 RL 与 RLEB 兼容使用的模被明确分开；不得把 \(\widehat\omega\le\omega\) 偷换成同一模兼容。外部优先性和更自然的单调/梯度模型仍开放。

<a id="c288"></a>
## C288-v1 · 仿射与紧光滑目标的最近零锚锐收敛阈值

- **Status**：`derived-checked`。独立构造后主代理重算切法分解、二阶图余项、完整关系和边界例。公开先行性待核。
- **Exact Statement / Dependencies**：保留 [C285](#c285) 的最近零锚、覆盖、闭目标及同窗真线性误差界，令 \(t=d(x,S)\)、\(\eta=\lambda/K\)。另取 (i) 仿射 \(S\) 或 (ii) 紧 \(C^2\) 无边界嵌入子流形 \(S\)。
- **Conclusion / Evidence**：仿射最坏一步因子为 C285 的三项与 \([1+\sqrt{1+\eta^2(L^2+3)}]/(2\eta^2)\) 的最小值，在非空参数域上可达。两类的统一严格门均为 \(L<\sqrt{1+2\eta^2}\) 当 \(0<\eta\le2\)，为 \(L<\sqrt{4\eta^2-7}\) 当 \(\eta>2\)。流形的严格门需缩小工作半径。高参数仿射临界例是连续单值线性切法剪切二周期，紧流形临界由含平片的光滑曲线达到，高参数可取全域连续单值完整预解式。见 [仿射分解与达到](research/canonical/rleb_nearest_anchor_geometry.md#rng-affine) 与 [二阶近似和紧目标构造](research/canonical/rleb_nearest_anchor_geometry.md#rng-manifold)。
- **Scope**：必要性对有限维类；固定目标、原 F 强制单值及固定余维各需另核。未给一般非仿射有限窗最优一步常数。

<a id="c289"></a>
## C289-v1 · 解析非单射单调核的环境次数障碍及光滑反面

- **Status**：`derived-checked`。独立推导并核径向双阱的全部方程和真实残差。公开优先性待核。
- **Exact Statement / Objects**：\(v:\mathbb R^n\to\mathbb R^n\) 全域实解析、单调、非单射。存在非零方向 \(d\)，使 \(v(\mathbb R^n)\) 位于仿射超平面 \(v(a)+d^\perp\)。因此对任意完整连续单值物理 GPPA 的 \(D_v=v-v\circ T\)，环境 Brouwer 次数只要有定义就为零。
- **Countermodel / Evidence**：[同窗原方程证明](research/canonical/gppa_physical_local_index.md#gpi-kernel-rank)给 \(\mathbb R^3\) 中双阱梯度 \(F(y)=(\|y\|^2-1)y\)、\(\lambda=1\) 和光滑凸径向核，在球面任意近邻都有非单射纤维，完整 GPPA 全域连续单值。共同小管有 C249 全前件，满足 C286 核差边界门且次数为 2。
- **Scope**：反例的核有意设计。解析结论需要全域和单调，环境次数为零不否定其他取值证明或商空间次数。光滑模型的原值域亦可径向直接分析，不能据此提出独占应用优势。

## C290-v1 · 固定 Lipschitz 常数的异质跨点平方容差判据

- **Status**：`derived-checked`。独立审查未读主证明即复构必要性、混合球抵消和有限维支撑截断。
- **Exact Statement**：实 Hilbert \(X,Y\)，非空任意 \(A\subset X\)，\(C:A\to Y\)，\(\sigma\ge0\)，各 \(e_a\ge0\) 有限。存在全域 \(\sigma\)-Lipschitz \(N\) 且全部 \(a\in A,q\in X\) 满足 \(\|C(a)-N(q)\|^2\le\sigma^2\|a-q\|^2+e_a\)，当且仅当全部有限支撑概率权重满足 \(\operatorname{Var}_w C-\sigma^2\operatorname{Var}_w I\le\sum w_a e_a\)。有限维目标 \(Y\) 仅需支撑至多 \(\dim Y+1\)。公共最优容差为方差差的上确界，有限时有映射达到。
- **Dependencies / Evidence / Scope**：[方差判据证明](research/canonical/quadratic_cross_approximation.md#qca-criterion)用平方恒等式、闭球相交及弱紧性，无数据闭性或可分性限制。最优权重在无限数据上未必存在。与 Ciosmak 保距延拓的量词差和共同证明背景见[文献对照](research/canonical/quadratic_cross_approximation.md#qca-prior)。

## C291-v1 · 每个固定维数的正反影子锐因子

- **Status**：`derived-checked`。探索与独立审查分别重构上界。
- **Exact Statement**：在 \(H=\mathbb R^n\)、\(n\ge1\) 上保留 C03 的全对全尺度、非空完整图和参数。强单调双 Lipschitz 同胚 \(A\) 的两个同底点统一误差 \(\lambda\|v-A(x)\|\) 与 \(\|x-A^{-1}(v)\|\) 的最优普遍界同为 \(R\sqrt{n/[2(n+1)]}\)，\(R=L^{1/(1-\gamma)}\)。
- **Dependencies / Evidence / Scope**：[上界与下界](research/canonical/quadratic_cross_approximation.md#qca-shadow)从 C290、全尺度 Hölder 二次超额和 C03 反演，以及同一可达边长的正则单纯形得到。保留指定锚的误差结论另属 C03，不从此推出。外部先行性待核。

## C292-v1 · 有限 Hölder–RL 跨点预算的精确判定与近似界

- **Status**：`derived-checked`。独立复核另一有理构造、coNP 证书和有符号超额的抽样恒等式。
- **Exact Statement**：有理有限 Cayley 数据，维数随输入增长。固定 \((\lambda,L,\gamma)=(1,1,1/2)\) 和斜率 \(\sigma=1/2\)，判定 C290 公共有理平方容差是否可行是 coNP-完全，精确预算为 NP-hard。对通常有限数据公共预算，经验权重分母 \(s\) 的最大值 \(B_s\) 介于 \((1-1/s)B\) 与 \(B\)，给相对误差 PTAS。若 \(\mathrm P\ne\mathrm{NP}\)，固定参数类也无完全多项式时间相对近似方案。
- **Dependencies / Evidence / Scope**：[构造、证书和近似](research/canonical/quadratic_cross_approximation.md#qca-complexity)，依赖 C290、Motzkin–Straus 定理 1 与 CLIQUE 复杂性，另有[精确复算](research/code/quadratic_cross/results.json)。它检验全查询约束，不决定 C19 同站点 QP、实际正反误差的最优化或真实纤维非空。

## C293-v1 · 任意 Banach 空间上 Hölder 最小位移的线性上界

- **Status**：`derived-checked`。独立重构了非反身空间的嵌套凸包和上确界缩放论证。
- **Exact Statement**：实 Banach 空间 \(X\)，\(0<\gamma<1\)。\(\Lambda_\gamma(X)\) 是全部非空有界闭凸 \(K\) 及归一化 \(\gamma\)-Hölder 自映射的最小位移上确界。则 \(\Lambda_\gamma(X)\le(1-\gamma)J_{\mathrm{rel}}(X)\)。有限维恒为零，无限维为 \(\Theta_X(1-\gamma)\)。
- **Dependencies / Evidence / Scope**：[缩放与下界](research/canonical/holder_minimal_displacement.md#hmd-characteristic)。上界无需反身性、最小不变集或圆心达到。下界调用 Lin–Sternfeld 正位移，再平均并缩放。最优系数与外部先行性开放。

## C294-v1 · 完整全局 Hölder–RL 的最坏真值域缺口

- **Status**：`derived-checked`。独立核验完整凸投影归约和归一化阶。
- **Exact Statement**：实 Hilbert \(H\)，\(D_\gamma(H)=\sup_C\inf_p\|p-C(p)\|\)，其中 \(C:H\to H\) 为全尺度系数至多 1 的 \(\gamma\)-Hölder 映射。则 \(D_\gamma=\Lambda_\gamma\le(1-\gamma)/\sqrt2\)。同参数完整满 Minty 输入关系，在全部目标和图的最坏值域及定义域距离分别恰为 \(R D_\gamma/(2\lambda)\) 和 \(R D_\gamma/2\)，\(R=L^{1/(1-\gamma)}\)。无限维值域的归一化最坏阶为 \(\Theta(1-\gamma)\)，下界阶可与同一关系唯一零点共存。
- **Dependencies / Evidence / Scope**：[Hilbert 与原关系](research/canonical/holder_minimal_displacement.md#hmd-range)用 C183 完整 Cayley 表示、C293、投影和 Jung 界。首项系数与原文优先性待核。值域以距离计，正距离排除近似可解；小距离本身不授予纤维非空。

## C295-v1 · 光滑三维梯度 Hölder–RL 零集的 proper 临界集分类

- **Status**：`derived-checked`。经独立重构，三维光滑环域与 collar 是显式外部输入。
- **Exact Statement**：固定 \(\lambda>0\)、\(0<\gamma<1\)，非空紧 \(K\subset\mathbb R^3\) 可由某个光滑全局梯度 Hölder–RL 算子作为完整零集实现，当且仅当 \(K\) 是某个光滑 proper 实函数的完整临界集。正面可取光滑完整近端微分同胚。任意已有光滑全局梯度 Hölder–RL 的近端为唯一全局近端极小解。
- **Dependencies / Evidence / Scope**：[完整论证](research/canonical/gradient_holder_budget.md#ghb-topology)。Grayson–Pugh Theorem 2.9、4.13、2.15 的拓扑分类是已知结果；本命题给专门的梯度 RL 对应。量化至任意严格阈值另见 C296。

## C296-v1 · 给定三维嵌入的梯度 Hölder–RL 最优预算及端点见证

- **Status**：`derived-checked`。独立审查重新构造凸包围、小幅势及保零领口。
- **Exact Statement**：在 C295 的 properly critical \(K\)、同一嵌入及固定 \(\lambda,\gamma\) 下，全部光滑梯度实现的全尺度 Hölder 常数下确界为 \(\operatorname{diam}(K)^{1-\gamma}\)。每个严格较大 \(L\) 可实现，且完整 resolvent 为光滑微分同胚。非退化线段和正则四面体顶点不达到端点，三个特定共线点达到。
- **Dependencies / Evidence / Scope**：[下确界及可达性](research/canonical/gradient_holder_budget.md#ghb-infimum)及[端点例](research/canonical/gradient_holder_budget.md#ghb-endpoint)，另有[有限复算](research/code/gradient_holder_budget/results.json)。结论无附加速度或定量误差界前提。一般端点空间、外部优先与四大期刊判断仍开放。

## C297-v1 · 有界精确 PPA 聚点集的同维刻画

- **Status**：`derived-checked`。探索与审查独立重构精确反向弦并核取样、非负保零和外尾。Fokin 的同维连续几何明确导入。
- **Exact Statement**：固定 \(d\ge1\)、\(\lambda>0\)。非空紧 \(K\subset\mathbb R^d\) 可成为一条有界精确 PPA 轨道的聚点集，当且仅当其连通且等于补集某连通分量的整个边界。充分性可取其恰为全局最小集，\(f\) 光滑强制，\(\nabla^2 f\ge-I/(2\lambda)\)，且外部为精确 \(\|x\|^2/(2\lambda)+b\)；真实子问题唯一，完整图具有各指数全尺度 Hölder–RL。任意欧氏紧连通集经一维自然提升可实现。
- **Dependencies / Evidence / Scope**：[必要性、构造及先行边界](research/canonical/exact_proximal_limit_sets.md)；只由 Fokin Theorems 2、4 导入正则末端曲线。必要性已适用于连续目标的有界真实全局精确轨道，未要求完整临界集等于 \(K\)。[精确弦复算](research/code/exact_proximal_limit/results.json)为高精度有限证据。

## C298-v1 · 固定 Hölder 预算下的精确近端聚点集实现

- **Status**：`derived-checked`。审查员独立核了投影界、保留轨道与外部法向积分。
- **Exact Statement**：保留 C297 充分方向的 \(K,\lambda\)，固定 \(0<\gamma<1\)。每个 \(L>\operatorname{diam}K^{1-\gamma}\) 都可要求同一个完整梯度图的全对全尺度 RL 常数至多 \(L\)，仍保持 Hessian 下界、精确 PPA 的 \(\omega=K=\arg\min f\) 及强制性。该类的 \(L\) 下确界是 \(\operatorname{diam}K^{1-\gamma}\)。
- **Dependencies / Evidence / Scope**：[精确轨道和严格预算](research/canonical/exact_proximal_limit_sets.md#epl-budget)，依赖 C297 精确弦和 C296 的凸距离外尾。此版本不用原点中心的精确各向同性尾；临界常数是否达到另是开放问题。

## C299-v1 · 标准梯度下降的完整聚点集同维刻画

- **Status**：`derived-checked`。Moreau 包络转移与整条线段的下降分别推导。
- **Exact Statement**：在全部光滑强制 \(u:\mathbb R^d\to\mathbb R\) 和标准恒定步长 \(0<\eta\le1/L\) 的梯度下降中，\(L>0\) 为全局 Lipschitz 梯度上界，有界轨道可能的聚点集恰为 C297 所述紧连通补分量边界，每个可取为完整全局最小集。
- **Dependencies / Evidence / Scope**：[梯度下降转移](research/canonical/exact_proximal_limit_sets.md#epl-gradient-descent)。充分性用 C297 的同轨道 Moreau 包络，必要性用保留整段的斜率估计，既有离散文献的系统优先性仍开放。

## C300-v1 · 标准 c0 一般凹模位移特征的确切值

- **Status**：`derived-checked`。独立审查未读提案即重新构造逐坐标 Lipschitz 修正及下界移位。
- **Exact Statement**：标准 \(c_0\) 单位球的 \(\omega\)-连续自映射中，\(\omega\) 连续非减凹、\(\omega(0)=0,\omega(1)=1\)，最坏最小位移等于 \(\max_{[0,1]}(\omega(s)-s)\)。\(\omega(s)=s^\gamma\)、\(0<\gamma<1\) 时，全域映射的同类上确界也恰为 \((1-\gamma)\gamma^{\gamma/(1-\gamma)}\)。
- **Dependencies / Evidence / Scope**：[逐坐标夹逼和移位屏障](research/canonical/holder_minimal_displacement.md#hmd-c0)，[有限复算](research/code/c0_displacement/results.json)。不等同于跨所有有界闭凸集的 \(\Lambda_\gamma(c_0)\)。已读最近文献不含等同公式，精确优先仍未穷尽。

## C301-v1 · 固定非紧 Hilbert 凸集及任意 Banach 单位球的 Hölder 位移阶

- **Status**：`derived-checked`。两种小像与恒等平均机制独立推导核验。
- **Exact Statement**：固定非空有界闭凸 \(K\) 紧时，归一化 \(\gamma\)-Hölder 自映射的最坏最小位移为零。若 \(K\) 是非紧 Hilbert 有界闭凸集，或是直径小于 1 的非紧 Banach 有界闭凸集、任意无限维 Banach 的闭单位球，则固定 \(K\) 的最坏位移为 \(\Theta_K(1-\gamma)\)。
- **Dependencies / Evidence / Scope**：[固定集合结论](research/canonical/holder_minimal_displacement.md#hmd-fixed)依赖 C293、Lin–Sternfeld 与凸投影或径向截断。任意固定非 Hilbert 凸集的推广尚缺与原对象相容的小像 Lipschitz 自映射；Bessaga 的印刷膜接口不能直接用来关门。

## C302-v1 · 强对数凸 Denjoy–Carleman 总权重的近端动力学分界

- **Status**：`derived-checked`。先有独立重构，再以现有规范正文复审内部权重、统一全阶界、Beurling 零延拓、源定理约定和完整近端。外部发表优先仍开放。
- **Exact Statement**：固定有限维与 \(\lambda>0\)，总权重 \(M_0=1,M_j>0\)、\(M_j/j!\) 对数凸。若 \(\sum M_{j-1}/M_j=\infty\)，每个 \(E^{\{M\}}\) 目标的有界全局精确 PPA 轨道有限长度并收敛，标准梯度下降亦然。若和有限，则 C297 的所有同维允许聚点集可由同类 Beurling \(E^{(M)}\) 势实现，仍可要求完整全局最小集等于聚点集、强制、统一弱凸、精确二次尾或 C298 任意严格预算。C299 的标准梯度下降实现保持所述类。
- **Dependencies / Evidence / Scope**：[双向分界与全阶证明](research/canonical/quasianalytic_proximal_dichotomy.md)以 RSW 定理及 KL 导入收敛侧，非准解析构造经解析射线、内部权重与反向弦。维数至少二时才有非平凡失败。任意有限 \(\alpha>1\) 的对数权重实现同一个函数在所有 Gevrey \(s>1\)，不是随 \(s\) 换函数。未推及不具强对数凸条件的通用权重矩阵。

<a id="c303"></a>
## C303-v1 · 二阶阻尼梯度系统的开盆域圆形非收敛

- **Status**：`candidate`。HJ 螺旋管的显式渐近估计和 w=v+∇f 指数衰减可闭合首次离开 bootstrap；尚未完成独立规范接收和外部优先性审计。
- **Exact Statement**：存在 C∞ 势 f:R²→R、阻尼 a>0、势 χ_a=af−||∇f||²/2 及相空间非空开集 U，使每个解 x''+ax'+∇χ_a(x)=0 从 U 出发全局存在、有界且 ω(x)=S¹，因而不收敛。
- **Objects / Dependencies**：HJ 2020 的 C∞ 圆形开盆构造；大角度管内 Y=−∇f 的 Y_θ ~ θ exp(−θ²)、径向面内向余量 m_face(θ) ~ exp(−θ²+θ)（与管中点 m(θ) 分离）；a>sup λmax(∇²f) 时 w'=(∇²f−aI)w。连续证明稿见 research/topics/path_dynamics/second_order_open_basin_proof_v1.md，显式管估计见 research/topics/path_dynamics/hj_tube_estimates_v1.md；变量步惯性 PPA 桥见 research/c303_discrete_bridge.md 及其 v2/v3/v4 攻击稿，source-conditional 的全局 coverage 见 research/c303_global_bounds.md，normal-error 递推见 research/c303_normal_error_recursion.md，公共尾管与首接触审计见 research/c303_tau_common_tail_v5.md，cutoff-free outer-strip 门见 research/c303_outer_strip_gate.md，有限前缀共同余量见 research/c303_finite_prefix_margin.md，transient 角度误差尾见 research/c303_transient_angular_error.md，第二轮独立审查见 research/audit/C303_BRIDGE_REVIEW_ROUND2_2026-11-15.md。
- **Key Objection / Next Evidence**：三席交叉审查已重构连续首次离开 bootstrap，未发现新的动力学符号或量词致命缺口；显式局部常数已整理为 [HJ 管估计引理](research/topics/path_dynamics/hj_tube_estimates_v1.md)，最终复核见 [HJ final review](research/audit/HJ_SECOND_ORDER_FINAL_REVIEW_2026-11-15.md)。变量步惯性 PPA 桥已有完整图 coverage 候选；[全局导数/coverage 引理](research/c303_global_bounds.md)在 source-conditional 全局 C∞ cutoff 延拓下已单独闭合小步长全域 resolvent 门，[normal-error 递推引理](research/c303_normal_error_recursion.md)闭合 D4--D5 及 \(\tau\)-路径的统一 \(O(h_k)\) 误差，v3 的连续 \(\tau\)-路径修补整数步跨壁量词，v4 以指数超解闭合 \(\alpha>2/3\) 的角度 schedule 门，但 outer-strip 尾部分离目前只在显式 cutoff-free 选择下有条件门（见 research/c303_outer_strip_gate.md），首接触的几何常数仍需核对；有限前缀共同开集已有条件性构造（见 research/c303_finite_prefix_margin.md），不能用普通 PPA 的一阶 \(\nabla f\) 桥替代 \(\nabla\chi_a\) 惯性对象。仍须按 HJ 原页逐字核 cutoff 的确切约定、F 与边界参数身份，并完成上述离散义务。Remark 3 的 open-problem 事实已核，但不等于外部优先性认证。
- **Independent audit update**：`research/audit/C303_TRANSIENT_QUANTIFIER_REVIEW_2026-11-15.md` 记录双侧角度、首个 drop 阈值与 \(T_{\rm tr}\) 修补后的独立裁决；共同停止域、HJ cutoff/outer-strip 源构造和外部优先性仍未闭合。
- **Cutoff source gate**：`research/c303_hj_cutoff_construction.md` 给出满足 HJ 明示 support 条件的 source-conditional 紧连通外环 cutoff；原文是否还有未摘录的 cutoff 约束仍须逐字核验。
- **Common stopping-domain merge**：`research/c303_common_stopping_domain.md` 将核心管、outer strip、瞬态角度尾和 \\(\\tau\\)-path 首接触合并为 conditional minimal-index proof；共同停止域和投影 lift 条件仍未升级为无条件定理。
- **Exact endpoint replacement**：`research/c303_exact_endpoint_barrier.md` 的 EP1–EP4 与 EP7–EP8 从终点 resolvent 方程直接推出法向首接触和双侧极角增量，可替代导数定义的 CS5/TE2；平面 face (EP6) 证明 \(q_k\) 项是结构性必要的，且径向量词必须使用独立的 \(m_{\rm face}(\theta)=m_0e^{-\theta^2+\theta}\)，不能与 HJ 管中点 \(m(\theta)\) 混用。裁决仍为 partial replacement / continue validation。 独立复核见 `research/audit/C303_EXACT_ENDPOINT_BARRIER_REVIEW_2026-11-15.md`；该复核要求缩放同伦上的统一可逆性与 radial margin 记号。
- **Common-domain independent audit**：`research/audit/C303_COMMON_STOPPING_DOMAIN_REVIEW_2026-11-15.md` 及其修订记录逐项复核 CS4 停时量词、\(K/j\) 索引和统一 \(h_j e^{\theta_j}\) 界；裁决为 continue validation，CS1 HJ source/lift gates 仍未闭合。
- **HJ source audit**：`research/audit/C303_HJ_SOURCE_AUDIT_2026-11-15.md` 核对了 \(\theta_{\rm supp}\in(0,2\pi)\) 的窄 dumbbell 修补，并记录原文 (X:=\nabla f) 与显式 (Y=-\nabla f) 的身份冲突；source gate 仍为 conditional。
- **Priority audit**：`research/audit/C303_PRIORITY_AUDIT_2026-11-15.md` 排除了把 generic inertial PPA 或隐式二阶格式作为新颖性中心；EP/W 只保留 provisional priority，主要增量必须是同一 HJ \(F=\nabla\chi_a\) 的完整变量步开盆非收敛定理。
- **Near-critical schedule candidate**：`research/c303_sharp_schedule_bootstrap.md` 在补上双侧 lower-angle 义务后，给出 \(W_k=\exp(z_k^2)\) 的条件性比较，并把首接触的充分步长门候选推进到任意固定 \(1/2<\alpha<1\)；这是 schedule improvement candidate，不是已闭 C303 定理或四大级贡献。
- **W→common-domain interface audit**：`research/audit/C303_W_SCHEDULE_COMMON_DOMAIN_REVIEW_2026-11-15.md` 将 WS1–WS15 接到 CS3–CS7，固定 \(\alpha>1/2\) 后选择 \(\varepsilon\)，并显式保留 \(T_{\rm tr}=t_{K_*}\le T_*\) 的统一有限前缀时间义务；独立比率复核见 `research/audit/C303_SHARP_SCHEDULE_COMMON_DOMAIN_REVIEW_2026-11-15.md`。两者均为 conditional integration / continue validation，\(\alpha=1/2\) 仍受对数障碍阻断。
- **Finite-prefix W extension audit**：`research/audit/C303_FINITE_PREFIX_W_EXTENSION_REVIEW_2026-11-15.md` 独立核查现有有限前缀构造只需 \(\alpha<1\) 即可给出固定 \(\alpha\) 的 \(T_{\rm tr}\le T_*\)；共同空间邻域保留 \(\varepsilon_0\le c h_0^2\) 的步长依赖，不能升级为统一正速度半径。状态为 source-conditional / continue validation。
- **Finite-prefix scope review**：`research/audit/C303_FINITE_PREFIX_ALPHA_SCOPE_REVIEW_2026-11-15.md` 独立攻击 \(T_{\rm tr}\) 和初始开集量词；没有发现固定 \(\alpha\in(1/2,1)\) 下的有限前缀反例，但明确速度半径随 \(h_0^2\) 缩小且 lifted angle 需限制在有界子带。
- **Major-contribution frontier review**：`research/audit/C303_MAJOR_CONTRIBUTION_FRONTIER_REVIEW_2026-11-15.md` 给出 Truth / Value / Novelty / Mechanism / Ambition 分层及 continue validation 裁决；完整离散开盆定理与逐项优先性仍未闭合。
- **Critical endpoint obstruction**：同一页进一步证明，去掉常数角度位移也不能仅凭 \(W_k=O((1+t_k)\log(e+t_k))\) 关闭 \(\alpha=1/2\)：此时 \(h_k/\phi(\theta_k)\asymp\sqrt{\log k}\)，需要更小的接触余项或额外抵消；因此当前候选只保留 \(1/2<\alpha<1\)。

<a id="c304"></a>
## C304-v1 · 纯 Gram GPPA 近端的候选精确 3/7-Hölder 两点指数

- **Status**：`candidate`。共线 t^7 见证排除全部指数 q>3/7；全局 3/7 上界尚未证明。
- **Exact Statement**：C270 的完整纯 Gram 近端 Tλ=(v+λP)⁻¹v 在每个有界集上满足 ||Tλ(Z)−Tλ(Z')||^(7/3) ≤ C||Z−Z'||，且 3/7 为最佳共同指数。
- **Evidence / Objection**：research/discovery_a_gram_37.md、research/gram_cross.md 与 [第二轮独立攻击](research/candidates/gram_37_round2.md) 给出共线 sharpness、横向尺度攻击和精确 Gram 范数恒等式；尚缺统一 rank-stratum / angle decomposition，不能以半代数权重代替上界证明。外部 Gram Bregman 文献的精确正则性仍待逐段核对。

<a id="c305"></a>
## C305-v1 · 单调 radial-twist 的反绕行门

- **Status**：`candidate`。这是 C287 非 Dini 绕行机制在固定 radial-twist 子类上的结构障碍，不是一般单调 PPA 定理。
- **Exact Statement**：若 J((1+t)p)=(1+qt)R_{θ(t)}p 的所有图点属于同一单调关系，则 cos θ(t)≥(1+qt)/(1+t)，故 |θ(t)|=O(√t)；在 t_k=q^k t_0 上角和有限，轨道收敛。
- **Scope / Objection**：同半径图点的单调性计算完整，但不控制一般多值图、曲零流形或任意 PPA 的切向位移。见 research/candidates/monotone_antiwinding_gate.md。


<a id="c306"></a>
## C306-v1 · FNE 管状固定流形与法向收缩候选

- **Status**：`refuted` 作为主要贡献候选；保留为 scope lemma 与失败路线 F102。三席独立审查一致指出核心收敛结论是标准 Fejér 恒等式的直接推论，曲率版本还在对象层面排除正维紧无边界固定流形。
- **Exact Statement under review**：令 (Ssubsetmathbb R^n) 为紧 (C^2) 无边界子流形，(J:U_\rho	o U_\rho) 在管域内 firmly nonexpansive，(Jp=p)（(p\in S)），且 (d(Jx,S)\le qd(x,S)), (0<q<1)。候选希望证明全部轨道有限长并收敛到 (S)，并以管几何产生新的切向位移控制。
- **Decisive evidence**：FNE 对固定点直接给
  [
  \|Jx-p\|^2+\|x-Jx\|^2\le d(x,S)^2,
  ]
  所以每步 (le t_k)、(t_{k+1}\le qt_k)，总长 (le t_0/(1-q))，不需要 (C^2) 或 reach。独立短弦论证进一步给出曲固定流形的第二基本形式必须为零，故正维紧无边界对象不可存在。
- **Scope / salvage**：对任意闭固定集，FNE+几何距离收缩仍是可调用的有限长 scope lemma；对闭凸 (S)，还可用投影变分得到 (|P_S(Jx)-P_Sx|\le(\sqrt q+q)d(x,S))。见 [FNE 反证审查](research/fne_falsification.md)、[短弦交叉审查](research/audit/FNE_TUBULAR_INDEPENDENT_REVIEW_2026-11-15.md) 与 [F102](FAILED_ROUTES.md#f102)。重启须从自然算子条件推导 (q)，或改到 almost-firm/非 Hilbert 曲率误差环境。

## C307-v1 · 准解析 Denjoy–Carleman 权重下有界变步精确 PPA 的 sharp 分界

- **Status**：`candidate` / major-potential conditional。这是本轮最值得继续验证的主线，不是已闭定理。
- **Exact Statement**：固定强对数凸总权重 \(M\) 与 \(0<\lambda_-\le\lambda_k\le\lambda_+<\infty\)。若 \(\sum M_{j-1}/M_j=\infty\)，每个 \(E^{\{M\}}\) 目标的有界全局精确变步 PPA 轨道有限长并收敛；若该和有限，则对每个预给 schedule（先要求两步周期，再攻任意 bounded-away 序列）及任意同维可实现紧连通 \(K\)，构造一个依赖 schedule 的 \(f_{(\lambda_k)}\in E^{(M)}\)，使完整 global-min resolvents 对所有 \(\lambda_k\) 全域覆盖，并有 \(\omega=K\)。反向构造保留 \(\nabla^2f\succeq-\mu I\)（\(\mu<1/\lambda_+\)）、强制性及 C297/C298 的预算。
- **Evidence / Objection**：正向下降与相对误差常数分别为 \(1/(2\lambda_+)\) 与 \(1/\lambda_-\)，可直接接 C302 的准解析 KL/ABS 链；反向只需把 C297 的梯度数据替换为 \(v_k=(x_k-x_{k+1})/\lambda_k\)，但 schedule-specific Whitney/Beurling 全阶兼容与统一 Hessian margin 尚未证明。不能声称一个 \(f\) 同时实现所有 schedules，也不能放开 \(\lambda_-=0\)。详见 [候选正文](research/candidates/quasianalytic_variable_step_schedule.md) 与 [本轮候选索引](research/audit/IDEA_FRONTIER_2026-11-15.md)。

## C308-v1 · 周期 SPD 变度量 PPA 的 Floquet 临界中心流形判据

- **Status**：`candidate` / major-potential conditional；作为 C307 的第二主线。
- **Exact Statement**：对 \(F\in C^r\) 强单调、周期 SPD 度量 \(M_k\) 的精确变度量 PPA，令 \(P=D\Phi(0)\) 为 \(p\)-步 monodromy。若 \(P\) 有简单 multiplier \(1\)、其余谱严格在单位圆内，则离散中心流形约化的首个非零高阶 jet 系数 \(c_\ell\) 决定临界两侧收敛、排斥或单侧逃逸；若 \(\Phi\) 在中心方向恒等，才得到精确周期/准周期不收敛。
- **Evidence / Objection**：已有精确 \(p=6\) 根式族 \(A=I+3J,\lambda=1/10,\delta=\pi/3,D=\operatorname{diag}(1,(3\sqrt3-2)/23)\)，线性谱为 \(\{1,q^6\}\)，\(q=(50-20\sqrt3)/39\)。对紧支平滑扰动 \(F_\varepsilon=Ax+\varepsilon\chi(\|x\|)\|x\|^2x\)，中心三阶系数为 \(156(-4643+243\sqrt3)/288923\ne0\)，符号翻转给出相反临界命运。C284/UI33 已有线性旋转发散，因此新颖性只能来自 PPA-specific 高阶分类、鲁棒性和全周期推广；通用中心流形黑箱本身不够。不要写“所有中心系数为零则周期”。详见 [本轮候选索引](research/audit/IDEA_FRONTIER_2026-11-15.md)。

<a id="c309"></a>
## C309-v1 · 一般函数迭代的 PPA 有限长度与精确步长预算

- **Status**：`derived-checked`；证明范围是明确给定的允许转移关系，不自动扩大到完整 \(J_{\lambda F}\)。
- **Exact Statement / Objects / Domain**：\(X=\mathbb R^n\)，\(S\subset X\) 非空闭，\(U\subset X\) 开，\(U_R=\{x\in U:d(x,S)\le R\}\)。允许关系 \(\mathcal J(x)\ne\varnothing\)。存在非减 \(B,\Phi:[0,R]\to[0,R]\)，\(B(0)=\Phi(0)=0\)，\(B\) 在零连续；每个 \(x^+\in\mathcal J(x)\) 满足 \(d(x^+,S)\le\Phi(d(x,S))\) 与 \(\|x^+-x\|\le B(d(x,S))\)；每个 \(t\le R\) 的函数迭代趋零且 \(\Theta_\Phi(t)=\sum_{j\ge0}B(\Phi^{\circ j}(t))<\infty\)，并且 \(\Theta_\Phi(t)\to0\)。
- **Conclusion**：若 \(\Theta_\Phi(d_0)<\operatorname{dist}(x^0,X\setminus U)\)，则每条允许轨道无限存在、留在 \(U_R\)、满足 \(d_k\le\Phi^{\circ k}(d_0)\)，并有 \(\sum_k\|x^{k+1}-x^k\|\le\Theta_\Phi(d_0)<\infty\)，从而收敛到 \(S\cap U\)。尾界为 \(\Theta_\Phi(\Phi^{\circ k}(d_0))\)。
- **Sharp scalar boundary**：若 \(\Phi(t)\le t-ct^{1+q}\)、\(B(t)\le Ct^\alpha\)，则 \(\alpha>q\) 足以保证可和；等式递推 \(\Phi(t)=t-ct^{1+q}\) 在 \(\alpha\le q\) 时给出发散的标量步长预算。故 \(\Phi^{\circ k}(t)\to0\) 单独不够。
- **Dependencies / Evidence**：[完整陈述与证明](research/canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#c309-theorem)、[锐边界](research/canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#c309-sharpness)、C02-v3/C09 的一步 RLEB 估计及 C10 对数发散族。
- **Counterevidence / Scope**：C309 需要 B-加权迭代级数；不把 LMZ 的 asymptotically shrinking 或 C09 的固定 \(\kappa\) 当作必要条件。尚未给出满足临界 \(\Phi(t)=t-ct^{1+q}\) 的自然完整 PPA 算子族，原生模型仍 open。

<a id="c310"></a>
## C310-v1 · 传统次单调性与度量次正则性不推出目标三的 (B)

- **Status**：`derived-checked`；它只记录旧条件不自动推出 (B) 的辅助障碍，不是对寻找满足 (A)+(B) 且脱离旧结构的严格扩张例的否定。
- **Exact Statement / Objects / Domain**：\(X=\mathbb R\)、\(0<\alpha<1\)、\(F(y)=\operatorname{sgn}(y)|y|^\alpha\)、\(S=\{0\}\)、固定 \(\lambda>0\)、完整精确 PPA \(x=y+\lambda F(y)\)。该 \(F\) 是凸函数 \(|y|^{1+\alpha}/(1+\alpha)\) 的梯度，故最大单调；在 \(|y|\le1\) 上 \(d(y,S)=|y|\le r_F(y)=|y|^\alpha\)，所以线性 MSR 成立。
- **Conclusion / Counterexample**：对 \(y>0\)，\(d(x,S)=y+\lambda y^\alpha\)、\(\|x-y\|=\lambda y^\alpha\)。因此 \(d(y,S)/d(x,S)\to0\)，(A) 在足够小窗口内对任意 \(\kappa\in(0,1)\) 成立；但 \(\|x-y\|/d(y,S)=\lambda y^{\alpha-1}\to\infty\)，不存在有限 \(B\) 使 (B) 成立。
- **Meaning**：这不是对严格扩张目标的反例；它只说明传统次单调性和线性 MSR 不自动生产输出相对步长界 (B)。真正的严格扩张正面构造登记为 C312。
- **Dependencies / Evidence**：[反例逐项验证与修正版桥](research/canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#c310-nogo)。

<a id="c311"></a>
## C311-v1 · KL 下降机制在次梯度 PPA 中替代传统 MSR 的有限长度证明

- **Status**：`derived-checked`，范围限于 LMZ v1 的 exact subgradient PPA 条件版；不把该结果升级为一般 RL/GPPA 定理。
- **Exact Statement / Objects / Domain**：按 LMZ v1 的有限值函数约定，或在轨道有限值且 limiting-subgradient/Fermat 桥已另证的 proper-l.s.c. 扩展，\(f:\mathbb R^n\to(-\infty,+\infty]\) 有下界；每步 \(x^{k+1}\in\arg\min_y\{f(y)+(2\lambda)^{-1}\|y-x^k\|^2\}\) 存在；相关子水平集有界；聚点 \(\bar x\) 满足序列上半连续条件；\(f\) 在 \(\bar x\) 满足 LMZ Definition 2.2 的 KL 性质；并且 \(w^{k+1}=(x^k-x^{k+1})/\lambda\in\partial f(x^{k+1})\)。
- **Conclusion**：近端下降给 \(f_{k+1}+(2\lambda)^{-1}e_k^2\le f_k\)，KL 与相对误差给 \(\Lambda_{k,k+1}\ge e_k^2/(2e_{k-1})\)，直接 AM--GM 得 \(e_k\le(e_{k-1}+\Lambda_{k,k+1})/\sqrt2\)。按 LMZ 混合门取 \(\mu_1=\mu_2=1/2\) 时，代入 \(t=2\Lambda\) 得另一递推 \(e_k\le e_{k-1}/2+\Lambda\)；两者不混写。因此 \(\sum e_k<\infty\)，\(x^k\to\bar x\)，整个证明不使用传统 metric subregularity。
- **Dependencies / Evidence**：[逐步重构](research/canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#c311-kl)、LMZ v1 Theorem 5.1 pp.12–13、H0–H3/H11、KL 定义。
- **Counterevidence / Scope**：KL 是新的正则结构；KL-only 不能推出有限长度（单位圆 \(e_k\sim1/k\) 反例见 [目标二修订报告](research/topics/next_stage_2026/target2_kl_finite_length.md)）。结论不自动给距离到预指定 \(S\) 的速率，不自动覆盖一般多值 \(F\) 或 GPPA。正式刊本公式级差异尚未取得全文核对。


<a id="c312"></a>
## C312-v1 · 完整单值 PPA 中满足 (A)+(B) 但脱离传统次单调性的严格扩张

- **Status**：`derived-checked`；这是 full-graph/full-resolvent 的严格扩张例，尚未声称脱离完整 metric subregularity。
- **Exact Statement / Objects / Domain**：\(X=\mathbb R\)、\(\lambda=1\)，\(G(y)=\frac32(y+\sin y)\)，\(F(y)=G(y)-y=\frac12y+\frac32\sin y\)，\(S=\{0\}\)。\(G'(y)=\frac32(1+\cos y)\ge0\)，且 \(G\) 是全局同胚，所以 \(J_F=G^{-1}\) 为完整全局单值 resolvent。零集只有 \(0\)。
- **(A)+(B)**：对 \(x=G(y)\)，\(|G(y)|/|y|\ge \frac32(1-\pi^{-1})=:m>1\)，故 \(d(J_Fx,S)\le m^{-1}d(x,S)\)。同时 \(\|x-J_Fx\|=|F(y)|\le2|y|=2d(J_Fx,S)\)。
- **Failure of traditional submonotonicity**：取 \(y_n=(2n+1)\pi\)、\(u_n=y_n-\varepsilon\)、\(v_n=y_n+\varepsilon\)，则 \(\Delta y=2\varepsilon\)、\(\Delta F=\varepsilon-3\sin\varepsilon\)、\(\Delta G=3(\varepsilon-\sin\varepsilon)\)。因此 \(\Delta y\Delta F\sim-4\varepsilon^2\)，而 \((\Delta G)^2\sim\varepsilon^6/4\)，任何固定 Luke–Tam violation 常数都必须趋于无穷。
- **Meaning / Scope**：C312 直接证明 (A)+(B) 可以脱离传统次单调性，并且量词是完整图/完整 resolvent。它仍满足线性 MSR；full-graph 的 (A) 本身推出线性 MSR，因此同时否定完整 MSR 不可能。允许子关系上另有 \(F(y)=\{y,y^2\}\) 的严格扩张例，但不能混写成完整 resolvent 结论。
- **Evidence**：[完整构造与渐近计算](research/canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#c312-fullgraph)、[目标三报告](research/topics/next_stage_2026/target3_coupled_structure.md#t3-obstruction)。


<a id="c313"></a>
## C313-v1 · 非次梯度线性 RL–KL 转接基准类

- **Status**：`derived-checked`，但不弱于 metric subregularity；这是一个已闭合的迁移基准，不是目标二的最终弱化定理。
- **Exact Statement / Objects / Domain**：在 \(H=\mathbb R^n\) 取 \(A=S+K\)，其中 \(S=S^\top\succeq0\)、\(K^\top=-K\)、且 \(A\) 可逆，\(F(x)=Ax\)。任意 \(\lambda>0\) 下完整图满足全局 \(\mathrm{RL}(\lambda,1,1)\)，且 \(J_{\lambda F}=(I+\lambda A)^{-1}\) 全域单值。
- **KL bridge**：取 \(E(x)=\frac12\|x\|^2\)、\(e_k=\|x^{k+1}-x^k\|\)。对 \(y=x^{k+1}\)，有 \(E(x^k)-E(y)=\lambda\langle y,Sy\rangle+\frac12e_k^2\ge\frac12e_k^2\)，并且 \(y\in\partial E(y)\)、\(\|y\|\le\|A^{-1}\|e_k/\lambda\)。因此 H11、H2、H3、有界次水平集与 KL 在 0 成立，LMZ 给出有限长度和 \(x^k\to0\)。
- **Meaning / Scope**：若 \(K\ne0\)，\(F\) 不是标量函数的次梯度图；例如二维纯旋转 \(A=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\) 是最大单调但非强单调。可是 \(A\) 可逆已给出全局线性 MSR，因此该例只证明 RL–KL 桥可在自然非次梯度类中闭合，不能声称已弱于旧 MSR 理论。
- **Evidence**：[三席独立审查与收口](research/audit/RL_KL_THREE_AGENT_REVIEW_2026-11-18.md)、[目标二修订报告](research/topics/next_stage_2026/target2_kl_finite_length.md)。


<a id="c314"></a>
## C314-v1 · RL 不自动产生 Lyapunov 下降桥，且 A+B 已直接给有限长度

- **Status**：`derived-checked`；精确否证的是 `full-graph RL alone => 正耗散 Lyapunov/H11`，不是对所有可能附加结构的否定。
- **Exact Statement / Objects / Domain**：在 \(H=\mathbb R^2\)、\(\lambda=1\) 取 90 度旋转 \(Q\)，\(F(u)=Q^\top u-u\)。则 \(J_F=Q\) 全域单值，完整图满足全局 \(\mathrm{RL}(1,1,\sqrt5)\)，但非零轨道 \(x^{k+1}=Qx^k\) 是四周期。
- **Lyapunov obstruction**：任意满足 \(E(Jx)+a\phi(\|Jx-x\|)\le E(x)\)、\(a>0\)、\(\phi(t)>0\)（\(t>0\)）的单值状态函数都会在四周期上产生矛盾。因此 RL alone 不推出 H11/Lyapunov 桥。
- **A+B boundary**：若同一轨道另满足 \(d_{k+1}\le\kappa d_k\)、\(0\le\kappa<1\) 与 \(\|x^{k+1}-x^k\|\le B d_{k+1}\)，则直接有 \(\sum_k\|x^{k+1}-x^k\|\le B\kappa d_0/(1-\kappa)\)。因此 KL 在 A+B 已成立时不是必要机制；\(B\) 单独不能求和。
- **Meaning / Scope**：本轮没有削弱一般 RL 的 MSR/GMSR，也没有改进 B。已完成的是 exact subgradient KL 充分条件和 RL-alone 桥的精确阻塞；弱于旧 RL+GMSR 且强于纯 RL 的新性质仍 open。
- **Evidence**：[RL–Lyapunov 阻塞审查](research/audit/RL_LYAPUNOV_OBSTRUCTION_2026-11-18.md)、[三席 RL–KL 审查](research/audit/RL_KL_THREE_AGENT_REVIEW_2026-11-18.md)。

<a id="c315"></a>
## C315-v1 · 线性次正则加条件性角度估计严格弱化 RLEB 整窗兼容

- **Status**：`derived-checked`，普通固定步长 PPA。
- **Exact Statement / Scope**：在同一 \(F:\mathbb R^n\rightrightarrows\mathbb R^n\)、闭 \(S\subset\operatorname{zer}F\)、\(\lambda,U_R,\mathcal J\)、最近零锚 RL 与 Dini 下，令 \(H=(\operatorname{Id}+\omega)/2\)、\(a(y)=\inf\{t\in[0,R]:H(t)\ge \lambda r_F(y)\}\)。全体允许输出满足 \(\lambda r_F(y)\ge m d(y,S)\)，且对每个 \(d(y,S)>q a(y)\) 的允许图点，有某最近输入零锚 \(p\) 使 \(2\langle y-p,x-y\rangle\ge-(1-\delta)\|x-y\|^2\)。其中 \(m,\delta>0,\ 0<q<1\)，\(r_F\) 对原图全纤维取下确界。
- **Conclusion / Dependencies**：以 \(\eta=\max\{q,(1+\delta m^2)^{-1/2}\}<1\) 得 (A)；共同 Dini 预算给一步长度支付、留域与有限长度。C09 的 (GM3)–(GM4) 推出整个新条件且保留原因子和初始预算；C277 提供未筛分的弱 Minty 耗散恒等式。[距离 KL 势](research/canonical/rleb_residual_filtered_angle.md#rfa-kl) 同样能逐步支付长度，仍依赖 Dini。
- **Evidence**：[证明与完整量词](research/canonical/rleb_residual_filtered_angle.md#rfa-theorem)、[完整非线性严格例及固定模比较](research/canonical/rleb_residual_filtered_angle.md#rfa-strict)、[删除条件的反例](research/canonical/rleb_residual_filtered_angle.md#rfa-boundary)。严格例 \(F(a,b)=(\sqrt{b_+},3b)\) 对任何有效旧 RL 模及任何缩窗均无法通过旧兼容，且违反输出相对 (B)。
- **Counterevidence / Boundaries**：任意模的裸 GMSR 与整窗兼容必须区分。C310 排除一般 (B) 从旧条件推出，C10 排除直接删除 Dini。[与既有理论的逐式比较](research/canonical/rleb_residual_filtered_angle.md#rfa-comparison) 表明，Luke–Tam 的定量条件在同一窗口内蕴含该耗散，严格例则违反任意有限的 Luke–Tam 次单调性常数。分支证明和严格例都已落在 C277 的联合证书内。C315 保留为该框架内的充分条件及旧整窗假设的比较，不据此升级主稿。

<a id="c317"></a>
## C317-v1 · 望远镜位移势与原窄 bump 候选

- **Status**：`candidate`。一步势的正向蕴含成立，原严格例对正式最近零锚版本失败，严格性由 C317-v2 恢复。
- **Exact Statement**：在完整普通 PPA 同窗，保留最近零锚、真残差和可相容的残差包络，并要求每步 \(\|x-y\|\le W(d(x,S))-W(d(y,S))\)。旧 RLEB 以 \(W=\Theta_\omega\) 推出它。对轨道求和得到有限长。
- **Counterevidence**：原窄 bump 只迫使全对模非 Dini。它的最近零锚模为 \(O(t^\alpha)\)，与原真残差模 \(Cs^p\)、\(\alpha p>1\) 兼容。
- **Evidence**：[候选与量词更正](research/candidates/rleb_telescoping_strict_candidate.md) · [F107](FAILED_ROUTES.md#f107)。

<a id="c317-v2"></a>
## C317-v2 · 最近零锚非 Dini 下的实际有限长度

- **Status**：`derived-checked`。系 C309/C277 的实际收缩与一步支付机制的完整实现。
- **Exact Statement / Objects / Domain**：对任意连续严格递增、零处取零的高度模 \(h\)，及固定 \(c,\eta\in(0,1)\)，存在平面全域完整双射近端以横轴为零集。在指定管内满足旧 P1、P2、P3、P4 的标量兼容，满足一步势 \(W_1=t+h(t)/(1-\eta)\)，全部窗内轨道有限长。若 \(h\) 非 Dini，则所有合法最近零锚 RL 模均非 Dini。
- **Evidence / Boundary**：[完整构造](research/canonical/ppa_two_step_and_directional_residual.md#td-common-contract)。三图共同契约另给只点收敛与点发散的严格对照。传递依赖实际距离采样，不能从原结构免费获得。

<a id="c318"></a>
## C318-v1 · 普通 PPA 的 A/B 必要性与锐预算

- **Status**：`derived-checked`，有限维普通 PPA，未核公开先行性。
- **Exact Statement / Objects / Domain / Quantifiers**：固定非空闭 \(S\subseteq\operatorname{zer}F\)，\(\lambda>0\)，输入工作窗 \(U_R\)，有限非减、零处连续且取零的一般模 \(\omega\)，\(0<\kappa<1\)。对同一允许近端图的每个输入 \(x\) 与每个输出 \(y\)，分别检验 \(d(y,S)\le\kappa d(x,S)\) 和 \(\|x-y\|\le H(d(x,S))\)，其中 \(H=(\mathrm{id}+\omega)/2\)。
- **Conclusion**：A 给出一步位移下界和锐选中图值线性误差界。对整输入管 \(d(x,S)\le R\) 的完整近端，A 给出 \(d(y,S)\le\lambda\kappa r_F(y)/(1-\kappa)\) 于 \(d(y,S)\le\kappa R\)，常数及其保证半径皆锐。B 给出双侧输出距离带和零吸收。合用 A+B 时，精确标量可行域为 \(0\le u\le\kappa t,\ t-u\le s\le H(t)\)。全半径覆盖要求 \(H(t)\ge(1-\kappa)t\)。在此条件下，\(\Theta_H(t)=\sum_{j\ge0}H(\kappa^jt)\) 是全部关系上的精确长度上界，Dini 恰是其有限的条件。输出相对位移的统一界等价于 \(\sup H(t)/t<1\)，锐常数见正文。
- **Definitions / Dependencies / Evidence**：[正式 RLEB P1–P4](发表成果整理/RLEB/sections/theorem_spine.tex)、[C318 量词与证明](research/canonical/ppa_ab_necessary_bounds.md#ab-scope)。两条独立推导并经同窗复核。正向几何采样联系 [C09](research/canonical/general_modulus_dynamics.md#gm-dini-length)，反例联系 [C10](research/canonical/general_modulus_dynamics.md#gm-log-object) 和 [C287](research/canonical/rleb_dini_geometry.md#rdg-winding)。
- **Counterevidence / Objections / Scope**：未纳入短图值的选择子关系不能反推完整真残差；原模的最近零锚 RL 不从 A+B 自动恢复；非 Dini 有完整近端的无界漂移及紧圆有界不收敛例，也容许收敛的个别关系。Dini 的必要性针对固定模下的统一保证。局部延拓另用覆盖和严格留域。

<a id="c319"></a>
## C319-v1 · 普通 PPA 的两步净位移势

- **Status**：`derived-checked`。比较范围是同一普通 PPA 图和允许输出，外部先行性未核。
- **Exact Statement / Objects / Domain**：在 C318 的 A+B、覆盖和闭目标下，存在零处连续、非负非减且取零的有限势 \(W\)，对所有可拼接允许步 \(x\to y\to z\)（两个输入在窗内）有 \(\|z-x\|\le W(d(x))-W(d(z))\)。若 \(\max\{W(d_0),H(d_0)+W(\kappa d_0)\}<d(x^0,X\setminus U)\)，则每条允许轨道无限延拓、留域并收敛到 \(S\cap U\)。各奇偶子序列有限长，原点误差 \(\|x^k-x^\infty\|\le W(d(x^k))\)。
- **Evidence / Dependencies**：[望远镜证明、原算子实现](research/canonical/ppa_two_step_and_directional_residual.md#td-cancellation)。旧 RLEB 以 \(W=\Theta_H\) 给出同一初值预算；变差有限的反向切向增量直接给 W。
- **Counterevidence / Scope**：完整交替图的平方步长和发散；完整同向图在同一 A+B 甚至同一最近零锚、真残差与旧标量兼容下发散。固定 Dini 后，两步势不严格强于 A+B。两步复合使用经典 Cauchy 机制，原图上的配对控制才是额外信息。

<a id="c320"></a>
## C320-v1 · 方向保真的图值包络与严格中间条件

- **Status**：`derived-checked`。严格比较对象是正式 RLEB 标量整窗兼容。已作定向公开先行审查，Kruger 与 Valkonen 为直接相邻先例；优先性未裁定。
- **Exact Statement / Objects / Domain**：在同一 C318 欧氏对象及 P1、最近零锚 P2、真残差 P3 下，令 \(Y=\mathcal J(U_R)\)，\(V_t\) 为输入距离至多 \(t\) 的全部选中图值。要求有嵌套闭中心对称凸集 \(V_t\subseteq K_t\subseteq\bar B(0,H(t)/\lambda)\)，且 \(Y\cap F^{-1}(K_t)\subseteq\{d\le\kappa t\}\)，逆像对原纤维取。最小检查集合为 \(V_t\cup(-V_t)\cup\{0\}\) 的闭凸包。
- **Conclusion / Evidence**：旧结构包推出此条件，此条件推出原 A+B；两侧严格性可在固定同一 Dini 模、覆盖、步长、因子和窗内实现。与 C319 合取后得到弱于旧完整 RLEB、强于 A+B 且保证点收敛的条件，覆盖某些无 Dini 模的完整图。[证明、双侧分离与线性观察锐边](research/canonical/ppa_two_step_and_directional_residual.md#td-directional)
- **Scope / Objections**：紧的图值方向保留可成功，改用任意等价范数未必成功。逆向包络跨不同输入，不是逐图点重述 A。已用 C277 可认证若干具体子类，与 Luke–Tam 原整套前提不可比，双向见证见正文。


<a id="c321"></a>
## C321-v1 · C320 的支撑函数判据及其与固定线性观察的严格分离

- **Status**：`derived-checked`。普通有限维 PPA 的同窗完整图比较；外部优先性未裁定。
- **Exact Statement / Objects / Domain**：固定 C320 的全部共同对象及 P2。记 \(C_t\) 为实际尺度 \(t\) 的最小对称闭凸包，\(\sigma_t(u)=\sup_{w\in C_t}\langle u,w\rangle\)。C320 的逆向排除等价于对每个 \(t\)、每个 \(d(y)>\kappa t\) 的 \(y\in Y\) 与每个 \(v\in F(y)\)，存在单位 \(u\) 使 \(|\langle u,v\rangle|>\sigma_t(u)\)。它也等价于 \(d(y)\le\kappa\inf_{v\in F(y)}\inf\{t:v\in C_t\}\)。
- **Strict extension**：固定线性 \(L\) 的完整观察残差误差界及可达图值外包若满足同尺度标量兼容，则 C320 可用交球的同一投影柱体验证。存在完整局部近端满足 C320，却排除任何这样的固定 \(L\)，即使观察包络仅要求上界真观察残差。反例在原图添有一条窗外输入支，逐项验证局部完整性与真实残差均保留。
- **Evidence / Scope**：[支撑与广义残差证明](research/audit/C320_MANUSCRIPT_AND_PRIOR_ART_2026-11-18.md#m-support) · [全纤维固定观察分离](research/audit/C320_MANUSCRIPT_AND_PRIOR_ART_2026-11-18.md#m-beyond-projection) · [先行研究](research/audit/C320_MANUSCRIPT_AND_PRIOR_ART_2026-11-18.md#m-prior-art)。不排除改变投影残差的纤维截断或任意非线性残差尺度。Kruger 的一般图值尺度与 Valkonen 的部分次正则不能据此宣称被整体分离。

<a id="c322"></a>
## C322-v1 · Cucker–Smale 原场的全隐式 PPA 与严格方向分离

- **Status**：`derived-checked`。解析判据及原图证据；外部优先性未核。
- **Exact Statement / Objects / Domain**：任取有限粒子数 \(N\ge2\)、空间维数 \(d\ge1\)、固定 \(\lambda>0\)，正连续非增通信核 \(\phi\)，标准原场 \(F(q,p)=(-p,L(q)p)\) 作用于平均速度为零的状态。完整 \(J_{\lambda F}\) 全域有根。所有初值的每条完整轨道均有限长收敛当且仅当 \(\int_0^\infty\phi=\infty\)。另有定量的条件初值预算。
- **Strict separation / Scope**：同一三粒子临界核与固定步长，在任意缩小的指定零点邻域，C320 成立，任何覆盖实际图值的原欧氏球及旧 RLEB 标量兼容均失败，Luke–Tam 对应参数门与固定锚斜弱 Minty 也失败。另给多根和短程核同初值择根导致相反结局的完整图验证。
- **Dependencies / Evidence**：[覆盖、耗散与核的充要性](research/canonical/ppa_native_alignment_and_transverse_test.md#native-alignment) · [同图严格分离](research/canonical/ppa_native_alignment_and_transverse_test.md#native-strict)。连续对齐与经典耗散思想已有先例；这里核定后退 Euler 与所有根量词。

<a id="c323"></a>
## C323-v1 · 光滑零流形的横向收缩检验与三层锐比较

- **Status**：`derived-checked`。有限维 \(C^1\) 单值算子和 \(C^1\) 零流形的局部全部根。
- **Exact Statement / Objects / Domain**：在零点 \(s_0\) 记非零法空间为 \(N\)，\(D=DF(s_0)\)、\(A=D|_N\)、\(B=P_NA\)、\(G=I+\lambda B\)。统一局部 A 等价于 \(m=\sigma_{\min}(G)>1\)，此时缩窗后自动获得局部覆盖、线性物理位移界、真残差界、锚定模及 C320。对未截断的完整预解式需另核远根。
- **Sharpness**：记 \(a=\sigma_{\min}(A)\)、\(b=\|AG^{-1}\|\)、\(c=\|(2(I+\lambda D)^{-1}-I)|_N\|\)，则缩窗允许的 A/C320、最紧实际欧氏残差球及旧 RLEB 三种证书的比例上界锐下确界分别为 \(1/m,b/a,(1+c)/(2\lambda a)\)。后两者等于 1 也不能有严格收缩因子。
- **Evidence / Scope**：[原算子导数证明与端点](research/canonical/ppa_native_alignment_and_transverse_test.md#native-transverse)。光滑层的结果刻画标准横向收缩及两次标量化损失；没有给一般非线性 RLEB 与 A+B 之间的单一结构性质。

<a id="c324"></a>
## C324-v1 · 移位原图间隙的单调切片与度量正则切片

- **Status**：`derived-checked`。有限维，图空间局部化，外部先行性未认证。
- **Exact Statement / Objects / Domain / Quantifiers**：给 \(F:\mathbb R^n\rightrightarrows\mathbb R^n\)、非空完整图块 \(\Gamma_D\)，定义 \(\mathcal G_a(z,u)=\sup_{(y,v)\in\Gamma_D}\{\langle z-y,v-u\rangle-a\|z-y\|^2/2\}\)。对任意 \(a\ge0\)，该函数在整块原图上为零当且仅当同块所有图对满足 \(a/2\)-弱单调。给定实际弱单调系数 \(\beta\) 及 \(2\beta<a<2/\lambda\)，对每个 \((z,u)\in D\times V\)，上界为 \(d(u,F(z))^2/[2(a-2\beta)]\)。若逆像 \(S_u=F^{-1}(u)\) 非空，统一二次增长推出同域一致误差界。反向若在 \(D\times V\) 有该误差界，且对每个输入 \(z\) 与 \(u\) 有一个 \(y\in D,v\in F(y)\) 满足 \(z=y+\lambda(v-u)\)，则得到二次增长。
- **Dependencies / Evidence / Scope**：[确切常数、零值和变右端](research/canonical/graph_gap_monotonicity_regularity.md#gap-two-slices)。间隙是移位图的 Fitzpatrick 差。对 \(u=0\) 是次正则，变化邻域版本是度量正则不等式。[相同切片的吸引/扩张反例](research/canonical/graph_gap_monotonicity_regularity.md#gap-obstruction) 排除从切片数据推出原 PPA 收敛。

<a id="c325"></a>
## C325-v1 · 支撑曲率与 KL–真残差幂指数的锐转换

- **Status**：`derived-checked`。两份独立推导复核阈值与反例。外部先行性待核。
- **Exact Statement / Objects / Domain / Quantifiers**：有限维 proper lsc \(f\)，完整 limiting 次微分 \(F=\partial f\)，参考点 \(\bar x\in S=F^{-1}(0)\)。同一局部球内对所有 \(y,z\) 和 \(\|v\|\le\epsilon,\ v\in F(y)\) 要求 \(f(z)\ge f(y)+\langle v,z-y\rangle-\gamma\|v\|^\alpha\|z-y\|^2\)，\(\gamma\ge0,\alpha>0,\epsilon>0\)。它给所有小值图对的次单调亏损，并识别局部零集为共同最低水平。给定 \(q>0\)，KL 指数 \(q/(q+1)\) 推出缩窗完整真残差 \(d(y,S)^q\le K r_F(y)\)。反向的最优类级 KL 幂为 \(\max\{q/(q+1),1/(\alpha+2/q)\}\)，当此数小于 1 时达到。否则没有全类凹 KL 保证。保住理想指数的阈值为 \(\alpha\ge\max(0,1-1/q)\)。
- **Dependencies / Evidence**：[正反证明、同水平识别、对数周期锐例](research/topics/common_structure/energy.md#support-sharp)。全窗能量过滤由支撑自身导出。 \(\alpha=0\) 的常数亏损版本另需共同最小水平和驻点识别。
- **Counterevidence / Scope**：光滑势下，该支撑强迫所有被检验的 \(v\) 等于梯度。一般非势图与完整原步覆盖均需另外处理。既有凸或弱凸 KL \(1/2\) 与误差界关系是文献基准。

<a id="c326"></a>
## C326-v1 · 移动零锚的单位图弦给局部线性次正则判据

- **Status**：`derived-checked`。有限维闭原图与完整非空零集，未核外部先行性。
- **Exact Statement / Objects / Domain / Quantifiers**：固定 \(s_0\in S=F^{-1}(0)\)、\(\lambda>0\)，从所有趋近 \((s_0,0)\) 的缩放图点 \((y,w)\)（\(w\in\lambda F(y)\)）及 \(p\in P_S(y)\)，取非零 \((y-p,w)\) 的所有单位极限方向。局部真残差线性次正则当且仅当该集合没有水平单位方向。最优渐近误差界常数是 \(\lambda\sup\|u\|/\|v\|\)，空方向集取零，水平单位方向取无穷。
- **Dependencies / Evidence / Scope**：[定义、紧性证明及反例](research/topics/common_structure/geometry.md#bridge-moving)。固定点切锥核等于 \(T_S\) 仍可能漏检。仿射情形的正动能条件只在同一个原图芽等价于线性 A 与线性输入 B。完整近端远支须独立排除。

<a id="c327"></a>
## C327-v1 · 曲零集凸复合的支撑证书与 RLEB/C320 的严格分离

- **Status**：`derived-checked`。同一完整原算子、固定步长、任意足够小的共同窗口，外部先行性待核。
- **Exact Statement / Objects / Domain / Quantifiers**：以 \(g(a,b,c)=(b-a^2/2,c)\)、\(\phi(u,v)=h(u)+|v|\) 定义 \(F=\partial(\phi\circ g)\)，其中 \(h\) 在 \([-1,0]\)、\([0,1]\) 分别为 \(u^2/8,u^2/2\)，外部作切线延拓。步长 \(1/2\)，目标是完整抛物线零集。每个输入有唯一完整代数近端根。全部足够近的轨道有限长收敛，且有线性反射模与局部真残差误差界。
- **Conclusion / Counterevidence**：每个局部缩窗及每个 \(\kappa<1\)，C320 中尺度 \(t=3b/2\) 的包络含正近端图值的相反数，碰到距离 \(4b\) 的另一个实际输出的全纤维。因此 C320 与正式旧标量兼容均失败。正向由近端目标比较以及带残差亏损的共同支撑证明。
- **Dependencies / Evidence**：[原算子、完整根及距离证明](research/topics/common_structure/energy.md#support-composite) · [不对称实例](research/topics/common_structure/energy.md#support-curved-c320)。严格例不建立新类对整个 C320 的反向包含。

<a id="c328"></a>
## C328-v1 · 非势全对残差曲率与原 PPA 的临界分界

- **Status**：`candidate`。显式证明和反例已有，待第二份逐式审查及外部先行性对比。
- **Exact Statement / Objects / Domain / Quantifiers**：有限维闭目标 \(S=\operatorname{zer}F\)，同一小空间和小图值窗内的所有图对满足 \(\langle v-w,y-z\rangle\ge-C(\|v\|^\alpha+\|w\|^\alpha)\|y-z\|^2\)，真残差满足 \(d^q\le K_{\rm EB}r_F\)，每个近输入完整有根且所有根预先局部化。若 \(\alpha+2/q>2\)，候选结论为每条近端轨道留域并点收敛，\(q<2\) 时有限长度。临界 \(\alpha+2/q=2\)、\(q>1\) 有显式非势全域 Lipschitz 图、全域唯一原近端和任意小恒距轨道。当 \(q\ge2\)，关联的单调原图有点收敛而总长发散的轨道。
- **Scope / Objections / Related Files**：[超临界估计、旋转平台及穿越长度](research/topics/common_structure/critical_graph.md#critical-graph)。临界反例的亏损常数可抵消下降；严格小常数的点收敛问题仍开放。超临界证明只使用对每个近零锚的估计，反例满足全对条件。

<a id="c329"></a>
## C329-v1 · 全图二次移位 Fitzpatrick 母面与 PPA 的定量跨支桥

- **Status**：`derived-checked`。本轮独立重构；一般观察核的外部先行性与最一般方向传递仍待核。
- **Exact Statement / Objects / Domain / Quantifiers**：固定 \(F:\mathbb R^n\rightrightarrows\mathbb R^n\)、工作窗 \(D\)、完整图块 \(\Gamma_D\)，定义
  \[
  \mathfrak M_F^\tau(z,u)=\sup_{(y,v)\in\Gamma_D}
  \{\langle z-y,v-u\rangle-\tfrac{\tau}{2}\|z-y\|^2\}.
  \]
  图截面 \(\mathfrak M_F^{2\beta}|_{\Gamma_D}=0\) 当且仅当完整图块 \(\beta\)-弱单调。对 \(2\beta<a<2/\lambda\)，若完整真残差在输出窗满足 \(d(y,S)\le K r_F(y)\)，且每个输入 \(z\) 有根 \(z=y+\lambda v\) 落在同一图窗，则零锚截面满足
  \[
  \mathfrak M_F^a(z,0)\ge \frac{\lambda(1-a\lambda/2)}{(\lambda+K)^2}d(z,S)^2.
  \]
  反向二次增长给 \(d(z,S)\le[2\gamma(a-2\beta)]^{-1/2}r_F(z)\)。在 FullCov 和锚输运 \(\|y-p\|\le Ld(y,S)\) 下，若 \(\lambda>2\beta L^2K^2\)，每个完整根同时满足
  \[
  d(y,S)\le(\underline c_L+\lambda^2/K^2)^{-1/2}d(x,S),\qquad
  \|x-y\|\le\sqrt{\lambda/(\lambda-2\beta L^2K^2)}d(x,S),
  \quad
  \underline c_L:=\begin{cases}1-2\lambda\beta,&\lambda\beta\le1/2,\\
  (1-2\lambda\beta)L^2,&\lambda\beta>1/2.\end{cases}
  \] 无额外锚输运时保留窄窗 \(\lambda\beta<1/2\)。
- **New Information**：这是从同一双变量变分面经同一近端弦推导出的输入版 \(A+B\)，因而给距离趋零、点列收敛和有限长度的分层结论；它还给出观察复合 \(F(y)=B(y)T(Cy)\) 的完整零集/残差传递常数及 \(CB(y)\) 近端弦定向功。秩亏观察、活跃纤维退化和无正功分别是可检测的新障碍。
- **Dependencies / Evidence / Counterevidence / Scope**：[母面完整推导与比较表](research/topics/common_structure/mother_fitzpatrick_bridge.md) · [q=2 振幅截面](research/topics/common_structure/q2_gap_amplitude.md)；已有 C324 的两个切片、C310 的输出相对步界障碍、C322 的位置输运反例作边界对照。一般 \(B(y)\) 的上下界不蕴含原空间单调性或有限长度，必须另加对齐/正功/全向位移门。非凸非孤立目标的最近输入锚留域是显式前提，不能从闭性自动推出。

<a id="c330"></a>
## C330-v1 · 临界 \(q=2,\alpha=1\) 在正 reach 零流形上的点收敛子类

- **Status**：`derived-checked`。内部推导已复核；一般闭非孤立零集和物理有限长度仍开放。
- **Exact Statement / Objects / Domain / Quantifiers**：工作管内的目标集 \(S\subset F^{-1}(0)\) 是闭的 C^{1,1} 嵌入子流形且 reach \(\rho>0\)，所以每个用于锚定的 \(p\in S\) 都给出图对 \((p,0)\)。完整 PPA 轨道 \(x_k=y_k+\lambda v_k\)、\(v_k\in F(y_k)\) 全部留在足够小的共同管内，并有统一图值帽 \(\|v_k\|\le\bar r\)。所有局部图对满足
  \[
  \langle v-w,y-z\rangle\ge-C(\|v\|+\|w\|)\|y-z\|^2,
  \]
  完整真残差满足 \(d(y,S)^2\le K_{\rm EB}r_F(y)\)，并且严格平方下降 \(d(x_k,S)^2-d(y_k,S)^2\ge c(\lambda\|v_k\|)^2\) 作为独立假设；若另有 \(\|y-P_S(x)\|\le Ld(y,S)\)，则同一曲率估计在 \(\lambda>2CL^2K_{\rm EB}\) 的门下推出它。则每条完整轨道点收敛到 \(S\) 中一点。
- **Proof Asset**：正 reach 给切向图值界 \(\|b_k\|\le c\|v_k\|\sqrt{d(y_k,S)}\)，投影位移满足 \(\|P_S(x_k)-P_S(x_{k+1})\|\le c'(\lambda\|v_k\|)\sqrt{d(y_k,S)}\)。以 \(d(y_k,S)^2\) 分 dyadic 块，平方下降控制每块步数，Cauchy–Schwarz 使投影位移可和；\(d(x_k,S)\to0\) 后 \(x_k\) 与投影同极限。
- **Scope / Objection**：证明使用切空间、正 reach 和投影二阶误差；对任意闭非孤立 \(S\) 尚缺统一切向估计。它只证明点收敛，不证明物理步长总和有限。现有 C328 旋转平台在无小常数时可恒距，但不满足严格平方门，不能反驳本子类。

<a id="c331"></a>
## C331-v1 · 同一 Fitzpatrick 面的 \(q=2\) 振幅截面

- **Status**：`derived-checked`。内部常数已逐式核对；外部先行性未裁定。
- **Exact Statement / Domain**：在 C329 的完整图块、\(2\beta<a<2/\lambda\) 和小图值帽下，令 \(\widetilde g_a=\sqrt{\mathfrak M_F^a(\cdot,0)}\)。若 \(\widetilde g_a\ge\gamma d^2\)，则 \(d^2\le[\gamma\sqrt{2(a-2\beta)}]^{-1}r_F\)。反向若 \(d(y,S)^2\le K_{\rm EB}r_F(y)\) 且每个输入有完整根，则
  \[
  \widetilde g_a(z)\ge
  \frac{\sqrt{\lambda(1-a\lambda/2)}}{2(K_{\rm EB}+\lambda^2\bar r)}\,d(z,S)^2.
  \]
- **Scope / Objection**：这是同一母面的 \(q=2\) 正则性截面；它本身不提供 value-weighted 临界曲率的收缩，仍需锚输运、reach 或 \(CB(y)\) 方向门。

<a id="c332"></a>
## C332-v1 · \(\beta=0\) 单调边界的任意闭零集点收敛

- **Status**：`derived-checked`。有限维完整闭图；这是标准 firm Fejér 子类，不宣称新颖。
- **Exact Statement / Scope**：若 \(F\) 单调、\(S=\operatorname{zer}F\) 非空闭，且每一步完整 PPA 根存在，则对任意 \(p\in S\)
  \[
  \|x_{k+1}-p\|^2+\|x_k-x_{k+1}\|^2\le\|x_k-p\|^2.
  \]
  每条完整轨道点收敛到 \(S\) 中一点，步长平方可和；\(q=2\) 真残差误差界只作距离/残差接口。
- **Relation to C329/C330**：这是 value-weighted 曲率 \(C=0\) 的边界。\(C>0\) 时需要 C329 的弱单调锚输运，或 C330 的 reach 切向估计；一般闭非孤立零集的临界点收敛仍开放。

<a id="c333"></a>
## C333-v1 · 固定输出位移惩罚无法给一般 RL 的同弦二次强制性

- **Status**：`derived-checked`。独立反例推导和同窗原关系核对，外部先行性未审。
- **Exact Statement / Scope**：固定 C242 原算子 \(F(a,b)=(a,-\sqrt{|a|})\)、\(\lambda=1\)、其零点原点及包含该点附近图点的 \(\Gamma\)。对任意仅依赖位移的 \(P:X\to\mathbb R\cup\{+\infty\}\)，若 \(M_P(z,u)=\sup_\Gamma\{\langle z-y,v-u\rangle-P(z-y)\}\) 满足 \(M_P(0,0)=0\)，则实际小 PPA 弦上不存在统一 \(c>0\) 使 \(\|v\|^2-P(v)\ge c\|v\|^2\)。若 \(P\) 径向，整个小非零尺度的同弦见证为负。
- **Evidence / Counterevidence**：[固定惩罚障碍及原 RL 核对](research/topics/common_structure/nonlinear_rl_bridge.md#rl-shift-obstruction)。C242 同时满足原全对一般模与最近锚 RLEB。只排除该见证，不排除间隙的其他竞争点、其他定向惩罚或其他母对象。

<a id="c334"></a>
## C334-v1 · 原非线性反射模的图宽度与真残差转接

- **Status**：`derived-checked`。全对同模合同，最近锚版本只核精确专化；外部先行性未审。
- **Exact Statement / Scope**：有限维同一原图块 \(\Gamma\)，固定 \(\lambda>0\)、非减零连续的原模 \(\omega\)。对同一个探测点 \((z,\eta)\) 同时放宽所有比较的输入差和反射差，以 (1) 的 \(I_\omega\) 记录可行宽度。图上零宽度可行当且仅当全对原 RL。真残差的图块近极小覆盖给 \(\inf I_\omega((z,\eta);\Gamma)\le\lambda r_\eta(z)\)。每个 \(z=y+\lambda(v-\eta)\)、\((y,v)\in\Gamma\) 和每个可行 \(h\) 给 \(\|z-y\|\le H(h)\)，其中 \(H=(\mathrm{id}+\omega)/2\)。合用完整误差界与一根覆盖，得到到同一逆像的增长，反向由图宽度增长转真误差界；量词、评价窗和端点见正文。
- **Evidence / Counterevidence**：[原非线性图宽度](research/topics/common_structure/nonlinear_rl_bridge.md#rl-tube)。最近零锚只给单锚可行，完整多值例排除向全对版的自动升级。该桥通常改变正则模，见 C335。

<a id="c335"></a>
## C335-v1 · 固定原 Hölder–RLEB 窗中标量图宽度的锐幂损失

- **Status**：`derived-checked`。完整单值原算子与唯一全域原根，未核公开先行性。
- **Exact Statement / Scope**：每个 \(0<\gamma<1\) 皆可取同一完整三角原 \(F(a,b,c)=(\operatorname{sgn}(a)|a|^\gamma,mb,-|b|^\gamma)\)、\(\lambda=1\)、\(\omega(t)=6(1+m)^{-\gamma}t^\gamma\)、局部覆盖与真残差模 \(\psi(s)=s^{1/\gamma}\) 使原 RLEB 的适用条件成立。真残差的最佳正则幂为 \(1/\gamma\)，C334 标量图宽度的最佳局部正则幂只有 \(\gamma\)。
- **Evidence / Counterevidence**：[同图同模的尖锐证明](research/topics/common_structure/nonlinear_rl_bridge.md#rl-tube-sharp)。不排除保留同一个向量扰动等更强的定向结构，排除本标量宽度在原类上保留同一真残差模。

<a id="c336"></a>
## C336-v1 · 原 Hölder 模的共同向量检验与真残差精确延拓

- **Status**：`derived-checked`。采用已核 C03，同模原图延拓，未核外部先行性。
- **Exact Statement / Scope**：给定所有图对满足全尺度原 Hölder–RL 的图数据 \(\Gamma_0\)，固定同一 \(\lambda,L,\gamma\)（\(0<\gamma\le1,\ L>0\)）。允许加入单点当且仅当它仍与全部数据保持同模。所有含 \(\Gamma_0\) 的全域输入覆盖同模延拓之原图的并集，精确等于这些可加入点的集合。固定输出 \(z\) 和右端 \(\eta\)，其可行图值到 \(\eta\) 的最小距离，恰为所有完整延拓的真残差下确界。给定目标零锚或逆纤维子集，可用该距离充要检验所有完整延拓的统一目标误差界。
- **Evidence / Boundaries**：[精确转接及三点锐例](research/topics/common_structure/nonlinear_rl_bridge.md#rl-directional-completions)。一般模须另有同模完整延拓才能给完整版本。全对附加结构不能从最近零锚推出。

<a id="c337"></a>
## C337-v1 · 最近零锚原 RL 的小图值可加入性

- **Status**：`derived-checked`。有限维闭图完整原根。
- **Exact Statement / Scope**：固定任意非空闭 \(S\)、连续非减 \(\omega\) 和 \(\lambda>0\)。对每个 \(y\notin S\) 若 \(\omega(d(y,S))>d(y,S)\)，则每个充分小的非零 \(v\) 均可实现为某闭图完整算子在 \(y\) 的图值，同时精确保留完整零集 \(S\)、全部输出的原最近零锚 RL 和任意给定有限兼容观测。对这些闭图的真残差在该 \(y\) 处的共同下确界为零。
- **Evidence / Boundaries**：[构造与单值对照](research/topics/common_structure/nonlinear_rl_bridge.md#rl-anchor-independence)。排除由锚定模、零集、覆盖和有限数据单独推出预指定真误差界。没有假设原 RLEB 的另外独立前件。

<a id="c338"></a>
## C338-v1 · 任意有限同模 Hölder 数据的完整扩张障碍

- **Status**：`derived-checked`。有限维、\(0<\gamma<1\)，使用 C03。
- **Exact Statement / Scope**：任意有限全对同模数据及零锚 \((0,0)\)，都兼容一张全域唯一完整原近端图，在某小球上反射等于 \(\tau\|x\|^\gamma w\)，\(\tau\in(0,L)\)，\(w\) 为单位向量。零集近原点只含原点。其原 PPA 在每个缩窗违反统一 A，且在输出任意缩窗内无 \(q>1\) 的真误差界 \(d(y,S)\lesssim r_F(y)^q\)。
- **Evidence / Boundaries**：[严格条件负定、完整扩张与反向尺度门](research/topics/common_structure/nonlinear_rl_bridge.md#rl-finite-obstruction)。依靠完整发布一张延拓同时穿透任意小尺度；正面相对数据条件须另证。

<a id="c339"></a>
## C339-v1 · 多值 Hausdorff 反射的真残差桥与长支障碍

- **Status**：`derived-checked`。同模完整多值反射纤维非空紧。
- **Exact Statement / Scope**：使用反射点到完整反射纤维的距离定义共同宽度。图上零宽度可行等价于同模 Hausdorff 反射连续，真残差给宽度上界，原近端见证只能提供最短一支。保留同一向量扰动且所有完整输入覆盖时，最小向量范数是真残差。给具体闭图在同一非线性 \(\omega\)、线性真残差界下使长支步长比宽度所给原步量级任意大。
- **Evidence / Boundaries**：[完整多值公式与长支反例](research/topics/common_structure/nonlinear_rl_bridge.md#rl-multivalued-observation)。该例不满足旧 Hölder 兼容。仍须独立控制所有长支。

<a id="c340"></a>
## C340-v1 · Luke–Tam 印刷定理的同球留域反例

- **Status**：`derived-checked`；主代理和独立 Astra 研究席逐项核对原刊定义、Assumption 2 及精确线性计算；公开勘误状态和先行性未核。
- **Exact Statement / Objects / Domain / Quantifiers**：固定完整 \(F(a,b)=(-b/2,b)\)、\(X=D=\mathbb R^2\)、\(\lambda=1\)、\(S=\mathbb R\times\{0\}\)。其完整原近端为 \(J_F(x_1,x_2)=(x_1+x_2/4,x_2/2)\)，全图 maximal LT violation \(\tau=1/16\)，真残差线性次正则常数 \(K=2/\sqrt5\)，满足原参数门 \(\tau(1+K)^2<1/2\) 及全部 Assumption 2 前提。然而对每个 \(\delta>0\)，存在 \(x\in B_\delta(0)\) 的唯一完整根位于 \(\overline B_\delta(0)\) 外。
- **Evidence / Dependencies**：[自足验证、原文定位及有理数见证](research/topics/common_structure/lt_ball_localization_obstruction.md#lt-ball-counterexample)。同输入比较独立证明极大性，不依赖待核的覆盖推论。
- **Scope / Counterevidence / Objections**：反驳正式版 Theorem 2 的同球根覆盖和同球极限子结论；该算子仍从所有初值全局收敛到 \((a_0+b_0/2,0)\)。不否定 LT 原图结构或不同初值域/工作域的修正版局部收敛。

<a id="c341"></a>
## C341-v1 · 补偿锚距条件 M003-v2 的共同原 PPA 定理

- **Status**：`derived-checked`；第 004 轮经过独立重构、反例攻击与主代理复核。[验收记录](research/audit/COMMON_STRUCTURE_M_ACCEPTANCE_2026-11-18.md)。第 003 轮 M003-v1 的退化初值域量词错误不保留为已证声明。
- **Objects / Domain / Definitions**：有限维欧氏 \(X\)，原关系 \(F:X\rightrightarrows X\)，固定 \(\lambda,\ell>0\)，指定非空闭 \(S\subseteq\operatorname{zer}F\)，完整真残差 \(r_F(y)=\inf_{v\in F(y)}\|v\|\)。对原弦定义 \(L_\ell(x,y;S)=\sup_{p\in S}[\|y-p\|-\|x-p\|+\|x-y\|^2/(\ell+\|x-p\|+\|y-p\|)]\)，它在无界 \(S\) 上仍有限。
- **Assumptions / Quantifiers**：对给定 \(z\)，预先给出 \(D\ni z\)、有限非负径向函数 \(h\)，满足 \(h(0)=0,\lim_{t\downarrow0}h(t)=0\)，以及 \(K(x)\subset D\cap J_{\lambda F}(x)\)。每个 \(x\in D\) 的 \(K(x)\) 非空，所有 \(y\in K(x)\) 满足 \(L_\ell(x,y;S)\le h(d(x))-h(d(y))\)。在 \(Y=K(D)\) 上，每个有界序列均满足 \(r_F(y_j)\to0\Rightarrow d(y_j,S)\to0\)。\(D\) 可不闭、可无界；不要求 \(h\) 在正点连续。
- **Exact Statement / Conclusion**：从每个认证 \(z\) 出发，每条坚持选 \(K\) 的原轨道都可以无限续接，并在原空间点收敛于 \(S\)。对任意 \(p\in S\)，写 \(C_p=\|z-p\|+h(d(z))\)，有 \(\sum_k\|x^{k+1}-x^k\|^2\le C_p(\ell+2C_p)\)。若 \(S=p_0+V\) 为正维仿射空间，还满足 \(L_\ell(x,y;S)\ge\|P_V(y-x)\|\) 及切向总长度 \(\sum_k\|P_V(x^{k+1}-x^k)\|\le h(d(z))\)。对含非解点的 \(U_0\) 逐点认证，得到任务要求的非平凡存在性；不宣称完整 \(J\) 的未选根收敛。
- **Two imports / Scope**：投稿 P1–P4 的全部原最近输入锚、一般非线性 \(\omega\)、完整真残差、允许子图和原严格初值预算均保留。静态域用原 \(\Theta\) 留域，\(h=2\Theta\) 只支付不等式，未扩大初值预算。另对每个有限维极大单调 \(F\)、完整非空零集 \(S=\operatorname{zer}F\)、每个固定 \(\lambda>0\) 和全部初值，取 \(h=0,D=X,K=J\) 完整导入；\(F\equiv0\) 只提供退化驻点，不作为非平凡实例。C242 与 \(F(a,n)=(0,n^3)\) 分别给非平凡见证。
- **Dependencies / Evidence**：[独立定义、共有引理及仿射预算](research/topics/common_structure/compensated_anchor_convergence.md#ca-definition) · [原 RLEB 同模导入](research/topics/common_structure/compensated_anchor_convergence.md#ca-rleb) · [极大单调导入](research/topics/common_structure/compensated_anchor_convergence.md#ca-monotone)。外部承重定理仅为经典 Minty 满射，适用对象和出处列在使用处；聚点证明自足。
- **Counterevidence / Objections / Novelty**：C342 区分实际收敛与此证书可认证；[静态正则性攻击](research/topics/common_structure/compensated_anchor_convergence.md#ca-attacks) 说明点态非零残差不够。标准 Fejér/聚点方法不是本轮首创。LT 同球原句由 C340 限定，其他正则组合、无限维、变步长、非精确更新及公开先行性未纳入。

<a id="c342"></a>
## C342-v1 · 同一旋转—漂移原算子族的收敛门与证书门

- **Status**：`derived-checked`；完整根、两个充要门、端点、固定分组及 C277/C329 全部受比合同经过独立重构和反例核对；见 [接收记录](research/audit/COMMON_STRUCTURE_M_ACCEPTANCE_2026-11-18.md)。
- **Objects / Domain / Fixed parameters**：\(X=\mathbb R\times\mathbb R^2\)，\(\lambda=1\)，\(S=\mathbb R\times\{0\}\)，固定 \(c,\alpha,\beta>0\)，\(Q\) 为角度 \(\theta=\pi/\sqrt2\) 的旋转。完整单值原图为 \(F(b,w)=(-c\|w\|^\beta,[(1+\|w\|^\alpha)Q^{-1}-I]w)\)。\(S\) 恰为完整零集；全部输入有且仅有一个完整原根。
- **Exact Statement / Quantifiers**：对每个非解初值 \(x^0\notin S\)，唯一原轨道点收敛于 \(S\) 当且仅当 \(\beta>\alpha\)。同一初值存在 C341 的 M003-v2 静态证书当且仅当 \(\beta>\alpha\) 且 \(\alpha<2\)。正向证书在任意预定条带 \(D=\{d\le R\}\)、\(R>0\) 上同时覆盖全部初值，任意固定 \(\ell>0\) 均可，显式补偿为正文 (13)。反向排除任意允许的 \(D,h,K,\ell\)，不只排除这一幂函数试探。
- **Mechanism / Evidence**：原半径满足 \(r_k=r_{k+1}(1+r_{k+1}^\alpha)\)，故 \(r_k\sim(\alpha k)^{-1/\alpha}\)；切向累计为 \(c\sum_j r_j^\beta\)。真实残差满足 \(r_F^2=c^2r^{2\beta}+r^2[(1+r^\alpha)^2+1-2(1+r^\alpha)\cos\theta]\ge(2-2\cos\theta)r^2\)。切向预算要求 \(\beta>\alpha\)，平方耗散排除 \(\alpha\ge2\)；临界等号均有发散证明。[完整证明](research/topics/common_structure/compensated_anchor_convergence.md#ca-sharp)
- **Strict comparisons / Scope**：在 \(1\le\alpha<2,\beta>\alpha\) 中，每个固定正整数 \(m\) 的全部及非重叠 \(m\)-步位移总长都发散，距离比趋一；C277 的有限长度和全锚 Fejér 两个后端、C319 固定分组、原 RLEB/C320 固定收缩及 C329 的窄窗与宽 Gate-AT 都有单独反证。[同图同窗比较](research/topics/common_structure/compensated_anchor_convergence.md#ca-separation)
- **Dependencies / Counterevidence / Novelty**：C341 给任意证书必须平方步长可和，独立直接取锚也给必要支出；不依赖数值实验。\(\alpha\ge2,\beta>\alpha\) 时原轨道实际收敛，不能把证书遗漏区称为发散。结论只限本族、固定 \(\lambda=1,c>0,\theta,S\)；不宣称所有经典理论均不能处理，也不裁定公开首创。

<a id="c343"></a>
## C343-v1 · 增维真残差锚距的备选证书

- **Status**：`candidate`。M001-v1 有完整试证，但自身的独立 G1–G7 接收尚未完成；不作为 C341 的承重前件。
- **Objects / Domain / Quantifiers**：有限维原 \(F:X\rightrightarrows X\)、固定 \(\lambda>0\)、非空闭 \(S\subseteq\operatorname{zer}F\)、完整真残差。对每个给定 \(z\)，要求存在静态域 \(K\ni z\)、有限非负 \(h:K\to[0,\infty)\) 和有限非减 \(\alpha\)，\(\alpha(0)=0,\alpha(t)>0\) 对 \(t>0\)。不要求 \(h\) 连续或径向。每个 \(x\in K\) 有原根 \(y\in K\) 同时满足 \(\alpha(d(y))\le r_F(y)\) 和 \(D(x,y)\le h(x)-h(y)\)，其中 \(D(x,y)=\sup_{p\in S}[\sqrt{\|y-p\|^2+\lambda^2r_F(y)^2}-\|x-p\|]\)。
- **Exact Statement submitted / Conclusion**：该静态证书使每条遵守筛选的原轨道可无限续接并点收敛于 \(S\)，且 \(\lambda^2\sum r_F(x^{k+1})^2\le2(\|z-p\|+h(z))^2\) 对每个 \(p\in S\) 成立。多值时不将残差平方和换成所选位移平方和。
- **Additional submitted assets**：正维仿射目标上 \(D=\sqrt{\|P_Sy-P_Sx\|^2+(\sqrt{d(y)^2+\lambda^2r_F(y)^2}-d(x))_+^2}\)。对 \(F_g(a,w)=(-g(\|w\|),\|w\|^2Qw)\)、\(Q\) 为四分之一转、有限非减且零连续的 \(g\ge0,g(0)=0\)，任意固定 \(\lambda,R>0\) 的非解轨道点收敛 iff \(\int_0^R g(s)s^{-5}\,ds<\infty\)，物理总长度仍无穷。另有同一分段原图在 \(\lambda>1\) 范围的 \(\lambda>4/3\) 门。
- **Evidence / Dependencies / Objections**：[完整身份、推导、两条导入、反测试与待核门](research/topics/common_structure/lifted_residual_distance.md)。核心聚点步骤用两锚距离差消去同一个 \(h\)。需独立复算仿射上确界、积分的反向必要性、分段图全根量词及各比较；作者对 C341 的审查不等于 C343 自身已被接收。公开先行性未判定。

<a id="c344"></a>
## C344-v1 · 有限零锚分点与原图功的备选证书

- **Status**：`candidate`。M002-v1 的独立 G1–G7 尚未完成，不作为本次最低共同覆盖已完成的依据。
- **Objects / Domain / Definitions**：有限维原 \(F\)、固定 \(\lambda>0\)、非空闭 \(S\subseteq\operatorname{zer}F\)。对给定 \(z\)，预定有界但可不闭的 \(D\ni z\)、真实图块 \(\Gamma\subset\{(y,v):v\in F(y),\ y,y+\lambda v\in D\}\) 及非空有限零锚 \(P\subset S\)。平方测距向量 \((\|s-p\|^2)_{p\in P}\) 必须在 \(S\cap\overline D\) 上单射。
- **Assumptions / Quantifiers**：输出集 \(Y=\operatorname{pr}_1\Gamma\) 上的完整真残差满足 \(r_F(y_j)\to0\Rightarrow d(y_j)\to0\)。给有限非负径向 \(h\)，仅要求零处连续且为零，以及 \(c>0\)。每个 \(x\in D\) 有 \((y,v)\in\Gamma\)、\(x=y+\lambda v\) 满足 \(2\lambda(\max_{p\in P}\langle p,v\rangle-\langle y,v\rangle)\le(1-c)\lambda^2\|v\|^2+h(d(x))-h(d(y))\)。
- **Exact Statement submitted / Conclusion**：每条满足上述原图功条件的选择可无限续接并点收敛于 \(S\cap\overline D\)，物理平方步长可和。对每个非空正距离壳层，输出访问次数不超过 \(\min_{p\in P}(\|z-p\|^2+h(d(z)))/(c\lambda^2m_Y(\varepsilon)^2)\)，其中 \(m_Y(\varepsilon)=\inf\{r_F(y):y\in Y,d(y)\ge\varepsilon\}\)。这是访问次数，不是最后访问时间。
- **Evidence / Scope / Objections**：[完整试证、原 RLEB 预算导入、极大单调行及严格比较](research/topics/common_structure/finite_anchor_convergence.md)。同一闭半柱上的 \(F(a,w)=(a\|w\|^2,\|w\|Qw)\) 为少锚见证；其对整个指定窗口的静态弦检验不等于一条可组合轨道。换工作域后原全锚反证不自动延续。待独立核验有限分点条件、所有真实根、真正则及固定窗上的补偿不可能性；公开先行性未裁定。

<a id="c345"></a>
## C345-v1 · 完整真残差对同纤维图值与最近输入零锚差的约束

- **Status**：`derived-checked`。主代理独立重构全部恒等、最优权重、两值三角式、\(t=0\) 与 \(\omega(t)=0\) 边界；此状态不包括共同结构完成或公开新颖性。
- **Objects / Domain / Definitions**：有限维欧氏原 \(F\)、固定 \(\lambda>0\)、非空闭 \(S\subseteq F^{-1}(0)\)。每条受检真实图值 \(v\in F(y)\) 对输入 \(x=y+\lambda v\) 有见证 \(p\in P_S(x)\)，使 \(\|y-\lambda v-p\|\le\omega(t)\)，\(t=d(x,S)\in[0,R]\)。原模非减、零连续且零值为零；不同图值的锚可以不同。\(r_F(y)\) 始终对完整 \(F(y)\) 取下确界。
- **Exact Statement / Quantifiers**：任取 \(0\le b\le r_F(y)\)。置 \(w=\omega(t),H=(t+w)/2\)，\(t>0\) 时令 \(s=\lambda(w-t)/(w+t)\)、\(E(t,b)=\sqrt{tw[1-(\lambda b/H)^2]}\)。则 \(\lambda b\le H\) 且 \(\|y+sv-p\|\le E(t,b)\)。\(w=0\) 时此式取 \(s=-\lambda,E=0\)；\(t=0\) 时原步为零并约定 \(s=E=0\)。同一 \(y\) 的任意两个受检图值及各自任意见证满足 \(\|s_1v_1-s_2v_2-(p_1-p_2)\|\le E(t_1,b)+E(t_2,b)\)。若已在真实残差帽内有 \(d(y,S)\le\psi(r_F(y))\)，可取 \(b=\inf\{u:d(y,S)\le\psi(u)\}\)，不要求残差达到或 \(\psi\) 正点连续。
- **Dependencies / Evidence**：[自足命题与证明](research/topics/common_structure/fiber_reflection_rigidity.md#fiber-rigidity)。加权平方恒等对每个 \(a\in[0,1]\) 给 \(\|y+\lambda(2a-1)v-p\|^2+4a(1-a)\lambda^2\|v\|^2\le at^2+(1-a)w^2\)；最小步长上界在 \(a=w/(t+w)\) 取得，再对完整残差使用单向不等式 \(r_F(y)\le\|v\|\)。
- **Scope / Counterevidence / Objections / Novelty**：剪切点只用于几何比较，不声称它是原PPA根；不对 \(F\) 取凸包。该关系独立于轨道，但当前收敛推导仍只使用丢掉位置项后的旧半和界。跨值关系未承担相容或下降，故不满足本轮共同结构验收第二、三项；见 [F114](FAILED_ROUTES.md#f114)。C277/C285 已有相关单步几何，本文不把加权平方称为新原理。

<a id="c346"></a>
## C346-v1 · 原图回返缺口与完整残差的转接及循环条件归约

- **Status**：`derived-checked`。两研究席分别重构循环与固定输出估计，主代理核对全锚量词、非达到下确界、正共次单调系数及连续模的原窗构造。共同结构和公开新颖性均未完成。
- **Objects / Domain / Definitions**：有限维欧氏原 \(F\)、固定 \(\lambda>0\)、非空闭 \(S\subseteq F^{-1}(0)\)，允许原边 \(K\subseteq\{(a,b):a-b\in\lambda F(b)\}\)。令 \(I_K(y)\) 为可一步到达 \(y\) 的输入集，\(Q_K(y)\) 为从 \(y\) 出发经有限条允许边可达的点集，含零步 \(y\)。定义 \(c_K(y)=\operatorname{dist}(I_K(y),Q_K(y))\)，\(r_F\) 始终对完整纤维取下确界。
- **Exact Statement / Assumptions / Quantifiers**：若每条允许边对每个 \(p\in S\) 满足 \(\|a-p\|^2-\|b-p\|^2\ge\beta\|a-b\|^2\)、\(\beta>0\)，则每个具有允许输入的输出满足 \(\sqrt{d(y)^2+\beta\lambda^2r_F(y)^2}-d(y)\le c_K(y)\)。若该输出完整纤维的近最小范数图值均可沿一列允许原边逼近，则另有 \(c_K(y)\le\lambda r_F(y)\)。因此在线性层，\(d\le K_0r_F\) 推出 \([\sqrt{1+\beta\lambda^2/K_0^2}-1]d\le c_K\)，反向 \(d\le C_0c_K\) 推出 \(d\le C_0\lambda r_F\)。不要求残差或回返距离达到。
- **Second statement / Dependencies**：若允许边满足正文 (1) 的全锚连续补偿耗散（平方项系数为任意固定 \(\tau>0\)），距离落在固定 \([0,R]\)，受检末输出集上的完整残差有统一零识别，则所有仅一处输入扰动 \(e\) 的有限原循环满足 \(\inf_{p\in S}\max_i\|z_i-p\|\le\Xi(\|e\|)\)，其中 \(\Xi(0)=\Xi(0+)=0\)，与周期无关。原 RLEB 的一般模可在原窗内构造连续 Dini 上包络而导入；全锚共次单调取 \(\tau=1-2\rho/\lambda>0,h=0\)。原 C341 的单位系数不能无条件替换此 \(\tau\)。
- **Evidence / Scope / Objections**：[完整证明和评价窗](research/topics/common_structure/return_gap_and_loop_reduction.md)。固定输出转接独立于正则性和收敛；循环导入仍依赖旧 RLEB 兼容与下降。最近输入零锚一般反射界尚不能推出这里的全锚平方前件，回返性质也未恢复一般方向条件。故不满足本次两个等价及共同机制门；见 [F115](FAILED_ROUTES.md#f115)。


<a id="c347"></a>
## C347-v1 · 固定全部允许 RLEB 数据时的完整纤维最大补全

- **Status**：`derived-checked`。独立研究席提出，主代理重构保持残差、保持完整零集、全部原允许弦和方向/倾斜公式；不包含额外闭图或完整根条件。
- **Objects / Domain / Definitions**：有限维欧氏空间维数至少一，原 \(F_0\)、指定非空闭 \(S\subseteq\operatorname{zer}F_0\)、步长、工作窗、允许关系 \(\mathcal J_0\) 和全部模满足当前投稿 (P1)–(P4)。固定 \(Y=\mathcal J_0(U_R)\) 与完整 \(r_0(y)=\inf_{v\in F_0(y)}\|v\|\)。
- **Exact Statement / Quantifiers**：在每个 \(y\in Y\) 任添 \(E_y\subseteq\{v:\|v\|\ge r_0(y)\}\)，在其他输出不改图，所得 \(F_E\) 保持全空间的完整残差与完整零集，原 \(\mathcal J_0\)、所有参数、原 (P1)–(P4) 和原严格初值预算均不变。逐点最大补全是 \(\widehat F(y)=\{v:\|v\|\ge r_0(y)\}\) 对 \(y\in Y\)。对全部 \(a,w\) 与有限 \(L\ge r_0(y)\)，同时有 \(\inf_{v\in\widehat F(y),\|v\|\le L}\langle a,v\rangle=-L\|a\|\) 及 \(\operatorname{dist}(w,\widehat F(y))=(r_0(y)-\|w\|)_+\)；\(L<r_0(y)\) 时前一集合为空。
- **Dependencies / Evidence**：[自足补全证明](research/topics/common_structure/residual_preserving_fiber_completion.md#residual-preserving-completion)。新增零值只可能发生在原 \(r_0(y)=0\) 的实际输出，原 (P3) 在零处强制该点属于 \(S\)，所以完整零集没有扩大。原允许图保持，评价完整纤维的误差界仍逐点相同。
- **Scope / Counterevidence / Objections**：保持的是明确允许子关系，不能要求补全后的全部新根自动满足原反射界；额外闭图、单值、最大性或完整截断图条件也不在结论内。C337 通过添加小值降低残差；本条固定已经成立的误差界和残差却仍能填满方向。它排除从当前原数据无条件恢复完整纤维额外方向，不否定允许图方向与完整原点残差之间的共同结构。见 [F116](FAILED_ROUTES.md#f116)。


<a id="c348"></a>
## C348-v1 · 倾斜纤维的两种恢复及其非线性 RLEB 归约边界

- **Status**：`derived-checked`。独立冷审与主代理逐式核定两等价、原允许/完整图的区别、固定原因子、跳跃模、Dini 采样和有限前缀。当前共同结构的承重门未通过；此状态不代表找到目标 M 或确认原创。
- **Objects / Domain / Definitions**：有限维欧氏原 \(F\)、固定 \(\lambda>0\)、非空闭 \(S\subseteq\operatorname{zer}F\)、非空受检纤维 \(\Gamma_y\subseteq F(y)\)、完整 \(r_y=\inf_{F(y)}\|v\|\)。固定 \(0<\theta<1,m>0\)，非减 \(\chi\) 在受检步上有限，\(\chi(0)=0\)。对原弦写 \(t=d(y+\lambda v),q=d(y),h=\chi(\lambda\|v\|),b=\chi(\lambda r_y)\)。条件为全部允许值满足 \(t^2\ge q^2+(1-\theta)h^2+\theta b^2+(mq-b)_+^2\)。
- **Exact structural statement / Scope**：若 \(S=p_0+L\) 仿射、\(F(y)\subseteq L^\perp\)、\(\Gamma_y=F(y)\)、\(\chi=\mathrm{id}\)，令 \(n=y-P_Sy\)，则同一条件当且仅当 \(\theta\lambda^2[r_{-n/(\theta\lambda)}(y)^2-r_0(y)^2-\|n\|^2/(\theta\lambda)^2]\ge(mq-\lambda r_0(y))_+^2\)，两个 \(r_\eta\) 均对原完整纤维取下确界。附加真实 LMSR \(\lambda r_y\ge mq\) 和同纤维沿 \(n\) 的投影单值，条件恰等价零锚单调；线性单值整图时进一步等价通常全对单调。改为全部功非负且有范数趋最小、功趋零的原值序列，条件恰等价该 LMSR。各附加条件不预设自己要恢复的性质。
- **Original PPA implication / Dependencies**：一般闭目标、同一允许图上的条件给 \(t^2\ge(1+m^2/2)q^2+(1-\theta)(h^2-b^2)\)。另有原输入覆盖、由 \(\chi\) 定义的逆步界在 \(\rho_m=(1+m^2/2)^{-1/2}\) 的几何采样可和及严格初值预算，则每条允许原轨道可续、有限长并点收敛。非解认证域非空须按正文独立保证。原一般 RLEB 取 \(a=L(\lambda r_y),u=L(\lambda\|v\|)\)、\(L=H\) 的广义下逆、\(m=\sqrt{2(1-\kappa^2)}/\kappa,\chi=\sqrt{(1-\kappa^2)/2}\,L\) 可导入且保持给定 \(\kappa\)；负共单调加真 LMSR 另有线性 \(\chi\) 导入。
- **Evidence / Counterevidence / Objections**：[完整定义、证明与独立归约](research/topics/common_structure/tilted_fiber_equivalences.md)。原 RLEB 已有 \(q/\kappa\le a\le u\le t\)，直接给 \(t^2\ge\kappa^{-2}q^2+u^2-a^2\)，强于候选所需下降；两个倾斜右端的恢复关系没有被该推导使用。C347 限制从允许图到完整倾斜纤维的升级；C277 可编码同弦预算，C315 已有下逆。故保留真实结构等价，拒绝以此宣告共同机制完成；见 [F117](FAILED_ROUTES.md#f117)。


<a id="c349"></a>
## C349-v1 · 两项匹配的纤维阈值、两个恢复及可删除机制

- **Status**：`derived-checked`。独立冷审与主代理核排序、完整残差帽及非达到、两同参数切片、一般多值切向上界与有限前缀。共同结构的机制/新意门未通过。
- **Objects / Domain / Definitions**：原允许弦 \(x=y+\lambda v\)，指定非空闭 \(S\subseteq\operatorname{zer}F\)。记 \(t=d(x),q=d(y),s=\|x-y\|,a=\min_{p\in P_S(x)}\|2y-x-p\|,h=(t+a)/2,\rho=\lambda r_F(y)\)。给原非线性模 \(\omega,\psi\)、严格递增有限 \(\Phi\)，令 \(b=(t+\omega(t))/2,C(u)=\Phi(\psi(u/\lambda)),T=\Phi(q),H=C(\rho\wedge b)\)。条件为无序对 \(\{h,T\}\) 排序后逐项不大于 \(\{b,H\}\)，真残差始终取完整纤维。
- **Exact Statements / Quantifiers**：给定允许图，正文 (1)–(2) 的向上尺度集精确判定完整 \(\rho(y)\) 可取范围，端点不以其下确界替代。仿射目标及正交法切分解下，正文 (8)–(9) 精确给完整纤维模长下端与每个受检切向子纤维上端的关系。若全部允许弦满足匹配、原覆盖及纯模预算 \(b(t)+C(b(t))\le\Phi(t)\)，则从严格 \(\Phi\) 初值预算内的每点，每条允许原轨道可续、有限长并点收敛。原 RLEB 取 \(\Phi=\Theta\)，保全部原参数和初值预算。
- **Two exact recoveries / Scope**：同一偶数维、\(S=\{0\},\lambda>0\)、\(\omega(t)=3t,\psi(r)=\lambda r/4,\Phi(t)=8t\)。在 \(F=(m/\lambda)Q\)、\(Q\) 正交的完整原图类，A 固定 \(m=\sqrt{15}\) 放开方向，匹配 iff 全图单调，指定 EB 恒失败于非零点；B 固定 \((Q+Q^*)/2=-I/8\) 放开 \(m>0\)，匹配 iff 指定完整真 EB，即 \(m\ge4\)，通常单调恒失败。两类完整根均全域唯一，非解认证域非空。
- **Evidence / Counterevidence / Dependencies**：[完整证明与冷审归约](research/topics/common_structure/matching_certificate_reduction.md)。两个恢复都恰为 \(t\ge4q\)，即原 \(I+\lambda F\) 的最小增益至少 4，是既有 SRG 平移几何的两个截面。原 RLEB、A、B 的整类均已满足 \(h\le b\)，故可删全部反射越界区域而保三类结论。独特的多值越界交换不参与原一般行和两恢复，因此本条不是共同机制完成；见 [F118](FAILED_ROUTES.md#f118)。


<a id="c350"></a>
## C350-v1 · 当前完整残差到下一原弦反射的精确损失分解

- **Status**：`derived-checked`。主代理重构证明；这是阶段性关系，不是共同结构任务完成。
- **Exact Statement / Objects / Domain / Quantifiers**：有限维原关系 \(F\)、非空闭 \(S\subseteq F^{-1}(0)\)、\(\lambda>0\)，每个受检当前状态 \(y\) 有有限完整 \(r(y)=\inf_{F(y)}\|v\|\) 和非空原出根集 \(K(y)\subseteq J_{\lambda F}(y)\)。定义 \(E_K(y)=[d(y)+\sup_{z\in K(y)}\operatorname{dist}(2z-y,P_S(y))]/2\)。给定有限非减 \(h\)、\(h(0)=0\)，对所有当前状态要求 \(E_K(y)\le h(r(y))\)。令每条出弦的 \(t=d(y),a=h(r(y)),s=\|y-z\|\)。在 \(0<t<2a\) 置 \(\xi=y+(t/a)(z-y)\)、\(D=a^2\operatorname{dist}(\xi,P_S(y))^2/[t(2a-t)]\)，端点按正文处理；该条件逐弦恰等价于 \(s^2+D\le a^2\)。因此 \(\lambda^2r(z)^2+[s^2-\lambda^2r(z)^2]+D\le h(r(y))^2\)。若 \(h(r)\le\lambda r\)，前后完整残差的下降支付模缺口、所用值超过下一完整残差的平方差及上述锚偏差三项非负损失。
- **Definitions / Recoveries**：同一 \(h=H\circ g\)、\(H=(\mathrm{id}+\omega)/2\)。在独立标定 \(d=g(r)\) 下等价于原最近输入零锚反射界；在 \(\sup_{z\in K(y)}\operatorname{dist}(2z-y,P_S(y))=\omega(d(y))\) 下等价于完整真误差界 \(d\le g(r)\)。此处一般恢复零锚方向；升级通常两点单调另需线性完整图等明确条件。
- **Conclusion / Scope / Assumptions**：若 \(\phi=h/\lambda\) 保残差窗且 \(W(u)=\sum_jh(\phi^{\circ j}(u))<\infty\)，独立根覆盖和正文严格入口预算给每条允许原轨道有限长度、点收敛到 \(S\)。同一步还有 \(s+D/(a+s)+W(r(z))\le W(r(y))\)。原 RLEB 取 \(h=H\circ\psi\) 从当前输出的完整 EB 和下一原弦的反射直接导入，保留全部原 \(\Theta\) 认证初值、原帽与正点可跳跃模。
- **Dependencies / Evidence / Counterevidence / Related Files**：[完整证明](research/topics/common_structure/incoming_residual_reflection.md)。C345 提供加权平方，C277 为邻近联合原图框架。原严格小增益下，舍掉方向费用而只留 \(s\le h(r),d\le2h(r)\) 仍可给纯点收敛；故费用可和与等号切片并未关闭结构承重和新意门，见 [F119](FAILED_ROUTES.md#f119)。


<a id="c351"></a>
## C351-v1 · 原允许图的跨位置反射—残差相容结构

- **Task acceptance**：**失败，撤回共同结构任务完成的裁决。** 主要结果是原锚点 RL 与误差界的模存在性重写；A、B 分别固定一侧的精确幅度来恢复另一侧。作者明确排除此类结果作为所求统一结构。[F120 失败原因](FAILED_ROUTES.md#f120) · [数学内容重写稿](发表成果整理/本轮重构/C351_结构与条件_重写.md) · [历史接收及撤回](research/audit/C351_TWO_POINT_STRUCTURE_ACCEPTANCE.md)

- **Status**：`derived-checked`。两位独立读者分别重构数学链，结构新意以正文所列增量为限；公开首创未裁定。
- **Objects / Domain / Definitions**：有限维原 \(F\)、非空闭 \(S\subseteq F^{-1}(0)\)、\(\lambda>0\)，开窗 \(U\)、\(R>0\)，同一非空允许原根 \(\mathcal J(x)\subseteq J_{\lambda F}(x)\) 覆盖每个 \(x\in U_R\)。真实边集 \(\mathcal E\)、输出集 \(Y\)，\(t_e=d(x_e)\)、\(a_e=\min_{p\in P_S(x_e)}\|2z_e-x_e-p\|\)，\(q_y=d(y)\)、\(\rho_y=\lambda\inf_{F(y)}\|v\|\)。标量基点 \(0_*=(0,0)\) 只代表非负模的底限，不添加原轨道边。
- **Exact Statement / Quantifiers**：对固定 \(0<\kappa<1\)，同一结构为 \(\mathsf M_\kappa:\ q_y\le\kappa\max\{t_e,2\rho_y-a_e\}\) 对全部互相独立的 \(y\in Y,e\in\mathcal E\cup\{0_*\}\) 成立。令 \(W(t)=\sup_{t_e\le t}a_e\)、\(H(t)=(t+W(t))/2\)、\(Q(u)=\sup(\{q_y:\rho_y\le u\}\cup\{0\})\)。同一 \(U,R,\lambda,S,\mathcal J,\kappa,\bar t\) 下，存在原投稿所允许的 \(\omega,\psi\) 满足 (P2)–(P4)，当且仅当 \(\mathsf M_\kappa\)、\(H(R)\le\lambda\bar t\) 及 \(\sum_jH(\kappa^jR)<\infty\) 成立。反向规范模为 \(\omega_*=W,\psi_*(r)=Q(\lambda r)\)。正点跳跃和所有下确界不达到均保留；这不声称任意事先指定的模都有效。
- **Structural Proof / Recoveries**：边柱集 \(C=\bigcup_e\{t_e\}\times(-\infty,a_e]\) 给 \(L(u)=d_\infty((0,2u),C)=\inf_e\max(t_e,2u-a_e)=\inf\{t:H(t)\ge u\}\)。因此 \(\mathsf M_\kappa\iff q_y\le\kappa L(\rho_y)\iff Q(H(t))\le\kappa t\)。在同一全尺度、同一适当仿射 \(S\) 与连续参考 \(\omega_0\) 下，设 \(g=(\mathrm{id}+\omega_0)/2\)：A 的完整残差幅度 \(\rho_y=g(q_y/\kappa)\) 及全输出半径遍历使同一 M 恰等价于指定最近输入锚 RL；B 的实际反射半径 \(a_e=\omega_0(t_e)\) 及全源半径遍历使同一 M 恰等价于真 EB \(d(y)\le\kappa g^{-1}(\lambda r_F(y))\)。A 不预设方向，B 不预设残差下界。通常全对单调的恢复另限定 \(\omega_0=\mathrm{id},S=\{0\}\) 和完整单值线性图。
- **PPA Conclusion / Scope**：每条实际边的 \(2\rho_z-a_e\le t_e\) 将同一跨位置结构落到当前边，直接得 \(d(z)\le\kappa d(x)\)，同锚几何给 \(\|x-z\|\le H(d(x))\)。严格初值预算 \(\Theta_H(d(x^0))<d(x^0,U^c)\) 使所有允许原轨道可无限延拓、有限长、点收敛到 \(S\cap U\)。非解认证域须非空；正文给近零非解积聚的充分条件。每组给定原 RLEB 参数满足 \(W\le\omega\)，因此全部原认证初值保留，不放大原帽或原步长。
- **Dependencies / Evidence / Counterevidence / Related Files**：[定义、结构命题、完整证明及先行比较](research/topics/common_structure/two_point_scale_compatibility.md)。C315 已有给定模的下逆正向，本条不重报该数值尺度、距离收缩或 Dini 后端。新增范围是任意原模存在性的双向消去、实际原边与完整纤维的跨位置禁配，以及同一非线性尺度的两个恢复。正文给原完整图的删除检验证明：全部自身边与零基点可通过而两种待恢复性质分别失败。全尺度反向恢复不能自动截成任一有限工作窗；正点非右连续参考模不适用所述精确 A 恢复；全对单调不从一般零锚条件无条件推出。


<a id="c352"></a>
## C352-v1 · 原锚反射余量对完整残差门槛的有符号平移

- **Status**：`derived-checked` 数学关系；该路线自身的最终共同结构验收尚未完成，不随 C351 提升。
- **Objects / Exact Statement / Quantifiers**：同一原允许边 \(e=(x,y)\)，有限维闭目标 \(S\subseteq F^{-1}(0)\)，\(t=d(x),q=d(y),s=\|x-y\|,b_e=\min_{P_S(x)}\|2y-x-p\|,\rho_y=\lambda\inf_{F(y)}\|v\|\)。给定原非减零连续模 \(\omega,\psi\)，\(H=(\mathrm{id}+\omega)/2\)，\(\delta_e=(\omega(t)-b_e)/2\)，定义 \(Z_e=\min(\rho_y,H(t))+\delta_e\)。恒等 \(H(t)-Z_e=(t+b_e)/2-s+(s-\rho_y)+(\rho_y-H(t))_+\ge0\)。条件为每条边 \(Z_e\ge0,q\le\psi(Z_e/\lambda)\)。对任意跳跃模，以实际上集 \(I_q=\{u\ge0:q\le\Psi(u/\lambda)\}\) 检验时，同一输出的完整残差可行域精确为 \(\rho_y\in\bigcap_{e\to y}(I_q-\delta_e)\)，同时各 \(H(t_e)+\delta_e\in I_q\)。连续可逆情形等价于正文 (6) 的线性阈值平移和纯几何上限。
- **Scope / Conclusion / Dependencies**：原(P2)/(P3)逐边直接给该条件；原兼容与Dini下它给每条允许原轨道续接、有限长和点收敛。单独条件用 \(2\Theta\) 初值预算；原(P2)保留 \(s\le H\) 时恢复原 \(\Theta\)，不能偷换。正文的偏移球面A/B及近切分支给两种恢复；固定 \(\eta<1\) 的纤维比例版本可使所有允许值严格大于不达到的完整残差，通常全对单调仅在另述单值线性子类恢复。
- **Evidence / Counterevidence / Related Files**：[完整推导](research/topics/common_structure/reflection_residual_transfer_candidate.md)。未截断平移的几何极值不能谎称最终带帽公式唯一最优；原(P2)/(P3)内旧真EB逐边更强。小偏移A与大偏移B都落回同一旧扩张水平，但这项归约不覆盖近切B；不得用已被后续修改绕开的旧攻击否定当前全部版本。一般结构原创范围及最简最终表述仍待本路线独立终审。

<a id="c353"></a>
## C353-v1 · 全部一步剪切长度仍不能决定通常两点单调

- **Status**：`derived-checked`。
- **Objects / Domain**：\(X=\mathbb R^4\)，反对易正交复结构 \(I,J\)，\(K_\theta=\cos\theta I+\sin\theta J\)，\(F_\theta(y)=cy+dK_{\theta(\|y\|)}y\)，\(c\ge0,d>0\)，规定原场在受检球上为 \(C^1\)，目标 \(S=\{0\}\)。
- **Exact Statement / Quantifiers**：所有 \(y\) 及所有实剪切 \(\mu\) 有 \(\|y+\mu F_\theta(y)\|^2=[(1+c\mu)^2+d^2\mu^2]\|y\|^2\)，完整残差为 \(\sqrt{c^2+d^2}\|y\|\)，每个剪切全域双射。这些量及原轨道全部一步标量记录均不依赖 \(\theta\)。但在原点中心开球上的通常两点单调恰要求每个正半径 \(d r|\theta'(r)|\le2c\)。
- **Evidence / Scope / Related Files**：[对称 Jacobian 与原 RLEB 的完整证明](research/topics/common_structure/radial_shear_obstruction.md)。\(c=0,\lambda d>1\) 的常角和变角光滑图同享原 \(\omega=t,\psi=r/d\) 及全部剪切长度，却分别单调与每个原点邻域不单调。只排无跨点信息的一点剖面无条件恢复全对单调；不否定锚定 RL，不否定有独立附加条件的 C351 恢复。

<a id="c354"></a>
## C354-v1 · 真正非线性 RLEB 下近端输入映射的任意局部度

- **Status**：`derived-checked`。原纤维、两个最优幂、兼容参数和局部度分别重构。该结果是统一结构的导入障碍。
- **Exact Statement / Objects / Assumptions**：给定 \(\lambda>0,a>1,b>0,0<\gamma<1\) 和 \((1+1/a)R^{1-\gamma}<b(a^\gamma-1)\)，在 \(\mathbb R^2\times\mathbb R\) 令 \(g(ru)=ar h(u)\)，\(h:\mathbb S^1\to\mathbb S^1\) 任意连续满射。取完整连续原算子 \(F(y,z)=\lambda^{-1}(g(y)-y,-b(a\|y\|)^\gamma)\)，完整零集 \(S=\{0\}\times\mathbb R\)。全局原输入覆盖成立。全部原根在 \(d(x,S)\le R\) 同享正文的一般模 \(\omega(t)=(1+2/a)t+2bt^\gamma\)、\(\psi(s)=(\lambda s/(ba^\gamma))^{1/\gamma}\)、帽和严格收缩兼容。锚反射与完整残差 EB 的最优幂分别是 \(\gamma\) 与 \(1/\gamma\)。
- **Conclusion / Quantifiers**：对每个 \(p\in S\)，近端输入映射 \(I+\lambda F\) 在 \(p\) 的目标 \(p\) 的局部度等于 \(\deg h\)，在上述固定参数下可取任意整数。若 \(|\deg h|\ne1\)，则 \(p\) 的任何输入邻域都没有连续原根选择。每个 \(0<d(x^0,S)\le R\) 的初值仍允许无限点收敛的原轨道。
- **Dependencies / Evidence / Scope / Related Files**：[完整证明](research/topics/common_structure/rleb_degree_and_selection_obstruction.md#rleb-degree)用直接解根、完整真残差、消去切向剪切的球面同伦及悬挂同调。限制的是把非零度、规定的度或连续选择当作原 RLEB 必然前提的候选。无定向图关系和非连续选根不受此限。公开新颖性未判定。

<a id="c355"></a>
## C355-v1 · 同一完整残差与全剪切长度下的任意两步法向关系

- **Status**：`derived-checked`。
- **Objects / Quantifiers**：任意 \(m\ge2,\lambda>0,0<\alpha<1,c>0,0<\gamma<1\)，固定 \(X=(\mathbb R^m\oplus\mathbb R^m)\times\mathbb R\) 及 \(S=\{0\}\times\mathbb R\)。每个非空值闭图球面关系 \(H:\mathbb S^{m-1}\rightrightarrows\mathbb S^{m-1}\) 有全域闭图原实现 \(F_H\)，完整零集为 \(S\) 且完整原近端处处有值。
- **Exact Statement / Conclusion**：从任意 \(x=(tu,0,z)\)、\(t>0,\|u\|=1\) 出发，完整两步端点恰为 \((\alpha^2th,0,z+c(1+\alpha^\gamma)t^\gamma)\)、\(h\in H(u)\)。所有 \(H\) 在全空间共享同一个完整真残差，并在每条原弦上共享到最近输入零锚的全部实剪切长度，公式见正文 (3)–(4)。任意 \(\kappa\in(\alpha,1)\) 下，同一正窗口及同一组原 P1–P4 参数认证全部完整根，两个模的最佳幂分别为 \(\gamma\) 和 \(1/\gamma\)。
- **Evidence / Dependencies / Scope**：[闭图构造和证明](research/topics/common_structure/rleb_arbitrary_two_step_directions.md#arbitrary-two-step-directions)。用两个正交法向块实现 \(H\)，中间带的全部正交方向保证完整输出覆盖，无需 \(H\) 满射。比较 [C353](#c353)、[C354](#c354) 的信息范围。本条限制从标量数据推断跨步法向规律的候选，未判定使用完整方向的结构或公开优先性。

<a id="c356"></a>
## C356-v1 · 原 RLEB 步长可在完整近端覆盖谱中孤立

- **Status**：`derived-checked`。
- **Exact Statement / Domain / Quantifiers**：任意 \(\lambda>0,a>1,b>0,0<\gamma<1\)，存在全域连续单值原算子 \(F\) 于实欧氏 \(\mathbb C^2\times\mathbb R\)，完整零集是 \(\{0\}\times\mathbb R\)。正步长 \(\eta\) 的全局完整根覆盖谱及任意零点处的局部覆盖谱均恰为 \((0,\lambda/(1+a))\cup\{\lambda\}\)。局部覆盖要求每个输出邻域的像都是输入点的邻域；谱外连全域覆盖也失败。
- **Assumptions / Conclusion**：在 \(\lambda\) 取全部原根，满足同一步原 P1–P4，具有最佳幂 \(\gamma\) 的反射模与最佳幂 \(1/\gamma\) 的完整真残差误差模。正半径认证管内的所有原轨道均点收敛。
- **Evidence / Dependencies / Scope**：[证明](research/topics/common_structure/isolated_proximal_coverage_step.md#isolated-coverage-step)以 Brouwer 给小步覆盖，两块相反的角映射分别证明 \(\lambda\) 左右漏射。限制从连续步长区间覆盖导入一般原 RLEB 的候选，不推出小步谱内的收敛。公开优先性未核定。

<a id="c357"></a>
## C357-v1 · 保目标距离的固定步长原近端共轭不能恢复两类性质

- **Status**：`derived-checked`。
- **Objects / Quantifiers**：每个固定 \(\lambda>0\) 有两对完整连续单值原算子。每对共享指定闭零集、全域唯一原根、同一组原 P1–P4 数据，且有逐点固定零集和保目标距离的原近端共轭。
- **Exact Statement / Scope**：四维单调对沿用 C353，新的共轭为全域实解析微分同胚，零点微分是恒等。两图仍同享所有剪切长度和完整真残差，但一图单调，另一图每个零邻域不单调。二维正则对的每个近端输出距零线为 \(\alpha t^\sigma\)，完整残差分别与 \(t^{\gamma_i}\) 同阶，故最强残差端 EB 幂分别为 \(\sigma/\gamma_i\)。两图共享真正非线性反射模与真误差模；对 \(0<\gamma_1<\gamma_2<1,\sigma>\gamma_2/\gamma_1\) 和 \(p\in(\sigma/\gamma_2,\sigma/\gamma_1]\)，条件 \(d(y,S)\le C r_F(y)^p\) 只在第一图成立。
- **Dependencies / Evidence / Objections**：[证明](research/topics/common_structure/ppa_conjugacy_obstruction.md#ppa-conjugacy)。第一对由 [C353](#c353) 和解析矩阵积，第二对由精确原弦和可和标量上同调方程。限制的是候选及恢复附加条件都忽略相应共轭可改变的欧氏信息。一般拓扑共轭与双 Lipschitz 共轭须区分，后者保留 Hölder 真误差界是否存在。公开优先性未判定。


<a id="c358"></a>
## C358-v1 · 原近端小输入扰动沿零集的精确搬运代价

- **Status**：`derived-checked`。小扰动代价由逐次卷积下界和有限复位路径独立重构；一般原模的扰动充分性另作有限前缀核验。
- **Objects / Definitions / Domain**：固定 \(\lambda>0\) 的原包含 \(x_k+e_k-x_{k+1}\in\lambda F(x_{k+1})\)。完整剪切图 \(J(t,z)=(\alpha t,z+b\operatorname{sgn}(t)w(|t|))\)，\(0<\alpha<1,b>0\)，零线 \(S=\{0\}\times\mathbb R\)，连续非减次可加 \(w\) 的几何尾 \(W(h)=\sum_jw(\alpha^jh)\) 有限。\(D_\delta(L)\) 取从 \((0,0)\) 到 \((0,L)\)、每次 \(\|e_k\|\le\delta\) 的有限路径成本 \(\sum_k\rho(\|e_k\|)\) 的下确界，\(\rho\) 连续非减且在零为零。
- **Exact Statement**：任意 \(L\ne0\)，\(\lim_{\delta\downarrow0}D_\delta(L)=|L|\liminf_{h\downarrow0}\rho(h)/\max_{0\le u\le h}(bW(u)+\sqrt{h^2-u^2})\)。若 \(w(h)=h^\gamma,0<\gamma<1,\rho(h)=h^p\)，则 \(p>\gamma\) 为零，\(p=\gamma\) 为 \((1-\alpha^\gamma)|L|/b\)，\(p<\gamma\) 为无穷。幂图有全域唯一原根、尖锐非线性原反射和完整真残差幂，并在非空零管满足原 P1–P4。
- **General RLEB Conclusion**：任意原 P1–P4 在受扰输入继续使用原允许关系。取 \(\kappa<a<1,q=\kappa/a,C=1/(1-a)\)，\(v_0=d(x_0,S)+\|e_0\|\)、\(v_i=\|e_i\|\) 对 \(i\ge1\)，\(\Theta_q(t)=\sum_j B(q^jt)\)。若 \(Cv_i\le R\)，\(\sum_i\Theta_q(Cv_i)<\infty\)，且 \(\sum_i[\|e_i\|+\Theta_q(Cv_i)]<d(x_0,X\setminus U)\)，则每条允许扰动轨道可续、有限长、点收敛到 \(S\cap U\)。\(B(t)\asymp t^\gamma\) 时保证的可和指数在上述幂图类锐。
- **Dependencies / Evidence / Counterevidence / Scope**：[原图、路径构造、有限前缀和文献定位](research/topics/common_structure/proximal_input_noise_transport.md#input-noise-transport)。欧氏输入误差可和仍可在完整原 RLEB 上产生有界振荡。此处约束扰动稳定性候选，对精确原步收敛不构成反例。两种恢复未闭，[F125](FAILED_ROUTES.md#f125)；公开优先性未穷尽。


<a id="c359"></a>
## C359-v1 · 凸化全部原近端路径仍不能恢复真误差界幂

- **Status**：`derived-checked`。路径凸包、完整真残差及共同原工作窗已独立重构。
- **Objects / Exact Statement / Quantifiers**：取 \(X=\mathbb R^2\)、\(S=\mathbb R\times\{0\}\)、\(\lambda=1\)、\(0<g<h\le\nu<1\)、\(g>\nu h\)。两个完整闭图在 \((a,b)\) 同享法向值 \(\operatorname{sgn}(b)|b|^\nu\)。\(F_0\) 的切向值为 \(\pm |b|^g\)，\(F_1\) 另加 \(\min(|b|^h,|b|^g)\)。两者在每个基点的完整纤维闭凸包相等。对每个固定原初值和每个有限步数，完整原路径向量的凸包相同。无限原路径在 \(\ell^\infty\) 中的闭凸包相同，原极限点集的凸包也是同一闭线段。
- **Regularity and RLEB Scope**：最佳残差端局部幂分别为 \(1/g\)、\(1/h\)。每个固定 \(\kappa\in(0,1)\) 都有共同正 \(R\) 验证原 P1–P4，使用全部原根、完整真残差、同一真正非线性反射模 \(\omega(q)=\sqrt{4q^{2g/\nu}+q^2}\) 和误差模 \(\psi(s)=s^{1/h}\)。反射幂 \(g/\nu\) 为两图的最优幂。
- **Dependencies / Evidence / Objections**：[完整证明](research/topics/common_structure/convexified_proximal_paths_obstruction.md#convexified-proximal-paths)用法向唯一递推、端点增量乘积混合和统一尾和。依赖相同完整凸化数据的候选与附加条件不能恢复指定 \(p\in(1/h,1/g]\) 的真误差界。凸值恢复类或保留非凸信息的探针不受此例直接否定。[F126](FAILED_ROUTES.md#f126)；公开优先性未核定。

<a id="c360"></a>
## C360-v1 · 尖锐原 RLEB 与原连续场动力学的分离

- **Status**：`derived-checked`。精确反射和完整残差、原参数窗、圆柱周期和局部功形式已重构。紧流因子的嵌入、原根的压缩反解和时间比例逐项核对。
- **Objects / Parameters**：\(0<g<\nu<1\)，任意固定 \(\lambda>0\)，完整连续单值原图于 \(\mathbb R^d\times\mathbb R^2\)，完整零集 \(S=\mathbb R^d\times\{0\}\)，原法向值 \(r^{\nu-1}Jz\)，切向范数 \(r^g\)，其中 \(r=\|z\|\)。[精确定义和证明](research/topics/common_structure/rleb_discrete_damping_and_flow_obstruction.md#rleb-discrete-damping)。
- **Exact Statement / Scope**：两图取 \(d=2\)。二者同享全域唯一完整原根、法向输入半径 \(t=\sqrt{r^2+\lambda^2r^{2\nu}}\)、完整真残差 \(\sqrt{r^{2g}+r^{2\nu}}\) 和精确原反射 \(\sqrt{t^2+4\lambda^2r^{2g}}\)，最佳幂分别为 \(1/g\)（残差端误差模）与 \(g/\nu\)（反射端）。对每个 \(0<\kappa<1\) 有共同非空原工作窗满足 (P1)–(P4)，包含非解初值。两图的唯一原 PPA 从全空间点收敛。一个图的 \(-F\) 全部非解连续轨道为周期，且整周期出现在任一零点的任一邻域；另一图的全部非解连续轨道沿零平面无界。周期图无任何零点邻域的正定度量梯度表示，且在每个非解点排除局部欧氏功的无零光滑标量积分因子。
- **Additional Scope**：对任意给定紧无边界光滑嵌入流形及其光滑切向场，允许提高 \(d\)，有另一原图共享上述认证、唯一性和点收敛。其原连续流在趋向同一个零点的紧不变集上，以固定正时间比例投影到该给定流。[构造](research/topics/common_structure/rleb_discrete_damping_and_flow_obstruction.md#rleb-continuous-flow-factor)。
- **Dependencies / Evidence / Objections**：平面正交恒等、Banach 压缩、紧嵌入子流形管状邻域及周期上的严格下降反证。隐式 Euler 的旋转阻尼有经典先例，见[文献定位](research/LITERATURE.md#lit-rleb-discrete-damping)。该命题限制普遍连续流或势函数导入，不反驳离散 Lyapunov 路线，也未给两个恢复。[F127](FAILED_ROUTES.md#f127)；公开优先未定。


<a id="c361"></a>
## C361-v1 · 保目标集的梯度反馈插值与精确置零代价

- **Status**：`candidate`。两点弱单调刻画和仿射置零公式保留各自范围。原 PPA 估计 (9) 的一般闭零集版本已被反证；单点目标或条件 (13) 下的修正版另记。固定强凸常数的碰撞判据已补上等号条件。全点 \(M_L\) 的统一恢复与原一般 RLEB 导入未成立。
- **Objects / Exact Statement**：有限维欧氏 \(X\)，任意原多值 \(F\)，非空闭 \(S\subseteq F^{-1}(0)\)。同一反馈插值要求 \(c\in F(y)+\nabla h(y)\) 同时对给定位置成立。全对禁止强凸参数严格大于 \(\beta\) 的同右端碰撞，等价于 \(F+\beta I\) 单调，且只测二次势即充分。
- **Fixed-Target Scope**：要求 \(h=\nabla h=0\) 于整个 \(S\)。指定 \(y\notin S,v\in F(y)\) 时，抵消 \(v\) 的最小梯度 Lipschitz 常数由正文 (4) 的两零锚上确界给出。仿射 \(S\) 的准确常数为 \(\sqrt{\|v_N\|^2+2\|v_T\|^2}/d(y,S)\)。对完整纤维取下确界所得局部正下界等价于真线性误差界。点态代价的下极限等于一个平坦 \(C^{1,1}\) 势造成 \(S\) 外零点聚集所需的最小全局梯度 Lipschitz 常数的下确界。
- **Nonlinear Scope**：改用平坦 \(C^1\) 势的梯度幅度后，指定点置零代价的下确界恰为完整 \(r_F(y)\)，可恢复给定一般误差模及帽。给定任意在零连续归零、正尺度连续为正的 \(\rho\)，\(\liminf r_F(y)/\rho(d(y,S))\) 是单个平坦 \(C^1\) 势造成 \(S\) 外零点向指定零点聚集的精确预算下确界，预算按 \(\sup_{z\notin S}\|\nabla h(z)\|/\rho(d(z,S))\) 测量。
- **Evidence / Dependencies / Scope Boundary**：[完整推导](research/topics/common_structure/gradient_feedback_interpolation.md#feedback-interpolation)。最优 Whitney 插值是已知定理。[第 7 节复核](research/topics/common_structure/gradient_feedback_interpolation.md#feedback-review)证明当前全点抵消强制 \(r_F(y)\le Ld(y,S)\)，不能纳入 C242 的非驻定趋零轨道；在单值开集上还强制原场是梯度。纯旋转检验的 \(h=0\) 只满足反馈修正条件，未满足 \(M_L\) 的抵消条件。原 PPA (9) 对一般闭 \(S\) 的声明撤回，修正版限于单点 \(S\) 或 \(1-2\lambda(\beta+L)\ge0\)。现有估计只用 \(F\) 的 \((\beta+L)\)-弱单调后果与线性真误差界，尚未使用全点插值的特殊兼容关系。反馈可实现关系仍可研究，尚无所求统一结构；公开优先未定。

<a id="c362"></a>
## C362-v1 · 一般模梯度反馈的闭链判据

- **Status**：`candidate`。正文有定量证明和一手定理定位，尚待独立复核及公开先行性核查。共同结构的两个恢复与原 PPA 收敛仍开放。
- **Objects / Domain**：有限维欧氏 \(X\)，非空闭 \(S\)，连续非减凹无界模 \(\omega\)，且 \(\omega(0)=0\)，正尺度为正。一个标量势的预算为 \(\sup_{a\ne b}\|\nabla h(a)-\nabla h(b)\|/\omega(\|a-b\|)\)。平坦要求 \(h=\nabla h=0\) 于 \(S\)。
- **Exact Statement / Extension**：对任意 \(E\supseteq S\) 及 \(g|_S=0\)，存在给定预算 \(B>0\) 的平坦梯度扩张必使正文 (D) 的边权沿每条有限闭合链之和非负。反向得到预算至多 \(6B\) 的扩张。两点梯度界和梯形功闭链界给出预算至多 \(24B\) 的可读判据。对每点闭值的允许梯度，同一预算下的有限子集可行性可拼成统一选择。凸势使用同一闭链消元原理及正文 (C) 的增量下界，给出预算 \(B\) 的必要条件和 \(8B\) 的充分条件。两点碰撞退化为一条带方向和图值差范数的标量不等式。
- **Exact Statement / PPA and Regularity**：任取 \(S\subseteq F^{-1}(0)\)、步长 \(\lambda>0\) 和正文 (3) 的给定路径，输出处完整纤维非空。步差在完整原纤维的最大 \(\omega(d)\) 归一化缺口为 \(A\)，则一个保 \(S\) 的平坦势实现整个 \(F+\nabla h\) 精确路径的预算下确界在 \([A,24A/(1-q)]\)。对 \(p\in S\)，使相对于 \(S\) 的新零点向 \(p\) 聚集的最小预算下确界在 \([\rho_p,24\rho_p]\)，其中 \(\rho_p=\liminf_{y\to p,\,y\notin S}r_F(y)/\omega(d(y,S))\) 取完整真残差。
- **Dependencies / Scope Boundary**：[正文和证明](research/topics/common_structure/gradient_feedback_general_modulus.md#feedback-modulus-cycles)。依赖闭链差分约束、一般凹模下的两类已知 Whitney 扩张，以及尺度分离。原 C242 中每条非驻定原轨道上的完全抵消可由一个平坦半阶 Hölder 势完成，任何更高指数失败。结论不蕴含整片开集的梯度抵消、原根覆盖或原算子的收敛，亦未用同一个 \(M\) 恢复单调性与正则性。

<a id="c363"></a>
## C363-v1 · 一般模混合闭链的原 PPA 收敛

- **Status**：`derived-checked`。GPT‑6.2 Astra Max 独立复核无 Dini 分块证明及非 Dini 可行模型。正文公开先行性未核定。
- **Objects / Exact Statement**：有限维欧氏空间、完整原多值图、非空闭 \(S\subseteq F^{-1}(0)\) 及一般连续非减凹无界模 \(\omega\)，正尺度为正。给定每个输入可续接的原弧子关系，零点驻定。令 \(\Phi=\int_0^\cdot\omega\)。对原输出用完整残差 \(r_F(y)\ge c\omega(d(y,S))\)。在同一闭链中合用 C362 的 (D)、每条原弧上的 \(-\Phi^*(L\|x-y\|)\) 和回锚零权边。若所有有限混合闭链权和非负且 \(\lambda Lc>1\)，则从每个认证初值出发，所有标出的原轨道续接、点收敛于 \(S\)，真实位移有一致块长的几何上界，因而有限长。无需 Dini、预设距离收缩或先给轨道。
- **Evidence / Scope**：[闭链势与分块证明](research/topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-original-steps)。证明以同一势的平坦上界约束原弦成本，再用真实残差的下界。保任意闭 \(S\) 的原 RLEB 可在 \(H\gtrsim\omega\) 及 \(\Phi^*(LH)\lesssim\Phi\) 的匹配子类导入，含 \(H\asymp t^\alpha\) 及原初值、原允许弧。另有非 Dini 原反射的完整单值覆盖。[导入与非 Dini 模型](research/topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-original-coverage)。原根非空依然是工作图前提。现有单调性和正则性的统一恢复尚未得到。

<a id="c364"></a>
## C364-v1 · 共轭代价的参数端点及一般原 RLEB 的覆盖限制

- **Status**：`derived-checked`。两个边界用显式完整原图及封闭公式重构。后者由两线独立得到。公开先行性未核定。
- **Exact Statement**：取 \(\lambda=L=c=1\)，任意 C363 的非 Dini 模。存在连续全域单值原图，完整近端全域唯一，其某个含非解初值的封闭工作窗满足 C363 其余全部条件，但指定初值轨道有界且不点收敛。另一方面，取 \(F(u,z)=(u,-\ell(|u|))\)、\(\lambda=1\)，其中 \(\ell(t)=\log(e^2/t)^{-2}\) 于零附近且作连续凹延拓。它满足完整 Dini 原 RLEB，非解轨道点收敛而真步长 \(\asymp(k+1)^{-2}\)。因此对该图任意另选反馈模和任何非驻定认证初值，C363 的严格参数版均无法成立。
- **Evidence / Scope**：[临界环带与 Dini 慢位移证明](research/topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-original-limits)；依赖 C363 的块几何结论。这排除固定共轭代价加严格参数的整类导入。它不排除使用其他方向或尺度代价的闭链条件。

<a id="c365"></a>
## C365-v1 · 完整非线性原 RLEB 对凸加载及二次下降的两项限制

- **Status**：`derived-checked`。Astra Max 给出两步严格反例，另行核对完整真残差、反射及相容参数。单步二次下降限制由原 C242 与锚积分直接得到。
- **Exact Statement**：任意 \(0<q,\gamma<1\)、\(b,\lambda>0\)，取完整原图 \(F=(J^{-1}-I)/\lambda\)，其中 \(J(u,z)=(-qu,z+b\operatorname{sgn}(u)|u|^\gamma)\)。完整近端 \(J\) 全域唯一，小窗满足原 Dini RLEB，反射和误差界最优幂分别为 \(\gamma,1/\gamma\)。每个非解初值前两步内积严格为负。不存在以同一个势作凸加载 \(g(x^{k+1})=x^k/\lambda\) 的闭链插值，也不存在使这两步均为同一个标量能量加原欧氏二次项的全局极小点（两处能量有限）。另在原 C242 的任何非驻定轨道上，平坦 \(C^1\) 势无法支付固定正倍数的二次步长代价。
- **Evidence / Scope**：[相邻两步与二次下降证明](research/topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-original-variational-obstruction)。凸加载的两点条件和任意能量的两个竞争不等式分别要求同一个非负内积。该结论不排除非二次共轭代价作原步证书。

<a id="c366"></a>
## C366-v1 · 从一般模分数弦闭链同时推出原根存在与收敛

- **Status**：`derived-checked`。Astra Max 提供凸接触原根构造及一般分数弦变体，已重构投影边界排除、完整 \(r_F\) 门及无凸覆盖反例。依赖 Kakutani 原文一般紧凸集推论。
- **Exact Statement**：沿用 C363 的空间、原图、闭零集、凹反馈模及参数。全空间逐点给非空紧凸子纤维 \(V(y)\subseteq F(y)\)，其图闭且局部有界。加入所有 \(y+t\lambda v\to y\) 边，\(v\in V(y),\,0<t\le1\)，边权 \(-\Phi^*(Lt\lambda\|v\|)\)，与 C362 (D) 及零回锚边一同验无负闭链。对任意 \(x\) 存在 \(y\in X\)、\(v\in V(y)\) 满足 \(x=y+\lambda v\)。若完整残差 \(r_F(y)\ge c\omega(d(y,S))\) 且 \(\lambda Lc>1\)，则每条如此选择的原 PPA 有限长点收敛。根存在阶段无需真残差门。
- **Evidence / Scope**：[根存在、C242 直接验证及凸性限制](research/topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-original-root-existence)。凸反馈可用逐点 \(\lambda\langle g(y),v\rangle\ge\Phi^*(L\lambda\|v\|)\) 验证，且全域正则条件下强制 \(S\) 凸。一般分数弦不要求凸势，但排除其分数输入碰到 \(S\) 的非零根，故未覆盖 C365 或一般原 RLEB。只保留任意非空紧子纤维时，闭链和正则都成立仍可没有原根。公开优先性未核定。

<a id="c367"></a>
## C367-v1 · Dini 和全域凸接触下的临界不收敛

- **Status**：`derived-checked`。Astra Max 给出原图；全域参数、原根唯一、渐近与发散均另行重构。
- **Exact Statement**：任取 \(1<p\le2\)，取零附近为 \(\log(e^2/t)^{-p}\) 的凹 Dini 反馈模。存在 \(\mathbb R^2\) 上全域连续单值原图、闭仿射零集、完整残差等于 \(\omega(d)\) 以及全域凸平坦势，满足 C366 除严格性外的全部条件。取 \(\lambda=L=c=1\)。每个原根唯一，所有非解轨道法向趋零，但切向每步同号且步长为 \(k^{-p/2}\) 级，故点列无界。
- **Evidence / Scope**：[完整证明](research/topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-critical-dini)。临界障碍保 C366 的所有原根生成前件和 Dini。法向一步因子趋于一，故不主张满足完整原 RLEB。公开先行性未核定。

<a id="c368"></a>
## C368-v1 · 固定反馈模的精确积分收敛阈值

- **Status**：`derived-checked`。Astra Max 给出小降、大降分拆和饱和反例，两线均独立重构。公开先行性未核定。
- **Exact Statement**：固定 C363 的任意凹反馈模和 \(0<\sigma=\lambda Lc\le1\)。令 \(a_\sigma(t)=\Phi^*(\sigma\omega(t))/(\sigma\omega(t))\) 对 \(t>0\)。其余合同在整个可续接原图类上保证全部认证轨道有限长并点收敛的充要条件是 \(\int_0^\epsilon\omega(t)/a_\sigma(t)\,dt<\infty\)，其中 \(\epsilon>0\) 可选。积分发散时有同一模的全域连续单值原图，完整残差精确、原根唯一、非解工作窗留域且通过闭链，但所有非解认证初值的原轨道无界。
- **Evidence / Scope**：[两分支证明及固定模反例](research/topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-critical-integral)。反例用小法向工作窗；若反馈模有全域正线性下界，可把饱和反馈接触扩至全域。充要指覆盖整个合同类，不是给单个问题的必要条件。
- **Consequence**：C364 的慢位移图若通过混合闭链及匹配真残差，任何反馈模都必须在零附近与 \(\log(e^2/t)^{-2}\) 双边可比。正文以倍增区间上的共轭平均界证明它的 (7) 发散，故调整到较低参数也不能用本统一判据导入该图。

<a id="c369"></a>
## C369-v1 · 一般模反馈恢复的两个不变性缺口

- **Status**：`derived-checked`。两线重构缩速代换、二次恒等及完整旋转族跨点估计，明确几何部分和完整合同的区别。
- **Exact Statement**：C366 几何分数弦条件在逐点把受检值 \(v\) 换成 \(\epsilon(y)v\)、\(0<\epsilon(y)\le1\) 时保持同一个势、模及预算。因而不能单独推出完整真残差下界。二次势、线性反馈模及 \(L=1,S=\{0\}\) 时，几何条件精确等价于 \(\langle y,v\rangle\ge0\)，不含两个独立原位置的比较。取 \(F_b(y)=ay+b(y)Jy\)，所有连续有界 \(b\) 都以相同二次势、相同 \(c=a\) 和任意 \(\lambda a>1\) 满足完整 C366；其中有图在零点的每个邻域都不满足任何有限弱单调常数。
- **Evidence / Scope**：[恢复尝试与证明](research/topics/common_structure/gradient_feedback_recovery.md#feedback-recovery)。逐点缩速对代数几何条件无条件保持；若同时需要闭图，另令缩速连续且使乘积在零集连续。全图锚平移的二次检验精确恢复单调及弱单调，但需要一整族原图锚，不等于已有固定目标的共同势。

<a id="c370"></a>
## C370-v1 · 未知平坦势在线性类中精确恢复等价内积单调

- **Status**：`derived-checked`。Astra Max 给出必要充分谱推导，已独立重构距离上下界、负实部与 Jordan 攻击、Lyapunov 内积构造及全分数弦展开。
- **Exact Statement**：任意实方阵 \(A\)，原图 \(F(y)=Ay,S=\ker A\)，任意固定 \(\lambda>0\)。取反馈模 \(\omega(t)=t\)。存在非负平坦全域 \(C^{1,1}\) 势及正 \(L\)，支付所有 \(0<s\le\lambda\) 的 \((L^2s^2/2)\|Ay\|^2\) 分数弦代价，当且仅当存在 \(P=P^\top\succ0\) 使 \(A^\top P+PA\succeq0\)，也当且仅当谱在闭右半平面且虚轴特征值全半单。完整 C366 严格版在该线性类内亦等价。若额外 \(AA^\top=A^\top A\)，上述条件进一步等价原欧氏单调性。
- **Evidence / Scope**：[证明及大步长原弱单调边界](research/topics/common_structure/gradient_feedback_recovery.md#feedback-linear-recovery)。未知势允许非二次、非凸。等价内积的矩阵表示属已知 Lyapunov 理论，本库定位其与分数弦的精确关系。全分数弦条件对 \(F=-aI\) 任意正步长都失败，尽管 \(\lambda a>2\) 的完整原 PPA 收敛。原步尺度扩大后收敛不能反推全分数弦。

<a id="c371"></a>
## C371-v1 · 有界可逆增益图下同一个势的增长与一般模正则等价

- **Status**：`derived-checked`。Astra Max 给出凸惩罚极小证明，另行重构全部常数、真纤维上下界和极小点存在。
- **Exact Statement**：全域非负可微凸势 \(h\)，非空 \(S=\arg\min h\)，最小值归零，完整图 \(F(y)=\{T\nabla h(y):T\in\mathcal T(y)\}\)。每个增益集非空且所有增益奇异值统一落在 \([m,M]\subset(0,\infty)\)。对任意一般凹模 \(\omega\)，存在正 \(b\) 使 \(h\ge b\Phi(d_S)\) 当且仅当存在正 \(c\) 使完整 \(r_F\ge c\omega(d_S)\)。两方向常数可分别取 \(mb/2\) 及 \(c/(4M)\)。
- **Evidence / Scope**：[直接证明](research/topics/common_structure/gradient_feedback_recovery.md#feedback-growth-recovery)。增益结构不预设任何距离误差界，但需要完整纤维和同一个势有这种联系。结论全域，不擅自延伸至局部惩罚极小点。它未证明一般原 RLEB 的增益表示或分数弦可支付性，两个完整恢复的普遍导入仍开放。

<a id="c372"></a>
## C372-v1 · 当前反馈 M 的恢复边界与可验证性门

- **Status**：`derived-checked`。缩速不变性、跨位置剪切和线性等价内积反例逐式核对；一般模的正向范围沿 C362/C371 的已证子类引用。
- **Exact Statement**: 固定零集上的单点反馈增量条件在逐点缩速 v -> epsilon(y)v 下保持同一势、同一模和同一预算，因此不能推出完整真残差下界。二次势与线性反馈模也只给相对固定目标的径向正性；存在连续单值图共享这些数据而任意局部弱单调常数均失败。在线性图 F(y)=Ay 中，全分数弦条件精确恢复某个等价内积下的单调性；只有加入度量兼容（例如正规类）才恢复欧氏单调性。
- **Operational Scope**: 一般凹模只改变共轭代价尺度，不消除上述单点/两点信息缺口。若把闭链的跨位置比较、完整纤维量词、实际步长尺度和显式 h 一并作为输入，才可能形成可审计证书；当前存在式 M 仍明显难于原 RLEB 的直接模函数检查，且法向/切向置零代价只是诊断量。
- **Evidence / Boundary**: [完整审查](research/topics/common_structure/operational_m_assessment.md)；正向的线性内积恢复和有界可逆增益下的一般模正则恢复见 [C370](#c370)、[C371](#c371)。这条记录不宣称已经找到任务所要求的完整共同结构。

<a id="c373"></a>
## C373-v1 · 经典 Stein 技术在实际原步端点的精确线性迁移

- **Status**：`derived-checked`。自足矩阵幂/级数/合同变换证明及独立重构已完成；不主张新颖性。
- **Exact Statement / Objects / Domain / Quantifiers**：任意 n≥1、实 n×n 矩阵 A 和 λ>0，假设 I+λA 可逆，取完整单值 F(y)={Ay}、S={0}。下列等价：每个初值的唯一原 PPA 轨道趋零；每个复特征值 a 满足 |1+λa|>1；存在实对称 P≻0 使 (I+λA)ᵀP(I+λA)−P≻0。
- **Definitions / Dependencies / Evidence**：完整原步与真残差沿 D01；[正文与完整证明](research/topics/common_structure/compensation_trials.md#endpoint-storage)。经典 Stein/Lyapunov 结构为已知技术；本页用收敛矩阵级数重构，不依赖未核外部定理。
- **Counterevidence / Scope / Related Files**：严格全空间条件排除非零核且强制几何速度，尚不能导入一般多值、非孤立或慢收敛原 RL。C370 的全分数弦是另一合同，本结论只检验实际端点；负线性图给 λa>2。两个一般恢复仍开放。

<a id="c374"></a>
## C374-v1 · 完整残差下截断后的非线性方向支付

- **Status**：`derived-checked`。原平方展开、完整纤维不等式方向及受限一维最小化均已重构；不认证新颖性或算子类锐性。
- **Exact Statement / Objects / Domain / Quantifiers**：有限维原多值 F、非空闭 S⊆zer F、λ>0，固定输入域 D 及非空允许原根子关系。对其中每条非解输出边 x=y+λv，令 t=d(y,S)>0；假设存在输入最近锚 p∈P_S(x) 使 ⟨y−p,v⟩≥−a(t)‖v‖，a(t)≥0，并假设该输出的完整 r_F(y)≥χ(t)>0。则 d(x,S)²≥t²+Δ(t)，其中 Δ(t)=[λχ(t)−a(t)]₊²−a(t)²。a(t)>0 时，Δ(t)>0 当且仅当 λχ(t)>2a(t)；a(t)=0 时总有 Δ(t)>0。
- **Definitions / Dependencies / Evidence**：D01/D04 的原图、完整残差、最近点及[自足推导](research/topics/common_structure/compensation_trials.md#truncated-compensation)。a=A tᵖ、χ=c tᑫ、A,c>0 时，q<p 在足够小域通过，q=p 的严格门为 λc>2A；特别 p>q>1 容许弱于线性的残差下界。
- **Counterevidence / Scope / Related Files**：这是所给两个输入的精确标量放松，不是已实现整类算子的必要条件；q>p 只否定此证书。非孤立目标的点收敛、原根续接、留域和一般 RL 直接产生输出尺度 a 的桥仍未证明。非二次亏损的同类优化同页列出，完整 M 未完成。

<a id="c375"></a>
## C375-v1 · 拟对称校准到一般真残差模及产品零集提升

- **Status**：`derived-checked`。三点比较、参考尺度及产品原步已独立重构；方向到拟对称的外部条件按 arXiv v2 Theorem 1.3 核读。
- **Exact Statement / Objects / Domain / Quantifiers**：R>0，单值 G 定义在包含 B̄(0,R) 的开域，G(0)=0 且在该闭球上是 η-拟对称单射。任取 ‖z‖=R，m=‖G(z)‖>0，则对每个 0<t=‖y‖≤R，有 r_G(y)=‖G(y)‖≥m/η(R/t)，右边在 t=0 补零。若 n≥2、Ω 凸且包含 B̄(0,2R)、G 非恒定并满足 0<δ≤1 的全对 δ 单调，则所引定理供应只依赖 δ 的 η；原步还满足 ‖x‖²≥t²+2λδtρ(t)+λ²ρ(t)²，其中 ρ(t)=m/η(R/t)。
- **Definitions / Dependencies / Evidence**：[完整定义、局部域及全域 PPA/产品证明](research/topics/common_structure/compensation_trials.md#distortion-residual)；Kovalev–Maldonado–Wu arXiv:math/0611110v2 Definition 1.2 / Theorem 1.3。全域连续 δ 单调版本的原根对所有输入唯一存在并收敛到零；F(z,y)=(0,G(y)) 保留原步和完整残差，给 S=ℝᵐ×{0} 的非孤立子类。
- **Counterevidence / Scope / Related Files**：绝对幅度必须由实际 m 校准，角度不决定 m；局部拟对称不自动给完整原根留域。一般多值纤维、弯曲零集、切向搬运和原一般 RL 导入仍开放。没有宣称该既有理论或本次直接推论首创。

<a id="c376"></a>
## C376-v1 · 原近端弦中的 Fenchel–Young 三项分解

- **Status**：`derived-checked`。由 Fenchel 接触等式直接重构；Carlier 文献只作为已知余项机制的来源，不将其递推替换成本项目轨道。
- **Exact Statement / Objects / Domain / Quantifiers**：任意有限维 proper 下半连续凸 f、λ>0 和 f(x)、f*(u) 有限的 x,u，令 y=prox_{λf}(x+λu)、v=u+(x−y)/λ∈∂f(y)。则 f(x)+f*(u)−⟨x,u⟩=D_f(x,y;v)+D_f*(u,v;y)+‖x−y‖²/λ，两个差按[正文](research/topics/common_structure/compensation_trials.md#carlier-original-step)定义且非负。u=0 时是原次梯度 PPA。
- **Definitions / Dependencies / Evidence**：共轭、原近端最优性和 Fenchel 等式，正文自足代数；Bauschke–Singh–Wang arXiv:2206.14872v1 式 (6)、§2、§4、Theorem 4.5 与 Corollary 7.4。
- **Counterevidence / Scope / Related Files**：一般有符号全图 gap 虽在任意原根处下界实际步长平方，但对 F=−bI 可为无穷，不能直接导入非单调原 RL。凸代表的全图接触已强迫单调；有限尺度接触亏损尚待构造。Corollary 7.4 固定 x、更新对偶锚，并非原 PPA。两个一般恢复仍开放。


<a id="c377"></a>
## C377-v1 · 完整残差 K 包络的方向比较与一般模下剖面

- **Status**：`derived-checked`。四线技术搜集中提出，主研究者独立重构下包络、firm 比较、全对 RL 代入、一般模下剖面及固定尺度反测。仅按以下范围成立，不认证新颖性或完整 M。
- **Exact Statement / Objects / Domain / Quantifiers**：有限维 H=ℝⁿ，非空图关系 F:H⇉H，λ>0，空纤维残差记∞。定义 K_F(x,λ)=inf_z(‖x−z‖+λr_F(z))，r_F 取完整原纤维。K 是 λr_F 的最大实值1-Lipschitz下包络；F 闭图时 K_F(x,λ)=0 iff 0∈F(x)。若固定λ完整近端全域非空且全对原RL由连续非减 ω、ω(0)=0 控制，则完整近端自动单值，Dλ(x)=‖x−JλFx‖ 满足 K/2≤Dλ≤(3K+ω(K))/2。极大单调 Hilbert 端可改进为 Dλ≤K≤2Dλ。
- **Regularity Statement**：非空闭 S⊆zerF，χ 全域连续非减、χ(0)=0。若对所有 z∈domF 有 r_F(z)≥χ(d(z,S))，则 cλ(d(x,S))≤K_F(x,λ)≤d(x,S)，其中 cλ(t)=inf_{0≤b≤t}(t−b+λχ(b))。反向 K_F(x,λ)≥h(d(x,S)) 对 x∈domF 成立时，λr_F(x)≥h(d(x,S))。局部版不能不加试验域限制地照用。
- **Direction Statement**：在每个λ>0完整原近端全域存在且单值的对象类内，F极大单调 iff 对每个值平移 F−a、每个λ>0和每个输入 x，均有 Dλ^{F−a}(x)≤K_{F−a}(x,λ)。固定一个λ不能恢复单调性；A=−I/4+Q、Q为平面90度旋转、λ=1满足全部值平移比较且原近端收缩，F却非单调。
- **Definitions / Dependencies / Evidence**：D01、完整真残差和全对原RL；[正文及全部证明](research/topics/common_structure/compensation_methods_2.md#k-functional)。Chill–Sharma–Srivastava arXiv:2206.13400v1 Example3.3 / Theorem4.1(a)提供插值—resolvent机制；本页精确常数及转译另证，未导入其半群结论。
- **Counterevidence / Scope / Related Files**：只有最近零锚RL时不能比较任意试验图点；K是全图inf，廉价验证和局部化尚缺。全λ覆盖会排除原非单调理论中的一些图；两个端点表达未完成一般非线性RL的共同M与原步收敛。

<a id="c378"></a>
## C378-v1 · 强逆正则端点的局部原 PPA 构造

- **Status**：`derived-checked`。逆侧Banach构造、闭球留域、完整残差大小分支及负线性锐门均独立重构；为已知逆映射技术的受限迁移，不主张首创。
- **Exact Statement / Objects / Domain / Quantifiers**：F:ℝⁿ⇉ℝⁿ、0∈F(s)。存在开邻域 U∋s、V∋0，使 M(w)=F⁻¹(w)∩U 对每个w∈V恰为一点、M(0)=s，且 Lip M≤κ∈(0,∞)。对每个固定λ>2κ，存在R>0使每个x⁰∈B̄(s,R)有一条留球、无限续接的原PPA轨道，且 ‖xᵏ⁺¹−s‖≤κ/(λ−κ)‖xᵏ−s‖，故趋s。
- **Definitions / Dependencies / Evidence**：原步D01、局部单值Lipschitz逆、Banach定理；[完整证明与全纤维校验](research/topics/common_structure/compensation_methods_2.md#inverse-endpoint)。R可选到 B̄(s,R)⊂U、B̄(0,2R/λ)⊂V；进一步缩球有 ‖y−s‖≤κr_F(y)，非仅选值残差界。
- **Counterevidence / Scope / Related Files**：结论只对局部原根策略，域外其他根不受控；逆单值使局部零点孤立。F=−aI给κ=1/a且λa>2正是收敛门。非孤立类仅有标量次正则即使常数任意小仍可剪切漂移，参见F128；因此不能称本命题为一般“最强次正则端点”。

<a id="c379"></a>
## C379-v1 · 乘积锥子类中有符号变差支付完整原轨道长度

- **Status**：`derived-checked`。原根满射、任意根符号、完整残差、长度望远镜和锚式RL逐项重构。与既有切向支付机制有关，不认证公开新颖性。
- **Exact Statement / Objects / Domain / Quantifiers**：m≥1，连续g:ℝ→ℝ满足g(0)=0、bg(b)>0（b≠0）。L≥0，H(b)⊂ℝᵐ逐点非空，且所有h∈H(b)均有‖h‖≤L|g(b)|。令完整 F(a,b)={(h,g(b)):h∈H(b)}，S=ℝᵐ×{0}=zerF。则对每个λ>0、每个初值，原PPA可无限续接；每条合法轨道有限长并收敛到S，且总长度≤√(1+L²)|b₀|。
- **Definitions / Dependencies / Evidence**：D01、距离和完整残差；[自足证明](research/topics/common_structure/compensation_methods_2.md#cone-variation)。法向方程 b_k=b_{k+1}+λg(b_{k+1}) 的任意根同号，λΣ|g(b_{k+1})|=|b₀|，锥约束支付全部位移。完整 r_F(a,b)=√(g(b)²+inf_{h∈H(b)}‖h‖²)。原全部近端边有最近输入锚RL上界 ω(t)=√(1+4L²)t。
- **Counterevidence / Scope / Related Files**：g不要求单调；多值纤维不要求范数下确界达到。取g=sgn(b)exp(−1/b²)、H={c g(b)}可使所有正指数Hölder EB失败，仍有上述长度；这不否定一般逆对数误差模。结论限乘积一维有符号锥子类；弯曲S、多维法向和一般原非线性RL的导入、两个恢复仍开放。

<a id="c380"></a>
## C380-v1 · 弱凸支撑与增长共同给完整残差及原近端捕获

- **Status**：`derived-checked`。全纤维弱凸支撑、强凸近端存在唯一、输入/输出最近点的不同用途和局部半径均独立重构；仅为势算子子类。
- **Exact Statement / Objects / Domain / Quantifiers**：有限维proper lsc的ρ-弱凸f，ρ≥0，有限全局最小值f_*及非空闭S=argmin f。F=∂f取limiting次微分。设R>0，非负g使所有0<d(z,S)<R处有f(z)−f_*≥g(d(z,S))。固定λ>0、λρ<1，则完整原近端对每个输入存在且唯一。对输出y、t=d(y,S)∈(0,R)，完整r_F(y)≥[g(t)/t−ρt/2]_+；对每个原步、D=d(x,S)、s=‖x−y‖，有 f(y)−f_*+s²/(2λ)≤D²/(2λ)。
- **Capture Statement**：若g(t)=μt、μ>0，则每个D<min{R/2,λμ/(1+λρ)}的输入，其唯一原输出已属于S，之后固定。该充分半径未宣称全算子类锐性。
- **Definitions / Dependencies / Evidence**：弱凸函数的全域二次支撑、强凸问题一阶最优性及[自足证明](research/topics/common_structure/compensation_methods_2.md#sharp-capture)。Davis–Drusvyatskiy–MacPhee–Paquette arXiv:1803.02461v1 Lemma2.1为sharpness支付负曲率的来源；其主算法为subgradient method，本库原PPA命题另证。
- **Counterevidence / Scope / Related Files**：允许完整多值纤维、非孤立S及一般增长g，但明确要求全局弱凸势和λρ<1。未证明一般非势RL导入；二次亏损换一般模后须另证支撑和原根，不能形式替换。


<a id="c381"></a>
## C381-v1 · 双最近零锚的余弦与真误差界锐门

- **Status**：`derived-checked`。两条投影差恒等式、一维最小化、有限前缀留域和两段完整原图边界已逐式核对。公开先行性未核。
- **Exact Statement / Objects / Domain / Quantifiers**：有限维原 \(F\)、非空闭 \(S\subseteq F^{-1}(0)\)、固定 \(\lambda>0\)。每条受检原边 \(x=y+\lambda v\) 有一个 \(p_1\in P_S(x)\) 满足 \(\langle y-p_1,x-y\rangle\ge-\alpha\|y-p_1\|\|x-y\|\)，\(0\le\alpha\le1\)，且 \(d(y,S)\le K r_F(y)\) 量化完整输出纤维。记 \(\gamma=K/\lambda>0\)，则 \(d(x,S)-d(y,S)\ge[\sqrt{1-\alpha^2+(\gamma-\alpha)_+^2}-\gamma]\|x-y\|\)。正系数给受检原轨道有限长和点收敛，覆盖及局部初值预算见正文。
- **Evidence / Dependencies**：D01、D04、[原步两锚恒等式及证明](research/topics/common_structure/two_anchor_angle_inverse.md#two-anchor-angle)。统一严格门在 \(\alpha\le1/\sqrt2\) 为 \(\lambda/K>2\alpha\)，在 \(1/\sqrt2<\alpha<1\) 为 \(\lambda/K>(1-\alpha^2)^{-1/2}\)。单点目标只需前一公式。第二段锐例的两个最近锚不同。
- **Counterevidence / Scope**：等号的完整旋转和旋转剪切图保持正的目标距离，\(\alpha=1\) 的原剪切使任意小真误差界常数仍不能单独认证收敛。角度假设与原反射模不同。一般误差模的逐边式保留，统一正余量、原 RL 导入及完整共同 M 待证。

<a id="c382"></a>
## C382-v1 · 连续逆分支的同一角度条件给原根和收敛

- **Status**：`derived-checked`。闭值球的 Brouwer 构造、紧凸逆图的 Kakutani 扩展与实际原步下降均已重构。
- **Exact Statement / Objects / Domain / Quantifiers**：对有限维原 \(F\)、\(0\in F(p)\)、\(\lambda,R>0\)，若连续 \(Y:\overline B(0,R)\to\mathbb R^n\) 满足 \(Y(0)=p\)、\(v\in F(Y(v))\)，且所有 \(0<\|v\|\le R\) 有 \(2\langle Y(v)-p,v\rangle+\lambda\|v\|^2>0\)，则对每个 \(\|x^0-p\|\le\lambda R/2\)，存在始终留在该球、可无限续接并趋于 \(p\) 的原 PPA 轨道。
- **Evidence / Dependencies**：D01、Brouwer、Kakutani、[正文](research/topics/common_structure/two_anchor_angle_inverse.md#inverse-angle-branch)。连续逆分支的位移模 \(\psi\) 和方向余弦下界 \(-\alpha\) 在 \(\lambda r>2\alpha\psi(r)\) 处交换。若 \(\psi(r)=\kappa r\)，门为 \(\lambda>2\alpha\kappa\)，线性见证使等号失败。非孤立、多值非线性见证的完整残差为 \(|b|^q,\ q>1\)。
- **Counterevidence / Scope**：也允许闭图、一致有界的非空紧凸逆子纤维，要求零值纤维为 \(\{p\}\) 且角度条件覆盖所选逆子纤维。完整纤维下界不能由逆分支推出，不能据 C382 断言原一般 RLEB 导入、全部根收敛或完整 M。


<a id="c383"></a>
## C383-v1 · 两圆弧的精确锚距及标边补偿

- **Status**：`derived-checked`。平面证明、内积提升、取等构形与相应原图量词均已核对。
- **Exact Statement / Objects / Scope**：任意有限维欧氏空间 n≥2、非空闭 S 及两个最近锚。对所定三角形 \(xyp_1\) 和 \(|yp_2|\)，锚距的精确区间为正文 (1)，各值均可平面实现。同时指定锚移 \(D\le L_{\rm a}\)、方向余弦 \(\le\alpha\) 时最小输入距离由 (2a) 给出。若 \(D\le\mu s\)、\(t\le\gamma s\) 则有 (2b)，严格正系数及覆盖、留域给长度与点收敛；\(0<\alpha<1\) 时等号由全输入覆盖的平面原二周期实现。取等在同一平面；若固定六边或固定仿射目标，需另查维数。Thales 原图为二维、紧凸零集、全域覆盖，达到 C381 第二段等号。
- **Evidence / Dependencies**：[两圆弧的精确锚距及标边补偿](research/topics/common_structure/euclidean_two_anchor_geometry.md#admissible-anchor-arc)。所引经典几何来源与具体代入同页。公开先行性未核。


<a id="c384"></a>
## C384-v1 · 反向空球与原 RL 的有限尺度锐界

- **Status**：`derived-checked`。平面证明、内积提升、取等构形与相应原图量词均已核对。
- **Exact Statement / Objects / Scope**：任意有限维原关系与非空闭 S、\(a=d(x,S)>0\)。若同一个输入最近点 \(p_1\) 反向距离 \(\rho>0\) 的点仍以 \(p_1\) 为最近点，则给定 \(a,t,s\) 的换锚余量 \(B\) 满足 (4a)，维数≥2 的可变目标类逐边可达。一般反射模取代反射平方，完整线性误差界情形的最小非下降阈值为 (5a)。文中统一严格条件、工作域覆盖及有限前缀预算给原轨道点收敛。正 reach 本身不保证反向空球，单边锐性也不保证临界轨道存在。
- **Evidence / Dependencies**：[反向空球与原 RL 的有限尺度锐界](research/topics/common_structure/euclidean_two_anchor_geometry.md#reverse-support-ball)。所引经典几何来源与具体代入同页。公开先行性未核。


<a id="c385"></a>
## C385-v1 · 双正向空球的锚移锐界

- **Status**：`derived-checked`。平面证明、内积提升、取等构形与相应原图量词均已核对。
- **Exact Statement / Objects / Scope**：任意有限维欧氏投影配置，\(0<a,t<\rho\)。要求从 \(p_1,p_2\) 沿各自最近向量正向延伸到半径 \(\rho\) 时，两开球不交目标 \(S\)。固定锚距 \(D\) 的原步长精确下界由 (6) 给出，平面短弦圆周、长弦两点各自实现。反解得 (7)，只控制逐步锚移，累计收敛仍需额外证明。
- **Evidence / Dependencies**：[双正向空球的锚移锐界](research/topics/common_structure/euclidean_two_anchor_geometry.md#forward-balls-anchor)。所引经典几何来源与具体代入同页。公开先行性未核。


<a id="c386"></a>
## C386-v1 · 余维一仿射目标的角度与误差界锐门

- **Status**：`derived-checked`。平面证明、内积提升、取等构形与相应原图量词均已核对。
- **Exact Statement / Objects / Scope**：有限维原 PPA，目标 \(S\) 为余维一非空仿射超平面。C381 同一锚角合同下，\(0\le\alpha<1\)，完整残差线性常数 \(K>0\)。\(\lambda/K>\alpha/\sqrt{1-\alpha^2}\) 时存在统一 \(\varepsilon>0\) 使 \(d(x,S)-d(y,S)\ge\varepsilon\|x-y\|\)。覆盖和留域同 C381。二维剪切在任意 \(0<\alpha<1\) 的等号处不收敛。\(\alpha=1\) 时不存在统一有限门。锐例需要非零切向维数，余维二及以上不能按单一有符号高度推导。
- **Evidence / Dependencies**：[余维一仿射目标的角度与误差界锐门](research/topics/common_structure/euclidean_two_anchor_geometry.md#hyperplane-angle)。所引经典几何来源与具体代入同页。公开先行性未核。

<a id="c387"></a>
## C387-v1 · 两个最近锚的平面输出距离充要定理

- **Status**：`derived-checked`。完整平面必要性、线段充分构造及零步长、重合锚、等号均已重构。公开先行性未核。
- **Exact Statement / Objects / Domain / Quantifiers**：固定平面两点 \(x,y\)，\(s=|xy|>0\)，给定 \(a,R,W,\ell\ge0\)、\(\alpha\in[0,1]\)。取遍非空闭集 \(S\) 及 \(p_1\in P_S(x),p_2\in P_S(y)\)，同一 \(p_1\) 满足 \(|xp_1|=a,\ |(2y-x)p_1|\le W,\ \langle x-y,p_1-y\rangle\le\alpha s|yp_1|\)，且 \(|yp_2|\le R,\ |p_1p_2|\le\ell\)。令 \(\Delta=a^2-(1-\alpha^2)s^2,\ E=(a^2+W^2)/2-s^2,\ L=\max\{0,a-s,\alpha s-\sqrt\Delta\},\ U=\min\{\alpha s+\sqrt\Delta,\sqrt E\}\)。若两根号有定义且 \(L\le U\)，可取的 \(t=|yp_2|\) 恰为 \([\max\{0,a-s,L-\ell\},\min\{R,U\}]\)，否则无构形。每个可行 \(t\) 由线段实现，并同时最小化锚距和反射距离，公式见正文 (2)。
- **Definitions / Dependencies / Evidence**：余弦定理、中线恒等式、最近点、D01、D04。[完整证明和同锚限制的严格相容例](research/topics/common_structure/planar_two_anchor_feasibility.md#planar-two-anchor-feasibility)。取 \(\alpha=1\) 省略夹角假设。原一般非线性反射与完整误差界分别对应 \(W=\omega(a)\)、\(R=\psi(s/\lambda)\)。C285 处理无附加夹角及锚距限制的反射可行域，C383 则固定三角形或最小化输入距离。
- **Counterevidence / Scope**：几何充要性取遍闭集；固定 \(S\) 或固定原图只得必要限制。逐步严格长度余量与原根覆盖联合时有点收敛结论。逆分支、图级两侧恢复和跨步锐性不能由逐步构造导入。

<a id="c388"></a>
## C388-v1 · 两圆外侧点对的同时最短定理

- **Status**：`derived-checked`。核过相切、共锚、两圆包含关系、两端角度以及分锚的全部等号构形。公开先行性未查。
- **Exact Statement / Objects / Domain / Quantifiers**：欧氏平面上固定不同圆心 \(X,Y\) 的两正半径圆 \(\Gamma,\Omega\)，以及从 \(Y\) 发出的射线 \(r\)，无向角 \(\theta=\angle(YX,r)\in[0,\pi]\)。合格点对满足 \(P\in\Gamma,\ Q\in\Omega\)，两点各自在对方圆盘的内部之外，且 \(\angle XYP\ge\theta\)。若存在合格点对，则存在同一个合格 \(P_*,Q_*\)，使对每个合格 \(P,Q\) 有 \(P_*Q_*\le PQ\)，且对射线 \(XY\) 上每个 \(Z\) 有 \(ZP_*\le ZP\)。在线段 \([P_*,Q_*]\) 上，最靠近 \(X,Y\) 的点分别为 \(P_*,Q_*\)。
- **Definitions / Dependencies / Evidence**：三角不等式、两边及夹角的对边比较、圆的基本性质。[题面、尺规构造和证明](research/topics/common_structure/two_circles_common_minimum.md#two-circles-common-minimum)。若有合格公共点，则取两点重合。否则存在性等价于 \(Y\) 在 \(\Gamma\) 外且射线 \(r\) 严格先遇 \(\Omega\) 再遇 \(\Gamma\)，这两个首交点达到最小值。
- **Counterevidence / Scope**：全射线结论的观察点在从 \(X\) 经过 \(Y\) 的射线上。锚距取等的构形至多相差关于直线 \(XY\) 的反射。允许相切及两锚重合。C387 固定额外距离上限并计算另一组参数下的可行区间，C388 固定两圆半径并给纯几何构造。

<a id="c389"></a>
## C389-v1 · 二维径向线段分离条件与有限长度原 PPA

- **Status**：`derived-checked`。已核几何包含、垂足公式、有限前缀留域、闭图极限和两项原例。候选 \(M_H\) 的完整共同结构资格未成立。
- **Exact Statement / Objects / Domain / Quantifiers**：原 \(F:\mathbb R^2\rightrightarrows\mathbb R^2\) 有闭图和非空 \(S=F^{-1}(0)\)，固定 \(\lambda>0\)。\(H\) 在非负半轴连续、严格递增、有限、无界且 \(H(0)=0\)。对输入位于开域 \(U\) 的每条原边 \(x-y\in\lambda F(y)\)，可取最近锚 \(p_1,p_2\)，由射线 \(yp_1\) 上半径区间 \([t,t+D]\) 作线段 \(I\)，其中 \(t=d(y,S),D=|p_1p_2|\)，使 \(H(d(x,I))\ge H(t)+|xy|\)。\(p_1=y\) 时取 \(I=\{y\}\)。若每个域内输入有原根，且 \(H(d(x^0,S))<d(x^0,\mathbb R^2\setminus U)\)，则全部原轨道可续接、留域、点收敛到 \(S\)，总长不超过 \(H(d(x^0,S))\)。全域版本适用每个初值。静态选根子关系版本只保证坚持该选择的轨道。
- **Definitions / Dependencies / Evidence**：D01、最近点、三角不等式、垂足和勾股定理。[定义、参数导入和完整证明](research/topics/common_structure/planar_segment_separation.md#planar-segment-m)。\(p_1\in I\) 是唯一承重包含，继而有单一标量势的长度预算。C383 的常参数门认证线性 \(H\)，C242 的平方根剪切在同一原图上有 \(H(t)=4\sqrt t\) 的局部认证。完整残差与选中图值逐式区分。
- **Counterevidence / Scope / Related Files**：几何线段会增添额外径向点，[F134](FAILED_ROUTES.md#f134) 的完整闭图 RLEB 例有合法边违反任意 \(M_H\)，故全部允许边的普遍导入已被否定。反例有投影子关系，未否定选根导入。单调性和正则性的两个独立等价恢复、全部极大单调覆盖和公开先行性均未证明。

<a id="c390"></a>
## C390-v1 · 两圆外侧点对的有向投影与切线不变量

- **Status**：`derived-checked`。逐式复核了有向距离、相切与两圆无交点的根轴。
- **Exact Statement / Objects / Domain / Quantifiers**：固定不同圆心 \(X,Y\) 的两正半径圆，半径 \(a,t\)，\(s=XY\)，轴朝 \(Y\to X\)。任取各在另一圆内部之外的两个圆周点 \(P,Q\)，分别在轴上垂足 \(H_P,H_Q\)，交叉切线长 \(PT_P,QT_Q\)。则 \(2s\overline{YH_P}-PT_P^2=2s\overline{YH_Q}+QT_Q^2=s^2+t^2-a^2\)。共同值是根轴轴交点 \(R\) 的有向位置乘以 \(2s\)。若 \(O\) 是两圆心中点，则 \(2s\overline{RO}=a^2-t^2\)。
- **Dependencies / Evidence / Scope**：勾股定理及圆幂。对真实原步取最近零锚，\(a,t\) 为两端真实距离，零半径按圆幂平方差延拓。沿任意合法有限原轨道得到正文 (6) 的精确望远镜式。[题面、证明和两条镜像抛物线](research/topics/common_structure/two_circle_power_invariant.md#two-circle-power-invariant)。C381 已有代数恒等式，这一条增加双锚独立移动下的圆幂构形。

<a id="c391"></a>
## C391-v1 · 根轴余量与完整残差积分的平面有限长度定理

- **Status**：`derived-checked`。有限长度递推与全部 \(p\ge2\) 的原图漂移反例均有自足证明，公开先行性未核。
- **Exact Statement / Objects / Domain / Quantifiers**：原 \(F:\mathbb R^2\rightrightarrows\mathbb R^2\)，\(\lambda>0\)，\(S=F^{-1}(0)\) 非空闭。给定全输入覆盖的原根子关系，假设每条正步长原边的根轴余量 \(\overline{RO}\ge\delta|xy|/2\)，固定 \(\delta>0\)。对所有选根输出 \(y\notin S\) 假设完整 \(r_F(y)\ge\chi(d(y,S))\)，\(\chi\) 在正半轴有限、为正且非减，\(\int_0^{r_0}u/\chi(u)\,du<\infty\) 对某个 \(r_0>0\) 成立。则从任意初值可续接，每条坚持子关系的原轨道有限长并点收敛于 \(S\)。若 \(\chi(t)=ct^p\)，积分条件恰为 \(p<2\)。每个 \(p\ge2\) 有二维连续原算子、全域唯一原根、\(\delta=1\) 且残差同阶于 \(d^p\)，但存在初始距离任意小的无界原轨道。
- **Definitions / Dependencies / Evidence**：C390、D01、D04、一个积分望远镜及平方不等式。[定理与闭式反例](research/topics/common_structure/two_circle_power_invariant.md#radical-axis-ppa)。
- **Counterevidence / Scope**：反例排除在统一根轴余量下仅用任意幂型误差界推一般点收敛。它不排除其他方向信息推出收敛。一般非幂临界性、从全部原 RLEB 导出余量、两侧独立等价恢复均未证明。

<a id="c392"></a>
## C392-v1 · 最近锚角度与完整残差的锐指数边界

- **Status**：`derived-checked`。配方及两个显式复平面原算子的覆盖、真残差和轨道均经核对，公开先行性未核。
- **Exact Statement / Objects / Domain / Quantifiers**：原关系在 \(\mathbb R^2\)，非空闭完整零集 \(S\)，固定 \(\lambda>0\)。原边 \(x=y+\lambda v\) 的 \(a,t,s,b\) 分别为输入距离、输出距离、步长、输出到最近输入零锚的距离。有符号方向 \(m=\langle p_1-y,v\rangle/(b\|v\|)\)（零分母的正步长边取零）。对正步长令 \(u=b/s,\rho=t/s\)，则归一化距离下降为 \(1-2m\rho+(u-\rho)(u+\rho-2m)\)，其中正残差时 \(\rho=[t/(\lambda r_F(y))][r_F(y)/\|v\|]\)。若 \(r_F(y)\ge c t^p,\ m_+\le A t^\beta\)，\(p>1,c,A>0,\beta\ge0\)，则 \(\beta>p-1\) 或 \(\beta=p-1,\ 2A<\lambda c\) 时，在统一小输出窗内有 \(a^2-t^2\ge\delta s^2\) 且 \(\delta>0\)；输出在 \(S\) 时给 \(m_+=0\)。
- **Evidence / Dependencies / Scope**：C390、最近性和配方。[精确公式与锐性构造](research/topics/common_structure/angle_residual_exponent_balance.md#angle-residual-exponent-balance)。临界等号及低指数侧在同一单点零集的连续原图类中有全域唯一原根的不收敛旋转。严格侧 \(p\ge2\) 另有反向径向分量的旋转原图，其原点收敛、步长绝对和发散。这里检验的是与零锚的方向，原单调性的等价恢复仍开放。

<a id="c393"></a>
## C393-v1 · 二维平方和及两个固定零点的点收敛

- **Status**：`derived-checked`。有限聚点证明、零输入、全窗根覆盖及非孤立漂移核对完成。
- **Exact Statement / Objects / Domain / Quantifiers**：取 C392 严格侧的统一小距离窗 \(D=\{x:d(x,S)\le r\}\) 和每个输入都非空、输出仍在窗内的受检原根子关系。所有坚持该选择的轨道满足 \(\sum s_k^2\le d(x^0,S)^2/\delta\) 且 \(d(x^k,S)\to0\)。若 \(S\) 有限，或有两个固定不同零点 \(z_i\in S\) 满足所有受检边 \(2\lambda\langle y-z_i,v\rangle\ge-C_i s^2\)（统一 \(C_i\ge0\)），则每条所选原轨道收敛到 \(S\) 中一点。
- **Evidence / Dependencies / Scope**：C392、平方展开、两个圆的交集至多两点及渐近正则性。[二维点收敛证明](research/topics/common_structure/angle_residual_exponent_balance.md#planar-two-fixed-zero-convergence)。对于 \(p\ge2\)，最近锚方向亏损恰为零、完整残差幂和平方下降仍可与非孤立零线旁的无界漂移共存，见 F136。无限长度仍与正面点收敛兼容。

<a id="c394"></a>
## C394-v1 · 固定直径圆、共点弦与四边形的高乘积

- **Status**：`derived-checked`。核对了两组相似、圆周点顺序、两高严格收缩与反向共点。
- **Exact Statement / Objects / Domain / Quantifiers**：固定直径 \(AB\) 的圆、圆心 \(O\) 及 \(C\in(O,B)\)，\(q=CB/AC\)。对上半圆 \(A\) 至最高点的任意 \(X\ne A\)，把 \(XC\) 与圆的另一交点的对径点记为 \(Y\)，垂足 \(P_1,P_2\) 分别来自 \(X,Y\)。则 \(AY/BY=q\,AX/BX\)，\(XY^2/(XP_1\cdot YP_2)=(1-q)^2/q\)，\(YP_2/XP_1\le 2q/(1+q^2)<1\)。\(AC=2CB\) 时不变量为 \(1/2\)。重复作图从每个允许初值趋于 \(A\)。反之，对上半圆上按 \(A,Y,X,B\) 排列的一族点对，若这一四边形比值恒定，则所有连接 \(X\) 与 \(Y\) 的对径点的直线共点于直径。
- **Dependencies / Evidence / Scope**：圆周角、相似三角形、面积公式和托勒密定理。[纯几何题面与完整证明](research/topics/common_structure/diameter_chord_quadrilateral.md#diameter-chord-quadrilateral)。两高的比值实际随 \(X\) 变化。收敛与两高收缩的声明使用指定的半弧。

<a id="c395"></a>
## C395-v1 · 直线垂足四边形的双边界定长比与折返极限

- **Status**：`derived-checked`，但这是旧的边界构造，不是本轮要求的四边长不变量。它引入外部参照长度 L 并把 P1P2 放进恒量，故由 C396 取代为本轮几何候选。
- **Exact Statement / Objects / Domain / Quantifiers**：固定直线 \(S\)、一侧开半平面、\(L>0\)。\(P_1,P_2\) 是同侧 \(X,Y\) 在 \(S\) 上的垂足。记 \(a=XP_1,t=YP_2,b=YP_1,s=XY,D=P_1P_2\)。取 \(\angle XYP_1=90^\circ\)、\(t^2=Ls\)，则 \(t^3/(bD)=L\) 且 \(a^2-t^2=s^2+D^2\)。任意正初高可唯一确定后高，第一步选侧自由，随后选 \(P_{n+2}\in[P_n,P_{n+1}]\)；该链无限续接并点收敛于 \(S\)。\(\sum_n(s_n^2+D_n^2)=a_0^2\)，同时两种普通长度和均发散。沿每条链可从当前构形和 \(L\) 恢复同一个固定极限锚 \(Q\)，公式见正文。
- **Dependencies / Evidence / Scope**：勾股、斜边射影、嵌套线段与交错级数。[题面、边界检验和证明](research/topics/common_structure/folded_projection_quadrilateral.md#folded-projection-invariant)。保持半径等号、放宽方向至钝角使定长比大于 \(L\)；保持直角、放宽半径至严格不等式使其小于 \(L\)。较宽的不等式支持已续接折返链的点收敛，定长比恒定的声明针对两边界子族。全程同向的等号链锚漂移至无穷。

<a id="c396"></a>
## C396-v1 · 同一目标直线上的四点投影不变量

- **Status**：`candidate`。两次正交分解和不等式自由度诊断已独立复核；未宣称完成共同结构 M。
- **Exact Statement / Objects / Domain / Quantifiers**：固定仿射直线 ell。取 P1,P2 在 ell 上，并取同侧 X,Y 使 XP1 垂直 ell、YP2 垂直 ell，且 a=XP1>0,t=YP2>0。令 s=XY,b=YP1,D=P1P2。则 s²=D²+(a−t)²、b²=D²+t²，从而
  XP1²+YP1²−XY²=2XP1·YP2,
  and (XP1²+YP1²−XY²)/(2XP1·YP2)=1.
  最终表达式只含 XY, YP1, XP1, YP2，不含锚距 P1P2 或外部参照长度。
- **Dependencies / Evidence / Scope**：正交投影的两次勾股分解。令 ΔM=a²−s²−b²、ΔC=2(at−b²)，则精确有 ΔM=2[t(a−t)−D²]=ΔC。因此单调性三角余量与 PPA 的高度下降减锚移补偿余量相等，归一化比值为 1。单调性角约束可写为 D²≤t(a−t)，并给出 a²−t²≥s²+D² 的平方预算；正则性只限制 t 与 s 的允许关系。若只保留这些不等式而不固定同一目标直线和共同法向，四边长含相对开集，不能存在非平凡连续恒量。
- **Counterevidence / Scope**：目标集为一般曲线、两法向不平行、或 X、Y 异侧时，式中常数分别改变或失效。C395 的 t³/(YP1·P1P2)=L 含外加长度且含禁用锚距，只作为旧边界构造保存，不作为本轮答案。
- **Related Files**：[修订题面与证明](research/topics/common_structure/orthogonal_projection_four_point_invariant.md)。

<a id="c397"></a>
## C397-v1 · 非线性 RL--GMSR 补偿与固定 A 的线性边界

- **Status**：`derived-checked`。函数级递推、点态余量、完整残差下界反演及量词反例逐式重构；不认证外部新颖性。
- **Exact Statement / Objects / Domain / Quantifiers**：有限维普通 PPA，\(S\subseteq\operatorname{zer}F\) 非空闭，允许关系 \(\mathcal J(x)\subseteq J_{\lambda F}(x)\) 有输入 coverage。最近输入零锚满足非减模 \(\omega\)，完整残差 \(r_F(y)=\inf_{v\in F(y)}\|v\|\) 满足非减 GMSR gauge \(d(y,S)\le\psi(r_F(y))\)。
- **Function-level compensation**：令 \(B(t)=(t+\omega(t))/2\)、\(\Phi(t)=\psi(B(t)/\lambda)\)。若 \(\Phi\) 非减、\(\Phi^{\circ k}(t)\to0\)，且 \(\Theta(t)=\sum_{j\ge0}B(\Phi^{\circ j}(t))<\infty\) 并在零点趋零，则严格预算 \(\Theta(d(x^0,S))<\operatorname{dist}(x^0,X\setminus U)\) 给全部允许选择的无限续接、距离递推、有限长度及 \(S\cap U\) 中的极限。点态 \(\tau_{\mathrm{eff}}(t)=1-\Phi(t)/t\) 允许趋零。具体地，\(\tau_{\mathrm{eff}}(t)\ge c t^q\)、\(B(t)\le Ct^\alpha\)、\(\alpha>q\) 给 \(\Phi^{\circ j}(t)\le(t^{-q}+cqj)^{-1/q}\) 及有限尾势。标量等式递推在 \(\alpha\le q\) 时长度和发散。
- **A-boundary**：若固定 A 被改写为 \(d(y,S)\le\Phi(d(x,S))\)，令 \(u_\Phi(t)=\inf\{u\ge t:\Phi(u)\ge t\}\)。在完整图值可反推为近端输入的窗口内，必有 \(r_F(y)\ge[u_\Phi(d(y,S))-d(y,S)]/\lambda\)。固定 \(\Phi(t)=\kappa t\) 因而强制 \(d(y,S)\le\kappa\lambda r_F(y)/(1-\kappa)\)，即线性真残差次正则。非线性 \(\Phi(t)=t-ct^{1+q}\) 只给 \(r_F\gtrsim d^{1+q}\)，对应 Hölder gauge \(d\lesssim r_F^{1/(1+q)}\)。
- **Distinctions / Scope**：完整 GMSR、两变量 metric regularity、选定图值误差界和完整残差下界分别记录，不能互换。\(F(y)=\{y,y^3\}\) 只选 \(v=y\) 的分支可满足 selected-value A/B，但 \(r_F(y)=|y|^3\)，完整线性 GMSR 失败。固定 A 的线性强制须有完整图量词或短图值留域余量，不能从 B 单独推出，也不能升级为 metric regularity。完整正文见 [非线性模补偿](research/topics/common_structure/nonlinear_modulus_compensation.md)。

<a id="c398"></a>
## C398-v1 · 角度加权的仿射投影平衡与维数无关的 τ–L 收缩门

- **Status**：`derived-checked`。有限维欧氏空间中的仿射 Gram 恒等式、四边长度 Gram 缺陷、A+B 收缩估计和高维反例均已独立重构。公开先行性及其作为一般共同结构 M 的资格尚未审查。
- **Exact Statement / Objects / Domain**：若 M⊂Rⁿ 为非空仿射子空间，p₁=P_Mx、p₂=P_My，u=x−p₁、v=y−p₂，a=‖u‖、t=‖v‖、b=‖y−p₁‖、s=‖x−y‖，则 a²+b²−s²=2⟨u,v⟩。当 a,t>0 时，(a²+b²−s²)/(2at)=cosθ。只用四条长度可恢复的高维缺陷为 4a²t²−(a²+b²−s²)²=4‖u∧v‖²≥0。余维一同侧或共同法向射线时 cosθ=1，恢复 C396 的常数恒等式。余维至少二时该因子可变。
- **Dimension-free A+B theorem**：对任意非空闭 S、最近点 p₁∈P_S(x)，若同一窗口和量词下 s²+b²≤(1+2τ)a²、t=d(y,S)≤Ls，其中 a=d(x,S)、τ≥0、L≥0，则令 e=√(1+2τ)、β=(1+√(1+4τ))/2，有 t≤κ(τ,L)a，其中 κ(τ,L)=min{β,Lβ, Le/√(1+L²)}，L=0 时 t=0。A 同时给出 s≤βa。若 κ<1 且有 coverage、留域和闭目标条件，所有满足 A+B 的选择策略都有有限总步长并收敛。该推导只用三角不等式和 Hilbert 范数，故不依赖平面投影恒等式。
- **Parameter gate and regularity boundary**：κ<1 的后端门为 τ<T(L)，其中 T(L)=(1−L)/L²（0<L≤1/2），T(L)=1/(2L²)（L≥1/2）。若 B_L 对完整图值 v∈F(y) 成立且 s=λ‖v‖ 的输入覆盖完整，则它给出 d(y,S)≤λL r_F(y)，所以 GMSR 无需作为独立输入，但线性 B_L 也没有真正弱化线性正则性。只对选定轨道或选定图值时不能取下确界，F(y)={y,y³} 是反例。用 t≤ψ(s) 时必须改用非线性包络及其迭代/尾势门。
- **Counterevidence / Scope**：R³ 中的仿射目标可取 a=2、t=b=1、s=√3，满足 τ=0、L=1 的 A+B，但四边长度比为 1/2，故 C396 的常数 1 不能直接推广。对一般曲面还会出现弦—法向缺陷项，需 reach 或曲率误差预算。C398 认证的是仿射投影的真实角度平衡和维数无关的 A+B 后端门，尚未认证一般多值原算子的统一 M。
- **Evidence / Related Files**：[仿射投影与 A+B 证明](research/topics/common_structure/affine_projection_gram_compensation.md)、[C396 高维反例审查](research/audit/C396_COUNTEREXAMPLE_REVIEW_2026-11-20.md)、[C396 平面恒等式](research/topics/common_structure/orthogonal_projection_four_point_invariant.md)、[C397 非线性模补偿](research/topics/common_structure/nonlinear_modulus_compensation.md)。

<a id="c399"></a>
## C399-v1 · 输入距离幂次缺陷与 Hölder 真误差界的有限长度门

- **Status**：`derived-checked`。一步耗散、有限前缀续接及完整二维例逐式重构。外部优先性未判定。
- **Exact Statement / Objects / Domain / Quantifiers**：有限维欧氏普通 PPA，固定 \(\lambda>0\)，非空闭 \(S\subseteq\operatorname{zer}F\)，允许关系在 \(U\) 的统一小距离窗非空。每条允许边的某个最近输入零锚满足内积下界 \(-Md(x,S)^p\)，且输出满足 \(d(y,S)\le Kr_F(y)^q\)，取完整真残差，\(K>0,\ M\ge0,\ p>0,\ 1/2<q<1\)。若 \(M=0\)，或 \(p>2/q\)，或 \(p=2/q,\ 2M<\lambda^2K^{-2/q}\)，则小窗存在共同 \(C,\gamma>0\)，使 \(\|x-y\|\le C(d(x,S)^\alpha-d(y,S)^\alpha)\)、\(d(y,S)\le d(x,S)-\gamma d(x,S)^{1+\nu}\)，其中 \(\alpha=2-1/q,\ \nu=2/q-2\)。
- **Conclusion**：对满足 \(Cd_0^\alpha<d(x^0,U^c)\) 的同窗初值，所有允许轨道无限续接且留域，尾长 \(\le Cd_k^\alpha\)，\(d_k=O(k^{-1/\nu})\)，强收敛到 \(S\cap U\)，点误差 \(O(k^{-\alpha/\nu})\)。
- **Counterevidence / Scope**：临界常数等号及坏侧，或 \(p<2/q,\ M>0\)，存在全域单值近端的保半径反例。对 \(q=1/2\) 已有零内积、点收敛而无限长的原算子。\(q=3/4,\ p=3\) 的非单调实例没有线性误差界及 R 线性距离率。退化 PPPA 需独立转移和恢复。
- **Evidence / Dependencies / Related Files**：[证明、覆盖、实例及边界](research/canonical/dd2_power_defect_finite_length.md#dd2-power-defect)，C392 为保半径构造的先行内部证据。与 C309 及 C212 的关系见同页，[外部比较](research/LITERATURE.md#lit-alcantara-dd)。

- **S04.08 线性率边界补证**：[NR1、NR3–NR4](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-nonlinear-rate-acceptance)固定 Q/R 线性定义，以实际正距离比趋 1 推出根率 1；剪切及原 \(q=3/4,p=3\) 非单调例各有完整纤维、小窗覆盖与原 DD 数据认证的预设目标。有限长度与非 R 线性共存。固定图精确法向后继不冒充统一 DD 目标，多项式上界不被用作慢速下界。这是既有 C399 的证明和范围补证，不修改其量词或指数。

- **S04.09 显式速率补证**：[PR1–PR3](research/canonical/dd2_power_defect_finite_length.md#dd2-power-explicit-rates)固定预设 \(\varphi_\gamma\) 的原数据兼容门，保留有限前缀、零输入和严格位置预算，给全部允许选择的显式距离／点误差／尾长界。[PR4–PR7](research/canonical/dd2_power_defect_finite_length.md#dd2-sublinear-power-rates)核完整剪切的实际渐近常数与指数达到性；仅统一类的指数不能提高，固定图可更快。一般比较曲线及积分计步的附加条件见 [S04.09](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-variable-ratio-rate-acceptance)。既有 C399 的量词和端点范围未变。

- **S06.03 原半阶完整合同补证（实际终稿三席复核通过）**：[HE1–HE9](research/canonical/dd2_power_defect_finite_length.md#dd2-half-order-complete-example)固定本卡原反例 \(H=\mathbb R^2,\lambda=K=1,q=1/2,S=\{0\},\Phi=0,\psi=\sqrt\rho,U=V_\psi=H\)。从 \(a^2+a^4=t^2\) 排除全部额外半径，再直接代回 \(\mathcal J(x)=J_F(x)=\{(I-aQ)x/(1+a^2)\}\) 的唯一完整根，核 F/J 闭图、精确零集、每个完整输出残差 \(\rho=s=a^2\)、零驻定及任意距离 R 窗全输出覆盖不变。预设 \(\varphi=(a\mapsto\sqrt{a^2+a^4})^{-1}\) 先由原数据统一认证，本图同边达到。每个非零初值的 \(s_k\) 有 HE8 调和下界，且 \(t_k\sim k^{-1/2},s_k=\rho_k\sim k^{-1}\)、平方步和 \(t_0^2\)，故点趋0而实际长度无限；零初值例外明确。在R≤1核原组合时，F1/F2通过但F3的 \(4/t\) 发散，没有反驳原完整长度定理。此为原反例的精确范围与证明补充，不改 C399 正定理的指数域，也不把非负锚误作全对单调；C456 的同模好图身份保留。

- **S06.05 临界系数与实际坏侧支持（实际终稿三席复核通过）**：[CK1–CK8](research/canonical/dd2_power_defect_finite_length.md#dd2-critical-power-constants)核任意K、λ、0<q<1下的准确降距门 \(M<c^2/2\)，c=λK^(-1/q)。CK6对每个坏侧M用√(2M)给实际锚积恰为预算的连续完整保距旋转，给定K在严格坏侧不冒称最小；EB局部、完整F/J全域的区别明确。q≤1/2仍不能由好M保证全类有限长；本卡正定理的q>1/2不变。具体预设φγ的更细线由C430支持另记。
- **S06.TAIL 复核支持（七处实际合版三席终核通过）**：[TL1–TL6](research/canonical/dd2_power_defect_finite_length.md#dd2-power-tail-acceptance)重推原α、可核b/δ/R/C、完整真残差、实际同一步支付、原目标及零/覆盖/首出条件，区分充分常数和准确零端首项、各q端点。初始预算等号的严格支付加强另立C399-v2，不改本卡v1前件。

<a id="c399-v2"></a>
## C399-v2 · 显式凹幂尾常数与初始位置预算等号

- **Status**：`derived-checked`；三席先独立重构，再逐读七处实际TL正文、身份、图边、地图与四栏；初值域、径向零点和积分指数域等最后补行均已实读核准，无未关闭实质异议。C399-v1的严格预算版本保持不变。
- **Exact Statement / Objects / Domain / Quantifiers**：有限维欧氏H，λ,K>0、M≥0、p>0、1/2<q<1，闭非空S⊆zerF、开U、R₀>0。允许𝒥⊆JλF在U_(R₀)逐点非空；每条边含可能首出输出的完整真ρ及原signed下界受检：a≤Kρ^q、某同一最近输入锚内积≥Φ(t)≥−Mt^p，含零尺度，原幂模域[0,∞)。好门为M0，或p>2/q，或p=2/q且2M<c²，c=λK^(−1/q)。共同常数及小R独立于F、初值及选择。
- **Definitions / Explicit constants**：m=1/q、α=2−m∈(0,1)、ν=2m−2>0。取0<b<c、0<δ≤1，0<R≤R₀满足(b/c)^q+bR^(m−1)≤1及2Mt^(p−2m)≤(1−δ)b²于0<t≤R。M0可δ1，正M超临界按R缩，正M临界先b²>2M再δ≤1−2M/b²。P(t)=Ct^α，C=2/(αδb)，γ₀=δb²/2，η(t)=δb³t^(3m−2)/4。零处P=η=0。
- **Exact one-step conclusion**：全部正尺度边s≥bt^m、t²−a²≥δs²、a≤t−γ₀t^(1+ν)，且s+P(a)+η(t)≤P(t)。零输入驻定。先指定φγ=t−γt^(1+ν)时可取任意0<γ<γ*=c²/2−M*，M*=M于正临界、其余好支0；选择γ≤γ₀并缩γ(1+ν)R^ν≤1认证此原目标。其他原φ须另验，不以计算包络替换。
- **Local conclusion / Changed boundary**：对x⁰∈U_R且P(t₀)≤d(x⁰,Uᶜ)，全部允许轨道无限续接、留U_R、有限长且强趋S∩U。正初距每个含首边有限前缀长≤P(t₀)−P(t_N)−η(t₀)，共同严格余量先排首出边再调用覆盖，并保证极限在开U内；k≥1的后续位置预算至少P(t_k)+η(t₀)。实际尾L_k≤P(t_k)，点误差≤L_k，正t₀的距离≤(t₀^(−ν)+νγk)^(−1/ν)，终止及零初距另驻定处理。全部近端选择须𝒥=完整J，否则仅量化允许选择。
- **Dependencies / Evidence**：D01原近端、D04完整真残差；[TL1–TL3自足证明](research/canonical/dd2_power_defect_finite_length.md#dd2-power-tail-acceptance)以输入尺度下步、真实平方耗散、严格凹幂支付和有限前缀续接直接重推。原[FT12](research/topics/dd2/original_f_conditions.md#dd2-original-telescope)是严格支付处理预算等号的内部先例，不代替本证明。TL4的最佳零端首项和指数另由C470/C469/C472承担，不把本C称最优。
- **Counterevidence / Objections / Scope**：此版的非严格初始预算只授给明示TL常数/严格余量，不授任意非严格距离势或任意能支付的同形Ct^α；完整J≡0、U=(0,∞)、P=t或P_R=R^(1−α)t^α在等号时首步出界；准确W取等链截开半空间则有限点都留域而极限在边界。q端点和坏缺陷另有TL5完整反例；q>1的Ct^α被同图尾=t径向算子否定，不能误读为有限长失败。M0及强signed前件、原目标/完整图量词分别保持。解析证明，不以数值证据代替；未认定公开新颖性。

<a id="c400"></a>
## C400-v1 · 指定 A 的 DD2 反向缺陷与尖锐性

- **Status**：`derived-checked`。同尺度可行域、反演和真残差全图实现均可重构。公开优先性未判定。
- **Exact Statement / Objects / Domain / Quantifiers**：欧氏空间，固定 \(\lambda>0\)、闭非空 \(S\subseteq\operatorname{zer}F\)。每条允许近端边用一个最近输入锚，缺陷为 \(-D(t)\)、\(D\ge0,D(0)=0\)，输出线性真误差界 \(d(y,S)\le\ell r_F(y)\)。写 \(t=d(x,S)>0,L=\ell/\lambda\)。对目标 \(A(t)=rt<t\)，维数至少二的任意闭目标统一几何类的精确门为 \(r\ge L/\sqrt{1+L^2}\) 且 \(D(t)/t^2\le\Sigma_L(r)\)，公式 (2) 的两支随 \(L,r\) 比较。坏侧在该尺度由完整闭图、有全域根覆盖的算子实现。
- **Scope and evidence**：\(L\ge1/2\) 可用同一完整旋转关系实现任意连续允许目标 \(A\) 的每个小尺度；非减 \(A\) 的不可和迭代给无限长度。一般连续非减 \(\psi\) 的精确一步变分值及严格门见同文 (5)、(7)，严格增 \(\psi\) 的反演见 (8)。单尺度统一锐性不同于固定规则零集或整个动态轨道类的必要性。与 C285 的关系、二支切换、覆盖及旋转与逃逸反例见[正文](research/topics/dd2/core.md#dd2-reverse)。
- **S03.02 补证 / DD1 恢复范围**：[D1R1–D1R10](research/topics/dd2/dd1_recovery.md#dd1-uniform-recovery)在原一般 \(\Phi\) 的正尺度兼容下固定 \(\sigma_R\le\theta<T(L)\)，逐式恢复原两项因子与有符号步长根；非负副证书的额外根项在下降区不活动。原 \(\Phi\) 不被改为二次式。含零比例界使用 C442 的受检驻定，原负零值的根仍可为正；合法路径的原总长与尾长通过几何级数恢复，自动留域另有覆盖和位置预算。三席已独立复读实际源及教师稿 (7.1)/(7.2)，此为既有 C400 在明确合同内的推导补证，未改其定义域或声称固定图最优。
- **S03.03 补证 / 两支机制**：[D1G1–D1G7](research/topics/dd2/dd1_recovery.md#dd1-two-branch-mechanisms)保留同一输入锚距 \(h\)，在 \(r_0\le r\le1,a=rt\) 的范围从单调的最小平方代价推出目标分界 \(a/L=t+a\)。取等时能量支 \(h=a\)，严格步长支 \(h=s-t>a\)；C426 的凸线段表明换锚不要求非凸。分别核目标比例、固定 \(L\) 改 \(\sigma\)、临界 \(r=1\) 的三种分界及端点，纠正“不支配”等同“不可用”的旧解释。取等几何在至少二维的自由目标类，固定原图的最优性和完整局部锐性不由解释文字新增。三席已复读实际 D1G1–D1G7；仅增加机制证据，不另立重复命题。
- **S03.04 补证 / 全部最近点约束**：[D1N1–D1N6](research/topics/dd2/dd1_recovery.md#dd1-nearest-point-audit)在 \(t>0,L>0,r_0\le r\le1\) 的相应支内，逐式核教师稿临界原坐标和一般高度的六对距离、四组三角、交叉最近性及同锚能量。原外侧两点集不能直接凸化；内侧目标和二维固定射线另有对整个集合的投影证明。并列锚、直角和共线端点、正高度与零端、有限/线段的一维及射线的二维范围分别保留。目标扩大只由 D1N6 保距离，精确零集身份另核；这项三席复核不增加完整算子或动态的量词。
- **S03.05 补证 / 半点连续与结构**：[D1C1–D1C5](research/topics/dd2/dd1_recovery.md#dd1-critical-half-continuity)给 \(T(1/2)=2\)、左右导数 \(-12,-8\)，并在 \(t>0,a=t\) 的临界构形中核两组消失余量。固定严格预算、固定严格目标及临界 \(r=1\) 分开；目标有效域包含 \(r=1/\sqrt5\) 的单侧端点。二维自由目标有内侧紧凸段/单点的连续代表及精确 Hausdorff 距离，原外侧标签不被强迫合并。三席复读了实际推导，这仅补说明分段函数及见证几何，不新增固定原图或动态连续性结论。
- **S03.06 补证 / 严格门**：[D1S1–D1S11](research/topics/dd2/dd1_recovery.md#dd1-strict-critical-gate)核非严格临界只保证距离不增及双侧比例步长，固定严格目标的闭预算仍有效；每个 \(L\) 的完整旋转/闭图二周期排除放宽原类门。逐尺度严格、缩窗、距离/点/长度和固定图必要性分开；\(\operatorname{diag}(1,-3)\) 还显示各自准确的单项常数可在不同方向达到。此为既有 C400/C285 的边界与范围补证，不扩张所有受限类或新颖性结论。
- **S03.07 补证 / 整个自由几何类**：[D1F1–D1F9](research/topics/dd2/dd1_recovery.md#dd1-four-point-whole-class)核 \(t>0,L>0,\sigma\ge0\) 的准确归一化可行域、全部输出投影及三项精确最大值。每个分支和交界实际取等，连续严格增加给 \(\Sigma_L(r)\) 的闭门、任意超预算坏边及 \(T(L)\) 的临界锐性。自由闭凸类同值，一维或任意指定目标另核；全三项分界 \(\tau_L\) 不与仅比较两因子的旧 \(\sigma_*\) 混用。台账主句同时显写核心正文及本卡既有范围中的维数至少二限制；正向充分界仍可用于一维。只补几何证据，不省略完整局部算子或共同轨道量词。
- **S03.08 补证 / 完整局部类**：[D1O1–D1O12](research/topics/dd2/dd1_recovery.md#dd1-complete-local-sharpness)对同一非负轮廓实现全部单尺度几何数据，明确零输出和正距离输出的不同完整纤维。显式间隔的同图拼接保任意小不变窗及所有输出、位置/残差/使用图值帽；固定二次准确取等，任意轮廓剪预算只保坏侧。整窗共同因子的充要门排除额外帽，局部上极限门可由同一图攻击；动态必要性独立使用临界真实轨道。固定二次的同图每尺度射线实现另登 C443，不把新量词并入一般轮廓。[D1Q1–D1Q3 的两层合同](research/topics/dd2/dd1_recovery.md#dd1-sharpness-two-scope-contract)汇总每项假设、完整纤维和局部/轨道量词的实际证据，不另立重复 Claim。
- **S03.GATE 补证 / 原参数门的闭合交付**：[D1K1–D1K8](research/topics/dd2/dd1_recovery.md#dd1-final-calibrated-gate)将原协议、教师稿与 C285 的反射参数逐个对应，区分旧候选包络和准确值，合并 \(\sigma<T(L)\) 的原因子、步长、合法尾长与覆盖预算。临界及每个越界系数都有实际最小缺陷恰等于该 \(\sigma\) 的旋转／双向块，完整纤维与局部数值帽按新参数逐一核验；给定 \(\ell\) 在严格坏侧可仅是有效常数。这是既有严格门的证明与失败证据补全，不改 C400 的一般轮廓身份，不把类级必要性提升为固定图必要性。

- **S04.03 轨道边界补证**：[C447-B](research/topics/dd2/core.md#dd2-bounded-linear-trajectory)独立登记线性真误差界取等、闭仿射目标及连续完整单值近端下的有界非收敛轨道。其固定图实际目标和本组数据的自由包络分别计算，不把这项新反例并入 C400 原一般目标的量词。

- **S04.08 实际慢轨道与固定图范围**：[NR1–NR2](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-nonlinear-rate-acceptance)对匹配反向预算的 \(A=t/(1+t)\) 旋转给实际距离等式、根率 1 和调和实步；同一完整 DD 数据也容纳 \(F=I\) 的几何轨道。因此无统一目标比例不能转授为每个固定图无 R 线性率。本项不改变 C400 的统一类锐性，也不关闭另列的非绝对可和点收敛主问题。

- **S04.10 非幂次目标补证**：[NP1–NP3](research/topics/dd2/nonpower_rates.md#dd2-stretched-exponential-target)预设 \(A(t)=\exp[-\sqrt{\log^2(1/t)+1}]\)、\(R=e^{-2}\)，以原 \(L=1\) 预算取等，完整同胚近端给实际 \(t_k=\exp[-\sqrt{\log^2(1/t_0)+k}]\) 和有限非幂次尾长。实际根率为 1，却快于所有幂次；这是 C400 的具体已可实现曲线，不修改一般命题或宣称类尾常数最优。

<a id="c401"></a>
## C401-v1 · 一般函数误差界的积分长度势

- **Status**：`derived-checked`。根据同一步能量与单调逆函数的积分比较推导。
- **Exact Statement / Objects / Domain / Quantifiers**：保留 C400 最近输入锚与覆盖于 \(U_R\) 的允许关系，输出真误差界由连续非减 \(\psi\)、\(\psi(0)=0\) 给定。令 \(\eta(s)=\psi(s/\lambda),\ \chi=(I+\eta)^{-1}\)。若 \(2D(t)\le(1-\delta)\chi(t)^2\) 于 \(0<t\le R\)，\(0<\delta\le1\)，且 \(\Theta(R)=\int_0^R u/\chi(u)\,du<\infty\)，则每一步 \(t^2-a^2\ge\delta s^2\) 且 \(s\le(2/\delta)[\Theta(t)-\Theta(a)]\)。
- **Conclusion / Scope**：初值严格预算 \((2/\delta)\Theta(t_0)<d(x^0,U^c)\) 保全部允许轨道有限长度、留域及收敛至 \(S\cap U\)，尾长 \(\le(2/\delta)\Theta(t_k)\)。幂次恢复 C399 的严格临界常数。耗散条件为充分条件。线性误差界临界区另有 C400 的曲线尾和门。见[证明与实例](research/topics/dd2/core.md#dd2-general-gauge)。

<a id="c402"></a>
## C402-v1 · 方向相关的变松弛与一般长度势

- **Status**：`derived-checked`。能量、局部续接、速率与边界轨道均有自足推导。
- **Exact Statement / Objects / Domain / Quantifiers**：Hilbert 空间的允许边 \(q\in\mathcal F(z)\) 以最近或近似最近零锚控制 \(\langle q,z-p\rangle\ge\langle q,Vq\rangle-D(t)\)，\(V\succeq\eta I>0\)。置 \(s=\|q\|\)、\(\beta\le\langle q,Vq\rangle/s^2\)、\(a=d(z-q,S)\le\psi(s)\)、\(\chi=(I+\psi)^{-1}\)。允许 \(\alpha>0,\ 2\beta-\alpha\ge g(t)>0\) 且 \(\mu(t)=g(t)-2D(t)/\chi(t)^2>0\)。若 \(2t/(\mu(t)\chi(t))\) 有非增可积上包络，则其积分势之差控制实际 \(\alpha s\)，覆盖与初值严格预算给统一续接和尾长。再加累积松弛发散及 \(\mu\) 远离零的窗有正下界，识别极限入闭目标。
- **Mechanism / Boundaries**：\(\alpha=2\beta-\|q\|^\kappa\) 的小窗 Hölder 子类有锐长度阈值 \(\kappa<2\vartheta-1\)。最近锚只控制距离；对每个固定锚再有统一可和误差时得到 quasi-Fejér、平方和及条件性的弱收敛和强收敛。最佳平方残差及加权残差向量平均的 \(O(1/N)\) 所用条件和结论不同。取原文 \(U\succeq0\) 与零误差回收 Proposition 3.1 的公式。证明、完整反例及外部先行范围见[正文](research/topics/dd2/relaxation.md#dd2-adaptive-length)。

- **S04.03 最近锚边界补证**：[C447-A](research/topics/dd2/relaxation.md#dd2-bounded-circular-ppa)把已有有界圆周机制完整写回普通 PPA，并核全域半阶真误差界、正锚可选下界及平方步和；独立登记新身份，不更改 C402 的方向图、全锚和长度假设。

- **S04.05 实际量复核**：[渐近正则验收](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-asymptotic-regularity-acceptance)保本卡 \(s=\|q\|\) 的定义，另记实际松弛步 \(h=\alpha s\)。同一加权平方和控制方向和实际更新的权重分别为 \(\alpha\mu\) 与 \(\mu/\alpha\)；未吸收式还保非负 \(\alpha(2\beta-\alpha)\) 及可和缺陷/误差。级数层面的普适条件不提升为固定图必要性，近两端完整原图也不被误作普通 \(\alpha=1\) 的反例。

<a id="c403"></a>
## C403-v1 · 输入与输出真误差界的精确联合几何

- **Status**：`derived-checked`。等价剪切、平面上下端和全图线性例已核。公开优先性未判定。
- **Exact Statement / Objects / Domain / Quantifiers**：同一闭零集的 \(\mathcal F,G=(\mathcal F^{-1}-I)^{-1}\)，最近输入锚下 \(\langle q,z-p\rangle\ge\beta\|q\|^2-D(t)\)，\(\beta>0\)。可独立启用输入真误差界 \(h\) 和输出真误差界 \(\psi\)。局部完整图误差界双向传递为原模加恒等项。给定 \(t,\|q\|,a=d(z-q,S)\) 时，正文 (3)–(7) 精确刻画更新距离 \(r=d(z-\alpha q,S)\) 的平面可行域，(8) 对同一步残差联合优化。过松弛中有额外输出锚根式，严格门可优于简单三角估计。
- **Evidence / Scope**：\(\alpha=\beta=1\) 的线性联合因子 (10) 在全部可行参数由完整闭图实现。一般非线性和任意松弛的完整算子实现目前有额外覆盖条件，几何最优性不依赖这些条件。净耗散可结合任一侧的位移下界积分得到尾势。与 Proposition 3.4 的比较、右连续与残差帽见[正文](research/topics/dd2/dual_eb.md#dd2-dual-envelope)。

<a id="c404"></a>
## C404-v1 · 退化 PPPA 的全纤维真误差界与物理恢复

- **Status**：`derived-checked`。约化条件、核方向和物理恢复均注明作用域。
- **Exact Statement / Objects / Domain / Quantifiers**：实 Hilbert 空间，非零有闭值域的 \(P=CC^*\)、\(G=(C^*A^{-1}C)^{-1}\)、全范围受限图 \(A_{\mathcal R}\)。原 \(P\)-最近锚内积与约化同一锚精确恒等。\(r_G(w)=\inf_{C^*y=w,a\in A_{\mathcal R}(y)}\|C^{-1}a\|\)。原范数下的局部一般真误差界，经足够近的完整残差 lift 传为 \(\|C\|\psi(\|C\|\cdot)\)；\(P\)-距离入口省前置因子；输入模再加恒等。
- **Conclusion / Boundaries**：对已收敛的约化轨道，闭目标可直接负责投影识别。有界物理影子与零值 demiclosedness 给同一零纤维上的聚点，唯一纤维给弱收敛，有限维同条件给强收敛。局部锚定恢复传点率，沿边的二点恢复传物理长度。有限维近输入低残差的全 lift 也可由局部有界、零值外半连续和唯一纤维取得。非闭投影目标、非唯一纤维、弱而非强、强而无限长及原误差界逆向均有完整反例。
- **Evidence / Related Files**：[全纤维传递、恢复证明和反例](research/topics/dd2/pppa_recovery.md#dd2-pppa-gauges)。集合值约化式及原二次恢复条件定位 Alcantara v1 第 4 节。与 C402 的方向版本合用仍须逐模型核其约化输入条件。
- **S04.07 目标层复核**：[指定目标验收](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-target-identification-acceptance)明确非闭投影例不属 core E0 的闭目标版本；双影子例取 \(S^*=\{(0,1)\}\) 并始终选负核分支，投影仍归 \(C^*S^*=C^*Z\)，物理极限却不在指定 \(S^*\)。这只特化原完整图的选择，不改变本卡恢复定理的原假设。

<a id="c405"></a>
## C405-v1 · 分量误差界、非零位置模与 CP／DR 物理长度

- **Status**：`derived-checked`。固定松弛的分量定理、具体完整图和长度端点已核。其他分裂仅指正文给定的固定步辅助模型。
- **Exact Statement / Objects / Domain / Quantifiers**：有限维 CP 的 \(T(u,v)=(Au+L^*v,B^{-1}v-Lu)\) 与 \(\gamma\tau\|L\|^2\le1\) 的完整近端更新，\(\alpha=1\)，允许退化。若两个分量完整预解式全域单值 Lipschitz，\(B\) 全域 Lipschitz，原始复合 \(A+L^*B(L\cdot)\) 有同目标的局部真 Hölder 界，分量零锚缺陷按正文 (S4) 控制，则其 \(p,\theta\) 及临界常数门给约化、物理影子与物理迭代有限长。块半单调模给保留非零 \(U\) 的充分完成平方公式 (S10)。
- **Evidence / Boundaries**：完整非单调 CP 与实际 DR 子类有非零 \(U\)、\(t_k\sim4/k^2\) 及线性真误差界失效。仅有全零锚统一恢复时，\(\theta>2/3\) 的点锚长度传递门在正文假设类内尖锐，临界 DR 反例满足原文 Theorem 5.1 全图假设及值域真 Hölder 界却有无限物理长度。更一般算子、非固定松弛的物理长度及分布式条件仍分开证明。[应用、模公式与反例](research/topics/dd2/splitting.md#dd2-splitting-component)。

<a id="c406"></a>
## C406-v1 · 有真图见证的非精确 DD2

- **Status**：`derived-checked`。受扰图输入、长度势、留域、误差时序和反例可独立复核。
- **Exact Statement / Objects / Domain / Quantifiers**：接受实际步 \(x^+=y\) 且 \(x+e=y+\lambda w,\ w\in F(y)\)，必须属于同一受检允许图。精确凹势下 \(\sum\Theta(\|e_k\|)<\infty\) 和有限前缀严格预算足以给真实有限长与闭目标极限。C401 积分势有可积凹上包络。若真实平方耗散为 \(\tau^2-a^2\ge\beta s^2\)，可用可检验准则 \(\|e\|\le\theta\beta s^2/[s+2\psi(s/\lambda)]\)，\(0\le\theta<1\)。在 C399 幂次类，绝对误差幂指数 \(2-1/q\)、线性相对系数的可和指数 \(1/(1-q)\) 与相对残差的严格常数门均有完整原图反例。
- **Conclusion / Scope**：欧氏绝对误差可和一般不能保证真实长度或点收敛，且单轨道 \(\|e_k\|/s_k\to0\) 也可失败。附加累计欧氏误差尾条件时保留精确幂次点率。退化 PPPA 的相邻 shadow 控制仍是独立假设。不能将同点真图证书泛化为任意扩大算子或任意近似图。见[证明及误差边界](research/topics/dd2/inexact.md#dd2-inexact-absolute)。

<a id="c407"></a>
## C407-v1 · 方向自适应松弛的可计算分离与 Hölder 同时临界门

- **Status**：`derived-checked`。逐边平方展开、方向下界与缺陷吸收的分离，Hölder 近上限端点，以及最近锚／全锚／零聚点的量词区分均已重构。该 Claim 不宣称外部先行性。
- **Exact Statement / Objects / Domain / Quantifiers**：在 C402 的 Hilbert 空间设置中，\(\rho_V(q)=\langle q,Vq\rangle/\|q\|^2\)，\(\chi=(I+\psi)^{-1}\)，\(\omega_D(t)=D(t)/\chi(t)^2\)。给定松弛 \(\alpha_k\) 和预留净余量 \(\mu_{\rm req,k}\)，逐边可认证的最小方向下界为 \(\beta_{\min,k}=\alpha_k/2+\omega_D(t_k)+\mu_{\rm req,k}/2\)。等价地，给定方向下界时必须有 \(\alpha_k<2(\underline\beta_k-\omega_D(t_k))\)。方向商、缺陷吸收和 \(\alpha_k\) 是三个独立观察量。精确最近锚可把模型缺陷换成逐边缺陷，但不能产生全允许边的统一缺陷函数。
- **Hölder boundary**：若 \(\psi(s)=Ks^\vartheta\)、\(1/2<\vartheta<1\)、方向余量 \(\gamma(t)\ge c_\gamma\chi(t)^\kappa\)，而 \(D(t)\le Ct^p\)，则同阶 \(p=(2+\kappa)/\vartheta\) 的严格净耗散门为 \(2C<c_\gamma K^{-(2+\kappa)/\vartheta}\)。在输出模达到的 sharp 子类中，近上限规则的实际长度阈值是 \(\kappa<2\vartheta-1\)。\(\kappa=2\vartheta-1\) 给调和级数长度，仍可有距离趋零。等号常数由平面连续单值完整图构造达到，半径可以保持不降。
- **Anchor and cluster scope**：最近锚只给标量距离、留域和在累积松弛及远离零正余量条件下的 \(t_k\to0\)。全锚条件对每个 \(w\in S\) 给 Fejér／准 Fejér 和 Opial 型零点识别，但误差尾、弱闭性或 demiclosedness 仍须单列。有限维有界最近锚轨道的聚点落入闭 \(S\)，最近锚自身不能给唯一聚点或点收敛。最近锚的连续单值漂移例 \(G(u,v)=(-v^2,v^3)\) 使 \(t_k\to0\) 而切向坐标发散。
- **Counterevidence / Boundaries**：\(\alpha_k<2\beta_k\) 与 \(\sum\alpha_k=\infty\) 单独不足。\(F=I\)、\(\alpha_k=2-2^{-k-2}\) 的轨道保持正距离。等号 \(\alpha=2\beta\) 可取 \(z^+=-z\)。这些例子排除把逐步严格门或松弛累积直接升级为零聚点识别。
- **Evidence / Related Files**：[完整审计和证明](research/topics/dd2/adaptive_parameter_audit.md)、[C402 方向松弛正文](research/topics/dd2/relaxation.md#dd2-adaptive-length)。

<a id="c408"></a>
## C408-v1 · 完整图覆盖与原始—对偶矩阵门

- **Status**：`derived-checked`。近极小完整图值的 lift 证明、只选单支的反例、块完成平方及 Schur 补可计算门已逐式核对。结论只适用于写明的覆盖、工作窗和完整真残差量词，不宣称对任意近似扩大算子自动成立。
- **Exact Statement / Objects / Domain / Quantifiers**：在有限维 Hilbert 空间、闭目标 (S)、允许边集 \(\mathscr E\) 和连续非减输出模 \(\psi\) 下，若每个近极小 (q\in G(y)) 的输入 (x=y+q) 落在工作窗并属于 \(\mathscr E\)，且该边满足 (d(y,S)\le\psi(\|q\|))，则完整真残差 (r_G(y)=\inf_{q\in G(y)}\|q\|) 满足 (d(y,S)\le\psi(r_G(y)))。若只选一支，\(G(y)=\{y,y^3\}\) 给出线性选定支而 \(r_G(y)=|y|^3\)，所以完整界失败。
- **Matrix gate**：若原始—对偶块满足 \(\langle d,y\rangle\ge\langle d,Md\rangle+\langle y-\mathcal Kd,N(y-\mathcal Kd)\rangle\)，则任意 \(W\succ0\) 给出 \(V=N-W\)、\(U=M+\mathcal K^*(N-NW^{-1}N)\mathcal K\) 及精确平方余量。对退化预条件 \(P=CC^*\)，\(U+\sigma P\succeq0\) 与 \(C^*VC\succeq\eta I\)、\(\eta>-1/2\)，接上实际锚缺陷即可得到 DD2 正耗散。选择 \(W,\sigma,\eta\) 的有限维门等价于 Schur 补 LMI，因此可逐实例认证。
- **Scope / Objections**：近极小 lift 是存在量词，不能给允许任意坏图值的算法提供全轨道结论；P2-A-3 的闭图反例表明，即使坏的近极小值落在输入窗内，若允许关系排除它，完整真残差界仍会失败。只知道 \(U\succeq-\sigma P\) 时负位置项可能是二阶距离量，仍须额外吸收。最优 LMI 值和一般非线性、非分离分裂的统一性留作开放扩展。
- **Evidence / Related Files**：[P2 覆盖与矩阵审计](research/audit/DD2_PRO_COMPLETION_2026-11-20.md#dd2-pro-coverage)、[矩阵门](research/audit/DD2_PRO_COMPLETION_2026-11-20.md#dd2-pro-matrix)、[DD2 双误差界](research/topics/dd2/dual_eb.md#dd2-dual-envelope)、[CP/DR 分量证书](research/topics/dd2/splitting.md#dd2-splitting-component)。



<a id="c412"></a>
## C412-v1 - 一般势扰动债务、物理二点恢复与分布式固定步证书

- **Status**：`derived-checked`（比较级势预算、二点恢复和固定网络前向—后向能量）；算子类的普遍必要性和异步/变图扩展仍为 open。
- **Exact Statement / Objects / Domain / Quantifiers**：若未扰动图边满足 \(s_k\le C[\Theta(\tau_k)-\Theta(a_k)]\)，输入扰动为 \(\eta_k\)，实际步满足 \(|\ell_k-s_k|\le\eta_k\)，且 \(\tau_k\le r_k+\eta_k\)、\(a_k=r_{k+1}\)，则
  \[
  \ell_k\le C[\Theta(r_k)-\Theta(r_{k+1})]+C\Delta_\Theta(r_k,\eta_k)+\eta_k,
  \quad \Delta_\Theta(r,\eta)=\Theta(r+\eta)-\Theta(r).
  \]
  \(\sum_k(\Delta_\Theta+\eta_k)<\infty\) 加有限前缀留域预算，给受扰轨道的长度和点识别；仅 \(\sum\Delta_\Theta<\infty\) 对一般连续势不足。一点恢复 \(\|h(z)-x_*\|\le K\omega(d(z,S))\) 不给物理长度；二点模 \(\|h(z)-h(z')\|\le K\omega(\|z-z'\|)\) 与 \(\sum\omega(\|\Delta z_k\|)<\infty\) 给物理有限长度。
- **Network sub-class**：有限连通无向图、\(P=\operatorname{diag}(\tau_i^{-1}I)+\rho\mathsf L\otimes I\succ0\)、\(A_{\rm net}=\operatorname{diag}(A_i)+N_{\mathcal C}\) 最大单调、\(B_{\rm net}\) 在 \(P\)-度量中 \(\kappa\)-cocoercive 时，固定 \(0<\lambda<2\kappa\) 的预条件前向—后向步满足 (P20) 的平方配方；内层网络误差须按 C406 另行可和控制。
- **Evidence / Scope**：完整推导和通信边界见 [P3 审计主文](research/audit/DD2_PRO_COMPLETION_2026-11-20.md#dd2-pro-theta) 与 [独立复核](research/audit/DD2_P3_REVIEW_2026-11-21.md)。这是一组带明确拓扑和图闭性前件的可验证子类，不是一般分布式非单调算法的统一结论。

<a id="c410"></a>
## C410-v1 - DD2 与既有比较曲线、半单调 PPA 和 Hölder PPA 的先行性边界

- **Status**：`derived-checked`（文献公式和项目内换参已逐式核对）；全球优先性仍为 open，因为未穷尽所有后续版本和非英文来源。
- **Exact Statement / Objects / Domain / Quantifiers**：Lauster–Luke 2021 式 (18)–(19)、Theorem 16(b)、Lemma 17、Corollary 19 已给固定点单值自映射的可和比较曲线、输入步残差误差界、almost-firm 能量和有限长度；Alcantara v1 Proposition 3.4/Remark 3.5 在全锚全图值量词下给 DD1 两个平方因子；Li–Mordukhovich 2012 Theorem 7.2–7.3 给极大单调完整图的 Hölder PPA 距离率，\(q>1/2\) 的有限长度可由其递推作 dyadic 推论。
- **Project boundary**：DD2 的 \(A(t)<t\) 可连续但不必满足比较迭代可和，允许关系可为近端图子关系，缺陷是每边最近输入锚的函数 \(D(t)\)，输出界使用完整真残差 infimum；C400 的反向缺陷充要门、低 \(L\) 步长支的同一闭图达到性和一般函数缺陷因此不能直接归入上述定理。
- **Paper wording**：主文承认这些重合与 \(q>1/2\) 的经典端点，不使用“首次提出一般比较曲线/首次证明 Hölder PPA 有限长度”等表述；保留 DD2 的新增范围为明确量词下的反向几何预算、两支达到性和缺陷/允许关系/物理恢复的分离。完整逐式审计见 [P0 报告](research/audit/DD2_P0_PRIOR_ART_2026-11-21.md)。

<a id="c411"></a>
## C411-v1 - 低 \(L\) 步长支的固定闭图动力学范围

- **Status**：`candidate`。L1–L5 的一维离散锚链、完整闭图、真残差取等、局部孤立例和仿射单步障碍，以及 L6a 的局部锥/多面体闭凸收敛锚障碍已逐式核对；一般弯曲闭凸集的可和/非可和链仍因原稿法锥符号缺口保持 open。
- **Exact Statement / Objects / Domain / Quantifiers**：固定 \(0<L<1/2\)，\(\rho_L=L/(1-L)\)。若一列 \(t_{k+1}=A(t_k)\) 满足 \(r_k=t_{k+1}/t_k\in(\rho_L,1)\)，在 \(\mathbb R\) 中取 \(s_k=t_{k+1}/L\)、\(x_{k+1}=x_k-s_k\)、\(p_k=x_k-t_k\)，并取 \(S=\{p_k\}\) 及可和情形的唯一极限点，则 \(S\) 闭，\(d(x_k,S)=t_k\)，每步输入/输出最近锚分别为 \(p_k,p_{k+1}\)，且步长支和 \(D(t_k)=t_k^2r_k(r_k-L)/L^2\) 同时取等。把投影关系与边 \(x_k\mapsto x_{k+1}\) 合并，得到固定的全域非空闭图 \(J\)，其反演 \(F=(J^{-1}-I)/\lambda\) 满足 \(\operatorname{zer}F=S\) 和 \(d(x_{k+1},S)=\lambda Lr_F(x_{k+1})\)。
- **Sharp example and boundaries**：\(A(t)=t/(1+t)\) 在 \(t_0<(1/\rho_L)-1\) 时给出局部孤立离散闭零集、\(t_k\downarrow0\) 和 \(\sum s_k=\infty\)。任何局部孤立零集只排除总长可和的步长支链；闭仿射集连一条 \(a<b\) 的步长支边都不能有。L6a 排除了局部锥、特别是多面体闭凸集的收敛锚链；一般弯曲闭凸集的可和/非可和链仍保持 open，不能把未闭的法锥符号论证写成定理。
- **Evidence / Related Files**：[低 \(L\) 固定图证明](research/topics/dd2/lowL_dynamic_sharpness.md)、[DD2 反向定理](research/topics/dd2/core.md#dd2-reverse)。
- **后续审查**：[C413](#c413) 关闭有限维一般闭凸集上的收敛锚与可和链义务。锚不收敛的链仍待分类。

<a id="c413"></a>
## C413-v1 · 有限维闭凸目标排除低参数严格步长支的收敛锚链

- **Status**：`derived-checked`（相对法锥、锚改变、有限维紧性和两支交界逐项检查）。
- **Exact Statement / Objects / Domain / Quantifiers**：任取有限维实欧氏空间 \(H\)、非空闭凸 \(S\subset H\)、序列 \((x_k)\)，记 \(p_k=P_Sx_k\)。若从某步起每步有正数 \(t_k,a_k,b_k\) 与单位向量 \(e_k,e'_k\) 满足 \(x_k=p_k+t_ke_k\)、\(x_{k+1}=p_k-b_ke_k=p_{k+1}+a_ke'_k\)、\(b_k>a_k\)，则 \(p_k\) 不收敛，且 \(\sum_k\|x_{k+1}-x_k\|=\infty\)。覆盖严格低 \(L\) 步长支逐步取等，不对给定算子另加假设。
- **Dependencies / Evidence**：C400 的步长支与 C411 的等号几何给出假设中的反射构形。相对外法锥是闭图尖锥。在候选极限点法锥的单位截面凸包取最小范数点，得到同时位于法锥且对其单位方向一致为正的支撑方向。紧性将严格符号传到邻近锚，迫使有符号支撑差严格递减而不能趋零。[完整证明及边界检查](research/topics/dd2/lowL_dynamic_sharpness.md#dd2-low-l-convex)。
- **Counterevidence / Scope**：若 \(b_k=a_k\)，单点闭凸目标在两支交界即可给出可和链。对无限维空间或锚不收敛的闭凸轨道，本命题没有分类。旧法锥取向反驳见 [F143](FAILED_ROUTES.md#f143)。
<a id="c414"></a>
## C414-v1 - 一般符号缺陷的精确一步包络与正部公式边界

- **Status**：`derived-checked`（自由二维两锚闭目标几何）；任务书把 D=[-Phi]_+ 对任意符号 Phi 称为精确最优的版本为 `invalid`。
- **Exact Statement / Objects / Domain / Quantifiers**: 有限维欧氏空间维数至少 2，S 非空闭且输入最近点 p 属于 P_S(x) 存在；t=d(x,S)>0、s=norm(x-y)、a=d(y,S)。每条允许边满足 inner(x-y,y-p) >= Phi(t) 且 a <= eta(s)。令 E=t^2-2 Phi(t)。若 Phi(t)<=t^2/4，则可行步长区间为 I=[max(0,(t-sqrt(t^2-4 Phi(t)))/2),(t+sqrt(t^2-4 Phi(t)))/2]；否则 I 为空。限制 s 满足 (t-s)_+ <= min(eta(s), t+s, sqrt(E-s^2))。若 eta 连续，合法输出距离的精确自由几何上确界是这个紧可行集上的最大值。
- **Proof / Conclusion**: 平方展开给 b^2 <= E-s^2，三角给 b >= abs(t-s)，从而 s^2-t s+Phi <= 0；输出三角和 gauge 给可行集。取 b=max(a,abs(t-s)) 的二维三角形，并在输出点背离输入的射线上放第二个锚，得到 p 仍为输入最近锚且输出距离恰为 a，故自由两锚类取等。 [四点合同和 G1–G6 坐标复核](research/canonical/dd2_general_phi_exact.md#dd2-four-point-geometry) 显式对应两处最近性、全部四个三角和同锚能量，核零位移、零输出、共线和锚重合；本次补全同一命题的证明，不改变 C414-v1 的对象或结论。
- **Boundary / Counterevidence**: Phi<=0 时 I=[0,(t+sqrt(t^2+4D))/2]，恢复旧 DD2 包络。若 Phi>0，正部 D=[-Phi]_+ 丢掉下根和能量余量；t=1、Phi=1/8、eta(s)=s 时精确值 sqrt(3/8)，正部式给 1/sqrt(2)，故不能称 sharp。
- **Dependencies / Related Files**: [精确定理与证明](research/canonical/dd2_general_phi_exact.md)、[§1-§3 逐题审计](research/audit/FINAL_PROTOCOL_S1_S3_2026-11-21.md)、[C400 负缺陷版本](research/topics/dd2/core.md#dd2-reverse)。固定凸或仿射目标、固定连续单值图、无限维最近点和轨道级反向必要性另需条件。

后续 [C426](#c426) 在同一正尺度和维数合同下证明自由闭凸目标及固定射线保持全部单边标量，[C427](#c427) 则刻画自由仿射目标的准确附加条件。它们是另立的目标结构结果，不改变本命题身份。

<a id="c415"></a>
## C415-v1 - q 不小于 1 的次临界幂次固定闭图失败链

- **Status**：`derived-checked`；当 M>0 且 p<2/q、q>=1 时为 `Refuted`（无条件有限长度或距离收敛命题）。临界常数由 C285（q=1）及 C416（q>1）裁决。
- **Exact Statement / Objects / Domain / Quantifiers**：取有限维 R²、lambda>0、h=K/lambda^q、c>=h^(-1/q)，足够小 t>0，L=c t^(1/q)，t<L/2。令 S={k L e1:k 属于 Z}，x_k=k L e1+t e2。令 J(u) 包含 P_S(u)，并在每个 x_k 额外包含 x_(k+1)；定义 F=(J^(-1)-I)/lambda。则 S 闭、J 全域非空、图闭且 zer F=S。
- **Proof / Conclusion**：投影边输出在 S，缺陷为零；特殊边 x_k 到 x_(k+1) 的输入最近锚 p_k 满足内积=-L²，输出距离为 t。由于 x_(k+1) 不在 S，投影边不会以它为输出，额外边的唯一前驱是 x_k；故由 F(v)=(J^(-1)(v)-v)/lambda 得完整真残差为 L/lambda。因为 p<2/q，缩小 t 后 L²=c² t^(2/q) <= M t^p；因为 c>=lambda K^(-1/q)，有 t <= K(L/lambda)^q。故同一完整闭图满足 DD2 的所有边量词，却存在 d(x_(k+1),S)=t 的不下降轨道。
- **Boundary / Scope**：本构造只裁决 M>0 的 p<2/q 失败侧。q=1 时应选 c>2 以满足 t<L/2。M=0 和临界幂次的结论见 C416 及 C285。
- **Evidence / Related Files**：[§4–§8 幂次审计](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#q-greater-one-subcritical)、[失败路线 F145](FAILED_ROUTES.md#f145)、[C400 一步几何](research/topics/dd2/core.md#dd2-reverse)。

<a id="c416"></a>
## C416-v1 · q 大于 1 的幂次缺陷锐常数与完整闭图临界二周期

- **Status**：`derived-checked`。一步严格下降门在自由闭目标类中锐，临界失败由一个完整闭图的任意小初值见证。
- **Exact Statement / Objects / Domain / Quantifiers**：沿用 C399 的普通 PPA 局部非空允许图、每边一个最近输入锚和输出真残差界，取 \(q>1\)，\(c=\lambda K^{-1/q}\)，\(u=c t^{1/q}>2t\)。在自由闭目标类上，所有满足该尺度缺陷预算 \(D\ge0\) 的边有 \(d(y,S)<t\) 当且仅当 \(D<u(u-t)\)。对 \(D(t)=Mt^p\)，该门在共同小窗成立当且仅当 \(M=0\)、\(p>2/q\) 或 \(p=2/q\) 且 \(M<c^2\)。严格侧一致收缩，并在正文的初值长度预算下保证所有选择续接、留域、有限长和点收敛。
- **Evidence / Dependencies**：最近锚和 Cauchy–Schwarz 给 \(s^2-ts\le D\)，实际输出给 \(a\le K(s/\lambda)^q\)。两锚共线二周期同时达到最小不下降缺陷和真残差，缩放平移后并入全域投影图，覆盖任意小尺度且保持闭图。[完整理论及取等](research/canonical/dd2_power_defect_finite_length.md#dd2-superlinear-power)。
- **Boundary / Related Files**：仅保留平方能量会给较弱的临界条件 \(2M<c^2\)。本构造允许多值预解式及非凸闭目标；连续单值和指定闭凸目标的锐性另验；固定闭仿射零线在q>1的临界及次临界坏侧另有[C466](#c466)，不改变本卡的自由闭目标身份。见 [F145](FAILED_ROUTES.md#f145)、[§6 审计](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#q-greater-one-subcritical)。

- **S06.01 机制补证（实际终稿三席复核通过；原定理身份不变）**：[PM1–PM8](research/canonical/dd2_power_defect_finite_length.md#dd2-power-regime-mechanisms)把坏输出的必要步尺度 \(u=\lambda K^{-1/q}t^{1/q}\) 与默认和函数逆下界分开，统一两支 \(D_{\rm crit}=\max\{u^2/2,u(u-t)\}\)；准确性仍属自由闭目标且规定Φ=−D≤0的类。非临界好支的 \(\beta=\min\{1,p/2\}\)（M=0另取1）给距离充分幂阶 \(q\beta>1\)，结合输出真残差和实际步尾可独立推出点误差的同一充分Q阶，不宣称最优。
- **好临界非超线性见证 PM4-v1（实际终稿三席复核通过）**：任意 \(q>1,K,\lambda>0,0<M<c^2,p=2/q\)，取 \(r=hM^{q/2}\in(0,1)\) 和预设 \(\kappa\in(r,1)\)；在已由同一幂数据认证 \(\varphi=\kappa t\) 的小窗内，[PM9–PM12](research/canonical/dd2_power_defect_finite_length.md#dd2-superlinear-critical-linear-chain)给实线紧目标 \(S=\{x_k+t_k\}\cup\{x_\infty\}\)、完整闭图 \(J=P_S+\{x_k\to x_{k+1}\}\)、\(F=(J^{-1}-I)/\lambda\)，其中 \(t_k=r^kt_0,s_k=\sqrt M\,t_k^{1/q}\)。全部近端覆盖、零集精确、每条图边保原真误差界和缺陷，全部轨道有限长。所有非终止轨道均为该链的某个后缀，具有距离比 r、点误差比 \(r^{1/q}\) 及准确尾 \(\sqrt M\,t_k^{1/q}/(1-r^{1/q})\)。源中核全部最近锚、完整纤维和闭性；反驳“q>1好侧一律超线性”，不把其图级 \(a=rt\) 冒称原预算的统一目标，也不声明固定凸目标或连续单值预解式的必要性。

- **S06.05 等系数和位置窗补证（实际终稿三席复核通过）**：[公式CK2–CK3与CK-B](research/canonical/dd2_power_defect_finite_length.md#dd2-critical-power-constants)核M=c²时预算比准确尺度门多 \(ct^{1+1/q}>0\)，不保证全类不增，原二周期见证则另保不变距窗。全部旧锚与第N+1块锚的中点下界45d_N/64，给完整投影和特殊输出在 \(U_N=(-2d_N/3,2d_N/3)\) 内不变；可嵌入任意有限维轴线与对应开球。F允许空值的范围明确，不转授全定义连续原图/唯一近端/指定凸目标。C416主身份不变；预设κ的精确常数见C430补证。
- **S06.CRITICAL 支持（三席实际终核通过）**：[CT1–CT5](research/canonical/dd2_power_defect_finite_length.md#dd2-power-critical-classification)逐区验收原临界系数、严格侧点/真实尾、M0切支及名义M=c²已超过准确尺度门；C416保持原自由闭目标完整类和同图不变二周期，C467的连续仿射对合是独立子类补证，不改变本卡对象。原signedΦ正向、预设φ及全部首出/零合同保持，无新Claim版本。

<a id="c417"></a>
## C417-v1 · 非单调真残差模的单边可行域与完整前像障碍

- **Status**：`derived-checked`。单边充要性、非正下界的完整图实现与正下界的严格分离均已独立重构。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：有限维自由闭目标类维数至少二，固定 \(t>0,\lambda>0\)、有限有符号 \(\Phi(t)\)、\(\psi:D_\psi\to[0,\infty)\)、\(0\in D_\psi\subseteq[0,\infty)\)。令 \(E=t^2-2\Phi(t)\)、\(I=\{s\ge0:s^2+(t-s)^2\le E\}\)、\(L_t=(t-s)_+\)、\(U_t=\min\{t+s,\sqrt{E-s^2}\}\)。单条受检近端边、\(S\subseteq\operatorname{zer}F\) 的准确条件为 \(s\in I,\rho\in D_\psi\cap[0,s/\lambda],L_t\le a\le U_t,a\le\psi(\rho),a=0\Rightarrow\rho=0\)。
- **Conclusion / Scope**：不需 \(\Phi\) 或 \(\psi\) 连续、非减或可逆；原可行域的上确界精确，超水平集及其端点位给反向判定。\(\Phi\le0\) 的整个窗可用两锚正交辅助前像与投影底图实现完整覆盖；精确零集及零残差的闭图限制分别保留。正 \(\Phi\) 时不能将单边最优提升为完整全窗最优。
- **Definitions / Dependencies / Evidence**：C414 的两锚三角形、完整图反演及真残差定义。[正文可行域与全部证明](research/canonical/dd2_function_hypotheses.md#fh-raw-residual)、[超水平端点](research/canonical/dd2_function_hypotheses.md#fh-sup-inverse)。
- **Counterevidence / Objections / Related Files**：\(\Phi(t)=3t^2/16\)，\(\psi(r)=r/3\) 但 \(\psi(1/100)=1/2\)，在 \(\lambda=R=1\) 时在 \(t=1\) 测试尺度单边允许 \(a=1/2\)，完整全窗类的该尺度边却必须 \(a\le1/4\)，由 \(F=3I\) 取等。[严格分离证明](research/canonical/dd2_function_hypotheses.md#fh-positive-fibers)。不将上包络闭合的可行点、辅助未受检边或不达到的残差误作完整算子取等。

[C426](#c426) 另证凸投影的法向辅助前像保持这些单边残差及非正整窗实现；上述正下界分离仍可在凸单点目标上成立。

<a id="c418"></a>
## C418-v1 · 全部标量下降递推趋零的精确右侧条件

- **Status**：`derived-checked`。正反证明、非减主曲线条件及两个完整闭图反例已独立重构。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：固定 \(R>0,A:[0,R]\to[0,R]\)。对每个初值及每个满足 \(0\le t_{k+1}\le A(t_k)\) 的序列，\(t_k\to0\)，当且仅当 \(A(0)=0\)、\(A(t)<t\) 对 \(t>0\)，且每个 \(0<l<R\) 有 \(\epsilon_l>0\) 使 \(A(u)\le l\) 于 \(l<u<l+\epsilon_l,u\le R\)。
- **Conclusion / Scope**：连续性和右上半连续性均只是方便充分条件。另存在非减 \(Q\ge A\) 且每个 \(Q\) 迭代趋零，当且仅当以上条件及 \(\sup_{u\le t}A(u)<t\) 对所有正 \(t\) 成立。这是全部标量转移的结论，不是固定算子所有真实轨道的必要性。
- **Definitions / Dependencies / Evidence**：标量递推、距离函数连续性、C400 的完整近端反演。[判据与证明](research/canonical/dd2_function_hypotheses.md#fh-distance)。
- **Counterevidence / Objections / Related Files**：[闭图实例](research/canonical/dd2_function_hypotheses.md#fh-positive-limit) 一方面满足 C400 逐尺度锐预算却有 \(t_k\downarrow1\)；另一方面，一个完整闭图的精确逐尺度包络不满足右侧条件，但所有实际轨道至多使用一次特殊边而有限长。零尺度实际吸收与 \(A(0)\) 的标量必要性分开。

<a id="c419"></a>
## C419-v1 · 任意原真残差模的位移下界与积分长度充分门

- **Status**：`derived-checked`。正非减下界、同一步势、有限前缀留域及严格余量反例已独立重构。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：实 Hilbert 普通 PPA，沿用每边一个已存在的最近输入锚、\(U_R\) 非空允许覆盖、闭 \(S\subseteq\operatorname{zer}F\)。取任意可评价 \(\psi:D_\psi\to[0,\infty)\)，其中 \(D_\psi\subseteq[0,\infty)\)，定义 \(b_\psi(t)=\inf_{\rho\in D_\psi}\max\{\lambda\rho,t-\psi(\rho)\}\)。每条边满足 \(s\ge b_\psi(t)\)。更一般地，取已核 \(s\ge b(t)>0\) 的非减下界，\(\Phi\ge-D,D\ge0,D(0)=0\)，\(2D(t)\le(1-\delta)b(t)^2\)、\(0<\delta\le1\)，以及 \(P(R)=\int_0^R u/b(u)\,du<\infty\)。
- **Conclusion / Scope**：每步 \(t^2-a^2\ge\delta s^2\) 且 \(s\le(2/\delta)[P(t)-P(a)]\)。对 \(x^0\in U_R,t_0=d(x^0,S)\)，若 \((2/\delta)P(t_0)<d(x^0,U^c)\)，全部允许轨道续接、留域、有限长并强收敛到 \(S\cap U\)，尾长不超过 \((2/\delta)P(t_k)\)。这是不同于 C401-v1 的函数假设版本；不要求原模在正残差处连续、单调或可逆；若使用上述原模下界并包含零残差，整段正性恰需原模的近零前缀上确界趋零，所用下界正性与积分仍须核验。
- **Definitions / Dependencies / Evidence**：C401 的能量恒等式与有限前缀证明；三角约束及完整真残差。[完整推导](research/canonical/dd2_function_hypotheses.md#fh-general-length)。
- **Counterevidence / Objections / Related Files**：[边界及非必要性](research/canonical/dd2_function_hypotheses.md#fh-length-boundaries) 给 \(\eta(s)=s^{2/3}\)、\(2D=\chi^2\)、可积 \(u/\chi(u)\) 而实际无限长的连续单值算子，排除无严格余量的替换。\(\eta=s,D=7t^2/50\) 的统一有限长度类说明原耗散门非必要。\(b_\psi\) 仅对三角与残差放宽子系统最强，不称全部几何或全部图的最强下界。

- **S04.04 证据与范围复核**：[有限长度验收](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-finite-length-acceptance)将实际同一步势、原模下界、严格耗散、有限积分和首退出预算分别重构；一般势只要求可评价、有限初值和沿路径有限下界，给全部选择的共同界另需统一常数。此为既有充分机制的证据补全，不改原函数域或增加固定图必要性。C444 的真实等距正步还表明：全选择有限终止的固定图可能根本不容许覆盖全部边的单一距离势。

- **S05.02 原函数构造补证**：[IP1–IP2](research/canonical/dd2_function_hypotheses.md#fh-irregular-psi-potential)直接对原 $\psi(r)=r(1+\mathbf1_{\mathbb Q}(r))$ 求得 $b_{\psi,1}(t)=t/3$，包括正尺度下确界不达到的情形；$\Phi=0$ 给 $\Theta=3t,C=2$，预设 $9t/10$ 另由原一步数据认证。保原域而不作物理残差代换。[RC1–RC4](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-raw-potential-construction)分开默认原模下界、实际可选其他下界与有符号联合构造的范围。

- **S05.03 积分计算补证（原充分命题身份不变）**：[IC1–IC6](research/canonical/dd2_function_hypotheses.md#fh-integral-computation)对任意正有限非减下界给等价二进级数和全部截断尾的双边常数；认证节点、紧段划分及有效零端尾界给数值误差。C401 普通逆合同另给非负积分交换恒等式，直接由原模平方积分核候选可积性。共享连续模的两份连续严格增原函数仍可在任何有限查询上同答而候选积分敛散不同；这限制无尾信息的计算承诺，不把积分发散升级为固定图失败，也不改 C419 的正性、严格吸收或轨道前件。

- **S05.05 正则性补证**：[PR2 的积分及凹替代](research/topics/dd2/potential_regularity.md#dd2-potential-regularity)区分本构造的绝对连续性、准确原下界的正窗 C¹、原积分可严格凸或零端无有限导数。对同一正非减分母可取 \(h(u)=2\int_{u/2}^Rdv/b(v)\)，其积分给非减凹且正内点 C¹ 的替代势，保逐边常数，全窗总量至多四倍；局部预算按替代势另核。这是本积分合同内的构造，不从任意有限势存在推出规则化；C452 明确排除后者。

<a id="c420"></a>
## C420-v1 · 零缺陷统一算子类的固定模积分充要性

- **Status**：`derived-checked`。平台、零平台、有界模、完整真残差及完整闭图轨道均已独立攻击并重构。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：固定 \(\lambda,R>0\)，连续非减 \(\eta:[0,\infty)\to[0,\infty)\)、\(\eta(0)=0\)，\(\psi(r)=\eta(\lambda r)\)、\(\chi=(I+\eta)^{-1}\)。在包含二维欧氏空间的普通 PPA 统一类中，所有每边存在某个最近输入锚使内积非负、完整输出真误差界成立、全域距离窗非空覆盖的允许关系，其全部 \(t_0\le R\) 轨道有限长度，当且仅当 \(\int_0^R u/\chi(u)\,du<\infty\)。
- **Conclusion / Scope**：充分侧保留 C401 的尾预算及附条件的局部留域。必要侧由同一个完整闭图、全域单值近端、\(S=\{0\}\) 实现：\(Q(s)=\sqrt{s^2+\eta(s)^2},b=Q^{-1},A=\eta\circ b\)，用 \(\cos\theta=A/t,\sin\theta=b/t\) 的旋转映射令 \(a=A(t),s=b(t)\)。真残差在 \(\eta^{-1}(a)\) 最小端取到；实际总长介于 \(\int_0^{t_0}u/b(u)\,du\) 与其两倍之间。
- **Definitions / Dependencies / Evidence**：C401 的 \(D=0,\delta=1\) 充分性、完整图反演。[定理、构造及全部证明](research/canonical/dd2_function_hypotheses.md#fh-zero-defect-sharp)。\(\chi(u)\le b(u)\le\chi(\sqrt2u)\) 给两积分同敛散。
- **Counterevidence / Objections / Related Files**：这是固定误差界模、零缺陷、统一算子类的充要性；不是固定算子的必要性。\(F=I\) 使用较松 \(\psi(r)=\sqrt r\) 有有限长但积分发散；正下界 \(\Phi=t^2/4\) 也能在该模下给统一有限长。\(\eta\) 有界时原 \(F\) 可在非实际输出处为空，完整预解式仍全域单值；不把它称作全域单值 \(F\)。


- **S04.04 必要性复核**：[实际验收证明](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-finite-length-acceptance)独立核全部前像水平集、平台最小残差、零输出、闭图和全域唯一近端，以及每个距离壳的积分上下界。必要性仍只针对本卡的固定连续非减模、零缺陷统一自由类；未向原一般有符号下界、额外下降目标或任意固定图转移。

- **S05.04 充要范围与目标接口补证**：[NI1–NI5](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-integral-necessity-acceptance)复核全部前像、零平台、每个正起点及固定图/严格吸收反例。[ZI1–ZI2](research/canonical/dd2_function_hypotheses.md#fh-zero-defect-target-integral)证明 \(A_0=\eta\circ Q_0^{-1}\) 是原零缺陷数据的准确输出包络；预设 \(\varphi\ge A_0\) 时同一必要见证仍适格，不能擅自替换更强目标。普通逆恒等式给原模零端平方积分的等价表述。二维固定单点子类仍含原见证；一维固定单点却由 \(s=t-a\) 统一有限长。此为原类的等价式及量词边界，不改本命题身份。

- **后续独立范围**：[C454](#c454)通过原域近极小残差和完整闭多值壳图，另证任意原 ψ、正 bψ 的零缺陷统一类必要性；不将这里的连续非减原模、普通逆或更规则旋转改名。平方积分等价式不随新范围自动推广。

- **S06.02 幂端点支持（实际终稿三席复核通过，C420 身份不变）**：[PL1–PL14](research/canonical/dd2_power_defect_finite_length.md#dd2-power-length-threshold)固定任意 \(q,K,\lambda,R>0\)、原全域 \(\psi=K\rho^q\)、\(\Phi=0\)，把本卡全部对象与轨道量词的充要门写成 \(q>1/2\)。准确积分和常数由 PL4–PL6 直接证明；同一个 \(H=\mathbb R^2,S=\{0\}\)、连续单值 \(F_\perp=K^{-1/q}\|y\|^{1/q-1}Qy\) 全域唯一完整近端给每个非零初值的必要性，真模逐点精确，预设 \(\varphi_0=T_{1/q}^{-1}\) 独立认证且达到。原负幂好预算需改核 \(\varphi_D\)，更强目标或正锚不转授必要性。相同精确模的径向凸近端有限长，说明不是固定图必要。此为 C420 特化与 C456 参数缩放，未改 C456-v1 的原参数或认证新颖性。
- **S06.02 一维范围支持 PL15-v1（实际终稿三席复核通过）**：\(H=\mathbb R\)、任意非空闭 S、任一实际边有某个 \(p\in P_S(x)\) 使 \((x-y)(y-p)\ge0\)，则 \(s=t-a\)。所以每条合法有限前缀的长度精确等于初距减末距，任何合法无限轨道总长至多初距；此处不需误差界。全距离窗覆盖及局部严格初距位置预算先保证续接；若再保本卡纯幂原真误差界，则步趋零使距离归零，总长及尾长恰为初距及当前距离，强极限在闭 S，严格位置预算另保限点在 U。证明仅用实线区间次序、同一实际最近锚及距离 Lipschitz 性，[PL15 正文](research/canonical/dd2_power_defect_finite_length.md#dd2-one-dimensional-nonnegative-length)给逐边双夹。负锚或较高维不转授逐边等式；无覆盖时只不能保证任意初值无限续接，已合法前缀及轨道的长度结论仍在。没有把“无误差界有限长”升级为无误差界目标识别。

- **S06.04 半阶前缀比较支持**：[SF8–SF9](research/canonical/dd2_power_defect_finite_length.md#dd2-subhalf-strong-failures)对本卡纯半阶零缺陷子类的任意合法 N 步前缀给 \(L_{0,N}\le t_0+\sqrt{1+c^2t_0^2}\,c^{-1}\lceil\log_2N\rceil\)、\(c=\lambda K^{-2}\)。正比较链支配实际距离，再分块用能量和，无须假定实际取等或先有无限续接。C465和完整剪切的精确低幂正幂前缀超出该量级；不改 C420 积分充要性，不外推负缺陷或所有固定图的必要性。

<a id="c421"></a>
## C421-v1 · 原真残差一维显式包络与有限精度计算合同

- **Status**：`derived-checked`（等价消元、非空与零值边界、两种有限精度证书及完整图查询反例经独立重构）。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：沿用 C417 的自由闭目标单边类，维数至少二，\(S\subseteq\operatorname{zer}F\)，固定 \(t,\lambda>0\)、有限 \(\Phi(t)\) 和 \(0\in D_\psi\subseteq[0,\infty)\)、\(\psi:D_\psi\to[0,\infty)\)。\(\Phi(t)>t^2/4\) 无边；否则令 \(B=(t+\sqrt{t^2-4\Phi(t)})/2,h=|B-t|,\alpha=(t-B)_+,E=B^2+h^2\)。\(\mathcal R_t=\{\rho\in D_\psi\cap[0,B/\lambda]:\psi(\rho)\ge\alpha\}\) 非空等价于准确联合域非空，其输出上确界等于 \(\sup_{\rho\in\mathcal R_t}\min\{\psi(\rho),\sqrt{E-\max(h,\lambda\rho)^2}\}\)。
- **Conclusion / Scope**：没有原模正则性要求。可行域已核非空时，去掉目标值优化中的超水平限制不改变上确界。在完整残差前缀上，若常数有有效表示、原模可认证求值且有有效连续模 \(\omega\)，覆盖半径 \(\delta\) 的网格及误差 \(\epsilon\) 给最优值宽度不超过 \(2\epsilon+\max\{\omega(\delta),\sqrt{2B\lambda\delta}\}\) 的区间。若原模非减且可认证评价全部指定右端网格点，无需连续性，可用宽度 \(2\epsilon+\sqrt{2B\lambda\delta}\)。没有输入表示条件的任意函数有限点值计算承诺被反例否定。
- **Definitions / Dependencies / Evidence**：C417-v1 原联合域与完整前像构造、C414 两锚几何；[等价消元证明](research/canonical/dd2_function_hypotheses.md#fh-envelope-explicit)、[有限计算及信息边界](research/canonical/dd2_function_hypotheses.md#fh-envelope-computation)。
- **Counterevidence / Objections / Related Files**：空可行域不能赋可实现零值；\(a=0\Rightarrow\rho=0\) 的例外明确处理；正 \(\Phi\) 的完整整窗最优另有 C417 障碍。\(t=\lambda=1,\Phi=0\) 时，在有限查询未见的残差处添连续窄峰，可将自由及完整覆盖类的最优值从零提高到至少 \(\sqrt3/2\)。这否定无证书精度，不否定上确界公式；近似值不自动裁决精确等号。原 C414、C417 的身份不改。


<a id="c422"></a>
## C422-v1 · 单边最优上确界的等值表示与完整窗放宽边界

- **Status**：`derived-checked`（等值证明、全部前像、完整窗及固定对象严格差距经独立重构和实际正文检查）。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：沿用 C421-v1 的自由闭目标单边类，维数至少二，\(S\subseteq\operatorname{zer}F\)，固定 \(t,\lambda>0\)、有限 \(\Phi(t)\)、\(0\in D_\psi\)、有限非负原 \(\psi\)，并已核准确联合域 \(\mathcal K_t\ne\varnothing\)。对该尺度的 \(B,E\)，定义 \(\widehat\eta_t(s)=\min\{B,\sup_{\rho\in D_\psi,\lambda\rho\le s}\psi(\rho)\}\)，则原真残差自由上确界 \(M_R(t)\) 等于直接位移前缀模的自由几何上确界 \(M_G(t;\widehat\eta_t)\)，亦等于 \(\min\{B,\sup_{0\le u\le B,u/\lambda\in D_\psi}\min(\psi(u/\lambda),\sqrt{E-u^2})\}\)。这里 \(u=\lambda\rho\) 是残差坐标。
- **Conclusion / Scope**：不要求原模连续、非减或可逆；等值仅指最小共同上界，不能转授原域非空性、取等点、逐边物理位移代换或完整窗最优性。\(\Phi\le0\) 的全窗、维数至少二、无额外输出位置限制的自由子零集类可保完整覆盖闭图尖锐性。正下界下，把原误差界改为前缀真残差界可能严格放宽完整算子类的最优值。
- **Definitions / Dependencies / Evidence**：C414 自由两锚几何、C417 原真残差联合域和正下界完整前像障碍、C421 非空时的无筛选目标值式。[等值证明、范围表及全部例子](research/canonical/dd2_function_hypotheses.md#fh-envelope-optimality)。
- **Counterevidence / Objections / Related Files**：\(t=\lambda=1,\Phi=3/16\)，\(\psi=3r\) 对 \(r<1/4\)、其余为 \(1/4\)，原非空域的上确界 \(3/4\) 不达到，前缀 G 却达到。C417 的正下界尖峰例原完整窗值为 \(1/4\)，前缀误差界的完整窗值为 \(1/2\)，两侧都有闭图、覆盖、精确零集见证。另有直接把原非单调模放进物理位移 G 筛选会返回零、实际却有 \(a=1/2\) 的完整图。固定算子、固定目标及一维的严格差距均列明；不把未经筛选的残差坐标优化误称为逐边代换。

<a id="c423"></a>
## C423-v1 · 双残差逐边上包络与完整图的严格联合增益

- **Status**：`derived-checked`。独立复核检查了逐边因子分解和三类完整图的真残差与取等。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：在 C403 (3)–(8) 的同一尺度、参数和自由几何类，对非减输入、输出误差模，两单侧可行时联合上包络等于两单侧精确包络的最小值。对 \(X=\mathbb R^2,S=\{0\},\alpha=\beta=1,D=0\) 的全域覆盖完整闭图类，若 \(h\ge I,h(0)=0\)、\(\psi\) 连续非减且 \(\psi(0)=0\)，完整图联合最优值由正文 (13) 给出。
- **Conclusion / Scope**：同一连续 Lipschitz 非单调输入模和线性输出模 (14) 下，分别施加输入界、输出界和两界的三个完整图类，在每个 \(t_n=10^{-n}\) 的精确距离因子分别为 \(\sqrt{15}/4,4/5,\sqrt{19}/10\)。每个类有一个固定完整闭图在所有指定尺度达到它的上界。
- **Definitions / Dependencies / Evidence**：C403 的逐边几何和图剪切。非减情况取两个单侧见证中较大的步长。完整图的输出界在整个输入纤维强制 \(r_F(z)\ge (I+\psi)^{-1}(t)\) 后才评估非单调 \(h\)。[证明、公式及固定图取等](research/topics/dd2/dual_eb.md#dd2-dual-true-fiber)。
- **Counterevidence / Objections / Related Files**：非减逐边公式不自动授予任意完整图类的锐性。新例允许多值完整预解式，严格增益落在指定小尺度。在另一列趋零尺度仍可达到输出单用的统一因子。优化来源、连续单值和轨道增益另验，公开优先性待查。

<a id="c424"></a>
## C424-v1 · 固定 Hölder 正则性下次阶缺陷余量的长度充要门

- **Status**：`derived-checked`。充分、取等及完整反演经独立核对。
- **Exact Statement / Scope**：固定 \(\lambda=1,1<m<2,\psi(r)=r^{1/m}\)、\(2D(t)=t^{2m}-w(t)\)，其中 \(0<w(t)\le t^{2m}\) 连续并在每个 \([t/2,t]\) 上统一可比。\(H(t)=t^2+t^{2m}\)、\(A_*=H^{-1}(H-w)\) 在小窗严格递增。对整个距离窗有覆盖、每边最近锚缺陷至多 \(D\) 且满足指定真输出误差界的有限维统一类，全部轨道有限长当且仅当 \(\int_0^R u^{m+1}/w(u)\,du<\infty\)。局部窗留域使用充分侧总预算。
- **Evidence / Related Files**：平方能量给 \(w(t)\lesssim t^2-a^2\)，进而给同一步长度势。平面旋转以 \(a=A_*(t),s=a^m\) 同时达到两约束，并全域反演为连续单值完整算子。[证明和幂对数端点](research/canonical/dd2_power_defect_finite_length.md#dd2-vanishing-budget)。
- **Boundary / Objections**：同一 \(\psi\) 与 \(D(t)\sim t^{2m}/2\) 能分别给有限长或无限长。必要性在统一类成立，保留余量可比、等号半径递增和二维反演范围。先行性未审尽。

- **S05.04 补证**：[原余量正文](research/canonical/dd2_power_defect_finite_length.md#dd2-vanishing-budget)把充分常数明写为 \(2^{m+2}\sqrt2K(1+mR^{2m-2})\)，并给取等壳的两侧估计。原同 K 可比、半径严格增、小窗及完整图量词全部保留；\(A_*\) 与预设 \(\varphi\) 的比较单列，不扩大到任意余量函数。

- **S06.06 目标先行的余量接口（三席实际终稿复核通过）**：[WR3–WR10](research/canonical/dd2_power_defect_finite_length.md#dd2-power-condition-weakening)在本卡原m/λ/误差模和同壳可比合同内，先指定连续严格增φ，再取w=H−H∘φ、D=(H∘φ−t²)/2。共同缩窗使原Σ能量支和完整旋转三角均成立；WR6保支付常数和首出边预算，必要见证适用于原目标或逐点不小于匹配φ的目标，更紧目标须另验。幂余量及log(e/t)余量分别给m+γ<2与β>1，虽D/t^(2m)→1/2而可有限长；其原函数不受任何M'<1/2的临界帽或p>2m的上帽。不是任意signedD的分类，不改本卡身份或预签其他q/最优率。

<a id="c425"></a>
## C425-v1 · 固定 DR 约化下原变量角变差与长度的精确刻画

- **Status**：`derived-checked`。独立复核了反射复合、配对公式、完整正反例与成本序列实现。
- **Exact Statement / Scope**：在 C405 的二维临界旋转分裂族，固定 \(\vartheta,P,z_0\)，将两个反射的角分别分配为 \(\phi(r)\) 和 \(\vartheta(r)-\phi(r)\)。所有有界、在正半轴连续的 \(\phi\) 产生同一完整约化迭代和相同约化真残差。实际原变量长度有限当且仅当 \(\sum_k r_k|\sin((\phi(r_{k+1})-\phi(r_k))/2)|<\infty\)。任何 \(0\le b_k\le r_k\) 的角变差成本序列都由一个固定分裂实现。
- **Evidence / Related Files**：实际配对是 \(u_k=(z_k+R_{\phi_k}z_k)/2,v_k=u_k-z_{k+1}\)。相邻配对增量与 \(\sqrt2 b_k\) 之差由已可和的约化增量控制。[完整推导及优化来源障碍](research/topics/dd2/splitting.md#dd2-same-reduction-phase)。
- **Boundary / Objections**：比较固定约化过程所决定的数据。原物理残差函数可随分裂而异。当前旋转族的两个分量不能同时为真实全局极小近端，证据为循环单调与闭圆环流。自然耦合目标模型及外部先行性另验。

<a id="c426"></a>
## C426-v1 · 闭凸线段及固定射线的完整单边标量实现

- **Status**：`derived-checked`。凸投影坐标、完整输出纤维、维数与动态边界经独立重构和实际正文复核。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：在 \(\mathbb R^n,n\ge2\)，固定 \(t>0\)、有限 \(\Phi(t)\)，令 \(E=t^2-2\Phi(t)\)。每个满足 \(s,a\ge0,(t-s)_+\le a\le t+s,s^2+a^2\le E,s^2+(t-s)^2\le E\) 的 \((s,a)\)，都能由某个紧凸线段（允许单点）和输入、输出实现。更强地，预先指定同一射线 \(S_*=\mathbb R_+e_1\) 后也能选择 \(x,y\) 实现每组数据，其中 \(t=d(x,S),a=d(y,S),s=\|x-y\|\)，锚为 \(p=P_Sx\) 且 \(\langle x-y,y-p\rangle\ge\Phi(t)\)。直接位移模可逐点相交。原真残差版另固定 \(\lambda>0\)、\(\psi:D_\psi\to[0,\infty)\)、\(0\in D_\psi\subseteq[0,\infty)\)，并保留 C417 的 \(\rho\in D_\psi\cap[0,s/\lambda],a\le\psi(\rho),a=0\Rightarrow\rho=0\)。
- **Conclusion / Scope**：自由闭凸目标和上述固定射线的原残差单边域，与 C417 的自由闭目标域相同；非空时最优上确界相同。可用全域投影底图和至多两条附加边构造闭图 \(F\)，使 \(S\subseteq\operatorname{zer}F\)、完整近端全域非空、指定输出真残差准确为 \(\rho\)。若 \(R>0,\Phi:[0,R]\to\mathbb R\) 于整个窗非正、\(t\le R\)、\(U=H\) 且无附加输出位置限制，则每个 \(u\in U_R=\{u:d(u,S)\le R\}\) 的每个 \(v\in J_{\lambda F}(u)\) 都满足同一锚条件及输出真误差界。加闭纤维及精确零集时，准确域另需 \(\rho=0\Rightarrow a=0\)；\(\psi(0)=0\) 已自动保证它。
- **Definitions / Dependencies / Evidence**：C414 的自由四点域、C417 的真残差及完整关系反演；[紧凸线段与指定四点投影条件](research/topics/dd2/target_geometry.md#dd2-convex-scalar-realization)、[同一固定射线](research/topics/dd2/target_geometry.md#dd2-fixed-ray-realization)、[法向辅助前像及全部纤维](research/topics/dd2/target_geometry.md#dd2-convex-complete-fibers)。
- **Counterevidence / Objections / Related Files**：一维凸目标不能实现一般闭目标的全部数据。指定四点仍须两条投影法向不等式，某些原有限集构形不能原样凸化。固定 \(F\) 或共同轨道的量词不在实现定理内；固定射线不能连续出现两条 \(s=t+b,b>a\) 的严格步长边。正初值在同一有限维闭凸目标上每步达到 \(\Phi=-2t^2,\psi=r/4,\lambda=1\) 的自由因子 \(1/2\)，还会与 C413 的收敛锚障碍冲突。[动态边界](research/topics/dd2/target_geometry.md#dd2-target-dynamic-boundary)。正下界完整窗仍受 C417 前像障碍，未作公开新颖性认定。

<a id="c427"></a>
## C427-v1 · 自由仿射目标的准确几何代价与完整线性锐例

- **Status**：`derived-checked`。法切正交分解、两支反向实现、全域线性算子的完整真残差及零尺度已独立复核。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：固定 \(\mathbb R^n,n\ge2,t>0\)、有限 \(\Phi(t)\) 及 \(E=t^2-2\Phi(t)\)，目标允许在所有非空闭仿射集中选择其维数与位置。给定 \(s,a\ge0\)，存在距离 \(t,a\)、步长 \(s\) 及最近输入锚内积至少 \(\Phi(t)\) 的构形，当且仅当 \(\lvert t-a\rvert\le s\) 且 \(s^2+a^2+(s^2-(t+a)^2)_+\le E\)。在 \(s,a\ge0,\lvert t-a\rvert\le s\) 的共同距离域上，施加锚下界前的最小输出到最近输入锚的平方距离 \(b^2=\|y-p\|^2,p\in P_S(x)\)（在各类内连同允许锚最小化）之差为 \(b_{\rm aff,min}^2-b_{\rm free,min}^2=2t(s-t-a)_+\)。
- **Conclusion / Scope**：直接位移模或 C417 原残差条件仍逐点相交；C426 的非正整窗完整闭图构造也适用于这些仿射目标。若 \(\Phi(t)\ge0\)，自由仿射类与自由闭目标在该尺度的标量域相同。取 \(\lambda=1,\Phi(t)=-2t^2,\psi(r)=r/4\)，裸能量放宽、自由闭目标／自由凸目标／固定射线、自由仿射目标，以及指定单点的最优输出分别为 \(\sqrt{5/17}\,t,t/2,r_*t,t/3\)，其中 \(r_*=(1+\sqrt{193})/32\)。后三项均有完整覆盖真残差见证。
- **Definitions / Dependencies / Evidence**：C414 的完整自由几何、C426 的凸实现与全纤维补全；[仿射域充要证明](research/topics/dd2/target_geometry.md#dd2-affine-exact-geometry)、[同参数四个界和完整线性见证](research/topics/dd2/target_geometry.md#dd2-affine-sharp-example)。二维中 \(J(u,v)=(-r_*u,v+d_*u)\)、\(d_*^2=2-r_*-r_*^2\)，原算子 \(F=J^{-1}-I\) 全域连续单值，精确零集为直线；每个输入有 \(a=r_*t,s=4r_*t,r_F(y)=s\)，锚内积恰为 \(-2t^2\)。指定单点的 \(t/3\) 由 \(F=-4I\) 实现。
- **Counterevidence / Objections / Related Files**：自由仿射域不等于每个指定维数、余维或固定仿射目标的域。上述固定直线线性见证声明在二维；与恒等近端作高维直积得到超平面。仿射正交性确实降低负下界越锚支的界，凸性单独没有这种自由标量改进。裸平方能量遗漏根及距离三角的严格差距另见 [几何层级](research/topics/dd2/target_geometry.md#dd2-energy-versus-geometry)。一般正下界完整窗、指定连续单值凸类及其他动态锐性不由本命题裁决；公开新颖性未认定。

<a id="c428"></a>
## C428-v1 · 不规则有符号锚下界的线性真残差精确标尺

- **Status**：`derived-checked`。精确三角构形、完整闭图全部纤维、零尺度及跨尺度量词经独立重构。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：固定 \(H=\mathbb R^n,n\ge2,\lambda=1,\psi(r)=r\)、\(R>0,U=H\)，有限 \(\Phi:[0,R]\to\mathbb R\)，\(\Phi(0)=0\)，且 \(\Phi(t)\le t^2/4\) 对每个 \(0<t\le R\)。取非空闭 \(S\subseteq\operatorname{zer}F\)，不限制输出位置，记 \(t=d(x,S),a=d(y,S)\)。对每条受检近端边，某个最近输入锚的内积至少为 \(\Phi(t)\)，输出满足 \(a\le r_F(y)\)。其最小共同输出上界为 \(M_\Phi(t)=\sqrt{t^2/2-\Phi(t)}\)，零处取零。
- **Conclusion / Scope**：每个固定测试尺度都可在完整闭图、全域非空近端且固定精确零集 \(S=\{0\}\) 的类中达到该值，整个窗的全部完整边均受检；实现算子可随测试尺度改变。对指定 \(0<\kappa<1\)，统一保证 \(a\le\kappa t\) 当且仅当 \(\Phi(t)\ge(1/2-\kappa^2)t^2\) 于全部正尺度。存在这样的共同 \(\kappa\) 当且仅当 \(\inf_{0<t\le R}\Phi(t)/t^2>-1/2\)。不要求 \(\Phi\) 连续、可测、非减或非负。
- **Definitions / Dependencies / Evidence**：C414 的有符号同锚能量、C417 的完整残差区分。对给定 \(t\)，置 \(m=M_\Phi(t),x=te_1,y=(t/2)e_1+\sqrt{m^2-t^2/4}\,e_2\)，向 \(J=I/2\) 加边 \((x,y)\)，再反演 \(F=J^{-1}-I\)。完整每个输出 \(z\) 的全部前像给 \(r_F(z)=\|z\|\)；底图的锚内积为输入距离平方的 \(1/4\)，特殊边达到 \(\Phi(t)\)。[证明与锐预算](research/canonical/dd2_function_hypotheses.md#fh-signed-linear-calibration)。
- **Counterevidence / Objections / Related Files**：正有理尺度 \(\Phi=t^2/8\)、无理尺度 \(\Phi=-t^2/8\) 使 \(\Phi\) 与 \(M_\Phi\) 在每个正点不连续非单调，但仍统一几何下降及有限长。其无理尺度的孤立取等边证明闭图不容许自动将 \(\Phi\) 换为上半连续包络。[变号见证](research/canonical/dd2_function_hypotheses.md#fh-oscillatory-phi-example)。逐尺度严格下降、C418 正距离右侧门和长度证书分开，标量必要性不转授给固定图。[动态边界](research/canonical/dd2_function_hypotheses.md#fh-irregular-phi-dynamics)。这是固定线性真残差的校准，不改变一般 \(\psi\) 在正下界完整窗中的前像障碍，不宣称公开新颖性。

<a id="c429"></a>
## C429-v1 · 原真残差位移下界的前缀广义逆等值与正则性

- **Status**：`derived-checked`。两向下确界证明、未达及无穷上确界、零点和局部域边界经独立重构。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：固定 \(\lambda>0\)、\(0\in D_\psi\subseteq[0,\infty)\)、有限非负 \(\psi:D_\psi\to[0,\infty)\)。令 \(\widehat\eta(s)=\sup_{\rho\in D_\psi,\lambda\rho\le s}\psi(\rho)\)，允许 \(+\infty\)。对每个 \(t\ge0\)，C419 的 \(b_\psi(t)=\inf_{\rho\in D_\psi}\max\{\lambda\rho,t-\psi(\rho)\}\) 恰等于 \(\inf\{s\ge0:s+\widehat\eta(s)\ge t\}\)，且 \(0\le b_\psi(t)\le t\)。对 \(0\le t\le u\)，有 \(0\le b_\psi(u)-b_\psi(t)\le u-t\)，故其非减、连续且 \(1\)-Lipschitz，无须原模可测、连续或非减。
- **Conclusion / Scope**：这是仅含 \(\lambda\rho\le s,t\le s+\psi(\rho)\) 的放宽子系统的准确最小位移下确界。其原步长集合为 \(\bigcup_\rho[\max\{\lambda\rho,t-\psi(\rho)\},\infty)\)，与前缀广义逆的可行集合至多在共同首端不同。用于 C419 时仍须正下界、统一严格耗散、可积势、零尺度吸收及覆盖留域。允许局部残差域，但 \(s\) 的优化域固定为全部非负数；其他物理截断或随尺度改变指标集须另核。
- **Definitions / Dependencies / Evidence**：C419 的原残差下界。由每个残差候选构造一个前缀可行步长，再用前缀的 \(\epsilon\)-近优值证明反向不等式；同一候选族的共同 Lipschitz 比较传到下确界。[完整证明及边界](research/canonical/dd2_function_hypotheses.md#fh-generalized-step-inverse)。
- **Counterevidence / Objections / Related Files**：\(\lambda=t=1\)、\(\psi(r)=r\) 对 \(r<1/2\)、其余零，使两下确界同为 \(1/2\)，原放宽集合却不含首端，前缀包含它。相同下确界不授予端点可行、完整四点最优或算子长度必要性。原非单调 \(\psi(1/100)=1/2\)、其余零时，直接物理逆误给下界 1，而真实完整图有 \(s=b_\psi(1)=1/2\)。[直接位移逆的独立合同与反例](research/canonical/dd2_function_hypotheses.md#fh-direct-step-inverse)。精确单边反向判定另需严格／非严格超水平的首端归属，见 [C417 的广义逆补证](research/canonical/dd2_function_hypotheses.md#fh-generalized-inverse-contract)。

<a id="c430"></a>
## C430-v1 · 指定目标下原真残差与有符号锚界的双向精确补偿

- **Status**：`derived-checked`。危险前缀、非空上端、三门并集与完整图范围经独立重构和实际正文复核。
- **成文核验**：英文稿的精确单步命题补齐同一四点、辅助前像与原真残差的自足证明。普通逆的专门说明现明确全域连续严格增、\(\psi(0)=0\) 且无界；缺零值时目标可能不在像内，见 [F167](FAILED_ROUTES.md#f167)。这不改变一般严格超水平定义、主命题或既有状态。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：在 C417/C421 的二维及以上自由单边类，允许闭非空 \(S\subseteq\operatorname{zer}F\)，固定 \(t,\lambda>0,c=A(t)\ge0\)、有限有符号 \(\phi=\Phi(t)\)、\(0\in D_\psi\subseteq[0,\infty)\) 及有限非负原 \(\psi\)。令 \(B=(t+\sqrt{t^2-4\phi})/2,E=t^2-2\phi,\alpha=(t-B)_+\)。有实根时，非空恰需某个 \(\rho\le B/\lambda\) 满足 \(\psi(\rho)\ge\alpha\)。在非空域，\(c<\alpha\) 不可能全部达标，\(c\ge B\) 自动达标，\(\alpha\le c<B\) 时全部达标恰需 \(\psi\le c\) 于 \(D_\psi\cap[0,B/\lambda]\cap[0,\sqrt{E-c^2}/\lambda)\)。
- **Conclusion / Scope**：反向固定 \(\psi\)，令 \(b=\inf_\rho\max(\lambda\rho,t-\psi(\rho)),\beta=\max(t/2,b),H=\beta(t-\beta)\)。非空的 \(\phi\) 是 \((-\infty,H)\)，并恰在 \(b<t/2\) 或原下确界达到时包含 \(H\)。令 \(q=\lambda\inf\{\psi>c\}\)，空层为无穷；有限时 \(e=1\) 表示 \(q/\lambda\) 属于该层。\(q=\infty\) 时全部非空 \(\phi\) 允许；否则恰取非空区间与三门之并：\(c\ge t/2,\phi\ge c(t-c)\)；或 \(\phi\ge(t^2-c^2-q^2)/2\)；或 \(q\ge t/2,\phi>q(t-q)\)，第三门等号恰在 \(e=0\) 时加入。同一 \(\psi\) 的整窗点态帽是逐尺度帽的交集，每尺度非空仍独立保留。
- **Definitions / Dependencies / Evidence**：C414 几何、C417 原残差实现、C421 非空时一维最优式、C429 原下界与首端合同。由 \(M>c\) 的准确条件 \(B>c,E>c^2+q^2,(q<B\text{ 或 }[q=B,e=1])\) 取否定得到三门；由根上支 \(\phi=B(t-B)\) 的严格递减性得到非空上端。[完整证明](research/topics/dd2/reverse_compensation.md#dd2-compensation-psi-cap)、[反向区间](research/topics/dd2/reverse_compensation.md#dd2-compensation-phi-budget)、[同一判据的分段补偿式及逐支证明](research/topics/dd2/reverse_compensation.md#dd2-compensation-piecewise)、[线性及端点校准](research/topics/dd2/reverse_compensation.md#dd2-compensation-calibration)。
- **Counterevidence / Objections / Related Files**：非正整窗、\(U=H\)、无附加输出位置限制时，C426 完整闭覆盖实现给全部正尺度的统一类必要性；任意正下界完整窗仅沿用充分性，RC13 用连续目标 \(A(t)=\min(3t/4,1/4)\) 严格分离两类。精确零集且闭纤维需删去 \(\rho=0<a\) 行，\(\psi(0)=0\) 自动消除此差异；固定图及共同轨道不继承逐尺度实现量词。\(L=1,A=3t/4\) 允许的有符号区间为 \([-t^2/16,t^2/4]\)，限制非负缺陷才得 \(D\le t^2/16\)。相同首端 2 的开闭阶跃原模给不同缺陷端点。[完整图和计算范围](research/topics/dd2/reverse_compensation.md#dd2-compensation-scope)。无正则性原模的精确 inf/sup 不自动可由有限点值查询计算；不认证公开新颖性。

- **S06.05 纯临界幂目标特化（实际终稿三席复核通过；本卡原身份不变）**：在CK1的原E0、自由闭目标完整类，q,K,λ>0、M≥0、p=2/q、Φ=−Mt^(2/q)、ψ=Kρ^q，令c=λK^(-1/q)，q=1时另记L=K/λ。[CK7–CK10](research/canonical/dd2_power_defect_finite_length.md#dd2-critical-power-constants)给存在共同小窗认证事前目标的准确条件：0<q<1且φγ=t−γt^(2/q−1)、γ>0时 iff M+γ<c²/2；q=1且φ=κt、0<κ<1时 iff κ≥L/√(1+L²)、M≤Σ_L(κ)；q>1且φ=κt、0<κ<1时 iff M<c²κ^(2/q)。前后两行等号由真实正尺度次项排除，线性行等号保留。CK8的同一连续完整旋转在全部小窗真模和缺陷取等，CK10的完整单向添边在任意小尺度破过强κ、轨道却全部至多两步终止；完整坏边与持续坏动力学分开。仅此原预算自由类必要，强signed下界/固定图另核；未认定新颖性或后续最优率。
<a id="c431"></a>
## C431-v1 · 逐尺度非空及统一达标不保证完整整窗兼容

- **Status**：`derived-checked`。三席独立核重根约束、全部正输出纤维及近极小值产生的窗内矛盾，实际正文与允许图正面均已复核。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：固定 \(H=\mathbb R^2,S=\{0\},U=H,\lambda=R=1,D_\psi=[0,\infty)\)。令 \(\Phi(t)=t^2/4\) 对 \(1/4\le t\le1\)、其余 \(0\le t<1/4\) 为零；\(\psi(1/8)=1/2\)，其他残差点为零；目标 \(A(t)=\frac{\sqrt3}{2}t\)。每个 \(0<t\le1\) 的 C417 自由单边域非空，且其中每条边满足 \(a\le A(t)\)。非空见证可分别在固定精确零集 \(S=\{0\}\) 的完整闭图中实现，但只认证指定尺度的一条边。
- **Conclusion / Scope**：不存在任何关系 \(F\)，使 \(S\subseteq\operatorname{zer}F\)、\(J_F(x)\ne\varnothing\) 对每个 \(\|x\|\le1\)，且其每条该窗完整边均满足上述锚界及原真残差误差界。这一否定不要求 \(F\) 图闭、原残差下确界达到或精确零集。相反，存在一个固定闭图 \(F\)，其完整近端全域非空、精确零集为 \(S\)，并有一个全域非空允许子关系在该窗的每条边均满足同一组前件及目标。
- **Definitions / Dependencies / Evidence**：C414 重根、C417 真残差及完整前像量词。高段每条边强制 \(a=s=t/2\)，低段正输出强制 \(\rho=1/8,s\ge1/8\)，给 \(a^2\le t^2-1/64\le3t^2/4\)。若完整窗存在，单位输入输出的 \(a=s=1/2,\rho=1/8\) 产生 \(\|v\|<1/6\) 的真实图值，前像 \(w=y+v\) 落在 \(1/3<\|w\|<2/3\) 的重根窗，却被迫 \(\|v\|=\|w\|/2>1/6\)。允许图正面用环域 \(Q=\{1/8\le\|y\|\le1/2\}\) 的两组前像 \(2y\) 与 \((1+1/(8\|y\|))y\) 加投影底图，再选高段 \(x/2\)、其余零。[完整证明及全部前像](research/topics/dd2/reverse_compensation.md#dd2-compensation-compatibility-obstruction)。
- **Counterevidence / Objections / Related Files**：不否定 C430 的单边补偿、完整窗的充分方向或 C426 的非正完整实现。否定的是从逐尺度非空到同一完整图可满足前件的推断。正面允许子关系不被声称闭图；闭的是完整 \(J,F\)。RC13 另给完整类非空而自由必要性失效，二者作用不同。量词分类及严格上确界未达例见 [S02.08](research/topics/dd2/reverse_compensation.md#dd2-compensation-necessity)，失败机制见 [F152](FAILED_ROUTES.md#f152)。未作公开新颖性认定。

<a id="c432"></a>
## C432-v1 · 真实全局极小近端的误差模长度势与驻留界

- **Status**：`derived-checked`。任取全局极小输出、留域、零能量和跨步比较经独立重构。
- **Exact Statement / Objects / Domain / Quantifiers**：有限维 \(f\) proper lsc，有非空全局极小集 \(S\)，固定 \(\lambda>0\)，每步任取全局极小近端。若输出真界 \(d(y,S)\le\psi(d(0,\partial f(y)))\) 在某个 \(p\in S\) 邻域内的次微分定义域上成立，\(\psi\) 连续非减且 \(\psi(0)=0\)，令 \(\chi=(I+\psi(\cdot/\lambda))^{-1}\)。当 \(I_\chi(t)=\int_0^t u/\chi(u)\,du\) 在零处可积，充分接近 \(p\) 的每个初值、每条轨道均留域、有限长，且收敛于 \(S\)。真误差界有效的每段尾长至多 \(2I_\chi(d(x_k,S))\)。
- **Conclusion / Scope**：不要求可积时，起于距离 \(t>0\)、前 \(N\) 个输入留在距离至少 \(t/2\) 且对应输出均满足真误差界，仍有 \(N\chi(t/2)^2\le t^2\)。无误差界时，全局极小近端仍满足 \(\|x_j-x_k\|^2\ge\sum_{i=k}^{j-1}\|x_{i+1}-x_i\|^2\)。
- **Dependencies / Evidence / Related Files**：C267 的全局极小点比较、C419 的步长下界。以 \(E=2\lambda(e_\lambda f-f_*)\) 有 \(s^2\le E(x)\le t^2\)、\(E(x)-E(y)\ge s^2\)，故 \(2I_\chi(\sqrt E)\) 支付实际步长。[证明、留域和跨尺度对照](research/canonical/optimization_proximal_limits.md#opl-gauge-length)。
- **Counterevidence / Objections**：条件不转授给任意次微分包含选根、局部极小点目标或变步包络。C424 在 \(q\in(1/2,1)\) 的发散和长驻留旋转轨道不能由该真实优化类实现。这里只给可积的充分性。\(q\le1/2\) 的真实优化边界和公开先行性另查。

<a id="c433"></a>
## C433-v1 · 同一临界 DR 完整约化隐藏原图正则与弧长

- **Status**：`derived-checked`。实际全局近端、完整约化真残差、原始–对偶变量和长度必要性独立复核。
- **Exact Statement / Objects / Domain / Quantifiers**：固定标量临界 \(L=\gamma=\tau=\alpha=1\) 和 \(0<|z_0|<1\)。对任意连续非减 \(\omega:[0,\infty)\to[0,1]\)、\(\omega(0)=0\)，存在均有下界的 \(C^{1,1}\) 实函数 \(f,g\)，和严格凸强制且唯一最小点为零，分量完整全局极小近端均单值。所有这些分解有同一个完整 DR 映射 \(R(z)=\tfrac12 z-\operatorname{clip}(z,-1,1)\)，全域收缩因子 \(1/2\)，且 \(z_k=(-1/2)^kz_0\)。两个约化真残差和全部约化轨道因此固定。
- **Conclusion / Scope**：实际原始–对偶路径有限长当且仅当 \(\int_0^{|z_0|}\omega(r)\,dr/r<\infty\)。完整原图真误差模为 \(r+\omega(r)\)，以乘法常数和自变量缩放为等价。可取两个分解同有精确弱凸模 \(1\) 与强凸模 \(1\)，一条路径有限长，一条无限长且原图任何正 Hölder 指数误差界都失效。两条路径均收敛到真唯一解。
- **Dependencies / Evidence / Related Files**：C405 临界 CP／DR 坐标及 C425 同约化比较问题。两分量反射复合固定，完整影子为 \((P_f(z),P_f(z)-R(z))\)。真实目标由完整近端的逆函数积分，原图误差模的上界对全部附近原图点成立，下界尺度由全部小输入的实际影子给出。[构造与验算](research/topics/dd2/splitting.md#dd2-dr-objective-shadow)。
- **Counterevidence / Objections**：临界慢例违反一点 Lipschitz 恢复。若首分量近端在访问输入上存在统一 Lipschitz 界，则约化有限长传到两个实际 DR 近端变量。故此例不反驳严格步长或带 Lipschitz 恢复的旧定理。未覆盖一般非分离 CP，也未作公开优先性结论。

<a id="c434"></a>
## C434-v1 · 逐尺度尖锐、同一图全尺度尖锐及轨道取等的严格分层

- **Status**：`derived-checked`。近优边紧性、闭图极限边仍受检、射线全部输出纤维及轨道续接经三席独立重构。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions — A**：固定有限维 \(H=\mathbb R^n,n\ge2,S=\{0\},\lambda=1,U=H,R>0,D_\psi=[0,\infty),\psi(r)=r\)，\(\Phi(0)=0\)，正有理尺度取 \(\Phi=t^2/8\)、正无理尺度取 \(-t^2/8\)。C428 的完整闭图覆盖类在每个 \(t\in(0,R]\) 各有一个算子达到 \(M_\Phi(t)=\sqrt{3/8}\,t\)（有理）或 \(\sqrt{5/8}\,t\)（无理）；见证零集可精确为 \(S\)。但不存在一个固定闭图 \(F\)，在全部 \(\|x\|\le R\) 上完整近端覆盖、其全部完整边满足同一前件，且自身每个正尺度的输出上确界都等于 \(M_\Phi(t)\)。
- **Exact Statement — B**：固定 \(H=\mathbb R^2,S=\mathbb R_+e_1,\lambda=1,U=H,D_\psi=[0,\infty),\Phi=-2t^2,\psi(r)=r/4\)。令 \(u=(\sqrt3/2)e_1+e_2/2\)，\(J=P_S\cup\{(-tu,tu):t\ge0\},F=J^{-1}-I\)。则完整 \(J,F\) 闭、近端全域非空且 \(\operatorname{zer}F=S\)。同一个 \(F\) 在每个正尺度达到 C426 的自由锐值 \(a=t/2\)，特殊边有 \(s=\rho=2t\) 和锚积 \(-2t^2\)。但这个图的全部实际轨道至多两条非驻定边。更一般，对固定该射线且相关边满足同组前件的任意算子，都不存在连续两条正距离取等边：锐边强制输入投影在端点、输出投影在相对内部。
- **Definitions / Dependencies / Evidence**：A 用 C428 同数据逐尺度实现；若同图全尺度锐，取无理 \(t_j\to\) 正有理 \(t_*\) 的近优边，两端因单点目标有界，有限维子列和闭图给违反有理小上界的极限边。B 用 C426 射线锐值；正特殊输出不在目标内、唯一完整前像为负向输入，后继只能投影到 \(S\)，再驻定。[两向完整证明 RC25–RC28](research/topics/dd2/reverse_compensation.md#dd2-sharpness-quantifier-separation)。
- **Conclusion / Scope / Objections**：明确区分 \(\forall t\,\exists F_t\)、\(\exists F\,\forall t\,\exists\text{取等边}\) 和一条实际轨道每步取等。A 的不可存在性依赖有限维、固定单点和完整受检闭图，不能移植到任意非紧零集、无限维或不闭允许子图；B 给同图全尺度取等实例，并证明固定该射线时任意图都不能连续取等，不否定 C400/C411 已核子构造的正面轨道。总体必要性与取等表见 [S02.09](research/topics/dd2/reverse_compensation.md#dd2-compensation-sharpness)，失败机制见 [F153](FAILED_ROUTES.md#f153)。不认定公开新颖性。

<a id="c435"></a>
## C435-v1 · 输出距离与真残差的精确联合代价及全部物理步长

- **Status**：`derived-checked`。三席分别重构代价消元、原残差域和端点，并复读实际正文。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：有限维 \(n\ge2\) 的自由单边类，允许自由选择闭非空 \(S\subseteq\operatorname{zer}F\) 与关系 \(F\)。固定 \(t,a,\rho\ge0,\lambda>0\)、有限有符号 \(\phi=\Phi(t)\)、\(0\in D_\psi\subseteq[0,\infty)\) 及有限原模 \(\psi:D_\psi\to[0,\infty)\)，置 \(u=\lambda\rho,v=\max\{|t-a|,u\}\)。存在具有输入距离 \(t\)、输出距离 \(a\)、完整真残差 \(\rho\) 且某个最近输入锚积至少为 \(\phi\) 的边，当且仅当 \(\rho\in D_\psi,a\le\psi(\rho),a=0\Rightarrow\rho=0\)，以及 \(2\phi+Q_t(a,u)\le t^2\)，其中 \(Q_t(a,u)=\max\{a^2+(t-a)^2,a^2+u^2,u^2+(u-t)_+^2\}\)。
- **Conclusion / Scope**：最小可实现物理步长为 \(v\)，最大可实现锚积为 \(\Gamma_t(a,u)=(t^2-Q_t(a,u))/2=\min\{a(t-a),t^2/4-(u-t/2)_+^2,(t^2-a^2-u^2)/2\}\)，两者同时达到。在非空行令 \(E=t^2-2\phi,B=(t+\sqrt{t^2-4\phi})/2,\alpha=(t-B)_+\)，逐行投影恰为 \(u\le B,\alpha\le a\le\min\{B,\sqrt{E-u^2}\}\)，另保原模和零行；全部可实现物理步长恰为 \([v,\min\{B,\sqrt{E-a^2}\}]\)。给定边的实际步长不可自动替换成 \(v\)。
- **Definitions / Dependencies / Evidence**：C414 同一四点实现、C417 完整纤维反演。代价 \(H(s)=s^2+\max\{a^2,(s-t)_+^2\}\) 在 \(s\ge|t-a|\) 严格递增，消元并展开最大值得 \(Q\)；投影底图加指定边及一个最小残差前像给完整闭覆盖实现，但只认证指定边。[JR1–JR8 证明](research/topics/dd2/joint_relation.md#dd2-joint-exact-cost)、[准确逐行域](research/topics/dd2/joint_relation.md#dd2-joint-projection)。
- **Counterevidence / Objections / Related Files**：\(t=0\) 时 \(Q=2\max(a,u)^2\)，\(a=\rho=0\) 仍可在不同零点间移动；吸收另需条件。精确零集且闭纤维需 \(a=0\Leftrightarrow\rho=0\)，仅精确零集的未达零残差端点另核。C427 自由仿射类有准确附加代价 \(2t(u-t-a)_+\)。这是对已准确自由类的等价表示，不能再降其锐值；相对原正部候选则有完整图严格差距。[对比及 \(L=1,A=3t/4\) 校准](research/topics/dd2/joint_relation.md#dd2-joint-candidate-comparison)。任意正下界完整窗、固定图、指定目标和动态实现不由单边补全转授；未认定公开新颖性。

- **S05.02 同一步势对接**：[JB1–JB4](research/topics/dd2/joint_relation.md#dd2-joint-length-bellman)在原可行输出上取本卡全部步长区间的上端 $c_\Phi(t,a)=\min\{B_\Phi(t),\sqrt{t^2-2\Phi(t)-a^2}\}$，再调用已有 JP18 的有限路径判据。原目标先认证，不删坏行；逐点有限时给整个自由单边池归一 $C=1$ 的最小非负共同支付函数。一般正下界完整窗仅作安全充分约束，非正完整类的共同势必要性才使用已核逐行整窗实现。未将最小可实现位移替代实际成本，也未改变本卡原对象或宣称一般算法可计算性。

<a id="c436"></a>
## C436-v1 · 完整窗的前像长度集合与真残差右闭包过滤

- **Status**：`derived-checked`。全部前像、右端逼近、非空完整类严格增益与非闭纤维反例经独立实际正文复核。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：有限维 \(H\)、固定 \(\lambda,R>0,U=H\)、非空闭 \(S\subseteq\operatorname{zer}F\)，有限有符号 \(\Phi:[0,R]\to\mathbb R\)。对每个 \(d(w,S)\le R\) 的输入，完整 \(J_{\lambda F}(w)\) 的每条边都有某个最近输入锚满足下界 \(\Phi(d(w,S))\)，包含零尺度。定义 \(\mathcal V_\Phi(a)=\{q\ge0:a+q>R\ \text{或}\ \exists\tau\in[0,R],|\tau-a|\le q,\ q^2+\max\{a,|\tau-q|\}^2\le\tau^2-2\Phi(\tau)\}\)。每个实际输出 \(y\) 的 \(a=d(y,S),u=\lambda d(0,F(y))\) 都满足 \(u\in\overline{\mathcal V_\Phi(a)\cap[u,\infty)}\)；残差达到时有 \(u\in\mathcal V_\Phi(a)\)，有限维非空闭纤维足够。
- **Conclusion / Scope**：若受检输出还满足 (JR2) 的原真残差误差界，将该必要门合取 C435 原模联合域再取输出上确界，得到完整窗统一上界；不声称过滤后的域一般可由同一完整图实现。固定 \(\lambda=R=1,\Phi(\tau)=3\tau^2/16,\psi(r)=r/3\) 且唯一改 \(\psi(1/100)=1/2\)，在 \(t=1\) 自由精确值 \(1/2\) 被此门缩至完整类准确值 \(1/4\)，由完整闭覆盖 \(F=3I,S=\{0\}\) 达到。故改进发生于非空完整算子类。
- **Definitions / Dependencies / Evidence**：任一完整图值 \(v'\in F(y)\) 给入边 \(w=y+\lambda v'\)。窗外由距离三角给 \(a+q>R\)，窗内由同锚平方展开给 \(\mathcal V\) 第二支；近极小范数序列从右逼近 \(u\)。严格例的 \(1/4<a\le1/2\) 行强制 \(u=1/100\)，但全部候选入边有 \(q\ge a/3\)。[JR12–JR14 证明及全纤维见证](research/topics/dd2/joint_relation.md#dd2-complete-fiber-filter)。
- **Counterevidence / Objections / Related Files**：不闭纤维不能删右闭包：JR15 的 \(J=I/2\) 加一条窗内边及窗外前像序列，在同一完整窗满足全部前件，输出 \(a=3/4\) 的残差 \(u=1/4\) 不达到且 \(\mathcal V_\Phi(a)=(1/4,\infty)\)。其图非闭，精确零集和全域覆盖仍成立。[完整端点反例](research/topics/dd2/joint_relation.md#dd2-complete-fiber-right-endpoint)。零输出的残差已达到，强制 \(\Phi(0)\le0\)，不自动强制零尺度驻定。若只认证允许子关系或限制位置窗 \(U\)，须重查全部前像是否受检；本命题不转授该量词。一般完整兼容与动态最优仍未由此必要门解决；未认定公开新颖性。

<a id="c437"></a>
## C437-v1 · 最大值的原超水平判据与固定闭图的紧性边界

- **Status**：`derived-checked`。三席独立重构达到条件及紧性证明，实际正文、全部纤维和身份范围均已复核。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions — A**：沿用 C435 的有限维 \(n\ge2\) 自由单边、\(S\subseteq\operatorname{zer}F\)、\(t,\lambda>0\)、有限有符号 \(\Phi(t)\)、\(0\in D_\psi\subseteq[0,\infty)\) 及有限非负原 \(\psi\)，原可行域非空。令 \(m=M_R(t)\)、\(B,E,\alpha\) 如 C421，\(H_c=\{\rho\in D_\psi:\psi(\rho)\ge c\}\)。若 \(m=0\)，真实最大值已经达到；若 \(m>0\)，达到恰需 \(H_m\cap[0,\min\{B,\sqrt{E-m^2}\}/\lambda]\ne\varnothing\)。对任意有限前缀端点 \(w\)，这一命中恰等价 \(q_m<w\)，或 \(q_m=w\in H_m\)，其中 \(q_m=\inf H_m\)、空层下确界为无穷。实际可实现输出值集恰为 \([\alpha,m)\) 或 \([\alpha,m]\)，由上端命中判定；非空单点情形必达到。
- **Conclusion / Scope — A**：残差前缀紧且原模相对上半连续，足以使默认自由类的最大值达到，证明保留原零输出过滤而不误称整个原域紧。若另加精确零集和有限维闭纤维，先求该类自己的正上确界，在同一命中式排除 \(\rho=0\) 后就是达到的充要条件；附加 \(\psi(0)=0\) 后此过滤自动满足。数值正部式与直接物理 G 的达到合同分别见正文 AT 表，不把它们的最大点直接叫原真残差可行点。
- **Exact Statement — B**：固定有限维 \(H\)、\(t\ge0,\lambda>0\)、关系 \(F\)、非空闭 \(S\subseteq\operatorname{zer}F\) 及受检关系 \(\mathcal J\subseteq J_{\lambda F}\)。若 \(X_t\subseteq\{x:d(x,S)=t\}\) 紧，边集 \(\{(x,y):x\in X_t,y\in\mathcal J(x)\}\) 非空且在 \(X_t\times H\) 相对闭，全部这些边又有某个最近输入锚满足共同有限 \(\Phi(t)\)，则这个固定图在这些输入上的最大输出距离达到。依据是物理根使两端有界，有限维和相对闭性使边集紧。
- **Definitions / Dependencies / Evidence**：C414 的步长根、C417 真残差实现及其原超水平首端补证、C435 的逐行投影。正高度命中后选原残差，再实现物理步长；紧性证明先补回不闭的零输出删行，按最大值正或零分别处理。[精确达到合同及区间性](research/canonical/dd2_function_hypotheses.md#fh-attainment-exact)、[紧性充分条件](research/canonical/dd2_function_hypotheses.md#fh-attainment-compactness)、[固定图证明](research/canonical/dd2_function_hypotheses.md#fh-attainment-fixed-graph)。
- **Counterevidence / Objections / Related Files**：AT5 固定 \(\lambda=t=1,\Phi(\tau)=-2\tau^2,\psi(r)=(2-r)_+\)，默认子零集闭图达到 \(m=2\)，精确零集非闭纤维仍以未达真残差零达到，精确零集闭纤维类则只能由完整闭图逼近 2。AT6 的同一个全域连续单值图以无界零集上的切向逃逸使自身输出上确界 \(t/2\) 未达；AT7 的 \(\ell^2\) 范数闭覆盖图甚至在紧单点输入集也只逼近 \(1/\sqrt2\)。[全部纤维与端点](research/canonical/dd2_function_hypotheses.md#fh-attainment-closed-fiber)。紧标量域、闭算子图、真残差下确界达到、输出最大值达到、同图全尺度饱和和轨道取等各有不同量词；不认定公开新颖性。

- **补充证据（S02.F09，不改命题身份）**：[实际取等证书 EQ1–EQ4](research/topics/dd2/reverse_compensation.md#dd2-attainment-certificate)将同一原残差、全部物理步长与输入／输出锚同时还原。EQ3 在正下界 \(t=\lambda=1,\phi=3/16\) 下使原 \(W_+\) 的 max 达到且与准确 \(M_R=1/2\) 同值，真实等号却不存在；同数据正下界完整闭覆盖类也只有这个未达上确界，实际图族逐一核真纤维。原数值最大行 \((a,\rho)=(1/2,3/4)\) 不是准确可行行，单独残差 \(3/4\) 仍可配合法高度 \(1/4\)。另有完整非正窗例在 \(t=1\) 唯一最优残差为 \(1/10\)，取等物理步长却至少 \(1/2\)。C441 的被包含有限预算端点化为原弱层命中 \([0,q/\lambda]\)；相同严格危险层、首端及预算，可以因弱层不同而分别有或没有输出目标等号。均使用本命题与 C435 的原范围，不新增同图或动态量词。

<a id="c438"></a>
## C438-v1 · 严格下降的临界残差右前缀判据

- **Status**：`derived-checked`。三席独立推导并复读实际 SC1–SC8，核原域端点、共同余量、全部真纤维和线性边界。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：固定 \(t,\lambda>0\)、有限有符号 \(\phi=\Phi(t)\)、\(0\in D_\psi\subseteq[0,\infty)\) 及有限非负原模 \(\psi:D_\psi\to[0,\infty)\)。令 \(D_+=[-\phi]_+\)、\(q=\sqrt{2D_+}\)、\(B_+=(t+\sqrt{t^2+4D_+})/2\)、\(E_+=t^2+2D_+\)，\(W_+\) 为原前缀 \(\rho\in D_\psi\cap[0,B_+/\lambda]\) 上 \(\min\{\psi(\rho),\sqrt{E_+-(\lambda\rho)^2}\}\) 的上确界。定义 \(\mathcal H_t=\lim_{\varepsilon\downarrow0}\sup\{\psi(\rho):\rho\in D_\psi,\lambda\rho\le\min(B_+,q+\varepsilon)\}\)，允许值 \(+\infty\)。则 \(W_+<t\) 当且仅当 \(\mathcal H_t<t\)。不要求原模单调、连续、可测、局部有界或最大值达到。
- **Conclusion / Scope**：对于维数至少二、自由闭非空 \(S\subseteq\operatorname{zer}F\) 的原真残差单边类，先核 \(\phi\le t^2/4\) 及存在 \(\rho\in D_\psi\cap[0,B/\lambda]\) 使 \(\psi(\rho)\ge\alpha\)，其中 \(B=(t+\sqrt{t^2-4\phi})/2,\alpha=(t-B)_+\)。其准确 \(M_R<t\) 恰需 \(\phi>0\)，或 \(\phi\le0\) 且 \(\mathcal H_t<t\)。在非正支，每条实际边都满足 \(a<t\) 的较弱充要式是原弱层 \(\{\psi\ge t\}\) 不命中闭前缀 \([0,\min(B_+,q)/\lambda]\)；这允许 \(M_R=t\) 未达。非正完整窗按 C426 的全部合同同样保统一类必要性：整个含零窗上非正、U=H、自由目标、完整覆盖且所有窗内完整边受检，无附加输出位置限制。一般正下界完整窗、固定图及受限目标只自动保充分性。精确零集闭纤维先按自身零残差过滤重算。
- **Definitions / Dependencies / Evidence**：C421 的准确原残差一维式、C422 的非空等值与 C435 的逐行实现。右前缀上若原模有共同余量，前缀之外的平方能量帽也有共同余量；反向以两个帽的间隔迫使临界右前缀原模统一低于 \(t\)。紧原前缀加相对上半连续性可将右极限化为临界闭前缀最大值。全域线性 \(\psi(\rho)=\ell\rho\)、\(L=\ell/\lambda>0\) 恢复 \(D_+/t^2<T(L)\)，两支为 \((1-L)/L^2\)（\(L\le1/2\)）与 \(1/(2L^2)\)（\(L\ge1/2\)），临界等号有实际 \(a=t\)。[精确合同及证明](research/canonical/dd2_function_hypotheses.md#fh-strict-decrease)、[共同余量与逐边严格](research/canonical/dd2_function_hypotheses.md#fh-strict-edge-versus-margin)、[指定目标和线性校准](research/canonical/dd2_function_hypotheses.md#fh-strict-target-calibration)。[S04.01 的对象与轨道复核](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-strict-distance-acceptance)重新核三种严格性及 C418 的正极限边界，不改变本 Claim 的单边身份。
- **Counterevidence / Objections / Related Files**：SC6 的同一个全域连续单值完整图 \(F(u,z)=(0,z/(1+u^2))\)，配 \(\Phi=0,\psi(0)=0,\psi(r>0)=1,R=1\)，所有正距离边严格下降，但每个尺度固定图自身的上确界均为 \(t\) 未达。SC7 的原模在临界闭前缀恒零，右侧跳跃仍使 \(M_R=W_+=t\)；反向漏掉 \(B_+\) 截断又会误读无效域外值。正下界的自由值 \(M_R=t/2\) 由完整 \(F=I\) 达到，而原 \(W_+=t\)。\(\psi=\sqrt r,\Phi=0\) 给 \(\mathcal H_t=0\)，仍有 \(M_R(t)/t\to1\)，故跨尺度 DD1 比例须另核 \(\sup M_R/t<1\)。见 [F155](FAILED_ROUTES.md#f155)。指定 \(A\) 的可认证性仍要求 C430 的 \(M_R\le A\)；不推轨道趋零或长度，不认定公开新颖性。

<a id="c439"></a>
## C439-v1 · 精确曲线复合、受控递推及同单步数据的实际轨道分离

- **Status**：`derived-checked`。三席独立重构有限退出判据，逐式复读实际 IT1–IT13，并核两完整图的全部纤维、锚条件、闭性和续接。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions — A**：固定 \(R>0,A:[0,R]\to[0,R]\)，\(A(0)=0\) 且 \(0\le A(t)<t\) 于每个正尺度，不假设连续、非减或可测。所有 \(A^{\circ n}(t)\to0\) 当且仅当每个 \(0<l<R\) 有 \(\epsilon_l>0\)，使每个 \(u\in(l,l+\epsilon_l)\cap[0,R]\) 存在有限 \(N=N(u,l)\ge1\) 满足 \(A^{\circ N}(u)\le l\)。等价地，对任一 \(0<\epsilon_j<R,\epsilon_j\downarrow0\)，由 \(E_{\epsilon,0}=[0,\epsilon]\)、\(E_{\epsilon,n+1}=E_{\epsilon,n}\cup A^{-1}(E_{\epsilon,n})\) 得到的每组有限层满足 \(\bigcup_{n\ge0}E_{\epsilon_j,n}=[0,R]\)；也等价对每个 \(j\) 存在 \(N_{\epsilon_j}:[0,R]\to\mathbb N_0\)，其零集恰为 \([0,\epsilon_j]\)，且在阈值外沿 \(A\) 严格下降。给定一个初值只要求它进入每组有限层，不需全窗覆盖。
- **Conclusion / Scope — A**：全部不等式路径 \(0\le t_{n+1}\le A(t_n)\) 趋零仍由 C418 的一步右侧门充要刻画，不是上述任意非单调纯复合的必要条件。\(A\) 非减时，归纳 \(t_n\le A^{\circ n}(t_0)\) 使两者等价，并由 \(A^{\circ n}(R)\) 控制全窗。依点有限退出步数不能一般换成邻域共同步数。若脱离下降合同，纯复合趋零也不能反推零值或逐点严格；任意自映射的完整判据另由小区间的最大前向不变子集及其迭代逆像给出。
- **Exact Statement / Scope — B**：存在固定 \(H=\mathbb R^2\times\mathbb R,S=\{0\}\times\mathbb R,U=H,\lambda=1,R=5/4,\psi(r)=r\) 及两个闭图 \(F_{\mathrm g},F_{\mathrm b}\)，其完整近端全域覆盖、所有完整输出纤维非空且闭、精确零集均为 \(S\)，并有同一有符号下界 \(\Phi(t)=t^2/2-A(t)^2\le0\)。这里 \(q=3/4,t_k=1+1/(k+4),a_k=t_{k+1},b_k=(t_k+a_k)/2\)，\(A(t_k)=b_k\)、其他 \(A(t)=qt\)。全部窗内完整边满足最近输入锚下界及 \(a=\psi(\rho)\)，每个固定输入的 \((a,s,\rho)\) 集在两图完全相同。两固定图的逐尺度最大值、准确自由 \(M_R\) 与原两项 \(W_+\) 均为 \(A\)，且原字面 max 良定并处处达到。虽然 \(A^{\circ n}(t)=q^{n-1}A(t)\le q^{n-1}R\) 对 \(n\ge1\)，好图的全部窗内轨道距离趋零，坏图仍有合法无限轨道 \(d(x_k,S)=t_k\downarrow1\)。
- **Definitions / Dependencies / Evidence**：C418 的不等式路径右侧门、完整近端反演与输出真残差定义。A 用递减极限和有限整数秩；B 用 \(J_q(u,v)=(qR_{\arccos(2/3)}u,v)\) 的全域双射底图，加入同一输入上的饱和边与反射影子，坏图再加实际链。每条完整边均有 \(s=a\)，故全部前像等范且真 \(\rho=a\)；附加图沿目标方向逃向无穷保证闭性。链与反射影子保相同锚积及四点距离，但只有链能接上下一特殊输入。[下降合同和有限退出证明](research/topics/dd2/scalar_iteration.md#dd2-composition-exit)、[非减与一步门](research/topics/dd2/scalar_iteration.md#dd2-monotone-composition)、[全部坐标及纤维](research/topics/dd2/scalar_iteration.md#dd2-same-envelope-different-trajectories)。
- **Counterevidence / Objections / Related Files**：任意长但有限的互离尺度链排除交换 \(\forall u\,\exists N\)；两个相同右极限的非减例分别趋零与趋 1，排除仅看右极限等号。B 直接排除把一般非单调的准确包络复合当作实际路径上界，甚至两图每个输入处的距离数据相同。反例的目标非紧、空间有限维三维、完整图允许多值，未声称连续单值受限类也有同样分离。距离窗覆盖和物理留域、纯复合和全部实际选择分别保持；见 [应用合同](research/topics/dd2/scalar_iteration.md#dd2-composition-applications)、[F156](FAILED_ROUTES.md#f156)。不从本命题推出点收敛或长度，不认定公开新颖性。

<a id="c440"></a>
## C440-v1 · 非减下降主曲线的存在、全窗一致性及连续化障碍

- **Status**：`derived-checked`。三席独立推导，随后逐式复读实际 MM1–MM10，核左、右端点及完整图真纤维。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：固定有限 \(R>0\) 与 \(b:[0,R]\to[0,R]\)，不要求连续、单调或可测。各主曲线均为 \([0,R]\) 自映射并支配已选 \(b\)；指定目标、计算界和固定图实际包络分别使用其已认证身份。\(Q_b(t)=\sup_{0\le u\le t}b(u)\) 是支配 \(b\) 的点态最小非减函数。存在非减 \(\widehat b\ge b\)、\(\widehat b(0)=0\)、\(\widehat b(t)<t\ (t>0)\)，当且仅当 \(b(0)=0,Q_b(t)<t\) 对全部正尺度成立。若已知 \(b(0)=0,b(t)<t\)，该严格条件等价每个 \(t\in(0,R]\) 的左侧上极限 \(\limsup_{u\uparrow t}b(u)<t\)，包括闭窗右端。
- **Conclusion / Scope — 迭代及一致性**：存在非减 \(\widehat b\ge b\)，使所有 \(\widehat b^{\circ n}(t)\to0\)，当且仅当上述零值和前缀严格条件成立，并且每个 \(l\in(0,R)\) 有 \(\epsilon_l>0\)，使全部 \(u\in(l,l+\epsilon_l)\cap[0,R]\) 满足 \(b(u)\le l\)。此时可取 \(Q_b\)。同一条件等价全部 \(0\le r_{n+1}\le b(r_n)\) 路径对全窗初值及全部选择一致趋零，由 \(Q_b^{\circ n}(R)\) 统一控制。这是抽象标量路径的必要性，不是任意固定图的必要性。非减比较函数中 \(Q_b\) 的每次复合仍最小，但不宣称为原图的准确多步可达值。\(b(0)=0\) 时 \(\sup_{t>0}Q_b(t)/t=\sup_{t>0}b(t)/t\)，统一 DD1 比例另须此值小于 1。
- **Conclusion / Scope — 连续主曲线**：令 \(Q_b^+(t)=\inf_{t<v\le R}Q_b(v)\ (t<R)\)、\(Q_b^+(R)=Q_b(R)\)。存在右连续非减的零吸收严格下降主曲线，存在连续非减的这种曲线，以及存在严格递增且全部复合趋零的主曲线，三者均等价于 \(Q_b^+(0)=0,Q_b^+(t)<t\) 对所有正尺度成立。令 \(\gamma(u)=u-Q_b^+(u)\)、\(\delta(t)=\frac12\min_{u\in[0,R]}(\gamma(u)+|t-u|)\)，则 \(C(t)=t-\delta(t)\) 为一个连续严格递增的构造，\(b\le Q_b^+\le C<t\) 于正尺度。仅要求严格递增而不要求复合趋零时，不得擅用这个更强必要条件。
- **Definitions / Dependencies / Evidence**：C418 的不等式路径右侧门及 C439 的复合、固定图分离。前缀最小性直接证明；全窗一致性的逆向用靠近未达前缀上确界的任意长有限倒排链；连续构造用紧区间上非负下半连续函数的最小值及 \(1/2\)-Lipschitz 估计。[三层存在判据](research/topics/dd2/scalar_iteration.md#dd2-monotone-majorant)、[全窗一致性](research/topics/dd2/scalar_iteration.md#dd2-majorant-uniformity)、[连续构造](research/topics/dd2/scalar_iteration.md#dd2-continuous-majorant)给完整证明。
- **Counterevidence / Objections / Related Files**：MM8 的 \(b=t^2\) 于 \((3/4,1)\)、其他 \(b=3t/4\) 使全部标量路径逐条趋零却 \(Q_b(1)=1\)；C439 原曲线自身复合一致趋零却其最小非减上界 \(Q_b\) 从 \(R\) 出发的复合趋 1；MM9 的 \(b=3t/4\) 于 \([0,1]\)、右侧 \(b=1\) 已非减且趋零，却无连续严格主曲线。MM8–MM9 有三维仿射目标的完整闭覆盖图实现：全域双射旋转底图加沿零集逃逸的饱和边，所有完整入边 \(s=a\)，故真 \(\rho=a\)，原公式和固定图准确最大值都等于 \(b\)。[障碍及全部坐标](research/topics/dd2/scalar_iteration.md#dd2-majorant-obstructions)、[F157](FAILED_ROUTES.md#f157)。若必须保持预设目标 \(A\)，非减 \(b\le\widehat b\le A\) 存在当且仅当 \(Q_b\le A\)，附加下降条件另核；连续构造不自动位于另给的 \(A\) 以下。空尺度和局部数据不被补成实际零包络，不推出点收敛、有限长度或公开新颖性，见[范围合同](research/topics/dd2/scalar_iteration.md#dd2-majorant-target-scope)。

<a id="c441"></a>
## C441-v1 · 原两项上界的精确反演及真正下降目标的恢复范围

- **Status**：`derived-checked`。三席独立重构后逐式复读 RV1–RV6，核两阈值、全部开闭端及实际完整图范围。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：固定 \(t\ge0,\lambda>0,c\ge0\)、\(0\in D_\psi\subseteq[0,\infty)\) 与有限非负 \(\psi:D_\psi\to[0,\infty)\)，无单调、连续或可测假设。对 \(d\ge0\) 令 \(B_d=(t+\sqrt{t^2+4d})/2,E_d=t^2+2d\)，\(W_d=\sup_{\rho\in D_\psi,\lambda\rho\le B_d}\min\{\psi(\rho),\sqrt{E_d-\lambda^2\rho^2}\}\)。这是非空有限数值式。\(W_d\le c\) 当且仅当对全部 \(\lambda\rho\le B_d,(\lambda\rho)^2+c^2<E_d\) 的原域点有 \(\psi(\rho)\le c\)。
- **Conclusion — 原模的准确预算**：设 \(H_c=\{\rho\in D_\psi:\psi(\rho)>c\}\)。空层时全部 \(d\ge0\) 安全；否则令 \(q=\lambda\inf H_c<\infty\)，\(e=1\) 当且仅当 \(q/\lambda\in H_c\)，\(d_E=(c^2+q^2-t^2)/2,d_B=q(q-t)\)。安全当且仅当 \(d\le d_E\)，或者同时满足 \(q\ge t\) 与 \([d<d_B\ \text{或}\ (d=d_B,e=0)]\)。等价预算为：\(q\le t+c\) 时 \([0,d_E]\)（\(d_E<0\) 则空）；\(q>t+c\) 时 \([0,d_B)\)，恰在 \(e=0\) 时补右端。交界 \(q=t+c\) 由闭能量门包含等号。原有符号证书用 \(d=[-\Phi(t)]_+\) 拉回，仍独立核实际几何非空及字面 max 的全域评价和达到。
- **Conclusion / Scope — 实际目标的反向**：在 C430 的非空默认自由原残差类、\(t>0,\Phi(t)\le0\) 下，C422 给 \(M_R=\min\{B_+,W_+\}\)，所以对任何 \(0\le c<B_+\)，\(M_R\le c\iff W_+\le c\)。特别包含预先指定的 DD2 下降目标 \(c=A(t)<t\)。在维数至少二、非正整窗、\(U=H\)、无额外输出位置限制的自由子零集完整闭覆盖统一类中，对每个 \(0<t\le R\) 均满足 \(0\le A(t)<B_+(t)\) 的预设目标，逐尺度 \(W_+(t)\le A(t)\) 对全部正尺度统一目标仍充要；任一失败尺度由该类的完整图实现，算子可随尺度变化。精确零集且闭纤维先以 \(\widetilde\psi(0)=0\) 过滤，不能沿用未过滤的原 \(W_+\) 必要性。该必要性不自动转授一般正／混合完整窗、固定算子或其他受限目标类。
- **Definitions / Dependencies / Evidence**：C422 的原式与准确值关系、C430 的有符号三门与非空上端、C417/C426 的四点及完整纤维实现。数值逆用严格危险层的下确界逼近与首端归属；真实坏边从 \(W_+>c\) 的危险残差点选取 \(c<a<B_+\)，再由上述实现转为完整真残差，不把自由数值行先称作原算子实际边。[RV1–RV6 完整证明](research/topics/dd2/reverse_compensation.md#dd2-original-envelope-inverse)。
- **Counterevidence / Objections / Related Files**：\(\lambda=1,\Phi=t^2/4,\psi(r)=r,A=3t/5\) 的准确自由值为 \(t/2\)，完整 \(F=I\) 取等，而正部式 \(W_+=t/\sqrt2>A\)。把 \(\Phi\) 改为零，同一固定图仍成功但自由类逆门失败，区分两种必要性错误。精确零集闭纤维类在 \(\psi(0)=1,\psi(r)=0\ (r>0)\) 时只有零输出，未过滤原式仍可为正。能量端由 \(t=1,c=3/5,\rho=4/5\) 的完整边验证；根端由 \(\mathbf1_{[2,\infty)}\)、\(\mathbf1_{(2,\infty)}\) 的不同预算验证。零尺度数值逆有效，实际几何另有 \(-s^2\ge\Phi(0),a\le s\)；严格目标需用自身实际类的 \(M_{\mathcal C}\) 加排除等号，不能误用自由值。RC13/C431 的完整窗障碍和 C418/C439/C440 的跨尺度量词继续保留。本命题不解决一般正下界整窗最佳值、共同轨道取等、有限长度或公开新颖性。

<a id="c442"></a>
## C442-v1 · DD1 原前件的逐边嵌入及零尺度驻定缺口

- **Status**：`derived-checked`。三席分别核原教师稿的精确版本、DD2 前件映射和完整图攻击，再逐式复读实际 D1H1–D1Z5。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions — 嵌入**：教师讨论稿第七节的原版固定 \(H=\mathbb R^n,n\ge1,F:H\rightrightarrows H\)，非空闭 \(S\subseteq\operatorname{zer}F\)，\(\lambda,\ell>0\)、同一局部受检允许边集，\(t=d(x,S),a=d(y,S),s=\|x-y\|\)。每条边 \(x-y\in\lambda F(y)\) 满足 \(a\le\ell\rho\)、\(\rho=d(0,F(y))\)，并存在 \(p\in P_S(x)\) 使锚积至少为一般有符号 \(\Phi(t)\)。另有 \(\sigma_R=\sup_{0<t\le R}[-\Phi(t)]_+/t^2<T(\ell/\lambda)\)。取 \(\psi(r)=\ell r\) 即原样满足 DD2 E0，正尺度兼容作为额外前件保留；由真实图值给 \(\rho\le s/\lambda\)，可进入 G 的直接线性界。原 \(\Phi\)、允许边和实际输出的评价范围不变。
- **Exact Statement — 零尺度反例**：固定 \(H=\mathbb R,S=\{0\},\lambda=\ell=1\)，\(F(0)=\mathbb R\)，\(F(y)=\{-y\}\) 于 \(0<y\le1\)，其余为空。完整 \(J_F(x)=\{0\}\) 于 \(x\ne0\)，\(J_F(0)=[0,1]\)。此 \(F,J_F\) 闭图、近端全域覆盖、精确零集为 \(S\)。取 \(\Phi(0)=-1,\Phi(t)=0\ (t>0)\)，全部完整边满足上述锚条件和线性真误差界，且每个 \(R>0\) 的 \(\sigma_R=0<T(1)\)。对任意 \(0<\epsilon\le\min\{1,R\}\)，\(\epsilon,0,\epsilon,0,\ldots\) 是始终在距离窗内的真实二周期。通过任意缩小 \(\epsilon\)，还能留在任意零点邻域及正输出／残差截断内。因此原字面前件不保证零尺度 \(a\le\kappa t\)、\(s\le Ct\) 或全部已知留域路径的有限长度。原有符号根 \(B_\Phi(0)=1\) 仍有效。
- **Conclusion / Scope — 修订合同**：将正尺度输入比例步长界延到受检零边，必要且充分的是每条受检边 \(x\in S\Rightarrow y=x\)。\(\Phi(0)\ge0\) 是充分证书，有实际零输入覆盖时该证书迫使 \(\Phi(0)=0\)。已有距离吸收 \(a\le A(0)=0\) 或 \(\psi(0)=0\) 均不替代驻定。补明零驻定后可独立使用 \(\Phi_{\rm L}(t)=-\sigma t^2,D(0)=0\) 的 L 副证书，原正尺度兼容选同一个 \(\sigma_R<\sigma<T(L)\)；不能悄改原 \(\Phi(0)\)。原协议固定二次校准自身归零，C400 的 \(D(0)=0\) 及 C285 的反射归零版本不受本反例影响。
- **Definitions / Dependencies / Evidence**：源文为 `research/manuscripts/dd1_2026_11_20/DD1_2026-11-20_教师讨论稿.md` 第七节，提交 `175dacb8d8a73056679d714202ed54bca1d017c8`、blob `a2788c568997631a2e725307e820a316b96a69df`；未回写源假设。零输入唯一最近锚为自身，故锚积等于 \(-s^2\)，正尺度上确界不管 \(\Phi(0)\)。反例完整纤维在零处含零、在正输出 \(y\) 恰为 \(\{-y\}\)，所以 \(a=\rho=y\)。[原句及映射](research/topics/dd2/dd1_recovery.md#dd1-dd2-assumption-map)、[全部纤维、局部二周期及零合同](research/topics/dd2/dd1_recovery.md#dd1-zero-obstruction)。
- **Counterevidence / Objections / Related Files**：反例针对第七节字面前件的含零结论，非对 E0 的反例，也未否定其正尺度部分。只要求正初值不能修复，路径以后仍可碰零再跳出；明确零点停机是新算法合同。C401 的特定耗散前件及 L-tail 的自动留域预算不属于 DD1 原始逐边假设，分别有 \(7t^2/50\) 的完整旋转和局部路径例作分离。已知合法路径、全窗覆盖及极限仍在开 \(U\) 的量词继续分开，见[局部化范围](research/topics/dd2/dd1_recovery.md#dd1-localization-scope)、[F158](FAILED_ROUTES.md#f158)。未将原讨论稿整体改判，也未提前认定后续所有 DD1 分段或算法恢复。

<a id="c443"></a>
## C443-v1 · 固定二次数据在同一射线零集上的全尺度完整图达到

- **Status**：`derived-checked`。三席分别重构完整图、局部量词和反例攻击，再逐式复读 D1O3–D1O5 的真实坐标、完整前像及零点纤维。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：对每个 \(n\ge2,\lambda,\ell>0,\sigma\ge0\)，固定 \(H=\mathbb R^n,L=\ell/\lambda\)、\(\Phi(t)=-\sigma t^2\) 于全部 \(t\ge0\)、\(\psi(r)=\ell r\) 于全部 \(r\ge0\)，以及同一个 \(S_*=\mathbb R_+e_1\)。存在闭图关系 \(F_*:H\rightrightarrows H\)，使 \(\operatorname{zer}F_*=S_*\)、完整 \(J_{\lambda F_*}\) 全域非空且零输入驻定。对每个输入的每个完整输出 \(y\)，某个 \(p\in P_{S_*}(x)\) 满足 \(\langle x-y,y-p\rangle\ge-\sigma d(x,S_*)^2\)，并有 \(d(y,S_*)\le\ell\,d(0,F_*(y))\)。
- **Conclusion / Scope**：令 \(b=(1+\sqrt{1+4\sigma})/2\)、\(m_L(\sigma)=\min\{b,Lb,L\sqrt{(1+2\sigma)/(1+L^2)}\}\)。记 \(t=d(x,S_*),a=d(y,S_*)\)。全部边有 \(a\le m_L(\sigma)t\)，且对每个 \(t>0\) 有同图实际边 \(x=t\bar x,y=t\bar y\) 达到 \(d(x,S_*)=t,a=m_L(\sigma)t\)，并使同锚预算取等。给定任何原点输入/输出邻域及正残差帽，都有其中的任意小取等尺度。这里是 \(\forall(\lambda,\ell,\sigma)\exists F_*\forall t>0\exists\) 取等边，且 \(S_*\) 预先固定；不要求任意一个输入都取等，也不要求取等边接成共同轨道。
- **Definitions / Dependencies / Evidence**：C400/D1F 的三项精确最大值与 C426 固定射线 T4–T5 的最近点实现。在尺度 1 选 \(a_*=m_L(\sigma),s_*>0\) 的最大构形，输入投影为零、\(\|\bar x\|=1\)。取 \(J_*=P_{S_*}\cup\{(t\bar x,t\bar y):t\ge0\}\)，再由 \(F_*(z)=\{(w-z)/\lambda:z\in J_*(w)\}\) 反演。锥的缩放保距离与二次锚积；正 \(t\) 的特殊输出互异且在 \(S_*\) 外，因此完整纤维唯一为 \(\{t(\bar x-\bar y)/\lambda\}\)，在 \(S_*\) 上则有投影恒等前像给残差零。[D1O3–D1O5 完整证明](research/topics/dd2/dd1_recovery.md#dd1-homogeneous-fixed-ray-attainment)。
- **Counterevidence / Objections / Related Files**：特殊单点纤维公式只用于 \(t>0\)；原点仍有投影前像。严格输出锚距支通常仅 \(a<\ell\rho\)，给定 \(\ell\) 无须是该见证的最小常数。\(F_*\) 可有空纤维、完整近端可多值，未升级为连续单值或全对算子类。任意非齐次轮廓、任意指定目标、指定维数一及共同饱和轨道不在结论内；C426 原逐边身份保持，C434/F153 的量词障碍仍有效。一般轮廓的任意小坏尺度由相邻 D1O6–D1O11 独立处理。不认定公开新颖性。


<a id="c444"></a>
## C444-v1 · 同边临界最优常数与全轨道两步终止并存

- **Status**：`derived-checked`。三席先独立重构临界算子与续接障碍，再复读实际 D1A1–D1A6、身份与图记录。位置帽必须先缩开球、再按数值帽缩距离窗的范围异议已修复并复核。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：对每个 \(n\ge2,\lambda,\ell>0\)，令 \(H=\mathbb R^n,L=\ell/\lambda,\eta=1/L\)，固定 \(S_*=\mathbb R_+e_1\)、\(\Phi(t)=-T(L)t^2\) 于全部 \(t\ge0\)、\(\psi(r)=\ell r\) 于全部 \(r\ge0\)。取 C443 在临界的显式图 \(J_*=P_{S_*}\cup\{(t\bar x,t\bar y):t\ge0\}\)，其中两端距 \(S_*\) 均为 1、\(\|\bar x\|=1\)、步长为 \(\eta\)，原算子 \(F_*(z)=\{(w-z)/\lambda:z\in J_*(w)\}\)。对实际完整边定义 \(t=d(x,S_*),a=d(y,S_*),\rho=d(0,F_*(y))\)，残差只在完整输出纤维上评价。
- **Conclusion / Scope**：\(F_*\) 闭图，\(\operatorname{zer}F_*=S_*\)，完整近端全域覆盖且零输入驻定。每条边有 \(a\le\ell\rho\) 及某最近输入锚的内积下界 \(-T(L)t^2\)。每个正尺度都有同图实际边同时取 \(a=t=\ell\rho\) 与锚积 \(-T(L)t^2\)，所以 \(\ell,T(L)\) 分别是整个图的最小有效误差界常数及非负二次缺陷系数，并且在同一边同时最优。任意初值、任意完整近端选择轨道都在至多两条非驻定边后进入 \(S_*\)，总长至多 \((1+1/L)d(x_0,S_*)\)，此总长上界在每个正初始尺度都有特殊选择达到；尽管该图在任意原点邻域没有共同一步因子 \(\kappa<1\)。
- **Definitions / Dependencies / Evidence**：C443 的全尺度完整射线图及 C400 的 \(m_L(T(L))=1\)。[D1A3–D1A6](research/topics/dd2/dd1_recovery.md#dd1-critical-finite-termination)给两支显式坐标、完整残差及全选择证明。若正特殊输出再次成为特殊输入，距离到锥的正齐次性迫使两个参数相等，继而特殊步长为零，与 \(1/L>0\) 矛盾。特殊边后因此只能投影。对 \(U=B(0,\epsilon)\)、\(0<R<\epsilon/\max\{1,1/L-1\}\)，完整 \(U_R\) 不变且保所有小尺度；按给定输入／输出位置邻域先选足够小的 \(\epsilon\)，再缩 \(R\) 适配任意正的真残差／所使用图值帽。仅缩 \(R\) 不能控制沿零射线的全部输入位置。
- **Counterevidence / Objections / Related Files**：零点完整纤维仍含全部投影前像，不能把正尺度单点纤维公式延到零点。低支球本身可不变失败，证明使用上述距离窗。结论是具体完整图的全选择有限终止，不能推广成所有临界图都会终止；[D1S3–D1S8](research/topics/dd2/dd1_recovery.md#dd1-critical-full-operators)另给每个 \(L\) 的真实旋转／二周期失败，双方没有同一目标或同一逐输入数据的声明。C443 的一般 \(\sigma\) 身份不改，C444 是其临界特化产生的独立动力学结论。见 [F153](FAILED_ROUTES.md#f153)。不认定公开新颖性。


<a id="c445"></a>
## C445-v1 · 一维自由闭目标的准确一步值与三段临界门

- **Status**：`derived-checked`。三路先独立推导，随后逐式复读实际 D1X1–D1X10、C445 及 E757。已核三位置、全可行高度的完整实现、零尺度、临界双向拼接和一维凸边界；重复编号、残差量纲及窗口量词均已修正并复核。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：固定 \(H=\mathbb R,\lambda,\ell>0,L=\ell/\lambda,\sigma\ge0\)，允许自由选择非空闭 \(S\subseteq\operatorname{zer}F\)。对每条受检普通近端边 \(x-y\in\lambda F(y)\)，定义 \(t=d(x,S)\ge0,a=d(y,S),s=|x-y|,\rho=d(0,F(y))\)，要求某个同用最近输入锚 \(p\in P_S(x)\) 满足 \((x-y)(y-p)\ge-\sigma t^2\)，且在完整输出纤维上有 \(a\le\ell\rho\)。二次下界也用于受检零尺度，故零输入驻定；比率公式只用于 \(t>0\)。输入、输出及残差无额外固定数值帽；给出任意小局部见证时另明确选窗。
- **Conclusion / Scope — 准确最大值**：令 \(b=(1+\sqrt{1+4\sigma})/2\)，则自由一维类的输出比率准确范围为 \([0,m^{(1)}_L(\sigma)]\)，其中 \(m^{(1)}_L(\sigma)=\max\{L/(1+L),\min(Lb,b-1),\min(L(b-1),b)\}\)。特别，最大值在每个正尺度可由完整闭图、全域非空近端及精确零集 \(S=\operatorname{zer}F\) 的实例实际达到；这是一维自由目标类最小共同上界，不是任意固定 \(F\) 或任意预定 \(S\) 的最优值。公式可有小预算平台，不宣称严格单调。
- **Conclusion / Scope — 严格门与真实边界**：\(m^{(1)}_L(\sigma)<1\iff\sigma<T_1(L)\)，其中 \(T_1=(1-L)/L^2\) 于 \(L\le1/2\)，\(T_1=2\) 于 \(1/2\le L\le1\)，\(T_1=(L+1)/L^2\) 于 \(L\ge1\)。等号最大值为 1，严格越界最大值大于 1。每个 \(L>0\) 的临界还存在一个固定一维完整闭图，精确闭零集在 0 聚集，有一列缩向 0 的显式全选择不变窗，每个窗内都有真实二周期；其正距离恒定、总长无穷。它也满足所有 \(\sigma>T_1\) 的较弱下界。严格侧对始终合法的轨道由 \(s\le bt\) 得有限长度；自动续接另需原覆盖及留域合同。
- **Definitions / Dependencies / Evidence**：D01 的完整图反演、D04 的线性真实误差界，以及从一维最近锚重新推导的 [D1X7–D1X8](research/topics/dd2/dd1_recovery.md#dd1-one-dimensional-exact)。归一化 \(x=0,p=1\) 迫使 \(S\cap(-1,1)=\varnothing\)，逐个输出位置核全部可行距离；负向端点不可行时其候选严格低于基线，不虚构取等。投影底图加边实现完整纤维。临界 [D1X9–D1X10](research/topics/dd2/dd1_recovery.md#dd1-one-dimensional-critical-cycles)逐向核锚与唯一前像，显式分离块保同图、图闭、精确零集和全部输出不变性。C400 的二维反向取等不作为一维证据。
- **Counterevidence / Objections / Related Files**：一维能量取等受共线限制；\(L>1/2\) 的 \(T_1>T\) 不否定原 \(n\ge2\) 的自由类。目标不被暗加凸性：例如 \(L=2,\sigma=1\) 的一维自由闭类准确值 \(\sqrt5-1>1\)，一维自由闭凸类准确值仅 \(2/3\)，正文有全部位置证明及完整线性取等。中段临界二周期的给定 \(\ell\) 有效但可不是最小常数；其作用域从未要求两项常数最小。投影选择可终止，所以失败是存在坏选择，并非所有选择都失败。完整残差始终用未截断纤维；任意固定目标、全对单调性、连续单值或优化来源类另验。参见 [F96](FAILED_ROUTES.md#f96)；未认定公开新颖性。


<a id="c446"></a>
## C446-v1 · 有界严格下降轨道的允许图闭性与认证窗边界分离

- **Status**：`derived-checked`。三路先独立重构，后复读实际 BC1–BC5、对象卡、E758 及验收记录；完整纤维、两种闭性缺口、限点位置和所有选择留域均通过。
- **Exact Statement / Objects / Domain / Quantifiers / Assumptions**：固定 \(H=\mathbb R,S=\{0\},\lambda=\ell=1,R=2\)，在全部非负尺度取 \(\Phi(t)=-2t^2,\psi(r)=r\)。定义连续严格递增满射 \(g(t)=t^2\) 于 \([0,1]\)、\(g(t)=(1+t)/2\) 于 \(t>1\)，令 \(\operatorname{sgn}(0)=0\)、完整 \(J(x)=\{0,-\operatorname{sgn}(x)g(|x|)\}\)、\(F(y)=\{x-y:y\in J(x)\}\)。原算子固定，在两个版本之间不改纤维或残差。
- **Conclusion — 完整母图**：\(F,J=J_F\) 均闭图且处处非空，\(\operatorname{zer}F=\operatorname{Fix}J=S\)，零输入驻定。\(F(0)=\mathbb R\)，正距离输出 \(y\ne0\) 的完整前像唯一；其真残差 \(\rho=s=t+a\)。全部完整边满足 E0 的最近锚下界及线性真误差界，反号边 \((x-y)y=-a(t+a)\ge-2t^2\)，投影边输出距离、真残差和锚积均为零。
- **Conclusion — 两个受检版本**：A 取 \(U_{\mathrm A}=\mathbb R\)，仅从允许图删去 \((1,-1),(-1,1)\)，完整 \(F\) 保持不变。允许关系仍全域覆盖、零驻定，全部正距离允许边严格下降，\([-2,2]\) 对所有选择不变；允许图却不闭。B 取全域允许关系 \(\mathcal J_{\mathrm B}=J\) 和认证开窗 \(U_{\mathrm B}=\mathbb R\setminus\{-1,1\}\)。完整允许图全局闭、全部受检正距离边严格下降，\(U_{\mathrm B}\cap[-2,2]\) 对所有选择不变且覆盖。两版从 \(x^0=2\) 都有合法轨道 \(x^k=(-1)^k(1+2^{-k})\)，其距离趋 1，\(s_k=r_F(x^{k+1})=2+3\,2^{-(k+1)}\to2\)。A 的极限输入留窗而两条极限边不被允许；B 的极限边被完整图允许，但输入不在认证窗。
- **Definitions / Dependencies / Evidence**：D01 的完整图反演、D04 的真实残差定义。正文 [BC1–BC5 的全纤维与逐边证明](research/topics/dd2/scalar_iteration.md#dd2-bounded-closure-boundaries)先核 \(g^{-1}\) 唯一性、闭图、精确零集和所有母边前件，再核两个允许/位置合同；\(g(t)=1\iff t=1\) 保 B 的全部输出留域。首段另重构 C418 的实际强边聚点充分论证，说明反例各缺其中哪一项，而不改 C418 的全部标量路径身份。
- **Counterevidence / Objections / Scope / Related Files**：仅声称存在坏选择，允许投影到零的选择仍可一步终止。反例排除一般充分定理删去允许图闭性或认证窗内聚点条件，不把这两条件称为每个收敛固定图的必要条件。B 在距离恰为 1 时没有受检输入；空层不被赋予实际包络，也不免除 C418 对该正极限阈值的右侧门。两版在 1 右侧均有实际输出 \(g(u)>1\)，故任何支配它们的目标都不满足该门。母近端允许多值，未给连续单值近端受限类的同样结论，未认定公开新颖性。[S04.02 验收](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-distance-zero-acceptance)、[F147](FAILED_ROUTES.md#f147)保存其精确作用。


<a id="c447"></a>
## C447-v1 · 有界最近锚 PPA 不收敛的半阶与线性真误差界见证

- **Status**：`derived-checked`。三路先独立重建两组完整图及轨道，再复读实际 PC1–PC6、CV1–CV3、本卡、E759 和最终验收记录；原残差、初值/窗口量词、聚点集合及两分支性质分离均通过。
- **Exact Statement / Objects / Domain / Quantifiers — 分支 A**：对任意 \(0<c\le1\)，取 \(H=\mathbb R^2\times\mathbb R,\lambda=1,S_{\rm A}=\mathbb R^2\times\{0\}\)。令 \(h(v)=v+v^3\)、\(f(v)=c(\cos\log|v|,\sin\log|v|)\) 于 \(v\ne0\)、\(b(v)=f(h(v))-f(v)\) 于 \(v\ne0\)、\(b(0)=0\)，定义整个原算子 \(F_{\rm A}(u,v)=(b(v),v^3)\)。位置窗 \(U=H\)，原残差域为 \([0,\infty)\)，取 \(\psi_{\rm A}(r)=2\sqrt{r/c}\)、\(\Phi_{\rm A}=0\)。允许关系是完整 \(J_{\rm A}=(I+F_{\rm A})^{-1}\)，不删纤维、边或输出。本卡两分支均记 \(\rho_k=r_F(x^{k+1})\)，始终取完整输出纤维。
- **Conclusion — A 的全图与实际轨道**：\(F_{\rm A}\) 全域连续单值，\(I+F_{\rm A}\) 及完整 \(J_{\rm A}\) 为同胚，精确零集是 \(S_{\rm A}\)，零输入驻定。任意完整边的唯一最近输入锚给 \(t=h(|v|),a=|v|,\rho=s=(\|b(v)\|^2+v^6)^{1/2}\)、锚积 \(v^4-\|b(v)\|^2\ge(1-c^2)v^4\)；全域真误差界成立。故还可取有效下界 \(\Phi_c(t)=(1-c^2)(h^{-1}(t))^4\)，在 \(c<1,t>0\) 时为正。任意 \(R>0\) 的距离窗对全部完整选择不变。对每个 \(u_0\in\mathbb R^2,v_0>0\)，唯一轨道有 \(v_k=v_{k+1}+v_{k+1}^3\)、\(u_k-f(v_k)=u_0-f(v_0)\)，有界且 \(t_k=v_k\downarrow0\)。强聚点集恰为 \(\{(u_0-f(v_0)+c(\cos\theta,\sin\theta),0):0\le\theta<2\pi\}\subset S_{\rm A}\)，故不点收敛。实际 \(s_k=\rho_k\sim c/(2k)\)，总长发散、平方步和有限且不超过 \(t_0^2\)。在指定距离窗内取 \(v_0\le R\)。
- **Exact Statement / Objects / Domain / Quantifiers — 分支 B**：这是另一个图，固定 \(H=\mathbb R^2\times\mathbb R,\lambda=\ell=1,S_{\rm B}=\{0\}\times\mathbb R,U=H,0<R\le1/2\)。在 \(0<t\le R\) 置 \(a_*(t)=t/\sqrt{1+t^2}\)、\(h_*(t)=\sin\log a_*(t)-\sin\log t\)，取 \(\theta(t)=\arccos((t^2+h_*(t)^2)/(2ta_*(t)))\)。定义 \(J_{\rm B}(u,v)=((a_*(t)/t)R_{\theta(t)}u,v+h_*(t))\)，其中 \(t=\|u\|>0\)，并置 \(J_{\rm B}(0,v)=(0,v)\)。在 \(t>R\) 将 \(a_*/t,h_*/t,\theta\) 分别延为其在 \(R\) 的常值。取完整 \(F_{\rm B}=J_{\rm B}^{-1}-I\)，原模全域 \(\psi_{\rm B}(r)=r\)，窗内 \(\Phi_{\rm B}(t)=-D(t)\)、\(D(t)=a_*^2+h_*^2/2-t^2/2\)、\(D(0)=0\)。
- **Conclusion — B 的全图与实际轨道**：\(J_{\rm B}\) 为全域同胚，\(F_{\rm B}\) 连续单值，完整近端恰为 \(J_{\rm B}\)，精确零集 \(S_{\rm B}\)，零输入驻定。每条完整边有 \(\rho=s=a_*\)，全域线性真误差界取等；窗内唯一最近输入锚的内积为 \(-D(t)\)，\(0<D(t)<t^2/2\) 于 \(0<t\le R\)，所有完整输出保距窗。对任意 \(0<t_0=\|u_0\|\le R,v_0\in\mathbb R\)，唯一轨道满足 \(t_k=(t_0^{-2}+k)^{-1/2}\)、\(v_k=v_0+\sin\log t_k-\sin\log t_0\)、\(s_k=\rho_k=t_{k+1}\to0\)。强聚点集恰为 \(\{0\}\times[v_0-\sin\log t_0-1,v_0-\sin\log t_0+1]\subset S_{\rm B}\)，故有界、距离趋零而点不收敛，总长发散；本分支不具有 A 的平方步可和性。
- **Definitions / Dependencies / Evidence**：D01 的普通近端与完整图反演，D04 的完整输出真残差及输出误差界。[PC1–PC6](research/topics/dd2/relaxation.md#dd2-bounded-circular-ppa)给差分的零处连续性、全部纤维、全域半阶界、相位首次越界与实际步渐近；[CV1–CV3](research/topics/dd2/core.md#dd2-bounded-linear-trajectory)给角度良定、全域齐次延拓、逆映射、完整纤维及全部区间聚点。两分支的真实轨道与结论均直接证明，不以数值轨道或抽象标量序列代替。B 额外按 C400 校准的准确自由包络为 \(M_L(t)=\sqrt{a_*^2+h_*^2/2}<t\)，自由预算取等针对 \(M_L\)，与固定图实际目标 \(a_*\) 仅在 \(h_*=0\) 的尺度相等。
- **Counterevidence / Objections / Scope / Related Files**：两分支不是同一数据或同一原图；A 的 \(\Phi\ge0\)、半阶模与平方步可和不转授 B，B 的线性真误差界不转授 A。共同否定一般最近锚类中“距离趋零、有界、渐近正则及所有强聚点入目标足以给点收敛”，不否定全锚 Fejér、单调算子或优化来源等另加结构的定理。A 的半阶长度积分发散，故不反驳 C401/C419；有效正锚下界未声称最优。既有 C400/C402 身份不变。本结果未认定公开新颖性；[S04.03](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-point-convergence-acceptance)、[F138](FAILED_ROUTES.md#f138)、[F139](FAILED_ROUTES.md#f139)记录充分机制和失败范围。


<a id="c448"></a>
## C448-v1 · 渐近正则与距离趋零的两个零端缺口

- **Status**：`derived-checked`。三路独立重构并复读实际 AR1–AR10、身份卡、图边与验收记录；已纠正 D04 原点连续前件的误引，完整纤维、距离窗与选择量词无未决承重异议。
- **Exact Statement / Objects / Domain / Definitions**：两分支分别取 \(H=\mathbb R^2,S=\mathbb R\times\{0\},\lambda=1,U=H\)，完整 \(J(x)=P_S(x)\cup\{x_{k+1}:x=x_k,\ k\ge0\}\)，完整 \(F(y)=\{x-y:y\in J(x)\}\)，允许关系等于 \(J_F=J\)。所用链均为正高度、横坐标严格增加至无穷。定义 \(t=d(x,S),a=d(y,S),s=\|x-y\|,\rho=r_F(y)=d(0,F(y))\)，轨道的 \(\rho_k\) 对应输出 \(x_{k+1}\)。函数只在各自输入距离窗及原残差域评价。
- **Conclusion — 共同完整图**：\(F,J\) 都闭图，完整 \(J\) 全域非空，精确零集为 \(S\)，零输入只有恒等输出。对 \(y\in S\)，\(F(y)=\{0\}\times\mathbb R\)、\(\rho=0\)；对正链输出 \(y=x_{k+1}\)，完整纤维是单点 \(\{x_k-x_{k+1}\}\)，\(\rho=s>0\)；其余纤维为空且不是实际输出。完整近端不被要求单值，原 \(F\) 不被称为处处非空。
- **Exact Statement / Quantifiers / Assumptions — A**：取 \(x_k=(k,2^{-k})\)、\(R_{\rm A}=1\)、\(\psi_{\rm A}(r)=r\) 于全部 \([0,\infty)\)、\(\Phi_{\rm A}(0)=0,\Phi_{\rm A}(t)=-1\) 于 \(0<t\le1\)。E0 对整个 \(U_{R_{\rm A}}\) 的全部完整边成立，且这些边均有 \(a\le t/2\)。对每个该窗初值和全部完整选择，\(t_k\le2^{-k}t_0\)，距离窗不变。但从 \(x_0=(0,1)\) 始终沿链有 \(s_k=\rho_k=\sqrt{1+4^{-k}/4}\to1\)，故不渐近正则。链最近输入锚积为 \(-1+t_k^2/4\)，线性真误差界成立；零驻定不能替代正尺度负缺陷在零端的小性。
- **Exact Statement / Quantifiers / Assumptions — B**：取 \(t_k=1+1/(k+1)\)、\(u_0=0,u_{k+1}-u_k=1/[2(k+1)]\)、\(x_k=(u_k,t_k)\)、\(R_{\rm B}=2\)、\(\Phi_{\rm B}\equiv0\) 于 \([0,2]\)、原 \(\psi_{\rm B}(0)=0,\psi_{\rm B}(r)=2\) 于全部 \(r>0\)。E0 对整个 \(U_{R_{\rm B}}\) 的全部完整边成立，窗内正距离边严格下降，全部选择保持距离窗；有效共同目标为 \(A_{\rm B}(t)=t/2\) 于 \([0,1]\)、\(A_{\rm B}(t)=2-1/t\) 于 \((1,2]\)。从任意窗内初值出发的每条完整选择轨道都渐近正则。但始终沿链从 \(x_0=(0,2)\) 出发有 \(t_k\downarrow1\)、\(u_k=\frac12\sum_{j=1}^k1/j\to\infty\)、\(s_k=\rho_k\sim1/[2(k+1)]\)、\(\sum s_k^2\le3\)、\(\sum s_k=\infty\)。所以存在渐近正则而距离不趋零、点不收敛及无限长的真实轨道。原模的零点值不等于其沿零端小性。
- **Dependencies / Evidence**：D01 的完整近端反演与完整输出真残差定义，以及 core E0 的原误差界量词；不调用 D04 的原点连续 gauge 前件。[AR1–AR10](research/topics/dd2/asymptotic_regularity.md#dd2-asymptotic-endpoint-separation)给共同图闭/零集/全纤维证明，A 的实际锚积与步长，以及 B 的 \(g_k=t_k-t_{k+1}\)、\(h_k=u_{k+1}-u_k\)、\(2h_k^2\le g_k\le h_k\) 和锚积 \(a_kg_k-h_k^2>0\)。B 的全选择正则由“有限步投影即驻定，或永久沿链”穷尽全部选择，未以一个好选择替代全称量词。
- **Counterevidence / Objections / Scope / Related Files**：两分支不是同一 \(F,\Phi,\psi,R\)。两个目标均由固定图直接证明，未宣称给定数据通过自由类反向预算；A 不满足 DD1 的正尺度缺陷兼容门，B 的目标在 1 右侧失败于 C418 的距离趋零门。投影选择可终止，不称全部选择都失败。坏链无界，不否定范数预紧、允许图闭/零驻定或 \(S=\operatorname{zer}F\) 加强后的识别结果，也不覆盖额外连续单值或优化来源类。所有输出残差用完整纤维，空非输出纤维不作为覆盖失败。未认定公开新颖性。[S04.05](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-asymptotic-regularity-acceptance)、[F159](FAILED_ROUTES.md#f159)保存正面条件和失败机制。

<a id="c449"></a>
## C449-v1 · 完整真残差趋零与实际所选值的严格分离

- **Status**：`derived-checked`。三路独立重构并复读实际 RT1–RT5、全部纤维、原模/参数边界、身份卡和图边；所选向量/范数、全部轨道/存在坏链的量词已核，无未决承重异议。
- **Exact Statement / Objects / Domain / Definitions**：固定 \(H=\mathbb R^2,S=\mathbb R\times\{0\},\lambda=1,U=H,R=1\)，\(z_k=(k,2^{-k})\)。完整 \(J(u,v)=\{(u,0),(u,v/2)\}\cup\{z_{k+1}:(u,v)=z_k,\ k\ge0\}\)，完整 \(F(y)=\{x-y:y\in J(x)\}\)，允许关系等于 \(J_F=J\)。令 \(t=d(x,S),a=d(y,S),s=\|x-y\|,\rho=r_F(y)\)，原域 \(D_\psi=[0,\infty)\)，\(\psi(r)=r,\Phi(0)=0,\Phi(t)=-1\) 于 \(0<t\le1\)。
- **Quantifiers / Assumptions / Conclusion — 完整图**：\(J,F\) 都闭，二者处处非空，\(\operatorname{zer}F=S\)，零输入驻定。对所有 \(y=(\xi,\nu)\)，若 \(\nu=0\) 则 \(F(y)=\{0\}\times\mathbb R\)；若 \(y=z_{k+1}\) 则 \(F(y)=\{(0,\nu),(-1,\nu)\}\)；其余点 \(F(y)=\{(0,\nu)\}\)。故全域 \(\rho=d(y,S)=|\nu|\)，真实误差界取等。E0 对整个 \(U_R\) 的全部完整边成立，且这些边有 \(a\le t/2\)；目标 \(A(t)=t/2\) 每尺度由对半边达到。
- **Quantifiers / Conclusion — 实际轨道**：对任意 \(x^0\in U_R\) 及每条完整选择轨道，均可无限续接，\(t_k\le2^{-k}t_0\)、\(\rho_k=r_F(x^{k+1})=t_{k+1}\le2^{-k-1}t_0\)，距离窗不变。但从 \(x^0=z_0\) 永远选择链有 \(x^k=z_k\)、所选 \(v_k=(-1,2^{-k-1})\)、实际 \(s_k=\|v_k\|\to1\)，所以完整真残差趋零不保证所选值或实际步趋零。全部轨道的好残差与存在坏长步轨道是不同量词。
- **Dependencies / Evidence**：D01 的原图反演与完整真残差，E0 的原允许边合同；[RT1–RT5](research/topics/dd2/asymptotic_regularity.md#dd2-true-residual-without-selected-regularity)独立计算全部前像、闭图、零集、锚积和实际链。垂向对半底图与投影底图均闭，特殊链横向逃逸；原 C448-A 的全部边保留，所选链向量不变，而该链正输出的完整残差由原 \(s_k\) 降为 \(2^{-k-1}\)。
- **Counterevidence / Objections / Scope / Related Files**：这是新完整图，不修改 C448 身份；扩图增加可选边及非空纤维，不仅改变一个标量。固定图有效目标不冒充原数据的自由反向预算；本例缺陷不满足 DD1 比例兼容。坏链无界，原关系多值，不反驳额外单值、全对单调、优化来源或选择近极小条件。未认定公开新颖性。[S04.06](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-residual-zero-acceptance)给固定参数正向传递、原模零端的标量充要门及不同参数/评价点边界；[F160](FAILED_ROUTES.md#f160)保存不可逆机制。

<a id="c450"></a>
## C450-v1 · 有限长极限的允许恒等边、认证窗与零值闭性分离

- **Status**：`derived-checked`。三路独立重构并复读实际 ID1–ID7、强/弱识别正文、全部纤维、允许/窗口量词、身份卡及图边；相关范围包含和误差路线已分清，无未决承重异议。
- **Exact Statement / Objects / Domain / Definitions**：固定 \(H=\mathbb R,\lambda=1,S=\{0\},R=2,b_k=1+2^{-k}\)。A/B 共同完整母图 \(J(x)=\{0\}\cup\{b_{k+1}:x=b_k,\ k\ge0\}\cup\{1:x=1\}\)，完整 \(F(y)=\{x-y:y\in J(x)\}\)。原域 \(D_\psi=[0,\infty)\)，\(\Phi=0\) 于 \([0,2]\)，\(\psi(0)=0,\psi(r)=2\) 于 \(r>0\)，输出位置窗 \(V_\psi=H\)。所有距离都针对指定 \(S\)，不改为整个零集。
- **Conclusion — A/B 的共同完整图**：\(J_F=J\) 全域非空，\(J,F\) 都闭；\(F(0)=\mathbb R,F(1)=\{0\},F(b_{k+1})=\{2^{-k-1}\}\)，其余纤维为空。因此 \(Z=\operatorname{zer}F=\{0,1\}\supsetneq S\)。完整原 \(F\) 不被声称处处有值。
- **Quantifiers / Assumptions — A/B**：A 取 \(U=H\)，仅从允许关系删去完整母边 \((1,1)\)，不改完整 \(F\)；B 取 \(U=H\setminus\{1\}\)，允许关系等于完整 \(J\)。两者各自整个 \(U_R\) 的所有允许边都满足 E0，零输入驻定，覆盖非空且所有输出留在各自 \(U_R\)。全部正距离边严格下降，有效共同目标 \(A(t)=0\) 于 \([0,1]\)、\(A(t)=(1+t)/2\) 于 \((1,2]\)。A 的允许图不闭；B 的完整母图闭但极限输入 1 在认证窗外。
- **Quantifiers / Conclusion — A/B 的轨道**：对任意窗内初值及每条允许选择，轨道可无限续接、总长不超过 \(|x^0|\)、实际步与完整真残差趋零、点收敛到 0 或 1。但从 \(x^0=b_0=2\) 永远选择链时，\(x^k=b_k\to1\in Z\setminus S,t_k\to1,s_k=\rho_k=2^{-k-1},\sum s_k=1\)。投影选择可成功，不称全部选择都识别失败。
- **Exact Statement / Conclusion — C 是另一完整母图**：改用 \(J_\flat(x)=\{0\}\cup\{b_{k+1}:x=b_k,\ k\ge0\}\cup\{1:x=3\}\)，\(F_\flat=J_\flat^{-1}-I\)，\(U=H\)、允许全部完整 \(J_\flat\)，其余函数和窗口不变。每个纤维闭，且 \(F_\flat(1)=\{2\}\) 非空，精确 \(\operatorname{zer}F_\flat=S\)。输入 3 在窗外，所以窗内 E0、覆盖、所有选择留域及有限长分类完全保留；同一链强趋 \(1\notin\operatorname{zer}F_\flat\)。完整图缺少 \((1,0)\) 的零值闭性，不继承 A/B 的闭图身份。
- **Dependencies / Evidence**：D01 的完整近端反演和真残差，core E0 的一般原模及允许图量词。[ID1–ID7](research/topics/dd2/target_identification.md#dd2-target-identification-boundaries)逐项给图闭/非闭、全部纤维、唯一遗漏极限对、锚积、工作窗和全轨道长度望远镜。A/B 缺的完整恒等对有 \(a=1>\psi(0)\)，C 的 \((b_{k+1},2^{-k-1})\to(1,0)\notin\operatorname{gph}F_\flat\) 是显式跨点断口。
- **Counterevidence / Objections / Scope / Related Files**：坏链距离趋 1，不反驳闭 \(S\) 加距离趋零的目标识别。指定 \(A\) 来自固定图且失败于 C418 的右侧门，不冒充自由预算或连续比较曲线。原模零端跳跃，不调用 D04 的原点连续 gauge，不符合 C401 的连续零端或 C419 的正位移下界/长度合同。未认定公开新颖性。C446、C448-B 的旧坏轨道分别无整条点极限或无界，身份不变。[S04.07](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-target-identification-acceptance)、[F161](FAILED_ROUTES.md#f161)保存正面识别路线与删项机制。

<a id="c451"></a>
## C451-v1 · 对数强化半阶真残差的非幂点率与长度边界

- **Status**：`derived-checked`。三席独立重构并复读完整旋转/剪切、原真残差、目标认证、渐近常数与临界长度、身份及图边；全类/固定图及两种指定零集已分开，无未解决的致命异议。
- **Exact Statement / Objects / Domain / Definitions**：对每个 \(\beta>0,B>\max\{\beta,1\}\)，取 \(R=e^{-B}\)、\(\lambda=1\)、\(H=\mathbb R^2\)、\(U=V_\psi=H\)、\(D_\psi=[0,\infty)\)。令 \(g(0)=0\)，\(g(a)=a[\log(1/a)]^\beta\) 于 \(0<a\le R\)，窗外冻结 \(RB^\beta\)；\(w(a)=ag(a)\)、\(\psi_\beta=w^{-1}\)、\(\Phi=0\)、预设 \(\varphi_\beta=(a\mapsto\sqrt{a^2+w(a)^2})^{-1}\) 于 \([0,R]\)。所有逆全域存在，实际步和残差用完整原图。
- **Quantifiers / Assumptions / Conclusion — 共同证书**：每个满足上述 \(\Phi,\psi_\beta\) 的 E0 边有 \(w(a)\le\rho\le s\)，从而 \(a^2+w(a)^2\le t^2\)，认证预设 \(a\le\varphi_\beta(t)\)。原模连续严格增且零点为零。两个下述完整图均连续单值、近端全域唯一同胚、零输入驻定，原 \(R\) 距离窗全部选择不变。
- **Exact models / Complete fibers**：旋转 \(F_{\rm rot}(y)=g(\|y\|)R_{\pi/2}y\) 的精确零集 \(S_{\rm rot}=\{0\}\)，实际 \(\rho=s=w(a)\)、最近锚积零，原真误差界及目标同时取等。剪切 \(F_{\rm sh}(u,v)=(-w(a),\operatorname{sgn}(v)w(a)^2/a)\)，\(a=|v|>0\)，零线置零，精确 \(S_{\rm sh}=\mathbb R\times\{0\}\)；最近输入锚为 \((u-w(a),0)\)，锚积零，完整 \(\rho=s=w(a)\sqrt{1+g(a)^2}\)。剪切的实际后继为 \((a\mapsto a+w(a)^2/a)^{-1}\)，严格小于预设 \(\varphi_\beta\)，未声称原误差界取等。
- **Conclusion — 每个正初始距离实际轨道**：从旋转的 \(0<t_0\le R\)，或剪切的任意横坐标和 \(0<|v_0|=t_0\le R\) 出发，均有 \(t_k\downarrow0\)。设 \(\sigma=1\) 为旋转、\(\sigma=2\) 为剪切，则 \(t_k\sim(2^\beta/\sqrt{\sigma})k^{-1/2}(\log k)^{-\beta}\)、\(s_k\sim(2^\beta/\sigma)[k(\log k)^\beta]^{-1}\)。两图实际总长有限当且仅当 \(\beta>1\)；此时 \(\mathcal L_k\sim2^\beta[\sigma(\beta-1)]^{-1}(\log k)^{1-\beta}\)。旋转总点误差为 \(t_k\)，所有 \(\beta>0\) 都趋零；剪切在 \(\beta>1\) 时点误差等价于其尾长，慢于任何 \(k^{-p},p>0\)，而 \(\beta\le1\) 时沿零线逃逸。
- **原模与统一类范围**：\(\psi_\beta(\rho)\sim2^{\beta/2}\sqrt{\rho}[\log(1/\rho)]^{-\beta/2}\)，两图均无任何 \(q>1/2\) 的局部 Hölder 真误差界。令 \(\chi_\beta=(\operatorname{id}+\psi_\beta)^{-1}\)，则 \(\chi_\beta(t)\sim t^2[\log(1/t)]^\beta\)。C401 势在 \(\beta>1\) 时等价于 \([\log(1/t)]^{1-\beta}/(\beta-1)\)，否则发散；模型尾长分别等价于该势的 2 倍和 1 倍。固定这个原模、\(\lambda=1,\Phi=0,U=H\)，在 C420 的含二维自由闭目标、完整真误差界及全距离窗允许覆盖统一类中，全部算子全部轨道有限长当且仅当 \(\beta>1\)。非减目标的复合给统一 \(O(k^{-1/2}(\log k)^{-\beta})\) 距离率；\(\beta>1\) 时势给 \(O((\log k)^{1-\beta})\) 尾长及点误差界，剪切排除全类的正幂点率。一般开 \(U\) 的充分版另保 C401 严格位置预算。
- **Dependencies / Evidence**：D01、core E0、[LG1–LG6 的完整反解与逐式渐近证明](research/topics/dd2/nonpower_rates.md#dd2-log-half-order)、C401 的原积分充分性及 C420 的精确统一类合同。原 \(\psi_\beta\) 在本例严格递增，所用残差代换已核；图值唯一故真实 \(\rho=s\)。求和渐近由正项积分与尾部夹逼，不用数值结果替代证明。 [S05.06](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-nonpower-gauge-acceptance)补核 LG.e15a–LG.e15b 的全窗原逆夹界与显式尾证书；不把渐近比较函数 w 当作准确 χ，原身份和统一类范围不变。
- **Counterevidence / Objections / Scope / Related Files**：旋转与剪切的 \(S\) 不同，仅共享所列标量证书；各分支的点极限及常数不互授。统一类必要性不成为任意固定图、正下界或指定更强目标的必要条件。通用旋转机制来自 C420，纯幂剪切机制与 C399 相接；此身份新增具体对数模与真实率，不改变它们原命题，不认定公开新颖性。这里有限长的非幂剪切不关闭另列的非绝对可和点收敛主问题。[S04.10](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-nonpower-rate-acceptance)分开曲线、原模和上包络范围。

<a id="c452"></a>
## C452-v1 · 有最小有限距离势却不能非减或内点连续规则化的完整 DD2 图

- **Status**：`derived-checked`。三席独立重构全部纤维、原目标、最小归一势及不可规则化障碍，并逐式复读实际终稿、身份和图边；无未关闭致命异议。
- **Exact Statement / Objects / Domain / Definitions**：固定 \(H=\mathbb R^2,\lambda=1,R=5/4,U=V_\psi=H,D_\psi=[0,\infty)\)，\(S=\{p_n=(0,10n):n\ge1\}\)。令 \(\epsilon_n=2^{-n-3},t_n=1+\epsilon_n,a_n=1+3\epsilon_n/4\)，\(x_n=p_n+(t_n,0)\)，\(y_n=p_n+(t_n/2,\sqrt{a_n^2-t_n^2/4})\)。完整 \(J=P_S\cup\{(x_n,y_n)\}\)，\(F(y)=\{x-y:(x,y)\in J\}\)。原 \(\psi(r)=r\)；\(\Phi(t_n)=t_n^2/2-a_n^2,\varphi(t_n)=a_n\)，其余工作尺度取 \(\Phi(t)=0,\varphi(t)=t/\sqrt2\)。
- **Quantifiers / Assumptions / Conclusion — 原图与轨道**：F 闭图、完整预解式为全域非空 J、精确 \(\operatorname{zer}F=S\)。所有受检边满足每边同一最近输入锚的原有符号下界及完整真误差界；原数据认证全部同数据边 \(a\le\varphi(t)<t\)（正尺度）。特殊输出唯一前像给 \(\rho=s=a_n\)，零输出真残差0。原 R 距离窗全选择不变，零驻定；该固定图每条实际轨道至多两条非驻定边、总长不超过 \(2t_0\)。
- **Conclusion — 势及不可规则化**：该固定图全部受检边的最小归一 \(C=1\) 非负支付函数为 \(\Theta_*(t_n)=2a_n\)、其余 \(\Theta_*(t)=t\)，含 \(\Theta_*(0)=0\)，并有 \(t\le\Theta_*(t)\le2t\)。对任意固定 \(0<C<\infty\)，不存在处处有限实值的非减 Θ 支付全部边，也不存在在内点1有有限右极限的这种 Θ。因此内点连续、可微、有限凹或在 \([1,t_1]\) 有限变差的替代均被排除；这些否定不要求 Θ 非负。最小性若写成任意 C，比较的是支付函数 CΘ。
- **Dependencies / Evidence**：D01、E0、有限路径势差与投影完整反演；[PR4–PR6 的全部构造与证明](research/topics/dd2/potential_regularity.md#dd2-potential-regularization-obstruction)。\(a_n\notin\{t_j\}\) 使实际特殊边无法续接；\(t_{n+1}<a_n<t_n\) 让非减性产生人工零成本桥，N 条步的支付被强制压到同一有限势差下。内点连续性与每条成本趋1直接冲突。无数值实验或外部未核定理作证明。
- **Counterevidence / Objections / Scope / Related Files**：目标 S 闭离散且非凸，原 J 多值，原 Φ/φ 不要求正尺度连续；Φ 全窗有界且 \(D(t)<t^2/2\)，但缺陷比趋临界，任何实际步下界都不能满足 C419 的统一严格吸收。坏尺度在1，缩至 \(R'\le1\) 可用规则势 t；任意 \(R'>1\) 仍含无限坏尾。Θ* 的存在及最小性属于此固定完整图的精确边池，不授整个原数据类共同势。C278 无任何距离势的旧身份不变。本结果不认定公开新颖性，不转授闭凸目标、连续单值近端或优化类。[S05.05](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-potential-regularity-acceptance)、[F148](FAILED_ROUTES.md#f148)记录范围。


<a id="c453"></a>
## C453-v1 · 原 F1 不变时删除 F2 的混合长度势

- **Status**：`derived-checked`。三席已独立重构并逐式复读实际终稿的三分支、原逆域、完整剪切、身份与图边，零输入及原目标范围均已核，无未关闭实质异议。
- **Exact Statement / Objects / Domain / Definitions**：固定实 Hilbert H、非空闭 \(S\subseteq\operatorname{zer}F\)、\(\lambda,R>0\)、开 U 和在 \(U_R\) 非空的允许完整近端子关系。每条边保 E0 的同一最近输入锚和完整真残差 \(\rho\in D_\psi\)、\(a\le\psi(\rho)\)。含零区间 \([0,r_*]\subseteq D_\psi\) 上原 \(\psi\) 连续严格增、\(\psi(0)=0\)，\(R/2\le\psi(r_*)\)；区间外无单调要求。置 \(q(t)=\lambda\psi^{-1}(t/2)\)、\(P(t)=\int_0^t u/q(u)\,du\)。同一原数据在 \([0,R]\) 满足 \(D\ge0,\Phi\ge-D,D(0)=0\)，正尺度原 F1 为 \(D(t)\le q(t)^2/4\)，且 \(P(R)<\infty\)。
- **Quantifiers / Conclusion**：不要求 F2 \(\lambda\psi^{-1}(t)=o(t)\)。固定 \(\alpha=16\sqrt3/3,\beta=3+2\sqrt3\)，\(W=\alpha P+\beta q\) 为有限非负连续归零势。每条允许边正尺度 \(a<t\) 且 \(s\le W(t)-W(a)\)，零输入 \(s=a=0\)。任意 \(x^0\in U_R\) 满足 \(W(t_0)<d(x^0,U^c)\) 时，全部允许轨道可续留域、有限长、趋于 \(S\cap U\) 中一点，尾长至多 \(W(t_k)\to0\)。F 无须闭图。预设目标仍另认证，FI18 只提供安全候选而非强改原目标。
- **Proof obligations / Dependencies / Evidence**：[FI3–FI4](research/topics/dd2/original_f_conditions.md#dd2-original-f1-without-f2)以原残差反证阈值 \(a\ge v\Rightarrow s\ge\lambda\psi^{-1}(v)\)，先证 \(a<t\) 再评价 q(a)，不在域外调用逆或原模；三种步分别由 P、P、q 的同一步差支付。零驻定、距离正极限排除、首个出界步和尾预算独立证明。[FI1–FI2](research/topics/dd2/original_f_conditions.md#dd2-original-integrability-equivalence)另证 F3 的非增可积主函数与 P 可积等价，共同小窗的 \(\chi_\Sigma\) 积分也同敛散，无 F2；此等价不把两套吸收合同混同。
- **Strict range witness**：[FI5](research/topics/dd2/original_f_conditions.md#dd2-f1-mixed-potential-example)固定 \(\lambda=1,\psi(r)=r^2,\Phi=-t/8,D=t/8,R=1/8,U=H=\mathbb R^2,S=\mathbb R\times\{0\}\)，原数据认证预设 \(\varphi=t/2\)。完整连续单值 \(F(u,v)=(-\sqrt{|v|},7v)\)，唯一全域近端 \(J(u,v)=(u+\sqrt{|v|/8},v/8)\)，真实 \(a=t/8,\rho=s=\sqrt{t/8+49t^2/64}\)，精确零集、原锚和覆盖均成立。F1 取等、F3 成立，F2 失败；尾长等价 \(\sqrt{t_k}/(\sqrt8-1)\)。P 的 \(t^{3/2}\) 量级不能独自支付，q 项有实际内容；同窗 \(2D>s^2\) 使任何有效步下界都无法恢复该固定 D 的 C419 严格吸收。
- **Counterevidence / Objections / Scope / Related Files**：不是原可积性门的严格弱化，也不证明 F1 必要或上述常数最优。原 F2 仍是历史陈述的一部分，新结果不改写原稿；只核现存转录及独立证明，未声称重读缺失的 509 行原附件。更强原目标、一般非可逆局部模、非精确或变参数算法需各自前件。与 C424 消失余量机制分别使用；[S05.07](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-integrability-weakening-acceptance)给完整分类，不认定公开新颖性。

<a id="c454"></a>
## C454-v1 · 任意原误差模的零缺陷完整统一类长度充要门

- **Status**：`derived-checked`。三席已独立重构并复读实际终稿、身份和图边，原域选点、壳链、桥与首点辅助前像、完整纤维、闭性及范围均核，无未关闭实质异议。
- **Exact Statement / Objects / Domain / Definitions**：固定 \(\lambda,R>0\)、\(0\in D_\psi\subseteq[0,\infty)\)、任意有限非负原 \(\psi:D_\psi\to[0,\infty)\)；不要求原模可测、连续或非减。\(b_\psi(t)=\inf_{\rho\in D_\psi}\max\{\lambda\rho,t-\psi(\rho)\}>0\) 对 \(0<t\le R\)，\(I_b(t)=\int_0^t u/b_\psi(u)\,du\)。b 非减、1-Lipschitz、\(0\le b\le t\)，正性强制原零前缀趋零及 \(\psi(0)=0\)。
- **Quantifiers / Assumptions / Conclusion**：在 \(\Phi=0,U=V_\psi=H\) 的全体 E0 对象类中，空间包含 \(\mathbb R^2\)，不另删满足前件的对象；每对象有固定非空闭 \(S\subseteq\operatorname{zer}F\)、同一允许关系全距离窗非空覆盖、每边同一最近输入锚、完整真残差原域与原误差界。则 \(I_b(R)<\infty\) 恰等价于每对象从任意 \(t_0\le R\) 出发的每条允许轨道有限长。充分侧给共同势 \(2I_b(t)\) 与距离趋零、点识别；必要侧已在全部二维、精确单点零集、闭完整图且全部近端允许的子类内实现，故该更小完整类也有同一等价。
- **Actual countermodel / Complete fibers**：若 \(I_b=\infty\)，[IZ2–IZ5](research/topics/dd2/irregular_zero_defect_length.md#dd2-irregular-zero-defect-length)取 \(u_j=R2^{-j}\) 的 \(b(2u_j)\le u_j/16\) 好壳，原域选 \(\rho_j\) 满足下确界两倍近极小，\(0<d_j=\lambda\rho_j\le u_j/8,\psi(\rho_j)\ge15u_j/8\)。每壳 \(N_j=\lfloor7u_j^2/(16d_j^2)\rfloor\) 个垂直锚取等旋转步，从半径 u_j 到至少 \(3u_j/4\)，桥连下一好壳；各首点的垂直辅助前像使桥输出完整残差为 \(\rho_j\)。加全域投影到零的底图，线性反演得闭 F、全部完整 J 覆盖、精确 \(\operatorname{zer}F=\{0\}\)、零驻定及窗不变。所有非零纤维逐项列明，特殊边仅积于 \((0,0)\)。同一个真实壳链点趋零而总长至少 \(\sum_{j\in\mathcal G}7u_j^2/[64b(2u_j)]=\infty\)；后续首点给任意小坏初点。投影选择仍可终止，不宣称每个初值或全部选择坏。
- **Preset target / Nonpositive extension**：所有零缺陷原边满足连续非减安全界 \(A_b(t)=\sqrt{t^2-b(t)^2}<t\)，不是声称最优包络；预设 \(\varphi\ge A_b\) 保上述好坏侧，任何已对全原类认证的目标亦保见证，更小筛选须另核。若固定 \(\Phi\le0,\Phi(0)=0\) 且同一 b 满足全窗 \(2[-\Phi]_+\le(1-\delta)b^2,0<\delta\le1\)，C419 充分与本零锚坏图又给该固定非正下界完整类的同一充要性。
- **Dependencies / Evidence**：D01/E0、C419 的正非减下界支付、C429 的原域下确界及正性；[IZ1–IZ6](research/topics/dd2/irregular_zero_defect_length.md#dd2-irregular-zero-defect-length)直接给二进制筛壳、有限坐标链、桥/辅助前像及闭完整反演。必要侧不调用单调原模、残差代换、数值观察或未经证明的标量路径提升。积分有限、共同非负有限支付势、逐图这种势及全部实际路径有限长在此类也等价。
- **Counterevidence / Objections / Scope / Related Files**：[IZ19–IZ20](research/topics/dd2/irregular_zero_defect_length.md#dd2-irregular-length-scope)原 Borel 模仅在 \(r=4^{-j}\) 取 \(\sqrt r\)、其余零，\(\int(\psi/r)^2=0\) 而 \(b(t)\le4t^2\)、真实坏图仍有无限长，排除把连续非减分支平方积分公式外推。必要性不授正 \(\Phi\)、任意固定图、更强原目标、一维单点、连续唯一近端或最小化结构；一般负缺陷无严格吸收时原积分单独不足充分。F 可有空值、J 可多选是构造的明确范围。C420 原连续模和更规则旋转不被改名；b 退化为零的情况未在此处理。[S05.07](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-integrability-weakening-acceptance)只关闭这些准确范围，不认定公开新颖性。


<a id="c455"></a>
## C455-v1 · 完整 DD1 的可观察停止余量、自由类一步锐值与具体内层成本

- **Status**：`derived-checked`。两位独立重构者分别核过归一化消元及旧结果覆盖，另有完整正文冷读；主代理逐项核全图见证、零输入、局部帽、十步证明与换参数公式。公开新颖性、实际应用优势和相对总成本优势均未认证。
- **Objects / Domain / Quantifiers / Assumptions**：有限维实 Hilbert 空间，固定原 \(F,\lambda,\ell>0\)、非空闭 \(S\subseteq\operatorname{zer}F\)，全输入有覆盖的受检 \(\mathcal J\subseteq J_{\lambda F}\)。对每条允许边 \(u\mapsto y\) 认证完整真界 \(a=d(y,S)\le\ell r_F(y)\) 与某最近输入锚的 \(\langle u-y,y-p\rangle\ge-\sigma d(u,S)^2\)，含零尺度，\(\sigma\ge0\)。不要求全锚、图单值或单调。局部版本另需候选受扰输入认证、独立绝对帽及严格有限前缀预算。
- **Definitions / Exact Statement**：\(L=\ell/\lambda,c=1+2\sigma,b=(1+\sqrt{1+4\sigma})/2,h=\max\{1/b,\sqrt{(1+L^2)/c}\},m=L/h<1\)，等价 DD1 严格兼容。给定 \(m<\kappa<1\)，令 \(\delta_\kappa=h-L/\kappa>0\)。全部真实图候选 \(w\in F(y),u=y+\lambda w,y\in\mathcal J(u)\) 只要满足 \(E=\|u-x\|\le\delta_\kappa s,s=\lambda\|w\|\)，就有 \(d(y,S)\le\kappa d(x,S)\) 及 \(\|y-x\|\le C_\kappa d(x,S)\)，\(C_\kappa=b(1+\delta_\kappa)/(1-b\delta_\kappa)\)。精确种子全部通过、零输入仅自身，故全部接受轨道有几何距离、尾长 \(\le C_\kappa d(x^k,S)/(1-\kappa)\) 和 \(S\) 中点极限。
- **Sharpness / Scope**：维数至少二维、自由闭目标完整图类中，\(\delta_\kappa\) 是只依赖 \((L,\sigma,\kappa,s)\) 的统一规则 \(E\le\delta s\) 保证所有接受边目标的最大系数。两支由投影底图加一条边的完整闭图达到，精确零集、完整真残差与全域近端覆盖均显式核查。它不是每个固定图的最优系数，也不是完整轨道收敛门的必要性。
- **Conclusion / Evidence**：保能量的系数不小于 C275 的 \(1/b-L/\kappa\)，能量支严格活动时严格较大。同数据的锐平方耗散系数为 \(\beta_*=h^2-L^2\)，而 \(\delta_\kappa\to h-L>\beta_* /(1+2L)\)，故存在被新门接受而被所有 I13 门拒绝的误差系数。\(\Phi=0\) 的一般非减模可用 \(g(s)=\sqrt{s^2+\psi(s/\lambda)^2}-\psi(s/\lambda)\)，相较 I13 放宽至多 \(25\%\)，不改变已有 Hölder 锐幂及首项常数。
- **Concrete algorithm**：\(F=-7I/32-5\sqrt{39}K_{90}/32,\lambda=\ell=1,S=\{0\}\)，完整真残差 \(\|y\|\)，\(\sigma=7/50,h=5/4,m=4/5\)。预设 \(\kappa=9/10\) 时允许 \(E\le5s/36\)。真实图 Richardson 内层 \(y_0=x,y_{j+1}=y_j-(y_j+F(y_j)-x)/2\) 在非解输入至多十次更新、十一次 \(F\) 评价；零输入显式驻定。外步数及 \(11N\) 评价上界按正文给出。固定该原 \(F\) 的 \(\lambda\) 族有 \(D_\lambda^2=1-7\lambda/16+\lambda^2\)，精确收缩恰需 \(\lambda>7/16\)，目标 \(1/D_\lambda<\kappa<1\) 的预算为 \(E\le(D_\lambda-1/\kappa)\|F(y)\|\)。十步成本仅在 \(\lambda=1\) 证明。
- **Dependencies / Counterevidence / Related Files**：[RM1–RM16 完整证明及价值边界](research/topics/dd2/inexact.md#dd1-observable-margin)、[有限复算](research/code/dd1_robust_margin/README.md)。几何依赖 C285/C435，接受原理已见 UI4–UI6；零缺陷线性和上述具体模型由 C283 直接覆盖，C406 已有一般势/可观察准则，故没有新收敛原理或排除全部旧方法的证据。E01–E03 只获明确子类进展，未整体完成。见 [F162](FAILED_ROUTES.md#f162)。

<a id="c456"></a>
## C456-v1 · 精确原幂模下有限与无限长度的全域连续双图

- **Status**：`derived-checked`。三席已独立重构并逐式复读实际正文、身份、图边、审计与地图；完整纤维、原目标、实际路径及势否定量词均已核，无未关闭致命异议。
- **Exact Statement / Objects / Domain / Definitions**：对每个实 \(m\ge2,R>0\)，固定 \(H=\mathbb R^2,S=\{0\},\lambda=1,U=V_\psi=H,D_\psi=[0,\infty)\)，原 \(\psi_m(\rho)=\rho^{1/m},\Phi=0\)，预设 \(\varphi_m=(a\mapsto\sqrt{a^2+a^{2m}})^{-1}\) 于 \([0,R]\)。令 \(Q=R_{\pi/2}\)、\(F_{\rm rad}(y)=\|y\|^{m-1}y\)、\(F_{\rm rot}(y)=\|y\|^{m-1}Qy\)，全部完整近端允许。
- **Quantifiers / Assumptions / Complete fibers**：两算子全域连续单值、精确零集 S，\(I+F\) 为全域同胚，完整 J 唯一、零输入驻定、每个 R 距离窗不变。每个输出的完整真残差满足 \(\rho=s=a^m\)、\(a=\psi_m(\rho)\)；每个 \(\rho\ge0\) 都在全输出域实现，故任何有效全域真误差模逐点不小于原 \(\psi_m\)，任意局部更高 Hölder 指数 \(q>1/m\) 均不可能。共同 E0 数据给 \(a^{2m}+a^2\le t^2\)，所以预设目标由原数据认证；旋转取等，径向正尺度严格小于它。实际锚积分别为 \(a^{m+1}\) 和0，不宣称两图最紧锚下界相同。
- **Conclusion — 实际路径和候选门**：两图任意初点都点趋0。径向所有真实轨道满足 \(s=t-a\)、总长 \(t_0\)、尾长 \(t_k\)，\(\Theta(t)=t\) 精确支付；旋转每个 \(t_0>0\) 的唯一真实轨道满足 \(t^2=a^2+a^{2m}\)、\(s=a^m\)，总长无限，零初点另驻定。共同 \(\chi_\Sigma=(\operatorname{id}+\psi_m)^{-1}=b_\psi\) 有 \(\chi_\Sigma(t)\sim t^m\)，故每个正上限的 \(\int t/\chi_\Sigma\) 发散；D=0 的严格吸收成立，原 F1/F2 成立而原 F3 失败。径向实际步恰为 \(\chi_\Sigma(t)\)，所以对该固定图任何正可测有效输入尺度步下界 \(\widetilde b\)，\(\int_0^R t/\widetilde b(t)\,dt=\infty\)。
- **Proof obligations / Dependencies / Evidence**：D01/E0；[FG1–FG19](research/topics/dd2/finite_length_countermodels.md#dd2-sharp-gauge-finite-length-pair)直接反解两完整图、核全部纤维、原残差域、原目标和零尺度。FG18 以 \(2\int_a^t u^{1-m}du\le s\) 沿同一真实旋转拼壳，证明发散；径向同射线直接望远镜。\(f(y)=\|y\|^{m+1}/(m+1)\) 凸且 \(\nabla f=F_{\rm rad}\)，FG19 给每个子问题的全局唯一最小化证明。
- **Counterevidence / Objections / Scope / Related Files**：排除的是有效步下界积分模板，不是全部距离势。径向特有方向及正实际锚信息未被共同 \(\Phi=0\) 保留，因此不反驳 C420/C454 的完整统一类必要性。精确模有限长度的现象在 C278 的多值例已有，本身份保存全域连续单值、凸近端正侧及双图比较，不认定公开新颖性。C457 另给精确静态数据下的下有界距离势障碍，C278 更强的全部有限实值距离势否定不移用。[S05.08](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-finite-length-candidate-failures)与 [F148](FAILED_ROUTES.md#f148)记录各层区别。

<a id="c457"></a>
## C457-v1 · 连续完整角度图的有限长度与下有界距离势障碍

- **Status**：`derived-checked`。三席已独立重构并逐式复读实际正文、身份、图边、审计与地图；完整纤维、原目标、实际路径及势否定量词均已核，无未关闭致命异议。
- **Exact Statement / Objects / Domain / Definitions**：对每个实 \(m\ge2,R>0\)，固定 \(H=\mathbb C\cong\mathbb R^2,S=\{0\},\lambda=1,U=V_\psi=H,D_\psi=[0,\infty)\)，原 \(\psi_m(\rho)=\rho^{1/m},\Phi=0\)，预设 \(\varphi_m=(a\mapsto\sqrt{a^2+a^{2m}})^{-1}\) 于 \([0,R]\)。令 \(\beta(\theta)=\pi(1-\cos\theta)/4\)；对 \(x=te^{i\theta}\ne0\) 唯一取 \(a>0\) 解 \(t^2=a^2+2a^{m+1}\cos\beta(\theta)+a^{2m}\)，置 \(\alpha(a,b)=\arg(1+a^{m-1}e^{ib})\)、\(Jx=ae^{i[\theta-\alpha(a,\beta(\theta))]}\)、J0=0，取完整 \(F=J^{-1}-I\)。
- **Quantifiers / Assumptions / Complete fibers**：J 为全空间同胚，F 全域连续单值，全部完整近端唯一且恰为 J，精确零集 S、零驻定及所有 R 距离窗不变。每个实际输出满足 \(\rho=s=a^m\)、\(a=\psi_m(\rho)\)，原模在全输出域逐点最小。每个正输入尺度 t，在该同一图全部角度间的最小锚积为0、最大输出为 \(\varphi_m(t)\)、最小步为 \(\chi_\Sigma(t)=(\operatorname{id}+\psi_m)^{-1}(t)\)。前两项同时且仅在输入角 \(\pi\) 模 \(2\pi\) 取等；最小步在角0实现。预设目标亦由共同原 E0 数据认证，不只是固定图实现。
- **Conclusion — 真实状态预算**：所有真实轨道有限长且点趋0。实际主角 \(\theta_k\in[0,2\pi)\) 沿轨道非增且不跨接缝，零点约定角0；\(V(0)=0,V(te^{i\theta})=t(1+\theta)\) 满足每条真实边 \(s\le V(x)-V(y)\)，故全部尾长 \(\mathcal L_k\le(1+\theta_k)t_k\le(1+2\pi)t_k\to0\)。V 在正实轴角接缝不连续，但零端归零且为有效位置势；不声称常数最优。
- **Conclusion — 距离判据失败的准确量词**：\(\int_0^\epsilon t/\chi_\Sigma(t)\,dt=\infty\)，任何正可测有效实际步下界的同类积分也发散。不存在有限实值 \(\Theta:[0,R]\to\mathbb R\)、有限正常数 C，满足 \(\inf_{0<t\le R}\Theta(t)>-\infty\) 且对该固定图全部边 \(s\le C[\Theta(t)-\Theta(a)]\)。特别没有有限非负距离支付势；在零端有有限极限的有限距离势亦被排除。没有排除所有有限实值势：\(W_R(t)=2\int_R^t u/\chi_\Sigma(u)\,du\) 于正 t，\(W_R(0)=0\)，确实支付全图，但趋 \(-\infty\) 而不能给长度预算。
- **Proof obligations / Dependencies / Evidence**：D01/E0、C456 的逐壳积分；[AG1–AG20](research/topics/dd2/angular_length_obstruction.md#dd2-angular-length-obstruction)核 \(0\le\partial_b\alpha<1\)、固定输出半径的角映射导数至少 \(1-\pi/4\)，由此给圆接缝及全域连续反演、完整纤维和精确锚/模/目标。弦长被实际角差控制，得到 V 的同一步支付。精确距离投影含 \(u_{k+1}=\varphi_m(u_k),\sigma_k=u_{k+1}^m\) 的无限成本尺度链，每条来自同一图，故下有界距离势望远镜矛盾；该链不能提升为真实轨道，因为正尺度最大输出强制输入角 \(\pi\)，而后继角已严格小于 \(\pi\)。
- **Counterevidence / Objections / Scope / Related Files**：不把投影伪链称为真实坏轨道；真实角度是续接必须继承的状态。C278 排除任何有限实值距离势的更强结论属于另一对象；本例的结构更连续，但否定量词较窄。C420/C454 的同数据完整统一类仍含真正无限长旋转，固定好图不反驳其必要性。无最小化、单调、无分支连续 V、常数最优或公开新颖性认证。[S05.08](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-finite-length-candidate-failures)、[F148](FAILED_ROUTES.md#f148)和 C456 共同记录范围。

<a id="c458"></a>
## C458-v1 · 零缺陷原模类的准确旋转尾、四倍证书与最佳首项

- **Status**：`derived-checked`。三席已独立重构并逐源冷读实际数学正文、身份、图边、审计和地图；原域、完整纤维、全尾及各上确界量词核准，无未关闭实质异议。
- **Exact Statement / Objects / Domain / Assumptions**：固定 \(\lambda,R>0\)，原 \(\psi:[0,\infty)\to[0,\infty)\) 有限连续非减、\(\psi(0)=0\)。令 \(\eta(s)=\psi(s/\lambda),Q_0(s)=\sqrt{s^2+\eta(s)^2},b_0=Q_0^{-1},A_0=\eta\circ b_0,\chi=(\operatorname{id}+\eta)^{-1}\)。先指定 \(\varphi:[0,R]\to[0,R]\) 且核 \(A_0\le\varphi\)。量化 \(\Phi=0,U=V_\psi=H\) 的全部有限维 E0 对象，S 非空闭子零集，同一允许关系全 R 距离窗非空覆盖，完整真残差保原域；该类含所有合格二维闭完整图、精确 S=0 和全部近端。
- **Quantifiers / Conclusion — 准确值**：对每个 \(0\le t\le R\)，\(\mathcal L_*(t)=\sum_{k\ge0}b_0(A_0^{\circ k}(t))\) 同时等于原类全部对象、精确初距 t 的全部真实轨道总长度上确界，以及自由尺度行 \(0\le a\le A_0(t)\)、成本 \(\sqrt{t^2-a^2}\) 的最小非负支付值。C420 的同一个完整旋转从每个半径及方向实际达到，容许值无穷。其平台纤维用原 \(\eta^{-1}(a)\) 的最小前像求真残差，不把每个步长都当真残差。ψ 严格递增满射时见证原 F 全域连续单值，因此包含该见证的更窄子类仍有同一值。
- **Conclusion — 近最佳、局部与校准**：\(I_\chi=\int u/\chi(u)\) 满足 \(I_\chi(t)/2\le\mathcal L_*(t)\le2I_\chi(t)\)，故在可积窗内原证书至多4倍；不称4最优。全窗有限性恰等价 \(I_\chi(R)<\infty\)，此时 \(\mathcal L_*\) 非减、零消失，并支付全部原边。一般开 U 另保覆盖与严格预算 \(\mathcal L_*(t_0)<d(x^0,U^c)\)，给全选择留域、有限长和 S 中点极限。N 项部分和的剩余误差至多 \(2I_\chi(A_0^{\circ N}(t))\)。原线性模 \(\psi(\rho)=\ell\rho\) 的准确尾为 \((\sqrt{1+L^2}+L)t,L=\ell/\lambda\)。
- **Strict inverse corollary**：若原 \(\psi(\rho)=w^{-1}(\lambda\rho)\)，w 全域连续严格增满射、归零、\(w(t)=o(t)\)，且 \(I_w(R)=\int_0^R u/w(u)\,du<\infty\)，则 \(\mathcal L_*(t)\sim2I_w(t)\sim2I_\chi(t)\) 对全部 \(t\downarrow0\)。无需 w 可微、绝对连续或正则变差，也未断言点态 \(\chi\sim w\)。幂 \(w=ct^m,1<m<2\) 首项为 \(2t^{2-m}/[c(2-m)]\)，C451 的原对数模 \(\beta>1\) 首项为 \(2[\log(1/t)]^{1-\beta}/(\beta-1)\)。
- **Dependencies / Evidence**：D01/E0、C420 的完整旋转及逐壳积分；[TV1–ZT6](research/topics/dd2/tail_envelopes.md#dd2-zero-defect-optimal-tail)直接证贪心平方降幅 G 非增，任何真实路径平方降幅 Δ 有同一有限总额及更大前缀和，正部和与根号积分给全尾上界。连续 Stieltjes 换元及非负换序给 \(I_w\le I_\chi\le(1+\epsilon)^2I_w\)，旋转逐壳给反向 \(2I_w\)，避免点态逆的隐含正则性。
- **Counterevidence / Scope / Related Files**：准确的是全部尾长，不是每个固定 N 步前缀的最优值；直接投影可有更大首步成本。一般 signed 数据、额外更强预设目标及不含见证的结构类不继承准确性；固定好图可严格更短，尾长与点误差不等同。一般原 ψ 的只逼近版本另为 C461。[S05.09](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-optimal-tail-acceptance)记录可计算性及首出域边；不认定公开新颖性。

<a id="c459"></a>
## C459-v1 · 全轨终止与逐状态、逐尺度、零端尾预算的三层分离

- **Status**：`derived-checked`。三席已独立重构并逐源冷读实际数学正文、身份、图边、审计和地图；原域、完整纤维、全尾及各上确界量词核准，无未关闭实质异议。
- **Exact Statement / Objects / Domain / Definitions**：三个分别构造的模型共同取 \(H=\mathbb R^2\cong\mathbb C,\lambda=1,S=\{0\},R=1,U=V_\psi=H,D_\psi=[0,\infty),\Phi=0,\psi(\rho)=\sqrt\rho\)，预设 \(\varphi=h^{-1},h(a)=\sqrt{a^2+a^4}\)。辅助旋转 \(Tz=(a/|z|)e^{-i\arctan a}z,a=h^{-1}(|z|)\) 有实际 \(s=a^2\)、锚0、距离趋0且总长无限。每次从半径 r 截取最小有限 N，使成本至少指定整数 n，保留有限链并记终半径 a。
- **Exact models / Quantifiers / Conclusions**：每个模型令完整 J 为全域投影到0的底图，加列明的根边和有限链边，\(F(y)=\{x-y:y\in J(x)\}\)。A：共根 \(e_1\)，第 n 链首 \(r_ne_1,r_1=1/4,r_{n+1}=a_n/4\)；每条真实轨道有限步到0，但 \(V(e_1)=\infty\)。B：另取互异单位根 \(e^{i/n}\)，首点 \(r_ne^{i/n}\)、其余同递归；每个状态 V(x) 有限，但精确初距上界 \(B_F(1)=\infty\)。C：另取 \(R_1=1,x_n=R_ne_1,r_n=R_n/4,R_{n+1}=a_n/4\)；每个状态及每个精确尺度的最坏尾均有限，却 \(B_F(R_n)\ge n\)、\(R_n\downarrow0\)。V 和 B 使用同一图全部真实有限前缀，完整覆盖使其等于全部真实轨道尾上确界。
- **Complete fibers / Scope**：三个图都闭、精确零集0、完整近端全域非空、零驻定，全部原允许选择有限步终止。互不交的径向环带使正输出只有唯一前像；内部真残差 \(a^2\)，根边真残差为根首点之差。根锚非负、原 EB 成立；\(a^4\le\rho^2\le s^2\)、零缺陷能量独立认证原严格 \(\varphi\) 及窗不变。内部边只积于 \((0,0)\)，A/B 根边另积于 \((e_1,0)\)，全在投影底图；C 根亦趋0。F 可空值、多值；J 的局部有界性不冒称 F 局部有界。
- **Dependencies / Evidence**：D01/E0；[QF1–QF5](research/topics/dd2/tail_quantifier_obstructions.md#dd2-tail-quantifier-obstructions)自足证明辅助旋转 \(2\log(t/a)=\log(1+a^2)\le a^2\)，保证每个有限截断 N 存在；直接核全部纤维、闭性、输入覆盖、零点、路径不能跨链和各量词。无数值搜索作证明。
- **Counterevidence / Objections / Related Files**：这是三个不同完整图，不是一个图同时具三种不相容值。原 \(\int t/\chi\) 发散，所以不违反 C419/C420 的可积充分性。C457 的有限零消失真实预算而距离投影无限是另一个障碍。不给连续单值、凸最小化结构或公开新颖性结论；[S05.09](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-optimal-tail-acceptance)与 [F148](FAILED_ROUTES.md#f148)保存失效的量词交换。

<a id="c460"></a>
## C460-v1 · C400 匹配缺陷预算的加法近最佳尾与慢收缩首项

- **Status**：`derived-checked`。三席已独立重构并逐源冷读实际数学正文、身份、图边、审计和地图；原域、完整纤维、全尾及各上确界量词核准，无未关闭实质异议。
- **Exact Statement / Objects / Domain / Assumptions**：固定 \(\lambda,\ell,R>0,L=\ell/\lambda\ge1/2,r_0=L/\sqrt{1+L^2}\)，原预设 \(A=\varphi:[0,R]\to[0,R]\) 连续非减、A0=0、\(r_0t\le A(t)<t\) 于正尺度。原 \(\psi(\rho)=\ell\rho\)，Dψ 全域；原 \(D(t)=t^2\Sigma_L(A(t)/t)=[(1+L^{-2})A(t)^2-t^2]/2,D0=0,\Phi=-D\) 恰好匹配。量化 U=Vψ=H 的全部有限维 E0 图，闭非空子零集、同一允许关系全 R 窗覆盖，含 C400 的二维完整匹配旋转。
- **Quantifiers / Conclusion**：令 \(H_A(t)=\sum_{j\ge0}A^{\circ j}(t)\)、\(Z_A(t)=L^{-1}\sum_{j\ge1}A^{\circ j}(t)\)。原数据类从精确初距 t 的最佳真实尾满足 \(Z_A(t)\le B_{\rm match}(t)\le Z_A(t)+Lt\)，扩展实数有效。完整匹配旋转在同一图每个尺度实际总长恰 Z_A；若 H_A(R) 有限，\(Z_A+L\operatorname{id}\) 是非负零消失共同距离支付势。一般开 U 另保覆盖和严格初始位置预算，按有限前缀留域。若 \(A(t)/t\to1\) 且 H_A(R) 有限，则 \(Z_A(t)/t\to\infty\)、\(B_{\rm match}(t)\sim Z_A(t)\)。
- **Dependencies / Evidence**：D01/E0、C400 原反向公式与完整全尺度见证；[MT1–MT5](research/topics/dd2/tail_envelopes.md#dd2-matched-target-optimal-tail)由恰匹配能量给 \(s\le A(t)/L+L[A(t)-a]\le A(t)/L+L(t-a)\)，非减比较及同一步差推出上界。平台 A 的全部前像位移仍为 a/L，保完整真残差；零输入驻定、精确零集和全窗见证均保。NP1–NP3 的伸缩指数目标取 L1 时给最佳首项 \(2t\log(1/t)\)，调和目标的级数发散。
- **Counterevidence / Objections / Scope / Related Files**：L<1/2 的另一几何支、非单调 A、任意别的 signed 数据和更小给定 D 不在反向达到结论内；更小 D 只继承这个上界，不能继承同见证或首项。原 C400 的身份与较粗预算仍保留，本项另登记定量推论。没有声称加性 Lt 最优、最佳值处处等于左端或公开新颖性。[S05.09](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-optimal-tail-acceptance)。

<a id="c461"></a>
## C461-v1 · 非单调原域零缺陷类的最佳尾上确界与完整逼近

- **Status**：`derived-checked`。三席已独立重构并逐源冷读实际数学正文、身份、图边、审计和地图；原域、完整纤维、全尾及各上确界量词核准，无未关闭实质异议。
- **Exact Statement / Objects / Domain / Assumptions**：固定 \(\lambda,R>0,0\in D_\psi\subseteq[0,\infty)\)，任意有限非负原 ψ，且 \(\lim_{\epsilon\downarrow0}\sup_{\rho\in D_\psi\cap[0,\epsilon]}\psi(\rho)=0\)，含 ψ0=0；无需原模可测、连续或非减。令 \(m(q)=\sup_{\rho\in D_\psi}\min\{\psi(\rho)^2,(q-\lambda^2\rho^2)_+\}\)、\(p(t)=\sqrt{m(t^2)}\)，先指定 \(\varphi:[0,R]\to[0,R]\) 并核 \(p\le\varphi\)。量化 \(\Phi=0,U=V_\psi=H\) 的全部有限维 E0 对象，非空闭子零集、原域完整真残差、同一允许关系全 R 窗覆盖，含全部合格二维闭完整图、精确 S0 和全部近端。
- **Quantifiers / Conclusion**：m 非减1-Lipschitz，\(q-m(q)\) 非减，\(m(q)<q\) 于 q>0。置 \(q_0=t^2,q_{k+1}=m(q_k)\)、\(\mathcal T_\psi(t)=\sum_{k\ge0}\sqrt{q_k-q_{k+1}}\)。对每个 t，该扩展实值恰等于原数据类全部真实轨道总长度上确界、原真残差尺度行池最小非负支付值、以及闭池 \(0\le a\le p(t)\)、成本 \(\sqrt{t^2-a^2}\) 的最小非负支付值。三个池/类同值不表示原未达端点可行；有限最优值的实际达到不由本证明保证。
- **Complete approximation / Evidence**：[RT1–RT11](research/topics/dd2/raw_tail_envelope.md#dd2-raw-gauge-optimal-tail)先由原 ρ 证明实际 \(a\le p(t)\)，不评价 \(\psi(s/\lambda)\)。平方降幅正部和比较给全尾上界。每个有限 N、θ<1 用 \(q_{k+1}^\theta=\theta m(q_k^\theta)\) 在原域选正 ρ，二维主链锚0、最大物理步，P0 底图加每个正输出的径向辅助前像，保完整真残差恰为所选ρ。所有正输出半径互异；输入碰撞只增加合法后继。辅助输入窗内亦由原数据认证预设目标，窗外仍保留于完整纤维；有限添边使 F 闭、完整覆盖、exactzero0、零驻定与窗不变。θ↑1 先逼近每个有限前缀，再 N→∞；不是逐行实现后默认可续接。
- **Finite-length interface / Dependencies**：D01/E0、C458 的平方降幅论证、C454 原域长度充要门。原 \(b_\psi(t)=\inf_{\rho\in D_\psi}\max\{\lambda\rho,t-\psi(\rho)\}>0\)，\(\mathcal T_\psi(R)<\infty\) 恰等价 \(\int_0^R t/b_\psi(t)\,dt<\infty\)，可积时 \(\mathcal T_\psi(t)\le2\int_0^t u/b_\psi(u)\,du\)。\(\mathcal T_\psi\) 非减，C454 的任意小真实坏初点因此也迫该 R 值无限。已认证 p≤φ 自动保其全部原边，不能误要求旧安全包络也低于 φ。有限势用于一般开 U 仍需全窗覆盖和严格位置预算。
- **Counterevidence / Objections / Scope / Related Files**：\(\mathcal T_\psi\) 是共同原数据类的值，不是任意固定图的实际尾；C456/C457/C459 保留区别。RT1 失效的模、正或负锚下界、更强目标筛选、连续单值子类的必要性和有限查询算法未在本身份处理。发散时单一真实坏图由 C454 另供，不是 RT4 的有限逼近自动生成。无公开新颖性认证；[S05.09](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-optimal-tail-acceptance)汇总范围。

<a id="c462"></a>
## C462-v1 · 二维连续单值完整 DD1 的二次点收敛与非 Hölder 极限选择

- **Status**：`derived-checked`。本轮直接重构完整逆、全部纤维及真残差、零输入/两符号/不变带、真实点率和首次饱和两侧估计；没有独立代理复核，未认证公开新颖性。
- **Exact Statement / Objects / Domain / Definitions**：H=R²，λ=1，S=R×{0}，固定 B=R=1/4，g(r)=r|r|/(1+|r|)，h_t(p)=p+B min{sqrt(p_+),t}，完整 T(p,r)=(h_|r|(p),g(r))，F=T逆−I。T 为全域同胚，F 全域连续单值且非单调，完整 J_F=T、exact zerF=S。
- **Quantifiers / Assumptions / DD1 bridge**：对所有 |r|≤R 的输入 x，唯一完整输出 y=Tx、t=d(x,S)、a=d(y,S)、s=|x−y| 及完整真残差 ρ=|F(y)|=s 满足 a≤ρ/4、最近输入锚积≥−t²/16。零输入驻定、全域覆盖及整输入带不变；L=1/4,σ=1/16，原 DD1 的 h=sqrt(17/18)、m=3/sqrt(136)<1。线性真界常数 R 在带端取等，σ=B² 为整个正距离带的最小统一非负二次缺陷系数。
- **Conclusion / Scope**：全部带内轨道有限长且点趋 S；共同尾≤sqrt(17)t_k/3≤sqrt(17)R^(2^k)/3，因此极限 P 连续回缩。每个非零法向初值的真实点误差 Q-二次：初始 p≤0 比值趋1，p>0 趋4/sqrt17；法向初值0另驻定。固定 x0=(0,1/8),xε=(ε,1/8)，小 ε 的极限差在 B exp[−C sqrt(log1/ε)] 与 (5/6)exp[−c sqrt(log1/ε)] 之间，c,C>0，故 P 在该非零初值处无任何正阶两点 Hölder 模。r0 可任取固定 (0,R]，常数随之改变。不是零点处 calmness 的反例。
- **Dependencies / Evidence / Related Files**：[LS1–LS9 完整证明](research/topics/dd2/limit_selection_stability.md#dd1-limit-selection-stability)、DD1 C285/C455 的两条几何消元；[Decimal120/Fraction 复算](research/code/dd1_limit_selection/README.md)核56个固定点及六个固定微扰。有限数值不证明普遍量词。C116/C141 是相关但不同的三维原图，未改其身份。
- **Counterevidence / Objections / Novelty**：不否定完整 DD1 的 A+B、绝对可和或点收敛；不声称图具有单调性、全对 Lipschitz、光滑性、最优二次缺陷函数或最优根对数常数。[Wiśnicki 2014 Lemma 2.1](research/LITERATURE.md#lit-dd-retraction-priority)的单步 Lipschitz 前件在 p=0 被 sqrt 切向差破坏，故它不强迫本 P 有 Hölder 模。一般极限回缩机制已有旧例，非 Hölder 解选择的公开先行性仍需查核。

<a id="c463"></a>
## C463-v1 · 凸原近端的有限维几何尾界与 Hilbert 维数障碍

- **Status**：`derived-checked`；三席独立重构并逐源冷读实际证明、反例、身份、图边和验收地图，无未关闭实质异议。已知自收缩定理的精确转接与自足反例，不认定公开新颖性。
- **Exact Statement / Objects / Domain / Quantifiers**：对每个有限 n≥1、proper lsc 凸 \(f:\mathbb R^n\to(-\infty,+\infty]\)、非空完整 \(S=\operatorname{argmin}f\)、固定 λ>0 和任意初点，完整 \(F=\partial f\) 的全域唯一近端轨道存在，且每个 k 有 \(L_k=\sum_{i\ge k}\|x^{i+1}-x^i\|\le C_n W(K_k)\le2C_n d(x^k,S)\)，其中 \(K_k=\overline{\operatorname{conv}}\{x^i:i\ge k\}\)、W为归一化平均宽度、C_n只依赖n；轨道强收敛到 S 中一点。无需真误差模、KL 或距离积分假设。
- **Definitions / Dependencies / Evidence**：D01 的实际步/完整图约定；[SC1–SC3](research/topics/common_structure/compensation_methods_2.md#self-contracted-tail-boundary)由凸全局最小化证明完整覆盖、对子水平未来点的内积和全锚 Fejér。有界阶梯曲线的总变差恰为真实尾，依已核 Daniilidis–David–Durand-Cartagena–Lemenant arXiv:1211.3227v1 的(2.2)、Definitions2.1/2.5、Theorem3.3得到长度界。固定λ、子梯度不等式和lsc识别完整极小集；不导入旧稿较宽 Theorem4.17。
- **Counterexample / Exact boundary**：[SC4–SC5](research/topics/common_structure/compensation_methods_2.md#self-contracted-tail-boundary)在 \(\ell^2\) 取 \(f(x)=\frac12\sum_{j\ge1}2^{-j}x_j^2\)、λ1、\(x_j^0=1/j\)。完整 \(F=\{\operatorname{diag}(2^{-j})x\}\)，零集精确0，全域唯一全局近端 \(x_j^k=(1+2^{-j})^{-k}/j\)。轨道强趋0；互不相交块 \(2^j\le k<2^{j+1}\) 长度至少 \(1/(2ej)\)，真实总长无限。精确二次目标差验证完整全局最小化，而非形式坐标构造。
- **Scope / Objections / Related Files**：正侧不推广到任意单调原图、非凸驻点分支或一般 Hilbert；指定真子目标需另识别。Hilbert 反例没有零端消失的整窗真模，故不反驳 C401/C419 的相应充分版。C456 凸径向与旋转的有限维配对说明默认步积分不是凸子类的必要条件；C457 的距离势不存在是另一对象。几何文献本身用未来凸包宽度支付，不能称完全不用任何势。[S05.10](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-alternative-mechanisms-acceptance)、[一手位置](research/LITERATURE.md#lit-dd2-alternative-length)、[F148](FAILED_ROUTES.md#f148)保存边界。

<a id="c464"></a>
## C464-v1 · 精确全局近端的自动聚点值桥与 KL 有限长度

- **Status**：`derived-checked`；三席独立重构并逐源冷读实际证明、反例、身份、图边和验收地图，无未关闭实质异议。是经典 KL 机制的精确转接；不改写 C311 的原身份，不认定公开新颖性。
- **Exact Statement / Objects / Domain / Assumptions**：\(f:\mathbb R^n\to(-\infty,+\infty]\) proper、lsc、全局下有界，λ>0固定，\(x^0\in\operatorname{dom}f\)。允许关系为全部 \(T_\lambda(x)=\operatorname{argmin}_y\{f(y)+\|y-x\|^2/(2\lambda)\}\)，各纤维非空紧，非凸时可多值。对每条任意选择的轨道，若有一个聚点 z 且 f 在 z 满足标准 limiting 子梯度 KL（连续凹解奇函数、正尺度C¹），则真实总长有限、\(x^k\to z\)、\(z\in T_\lambda(z)\) 且 \(0\in\widehat\partial f(z)\subseteq\partial f(z)\)。
- **Quantifiers / Definitions / Conclusion**：聚点前件逐轨量化；有限维有界轨道保证存在聚点，凹型KL仍须在一个聚点另核。无需 f 在域上连续、极小集非空、传统误差界或 DD2 距离积分。任意强聚点均满足函数值 \(f(x^k)\to f(z)\) 和自身近端固定点结论，这两项不依赖 KL；KL 用于锁定全尾及有限长度。对已锁定的足够大 N，\(L_N\le s_{N-1}+2\vartheta(f(x^N)-f(z))\)。
- **Dependencies / Evidence**：[EK1–EK10](research/canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#exact-prox-kl-value-bridge)由全局最小化给 H1 常数 \(1/(2\lambda)\)、Fréchet实际方向及 H2 常数 \(1/\lambda\)。平方步可和、前驱趋同一聚点及全局比较给H3；凹KL给 \(s_k\le s_{k-1}/2+\Delta\vartheta_k\)，用含首出球边的有限前缀支付先归纳留域再求无限和。与 ABS 作者稿2011-07-21修订的 Definition2.4、H1–H3、Theorem2.9逐项核对；证明自足重构，不借 LMZ 有限值版本暗换对象。
- **Counterevidence / Objections / Scope**：同一光滑多项式 \(f(u)=(u^2-1)^2\)，λ1 的真实完整驻点边 \(1\mapsto-1/2\) 使近端目标 \(27/16>f(1)=0\)，故全驻点 resolvent 不继承H1。同一f和λ1还在 ±1/√2 形成完整驻点二周期，每步√2；两聚点的非零梯度直接给线性KL，故有KL聚点也可真实无限长。λ1/4时0是自身全局近端唯一输出却是f严格局部极大点，故近端固定点不等于全局极小。多值选择偶遇零步不自动永久驻定；已到该轨极限能级才可用H1断言。指定闭子零集 S 的识别仍须 z∈S 或 \(d(x^k,S)\to0\)；不假定一般 proper lsc 的临界集闭。函数值势不是单纯距离势，也不由原 \(\Phi,\psi,\varphi\) 自动生成。[S05.10](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-alternative-mechanisms-acceptance)、[一手依据](research/LITERATURE.md#lit-dd2-alternative-length)、[F148](FAILED_ROUTES.md#f148)。

<a id="c465"></a>
## C465-v1 · 精确低于半阶的全域有界圆聚点近端族

- **Status**：`derived-checked`；三席独立重构并逐源复读实际证明、身份、图边与登记，无未关闭实质异议。本身份改变 C447-A 的相位、最高幂与速率，不修改 C447-v1。
- **Exact Statement / Objects / Domain / Assumptions**：任意 \(0<q<1/2,K,\lambda,R>0\)、\(0<r_\circ\le1\)，令 \(m=1/q,\nu=2m-2,K_*=2r_\circ^{-1/m},d=(K/(K_*\lambda^q))^{1/(1-q)}\)。在 \(H=\mathbb R^2\times\mathbb R,S=\mathbb R^2\times\{0\},U=V_\psi=H\)，固定 \(\Phi=0,\psi(\rho)=K\rho^q,D_\psi=[0,\infty)\)。以 \(g(v)=v+\operatorname{sgn}(v)|v|^{2m-1}\)、\(\theta(a)=a^{2-m}/(m-2)\)、\(f(v)=r_\circ(\cos\theta(|v|),\sin\theta(|v|))\)（v≠0）、\(b(v)=f(g(v))-f(v)\)（v≠0）、b(0)=0，定义完整 \(F(y)=(d/\lambda)F_*(y/d)\)、\(F_*(u,v)=(b(v),g(v)-v)\)。
- **Quantifiers / Definitions / Conclusion — 完整合同**：F 全域连续单值、精确零集 S，\(I+\lambda F\) 同胚，允许关系等于完整 \(J_{\lambda F}(x)=\{d\,j_*(x/d)\}\)，\(j_*(U,V)=(U-b(g^{-1}V),g^{-1}V)\)。每条边的唯一最近输入锚满足非负内积，完整真残差 \(\rho=s/\lambda\)，原幂界全部输出有效；零面输入唯一驻定，任意 R 距离窗全覆盖且不变。预先给 \(\varphi=T_c^{-1}|_{[0,R]}\)、\(c=\lambda K^{-1/q}\)、\(T_c(a)=\sqrt{a^2+c^2a^{2m}}\)，由原数据全类能量认证；本图的实际法向 \(A_d(t)=d h^{-1}(t/d)\)、\(h(a)=a+a^{2m-1}\)，在 t>0 严格小于原φ。
- **Conclusion — 全部实际轨道与精确指数**：任意 \(x^0=(u_0,v_0)\)、\(0<|v_0|\le R\) 的唯一完整轨道有界而不点收敛，其强聚点集恰为 \(\{(u_0-df(v_0/d)+d r_\circ(\cos\alpha,\sin\alpha),0):0\le\alpha<2\pi\}\)。任意正负初高度有 \(t_k\sim d(\nu k)^{-1/\nu}\)、\(s_k\sim d r_\circ(\nu k)^{-m/\nu}\)、\(\rho_k=r_F(x^{k+1})=s_k/\lambda\to0\)，\(\sum s_k^2\le t_0^2\)，\(\mathcal L_{0,N}\sim d r_\circ(\nu N)^{(m-2)/\nu}/(m-2)\to\infty\)。每个零点附近 \(r_F(y)\sim (r_\circ d^{1-m}/\lambda)d(y,S)^m\)，所以最高局部真误差界幂准确为 q，任何 q′>q 的有限常数版本都失败。K只保证全域有效，不称最佳或逐点取等。
- **Dependencies / Evidence**：D01/E0 的原近端与 D04 的完整真残差；[BC1–BC15](research/topics/dd2/relaxation.md#dd2-subhalf-bounded-circle)自足证明差分连续、完整逆、两侧相位夹逼、全域幂模缩放、首次相位越界、实际前缀和。C447-A 提供差分结构的内部先例，不能直接由半阶证书推出本卡精确低幂。 [SF1–SF9](research/canonical/dd2_power_defect_finite_length.md#dd2-subhalf-strong-failures)另给完整无界剪切及半阶零缺陷全类 O(logN) 前缀上界，明确正幂增长的比较范围。
- **Counterevidence / Objections / Scope / Related Files**：半阶 C447-A 已能有圆聚点，本卡不称点失败首次出现。S 为闭仿射凸仍不足点收敛；距离、实际步及完整真残差均趋零，平方步可和及轨道有界仍不足。原图实际违反全锚，故不反驳全锚 Fejér 的点收敛或有限维真凸近端的有限长度。r°<1 时另有正的 \(o(t^2)\) 锚下界，实际锚也为 o(t²)，不违反固定正二次锚的收缩。U=H 与距窗不变不等于任意小位置窗不变；负预算须另核原目标。 [S06.04](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-subhalf-strong-failures-acceptance)、[F148](FAILED_ROUTES.md#f148)登记失败机制；不认定公开新颖性。

<a id="c466"></a>
## C466-v1 · 闭仿射零线与处处非空原图的完整有界周期族

- **Status**：`derived-checked`；三席独立重构并复核实际终稿、身份和E778，无未关闭实质异议；不改C415格点链、C416双锚周期或C465零缺陷圆族。
- **Exact Statement / Objects / Domain / Assumptions**：任意q,K,λ>0，H=R²、S={0}×R、m=1/q、c=λK^(−1/q)、u(r)=c|r|^m。完整定义 \(\mathcal J(r,v)=\{(r,v+u(r)):v\le0\}\cup\{(r,v-u(r)):v\ge0\}\)，不满足条件的项为空。原 \(\psi(\rho)=K\rho^q,D_\psi=[0,\infty),\Phi_*(t)=-c^2t^{2/q}\)。完整原图 \(F(r,w)=\{(0,-u(r)/\lambda):w\le u(r)\}\cup\{(0,u(r)/\lambda):w\ge-u(r)\}\)。
- **Quantifiers / Definitions / Conclusion — 全图**：两个条件片给所有且仅有的前像，故\(\mathcal J=J_{\lambda F}\)完整全域非空；F也处处非空、每纤维至多两值，两图均闭。精确zerF=S，零距输入唯一驻定。全部原边有a=t=|r|、s=u(r)、完整真ρ=u(r)/λ、Kρ^q=a，唯一最近输入锚(0,v)的内积恰−u²；Φ*和ψ全空间逐点取等。K是此幂的最小常数，任何q′>q的有限局部真模均失败，输出及前像可同趋任意零点。
- **Conclusion — 原纯幂预算与窗口**：任意M>0,0<p<2/q，取0<R≤(M/c²)^(1/(2/q−p))，全部t≤R边也通过指定Φ=−Mt^p；不称较松p/M最佳。p=2/q,M≥c²亦通过，q>1时包含其准确临界坏侧，q≤1的更低锐常数不由此图判定。任意0<T≤R,V>u(T)，U={|r|<T,|v|<V}对全部完整输出不变，再交任意距离窗仍覆盖且不变。取V=2u(T)、T↓0得到同图任意小位置窗；其中全部F值和实际使用值的范数亦趋零。
- **Conclusion — 全部真实轨道**：每条轨道r_k=r₀且|v_k|≤max(|v₀|,u(r₀))。任意正初距的每条选择都有恒正t、s=u(r₀)、ρ=s/λ，所以有界、不收敛、非渐近正则且总长无限；每个小盒内的(r₀,±u(r₀)/2)是实际二周期。只断言这些特定周期存在，v=0处允许后续换支，不宣称所有路径最终固定周期。零初距另驻定。
- **Dependencies / Evidence**：D01/E0原近端、D04完整真残差；[AF1–AF7](research/canonical/dd2_power_defect_finite_length.md#dd2-affine-subcritical-cycle)直接反解全部纤维、两闭片、全输出锚积和max不变界。 [WR1–WR10及S06.06](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-power-condition-weakening-acceptance)区分纯幂类、函数余量类与固定图。证据为完整解析证明，不以数值轨道替代。
- **Counterevidence / Objections / Scope**：本图每个正距a=t，违反任何φ<t；它证明较弱原数据不能认证指定A，不违反已满足Σ的完整DD2定理。原图多值且近端不处处唯一连续，AF4对零锚负积排除单调/凸次梯度。反向不是固定F必须失败的判据，也不授任意指定凸目标或更强signedΦ。 [F145](FAILED_ROUTES.md#f145)记录边界；没有公开新颖性认定。

- **S06.BELOW 支持（实际合版三席终核通过）**：[BL1–BL5](research/canonical/dd2_power_defect_finite_length.md#dd2-power-subcritical-classification)在pq<2、每个正M下按AF5认证同一C466原图，保全部真纤维、闭性/非空、原点任意小全输出不变盒及全部正轨有界失败；存在二周期不改写为每轨最终二周期。p/M可松、K/q准确、原φ和M0/结构正面分开；C468/SN的连续反向另有身份，不改变本卡。

<a id="c467"></a>
## C467-v1 · 连续单值仿射零集的完整近端对合与任意小二周期

- **Status**：`derived-checked`；三席独立重构后复读实际正文、身份、图边及答卷，无未关闭实质异议。
- **Exact Statement / Objects / Domain / Quantifiers**：任意整数d≥1、q>1、K,λ>0，m=1/q、c=λK^(−1/q)，H=R^d×R^d、S=R^d×{0}。令h(t)=sqrt((c²t^(2m)−4t²)_+)，f(v)=h(||v||)v/||v||（v=0取0），T(u,v)=(u+f(v),−v)，F=(f(v),−2v)/λ。原ψ(ρ)=Kρ^q、Dψ=[0,∞)。
- **Definitions / Full graph / Zero set**：奇连续f给T²=I、I+λF=T，所以全部JλF=T；F全域连续单值，T全域同胚，图闭且全输入/原纤维非空。zerF精确为S，零距离全部输入唯一驻定。每条完整边a=t=||v||、s²=max(c²t^(2m),4t²)、完整ρ=s/λ，唯一输入锚(u,0)的内积=−h(t)²−2t²；原真EB全域成立。
- **Assumptions / Local budget / Conclusion**：选择ε使cε^(m−1)>2；全部0<t≤ε边有s=ct^m、Kρ^q=t、锚积=−c²t^(2m)+2t²。K是最小系数、q为最高局部正幂。任意M>0、0<p<2/q，取R≤ε且c²R^(2/q−p)≤M，全部t≤R边通过指定Φ=−Mt^p；p=2/q,M≥c²亦通过。实际缺陷主系数上确界为c²，次临界p/M可为松预算。
- **Conclusion / All trajectories / Windows**：每个正初距的完整轨道恰为二周期，距离、步长、真ρ恒正，有界不收敛且总长无限。中心u+f(v)/2与||v||守恒；CI7开窗对全部输出不变，缩小A,T₀得同图任意小位置窗，平移至任意零点仍成立。全部F值随窗缩小趋零。零初距另驻定。
- **Dependencies / Evidence**：D01完整近端、D04真残差；[CI1–CI8](research/canonical/dd2_power_defect_finite_length.md#dd2-affine-continuous-involution)直接计算全部原根、正部延拓、锚积、精确模与守恒窗。作为[C468](#c468)和[S06.07](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-power-necessary-subclasses-acceptance)的强幂反向。
- **Counterevidence / Objections / Scope**：此图不满足任何严格φ；反驳的是弱纯幂数据认证A，不是完整DD2。实际下阶缺陷不等于自由多锚的ct^(1+1/q)修正，不宣称逐尺度自由锐性；不转授q=1的最优系数。负零锚积排除单调/凸次梯度，未称跨零集局部Lipschitz。原C466身份不变；不认定公开新颖性。

<a id="c468"></a>
## C468-v1 · 固定连续仿射算子类的全系数必要指数与单点边界

- **Status**：`derived-checked`；三席独立重构后复读实际正文、身份、图边及答卷，无未关闭实质异议。
- **Exact Statement / Objects / Domain**：固定p,q,K,λ>0，H=R²×R²、S=R²×{0}。结构类C由全域连续单值F、精确zerF=S、I+λF全域同胚组成，允许关系取完整JλF，位置域U=H。给定M>0,R>0，每个成员须在全部输入t≤R的全部完整边满足同一唯一最近输入锚积≥−Mt^p，以及输出完整真残差界a≤Kρ^q；原ρ域[0,∞)。SN2明确证明每组参数子类非空。
- **Quantifiers / Conclusion — 共同距离**：存在在选择M之前预先给定的目标φ*，它在[0,R*]连续非减且φ*(0)=0、正尺度严格下降，使∀M>0∀R>0∃r∈(0,R]（落在目标域，依参数但不依F），所有认证成员的全部0<t≤r边均有a≤φ*(t)，当且仅当pq>2。明确目标见SN4及其线性/强幂两段；不是任意更紧目标都可。
- **Quantifiers / Conclusion — 共同轨道**：∀M>0∀R>0∃r∈(0,R]独立于F，所有认证成员从任意t₀≤r出发的完整实际轨道有限长、距离趋零且点收敛于S，当且仅当pq>2且q>1/2。允许r随M缩小；反向在一个实际认证R₀内由同一F的任意小初值见证，未断言每个预给大R的构造。M=0另有长度门q>1/2而p退出。
- **Evidence / Dependencies**：C399的原幂支付、C400/DD1的线性A+B、C401/PL的零缺陷支付与全参数旋转、C430的原一般Σ两支、C467的d=2完整对合；[SN1–SN10](research/canonical/dd2_power_defect_finite_length.md#dd2-power-necessary-subclasses)。q<1法向CK6临界旋转、q=1法向定旋或SN6线性图、q>1 C467，都保持同一H/S及连续单值同胚结构；半阶法向PL7锚恰0、完整原模取等，并在pq>2时保同一已认证φ*。证据是解析完整图与实际级数；C401只用于充分支付，半阶反向另由PL7–PL11证明，未从充分积分发散反判。
- **Fixed-budget / Fixed-graph boundary**：固定M仍保WR1的临界严格常数及M=0，不能删除主命题的∀M。CK8的实际p=2/q、精确M和最高q可同时成立而全轨有限长；SN2任意q均长=t₀，D1S11的边际最小常数亦不形成固定图反判。q=1反向只要求一个坏M，不声称该仿射类固定M的最优常数。
- **Singleton lemma / Assumptions / Conclusion**：另在任意有限维H取S={z*}⊆zerF、开U和R>0、允许J⊆JλF，在U_R全部输入非空覆盖且每边满足原纯幂锚/真EB。任意q>1,p>0,M≥0均可缩窗：令b=K/λ^q，先使bB_D(r)^(q−1)≤1/2，再使2^qb r^(q−1)≤κ<1，则s≤2t、a≤2^qb t^q≤κt，实际尾≤2t/(1−κ)。局部初值须此预算严格小于d(x₀,U^c)，先保首出边再续接；全空间无位置限制。q=1且L=K/λ<1/2的单点尾另≤t/(1−2L)，保相应局部预算。未要求此旁支F/J连续或唯一。
- **Counterevidence / Scope / Related Files**：必要性不授每个固定图、其他给定严格φ、一般更强signedΦ、一维非负锚或同射线结构；单点s≤t+a不能给任意闭S。C467与C466身份分开；不声称完整幂分区、最优率或公开新颖性。[S06.07答卷](research/audit/DD2_ACCEPTANCE_CHECKLIST.md)、[F145](FAILED_ROUTES.md#f145)保量词断点。


<a id="c469"></a>
## C469-v1 · 原纯幂数据的一步最坏包络与同图逐步取等

- **Status**：`derived-checked`。三席先独立重构后逐式复读九处实际正文、身份、图边和四栏；原域、完整纤维、全时刻与局部量词核准，无未关闭实质异议。
- **Exact Statement / Objects / Domain / Assumptions**：固定p,q,K,λ>0、M≥0，原Φ(t)=−Mt^p、ψ(ρ)=Kρ^q、Dψ=[0,∞)，m=1/q,c=λK^(−1/q),h=K/λ^q。E0有限维欧氏空间、闭非空S⊆zerF、每边存在同一最近输入锚、完整真ρ；好门为M=0或p>2/q，或p=2/q且M分别小于c²/2（q<1）、T(K/λ)（q=1）、c²（q>1）。取相应小R。正向允许J⊆JλF，反向类含H=R²、自由闭精确零集、闭F及完整全域非空J；U=Vψ=H。
- **Definitions / Exact Conclusion**：B=(t+sqrt(t²+4Mt^p))/2，G_m(a)=a²+c²a^(2m)，计算包络 \(\mathcal M_D(t)=\min\{G_m^{-1}(t^2+2Mt^p),hB(t)^q\}\)，不把它改名为预设φ。全部受检边有a≤M_D(t)，小窗包络连续严格增、0处0、正尺度小于t。∀t₀∈(0,R]∃一个上述完整图和一条无限真实轨道，使所有k同时有t_k=M_D^k(t₀)、s_k=c t_(k+1)^m、真ρ=s_k/λ及锚积恰−Mt_k^p。不是∃一个F对所有连续t₀取等。
- **Complete realization / Quantifiers**：GR2–GR8在轴上同向链放输入锚；能量支P=s−D/s、Y=sqrt(t²−P²)，步帽支P=t,Y0。相邻锚的平方距差为严格下降仿射函数，其交点在本步区间，故当前锚对全部早晚锚和可能极限锚都最近。S是这些锚加有限链极限（若有）；J=P_S加全链，F=(J⁻¹−I)/λ。完整F/J闭、exactzeroS、全部近端覆盖、零输入驻定、正输出唯一个链前像；投影边全部合格，所有距离窗不变。总步长可和时点误差=实际余长；总步长无限时点沿轴逃逸但距离趋0。其余轨道投影后驻定或沿链。
- **Dependencies / Evidence / Related Files**：D01/E0、D04完整残差，[OR1–GR8](research/topics/dd2/power_rates.md#power-greedy-realization)直接证明两种原标量门、根合法、全部候选锚比较与完整图合同；原好门依据WR1/CK。原数据对整个自由类认证的预设φ必支配M_D，所以匹配图保同一原目标；更紧φ若作为额外图约束须另判。
- **Counterevidence / Scope**：允许F在非输出点为空，不授处处非空连续单值、指定凸S或单点目标子类。低半阶的无界链不声称局部位置不变，有限侧的首出预算另由C470证明。M=0时p无效，坏门不纳入正向；不认定公开新颖性。[S06.08](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-power-optimal-rates-acceptance)。

- **S06.09 完整算子支持（实际终稿三席复核通过）**：[FX1–FX2](research/topics/dd2/power_rates.md#power-complete-fibers)把本卡F在S上的全部原值写成投影不等式的半空间交，正输出为唯一前像值，其余空；反代精确穷尽全部近端根。原图可能在输入为空而近端仍全覆盖、完整闭性来自图的线性同胚、全部非终止轨道恰链后缀，皆按原身份重证。该支持同时核距离/点/实际尾及零输入范围，不把自由目标构造提升为固定S或连续单值类；[当前09答卷](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-power-rate-attainment-acceptance)逐区对应RT/QB。

<a id="c470"></a>
## C470-v1 · 原纯幂完整类的准确全尾包络与最优三种速率

- **Status**：`derived-checked`。三席先独立重构后逐式复读九处实际正文、身份、图边和四栏；原域、完整纤维、全时刻与局部量词核准，无未关闭实质异议。
- **Exact Statement / Objects / Domain / Quantifiers**：固定C469的全部原数据、好门及足够小的固定活动分支窗[0,R]，M_D按C469，m=1/q。令 \(W(t)=\sum_{j\ge0}c[\mathcal M_D^{j+1}(t)]^m\)，W0=0。对每个正t，W有限当且仅当q>1/2；有限时W连续非减零消失。所有受检有限前缀的实际长度≤W(t₀)。局部开U保U_R全输入覆盖、全部允许边（含拟出界输出）的原真模和锚条件，x₀∈U_R及W(t₀)<d(x₀,Uᶜ)，则先排首出边再续接，全部轨道有限长且点趋S∩U。
- **Optimal envelope / Scope**：全空间自由完整类固定任意t₀，全部k有t_k≤M_D^k(t₀)，有限侧e_k≤L_k≤W(t_k)≤W(M_D^k(t₀))；C469为该t₀给的同一图同一轨道在所有k同时取等。故W是最小共同真实全尾界和有限侧最小共同点误差界，且有限W侧s+W(a)≤W(t)。低半阶W∞由同一实际链达到，不把e_k当已存在。固定图可能更快；原目标须由该数据认证。
- **Exact rates / Definitions**：q<1令ν=2/q−2、M*=M于p=2/q其余好侧0、γ*=c²/2−M*>0，最坏t_k~(νγ*k)^(-1/ν)。q>1/2且q<1令α=2−1/q，W(t)~c t^α/(αγ*)，点与尾的最坏时间常数为\(\frac{c}{\alpha\gamma_*}(\nu\gamma_*)^{-\alpha/\nu}\)。q=1令L=K/λ,bσ=(1+sqrt(1+4σ))/2,κσ=min{Lbσ,Lsqrt((1+2σ)/(1+L²))}，σ*=M于p2否则0；W~κ*t/[L(1−κ*)]，M0或p2为准确等式。三量的最佳R底数均κ*，距离/实际尾limsup Q比≤κ*，点Q不由此自动成立。
- **Strong-power rates**：q>1非临界好侧，(β,b*)=(1,1)于M0或p>2，(1,b_M)于M>0,p2，(p/2,sqrtM)于M>0,2/q<p<2。ω=qβ>1，W~b*t^β，距离最佳Q阶ω及系数h b*^q，点/尾最佳Q阶ω及系数b*h^β。q>1正缺陷好临界p2/q、0<M<c²，τ=sqrtM/c：W~sqrtM t^(1/q)/(1−τ)，距离最佳R底数τ^q且limsup Q比≤τ^q，点/尾最佳R底数τ且尾limsup Q比≤τ。全部最佳常数由C469实际同图取等；点逐步比另C471。
- **Dependencies / Evidence**：C469取等与D01/D04原标量约束；[BR1–WT6](research/topics/dd2/power_rates.md#power-exact-tail)用单调D、固定活动支和平方降幅正部和重构全尾上界，人工补零只作数列比较，不假装合法边。[RT1–RT8](research/topics/dd2/power_rates.md#power-sharp-rates)由递推、可和相对修正、望远镜和及真实步尾证明所有率。C458是已明示的比较机制先例，但此处自足重证，不修改C458原零缺陷身份。
- **Counterevidence / Scope / Related Files**：坏参数有实际保距图，不能给共同趋零率。结论不授任意signed/非单调缺陷、固定凸目标、连续单值子类或另加更紧φ。仅q>1/2写点率；q≤1/2可有实际点失败。R底数不替换Q比，不声称S12残差/遍历复杂度已验收。公开新颖性未核；[S06.08](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-power-optimal-rates-acceptance)、[F145](FAILED_ROUTES.md#f145)。

- **S06.ABOVE 支持（三席实际终核通过）**：[AB1–AB9](research/canonical/dd2_power_defect_finite_length.md#dd2-power-supercritical-classification)对pq>2逐q写出原φ与显式小窗、同一步预算、原Φ≥−D的正向和低半阶完整剪切；准确率仍引用本卡RT，最佳性仍属原Φ=−D的自由完整类。此为既有身份的组合验收，未改变本卡假设、量词或状态。

<a id="c471"></a>
## C471-v1 · 强幂好临界的点Q锐门与线性模的R/Q分离

- **Status**：`derived-checked`。三席先独立重构后逐式复读九处实际正文、身份、图边和四栏；原域、完整纤维、全时刻与局部量词核准，无未关闭实质异议。
- **Exact Statement / Objects / Domain / Assumptions**：分支A固定q>1,p=2/q,K,λ>0,0<M<c²,c=λK^(−1/q)、τ=sqrtM/c，沿用C470自由闭目标完整类和已由原数据认证的φ。对任意非终止合法轨道，τ<1/2时 \(\limsup e_{k+1}/e_k\le\tau/(1-2\tau)\)，此为最佳共同系数；τ≥1/2时没有有限共同limsup系数。全类保证点Q线性的充要门为τ<1/3，所有τ∈(0,1)仍有准确R底数τ。
- **Complete sharpness / Quantifiers**：任取0<g<1/2、g≤τ，t_j=g^(qj)t₀,s_j=gc t_j^(1/q)，ε_j=±1，x_(j+1)=x_j+ε_js_j，p_j=x_j+ε_jt_j，S={p_j}∪{x∞}。δ=(1−2g)/(1−g)，缩窗δs₀>3t₀后，所有链顶点互离且p_j为唯一最近锚。完整J=P_S加链、F=(J⁻¹−I)/λ闭图、精确零集、全域覆盖、零驻定、全距离窗不变，正输出唯一前像给真EB取等，锚积−s(s−t)≥−Mt^(2/q)。仅在n_ℓ=ℓ²+ℓ取ε=−1，其余+1，实际limsup点比为g/(1−2g)。τ<1/2取gτ精确达到；τ≥1/2用不同图g↑1/2排除共同有限系数，不声称一个图有无穷limsup；τ≥1/3取g1/3给limsup1。
- **Branch B / Exact counterexample**：λ1,K4,q1,M0,p任意正，H=R²,S=R×0,r4/5。δ在t=r^k依k模3取2/5,−2/5,−2/5，相邻正结点线性插值、t>1恒2/5。T(u,v)=(u+δ(|v|)|v|,rv)，F=T⁻¹−I全域连续单值、完整J=T同胚、exactzeroS；全部边a=rt,s=t sqrt(1/25+δ²),rho=s,a≤4rho、锚积(4/25−δ²)t²≥0。预设φ=.99t先由κ₀=4/sqrt17认证，零输入驻定、全部距离窗不变、所有轨道有限长。初高1在每个k模3=0有(e_(k+1)²−e_k²)/t_k²=27/305>0，故点R线性仍非点Q线性。同图后缀给任意小初距。
- **Dependencies / Evidence / Scope**：分支A用C470准确尾上界、实际三角及[QB1–QB5](research/topics/dd2/power_rates.md#power-point-q-boundaries)的完整链；分支B在QB6–QB8直接反解并核完整ρ与几何级数，原目标认证也可由C469/BR3核。此例只排除q1的一概R→Q提升，不声称q1每一L/M都无点Q保证。反向不授固定连续单值/凸目标类（分支A）；不认定公开新颖性。

<a id="c472"></a>
## C472-v1 · 单调非负缺陷与可逆原真模的准确混支全尾

- **Status**：`derived-checked`。三席先独立重构后逐读十一处实际正文、身份、图边、地图和四栏，逐式核准；无未关闭实质异议，只签本项。
- **Exact Statement / Objects / Domain / Quantifiers**：固定λ,R>0、有限维欧氏H、闭非空S⊆zerF和E0允许关系；每条受检边只需存在一个同一最近输入锚，输出用完整真ρ=d(0,F(y))。原Φ=−D，D:[0,R]→[0,∞)连续非减且D0=0；原ψ:[0,∞)→[0,∞)连续严格增、无界且ψ0=0。预先给φ:[0,R]→[0,R]、φ0=0、正尺度φ<t，并认证下面µ≤φ；φ本身不必非减。对全部满足这些原数据的边和全部允许选择成立，不从一次选择反判所有边。
- **Definitions / Conclusion**：g=λψ⁻¹，G(a)=a²+g(a)²，E=t²+2D，B=(t+sqrt(t²+4D))/2，µ=min{G⁻¹(E),ψ(B/λ)}，ℓ=g∘µ，W(t)=Σ_(j≥0)ℓ(µ^j(t))，W0=0。µ≤φ<t的好窗使外帽B不再活动；坏窗的原一步最大值仍须min{B,µ}。µ、ℓ连续严格增，µ^j↓0；W在全部正尺度或者皆有限或者皆∞。有限时W连续非减、零端为零，每条实际边s+W(a)≤W(t)，含零输出；零输入驻定。连续非减D与可逆ψ是明示前件，允许任意次数混支。
- **Local trajectory scope**：U开、允许关系在U_R={x∈U:d(x,S)≤R}逐点非空；原数据覆盖全部这些输入边及其输出真模评价，包括可能首出边。初值W(t₀)<d(x⁰,Uᶜ)时全部选择可无限续接、留U_R、有限长、强趋S∩U，距离≤µ^k(t₀)，点误差≤实际尾≤W(t_k)≤W(µ^k(t₀))。先支付含首出边的有限前缀再用覆盖，不循环假定留域。∞侧不作∞−∞。
- **Sharpness / Reverse quantifiers**：取U=Vψ=H、含二维、自由闭精确零集、完整闭F和全域非空完整J。每个t₀∈(0,R]存在一个F和同一条真实无限轨道，全部k同时达到t_k=µ^k(t₀)、s_k=ℓ(t_k)、锚积−D及真EB等号。有限W时同图点误差=实际余长=W(t_k)；W∞时同图点沿轴无界而距离趋0。因此W(R)<∞等价于同原数据自由完整类全部初值全部轨道有限长；W是最小共同实际尾、有限侧点误差界及非负距离支付。支付P用扩展实值P(t)≥s+P(a)定义。图可依初距但不随k换图，F可在非输出点为空；不称存在一个图同时达到所有连续初距。
- **Dependencies / Evidence**：D01/D04及[GF1–GT8自足证明](research/topics/dd2/functional_power_recovery.md#general-monotone-defect-exact-tail)。H*=min{B²−t²+µ²,2D}非减，配对两条µ递推给W(r)−W(a)≥(r²−a²)/(2ℓ(r))，同时保能量/步帽即得同一步支付；无需固定活动支、ψ凹性或ΣD有限。GT7以每步候选锚平方距离的有序交点构造完整投影加链，全纤维反代接口FX1–2不依幂式。GT8给单调振荡D、原线性ψ和预设φ=t/2，同一真实轨道无限换支且W有限。
- **Power recovery / Identity boundaries**：[PC1–CB2](research/topics/dd2/functional_power_recovery.md#functional-power-classification)把D=Mt^p、ψ=Kρ^q代入同一一般严格门和W，恢复三种临界常数、q>1/2有限长门及已声明准确距离/点/尾包络；仅导入BR标量渐近，不循环调用C470尾定理。固定目标仍逐式核GF3；点Q的方向抵消另属C471。原C401/C419默认吸收、C420零缺陷含平台、C458/C460/C461及原F1–F3各保自己的身份，不把此严格可逆版冒作一般原域的替代。
- **Counterevidence / Objections / Related Files**：三席实际终核无未关闭实质异议。更强固定signedΦ≥−D只继承正向，取等图须重核；必要性不转授固定F、指定S、连续单值子类、另加更紧φ或任意非单调D/ψ。[S06.10验收](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-functional-power-recovery-acceptance)、[F145](FAILED_ROUTES.md#f145)与[F148](FAILED_ROUTES.md#f148)保存原证书失效范围及混支证明的修复。公开新颖性未核。

<a id="c473"></a>
## C473-v1 · 固定单点次临界类的准确下降与最小真实尾

- **Status**：`derived-checked`；三席先独立重构，再逐读SP1–SP11、本卡、E785及八处实际合版，最后的正尺度与覆盖限定也逐处复读；无未关闭实质异议。
- **Exact Statement / Objects / Domain / Quantifiers**：固定有限维欧氏H、dim H≥1、S={z*}⊆zerF、λ,K,M,p,q>0、p<2/q，原Φ(t)=−Mt^p含零尺度、原ψ(ρ)=Kρ^q于[0,∞)，ρ=d(0,F(y))为完整真残差。给定原认证窗R₀>0，每允许边y∈𝒥(x)⊆JλF在t≤R₀受唯一输入锚z*和原真模约束。分支为q>1，或q=1且L=K/λ<1/2。存在只依原参数及R₀的共同R∈(0,R₀]，对全部该类F和边有效；不先按F/轨道选窗。
- **Definitions / Exact one-step conclusion**：c=λK^(−1/q)、m=1/q、h=K/λ^q；q>1时µsp(t)是f(a)=ca^m−a在零附近严格增段的小逆，q1时µsp=L t/(1−L)。Psp(t)=t+2Σ_(j≥1)µsp^j(t)，µsp/Psp连续严格增且零处0，正尺度0<µsp(t)<t。全部小窗实际边有a≤µsp(t)、s≤t+a及s+Psp(a)≤Psp(t)，零输入驻定。B_D(t)→0先排除f的远端分支，再合法取小逆。
- **Original target / Sharpness**：预先给φ0=0、正尺度0≤φ(t)<t，固定单点完整类在整个小窗统一认证a≤φ当且仅当µsp≤φ。φ仍是目标，µsp是计算包络；若另将更紧φ作为筛图的额外前件，反向须重核。Psp是最小共同真实总尾及非负距离支付；单点点误差恰e_k=t_k，最小共同点界为t而非Psp。
- **Local trajectories / Scope**：开U、允许𝒥在U_R逐点非空，全部原数据包括可能首出输出。Psp(t₀)<d(x⁰,Uᶜ)时先支付有限前缀含首出边，再用覆盖续接；全部允许轨道留U_R、有限长、点趋z*∈U，t_k≤µsp^k(t₀)、实际尾≤Psp(t_k)。只有允许关系等于完整J才量化全部近端选择。
- **Complete attaining operator / Strong quantifiers**：反向U=Vψ=H、精确zerF=S。存在一个全域连续单值F，其完整J为全域同胚，在给定原R₀全部输入均满足原负预算及真EB；对每个0<t₀≤R和任意初始方向，同一F的全部k达到t_k=µsp^k(t₀)、s_k=t_k+t_(k+1)、实际尾=Psp(t_k)。SP8先用小逆，再以足够小斜率的半径桥到原R₀，最后比例延拓；T(x)=−A(||x||)x/||x||、F=(T⁻¹−I)/λ穷尽全部纤维/根。原真幂EB保持全域，负预算只声明至原R₀。不是每个初距更换F或只在缩窗认证的较弱类。
- **Exact rates / Endpoints**：q>1时µsp~h t^q且µsp>h t^q，Psp=t+2h t^q+o(t^q)，故原目标C_A t^q小窗可认证恰需C_A>h；距离、点、实际尾的最佳共同渐近Q阶q、系数h，同图达到。q1时µsp=κ_s t、κ_s=L/(1−L)，Psp=t/(1−2L)，原目标κt认证iffκ≥κ_s且κ<1；距离、点、实际尾均逐步Q因子≤κ_s且可同图取等。
- **Dependencies / Evidence**：D01原近端及D04完整真残差；[SP1–SP11自足证明](research/topics/dd2/singleton_subcritical.md#singleton-subcritical-exact)以单点三角、小根隔离、移项支付和全域反号同胚直接推导。[C468/SN9–SN10](research/canonical/dd2_power_defect_finite_length.md#dd2-power-necessary-subclasses)是较宽正向先例，C427的线性单点校准是内部先例，均非本卡证明的隐藏前提。[BL5](research/canonical/dd2_power_defect_finite_length.md#dd2-power-subcritical-classification)负责与自由次临界失败对照。
- **Counterevidence / Objections / Boundaries**：M0排除，反号取等图负锚积不满足Φ=0；更强原signedΦ≥−D只继承正向，必要性重验。任意其他固定S不能使用s≤t+a；不授q<1或q1且L≥1/2。p/M可为松预算，不标作最佳实际缺陷指数。全部构造和恒等式是解析证据，不以计算替代证明。不认定公开新颖性；实际合版已独立终核，无未关闭实质异议。

<a id="c474"></a>
## C474-v1 · DD2有限长度与DD1统一收缩的完整算子严格分离

- **Status**：`derived-checked`；三新席已做四自检、独立重构并逐读八处实际合版及最后精度补行，无未关闭实质异议。不认定新构造或公开新颖性。
- **Exact Statement / Objects / Domain / Quantifiers — 主族**：任意q∈(1/2,1)、K>0，m=1/q，H=R²、S={0}、Q直角旋转，固定全域F(0)=0、F(y)=K^(−1/q)||y||^(m−1)Qy。对每个有限固定λ>0，c=λK^(−1/q)、ν=2m−2、α=2−m，取c²R^ν≤1的正窗，U=Vψ=H、完整允许JλF；原Φ=0、ψ(ρ)=Kρ^q全域，先指定φλ(t)=t/(1+c²t^ν/4)。λ改变时重新认证φλ及R，不称原目标在所有λ保持。
- **Complete graph / Definitions**：每个输入唯一a=µλ(t)满足a²+c²a^(2m)=t²，完整J由DS4矩阵穷尽；I+λF与J全域同胚，图闭、exactzeroS、零驻定，全部距离窗及中心位置球不变。原F单值使完整ρ=K^(−1/q)a^m=s/λ、Kρ^q=a，唯一锚内积0；µ是计算半径，不替换原φ。
- **DD2 conclusion / Actual trajectories**：原数据对全部正尺度受检边认证µ<φ（零处两者0），原r,z在能量支Σ>0=−Φ/t²，BΦ=t；原F1–F3也在同窗全部通过。实际模型对任意初值、任意R'≥t₀有尾L_k≤C_(R')t_k^α，C_(R')=2(1+c²R'^ν)^(m/2)/(αc)，全部轨道点趋0、有限长、ρ→0。任意开零邻域可置不变闭中心球给局部全选择；不由此宣称任意其他目标的位置域自动不变。正初距不终止，t_k~[(νc²/2)k]^(−1/ν)，s_k~c[(νc²/2)k]^(−m/ν)，m/ν>1。
- **DD1 failure / Strong quantifiers**：对同一个F、每个有限固定λ>0、每个κ∈(0,1)、任意包含0的输入/输出开邻域、正距离窗及正残差帽，存在真实完整边同时位于这些限制且a>κt。因a/t=(1+c²a^ν)^(−1/2)→1，a/ρ=K^(1/q)a^(1−m)→∞，任何有限线性真EB亦失败；重新选Φ或覆盖的允许选择不能救A。每个非零初值轨道也ratio→1、t_k^(1/k)→1，故既非Q也非R线性距/点误差。结论不涉及无界变步长或改算子。
- **Negative-anchor calibration**：另保旧F₋(y)=−||y||y+||y||^(1/3)Qy（F₋0=0）、λ=K1、q3/4、R₋=2^(−14)。H₋(a)=a√[(1−a)²+a^(2/3)]全域严增满射，DS11穷尽完整唯一根；原Φ₋=−t³、ψ₋=ρ^(3/4)、预设φ₋=(a²+a^(8/3))⁻¹(t²+2t³)在原Σ能量支取等。实际真ρ=a^(4/3)√(1+a^(4/3))，ψ₋(ρ)>a于正输出，K1只为最小共同系数；锚−a³≥−t³。C399-v2的b=δ1/2、C12给全小轨有限长和尾≤12t_k^(2/3)，原F1–F3同过；实际a/t→1及a/ρ→∞给同λ1分离。负锚小窗预算不外推全域。
- **Dependencies / Evidence**：D01/D04、C430原Σ、C400线性反演及C442零合同的[DD1原样映射](research/topics/dd2/dd1_recovery.md#dd1-dd2-assumption-map)、C399-v2用于负锚的显式尾；[DS1–DS6](research/topics/dd2/operator_separation.md#dd2-dd1-strict-operator-separation)自足核全部根、原Σ、实际支付、增量极限及排除量词。PL7是主图型的内部先例；C456-v1仍仅m≥2，未将其身份扩大为本有限长族。
- **Counterevidence / Scope / Related Files**：所证严格扩张以同一原图/目标/步长/真残差/允许边和零/覆盖/位置合同匹配。DD1的σ_R<T(L)只保证可选共同κ而非任意外给φ；原signedΦ在正尺度及E0/R/G保留，若原Φ(0)<0而零边另驻定，进入主式另列Φ_main(0)=0证书。不是由一次线性证书失败猜DD1失败，不把有限长度当Q线性；不授所有旧RLEB或其他方法的类包含与优势，后续任务另验。原目标与计算µ、q指数与局部幂系数、完整和允许关系均分开；[S07.01答卷](research/audit/DD2_ACCEPTANCE_CHECKLIST.md)已由三席实际终核签收。

<a id="c475"></a>
## C475-v1 · 旧普通RLEB统一兼容的完整算子分离及已存长度路线

- **Status**：`derived-checked`；三新席已实做四自检、独立重构并逐读八处实际合版及最后来源/原域补行，无未关闭实质异议。分离对象为以下具名旧合同，不指全部历史方法。
- **Exact Statement / Objects / Domain / Quantifiers**：保C474主族，任意q∈(1/2,1)、K>0、m=1/q、β=K^(−1/q)、H=R²、S={0}，固定F(y)=β||y||^(m−1)Qy、F0=0。每个有限固定λ>0，c=λβ、ν=2m−2、α=2−m。任意含0的开输入/输出邻域、正距离/真残差/图值帽，任何保持输入逐点覆盖的图块或允许关系必须采用完整唯一J。所有足够小输出球均出现，任意有效旧Ψ在整个小残差段强制Ψ(u)≥Ku^q。
- **Old contract identities**：当前普通原P1–P4的一般有限非减零连续Ω/Ψ、整窗κ直接兼容与可和预算；C02-v2全对图块及C02-v3幂锚版本；C09一般全对反射Dini版本；S19 prop:energy-certificate的可逆Ψ、R≤Ψ(barρ)、sup A/V≤η<1；当前cor:linear-energy-convergence。原完整J、完整真ρ及覆盖/位置不能改成抽样轨道。C209非统一τ和C212壳层另列，不在前述排除集合里。
- **Global RL / Complete evidence**：Cλ=M_-∘M_+⁻¹，M_±=I±λF，全域C¹；其导数D O D⁻¹，D=diag(1,sqrt(m))，故完整全对线性RL的最小全域系数恰sqrt(m)，在c||y||^(m−1)=1/sqrt(m)的导数取到。局部最小模不由此固定。原真EB Kρ^q全域取等、全域coverage、零驻定、可选全对Ω=sqrt(m)t的Dini与合法残差窗均成立；唯一最近锚反射恰t，迫每个旧有效Ω(t)≥t在小窗。
- **Exact exclusion / Proof**：BΩ=(t+Ω)/2≥t，任意旧直接商Ψ(BΩ(t)/λ)/t≥Kλ^(−q)t^(q−1)→∞，所以所有旧直接模和共同κ均失败。仅P3/P4还内生推出足够小输出a≤2κλρ，这不把原Ψ假设改成线性。可逆旧Ψ有Ψ⁻¹(t)≤βt^m，故V≤t²+c²t^(2m)、AΩ≥t²、AΩ/V≥(1+c²t^ν)⁻¹→1，sup≥1，排S19全部uniform energy及同形一般Ω门；线性真EB亦不可能。能量Q针对V而非距离，真实多项式距离与旧R线性结论给独立交叉检验。
- **DD2 / Concrete witness**：同一F每λ保C474先指定φλ=t/(1+c²t^ν/4)、原Φ0/ψ=Kρ^q、c²R_DD^ν≤1的原Σ与F1–F3；完整实际轨道finiteL/点0。具体q2/3,Kλ1,R_DD1时F(y)=sqrt(||y||)Qy，完整半径a²+a³=t²，s=ρ=a^(3/2)，原φ=t/(1+t/4)；对0<t₀≤1，尾≤4·2^(3/4)sqrt(t_k)，t_k~2/k、s_k~(2/k)^(3/2)；零初值另驻定。与旧合同比较的是同一原图和原步长。
- **Later certificates / Counterevidence**：C209普通Id的同B比较尾在q∈(1/2,2/3]对任意有效τ≥µ都发散（即使改用min{B,t}=t）；q>2/3时Ω=sqrt(m)t、精确Ψ、a_diss0、合法逆帽给τ=µ且比较尾可和，C209确能处理。C212已登记的全部所用锚对单调版本则处理整个主族：原同锚0及真g给Lsh(t₀)=2t₀+2^m t₀^α/[c(1−2^(−α))]，U=H和足够大评价帽合法。该正面使用同一Id核、完整F和物理轨道，未将F声称通常全对单调；故本例finiteL不具有“全部旧方法未能处理”的证据。
- **Dependencies / Evidence / Scope**：D01/D02/D04、[C474/DS1–DS6](research/topics/dd2/operator_separation.md#dd2-dd1-strict-operator-separation)；[RS1–RS7自足推导与原合同定位](research/topics/dd2/operator_separation.md#dd2-old-rleb-separation)包括普通逆域、全小输出覆盖、全对Jacobian、任意模排除与真实尾比较。RS7精确复用C209-v1/NGK13–20与C212-v1的锚定版，不把旧定理当成被反驳结论。C351零基点只作一致性对照。非零不变限制仍含原慢轨道；仅零初值、空支、环带、换F/核/度量/无界变步长不在本比较。未证明所有历史类集合包含或公开新颖性；C474身份不改。

<a id="c476"></a>
## C476-v1 · 有限长DD2完整近端在每个固定正定度量中的局部两点扩张

- **Status**：`derived-checked`；三新席实做四自检、独立重构并逐读八处实际合版和最后补行，未留实质异议。不认定公开新颖性。
- **Exact Statement / Objects / Domain — 主族**：固定C474的q∈(1/2,1)、K>0，m=1/q、β=K^(−1/q)、H=R²、S={0}、Q直角旋转、F₀(y)=β||y||^(m−1)Qy、F₀0=0；每个有限固定λ>0的完整J唯一全域。原欧氏Φ0、ψ=Kρ^q及先给φ=t/(1+c²t^(2m−2)/4)、c=λβ，认证c²R^(2m−2)≤1；全部完整轨道finiteL/点0，原F1–F3与实际尾均C474。
- **Second object / Scope**：C474/DS6的F₋(y)=−||y||y+||y||^(1/3)Qy、F₋0=0，仅以λ1给完整唯一全域J及DD2。原欧氏R₋2^-14、Φ₋−t³、ψ₋ρ^.75、预设φ₋=G⁻¹(t²+2t³)、G(a)=a²+a^(8/3)，Σ/原F1–F3通过，全小轨尾≤12t_k^(2/3)/点0；不将λ1全根或原窗默授任意λ。
- **Strong quantifiers / Conclusion**：对每个固定SPD W、任意包含0的开输入/输出邻域及正距离/真残差/原图值/λ图值帽，存在两条原完整边x_i=y_i+λF(y_i)同时入这些限制和原DD2窗，使||J(x₁)−J(x₂)||_W>||x₁−x₂||_W，并有〈ΔF,Δy〉_W<0。W只检验同一原映射，DD2的Φ/ψ/φ仍原欧氏；点对可依W及窗口，未交换量词。两个图均在任意小欧氏零邻域非单调；逐点覆盖图块/允许支因J唯一不能删两边。
- **Actual pairs / Evidence**：取W单位本征基e₁、e₂=Qe₁及0<w₁≤w₂，y₁=r e₁,y₂=(r/2)e₂。主族ΔF=βr^m(2^-m e₁+e₂)，dot_W=βr^(m+1)(w₁2^-m−w₂/2)<0；NM5平方差=-cA_Wr^(m+1)+c²B_Wr^(2m)，A_W=w₂−2^(1−m)w₁、B_W=w₁2^(-2m)+w₂，门cr^(m−1)<A_W/B_W。负图dot_W=(w₁2^(−4/3)−w₂/2)r^(7/3)−(w₁+w₂/8)r³，正平方项O_W(r^(8/3))；输入/输出平方差除r^(7/3)趋2w₁2^(−4/3)−w₂<0。欧氏显式r≤2^-12使扩张，r≤2^-15还保证两个输入都在R₋；任意W用其严格负首项再缩r。
- **Classical routes excluded**：对任意γ>0及任意欧氏单调关系A（容许多值/其他零集），固定W预条件关系J^W_(γA)(x)={y:W(x−y)/γ∈A(y)}不能在一个完整小零输入邻域包含原J的所有输出；仅包含上述两边已迫A图含(y_i,(λ/γ)WF(y_i))，单调积严格负。故同J的极大单调、凸次梯度/凸prox表示不可能。非扩张必要于同W通常θ平均映射（0<θ<1），真实扩张另排该路线；非单调本身不推出这一更强结论，F=−2I/λ1/J=−I为校准。
- **Dependencies / Boundaries / Counterevidence**：[NM1–NM6](research/topics/dd2/operator_separation.md#dd2-nonmonotone-complete-operators)以完整图坐标恒等、显式成对值和高阶项自足证明；D01/D04及C474负责原对象/全部根/DD2正面，C212保主族已有锚定壳层finiteL。F₀欧氏零锚积0仍不保证全对单调；F₋零锚firm能量失败2a³但距离下降，weak-Minty比=−a^(1/3)/(1+a^(4/3))→0，原R₋可用ε1/16、δ7/8。这些是原欧氏局部充分证书，不认证任何外部全图导入或最佳常数。稀疏状态/仅轨道、逐步变度量、非线性共轭、改变原J的换图/算法不由本项排除。C474/C475身份不改，所有旧方法或公开新颖性不作升级。

<a id="c477"></a>
## C477-v1 · 参数区间上的最近输入零锚缺陷给有限维全域覆盖

- **Status**：`derived-checked`。独立核算同伦、两种拓扑映射、零尺度、局部输出窗及反例。外部调用固定 arXiv:2611.23997v1 Theorems 2.5–2.7。
- **Exact Statement / Objects / Assumptions**：\(F:\mathbb R^n\rightrightarrows\mathbb R^n\) 全域非空值，\(S\subseteq\operatorname{zer}F\) 非空闭，固定 \(c>0\)。对每个 \(0<\mu\le c\) 和每个原图点 \((y,u)\)，设 \(z=y+\mu u,t=d(z,S)\)。设有 \(p_z\in P_S(z)\) 使 \(\langle z-y,y-p_z\rangle\ge\Phi_\mu(t)\)，其中 \(D_c(R)=\sup_{0<\mu\le c,0\le t\le R}[-\Phi_\mu(t)]_+<\infty\) 对所有有限 \(R\ge0\) 成立。\(F\) 下半连续闭凸值，或上半连续紧凸值。
- **Conclusion / Dependencies / Evidence**：\(\operatorname{ran}(I+cF)=\mathbb R^n\)。\(w=y-p\) 的同伦满足 \(z=p+\tau(b-p)\)、\(\mu=\tau c\)，由同一 DD2 步帽公式 \(B_{\Phi_\mu}\) 得 \(\|w\|\le r+(r+\sqrt{r^2+4D_c(r)})/2\) 且 \(r=\|b-p\|\)。平移映射分别用连续选择和 Schaefer，或直接多值 Leray–Schauder。见 [GDD、P1 与拓扑映射](research/topics/dd2/global_proximal_solvability.md#dd3-global-coverage)。
- **Scope / Counterevidence / Related Files**：给原 \(J_{cF}\) 全局覆盖，指定输出窗、图值截断、留域、指定距离下降、长度与收敛各按各自合同核。C478(a) 排除用仅固定参数的两条全局证书替代区间前件。Hilbert Z4 投影不在本结论内。全局覆盖的原图量词和优先性见 [文献记录](research/LITERATURE.md#lit-dd3-bly)。

<a id="c478"></a>
## C478-v1 · 固定参数覆盖反例与全参数非二次可解例

- **Status**：`derived-checked`。两例逐式核算完整图、真残差、参数和实际覆盖；仅相对指定文献前件作分离。
- **Exact Statement / Object A**：\(F:\mathbb R\to\mathbb R\) 为 \(y^2\)（\(y\ge0\)）与 \(y^2-y\)（\(y<0\)），\(c=1,S=\{0\}\)。全图锚下界 \(\Phi(t)=-t-t^{3/2}\) 与完整真残差模 \(\psi(\rho)=\sqrt\rho+\rho\) 成立，\(\operatorname{ran}(I+F)=[0,\infty)\)。见[反例](research/topics/dd2/global_proximal_solvability.md#dd3-fixed-step-obstruction)。
- **Exact Statement / Object B**：\(F:\mathbb R^2\to\mathbb R^2\) 在 \(y\ne0\) 取 \(-\|y\|^{-1/4}y+\|y\|^{-1/2}Qy\)，其中 \(Q\) 为直角旋转，\(F(0)=0\)。精确 \(S=\{0\}\)。对全部 \(\mu>0\) 与全部原边有 \(\Phi_\mu(t)=-2^{5/8}t^{9/4}-2^{5/6}t^{8/3}\) 和真模 \(\psi(\rho)=\rho^2\)。每个 \(c>0\) 完整原近端满域；无有限的 \(\gamma\) 使固定零锚的 \(\langle F(y),y\rangle\ge-\gamma\|y\|^2\) 在零点邻域成立。见[二维例和核算](research/topics/dd2/global_proximal_solvability.md#dd3-nonquadratic-example)。
- **Dependencies / Scope**：A 直接算范围，其两条证书不含 DD2 下降门。B 用二次式最小值和 C477，也可直接用径向或既有度数机制得覆盖；同一 \(c\) 另有正半径不变圆，故无全局所有轨道收敛。B 的分离只对 arXiv:2611.23997v1 的指定径向前件。

<a id="c479"></a>
## C479-v1 · DD 的逐尺度步长反演与消参范围

- **Status**：`derived-checked`，由 C430 逐支反解，原始坏层首端逐项核对。
- **Exact Statement / Objects / Scope**：固定同一 \(F,S\) 的候选参数共同证书 \(\Phi=-D\le0\)、原真残差模 \(\psi\)，对每个 \(t>0\) 指定 \(0<A(t)<t\)。以 \(q_t=\inf\{\rho\in D_\psi:\psi(\rho)>A(t)\}\)。若 \(0<q_t<\infty\)，DD2 在维数至少二的自由闭目标单边类的 \(a\le A(t)\) 判据为 \(\lambda\ge H(t)\)，其中 \(H(t)=\sqrt{t^2-A(t)^2+2D(t)}/q_t\) 于 \(D(t)\le A(t)(t+A(t))\)，其余为 \(B_D(t)/q_t\)。后支若首点属坏层则用严格不等号。空坏层直接通过，非空且首点为零则无有限步长通过该尺度。
- **Conclusion / Evidence / Dependencies**：[Pλ1–2](research/topics/dd2/parameter_selection.md#dd-parameter-inversion)给共用窗上确界、线性 DD1 的闭式步长严格门，以及 \(t\downarrow0\) 与 \(\lambda\downarrow0\) 的不同量词。共同 \(D=O(t^p),\psi=O(\rho^q)\) 且 \(q\min(1,p/2)>1\) 时，每个固定正步长可在自己的小窗认证任意统一目标比并求和，另用覆盖及位置门。固定图动力学、可解、留域和长度不由单边反演自动取得；C481 反驳取任意小正步长的无条件推断。

<a id="c480"></a>
## C480-v1 · 原算子独立角度及线性误差界给共同可用步长半直线

- **Status**：`derived-checked`。独立核球面同伦、最近锚在原评价球、角度两支、零输入及共同尾长。
- **Exact Statement / Objects / Domain**：\(F:\mathbb R^n\to\mathbb R^n\) 在闭球 \(V=\overline B(p_0,R_0)\) 邻域连续，\(S\subseteq\operatorname{zer}F\) 非空闭且 \(p_0\in S\)。所有 \(y\in V,\ p\in S\cap V\) 满足 \(d(y,S)\le\ell\|F(y)\|\)、\(\langle F(y),y-p\rangle\ge-\mu\|F(y)\|\|y-p\|\)，\(\ell>0,0\le\mu<1\)。取 \(U=B(p_0,r_0)\)，\(0<r_0<\min(R_0/2,\sqrt{1-\mu^2}R_0)\)，以 \(J_{\lambda F}\cap B(p_0,R_0)\) 为允许关系。
- **Conclusion / Quantifiers**：\(U\) 内每个输入对每个 \(\lambda>0\) 有球内根。最近输入锚给共同缺陷 \(\sigma_\mu t^2\)、\(\sigma_\mu=\mu/[2(1-\mu)]\)，及 \(s\le t/\sqrt{1-\mu^2}\)。给定任意 \(0<r<1\)，用 C479 或直接 [角度阈值 Pλ4](research/topics/dd2/parameter_selection.md#dd-parameter-raw-angle) 得共同 \(a\le rt\) 的参数半直线。从严格位置预算内任意初值，任取该半直线上的 \(\lambda_k\) 与允许根均留域、有限长并点收敛于 \(S\cap U\)。
- **Dependencies / Scope**：C479 给经 DD 分段的后端，C381 给直接角度几何。存在性用球面同伦和 Brouwer 度，逐边设定和条件见正文。所证为共同认证区间，非观察最优搜索、固定图最优步长或任意集合值局部规则。对比 C477 及 C481。

<a id="c481"></a>
## C481-v1 · 小步障碍与 Luke–Tam 的两类原图对照

- **Status**：`derived-checked`。直接完整求根，文献对照只核已指定的条件。
- **Exact Statement / Evidence**：[参数例](research/topics/dd2/parameter_selection.md#dd-parameter-small-step-examples) 的三个模型，均以真实原算子和完整原关系计算。平面 \(F=-I+2Q\) 每个正步长满域唯一，严格下降恰为 \(\lambda>2/5\)，锚缺陷比趋零仍可实际扩张。\(F=Q,\lambda_k=(k+1)^{-1/2}\) 每步收缩、点趋零且无限长。实线 \(F(y)=(2+\sin(1/|y|))y\)（\(F(0)=0\)）每个正步长完整覆盖且所有输出距比至多 \(1/(1+\lambda)\)，却因任意小同输入异根，对每个固定正步长都否定 Luke–Tam Definition 2 的局部全对条件。
- **Scope / Related Files**：第一例也可反解 Luke–Tam 的显式门，其证明 (29) 结合真残差恢复相同的实际能量因子。第三例只分离指定图前件。不同缺口和可回收结果见 [F166](FAILED_ROUTES.md#f166)。

<a id="c482"></a>
## C482-v1 · DD2 临界联合余量的商距离和物理渐近

- **Status**：`derived-checked`
- **Exact Statement / Objects**：有限维原近端及某最近输入锚，完整真残差模为严格增全域同胚 \(\psi\)，原 \(\Phi=-D\)，\(D\) 连续非减且 \(D(0)=0\)。置 \(g=\lambda\psi^{-1}\)、\(\epsilon=g^2/2-D\)。固定 \(1<m<2,\nu>2m,\beta\in\mathbb R\)；\(g/t^m\) 和 \(\epsilon/[t^\nu\log(e/t)^\beta]\) 在小窗均有正常数两侧界。
- **Conclusion / Evidence**：[IQ1–IQ8、IQ7a](research/topics/dd2/index_quotient.md#dd2-compensation-quotient) 给两份数据的对数余量商。最坏计步 \(N(u;t_0)\sim\int_u^{t_0}t/\epsilon(t)\,dt\)，有限侧准确实际尾 \(W(t)\sim\int_0^t u g(u)/\epsilon(u)\,du\)。两代表的计步与有限尾比值分别受 \(e^{\pm d_\epsilon}\)、\(e^{\pm(d_g+d_\epsilon)}\) 约束。常乘扰动给锐端点。允许有符号余量的 \(w=t^\nu\log(e/t)^\beta\) 加性商中，从 \(\epsilon=Aw\) 到坏保证的准确距离为 \(A\)。有限侧即使限制坏证书仍严格下降，该半径也精确。
- **Dependencies / Scope**：C472 的准确包络和同图实现，能量坐标精确差及总变差壳层求和。C424/WR9–WR10 已覆盖固定幂模的长度门；本项增加联合非光滑扰动和首项。反向只属自由闭目标完整图类，局部正向须覆盖及位置预算。仅核本页对象，未声称公开首创。

<a id="c483"></a>
## C483-v1 · DD1 同边指数配对与真实扰动球的锐分离

- **Status**：`derived-checked`
- **Exact Statement / Evidence**：[IQ9–IQ14](research/topics/dd2/index_quotient.md#dd1-paired-index) 给常数 \(L,\sigma\) 的锐距离比例 \(\kappa\) 与准确长度系数 \(\kappa/[L(1-\kappa)]\)，以及独立对数指数误差下到临界曲线的距离 \(r_*\)。同 \(\kappa\) 的系数可无界。平面 \(M=-I+2Q\)，单位步，连续单值全图扰动 \(F(y)=My+e(y)\) 帽为 \(\sup_{y\ne0}\|e(y)\|/\|y\|\)。全部选择点收敛的锐半径为 \(1\)；\(\varepsilon<1\) 时，最坏距离比 \(1/(2-\varepsilon)\)，实际尾系数 \(B_\varepsilon=\max_{|z-2i|\le\varepsilon}|z-1|/(|z|-1)\)。在半径 \(19/20\) 内有一个完整真实图，其两个独立最优指数不通过原 DD1 严格门，同边配对给锐 \(20/21\)。达到最慢距离的常数乘子未达到最长尾。
- **Dependencies / Scope**：C400、C472，和具体原图上的完整根估计与 Brouwer 覆盖。直接范数基线已有此原图收敛半径，配对改进的是矩形证书。证书的对数距离与原算子相对扰动是两种对象。仅在 \(t,a>0\) 且 \(\rho>0\) 的受检边使用比值，零输出、零驻定与留域按原合同。

<a id="c484"></a>
## C484-v1 · 可行芽商及径向历史丢失实际长度

- **Status**：`derived-checked`
- **Exact Statement / Evidence**：[三个反例](research/topics/dd2/index_quotient.md#dd-index-quotient-obstructions)。连续非减的严格正预算类中，普通一致拓扑按小窗相等取芽商，所有等价类稠密，所得商多点且仅有平凡拓扑。平面多值多项式 \(F(v,z)=\{(v^3,bv^2):b\in\{-1,0,1\}\}\) 在同一完整图、真实 \(\psi(\rho)=\rho^{1/3}\)、零缺陷、同一初值下共享整条径向历史，却有有限长收敛、无界漂移及有界不点收敛的选择。另用同一 \(\mu=(a\mapsto a+a^{5/2})^{-1}\) 和两套可逆原模、非减负缺陷预算给完全相同的准确包络，但最坏实际尾分别无限、有限。
- **Dependencies / Scope**：C177 的拓扑对照，C472 的完整图锐尾及显式三分支原图。否定按相同径向历史、准确包络或普通一致芽商判定原物理尾的推断。较弱幂模反例不影响原完整 DD1 的线性步长与尾长结论。

<a id="c485"></a>
## C485-v1 · 平面 DD 比例包的原图商及预算域拓扑

- **Status**：`derived-checked`
- **对象与结论。** 固定 \(\lambda>0,S=\{0\}\)。平面闭图完整近端全域非空、零驻定、比例有界。按闭共轭比例包 \(K(J)\) 相等取商。商距离恰是 Hausdorff，普通商拓扑来自全域逐输入相对 Hausdorff 图距离，每个点由同尺度可选全部乘子的完整近端实现。完整真 \(L\) 与最近锚 \(\sigma\) 是连续压缩（\(L\) 取扩展值）。有限指数的预算域给保序闭包。\(L>1\) 时，预算域于 \(\sigma=L/(L-1)^2\) 从闭盘变到具有 \(H_1=\mathbb Z\) 的集合；之后为闭环域。
- **证据与边界。** [OS1–OS5](research/topics/dd2/dd_object_space.md#dd-object-space) 给正则指数的全纤维证明、等距截面和两圆几何。拓扑变化针对预算域本身；真实迭代分层另见 C486。\(1\notin K\) 时齐次代表零集恰为指定单点。

<a id="c486"></a>
## C486-v1 · DD 比例包的拓扑锥、相层及长度层

- **Status**：`derived-checked`
- **对象与结论。** 在 C485 的全空间，Hausdorff 空间测地、有界闭窗紧；乘积准确描述齐次代表复合。临界层 \(\kappa(K)=\max|z|=1\) 给拓扑锥的截面，距离恰 \(|1-\kappa(K)|\)。同一 \((L,\sigma)\) 纤维可穿越收敛、保距和发散层，同 \((L,\sigma,\kappa)\) 的另一个纤维含 Hilbert 立方。实际长度系数 \(W\) 的有限子层是闭超空间。凸化保乘积、\(\sigma,\kappa,W\)，可改变 \(L\)。
- **证据与边界。** [OS6 与空间分层](research/topics/dd2/dd_object_space.md#dd-object-phases) 给逐图实现、最坏尾及临界逼近的全聚值。收敛门是整个等价类的统一保证；角依赖两步图排除对任意固定原图作反向必要推断，原图复合只导出包乘积包含关系。

<a id="c487"></a>
## C487-v1 · 累计路长包到末端比例包的开度量商

- **Status**：`derived-checked`
- **对象与结论。** 平面宏步的紧共轭包 \((z,c)\) 记录末端乘子和归一实际路长，\(c\ge|1-z|\)。乘法 \((z,c)\star(w,d)=(zw,c+|z|d)\) 连续且与真实按序拼接相合。任意紧包可用带共同标签的两步完整近端族实现。忘掉长度的投影是开商映射且到某指定投影纤维的距离恰等于末端包距离。
- **证据与边界。** [OS7–OS8](research/topics/dd2/dd_object_space.md#dd-cost-space) 给实现、紧性、匹配及同末端六倍实际总长例。一般两段标签须共同保留，各步独立任取不必保原宏包。

<a id="c488"></a>
## C488-v1 · 非齐次 DD 尺度包的同态收缩和临界纤维

- **Status**：`derived-checked`
- **对象与结论。** 连续的径向紧尺度包配有界尺度窗一致 Hausdorff 拓扑。依实际半径更新给连续乘法；\(P(t)\mapsto P(st)\) 将其经幺半群同态强变形收缩到常值切向包。固定单位盘比例、\(K(0)=\{1\}\)，在正固定窗的完备尺度空间中，全部轨道趋零是稠密 \(G_\delta\)，坏包亦稠密。
- **证据与边界。** [OS9 与临界纤维](research/topics/dd2/dd_object_space.md#dd-scale-space) 保所有径向标签的完整原图，将 \(\beta>1\) 真幂误差模放进非恒定空间。尺度趋零收缩保空间结构，有限长度及非径向状态依赖另须证书。

<a id="c489"></a>
## C489-v1 · 方向接续图的准确长程指数与有限原图证书

- **Status**：`derived-checked`
- **对象与结论。** 固定欧氏空间、单点目标、固定步长；紧方向边 \(E=(u,v,r)\) 前向全覆盖且 \(0<\ell_0\le r\le L_0\)。齐次代表为完整闭原近端。准确长程原倍率的对数 \(\Gamma\) 等于最大平衡边测度积分、最优连续方向势上界、收敛的保守有限覆盖最大循环均值。负指数恰刻画全部实际轨道趋指定零点，给有限长度和任取 \(q>e^\Gamma\) 的严格势；非负侧有一条实际轨道每个前缀半径都不低于 \(e^{n\Gamma}t_0\)。连续严格势也通过小尺度边极限给非齐次局部充分性。
- **证据与边界。** [TP1–TP3](research/topics/dd2/topology_payoff.md#dd-compact-direction) 的固定块紧性、有限图差分势、方向连续分割及路径紧覆盖。任给固定 \(N\) 的完整原模型在任何固定范数下前 \(N\) 个块都不能统一下降，但有有限图严格证书，原作用无方向包不认证。遍历最大平均本身有公开先例；本文给 DD 原图实现与可检方向盖。负侧转授任意非齐次须有共同覆盖、正倍率上下界、局部留域。

<a id="c490"></a>
## C490-v1 · 临界方向漂移积分推出原长度及真实幂率

- **Status**：`derived-checked`
- **对象与结论。** 平面全允许边 \(\Delta/t^p\) 共同正上下有界、\(\log(a/t)/t^p\) 共同有界，零驻定、有覆盖。设闭零端漂移图上按方向取 \(b=\max(\log(a/t)/\Delta)\) 的极限比。若 \(\overline b<0\)，连续上包及圆周周期方程给 \(C^1\) 方向势，使加权半径每步减少与 \(V^{p+1}\) 可比，支付实际原步。全部小初值轨道有限长、点距与实际尾均具 \((t_0^{-p}+k)^{-1/p}\) 两侧阶。平均严格负亦为该类别严格方向势的必要条件。
- **证据与边界。** [TP4–TP5](research/topics/dd2/topology_payoff.md#dd-angular-drift) 给一个固定全域连续单值完整原算子，最高真误差界阶 \(1/3\)，正边有锚定四次缺陷帽。任意固定步数、任意固定范数、任意小窗都有实际相应块扩张，仍全部小初值点趋零、原尾有限且有准确阶。必要性只对方向势，零均值与变号速度未认证。

<a id="c491"></a>
## C491-v1 · 固定完整 DD2 数据的 Baire 长度分类与任意 Gδ 相位实现

- **Status**：`derived-checked`
- **对象与结论。** 平面指定图族，固定全径向更新 \(t=a+a^m\)、精确完整真 \(\rho=\|y\|^m/\lambda\)、逐尺度最优有符号锚下界零。统一全类有限长当且仅当 \(m<3\)。\(m\ge3\) 时，包空间中每一正初值都有原无限长选择的集合为稠密 \(G_\delta\)，所有选择都有限长的图也稠密且第一纲。用基段两端粘合的圆周相位，任一 \(G_\delta\) 集可由一个完整图准确实现为允许无限长的初值相位集。
- **证据与边界。** [相位与类别正文](research/topics/dd2/topology_payoff.md#dd-length-phase-classification) 保径向支达到全纤维真残差、边界饱和支使最佳有符号锚取等、额外边至多用一次。阈值的严格子类来自额外实际半径更新，一般只有缺陷和残差模的 C472 半阶边界保持。非平凡角支需要多值 \(F\)。相位结果用固定窗，所有真实轨道都点趋零，长度与点率须分别读取。

<a id="c492"></a>
## C492-v1 · 固定最优 DD1 数据的原图次数及稳健可解性

- **Status**：`derived-checked`。独立复核紧开形变、最优常数、零度内球改写和尾长。
- **Exact Statement / Evidence**：[证明](research/topics/dd2/degree_and_coverage.md#dd-degree-coverage)。固定有限维 \(n\ge2\)、单点锚、\(m\ge3,\lambda>0\)，取所有连续原输入映射 \(H=I+\lambda F\) 满足 \(H(0)=0,\|H(y)\|\ge m\|y\|\)。同一严格 DD1 数据 \(L=1/(m-1),\sigma=(m+1)/m^2\) 在每个次数类都可同时最优且准确距比同为 \(1/m\)。紧开路径分量由整数次数刻画，稳健全局满射恰为非零次数；次数零兼有可解或缺像，任一全覆盖者可在不改共同 DD 条件的紧开任意小扰动下失去局部覆盖。
- **Scope**：完整单值连续图，固定参数。非零次数给全根几何距离、原范数有限尾，零次数反向只在明定拓扑。与 C478 和 C485 的对象区别、Hopf 分类的引用见正文。

<a id="c493"></a>
## C493-v1 · 近端边界相对次数与中间参数零尺度证书

- **Status**：`derived-checked`。逐项核空间对、同伦及完整原根的恢复。
- **Exact Statement / Evidence**：[证明](research/topics/dd2/degree_and_coverage.md#dd-zero-slice-coverage)。紧的原图子关系 \(X\) 在闭球或紧目标的闭距离管上，其投影拉回相对定向类非零；所有中间参数的边界原图像避开零目标，最终边界像避开认证输入域。则该域内存在见证子图中的完整原根。允许任意多分支，只需相对类；紧无环纤维是一个充分入口。连续单值弱 Minty 与真误差界的特化在 \(\eta C<1\) 的边界帽下获得所有 \(\lambda>2\eta\) 的局部覆盖和有限长，等号不能保证覆盖。
- **Dependencies / Scope**：C477 的参数证书作为比较，拓扑使用相对长正合列与 Vietoris–Begle 导入。局部存在与远根排除分开，轨道动力须同窗核 DD 前件。一般图的次数用已指定系数域，光滑定向带边界流形的根数结论另要求正则值。

<a id="c494"></a>
## C494-v1 · 完整真残差的准确一阶稳健半径

- **Status**：`derived-checked`。对偶、真纤维回归与欧氏叠加原理的逐项映射已复核。
- **Exact Statement / Evidence**：[R1–R8](research/topics/dd2/sharp_residual_radius.md#dd-exact-robustness-radius)。单点有限维零目标，\(m>1\)，完整紧凸纤维在归一化后统一 Hausdorff 趋向连续紧凸 \(W\)。闭方向测度给严格一阶门。其归一化最优值 \(\eta_*(W)\) 同时是到失去严格证书的准确 Hausdorff 距离，以及误差 \(E_\lambda\le\eta\lambda\|y\|^m\) 的严格两侧分界。下侧局部所有分支有限长，步长总和发散时给两侧点率，上侧对固定步长重建同一原图的真实离窗前缀。逐 \(\lambda\) 的双 Lipschitz 共轭保真残差并恢复原 DD2 正锚。全域齐次版本给 DD3 完整覆盖。
- **Scope**：临界预算本身由高阶项决定；一般局部图需另排远根。上侧使用 Ambrosio–Trevisan Theorem 7.4 与凸纤维平均。\(m=1\) 只转授充分侧并限制小参数。

<a id="c495"></a>
## C495-v1 · 近端临界二阶方向补偿及物理长度分界

- **Status**：`derived-checked`。独立核对归一化二阶展开、零端实际标签量词、覆盖及积分尾。
- **Exact Statement / Evidence**：[CA1–CA5](research/topics/dd2/critical_angular_compensation.md#dd-critical-transport)。完整小输出纤维有一致齐次两阶展开，\(m>1,0<q\le m-1\)，\(h\in C^2\) 的一阶方向耗散非负。以其零层的封闭测度对下一阶场与离散 Hessian 的合代价取最小，严格正则可取共同二阶方向校正。原真误差 \(E=O(\lambda r^{m+q})\) 的小系数可吸收，有局部覆盖、距离率和 \(q<1\) 时的物理尾。饱和全临界且步幅有下界时，真实路径有限长当且仅当 \(q<1\)，恢复半阶条件。特定齐次子类可判定 C494 在最优误差预算处的动力。
- **Scope**：必要侧对实际实现且一阶项 \(o(r^q)\) 的临界标签。变步长点收敛要求参数和发散。整体零平均继续退化及非凸远根保持开放。

<a id="c496"></a>
## C496-v1 · 正维光滑零集的尖锐局部 DD1 阈值

- **Status**：`derived-checked`。独立核切向极限、余维分支及同一目标芽上的真实完整图坏轨道。
- **Exact Statement / Evidence**：[G1–G3](research/topics/dd2/smooth_target_geometry.md#dd-smooth-tangent-threshold)。有限维闭目标的正维无边界 \(C^1\) 芽，固定 \(L,\sigma\) 的完整真 DD1 数据，降距与有限尾的严格统一缺陷门由切空间和余维决定。\(L<1/2\) 的准确门为 \(L^{-2}-2\)。\(L\ge1/2\) 时，高余维为 \((2L^2)^{-1}\)，余维一为先取 \(2\) 后取 \(L^{-2}\)。超严格门后的任意预算，在每个固定目标芽均实现完整坏轨道；仿射目标在等号达坏侧。
- **Scope**：阈值针对数据统一类。曲率可决定固定曲目标的等号情形，见 C497；全轨道正向保覆盖及留域。

<a id="c497"></a>
## C497-v1 · 临界平面曲线的曲率校正距离与最优三阶门

- **Status**：`derived-checked`。独立复核异侧四阶展开、真实边的可达性和三阶最优势。
- **Exact Statement / Evidence**：[G4–G10](research/topics/dd2/smooth_target_geometry.md#dd-critical-curvature-gauge)。紧嵌入 \(C^3\) 平面曲线，\(L<1/2,\sigma=L^{-2}-2\)，用带符号曲率修正法向距离。等号活跃支的统一三阶漂移准确，校正距离允许的曲率导数门严格大于原真距离两步门，容许量是三倍，且在正线性主项的光滑法向势类达到最优。严格新门给全部受认证轨道的 \(O(k^{-1/2})\) 目标距离。高维非脐点给逐边光滑法向势的二阶阻碍。
- **Scope**：可逐边选择的完整关系类中的最坏系数及有覆盖的同一图正向动力。每条满足严格新门的连通曲线均容许一个完整覆盖图达到该率、无有限长及点收敛。若原距离两步门严格失败，同一个完整图击穿任意固定步数的原距离下降。更高维多步势须另证。

<a id="c498"></a>
## C498-v1 · 几何收敛中的全局归一动力表达与 Dini 正反门

- **Status**：`derived-checked`。独立核完整反解、强单调、真残差、Dini 和共同时标。
- **Exact Statement / Evidence**：[GE1–GE5](research/topics/dd2/global_dynamical_expressivity.md#dd-global-dynamics)。任意紧无边界光滑流形流可由全局 \(C^1\) Lipschitz 强单调近端的归一方向按无界细采样复现。一致精确 \(q\) 距比、共同几何真尾，及标量导数 \(DJ(0)=qI\) 同时成立。任何非 Dini 导数模都允许这种表达，且通过悬挂和同一半径的时标能精确返回任意光滑微分同胚的全部迭代。Dini 侧给 \(C^1\) 线性化与方向极限。
- **Further Conclusion / Scope**：[US1–US5](research/topics/dd2/global_dynamical_expressivity.md#dd-global-scalar-profile-indistinguishability) 在给定紧流维数下，令所有参数的完整关键信息 \((t,a,s,r_F,\langle x-y,y\rangle)\) 的精确联合像一致，同时承载任意流。方向复现不转授原映射的熵或非收敛。

<a id="c499"></a>
## C499-v1 · 精确径向律对凸函数近端的刚性

- **Status**：`derived-checked`。归一后的梯度能量积分正反两向独立复核。
- **Exact Statement / Evidence**：[GE6](research/topics/dd2/global_dynamical_expressivity.md#dd-gradient-radial-rigidity)。凸 \(C^1\) 势的局部 Lipschitz 梯度 \(J\) 固定零点，若范数只依赖输入半径，且正半径的像范数为正，则 \(J\) 必沿原射线。真正凸近端全空间精确距比 \(q\) 因而只可能是 \(qI\)。
- **Scope**：全输入精确径向律。只在选定不变编码族上取固定距比，不自动触发此刚性。

<a id="c500"></a>
## C500-v1 · 固定强凸可计算近端的半空间到达不可判定

- **Status**：`derived-checked`。独立核显式光滑级数、Hessian 余量、逆计算和停机归约。
- **Exact Statement / Evidence**：[CU1–CU2](research/topics/dd2/convex_proximal_reachability.md#dd-native-convex-undecidable)。存在固定三维 \(C^\infty\) 可计算 \(f\)，\(7I/9\preceq\nabla^2 f\preceq9I/7\)，与固定有理开半空间。单位精确近端全域单值，满足标准 DD1 及可计算的几何真尾。仅改变有理初值，该完整轨道是否进入半空间为 \(\Sigma_1^0\) 完备，且在最小点的全阶 Taylor 数据与标量二次函数一致。
- **Scope**：精确边界命中、仅初值变化。终点仍有效已知。正距离目标及有限容差可达性的判定不由此反驳。

<a id="c501"></a>
## C501-v1 · 有限近端观测的共同最近根插值

- **Status**：`derived-checked`。交叉复核各中心的平方距离、同中心多锚、非单调真残差与完整图重建。
- **Exact Statement / Evidence**：[定理 1](research/topics/dd2/directional_observations.md#dd-observation-conic)。固定有限维、单一 \(\lambda>0\)、非负缺陷 \(D\) 及有限输出模上包络。观测给出有限个真实图值和指定候选。若中心仿射秩低于环境维数，则有限根的凸二次提升约束与全部相容闭图的平方距向量等价；线性目标的上确界精确判定全类收缩。二次 \(D\) 时可用二阶锥，非单调真模保留未达上确界的严格右端。
- **Scope**：可用一条共同正交补重建见证根及辅助入边。满秩时二阶锥仍给上界，有额外等式且全域非减模时恢复精确。固定平滑算子或不同步长合同的锐性另论。

<a id="c502"></a>
## C502-v1 · 单图向量误差的精确降距判据

- **Status**：`derived-checked`。交叉复核球面外推、闭球帽等号、原真残差和维数。
- **Exact Statement / Evidence**：[定理 2](research/topics/dd2/directional_observations.md#dd-vector-distance-gate)。在维数至少二、固定步长、非负连续非减 \(D\) 下，保留实际图误差向量及真实残差模的有限上包络。任意相容闭多根集的一步比例界等价于一个球帽支持值或一个标量权重的联合范数门。失败用至多三个根及额外入边给全域覆盖的完整图。一条连续单值非单调图上同范数异方向一过一败。
- **Scope**：\(O(n)\) 向量工作外加常数次标量运算或求逆。比较尺度固定。零缺陷且短尺度另有可用证书时，应与优化后的缩步范数规则比较。[严格分离](research/topics/dd2/directional_observations.md#dd-vector-strict-example)。

<a id="c503"></a>
## C503-v1 · 多图观测的重心判据与物理位移预算

- **Status**：`derived-checked`。交叉复核同一任意根上的方差恒等式、目标半径的同一步转移、长度守卫及参数族。
- **Exact Statement / Evidence**：[定理 3](research/topics/dd2/directional_observations.md#dd-observation-barycentric)。同一闭集合上已核证若干真图对。非负连续非减 \(D\) 时以给定非负重心权重计算目标降距和观测式的输入距离下界；再控实际位移，则有覆盖及同窗的接受轨道线性降距且有限长度。两条不同输出的记录可在非孤立零集、无全根弱 Minty 界的完整全图族上认证 \(q=7/8\)，每条单独使用均不能认证任何 \(q<1\)。
- **Scope**：精确性只在单记录时由 C502 给出，多记录重心式是廉价充分证书。已有图值的复用和强求解器的总成本另比较。[可变参数族](research/topics/dd2/directional_observations.md#dd-observation-two-records)。

<a id="c504"></a>
## C504-v1 · 有限近端观测下的最优条件均方更新

- **Status**：`derived-checked`。独立核严格端点、零距离、有限候选表、法向镜像和覆盖回退。
- **Exact Statement / Evidence**：[定理 1](research/topics/dd2/randomized_observation_updates.md#dd-random-observation-value)。C501 的相容类非空，观测包有正交补，平方尺度缺陷连续凹。对包内闭凸更新域，最优均方超额是紧凸提升上各标签根的可达平方距离之最小值的最大值，最优输出只需在极大提升根的凸投影之间按权抽取。有限候选表有相应的点–标签对公式。整个包无约束时，与任意环境输出同值。
- **Scope**：固定观测后对每一个相容图验证一个共同分布，保证取条件期望。二次缺陷用二阶锥。持续认证及统一物理位移控制给几乎处处有限长和点收敛。

<a id="c505"></a>
## C505-v1 · 确定与随机下一点的严格分离

- **Status**：`derived-checked`。独立核一条记录和单纯形两族的最近根、完整图实现及任意环境输出下界。
- **Exact Statement / Evidence**：[一条记录](research/topics/dd2/randomized_observation_updates.md#dd-random-observation-separation)可有最优均方比 \(4/5\)，最优确定比为 1。[单纯形族](research/topics/dd2/randomized_observation_updates.md#dd-random-observation-simplex)对每个整数 \(k\ge2\) 用 \(k+1\) 条记录，任意至多 \(s\) 个支撑点的最优平方距比为 \(1/\min\{s,k\}\)，不限制支撑恰为 \(1/k\)。两族位移都有输入距离比例界。
- **Scope**：任意闭集的真图观测信息类，可构造非凸多根目标。若附加闭凸目标，均值由 Jensen 得相同或更好保证。

<a id="c506"></a>
## C506-v1 · 环境位移球相对于观测包截面的锐界

- **Status**：`derived-checked`。独立核两半球下界、三条真实观测的全图实现和渐近近端尺度。
- **Exact Statement / Evidence**：[环境位移球](research/topics/dd2/randomized_observation_updates.md#dd-random-observation-ambient-ball)。C504 的观测包余维 \(d\ge1\)，给同一输入中心和硬位移半径。环境球与包内球的最优均方因子分别为 \(W_B,V_B\)，则 \((1-a_d^2/4)V_B\le W_B\le V_B\)，其中 \(a_d\) 为均匀单位向量第一坐标的绝对期望。每个 \(d\) 的乘性界均有兼容全图族渐近达到。二维显式例中 \(V_B=1/2\)，\(W_B\le99/200\)。
- **Scope**：包内公式一般不等于整个环境球值。乘性比较不需要输入距离的正下界，均方不等式直接处理零距离。

<a id="c507"></a>
## C507-v1 · 固定三维内循环轨迹的查询认证分离

- **Status**：`derived-checked`。独立核旋转插值的同时强单调、余强单调和真残差界、热启动量词、前两条重心余量及 129 个有理复算点。
- **Exact Statement / Evidence**：[Richardson 族](research/topics/dd2/observation_query_complexity.md#dd-observation-query-complexity)。固定 \(M\ge256\)、\(q=19/20\)，连续、\(1/M\) 强单调及 \(1/M\) 余强单调的三维生成图以给定步长产生观测。两条历史记录认证确定更新所需查询恰为 2。只见当前记录与公共信息、要求对每张相容完整图安全时，首次可认证查询数为 \(\Theta(M)\)，下界允许随机选点。
- **Scope**：固定轨迹的逐记录认证下界。改变试探点、拥有初值及历史、使用已知梯度结构或增强锚界会改变信息集。其中一个不同 Richardson 步长也只需两次查询。

<a id="c508"></a>
## C508-v1 · 单条观测的标量最优均方公式与三点必要性

- **Status**：`derived-checked`。交叉核正交镜像、可达半径端点、超梯度概率及双向扰动下界。
- **Exact Statement / Evidence**：[标量公式](research/topics/dd2/single_observation_randomized.md#dd-single-random-scalar)。单条真图记录、非负连续凹平方尺度缺陷 \(\delta\)、有限正输出半径 \(R\) 且有正交补。唯一根 \(b=[V-\delta(R^2+b^2)/V]_+\) 给最优均方比 \(R^2/[R^2+(b-\|x-z\|)_+^2]\)，最优分布至多三点。[泛型三点区间](research/topics/dd2/single_observation_randomized.md#dd-single-random-three-points) 的三点与概率唯一。
- **Scope**：降距对固定观测的全部兼容图取条件期望。缺陷平方尺度凹，范围含二次缺陷；严格半径上端由合法逼近处理。

<a id="c509"></a>
## C509-v1 · 固定方向上复用裁剪校准图的仿射矩

- **Status**：`derived-checked`。独立核查共线和垂直行、两个盒边同时穿过、区间端点选边及横向事件覆盖。
- **Exact Statement / Evidence**：[参考线事件](research/topics/calibration/directional_reuse.md#calibration-line-index)。固定盒、正对角目标和参考线。沿线事件的有符号前缀与横向可能换侧的事件子集，精确恢复原单值对偶图及逐行选边的 Newton 矩阵。每个非平行阈值的最短触及半径可由正交分量直接求得。
- **Scope**：精确算术。计入预处理、首批摊销和原问题全权重输出。候选事件可达线性量级，算例收益另列。

<a id="c510"></a>
## C510-v1 · 割线矩阵区间的准确根包络与覆盖

- **Status**：`derived-checked`。独立复核奇异矩阵区间像、凸集最优性与有界盒的无根和外根实现。
- **Exact Statement / Evidence**：[椭球及覆盖](research/topics/calibration/directional_reuse.md#calibration-secant-ellipsoid)。给中心真图残差 \(r\) 和任意紧凸偏移集 \(K\) 上的割线序界 \(0\prec L\preceq M(h)\preceq U\)，所有候选偏移 \(-M^{-1}r\) 组成显式（可退化）椭球 \(E\)。若 \(E\subseteq K\)，则有根；若 \(E\subseteq\operatorname{int}K\)，则全部根都在 \(E\)。当 \(0\in K\)，两条件分别准确刻画在只保留上述信息的有界盒校准类上保证有根、保证有根且全根均在闭 \(K\) 的条件。
- **Scope**：行数据可在压缩类中改变。利用盒各行可在球内得到具体序界。全根包络与根唯一性的边界不同，正文给有理多根反例。

<a id="c511"></a>
## C511-v1 · 联合割线信息的准确非精确步降距门

- **Status**：`derived-checked`。独立核查最近点量词、球极值端点、相容有界盒图与同标量谱窗分离。
- **Exact Statement / Evidence**：[矩阵 DD 门](research/topics/calibration/directional_reuse.md#calibration-dd-matrix-gate)。在 \(P\succ0\) 度量、全部根已知由 C510 包络、给定 \(x-y=\lambda P^{-1}r+e\) 且 \(0<q<1\) 时，划定根偏移的球包含足以保证 \(d_P(y,Z)\le qd_P(x,Z)\)。在满足严格球覆盖门、只保留 \(P,r,L,U,R\) 的压缩模型类内，该包含也是统一保证的必要条件。
- **Scope**：球极值可在低维对称特征分解后用标量极小化求出。保留完整误差向量。闭包含只保存在，不能单用作全根降距。完整 PPA 的总成本待测。

<a id="c512"></a>
## C512-v1 · 固定 Covertype 校准图的精确正则性半径

- **Status**：`derived-checked`。独立核固定行的有理 KKT 构造、线段积分、闭端点极限与外根射线，复算的有理输出一致。
- **Exact Statement / Evidence**：[冻结输入上的临界半径](research/topics/calibration/covertype_regularity.md#covertype-dual-regularity)。同一 581,012 行、14 列归一化 binary64 矩阵、锚点与方向，取 \(|t|\le1/4\)、横向半径 \(E\ge0\) 的闭管域。图在管域内强单调当且仅当 \(E\le E_*\)，而每个管内点对应的全空间对偶解都唯一当且仅当 \(E<E_*\)。\(E_*\) 由 4 阶有理系统定义，位于 \((0.134872915091074,0.134872915091075)\)。
- **Scope**：以代码登记的矩阵和向量为判定对象。局部强单调的边界包含端点。全空间对偶唯一性的边界是开端点。

<a id="c513"></a>
## C513-v1 · 闭凸目标的精确投影尾与两个轨道阈值

- **Status**：`derived-checked`。独立核两个投影上界、平面三角形实现、壳层求和、完整纤维及 Stieltjes 势。连续单值反向构造在有限维仿射零线实现。
- **Exact Statement / Evidence**：[点收敛与长度](research/topics/dd2/convex_target_integral_thresholds.md#dd2-convex-projection-threshold)。闭凸目标、原真残差、可逆原模 \(g=\lambda\psi^{-1}\le2t\)、连续非减缺陷 \(D\) 与正余量 \(\delta=g^2-2D\)，以 \(\mu=(t^2+g^2)^{-1}(t^2+2D)\) 迭代。统一点收敛与有限投影长恰等价于 \(\sum\sqrt{\delta(\mu^n(t))}<\infty\)，统一全长恰等价于 \(\sum g(\mu^n(t))<\infty\)，两和从 \(n=1\) 起。给投影长的精确 Bellman 递推与同阶界。对 \(\varepsilon=\delta/g^2\) 非减的子类，两门分别为 \(\int_0^t r/(\sqrt{\varepsilon(r)}g(r))\,dr<\infty\) 与 \(\int_0^t r/(\varepsilon(r)g(r))\,dr<\infty\)。
- **Scope**：固定 \(\lambda\)，距离窗覆盖另假设，不另施加小于 \(\mu\) 的下降目标。仿射类的最坏点误差精确。充要量词取共同数据类；同一给定算子可以表现更好。

<a id="c514"></a>
## C514-v1 · 临界原图上用单次近端查询恢复点收敛与有限长度

- **Status**：`derived-checked`。独立核中点与全步的联合势降、无需 Lipschitz 的随机长度门、留域、零缺陷反向和单次图查询接口。
- **Exact Statement / Evidence**：[临界近端松弛](research/topics/dd2/critical_proximal_relaxation.md#critical-relaxation)。闭凸目标，完整真残差下界 \(b(d(y))/\lambda\)，连续非减 \(b\)，每条允许真图边的最近输入锚积至少 \(-b(d(x))^2/2\)，距离窗上逐点覆盖。给定查询输出后独立公平选全步或中点，距离几乎必然趋零，\(\int_0^t r/b(r)\,dr<\infty\) 保期望有限总长与几乎必然点收敛。若 \(b^2\) 对平方半径 Lipschitz，确定取中点也成立。若 \(b\le2t\) 且基准积分发散，连续单值零缺陷图可使任意逐步 \(\alpha\in[1/2,1]\) 有界不收敛。
- **Scope**：切向与法向分别支付，不需在线投影、调度步长或新图值。固定常数松弛的反例见 [F181](FAILED_ROUTES.md#f181)。外层调用数的严格改善在构造族成立；未计入一般内层成本。

<a id="c515"></a>
## C515-v1 · 单查询标量松弛的最优平方步势降

- **Status**：`derived-checked`。独立核中点的两分支、全步与中点的混合常数、同查询数据的闭凸二目标见证及固定分布的唯一性。
- **Exact Statement / Evidence**：[最优随机松弛](research/topics/dd2/optimal_random_relaxation.md#optimal-random-relaxation)。在 C514 的临界数据类上，固定分布以 \(1/4\) 取全步、\(3/4\) 取中点，保证 \(G(t)=t^2+b(t)^2\) 的条件期望降幅至少为 \(3\|x-y\|^2/16\)。该常数对整个标量更新类准确，允许分布依赖当前输入、相同近端输出及共同真残差信息。固定分布中最优者唯一；按观测自适应的确定标量更新最优系数为零。
- **Scope**：最优量是单位近端查询的 \(G\) 势降与查询前真步长平方之比。目标闭凸但不暴露投影或实际距离。允许标量 \(\alpha\in[0,1]\)，随机上界可取连续单值原算子且完整预解式全域可解。若评分使用窗外常值延拓，跨有限维的任意环境输出仍不能提升随机系数。未比较额外查询，也未把界转授总耗时。


<a id="c516"></a>
## C516-v1 · 任意闭目标上用标量记忆确定支付临界 DD

- **Status**：`derived-checked`。两席独立发现规则并重建证明，交叉核一般闭目标、逐边最近锚、零位移延拓、完整真残差、初始化、留域与实际长度。BOSS 与反驳席另核非凸单位圆例。
- **Exact Statement / Evidence**：[合同与 M1–M5](research/topics/dd2/deterministic_memory.md#dd-deterministic-memory)。有限维、非空闭目标（不要求凸）、连续非减正位移模 b、距离管覆盖、输出留在模定义管内及每条允许真图边存在一个最近输入锚，锚积至少 −b(d(x))²/2，输出完整真残差至少 b(d(y))/λ。首步全取并记录 U=||x−y||；以后位移平方≤4U²/5 则全取并重置，否则取中点。每步一次查询，算法不计算 b、投影或真残差；所有允许轨道不增距并趋近目标。记忆势 E=d²+U²/2 自首步初始化后（k≥1）每步下降至少 max{s²/8,U²/10}；J=∫r/b 有限给实际有限长与点收敛，b(t)≥μt 给 E 几何收缩。
- **Scope**：允许依历史选边；完整预解式须逐输出验证同一合同。保护更新形式与 SuperMann 有直接先例，新增为该最近锚类的证书及保证；不把 C515 的无历史单步最优性解释为全算法障碍。非精确子问题与现实总成本尚未认证。[复算](research/code/dd_memory/README.md)。

<a id="c517"></a>
## C517-v1 · 任意残差模的近端证书查询复杂度及匹配下界

- **Status**：`derived-checked`。独立核计数、平台模、容差修正、三维同胚与真残差、实数松弛几何、有限预算任意点记录的维数和固定图重放；规范全文经构造者、反驳者和 BOSS 复核。
- **Exact Statement / Evidence**：[完整陈述与证明](research/topics/dd2/oracle_complexity.md#dd-memory-complexity)。C516 同一数据类、固定 σ>0 与初距 t₀，首次观测 ||x−y||≤σ 的最坏调用量为 Θ(1+Iσ(t₀)+log⁺(b(t₀)/σ))，Iσ=∫₀ᵗ⁰ r/max{σ²,b(r)²}dr。上界由无需 b 的确定记忆规则取得。三维全域连续单值 F、唯一完整预解式上的单个固定模型逐路径限制所有带历史、可随机、任意实数标量松弛。允许任意查询点的确定规则也有同阶下界，维数随预算增长，完整闭图允许多值及部分空原纤维。
- **Scope**：只计固定 λ 的外层近端调用，以返回已查询输出的残差证书为任务。最坏下界可随 σ 选图；随机直线下界图独立抽样与历史。任意位置随机查询的最坏期望下界、固定维任意位置的完整分类、任意点确定下界在全域连续单值 F 子类的强化均未提升。上下界不是内层计时结论。[三维下界](research/topics/dd2/oracle_complexity.md#dd-oracle-line-lower) · [任意位置确定下界](research/topics/dd2/oracle_complexity.md#dd-oracle-arbitrary-lower)。


<a id="c518"></a>
## C518-v1 · 多面体并集上的逐尺度 DD1 与无限长度点收敛

- **Status**：`derived-checked`。构造席提出完整证明，BOSS 与反驳席分别核有限标签归纳、低高 L 两支、真残差及有限前缀留域；完整交叉平面反例逐输出核验。
- **Exact Statement / Objects / Domain / Quantifiers**：[完整命题与证明](research/topics/dd2/polyhedral_point_convergence.md#dd1-polyhedral-vanishing-margin)。有限维、固定 λ,ℓ,R>0、L=ℓ/λ，非空 S⊆zer F 是有限个闭凸多面体的并。开窗输入上的允许原近端关系逐点非空、零输入驻定；所有允许输出都满足原线性真误差界与存在一个输入最近锚的下界 Φ。正尺度 D(t)/t²≤T(L)−ct^α，c>0、0≤α<2，其中 T 为原 DD1 两支临界函数。所有无限合法轨道点收敛至 S，误差 O(d(x_k,S)^(1−α/2))；显式 H(t₀)<dist(x₀,Uᶜ) 给逐步续接、留域与极限属于 U。
- **Evidence / Counterevidence / Scope**：有限超平面轴向位移引理不要求投影唯一或轨道预先有界。λ=1、L=1/2、两个交叉平面的完整闭图在 1≤α<2 给所有轨道点收敛，而有轨道原长度及每个最近点选择的长度均无限；α=2 有同几何、同真残差、全覆盖且有界不收敛选择。仅把严格门改成 ≤T 也可一维二周期。凸类相应门有 C513 先例，本卡不声称全部任意闭目标 DD1 的联合前件被包含，也不认证公开首创。一般函数存在型证书与低支多步候选留 RUN，不是本卡前提或结论。

<a id="c519"></a>
## C519-v1 · 零缺陷 DD2 的有限矩阵判定与无限长轨道

- **Status**：`derived-checked`。BOSS 与反驳席独立重构完整唯一根、真残差、同管留域、DD2 中支、核值域分解、变系数交换乘积、纯虚平面及实矩阵秩等式。
- **Exact Statement / Objects / Domain / Quantifiers**：[原模型与证明](research/topics/dd2/matrix_point_convergence.md#dd2-matrix-rank-point-convergence)。λ=1、d≥1、m≥2、M>0，实矩阵 A+Aᵀ⪰0，c≥M²‖A‖²。令 a=‖v‖，F(u,v)=(a^(2m−2)Au,a^(m−1)Rv+c a^(2m−2)v)，R 为平面九十度旋转，S=ℝᵈ×{0}。全域完整预解唯一，‖u‖<M、‖v‖≤1 的输入窗全输出不变，Φ=0、ψ(ρ)=ρ^(1/m)，原 DD2 三段门成立。全部窗内初值点收敛 ⇔ spec(A)∩iℝ⊆{0} ⇔ rank stack(D_A,D_AA,…,D_AA^(d−1))=rank A，D_A=A+Aᵀ。正法距初值的极限在成立时为 (P_kerA u₀,0)；零法距初值驻定。每个正法距轨道的实际长度均无限。
- **Evidence / Counterevidence / Scope**：m=3 为多项式；d=2,M=c=1 的 A=I 与 A=R 有同 Φ,ψ,Q、同法向递推及同点真残差公式，前者全部点收敛，后者存在有界旋转失败。ψ 的最高统一幂指数确为 1/m≤1/2。矩阵谱与秩等价有线性系统先例，已逐项对应 [LIT-DD-MATRIX-POINT](research/LITERATURE.md#lit-dd-matrix-point)；本卡另证原 PPA 的变系数桥和长度，不宣称经典判据首创。只分类此常系数族，不授位置相关或不交换矩阵，不是全部 DD2 的逻辑弱化。

<a id="c520"></a>
## C520-v1 · 任意闭目标上的局部距离增量与 DD 完整前提的严格弱化

- **Status**：`derived-checked`。构造席、迁移席及 BOSS 分别重建刷新比较点的有限前缀估计，反驳席另核原合同包含、正确补偿目标与局部预算；空白阅读仅依规范正文检查。内部状态不代表公开先行权。
- **Value / Author Scope**：作者后续明确不接受它为所求的 DD 主线进展。形式包含和数学有效性保留；新增附近全解点距离支付没有深化原残差—缺陷跷跷板，退出入口主推荐，不视为作者目标已完成。
- **Exact Statement / Objects / Domain / Quantifiers**：[完整定理、旧前提映射与严格例](research/topics/dd2/local_distance_excess.md#dd-local-excess-convergence)。有限维、任意非空闭 S⊆zer F、固定 λ，逐点允许原近端关系。已认证 a≤Q(t)<t，Q 连续非减零值零；给定有限非减 W，W(0)=W(0+)=0。每条允许边、每个 z∈S 且 ‖x−z‖≤2t，要求 ‖y−z‖−‖x−z‖≤W(t)−W(a)。每条无限合法轨道点收敛，误差≤4t+3W(t)。覆盖与逐边补集距离损耗、原初值预算保证所有选择续接留域。γt 的任意 γ>1 同理，γ=1 有连续单值完整反例。
- **Evidence / Inclusion / Scope**：完整旧 DD1 取 W=bt/(1−κ)，旧 DD2 比较级数取 W=Θ、耦合积分取 W=4P 或4G，由 s≤W(t)−W(a) 自动推出新条件，保留旧实际零驻定和同初值范围。三维圆周完整闭图满足原线性真残差、DD2 中支和 W=4t；所有选择点收敛，持续旋转选择的实际及任何有界步数分块长度均无限，最优 ℓ 和缺陷不能恢复 DD1 严格统一门。C518 的部分收敛轨道不满足新门，所以新条件不与点收敛等价，也不声称涵盖所有已有结构扩展。一般拟 Fejér/局部 Fejér 思想已有先例，所列固定欧氏全目标准 Fejér 不能直接认证本旋转例；不排除变度量、改目标或其它理论。一般隐式 S 的廉价认证及自然困难优化问题成本优势仍未取得。

<a id="c521"></a>
## C521-v1 · 固定正则指数的两步次单调指数与分段补偿

- **Status**：`derived-checked`。构造、主代理重建、空白阅读分别核线性两支、旧合同、全 L 的周期及完整算子例。空白阅读以闭图投影反例校正尾界常数，详见直接证明。
- **Exact Statement / Evidence**：[分段定理、证明与反例](research/topics/dd2/two_edge_index.md#dd1-two-edge-index)。固定有限维、任意非空闭 S⊆zer F、λ,ℓ,η>0。每条允许原边保线性真残差，L=ℓ/λ。对每个受检 x→y→z，用一个 p∈P_S(x) 检验 Aη=〈x−y,y−p〉+η〈x−z,z−p〉≥Φη(t)，t=d(x,S)，Φη(0)=0，且 σ_η(t)+ct^α≤T(L)，c>0、0≤α<2。T 为原 DD1 两段。所有无限合法留域的原轨道点收敛，推得步数差二的弦尾长 O(t^(1−α/2))。给定固定 r<1 有原形式的两段充分曲线，控制二步能量而非实际单步比例。
- **Scope**：每个旧 DD1 统一严格实例在同一合法路径范围内可选足够小的固定 η。连续单值完整图在最优 ℓ=1/2 时允许实际无限长并点收敛，另有 α=2 的全覆盖不变窗逃逸。r=1 只取等时每个 L 有完整闭图二周期，周期见证不需全覆盖。一般局部自动续接、非线性 ψ、固定 r<1 反演的最优性及外部先行性开放。

<a id="c522"></a>
## C522-v1 · 闭凸解集上的全局一步 DD1 与分支结论

- **Status**：`derived-checked`。构造席与反驳席独立复核低 L 的相对内球吸收、有限前缀及 R 线性尾界；主代理复核原纤维、高 L 分支及无限长度见证。
- **Exact Statement / Evidence**：[定理与证明](research/topics/dd2/one_step_point_convergence.md#dd1-one-step-convex)。有限维，S 非空闭凸且 S⊆zer F，λ,ℓ>0 固定，完整 J 全域非空。所有原边保原线性真残差界及原单最近点内积下界 −D(d(x))，D(0)=0。每个有限正环带上 T(L)−D(t)/t² 的下确界为正。L≥1/2 另需平方根余量积分，给点收敛与最近点有限长，原长可以无限。0<L<1/2 无需此积分，给实际有限长与 R 线性点收敛。
- **Scope**：在闭凸目标类内严格纳入原统一严格式。高 L 的凸投影估计已有 C513，低 L 用原根支保留的一步方向余量。给任意闭目标的原标量限制见 C523。

<a id="c523"></a>
## C523-v1 · 原 DD1 单步标量的长程不可判别性

- **Status**：`derived-checked`。反驳席与主代理重构任意标量预算的向前与向后最近性检验；两席各得到同闭解集的匹配反例，逐输入的加强版已核完整真残差与两步全选择。
- **Exact Statement / Evidence**：[匹配例与任意预算实现](research/topics/dd2/one_step_point_convergence.md#dd1-one-step-indistinguishability)。同一个闭 S 上的两个完整闭图 J 逐输入共享原 DD1 标量 t,a,s,r_F 与最近锚内积无序值，皆满足最优 L=1/2 和原分段余量积分。一图全选点收敛且允许无限实际长度，并满足现行论文两步门，另一图存在逃逸选择。任意固定 L>0、有限非负 D、D(0)=0，以及满足原两分支降距上界且 t_i↓0、Σt_i=∞ 的正距离列，均有平面完整闭图在同一 L,D 及可选下降目标 Q 下逃逸实现。
- **Scope**：排除只依赖这些单步标量而覆盖两步全部实例的普遍充分门，也排除仅凭原 L,D,Q 同时普遍点收敛和接纳实际无限长的临界 DD1。显示的匹配反例可取紧 S 且轨道有界；任意标量预算的实现使用无界目标。完整单步向量信息不在此障碍范围。

<a id="c524"></a>
## C524-v1 · 固定度量下的临界 DD1 点收敛

- **Status**：`derived-checked`。独立核查精确图约化、双范数残差、两支一步估计、两步能量以及退化恢复反例。
- **Exact Statement / Evidence**：[度量引理及完整证明](research/topics/dd2/top_tier_track2.md#track-2-1)。固定正定度量下，真残差用其对偶范数，原 DD1 分段临界值不变。闭凸解集的一步定理保留两支各自的余量假设、点收敛与尾界。一般闭解集的距离型两步定理在原余量积分下给点收敛及相隔两步的位移可和。
- **Scope**：半正定闭值域上，原边的投影穷尽像空间的近端图，每步可有多个原像；完整约化残差对同一投影的原纤维全部取下确界。约化结论给半范数收敛，全变量结论依赖核方向的恢复。正文给不可直接提升的反例及可核验的恢复充分条件。

<a id="c525"></a>
## C525-v1 · 临界非单调 Chambolle–Pock 的原变量点收敛

- **Status**：`derived-checked`。独立核查全局近端极小点、向量曲率条件、完整约化残差、原变量恢复、调和长度与固定松弛文献边界。
- **Exact Statement / Evidence**：[完整证据](research/topics/dd2/top_tier_track2_split.md#track-2-2)。在算子耦合 K=I、单位步长与松弛的 Chambolle–Pock 中，原始凹二次项与满足指定曲率窗及幂余量的强凸对偶项给出完整原变量点收敛。全图原残差界显式，约化线性正则指数最优为 1/2，一致缺陷比上确界为临界值 2。显式标量实例的原变量和约化轨道均具有无限总长度。
- **Scope**：固定临界半正定度量与单位松弛，原子问题是实际全局近端极小化。文献分离仅指同一参数下的原定理门槛。模型解决的是强凸复合原问题及原始–对偶零点系统。

<a id="c526"></a>
## C526-v1 · 非凸非凹鞍点的精确全图步长与角度增益

- **Status**：`derived-checked`。独立核查球映射覆盖、角度半空间、真残差最优常数、径向结构锐界及固定缺陷分离。
- **Exact Statement / Evidence**：[完整证据](research/topics/dd2/top_tier_track3_angles.md#track-3-1)。对公共二次底项、梯度受径向线性界约束的两个非负变分项与可逆双线性耦合，原始–对偶算子的零集为单点，全部近端参数皆全域可解。从分量常数反演真残差和角度选参，并推出精确的模型类全图距离比。光滑径向实例证明常数和步长边界不可统一改善。
- **Scope**：固定目标距离比，原始隐式近端步，允许逐步变参数和任取完整根。与固定缺陷判据的比较在同一图、同一线性残差常数下成立，不涉及其他求解方法的时间优势。

<a id="c527"></a>
## C527-v1 · 退化饱和回归的精确 Hölder 正则与 DD2 长度

- **Status**：`derived-checked`。独立核查完整极小化近端、矩阵秩和真残差、能量支与第三支、比较级数的发散及耦合势的尾长。
- **Exact Statement / Evidence**：[完整证据](research/topics/dd2/top_tier_track3_holder.md#track-3-2)。带冗余的一致线性观测采用 p 次幂饱和损失，5/2≤p<3，线性误差界在每个解处失效，最佳 Hölder 指数为 1/(p−1)。显式固定步长下完整近端轨道有限长并收敛到初值的仿射投影。固定零缺陷与该 Hölder 模时比较级数发散，而 DD2 耦合势给有限尾长。
- **Scope**：假设一致数据，原变量欧氏度量，固定步长下的全域唯一近端。零缺陷下的比较分离不排除保留正锚或 KL 的独立收敛证明。

<a id="c528"></a>
## C528-v1 · 连续单值预解式下的临界余量反例

- **Status**：`candidate`。两条构造及全图自检已完成，等待作者验收。
- **Exact Statement / Evidence**：[两种余量、显式预解式及证明](research/topics/dd2/single_valued_critical_resolvent.md#dd1-single-valued-critical)。每个固定近端参数 λ>0 和 0<L<1/2 均有两例。实 Hilbert 空间上的预解式范数连续、处处存在且唯一，零集紧凸，全图满足 DD1 真残差与锚定缺陷。最紧区间余量为线性阶时原轨道范数收敛、无限长且不 R 线性。余量为二次阶时有界轨道降距到零，却无弱极限。
- **Dependencies**：[原紧凸盒轨道](research/topics/dd2/hilbert_critical_margin.md#dd1-hcm-witness) 给出严格端点与负法向内积。正文用连续权重构造全域映射，并对每个输出的全部原像取下确界。
- **Scope**：给出连续单值预解式类的两个端点。原算子闭图，允许空值及多值。个别算子的必要性、预解式同胚及连续单值原算子的情形均未纳入。

<a id="c529"></a>
## C529-v1 · 统一本质 1：距离剖面与曲率补偿

- **Status**：`derived-checked`。两路独立推导核对割线恒等式、曲率范围、局部支撑、最坏率和取等几何。
- **Exact Statement / Evidence**：[剖面与锚定读数](research/topics/common_structure/ppa_distance_profile.md#ppa-distance-profile)、[锐利两段补偿](research/topics/common_structure/ppa_distance_profile.md#ppa-profile-sharp-threshold)。固定非空闭目标、实 Hilbert 空间、同一近端边和正输入距离。若归一化剖面给截距上界、最近锚缺陷上界以及移位凹性，则有带曲率的两段距离率。一般闭集使用全轴移位凹性，闭凸目标只需步长段上的移位凹性。闭凸剖面给出严格临界门的取等，扩距区的完整最坏距比另含 Lipschitz 约束。
- **Scope**：锐性是共享数据的几何层结论。真误差界须核完整输出纤维，单边结果不自动给出近端覆盖、统一留域、点收敛或完整算子类的轨道锐性。与 C381 的锚恒等式相容，C496 的固定目标芽分类另有其量词。

<a id="c530"></a>
## C530-v1 · 原近端族共同坐标的双步长仿射刚性

- **Status**：`derived-checked`。构造席独立重构 A1，反驳席复读规范正文 SHA-256 a580a86ed1a9cf340b7fb8f2d6295c971fd9660497854870ba49a85cac6aa1ad 全部 222 行，未留致命数学异议；公开优先性另为 open。
- **Exact Statement**：有限维全域连续单值 F，F(0)=0，DF(0)=cI、c>0，且有 m>0 使 ⟨x,F(x)⟩≥m‖x‖²。任意两个固定不同正步长的全部原预解输出能由同一个全局光滑微分同胚共轭到同一个欧氏极大单调目标的相同步长预解，当且仅当原 F 在某个常正定内积下单调。每个这样的坐标都仿射；可行时线性坐标兼容全部正步长。
- **Definitions / Dependencies**：[D01](research/foundations.md#d01) 完整关系及[共同坐标合同和自足预解满射证明](research/topics/metric_geometry/README.md)。
- **Evidence / Objections**：[完整证明](research/topics/metric_geometry/README.md#metric-two-step-rigidity)、[独立重构](research/runs/RUN-20261226-metric-geometry-direction/reports/cross_constructor.md)、[规范最终版签收](research/runs/RUN-20261226-metric-geometry-direction/reports/cross_adversary.md)。核满射、任意原像、光滑平坦余项及共同目标的消去；非标量线性化不在此版本内。
- **Scope**：全初值、全纤维、同一物理步长、同一坐标和同一目标；不预先指定目标为向量场的微分推前。不判定一般度量单调化，不排除步长依赖目标或共同降距。

<a id="c531"></a>
## C531-v1 · 几何单调化与双步长共同表示的精确分离

- **Status**：`derived-checked`。原证明、构造席独立重构及反驳席的同一规范指纹签收均完成；符号和数值压力测试通过。
- **Exact Statement**：平面上 F_a(x)=x+a‖x‖²(1+‖x‖²)⁻¹Rx，R 为直角旋转，a 任意实数。每个参数均有完备、平坦、一致椭圆的光滑度量使原场 1-强单调；每个单独正步长的完整预解可光滑共轭到强单调预解，正逆坐标均有统一上界 1+4|a|。任意含两个不同正步长的集合可共用一个坐标和一个极大单调目标，当且仅当 |a|≤4。所有参数的原 PPA 每步唯一，范数满足乘积界 ∏(1+t_j)⁻¹；在 ∑log(1+t_j)=∞ 时收敛到零，固定正步长全域线性收敛。
- **Definitions / Dependencies**：[C530-v1](#c530)、D01；几何与离散合同分别固定于[规范正文](research/topics/metric_geometry/README.md#metric-sharp-separation)。
- **Evidence / Objections**：正文完整构造、阈值含等号的证明、[独立重构](research/runs/RUN-20261226-metric-geometry-direction/reports/cross_constructor.md)、[最终签收](research/runs/RUN-20261226-metric-geometry-direction/reports/cross_adversary.md)及[实跑输出](research/runs/RUN-20261226-metric-geometry-direction/artifacts/adversary_checks.output.txt)。
- **Scope**：这是同一非线性参数族上不同合同的精确分离。单步和平坦存在本身已被一般全局线性化先例覆盖，见[文献边界](research/LITERATURE.md#lit-metric-original-resolvents)。共同目标受阻时原 PPA 仍收敛，未声称算法失败或复杂度下界。

<a id="c532"></a>
## C532-v1 · 固定坐标与固定目标的二阶预解近似障碍

- **Status**：`derived-checked`。构造席独立重构 A5 并核显式上界，反驳席签收最终规范全文，六十五位十进制的系数检验通过。
- **Exact Statement**：对 C531 的同一平面族，存在一个固定全局 C² 微分同胚 h、一个固定欧氏极大单调关系 G 及同一正序列 t_j↓0，使每个固定输入 p 都有 h(J_{t_jF_a}p)−J_{t_jG}(h(p))=o(t_j²)，当且仅当 |a|≤4。对全部 a，显式同一坐标 h₀ 与 G=I 均有误差上界 C_a t²(1+t)⁻²‖p‖，C_a=(3|a|+a²)(1+a²)/2。阈值外大 O 二阶可达，逐输入同时小 o 二阶不可达。
- **Definitions / Dependencies**：D01、[C531-v1](#c531) 的场及常内积阈值；[完整陈述与证明](research/topics/metric_geometry/README.md#metric-second-order-obstruction)。
- **Evidence / Objections**：[独立重构及显式上界复核](research/runs/RUN-20261226-metric-geometry-direction/reports/cross_constructor.md)、[最终规范签收](research/runs/RUN-20261226-metric-geometry-direction/reports/cross_adversary.md)、[验证脚本和精度](research/runs/RUN-20261226-metric-geometry-direction/artifacts/adversary_checks.py)。核未知多值目标被迫单值、每个点同一趋零序列及 Fourier 方程的原点唯一性，不用全局一致的小 o 假设。
- **Scope**：比较变换后坐标中的输出；h 和 G 都固定，未声称上界常数最优。没有排除步长依赖坐标或目标、非平坦几何近似、一般分裂算法及其他 oracle 资源合同。

<a id="c533"></a>
## C533-v1 · 完备强单调度量与指定常负曲率的充要条件

- **Status**：`derived-checked`。反驳席独立重构端点二次正规化、全域拼接、角向余量、径向方程和完备性，并复读规范正文与低维例；外部优先性仍为 open。
- **Exact Statement**：连通开集 U⊂Rⁿ，n≥2，F 光滑，c>0、κ>0 固定。存在完备度量满足 g(∇ᵍ_vF,v)≥c g(v,v)，当且仅当 −F 有全局渐近稳定零点 p（含全域正向存在），且 Re σ(DF(p))≥c、实部恰为 c 的特征值半单。同一条件下可要求 (U,g) 等距于整张常曲率 −κ² 的实双曲空间。若已知有双曲零点，则完备普通单调度量存在亦等价于 −F 对该点全局渐近稳定。
- **Definitions / Dependencies**：[同一切向场及 Levi-Civita 应变](research/topics/intrinsic_monotonization/README.md#intrinsic-monotonization-definition)。不改变 F，也不假定 F 正向完备；不要求原欧氏度量全域一致可比。
- **Evidence / Objections**：[完整解析证明与旋转、三维、Hopf、Van der Pol 检验](research/topics/intrinsic_monotonization/complete_curved_metrics.md#complete-negative-curvature)、[反驳席独立重构和规范末读](research/runs/RUN-20261226-intrinsic-monotonization/reports/adversary.md)、[精确符号验证](research/code/intrinsic_monotonization/verify_geometry.output.txt)。验证不替代全域解析证明。
- **Scope**：可指定强单调率及常负曲率，包括非标量线性化。Hadamard PPA 处处唯一并有 (1+λc)⁻¹ 两点收缩；构造可使用未知平衡点和全域流，未给有限查询实现、成本优势或一般非双曲分类。一般收缩度量存在性和给定单调场的 PPA 收敛已有先例。

<a id="c534"></a>
## C534-v1 · 平面有限阶周期轨道的内禀单调化判据

- **Status**：`derived-checked`。算法席独立重构整圈矩阵、时间换截面、充分性拼接和完备化，并复读规范稿。回归时间与渐近相位的消失阶已有先例；度量等价组合的优先性未定。
- **Exact Statement**：平面光滑场的非静止周期轨道，+F 首次回归芽 P(z)=z+czᵐ+O(zᵐ⁺¹)、c≠0、m≥1，首次回归时间 τ(0)=T，P′(0)>0。某双侧开环带存在光滑正定单调度量，当且仅当 m 奇、c>0、τ−T=O(zᵐ)。可同时取完备度量并在某点负曲率。P≡id 时恰需 τ≡T。无限阶平坦非恒等芽不在有限阶结论内。
- **Definitions / Dependencies**：[同一场与时间方向](research/topics/intrinsic_monotonization/README.md#intrinsic-monotonization-definition)，正半定为所有切方向，不是仅横向收缩。
- **Evidence / Objections**：[完整证明、同线性回归的相反例及无限阶反例](research/topics/intrinsic_monotonization/periodic_orbits.md#periodic-monotonization)、[独立复核](research/runs/RUN-20261226-intrinsic-monotonization/reports/translator.md)。填入整个内盘的孤立周期轨道有另证的任意度量障碍。
- **Scope**：局部环带可缩小；完备化不保持全域欧氏一致可比。非空周期轨道不提供零点，未由此推出求零点算法收敛或全局 Hadamard 结构。一般光滑无限阶芽和高维全局分类开放。

<a id="c535"></a>
## C535-v1 · 真正黎曼 PPA 的固定步长谱判据与临界旋转

- **Status**：`derived-checked`。构造席独立重构 T1–T3、同伦度覆盖、全部纤维、曲率和精确临界常数，末读规范稿；两组数值/符号验算已运行。
- **Exact Statement**：n≥2，F(y)=Ay、λ>0，M=I+λA。某光滑度量下原点附近每个非零输出满足 d_g(0,y)<d_g(0,expᵍ_y(λAy))，当且仅当 A 可逆、M 的谱模至少为 1、单位圆谱半单。充分性可取全域完备、一致欧氏可比、处处负曲率度量；每个输入的近端纤维非空紧，任意选支趋零且真残差 O(k⁻¹ᐟ²)。对 F=ay+bJy、b≠0 的常负曲率平面，m²=(1+λa)²+(λb)²≥1 时近端全域唯一；m=1 时非零轨道半径渐近为 √[3/(2κ²(λb)²k)]，m>1 时至少以因子 1/m 收缩。
- **Definitions / Dependencies**：[指数近端方程、完整输出与真残差](research/topics/intrinsic_monotonization/riemannian_ppa.md#intrinsic-proximal-definition)，保持原 F 和原物理步长；不把 F 换为 g⁻¹F。
- **Evidence / Objections**：[完整证明与谱边界](research/topics/intrinsic_monotonization/riemannian_ppa.md#fixed-step-spectrum)、[独立重算](research/runs/RUN-20261226-intrinsic-monotonization/reports/constructor.md)、[4096 步与直接双曲面指数复算](research/code/intrinsic_monotonization/verify_critical_rotation.output.txt)。同一 F=−I+J、λ=1，普通欧氏步四周期，双曲步收敛。
- **Scope**：必要性针对逐步全部输出严格降距，不是任意算法收敛的必要条件。该旋转场在任意度量下均不可单调化，仍有收敛黎曼 PPA；平坦非线性度量也可稳定它。没有所有平坦方法失败、一般矩阵输出唯一、多值推广或查询复杂度结论。

<a id="c536"></a>
## C536-v1 · 非双曲旋转场的有限阶单调化障碍

- **Status**：`derived-checked`。算法席独立重构旋转平均、首阶必要性、临界等号的高阶修正及无指数衰减的全域拼接，并核对规范文件和 C533 构造的使用范围。外部优先性未定。
- **Exact Statement**：平面场 F=A(s)x+B(s)Jx，s=|x|²，J 为直角旋转，A(s)=sᵐa(s)，m≥1 整数，a、B 光滑于 [0,∞)，a>0。原点某邻域存在任意光滑正定普通单调度量，当且仅当 B(s)=B(0)+sᵐb(s)、b 光滑，且 m²b(0)²≤(2m+1)a(0)²。也等价于对每个 κ>0，存在全域完备常曲率 −κ² 的单调度量。
- **Definitions / Dependencies**：[内禀定义](research/topics/intrinsic_monotonization/README.md#intrinsic-monotonization-definition)；[C533 正文的局部 Poincaré 因子及径向构造](research/topics/intrinsic_monotonization/complete_curved_metrics.md#complete-negative-curvature)，这里重新核 c=0 的使用条件，不调用其 c>0 的全定理到非双曲点。
- **Evidence / Objections**：[完整证明及 |b|≤√3 的原场](research/topics/intrinsic_monotonization/degenerate_rotation.md#degenerate-rotation)、[算法席独立复核](research/runs/RUN-20261226-intrinsic-monotonization/reports/translator.md)、[径向角向矩阵符号验证](research/code/intrinsic_monotonization/verify_geometry.output.txt)。
- **Scope**：原点局部必要性不要求完备或曲率；充分性给全域指定常负曲率，亦给[完备平坦度量](research/topics/intrinsic_monotonization/degenerate_rotation.md#complete-flat-rotation)，角扭转和径向拼接已独立复核。全局渐近稳定和虚轴谱半单均不足以消除此障碍。未覆盖一般角向依赖扰动、无限阶径向退化、多值图或全域一致欧氏可比性。

<a id="c537"></a>
## C537-v1 · 标量法向纤维的完备平坦/曲几何充要边界

- **Status**：`derived-checked`。算法席独立重构横向积分坐标、全域覆盖、双曲构造、零超平面凸性与横向谱刚性；外部优先性 open。
- **Exact Statement / Evidence**：[完整证明](research/topics/intrinsic_monotonization/flat_curved_boundary.md#vertical-flat-boundary)。Rᵈ×R 上光滑 F=H(s,t)∂t，H 仅在 t=0 取零、a(s)=H_t(s,0)>0，F 双向流完备。全部这样的场容许完备常截面曲率 −1 的单调度量；容许完备平坦单调度量 iff a 恒定。显式二维全局 Lipschitz 族还容许 I≤g≤2I 的非平坦单调度量。
- **Scope**：固定原场、整个同域及时间。排除任意完备平坦度量，不排除不完备平坦度量。2003 年已有变化法向谱的曲单调化例，裸存在例不是原创；全类判别组合优先性未定。

<a id="c538"></a>
## C538-v1 · 唯一零点旋转场的整周期平坦障碍

- **Status**：`derived-checked`。算法席独立重构三维应变、双曲完备性、整周期固定平面与法向乘子；符号复算通过。
- **Exact Statement / Evidence**：[完整证明](research/topics/intrinsic_monotonization/flat_curved_boundary.md#single-zero-rotation-separation)。R³ 上 F(y,z)=(Jy,z[1+ε|y|²/((1+|y|²)(1+z²))])，0<ε≤1/2，J 直角旋转。F 光滑全域 Lipschitz、唯一零点、DF(0)=J⊕1。存在完备常曲率 −1 的单调度量；任何完备平坦度量均不能单调化。
- **Scope**：障碍由负流时间 2π 映射的固定平面及变化法向乘子给出，适用于原场孤立零点。不排除不完备平坦几何，不推出所有平坦算法失败。固定平面的凸性和投影保留本身已有先例；组合优先性 open。

<a id="c539"></a>
## C539-v1 · 零线谱变化的连续与固定步长锐曲率预算

- **Status**：`derived-checked`。反驳席独立重构测地性、完整弧长、Fermi 展开、Riccati 符号、固定步长端点二阶项及两种系数锐性。
- **Exact Statement / Evidence**：[完整定理与证明](research/topics/intrinsic_monotonization/curvature_budget.md#zero-line-curvature)。完备曲面、闭嵌入零线、光滑原场正法向商谱 a>0，邻域单调化必要地给 ∫[K+¼((log a)′)²]φ²≤∫|φ′|²。若仅要求某一个固定 λ>0 的局部实际指数近端逆在每个零点附近两点非扩张，则必要势换为 ((log a)′/(2+λa))²。导数按 g 弧长，φ 为任意实光滑紧支撑函数。两个系数均锐。
- **Scope**：a 非恒定强迫任意相应完备度量在零线某处负曲率；无长度归一化时不存在固定数值曲率下界。一般积分必要条件未证充分；不从局部逆推远支、全域覆盖或全类算法不收敛。明确双曲竖向模型另有连续与固定步长全域 iff。

<a id="c540"></a>
## C540-v1 · 非对称椭圆零点的流首项与局部任意度量锐界

- **Status**：`derived-checked`。构造席独立重构任意度量的拉回积分上界、平均坐标、偶阶消项、临界核修正及无限阶反例。
- **Exact Statement / Evidence**：[完整证明](research/topics/intrinsic_monotonization/focus_flow_invariant.md#focus-first-jet)。平面光滑 F，DF(p) 谱 ±iω。设固定时间 T=2π/ω 的 +F 流与恒等映射之差有首个非零齐次项 H_d。它必为 H_d/T=|x|_Q^{2m}(ax+bJx)，d=2m+1。固定中心内积 Q 后，任意局部度量的最优渐近最小应变系数为 Λ=(m+1)a−m√(a²+b²)；局部任意度量单调化 iff Λ≥0。每个指定常曲率 −κ²（κ≥0）都达到，临界等号亦可去心严格单调。
- **Scope**：不假定旋转对称；仅有限阶流首项，不要求局部度量完备。Q 缩放使系数同阶缩放，符号内在。齐次项扇形常数和 Bochner 平均均有先例，完整组合优先性 open。另有全部 Taylor 数据相同、双向完备且负流 GAS，却仅一场可单调化的光滑对照，排除全 Taylor 数据分类的一般充分性。


<a id="c541"></a>
## C541-v1 · Weak Minty 显式跨度查询的两段 minimax 相图

- **Status**：`derived-checked`。构造/反驳席独立得到全域链，交叉复核唯一零点、全局 Lipschitz、光滑上确界和移位谱；两席重构 U2 修正势的非负性与下降，四条符号恒等式余项为零。
- **Exact Statement / Evidence**：[完整定义、算法与证明](research/topics/weak_minty_complexity/explicit_phase.md#wm-span-phase)。L,R>0，τ=−ρL≥0，全域 L-Lipschitz F，有 WMVI 零锚 x*、初值距≤R。N≥1 次精确点查询，自适应确定性线性跨度算法，查询后可返回整个已有跨度中任意未查询点，维数允许随 N 增长。minimax 真平方残差 M_N 在 τ<1 时介于 L²R²/[4(N+1)] 与 L²R² min{1,27/[4(1−τ)²N]}；τ≥1 时精确等于 L²R²。有限预算 τ≥cos(π/(N+1)) 同样平台。固定 τ<1 的阶为 Θτ(1/N)，故不存在全类 O(N⁻ᵖ)、p>1。
- **Dependencies / Scope**：单调用 OGDA+ 的含负项势在合法查询约束下可配方为非负；原递推最后查询不由均值界自动获得同速率。最好/末次已查点下界用 d=N，额外跨度输出用 d=N+1。困难例甚至满足 <F(x),x−x*>≥||F(x)||²/L、唯一零点，光滑类用上确界极限。下界对随机跨度系数逐路径成立，不是任意点随机模型结果。临界参数与 N 的联合阶由 C543 进一步闭合，锐常数及最弱加速几何仍未解。方法与基本上界有 Böhm/ICLR 2025 先例；外部首次性未确认。

<a id="c542"></a>
## C542-v1 · Weak Minty 精确预解的步长预算复杂度与实现代价

- **Status**：`derived-checked`。两席独立重构完整覆盖、全支系数、球面角映射、三角预解、预算自适应重放和大步代价；八组实际隐式计算通过。
- **Exact Statement / Evidence**：[完整证明](research/topics/weak_minty_complexity/resolvent_budget.md#wm-resolvent-budget)。同 L,R,τ 类，τ<1，至多 N 次确定性混合精确点查询/完整 J_{λF} 查询，步长平方和≤B≥0。最坏最佳真平方残差阶为 Θτ(R²/(B+N/L²))。下界 R²/[(√B+π√N/(2L))²+hπ²/(4L²)]，h=0 只查询输出、h=1 还含任意额外输出，对任意点确定性算法有效，维数≥2(N+h)；跨度算法只需维数 N+h。全局 Minty 困难族每个正步长预解均全域唯一；光滑类经上确界得到同下界。
- **Algorithmic Consequences**：固定 λ=Λ>−ρ 的最佳查询平方残差仍为 Θ(1/N)（覆盖为前提）。无界精确步长下，一次 λ=−ρ+R/ε 即保证每一输出 ||F||≤ε；τ<1 自动有覆盖。若 BL²/N→∞，归一化 minimax B·residual²/R²→1。保证大步端点误差≤αR 的点查询实现，α≥0，必要 N+1≥4[1+(λL)²]/[π²(1+α)²]，即 Ω((λL)²) 次。
- **Scope**：调用数与步长资源分别计，完整预解返回任意一支。τ<1 时全域 Lipschitz 类任意步长覆盖；τ≥1 且 λ>−ρ 时需锚点可微来保证统一覆盖，一般 Lipschitz 类可失败。不是任意点随机算法下界、固定维数定理、一般多值包含或大步实现的充分算法。标准 PPA 展开与无界步长单次估计已有机制；整组预算分类的外部优先性未确认。

<a id="c543"></a>
## C543-v1 · Weak Minty 临界参数与点查询的联合 minimax 阶

- **Status**：`derived-checked`。反驳席及主代理独立重构完整下界：有理圆弧、Blaschke 消极点、有限实凸包、矩消失、加权全域 Lipschitz、逐块 WMVI、跨度延迟、任意历史系数及额外未查输出。上界公开点值源与独立三项恒等式、投影降距、整数预算均已核。
- **Exact Statement / Evidence**：[完整定理与证明](research/topics/weak_minty_complexity/joint_regime.md#wm-joint-minimax)。L,R>0，δ=1−τ∈(0,1]，N≥1；全域 L-Lipschitz、未知 WMVI 零锚初距≤R、精确点查询、自适应确定性线性跨度及额外跨度输出，维数可增长。minimax 平方残差介于 L²R²/[2500²(1+64δN)] 与 L²R² min{1,18761/(δN)}，故统一阶 Θ(L²R²/(1+δN))。过渡预算 δ⁻¹，长预算幂次 p=1；常数非锐。
- **Dependencies / Scope**：δ≥1/64 下界调用 C541 的全域链；小 δ 用全域唯一零点非线性门控块。LongTails 固定提交 6dca893 的公开点值 Halpern 分块支给上界，非本库新算法。m≤24 的八组 Gaussian-rational 见证与9,408对精确双点检查、三个符号恒等式已由主代理复算；全称由正文证明承担。v1未导入光滑子类、固定维数、一般随机任意点模型或完整预解模型；光滑及任意点随机扩展已由v2另证，固定维数及完整预解扩展仍不在其中。最近先例和区别见 [对比表](research/topics/weak_minty_complexity/prior_comparison.md#wm-prior-comparison)，全球优先性仍未认证。

<a id="c543-v2"></a>
## C543-v2 · 光滑任意点确定性／随机黑盒的联合 minimax 阶

- **Status**：`derived-checked`。构造者完整证明，反驳席、平滑席及主代理分别重构加权单块、光滑径向门、双点余量、条件Haar揭示、投影一阶矩、精确耦合、独立种子量词与确定性延拓。规范末读修正一条相对链接并明确光滑类使用≤R、无唯一零点要求。
- **Exact Statement / Evidence**：[完整定理与升级证明](research/topics/weak_minty_complexity/blackbox_joint.md#wm-blackbox-joint)。L,R>0，δ=1−τ∈(0,1]，N≥1。对全部确定性及联合可测随机精确F点值算法，任意有限查询范数、任意最终输出，存在全域C∞、L-Lipschitz、唯一零点、初距恰R、同系数WMVI的固定实例，使所有查询点及额外输出的最小真平方残差V_N以概率≥15/16不小于L²R²/(2323²J)，J≤1+64δN。该实例独立于实际种子，故E V_N>L²R²/[2400²(1+64δN)]。维数可统一取O((N+1)³)，与δ无关。与v1公开点值上界合成光滑及Lipschitz完整黑盒模型的统一阶Θ(L²R²/(1+δN))。
- **Dependencies / Scope**：v1圆弧/有限矩估计以更紧质量24重用，改用谱副本、光滑径向收缩、归一化死区门，未对整个场卷积。模拟保留精确回答的所有信息，不以近似耦合限制不连续算法；对好事件不预先条件化。任意确定性规则还可用逐步正交延拓免去可测性。随机算法须可测以定义概率。未给固定维数、导数oracle、锐常数、τ≥1完整模型的精确平台，未将本结论迁移至C542随机预解预算。CDHS及重复谱先例另列，外部优先性不由此认证。

<a id="c544"></a>
## C544-v1 · k单纯形、流量势差与精确距离插值LP

- **Status**：`derived-checked`。构造席、分裂席及主代理独立重构Jensen方向、边界任意活动锚、流量平衡、紧集升维实现、有限LP对偶与凸序Farkas证书。
- **Exact Statement / Evidence**：[完整定理](research/topics/multidimensional_mdph/simplex_master.md#simplex-master)。有限维非空闭S，q(t)=dS(y+Vt)²，G=VᵀV，明确凸窗上q−tᵀ(G−K)t凹且K≽0。任意窗内节点和概率重心满足Σθq(t_i)−q(Σθt_i)≤Σi<jθ_iθ_j(t_i−t_j)ᵀ(G−K)(t_i−t_j)。以非负流量平衡任意零总质量线性势差后，曲率增益恰为−〈K,Σπ_ij d_ij d_ijᵀ〉，加所选最近锚的一次项。在有效切片余维至少1、有界窗、有限线性斜率约束且无绝对高度固定的模型中，最坏势差精确等于文中有限LP；可行且有限时真实紧集取到。无斜率时有限上界充要为负质量节点到正质量节点的保重心运输存在。
- **Scope / Dependencies**：G−K局部可不定，不需额外曲率上界。Jensen内点方向为下界，外推须反解顶点。r<n升维实现仅是距离／所选锚的精确插值，不是完整算子图或oracle插值；一般算法仍需原图存在、留域与锚条件。凹性、Jensen和LP对偶各有经典先例，不分别主张首次。

<a id="c545"></a>
## C545-v1 · 满维曲率刚性与方向信息边界

- **Status**：`derived-checked`。分裂席和主代理重构全部法向短线、W方向距离常值、局部支撑拼接、投影平移、边界例与有效秩论证。
- **Exact Statement / Evidence**：[完整证明](research/topics/multidimensional_mdph/curvature_obstructions.md#curvature-obstructions)。在有效物理坐标中V张成全环境、凸窗有非空内点，W为窗内所有活动最近点残差的张成空间之正交补；全部可行PSD矩阵恰为0≼K≼P_W，且窗口内沿W的投影集平移。一般有效切片rankK≤dim_H S；光滑投影窗口内等价于K≼VᵀDP_SV。对有界S全轴证书只有有效K=0。任意方向标量曲率全信息可恢复所有矩阵证书，每条实际弦最强标量支持逐项支配固定K。
- **Scope**：普通弯曲曲线的2D满维窗、曲面的3D满维窗若活动法向张满环境则K=0；真正K正定窗口须用降维切片或位于S内部的零距离退化。相对固定物理坐标轴／共同秩一信息仍有严格可实现分离，不称矩阵比所有一维信息更强。K不是高斯曲率，外部完整优先性未认证。

<a id="c546"></a>
## C546-v1 · 二维四算法模板与惯性PPA的满秩曲率收益

- **Status**：`derived-checked`。主定理席和主代理分别重构共同支撑、旧点最近锚条件、惯性势Schur门、球面全时模态和开初态、全域预解唯一、整三角K及同Gram对角／秩一分离；有理脚本由主代理运行通过。
- **Exact Statement / Evidence**：[完整模板与算例](research/topics/multidimensional_mdph/plane_algorithms.md#plane-algorithms)。V=[d,g]、h=(b,−s)，在同一当前最近锚p满足〈g,y−p〉≥−ρ||g||²时，Δ(D+B)≤bA−2s〈x−y,g〉+2sρ||g||²+||Vh||²−hᵀKh+ΔB；四行代入EG+、OGDA+、惯性PPA和Halpern松弛PPA，分别核现有基本界。惯性第二列取G=λg时，E=D(x)−βD(x⁻)+c||d||²的耗散增益为−βK11−(β,−1)K(β,−1)ᵀ。R³球面完整零集上有LipF≤.9826的全域场，J_F对每个输入唯一；β=.45、λ=1，在所给六维开初态锥中整窗K=.999Gram，当前最近锚ρ=1.06且ΔE≤−.07||G||²。同实际Gram、最锐实际锚亏损及任意c≥0，两个物理列的最有利对角信息或任一共同整窗秩一证书都无法证首步下降。
- **Scope**：此算子不满足任何有限常数的全局两点共单调；条件为当步旧点最近锚，不是原始固定零锚WMVI全类。开初态锥不是全部输入。分别在两条实际弦求最强一维曲率仍可复得该界；其他势、变度量及直接谱分析未被排除。四算法统一的是几何代数，不声称所有文献最优常数已压成同一式。

<a id="c547"></a>
## C547-v1 · 非凸三算子分裂的相关松弛与非连通内步长窗

- **Status**：`derived-checked`。二维席与主代理独立重构原prox全局强凸、非交换消元、全立方曲率、锐角点门、同边际路径留域、原变量恢复和Sturm多项式；两个验证器由主代理执行通过。
- **Exact Statement / Evidence**：[完整原始模型与证明](research/topics/multidimensional_mdph/three_operator.md#three-operator-profile)。明确f,g二次且其中g非凸，I+B≻0；非二次能量损失使原极小集为椭球。在R⁶真实三块松弛DY中，以w=Qz测距，同一整立方证书给全环局部一致降距充要门0≺sym[Λ(I+bJ)]≺2I。独立立方|λ_i−1|≤δ的锐半径(1+5b²/9)^−1/2=.3069417126…；同一均值和边际、不同相关性的两律分别使全部路径收敛和指定解附近全部非驻定路径有限步离管。原标准DY固定物理RUx度量下的内步长窗恰(0,γ1)∪(γ2,γ3)，γ1≈.01022335,γ2≈.99370403,γ3≈1.00578257，均在prox强凸范围γ<1.13633886内；γ=.5有极限距比19.5938，γ=1全环二次。
- **Scope / Comparisons**：判据限全环局部一致单步严格降距，未断言窗外全部发散；两近端可达和两影子／原变量恢复已证。块参数是真实算法自由度，等参退为标准单方向DY。与固定度量零曲率最近锚及同列对角证书严格分离；任意合成方向最优一维可复得单步结论，γ非连通窗本身亦为一维剖面推论，不据此宣称多维必需。R³k2椭球及R⁵三轴信息双例另证。近期全局充分步长门未覆盖该局部窗，但没有排除全部局部／Jacobian先例或认证全球首次。

<a id="c548"></a>
## C548-v1 · 任意非负滞后势、锐平方和与原生PDHG临界阶

- **Status**：`derived-checked`。反驳席、四维席和主代理独立重构尾和历史权、虚拟零修正递推的势非负性、常历史低频锐性、临界分部求和及PDHG原始近端完整覆盖；共同预测与含误差Halpern公式另经交叉核。有理/根式脚本及实际四列近端证书已运行。
- **Exact Statement / Evidence**：[完整定理与证明](research/topics/multidimensional_mdph/finite_memory.md#lags)。有限维非空闭S，m≥1、β_i≥0、B=Σiβ_i<1、C=Σi²β_i+B²、T=C/(1−B)²。x⁺=x+Σβ_i(x−x_−i)−G；同旧点最近锚满足2〈G,x+z−p〉≥(1+a)‖G‖²。本文显式非负历史势满足ΔE≤−(a−T)‖G‖²−tr(WK)，W=hhᵀ+Σβ_ie_ie_iᵀ，曲率在conv{0,−e_i,h}核对。常历史、K=0、a=1−2ρ/λ>T时Σ‖G‖²≤(1−B)d_S(x0)²/(a−T)，此统一平方和常数已由全域线性两点类逼近；a<T有发散例，a=T无统一O(1/N)最佳平方残差常数。B>0且固定锚可用时临界最佳/平均平方残差O(N⁻¹ᐟ²)，固定轨道为o(N⁻¹ᐟ²)并趋零；二维PPA及凸双线性PDHG跨问题下界达到同阶。所有零锚均可用且图闭时还得点收敛。
- **Native algorithm / Compression**：[原生PDHG](research/topics/multidimensional_mdph/finite_memory.md#pdhg)在两次强凸近端前对两变量一起作历史外推，P≻0白化给真实图值和欧氏真残差界，原弱凸次梯度图闭。B与T的必要性跨问题数据而非固定L。同一[有限方向模板与原文对照](research/topics/multidimensional_mdph/finite_memory.md#finite)恢复约束EG+、OGDA+全参数族、Halpern精确/含误差界；AKW v3同误差下的有限步扣减可取(N+1)/((N+4)α₀²)，不替代其总调用复杂度。
- **Scope / Objections**：允许输出存在与同窗/同锚条件是前提；一般弱凸不推出锚条件。正区间最优性这里针对平方和，最佳迭代最优性在C549单锚类另证。ν>0的指定PDHG临界例只排除O(1/N)，不从其三阶展开声称紧N⁻¹ᐟ²。B=0临界可两周期。m+1是方向数，秩受V限制。PEP/IQC自动二次型机制已有先例，MiKM等全文参数比较未完成，不认证全球首次。

<a id="c549"></a>
## C549-v1 · 有符号历史频率门与固定近端递推的最优统一常数

- **Status**：`derived-checked`。两席与主代理独立重构实谱因子、望远镜二次型、虚拟稳定递推的中心势、最近锚迁移项，以及常历史三维闭图下界的严格图条件和完整预解构造。双滞后极值/谱因子/中心化矩阵已符号核验。
- **Exact Statement / Evidence**：[完整定理](research/topics/multidimensional_mdph/signed_memory.md#signed)。固定m≥1、β_i∈R，b_l=Σ_{i≥l}β_i，B(z)=Σb_lz^l，1−B在闭单位盘无零，c=1−B(1)>0。令T=max_|z|=1 (|B(z)|²+Σβ_i|z+…+z^i|²)/|1−B(z)|²。λ>0、ρ≥0、a=1−2ρ/λ，常历史，固定零锚满足完整调用图上的〈g,y−s〉≥−ρ‖g‖²。若a>T，则Σ‖G‖²及N min‖G‖²相对‖x0−s‖²的最小统一系数均为c/(a−T)；若a≤T则最佳迭代无有限统一O(1/N)系数。最优性取遍所有预算与合格问题，不是每个固定N的精确公式。下界维数三、唯一零点、闭图、预解全域有值；若1+Σβ_i≠0，还可令完整预解单值且全局Lipschitz。
- **Geometric bridge**：E_s=c‖ξ−s‖²+Q(u)，Q≽0，ξ=(x−Σb_lx_−l)/c，ξ⁺=ξ−G/c。非单点版本需P_S(ξ)中的锚，移动锚余量非负；仅有P_S(x)的条件时须付明确转锚代价。β=(3/4,−1/4)给T=(1+2√7)/9，允许ρ/λ<(4−√7)/9。矩阵P可不定，但中心化后的完整势非负。
- **Scope / Comparisons**：这是固定历史算法的单锚闭图类最优系数，不是任意一阶算法的oracle下界；下界算子可多值、定义域不必全空间，没有统一F-Lipschitz常数要求。仅正权平方和的线性困难例还满足两点条件。不能把截锥下界直接转入原生PDHG。谱分解与存储函数骨架经典，有符号近端先例已核指定版本，全球参数优先性未定。

<a id="c550"></a>
## C550-v1 · 四坐标松弛ADMM的锐窗口与同三重边际路径分离

- **Status**：`derived-checked`。反驳席、统一席和主代理重构原始两prox、KKT残差、图约化、合同门、四维参数、冻结符号有限前缀、开角域曲率、共同秩三/固定SPD证书障碍及等参全局端点；42次原始近端回代和全部有理矩阵检查已运行。
- **Exact Statement / Evidence**：[完整模型及证明](research/topics/multidimensional_mdph/four_block_admm.md#admm-four)。u,v∈(R^m)^4，m≥2，P为块均值投影，A=a(I−2P)、F=I−A、B=I+A，0<a,η<1；f(v)=vᵀAv/2，g(u)=η(uᵀFu−1)²/4−f(u)，约束u=v，罚1。两次prox对全部输入唯一，四参数Λ只松弛约束坐标，不改增广项。一步后乘子落d=Av；w=F^1/2v坐标下，任意紧参数集的全椭球局部统一严格降距门恰0≺c(Λ−AΛA)≺2(1−a²)B，c=2η/(1+2η)。a=3/4、η=1/4时独立盒锐半径7/25；偏差3/10时每个固定一坐标为1的三维面均可收缩，完整四维盒可扩张。
- **Actual four-way behavior**：条件于四个冻结符号之积为−1或+1，再加同分布的小独立抖动，两律任意三个固定坐标的整个时间过程同分布。负积律逐路径局部收敛；正积律从同一开初态族以至少1/8概率有限步离管。非共线开角域可用整个[0,2]^4上的共同K≻0；另有参数单纯形能由同一秩四证书同时认证，而任一共同秩≤3证书和同列对角信息失败。较小盒δ=1/4上，任意固定SPD的同锚K=0支撑不能覆盖全环。
- **Scope / Comparisons**：四块为两个原变量的四组物理坐标，非四次prox的多块ADMM；环境维数至少8，非R⁴满维正曲率。共线输入可使整窗K=0，全环门由真实径向式另证。等参ℓ的局部门0<ℓ<3/2，全初值驻点收敛范围0<ℓ≤1/2；端点可落非极小驻点，超过1/2有大半径发散。相同的是三坐标边际，非任意三维线性投影；符号跨时间冻结，未给逐步重抽的同概率结论。矩阵松弛、DRS连接、谱法、奇偶边际性质各有先例；不声称排除所有局部方法或所有一维弦证书。


<a id="c551"></a>
## C551-v1 · Bregman剖面的合法微积分、静态曲率与双支极值

- **Status**：`derived-checked`。三席相应主链和主代理独立重构；交叉复核范围与修订见正文末节。此状态为内部证明核验，不含外部首创性。
- **Exact Statement / Evidence**：有限维闭真Legendre核，左射线在int dom h*，S闭且与dom h相交；右侧另要S∩U非空、候选限核内部、y+tv∈U。B/R在合法域凹；左取到与紧性给max/min单侧导，右无紧性用ε活跃。漂移精确分解；静态核界、真误差界和可行切向/加速度界给κ=mθ²/(M+NK)。对所有满足同窗误差界、端点斜率和B+κG在含[0,λ]的合法区间凹的合法BPP边，A3给非欧energy/root两支和超松弛式。A4固定整个一元射线代价g，允许变化核/维度/闭凸集：非空且max(q_E,q_R)≥L²的一步类给双支取等，非收缩区用式(12)，临界见式(10)。 完整证明见[正文](research/topics/bregman_mdph/calculus.md#bregman-calculus)，实际复算见[程序与输出](research/code/bregman_mdph/README.md)。
- **Scope / Objections**：原欧氏H按2B/||v||²精确恢复；奇异M在像/商空间。κ<1为选定下界，Q沿对偶射线未必凸。右未取到、单点κ=0、纯法向和Burg域外有反例。跨核一步锐性不外推为给定原图整轨锐性。


<a id="c552"></a>
## C552-v1 · 同量词BPP弱MVI有限步改进与强MVI锐平方率

- **Status**：`derived-checked`。三席相应主链和主代理独立重构；交叉复核范围与修订见正文末节。此状态为内部证明核验，不含外部首创性。
- **Exact Statement / Evidence**：保持Lee–Kim2105.15042v3 Assumptions2–4相应合取、原精确BPP、全局m强凸L光滑、m>γ。弱ρL<1的原k步最小d_i界分母可加C_k：ρ>0为ρL/max(1,2γ/m)，ρ=0且k≥2为(m−γ)²m/(4L³)，ρ=0且k1为0。强MVIμ≥0给E_k≤(1+μ/L)^(-2k)E0，二次核F=μI每步取等。 完整证明见[正文](research/topics/bregman_mdph/ppa.md#bregman-ppa)，实际复算见[程序与输出](research/code/bregman_mdph/README.md)。
- **Scope / Objections**：弱界仍1/k且C未证最优。k1ρ0法锥取等针对步量非真残差。ρL=1旋转不收敛，不含端点。强μ>0零集单点、剖面κ=0，改进来自保留三点式步量；不以曲率或全球首创归因。


<a id="c553"></a>
## C553-v1 · 各向异性PPA的等高散度比阈值与聚点恢复

- **Status**：`derived-checked`。三席相应主链和主代理独立重构；交叉复核范围与修订见正文末节。此状态为内部证明核验，不含外部首创性。
- **Exact Statement / Evidence**：φ满域严格凸可微超强制、∇φ(0)=0，h=φ*，A=T^-1+ρ∇h极大单调，0≤ρ<1、δ=1−ρ。原更新vk∈T(zk),zk=xk−∇h(vk),xk+1=xk−λ∇h(vk)。β=inf等高异点D_h(v,w)/D_h(w,v)。限定λ>0，对全部此类T/初值，U(vk)=D_h(vk,0)非增当且仅当0<λ≤δ(1+β)。严格门或端点下确界不取到时，相邻值差趋0；若x有聚点则vk→0且每聚点为零，无须预设S非空；T强制给有界。d≥2的h=Σvi⁴/4有β=2−√3且下确界不取到。 完整证明见[正文](research/topics/bregman_mdph/ppa.md#bregman-ppa)，实际复算见[程序与输出](research/code/bregman_mdph/README.md)。
- **Scope / Objections**：阈值锐性仅为通用对偶非增，超门可构造真实两次预解增能，非断言每个指定图发散。原始算法非标准BPP，λ>1为同更新延伸，若限原文需取交。聚点与多解点收敛区别保留；单点对偶剖面κ=0。


<a id="c554"></a>
## C554-v1 · 调和博弈零曲率障碍与乐观法充分步长

- **Status**：`derived-checked`。三席相应主链和主代理独立重构；交叉复核范围与修订见正文末节。此状态为内部证明核验，不含外部首创性。
- **Exact Statement / Evidence**：HG2610.18560v1 Theorem4.1同全部假设、初始化、步长比、Q_M选点及D_Q末次输出。WMEQ_M在匹配权重几何中所有可达对偶弦剖面仿射。原EGFTRL在ηL√κ_M<1、OFTRL在ηL√κ_M<1/2可得同选点和实例依赖指数线性形式，前因子分别κ_M和≤2κ_M。对每固定严格小于端点的上界可统一指数常数。 完整证明见[正文](research/topics/bregman_mdph/splitting_games.md#bregman-games-splitting)，实际复算见[程序与输出](research/code/bregman_mdph/README.md)。
- **Scope / Objections**：充分步长比原显示880LBωκ_M门宽，但未比较未知指数大小。无权EGFTRL端点1有匹配硬币局部反例，OFTRL1/2仅充分。收益为已有乐观镜像能量和精确输出转换，κ=0；目标限WMEQ及匹配权重，非所有NE或任意权重。


<a id="c555"></a>
## C555-v1 · Burg与径向四次原生BPP的α=3静态窗

- **Status**：`derived-checked`。三席相应主链和主代理独立重构；交叉复核范围与修订见正文末节。此状态为内部证明核验，不含外部首创性。
- **Exact Statement / Evidence**：b=1/5，λ1。Burg F=(1−1/y1,b(1−1/y1))，z=q1+1，|z|≤.2,c=q2−bq1∈[−1.2,−.9]。径向四次h=||x||⁴/4+||x||²/2，F=(q1,bq1)，z=q1，|q1|≤.2,c∈[1,1.2]。原真实BPP和对偶松弛均唯一，zplus=(1−α/2)z，α3静态散度因子≤9/16及.70691015158，整段κ≥.0120706621及.0137310111。 完整证明见[正文](research/topics/bregman_mdph/models.md#bregman-models)，实际复算见[程序与输出](research/code/bregman_mdph/README.md)。
- **Scope / Objections**：Burg S相对闭且投影显式，局部对偶窗合法。两个原图在任意解的全维邻域内无任何有限固定锚弱MVI常数，但不排除其他分析。三角对偶可直接消元，不称自然应用最优或全球首创。α4仅非解二周期，解固定。


<a id="c556"></a>
## C556-v1 · 四人非调和熵博弈的静态正曲率与原生EGFTRL

- **Status**：`derived-checked`。三席相应主链和主代理独立重构；交叉复核范围与修订见正文末节。此状态为内部证明核验，不含外部首创性。
- **Exact Statement / Evidence**：真实四人二行动有限博弈，r为两核心均值、f为两跟随者，J反对称，k(f)=1+δ(f1+f2)，原损失系数(kJr,cJr)。NE={r0}×[-1,1]²，真实两查询熵EGFTRL。G9给预先子水平集与显式步长条件下线性收敛；G10有限前缀留域加G11给统一κ版本。c2,δ1/16,η1/8、E0=logcosh(1e−4)、M0=1/8、||ψ0||∞≤1/24给κ≥.7478970347，统一ρ≤.9989557732。 完整证明见[正文](research/topics/bregman_mdph/splitting_games.md#bregman-games-splitting)，实际复算见[程序与输出](research/code/bregman_mdph/README.md)。
- **Scope / Objections**：直接切向下界与放松为标量κ的版本用不同A_low/A_uni，不能混用。较大窗只用精确漂移率，不沿轨采样反推统一κ。冻结最近锚的真实变化可正；但直接消去跟随距离亦可证明，未排除全部既有能量法。此图无正权WMEQ，非HG假设类内曲率收益。


<a id="c557"></a>
## C557-v1 · 分裂原量词、凸BDRS显式恢复与距离障碍

- **Status**：`derived-checked`。三席相应主链和主代理独立重构；交叉复核范围与修订见正文末节。此状态为内部证明核验，不含外部首创性。
- **Exact Statement / Evidence**：保持TP2020原近端/松弛/像函数，S1–S4重算包络与真驻点残差常数，区分v4及2020作者全文。原生对偶反射BDRS(S5)的凸函数、有界次梯度G、σ强凸核及合法域/预解条件下，S6以E0=E(z1)给最佳目标误差≤[E0+(4G²/σ)Σγ²−Σ(Γ+D)]/Σγ，γk1/√k恢复O(log n/√n)。欧氏四次非凸TP例和倾斜例分别给到固定点集、到唯一极小点的增距。 完整证明见[正文](research/topics/bregman_mdph/splitting_games.md#bregman-games-splitting)，实际复算见[程序与输出](research/code/bregman_mdph/README.md)。
- **Scope / Objections**：S6无静态余量下界不称严格加速，不适用于硬约束熵输运的无界次梯度。TP至ADMM只有像收敛不能无条件恢复核方向。Wang型块近端BADMM、Tan–Guo非二次罚项和(S5)不同；一般非凸Bregman分裂统一改进开放。
