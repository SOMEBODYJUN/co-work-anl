# 内禀黎曼单调化

给定连通开集 \(U\subset\mathbb R^n\) 上的同一个光滑切向量场 \(F\)，本主题寻找光滑正定黎曼度量 \(g\)，使
\[
 S_g(F)(v,v)=g(\nabla_v^gF,v)=\tfrac12(\mathcal L_Fg)(v,v)\ge0
 \qquad(x\in U,\ v\in T_xU).
\]
<a id="intrinsic-monotonization-definition"></a>

坐标矩阵写法为
\[
 2S_g(F)=Dg[F]+g\,DF+(DF)^\top g.
\]
沿所述域内的测地线积分即得测地单调性。在存在的轨段上，\(+F\) 的流微分不缩短切向量，\(-F\) 的流微分不增长切向量。固定原切向量场，近端步使用几何自身的指数映射
\[
 x_k=\exp^g_{x_{k+1}}(\lambda_k F(x_{k+1})).
\]
域、完备性、曲率、度量可比性和全部输出分别在下列正文中明确。各定理的充分性构造均可取非零曲率。

| 结果 | 准确范围与数学内容 | 完整证明 |
| --- | --- | --- |
| C537-v1 | 双向流完备、零超平面、正法向特征值的标量法向纤维场，全部可在完备常曲率 −1 下单调化；完备平坦度量可行恰需法向特征值恒定。给出全局 Lipschitz 的二维分离族，另有一致欧氏可比的曲度量。 | [flat_curved_boundary.md](flat_curved_boundary.md#vertical-flat-boundary) |
| C538-v1 | 三维唯一零点、线性化 J⊕1 的全局 Lipschitz 旋转场可在整张 H³ 上单调化，却不存在任何完备平坦单调度量；障碍由整周期固定平面的非恒定横向乘子检出。 | [flat_curved_boundary.md](flat_curved_boundary.md#single-zero-rotation-separation) |
| C539-v1 | 完备曲面上的闭嵌入零线，正法向谱 a 若变化，任何单调化度量都必须沿线某处负曲率。锐必要预算为 ∫[K+¼((log a)′)²]φ²≤∫|φ′|²；实际固定步长局部近端非扩张把势换成 ((log a)′/(2+λa))²。 | [curvature_budget.md](curvature_budget.md#zero-line-curvature) |
| C540-v1 | 一般非对称平面椭圆零点，固定线性周期后流的首个非零项给局部任意度量的锐渐近系数及充要条件；指定常非正曲率同样可达，含临界等号。两场全部 Taylor 数据一致仍可有相反单调化结论。 | [focus_flow_invariant.md](focus_flow_invariant.md#focus-first-jet) |
| C533-v1 | 对任意指定 \(c>0,\kappa>0\)，完备 \(c\)-强单调度量存在，当且仅当 \(-F\) 有全局渐近稳定零点且 \(\Re\sigma(DF(p))\ge c\)、边界谱半单；可同时指定整张双曲空间的常截面曲率 \(-\kappa^2\)。有双曲零点时，某完备普通单调度量的存在也等价于该零点的全域渐近稳定（含正向完备）。 | [complete_curved_metrics.md](complete_curved_metrics.md#complete-negative-curvature) |
| C534-v1 | 平面周期轨道的回归芽 \(P=z+cz^m+O(z^{m+1})\)、\(c\ne0\) 下，双侧环带的单调度量存在，恰当且仅当 \(m\) 奇、\(c>0\)、回归时间 \(\tau-T=O(z^m)\)。可完备且某点负曲率。恒等回归芽恰需等时；无限阶非恒等芽另有反例。 | [periodic_orbits.md](periodic_orbits.md#periodic-monotonization) |
| C535-v1 | 对同一线性场 \(F=Ax\) 和固定正步长，某光滑几何中的局部全部输出严格降距，等价于 \(A\) 可逆且 \(I+\lambda A\) 的谱模至少为 1、边界谱半单；充分性可取完备、一致欧氏可比、处处负曲率度量，并得全域覆盖与任意选支收敛。 | [riemannian_ppa.md](riemannian_ppa.md#fixed-step-spectrum) |
| C536-v1 | 非双曲平面旋转场 \(F=s^ma(s)x+B(s)Jx\)、\(s=|x|^2\)、\(a>0\) 的局部任意度量单调化，等价于 \(B=B(0)+s^mb\)、\(m^2b(0)^2\le(2m+1)a(0)^2\)；同条件还给全域完备指定常负曲率度量，也给完备平坦度量。 | [degenerate_rotation.md](degenerate_rotation.md#degenerate-rotation) |

旋转、非正规矩阵、hypomonotone 与 Weak Minty 场、排斥鞍点、Hopf 和 Van der Pol 的二维/三维检验均在这些正文中。纯旋转可为 Killing 场；孤立周期轨道若填入整个内盘，会受到任意度量下的障碍。两个相同线性回归的退化周期例可因回归时间的不同阶数而有相反结论。

**实际算法区分。** 对 \(F=-I+J\)、\(J\) 为平面直角旋转、\(\lambda=1\)，任何光滑度量都不能单调化该场。普通欧氏 PPA 为四周期，而曲率 \(-\kappa^2\) 的双曲 PPA 处处唯一，从任意初值收敛，非零初值的半径满足 \(r_k\sim\sqrt{3/(2\kappa^2k)}\)。[同一场的平坦对照](riemannian_ppa.md#critical-rotation)也能恢复收敛，因此该例不证明曲率不可替代。单调化障碍不能推出所有近端法失败。

**非双曲障碍。** \(F=|x|^2x+(1+b|x|^2)Jx\) 对每个实数 \(b\) 都有 \(-F\) 的全局渐近稳定零点，且 \(DF(0)=J\) 半单。原点附近任意光滑度量可单调化，恰当且仅当 \(|b|\le\sqrt3\)。因此，全域渐近稳定加虚轴谱半单并不足以刻画一般半正定单调化。

**真正的曲率分离。** [二维与三维分离](flat_curved_boundary.md)固定整个 R²/R³ 和完备性，排除所有完备平坦度量；[曲率预算](curvature_budget.md)还排除零线沿途处处非负曲率。相反，[有限阶旋转类](degenerate_rotation.md#complete-flat-rotation)局部障碍通过时也有全域完备平坦度量，不能作为曲率不可替代的例子。删掉完备性可改变分离结论，文献中的显式对照已列入正文。

**数学支持与外部优先性。** 上述结果完成了三席 Astra Max 的交叉重构，验算分别检查一般角向系数的应变/曲率恒等式及临界旋转。完整解析证明承担普遍量词。[原始报告和独立复核](../../runs/RUN-20261226-intrinsic-monotonization/BOARD.md)保留复核范围，[复算程序和输出](../../code/intrinsic_monotonization/README.md)可独立运行。2003 年原文已有真正负曲率的单调化例子及变化法向谱；齐次复幂的扇形常数与 Bochner 平均亦有直接先例，收缩度量逆定理及给定单调场的黎曼 PPA 也有先例；回归时间消失阶与渐近相位的关系有直接先例。本文各新增组合的外部优先性尚未确定。

**仍开放。** 上述结论没有完成任意非双曲光滑场的全局半正定单调化分类，没有一般无限阶回归芽的充要判据，也未得到对所有平坦方法的算法分离或黑箱复杂度收益。存在性构造可能使用未知平衡点、吸引域和全域流，尚非有限查询可实施的度量学习算法。RUN 中另列的强单调全局平坦推广等候选，不自动继承规范结果的复核状态。
