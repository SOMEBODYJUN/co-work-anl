# 内禀黎曼单调化：曲率分离、精确局部障碍与实际近端步

固定原场 F 及其时间，单调性为 S_g(F)=½ L_F g≽0，近端方程为 x=exp_y^g(λF(y))。作者终止的双步长欧氏预解共轭及共振支线不再推进。

## 本轮保留的严格结果

[完整数学正文](../../topics/intrinsic_monotonization/README.md)中的新增四项如下。

- **C537**：[标量法向纤维类](../../topics/intrinsic_monotonization/flat_curved_boundary.md#vertical-flat-boundary)。零超平面、正法向谱、双向流完备的光滑场均可在完整常曲率 −1 度量下单调化；完备平坦单调度量存在 iff 法向谱恒定。显式全局 Lipschitz 二维族另有一致欧氏可比的曲单调度量，却排除所有完备平坦单调度量。
- **C538**：[三维唯一零点旋转族](../../topics/intrinsic_monotonization/flat_curved_boundary.md#single-zero-rotation-separation)。DF(0)=J⊕1，可用整张 H³ 单调化，任何完备平坦度量均不可行。整周期固定平面的变化法向乘子给出全域障碍，原场无非孤立零点。
- **C539**：[必要曲率预算](../../topics/intrinsic_monotonization/curvature_budget.md#zero-line-curvature)。完备曲面、闭嵌入零线、正法向谱 a 的连续单调化必要地给 ∫[K+¼((log a)′)²]φ²≤∫|φ′|²；某固定 λ 的实际近端局部逆在零线每点附近两点非扩张时，势改为 ((log a)′/(2+λa))²。均按度量弧长，两种系数均锐。a 非恒定强迫零线某点负曲率。一般充分性未建立。
- **C540**：[非对称椭圆焦点的有限阶判别](../../topics/intrinsic_monotonization/focus_flow_invariant.md#focus-first-jet)。固定线性周期后流的首个非零齐次项给出任意度量的最优渐近应变 Λ=(m+1)a−m√(a²+b²)，局部可单调化 iff Λ≥0。指定常非正曲率同样可达，包括临界等号。另有全部 Taylor 数据、双向完备及负流 GAS 均相同，但单调化结论相反的光滑对照。

构造、反驳与算法三席完成独立推导及交叉重构，末读规范转写后修正两处旧公式引用、零线局部逆量词及过时 open 项。准确复核范围见 [BOARD.md](BOARD.md)。

## 平坦对照与既有结果

[C533–C536](../../topics/intrinsic_monotonization/README.md)保留原解析结论。C536 的整个有限阶旋转正类另有[全域完备平坦实现](../../topics/intrinsic_monotonization/degenerate_rotation.md#complete-flat-rotation)，已独立重构，不能作为曲率必要的证据。C534 的正规形及平坦环带推导留在 [文献对照](reports/translator.md#periodic-normal-form-prior)，不把该未另获本轮独立重构的强化附加到原 Claim。

[Lohmiller–Slotine、早期 JGO、复幂扇形和 Bochner 平均](../../LITERATURE.md#lit-intrinsic-monotonization)均有直接先例。2003 年已有真正常负曲率单调化和变化法向谱，2006 期刊版已有完整 Hadamard PPA。2005 年上半平面例子经直接计算其实欧氏单调；其平坦拉回不完备。√3 是已知扇形常数。积分预算亦可由经典第二变分推出；方法本身不作原创主张。当前需比较的是各完整逆问题陈述及其精确范围，整组外部优先性尚未确认。

## 算法与未闭问题

常负曲率正例的实际黎曼 PPA 处处唯一，任意初值及步长正下界给出零点收敛；该标准机制已有先例。二维分离族在所给曲度量和普通欧氏几何中甚至得到同一个近端点映射，不能据此宣称所有平坦算法失败或速度提升。C535 仍表明不可单调化并不排除收敛的实际黎曼 PPA。

任意光滑场的全局半正定充要分类、无限阶回归芽、多值场、可有限查询认证的度量和求根成本仍开放。曲率预算的一般充分性未证。CF4 的强单调全局平坦强化与其它未复核候选仅留 RUN，不进入规范结论。

## 复算与仓库检查

[verify_separation.py](../../code/intrinsic_monotonization/verify_separation.py)由 BOSS 运行，Python 3.12.16 / SymPy 1.14.0 下两组精确恒等式通过。它核显式二维与三维族的应变、行列式、曲率和法向谱；全称量词由解析证明承担。

三个图构建器均通过，1092 节点、849 条真实合取边。全库校验仍有基线既存的 1327 项（240 历史来源缺件、1087 断链），与本轮基线 aebd6e6d 完全一致，新增零项。[机器记录](artifacts/repository_checks.json)保存对照，不报告全库通过。
