# 由绝对秩二的实际可动锥推出相对三维结论

研究稿。图的基准快照为 6b4773e7db2ae47369ff96d028326983091cb759。本文保留原猜想的全范围，声明一个可独立复核的子类推导。正式图的既有结论以其登记版为准。

## 1. 已走通与还未接上的超边

在该快照上，`work.py research frontier MKC-ULTIMATE` 给出 0 条完整支撑路线、23 条有精确范围的证明贡献、47 条背景边，全部已登记边文件可读。完整路线之间是 OR，一条路线的共同前提是 ALL。证明贡献的目标虽然显示为 `MKC-ULTIMATE`，其 scope 和 remaining 并未消失。

- [三维绝对秩二的实际 A](../../map/edges/mkc-ultimate-boss3-absolute-20261130/rank_two_threefold_actual_A.json) 是已经用好的 ALL：两条 nef 边有理，加上同一空间上存在数值等价的半丰代表。它做到了绝对 A，不能从 nef 的结论自动推出全局 movable 外边。
- [非零边界绝对秩二](../../map/edges/mkc-ultimate-boss1-20261129/nonzero_boundary_rank_two_contribution.json) 正式边已经给出任意维的绝对 A+B。高维 C 的剩余外端点不妨碍使用已证的**整个闭 movable 锥有理多面且实际有效**这一部分。本文用这一部分支付另一条边的泛纤维覆盖前提。
- [一般相对归约](../../map/edges/mkc-ultimate-boss1-20261129/general_conditional_contribution.json) 需要实际函数域上的泛纤维 movable 覆盖，加上低到指定维数的好极小模型输入。以下给出两项同时具备的范围。[已证低相对维数边](../../map/edges/mkc-ultimate-boss2-relative/relative-two-to-main.json) 处理纤维维数至多二。[已证泛纤维秩一边](../../map/edges/mkc-ultimate-boss2-relative/rank-one-to-relative-main.json) 处理泛纤维数值秩一，允许很多竖直方向。

## 2. 范数引理：几何与算术泛纤维的实际锥

令 \(k\) 为特征零域，\(F/k\) 为几何整、几何正规的射影簇。令 \(V=N^1(F_{\bar k})_{\mathbb R}\)，\(G\) 为绝对 Galois 群在其中的有限像。这里的 \(E\) 由实际有效 Cartier 除子的类生成。\(M\) 由某个正倍数的完整线性系非空且无固定素除子的 Cartier 除子的类生成。\(N^1(F)_{\mathbb R}\) 中的等价用所有 \(k\) 上的曲线测试。

拉回在数值上把 \(N^1(F)_{\mathbb R}\) 识别为 \(V^G\)。单射可用在有限定义扩张上取几何曲线并推下，与投影公式比较；反向对 \(k\) 上曲线基变。数值格有限生成，选一组几何 Cartier 类的张成元并取共同有限 Galois 定义扩张，可见 Galois 作用的像有限。取分裂域上的线束范数，范数的几何类是所有共轭类之和。归一化此和得到平均，故有理不变空间由 \(k\) 上的 Cartier 类张成，实标量延拓后仍成立。

在该识别下，

\[
E(F)=E(F_{\bar k})\cap V^G,\qquad
M(F)=M(F_{\bar k})\cap V^G,\qquad
\overline{M(F)}=\overline{M(F_{\bar k})}\cap V^G .
\]

确切地说，对几何锥的一个有限实表示，先将整个表示平均，每个生成元则各自取实际范数。若生成元有效，范数截面的零除子有效。若生成元可动，先取一个没有固定素除子的正倍数并选有限 Galois 扩张定义该线束和所需截面。范数线束的基变是所有共轭线束的张量积。对任一个几何素除子，在每个共轭系里选一份避开该素除子的截面，张量积也避开它。这里允许依素除子选择不同截面。完整的 \(H^0\) 与域扩张交换，所以范数线束作为实际 \(k\) 线束的完整系统没有固定素除子。另一向由基变得到。闭包等式用同一个有限平均是连续投影，且它把几何的 \(M\) 送入算术的 \(M\)。这也给出

\[
C_B(F):=\overline{M(F)}\cap E(F)=C_B(F_{\bar k})\cap V^G .
\]

若 \(C_B(F_{\bar k})\) 有理多面，右边是有理多面锥，并且整个锥在 \(E(F)\) 内。因而 \(P_\eta=C_B(F)\) 本身就是所需的实际覆盖锥。这里没有要求把几何伪自同构降到 \(k\)。论证只适用于整块实际锥有理多面的假设；仅有几何群作用下的一个多面基本域时，不能使用最后一步。

## 3. 相对维数三的组合结论

设 \(f:(X,\Delta)\to S\) 是复数域上正规整簇之间的射影连通收缩，\(X\) 是 \(\mathbb Q\) 因子化的，\(S\) 正规拟射影，\(\Delta\) 为有效实边界，\((X,\Delta)\) klt，且 \(K_X+\Delta\equiv_S0\)。取 \(k=\mathbb C(S)\)、\(F=X_\eta\)。假设 \(F_{\bar k}\) 是 \(\mathbb Q\) 因子化的，Cartier Picard 数二，并且 \(\Delta_{F_{\bar k}}\ne0\)。

1. **绝对秩二节点。** 几何泛纤维是射影 klt 数值 log Calabi–Yau 对。可把 \(\bar k\) 与 \(\mathbb C\) 抽象同构后使用复数域定理：二者都是特征零的代数闭域且对 \(\mathbb Q\) 具有相同超越次数。这里不要求同构固定内嵌的 \(\mathbb C\)。正规性、指定实边界系数、\(\mathbb Q\) 因子化、实际线性系和交数均随底域同构搬运。Boss1 的 [绝对秩二 Theorem 1(1)](state/nonzero_boundary_rank_two_domains.md) 给出实际的 \(C_B(F_{\bar k})\) 有理多面。
2. **支付函数域前提。** §2 给出实际 \(P_\eta\subset E(F)\) 覆盖 \(M(F)\)，即便用恒等元也足够。由此符合 [正式相对归约 §1 的条件 2](state/general_klt_relative_conditional_domains.md)。非零边界要求在**几何泛纤维**成立，只有竖直边界时不能调用第 1 步。
3. **支付模型前提。** 若 \(\dim F=3\)，使用特征零三维实边界有效 klt 的好极小模型输入。三维 log minimal model 和弱 lc 模型的实边界半丰见 [Shokurov, 3-fold log models, §§2.3、2.7](https://www.maths.ed.ac.uk/cheltsov/shokurov/pdf/models.pdf)。也可在所得 \(\mathbb Q\) 因子化 nef 模型上用固定支撑的有理 nef 多胞体，将原边界写成有限个仍 klt 的有理 nef 边界的凸组合，再逐个使用三维有理丰沛。这一步发生在已经得到的 nef 模型上。对非 \(\mathbb Q\) 因子化的 klt 输入，先取小 \(\mathbb Q\) 因子化。相关化归见 [Fujino, Abundance theorem for semi log canonical threefolds, Appendix A](https://www.math.kyoto-u.ac.jp/~fujino/Abundance.pdf#page=19)、[Li–Zhao v8, §§2.2–2.3](https://arxiv.org/html/2206.13701v8) 和 [GLSW v2, §2.3](https://arxiv.org/html/2406.07307v2)。

因此，在上述**相对维数三**子类，得到原 \(S\) 上的普通实际有效 nef 与 movable 域 A、B，以及主猜想定义中的弱模型和收缩靶有限性 C。可以有坏特殊纤维或竖直方向；总空间维数和 Picard 数不限。结论只使用已登记归约的**连通、\(\mathbb Q\) 因子化源**范围。相对维数大于三时，上述组合支付了泛纤维覆盖，但应用同一归约仍须支付有效实边界好模型。没有使用 R033 的全局有效多截面有限生成。

### 在限制同构时，任意相对维数的 B

若进一步假设

\[
r:N^1(X/S)_{\mathbb R}\longrightarrow N^1(F)_{\mathbb R}
\]

是单射，则它也是满射：实际泛纤维 Cartier 除子的横闭包在 \(X\) 上是 \(\mathbb Q\) Cartier，清分母即可。这时 \(r\) 识别两边的 \(E\)、\(M\) 和 \(C_B\)。有效性可通过实际有效横闭包提升。可动性也可提升：从泛纤维的一个有效成员取横闭包作为代表，它的规范截面避开所有竖直素除子。对每个水平素除子，选泛纤维系统中避开该素除子的成员，由正则性或清分母在包含泛点的基开集上取截面。固定相同的 Cartier 倍数，得到相对没有固定素除子的完整系统。这恰是相对可动的余维一测试，不需要同一个全局截面避开全部素除子。反向由泛点限制得到。闭包等式来自线性同构的连续性。

由此 \(C_B(X/S)\) 是尖的、满维的、有理多面的。实际忠实数值群保整 Weil 格，因而置换有限条本原极射线，其作用为有限群。取稳定子平凡的有理线性形式 \(\ell\)，切出满足 \(\ell(v)\ge\ell(gv)\) 的锥，即是有覆盖、内部严格分离、平凡稳定子的普通基本域。这在任意相对维数支付 B，并不求一般好极小模型，也不要求全部泛纤维映射可提升。没有由此推出特殊纤维上的 nef 判据或模型有限性。

## 4. 交给下一轮的精确连接

- 相对线优先试 \(\ker r\ne0\) 的下一类。第三节把泛纤维 B 和竖直层分开。高维或有竖直核时，须证明原基底上相应全实点的可动锥纤维与有限室，不可把几何锥的结果直接算进总空间。算术泛纤维秩一已有 Boss2 的完整覆盖，不必再做一次。
- 绝对线的 [秩二三维有限数值群断点](state/rank_two_threefold_cone_synthesis.md) 仍是全局 movable 外端点。三维情形可把「到达 nef 小修改」拆成检查两条闭 movable 外射线是否是**有实际有效有理代表的有理射线**。可用一个有效有理代表作小 klt 扰动，三维有效 MMP 终止；可动性排除第一处非小收缩，得到实际 nef 小修改。反向由每个小模型上的绝对 A 输入，即两条 nef 边有理且存在实际有效代表，再严格变换回原空间。有限群情形下若已知普通 B，有限个闭多面平移覆盖实际锥，其闭性加上 ample 方向的内部稠密性，强迫闭 movable 的两条外边同时有理且实际有效。这里保留秩二、零边界、三维和有限忠实数值像。
- 另一条可复用的跨组候选是 [Boss3 三维满 nef 维数的伴随大性](../../map/edges/mkc-ultimate-boss3-absolute-20261130/threefold_semiampleness_to_adjoint_bigness.json) 接 [Boss1 四维一点评估](state/fourfold_one_point_multiplicity_from_bounded_axes_v2.md) §4。在原测量三维模型上用前者得到 \(K_Y+N\) big，再应用 Birkar–Zhang 的统一可双有理倍数及原稿交数估计。它可替代四维稿对三维双轴的直接引用，但三维半丰本身的上游仍含双轴，四维后续步骤也仍欠。应保留此为局部替代依赖。

图稿中的共同前提应包括非零边界秩二节点、相对归约节点和本文的范数步骤。结论按上述两个范围分别记录。全范围 MKC-ULTIMATE 仍开放。
