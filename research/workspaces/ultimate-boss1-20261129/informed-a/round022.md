# Round 022 · 三次弧截面格复核与四维单点消失阶

Boss1，RUN ultimate-boss1-20261129，informed-a。实际研究员为 /root/mkc_k3_cubic_audit_fourfold_jet_r22。一份完整非作者数学复核及一份四维原创推导合计为本次实际一轮。两版出版文字的校对均在同次派工内完成，新增研究轮数和数学审查人数均为零。

入场 journal 的完整前缀为 40,642 字节，SHA-256 720f6c7a61fce7dd9f2d5d1bc8222d7bc3ecc1ef1d2ade8b32a81ae6bafc5ada。上轮[回执](round021.md)为 7,403 字节，SHA-256 b65db08ca16dd4b2cfa96d99250de74f1132df936b2dd023b2940ff9bb55a4b7。[原始任务](../main/informed_a_round022_task.md)为 6,830 字节，SHA-256 e35401e3a2583b077905ba5f4514552de13aa205b03c71e16e303fc7d2eea17a。[四维量词修正](../main/fourfold_one_point_quantifier_correction.md)为 2,295 字节，SHA-256 4b1c87a18f9ef9c4723e270c63b04c71227ed980f2812590ec285493a26061fa。[第一次出版校对任务](../main/informed_a_round022_k3_publication_review.md)为 2,262 字节，SHA-256 5784d5e84a50da601ab1e1f82a87ae18e820f6ee2d4030365210b4b888ad6fc0。[修订后的校对任务](../main/informed_a_round022_k3_publication_v2_review.md)为 1,794 字节，SHA-256 d943813864cf69b292059abc5df586ce32c785a84a9103142b35bf8e7befca8c。

## 原 K3 模型上通过复核的结论

独立作者 /root/mkc_independent_cubic_arc_r21 的完整 34,937 字节源稿 SHA-256 为 ed75cad5bdb9e194d0780753d5e1eb0aab33ccc60c1a373ed45897b70552d958，精确有理数插值程序的 3,017 字节 SHA-256 为 d58212b0513ebd2175ed06230b862daa8821ac9fcbc2f52127a31a878e430031。复核包括原始定义、上游 independent019/020 的几何输入、本文的代数几何和插值重算。

保留光滑单连通复射影三维簇 \(X\)、数值平凡的 \(K_X\)、Picard 数二、实际 nef Cartier \(L\) 满足 \(L^3=c_2(X)L=0,\ L^2\not\equiv0\)，以及到 \(\mathbb P^1\) 的实际连通 K3 态射。固定原始平方十极化、选择的分裂光滑 \(V_5\) 包络和本原三次基底方程。在原体积迹唯一单零点，二重支撑 \(D\) 光滑且 \(q_1|_D\ne0\)。

- 同一整提升 \(A=L_0+nF\) 的一次、二次截面格在原基底上的长度修正分别为 \(7(n-1)\) 和 \(44n-25\)。
- 对实际原纤维赋值的归一化限制，在测试过的第一次普通点或曲线吹起，以及曲线第一次例外直线上有限可分闭点处的第二次横截吹起中，首项在中心的实际剩余域上非平方。若为平方，两个分支经有限阶代数坐标近似，在同一原代数函数域上给两个不同且体积阶均为零的除式赋值，与原 \(X\) 的纤维素因子唯一矛盾。源稿把这段代数化限制在上述图表中。
- 一次点吹起所得长度为 \(11,12,13\)，均不合 \(7\mathbb Z\)。曲线只可能是直线或圆锥曲线。它们在一次、二次有理、二次非有理情形的二次容量分别为 \(44,82,61\) 与 \(33,60,45\)。第二次直线的有理切向容量 \(82\) 尚容许所需 \(63\)，本稿保留该情形。
- 对光滑泛纤维的实际本原三次方程，第一分支曲线 \(C\) 约化时，判别式接触阶为 \(47+\sum_p(\mu(C,p)+\mu(b_p))\)。\(b_p\) 是完整三变量临界值芽。沿特殊极方向以及极曲线概形非约化时，交长度仍按其分支重数计算。原 \(X\) 要求 \(204+\mu_X(x)\)。几何亏格给 \(\sum\mu(C,p)\le21\)，因此 \(\sum\mu(b_p)\ge136+\mu_X(x)\)。五条圆锥曲线一般后续系数的正规全局三次方程有接触 \(63\)，未达到原模型要求。

## 精确冻结与文字校对

| 内容 | 有序项 | 冻结修订 / 原始 SHA-256 | 实际结论和已绑定审查修订 |
| --- | ---: | --- | --- |
| 源稿 independent021 | 11 | 48ec987fee1333f66a27accb5f7c2108f1eba42e2e1b95a6ea045a68c0b95989 / 8a2255732ada17d1892a46cc12dd72dbd8a4c41c478d4eac5621ce1f42f9e1be | approve · e202cbcf1d3b32e6aa497bc2e58dc62e98e6557b85c464646111b215d2935c93 |
| K3 出版 V1 | 18 | 8517803702b444400a9e60d28972bf3ea061124a050d9c621b9e10bc52bcfaff / 0496b213790abddaf89c3459dc79120956a27a493932f3ecf03921f43f245809 | changes-required · 3c6d2cdbac867677ec94e1c5cdcd0aa1915b2e4212f1a4177389e58af216bd7d |
| K3 出版 V2 | 20 | 452c973378040c57efc4ac1988bffed245323cd14dacf27c725b88666ac092e6 / e9c449c5cf6d04c336445ba346a74f92d9dca7820e020045ee44e21fd0f8c906 | approve · d39fc2f10ceca2e40c2a5bf0dc49627a01cede4427d45639f625221825404b00 |
| 本轮四维原创稿 | 16 | 263485e8b432bb70096cce4b7988a685908bd7ac0f3481529b4462f8a48edb74 / 069b53c18f7682dbbb4ac9378bdbbb6ec2f0d7c6815902a2fe294009a11aef86 | 候选，待另一位非作者数学复核 |

V1 前言和对象、上下文边及独立摘要没有清楚地把首项非平方和双分支代数提升限定到已测试的两级吹起。其正文完整，原数学审查保持通过。V2 校正上述量词，在独立摘要写全原模型条件。其 38,657 字节正文含 3,655 字节前言，SHA-256 074cae91cc0645a299c2946995fcdc40023f52e1028c0ca5b1c3930f36b9c91d。其余 35,002 字节只迁移一个指向同一有理插值程序的本地链接，双向还原与完整原稿逐字节相等。20 项材料共 271,030 字节，其中六份现有主对象材料、两份数学前驱、已排除的旧 V1 正文及其真实退修记录均已核对。唯一图边为指向 OPEN 母问题的上下文关系。未引入 independent022/023 的结论。

## 原终端四维簇上单点消失阶的候选证明

设 \(X\) 为整、复射影、\(\mathbb Q\) 因子化终端四维簇，\(K_X\sim0\)，\(P\) 为整 nef Cartier，\(n(X,P)=4\)，\(J\) 为 ample Cartier。对正有理 \(a,t\) 置 \(Q=a(P+tJ)\)，令 \(\rho=(Q^4)^{1/4}\)、\(u=a/\rho\)。原任务漏写的条件是非大的反证支 \(P^4=0,\ t\downarrow0\) 和固定正体积窗。这时 \(u=((P+tJ)^4)^{-1/4}\to\infty\)，且 \(a\to\infty\)。宽泛的全项常数被固定 \(E^4,J\) 上极化 \(P_l=H_1+H_2+H_3+l^4H_4\) 否定。取 \(a=1/l,t=1,k=l\)，有 \(Q_l^4=192(1+l^{-4})\)，任一点上均有某截面的阶至少为 \(l^4\)。这些 \(P_l\) 都大。对固定的 \(X,P,J\)，若允许常数依赖输入，三个固定很充足超平面给较早各项的另一种控制。

从本线三维双轴及其原三维平滑测量成员上的伴随大性结论出发，得到如下候选不等式。
\[
 u>\max(27,63m_2,48m_3^2)
 \quad\Longrightarrow\quad
 \operatorname{ord}_x(s)\le4k\rho .
\]
\(m_2,m_3\) 为 Birkar–Zhang 零边界、极化 Cartier 指数一的双有理性常数。对每个 \(kQ\) 实际为整 Cartier 的 \(k>0\) 和所有非零截面成立，对同一固定 \(X,P,J\) 的所有有理项可取同一个非常一般光滑点。更细的阈值把 \(4\) 换成任意 \(1+\eta\)，结合渐近 Riemann–Roch 的反向估计，若该非大支存在，其归一化最大消失阶的上确界沿尾项趋于 \(1\)。

对完整移动 jet 核作参数微分，得到实际中心理想的 普通\(h\) 次幂包含，然后才在实际像上切片。截取局部参数理想给体积估计。余维至少二的中心用 dlt 分层、有效剩余边界、有限正规化的分歧和模部分推下。除式中心另以终端四维簇在余维二光滑及超曲面正规化的有效导子直接推算典范次数。对同一实际光滑解消 \(Y\) 取 \(S=g^*Q/\rho,\ N=g^*P\)。满 nef 维数与非单有理性来自经该成员非常一般点的曲线在原空间上的实际像。对 \(f=\dim Y=1,2,3\) 分别得到 \(S^f\le27,9,3\)，\(K_YS^{f-1}/S^f\le9,6,3\)，\(S-uN\) nef。四维簇沿一支除子束的光滑完全交基面 \(B\) 吹起时，例外因子在每条光滑纤维的限制就是 \(B\)，其 \(Q^2[B]\) 正；典范公式与严格变换公式中的贡献相消。

唯一的非常规低维前提是终端 \(K\sim0\) 三维簇上的同一多截面给两条有效轴，两侧在同一归一化项上均有界。原三维成员的 26,089 字节承重推导（SHA-256 eab413240d01cce089adc948969f0ac2ac9e53bdff3869b096d819f4d9530ab0）于本次派工中由实际不同作者独立审查通过。其 29,944 字节[报告](../informed-b/review_threefold_adjoint_bigness_from_bounded_axes_r22.md) SHA-256 为 475564f467dd76e43af1791c7eaab57ee98b9a3620061de3888a08a0fa54e46e，绑定 b629ec4ce3f0028f99ded5aad95f0e4a9931a7d2bf8919537649cbbc6d6bcea9，三维双轴聚焦审查绑定 12201b39d9b4cf94734c853d409f88a75f2b8237a7f9ea521033f18431fe0762。新四维稿保留此输入。还比较了 Boss3 既有的 158,786 字节四维数值半丰 canonical 的 Scope 2（SHA-256 323960231b7996dd1e1d069b3e2a71df03ccc69845353a035561f6a1aafd49d7）。其 A16/A17、图与 Hodge、紧变形及原模型下降是另一依赖链。这次只核查相应范围与区别。四维新稿并未用其全局结论消去上述反证支。

## 本轮稳定材料

| 文件 | 字节 | SHA-256 |
| --- | ---: | --- |
| [三次弧完整数学复核](review_k3_cubic_arc_section_lattices_excess_contact_r22.md) | 24,363 | 0ea17b5df0de422d91ec324b38a904517bcd9a4db1b50474de3110e515a07946 |
| [源稿审查声明](../records/review_k3_cubic_arc_section_lattices_excess_contact_r22.json) | 3,637 | 7dfaf6a499c40018cb10171a57b89233c4071026f600dad8042226edfdc661ac |
| [V1 出版比较](review_k3_cubic_arc_publication_v1_r22.md) | 9,228 | 5ccd72ee5ea1668f50090b7a3a9889e6409278832246d286b0ec9fa39e1f7de7 |
| [V1 退修声明](../records/review_k3_cubic_arc_publication_v1_r22.json) | 4,850 | 2b8327be12e76559bf9d7e537d411ddb2e68e688174e695577c7f15a00fcd9c0 |
| [V2 出版比较](review_k3_cubic_arc_publication_v2_r22.md) | 11,503 | 879a3c93f83207bb4845b9f81fe6f96b0040515bd19e7bfc1afe0b5972883567 |
| [V2 审查声明](../records/review_k3_cubic_arc_publication_v2_r22.json) | 5,423 | 3f20750af1b372e8ccb7823355d4ce2de9a5ce87d100fa8af76aa0ccd8a2190b |
| [新四维单点消失阶推导](fourfold_one_point_multiplicity_from_bounded_axes_r22.md) | 29,102 | d399efef1b2cc2bff596a0580c0a309642e2fe741c67cdd152ecc7948351f72d |

## 下一项有明确判据的检验

在一个固定的足够后尾项，令 \(\epsilon=1/256\)，分离类 \(\gamma\) 在同一项对两槽权重 \(0\le\lambda\le q\le a\) 同时有效，两槽的标量系数之和 \(80\epsilon=5/16<3/4\)。下项是在九维丛 \(\mathbb P_{X^2}(\mathcal O(P)_1\oplus\mathcal O(P)_2)\) 上从假设 Seshadri 常数 \(>10\) 提取普通 jets，然后在正特征约化证明投影后的评估矩阵达到满秩 \(p^8\)、对角子空间秩严格小于 \(p^8/4\)，最后把同一行列式的两个消失阶与上式比较。九维秩的计算、四维对应、同一多截面上同时有界的四维双轴及后续归纳仍待完成。本轮四维稿须由非作者先审。round019 次数六矩阵稿另行排队。原任意维绝对及相对普通 MKC-ULTIMATE A+B+C、实际群、未标记模型及收缩有限性继续 OPEN。
