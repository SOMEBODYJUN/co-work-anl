# Round 023 · K3 竞争素因子及同一四维尾项的九维 Frobenius 行列式

Boss1，RUN ultimate-boss1-20261129，informed-a。实际研究员 /root/mkc_second_tangent_audit_ninefold_r23。本轮完成九维新稿，分别审核不同作者的 independent022 和已冻结的 independent023，并对 independent022 的两个出版版本逐项核对。合计一个实际研究轮次，两个出版比较增加零轮次、零位数学审查人。

入场 journal 完整前缀 43,467 字节，SHA-256 e2457debd412b73d05df0b0415f778720d11f9ea9853fa53b94619791ab66dd3。上一轮[回执](round022.md) 10,790 字节，SHA-256 d1795bc5ff277e99facae773a14e3661076a62b40c664b185baf714b51f4199c。本轮[原任务](../main/informed_a_round023_task.md) 7,039 字节，SHA-256 b5ebce442eb1aef4d37bc17a4b18bdfc69ad6b5e7106b25ac524dee814289452。已完整阅读原问题、定义、表述边界、完整 packet、先前 informed-a 日志和各项冻结输入。

## 九维同一行列式给出的候选结论

取复射影整、\(\mathbb Q\) 因子化终端四维簇 \(X\)，\(K_X\sim0\)，整 nef Cartier \(P\) 满足 \(P^4=0,\ n(P)=4\)，\(J\) ample Cartier。在假设的非大尾项 \(t\downarrow0\) 上，先固定正整数 \(q\)，再取一个有理 \(Q=a(P+tJ)\)，令
\[
 \epsilon=1/256,\quad \epsilon^4/2\le v=Q^4\le2\epsilon^4,\quad
 a\ge q,\quad a>1,\quad
 a/v^{1/4}>\max\{27,63m_2,48m_3^2\}.
\]
\(m_2,m_3\) 为边界零、Cartier 指数一的 Birkar–Zhang 双有理性常数。在 \(Z=\mathbb P_{X^2}(\mathcal O(P)_1\oplus\mathcal O(P)_2)\) 上取 \(R=Q_1+Q_2+q\xi\)。本轮候选结论为每个两底因子光滑的 torus 点 \(z\) 满足 \(\varepsilon(R;z)\le10\)。

四维单点阶界的原稿为 29,102 字节，SHA-256 d399efef1b2cc2bff596a0580c0a309642e2fe741c67cdd152ecc7948351f72d，冻结 263485e8b432bb70096cce4b7988a685908bd7ac0f3481529b4462f8a48edb74。本稿开始时仅条件性使用该输入。在本轮内不同作者 /root/mkc_fourfold_nodal_audit_a2_centre_r23 完整审查通过，绑定 afe6a7eaf40ecec92da94093a4d19e11a15c9c72f83dbbaf6ba458066ba8668d，原始 SHA-256 1ebffedc98ea1b310ce0652438245f79477d44b6ff7b1bcfdd8a6563e61fc1b7。其[复核报告](../informed-b/review_fourfold_one_point_multiplicity_r23.md) 23,341 字节，SHA-256 956567f9066be1feecf92e4c45418958ac9f1fa6c526b96040c6fb2883d072b0。保留同一三维整多截面上的两条有界有效整轴及其共同极化测量，绑定 12201b39d9b4cf94734c853d409f88a75f2b8237a7f9ea521033f18431fe0762；原三维光滑测量成员的伴随大性绑定 b629ec4ce3f0028f99ded5aad95f0e4a9931a7d2bf8919537649cbbc6d6bcea9。

在同一固定有理项上，从假设 \(\varepsilon(R;z)>10\) 在点吹起上用严格斜率和 Serre 消失取得 \(10k_0\) 阶的普通截面 jets。固定同一光滑解消 \(W\)、\(D=w^*Q,S=w^*P,K_W=E\ge0\)，固定极小 ample 扰动、三级平滑 complete-intersection flag，以及在非常一般光滑点 \(x\) 的点吹起上一条强可动 \(\gamma\)。同一 \(\gamma\) 给 \((2D+E)\gamma<40\epsilon\, G\gamma\)，并在该项控制全部 \(0\le\lambda\le q\)。所有分母、非零子式和有限组几何资料在变特征前固定。对大素数以 \(k_0\lfloor p/k_0\rfloor\) 次分块截面及余项的非消失填充截面保持普通 jets，直到 \(9(p-1)\) 阶。

在九个局部参数的 Frobenius 截断点环上，以 \(1,z,\ldots,z^{p-1}\) 为 torus 自由基投到常数系数，只留下 \(p\)-倍数权重。两槽剩下八个参数，所以投影后实际全局评估矩阵满秩 \(M=p^8\)。在概形 Frobenius 自纤维积上，约化对角的四个参数差为 \(p\) 次幂零。完整截断余切代数过滤到 \(4(p-1)\) 层，总秩 \(p^4\)。互补配对、曲线上的 Frobenius 最小斜率误差、三个 ample 除子切片与曲线点条件给
\[
 \frac{h^0}{p^8}\le\frac{H^4}{24}
 \left(6+\frac{C_0+D_*}{p\beta_0}\right)^4,\qquad
 \limsup_{p\to\infty}\frac{h^0}{p^8}\le\frac{27}{134217728}.
\]
常数在所选项及其 spread 后固定，误差对过滤层一致。每个对角点的秩于是严格小于 \(M/4\)。

选择同一非零满阶子式，其两个权重满足 \(\lambda_1+\lambda_2=q\)。两槽实际行列式线丛的归一化数值类为 \(D+E/2+\lambda_i S+(T_0-r_pD-E/2)/p\)，保留例外典范项。每槽截面阶由同一 \(\gamma\) 检验，张量积在同一点的两个独立坐标组按双次数取首项，因子最大阶相加即为上界。两槽分别估算给 \(80\epsilon+O(1/p)=5/16+O(1/p)\)。保留子式的互补权重，用 \(D-qS+E/2\) 与同一 \(\gamma\) 的非负交，可加强至 \(60\epsilon+O(1/p)=15/64+O(1/p)\)。同一子式在同一 \((x',x')\) 的秩亏迫使归一化阶严格大于 \(3/4\)，得到矛盾。

新[九维稿](ninefold_frobenius_determinant_fixed_fourfold_term_r23.md)已按 19 项、267,581 字节冻结，修订 5827c3e15aa1cc54a48c72998e616ff22a88705329bda555929425c133b27851，原始 SHA-256 c725f60cc04c5309623749e9e5c5510a34a6e0efa1869e1ffba6d6cedfd63438。该稿需下一位不同作者承重复核。对照的原始 October/September checkout 为 3344da59991ed94f9ba711217b29c1d760badfa6，46 个文件合计 807,497 字节，全部匹配冻结 manifest。[算术程序](ninefold_two_slot_checks_r23.py)另核两组投影基、四变量截断秩、多重切片点数、显式误差及交数矩阵。

## 进入下一轮的实际五维槽问题

令 \(u_i=Q^{4-i}P^i\), \(i=0,1,2,3\)。展开 Segre 公式，九维双槽非负交数的系数矩阵总和 13470；每个实际五维槽限制 \(R_{\rm sl}=Q+q\xi\) 有
\[
 \tfrac{315}{2}q\epsilon^8\le R^9\le53880q\epsilon^8,\qquad
 R_{\rm sl}^5=5qv+10q^2u_1+10q^3u_2+5q^4u_3\le60q\epsilon^4.
\]
先取 \(q>2\cdot20^9/(315\epsilon^8)\)，再进入 \(a\ge q\) 的固定项，得到 \(R^9>20^9\)。在 \(11,\ldots,20\) 十个普通阶数取整除度 \(k\) 的完整移动核，最低层的基底包含经过基点的每一条度/重数 \(<11\) 的曲线。具体待证步骤是找到相邻两层的共同移动基分量，先对完整核在固定环境坐标下按参数微分，随后特殊化到一般实际成员，最后在该成员实际像的光滑开集上取一般纤维。要在两个实际五维槽上同时证明真、正维纤维的限制线性系重数界，并覆盖饱和整个 \(\mathbb P^1\) 的情形。后者的可检验矛盾为
\[
                  q\le16R_{\rm sl}^5\le960q\epsilon^4<q .
\]
其中第一条不等式尚待建立。实际四维对应、同一个整多截面的两条四维有界轴、四维丰沛性与更高维归纳全在这一工作之后。Main 已指定下一位 informed-a 研究员另核冻结的 \(A_2\)/一般 klt 局部源，并实做上述五维槽问题。

## 原 K3 模型上的两项不同作者数学复核

两项复核均保留光滑单连通复射影三维 \(X\)、\(K_X\equiv0,\rho(X)=2\)、实际 nef Cartier \(L\) 满足 \(L^3=c_2(X)L=0,\ L^2\not\equiv0\)，实际连通 K3 铅笔 \(f:X\to\mathbb P^1\)。固定平方十的原始泛极化，在选定分裂光滑 \(V_5\subset\mathbb P^6\) 上泛 K3 是光滑二次截面，原始基次数三，体积迹在 \(x\) 有唯一单零点。此处 \(Q=s^2+tq_1+t^2q_2+t^3q_3\)，\(D=(s=0)\) 光滑，\(q_1|_D\ne0\)，半支 \(C/2\) 在相关中心非 log canonical。原模型是光滑的，带全局无零点三形式和唯一约化中心纤维素因子。两个截面格的整提升相同，Euler 长度为 \(7(n-1)\) 与 \(44n-25\)。

**Independent022。** 作者 /root/mkc_independent_second_tangent_r22，40,552 字节，SHA-256 bf0c12a34e9c9ff6476c7d3daf69a81dd17c34622f6bd214b64d2a9e11209a32。[数学审核](review_k3_second_tangent_global_lifts_r23.md)重建 \(\operatorname{ord}_{(z,t)}b\ge3\)、全局超平面 \(A_0,A_1\) 和 \(S=s+tA_0+t^2A_1\)，连同在切向极点处的理想商与系数纠正。所有有理二次直线切向给 \(8\le\ell_1\le13\)，不合 \(7\mathbb Z\)。全局立方方程上精确常系数秩给一组长度 \(11,71\)。有理算术 witness 验证所需的非零子式；由条件相交所得的光滑泛纤维开集有同一秩，二者在报告中各自说明。首项剩余非平方的极点、在约化 \(C\) 下的五圆锥情形、点赋值的 146/136 容量与原模型所需 151 逐一核对。该源止于所测试的赋值和点型。

**Independent023。** 作者 /root/mkc_independent_third_tangent_r23，56,951 字节，SHA-256 b9835c597fde8ab075b7598db1785872d30899cef6f6ae2c9b2ebf22c50f1367。[数学审核](review_k3_competing_fibre_valuations_r23.md)从三维局部基底的有理函数域和原模型的有限函数域扩张重建每个相应图表上 \(w'(t)=1\) 的升支。若 \(a=A_P(w'),r=w'(b)\)，则 \(v'(t)=e\)，\({\rm ord}_{v'}\Omega=e(a+1/2-r/2)-1\)。原函数域上仍有离散的归一化值群和两个代数独立剩余参数，分裂时可用有限阶代数近似区分两支。原 \(w\) 需要 \(w(b)=2a-1\)、首项非平方；每个不同竞争限制需 \(w'(b)\le2A_P(w')-2\)。沿曲线中心依次在有限剩余域上横截吹起，\(t\)-阶一排除卫星点，每一步使剩余差异数下降一。若共有 \(N>1\) 次，\(w(b)=2N+1\le Nm_1\) 与首个竞争赋值 \(m_1\le2\) 矛盾。一次普通直线和圆锥由两格的实际长度排除。故此模型的全部曲线中心被排除。

对约化 \(C\) 的闭点中心，差异数五剩下 \((3,3,3)\)。将三个连续三重点送入平面，零曲率强迫切线出现两次。非零曲率经二次变换所得约化次数不超过三的平面曲线仍有四个相异二重点，矛盾。差异数六只剩 \((4,4,3)\)。两条 del Pezzo 直线经过的点有两个单切因子，与切向四次式的三重因子冲突。在零条或一条直线经过的所有点上，\(\ell_2\le171,194\)，而 \(\ell_1\ge24\) 强制 \(\ell_2\ge195\)。全点型的证明来自线性系和交数，用两组另外的有理点作插值复算。第三横截固定三次算例的长度 \(15,98\)，15 维修正空间在每条纤维恒保留 \(e_5\) 奇点。复算用全部 28 个二次生成元，并把 \(e_5\) 的 12 个一阶条件加入三组总计 84 个参数，前后秩同为 54。差异数七的 \((4,3,3,3)\) 闭点旗尚待检验，含不能在原坐标环中消去的真正二次加速度。更深点、非约化首支上的点、奇异二重支撑和其余模型继续开放。

## 冻结与出版校对

| 对象 | refs / 字节 | 冻结修订 / 原始 SHA-256 | 结论 |
| --- | ---: | --- | --- |
| Independent022 源 | 13 / 187,738 | 85e017cde9fb1ef2c9a03aae76277790314b352fd15750d42ba58ca850d56373 / 7aaf3c3a86d07025227979ed8b784648aa294431ed3acf4935264034650d3450 | approve，绑定 425aead736a5e2ff3cf5f9934dc66078430f7f2a42682a288daa0c798a76e65c |
| Independent022 出版 V1 | 22 / 291,204 | 69f2b76fa62f2cf97ec793e97933586f986d98c03e34795fdf5ace85694d5af1 / 8be113a4b7d7c7864f6c608762990746a61d956b5f02c2e8ee3e02db7be188b6 | changes-required，绑定 adf43001c4f3bc7234f5850cbd47073b680c65d06cedc0f783caac555516097e |
| Independent022 出版 V2 | 26 / 319,312 | fd7876f092e5167f71261913afabe002ac037b93bde986e61efb32719f362b29 / 27f49aa63e740e76f0f445e1ada3507d5f934a63a69772fddc99dcb4759f8d7b | approve，绑定 571149c9f440a882636edac5202111d293eac3dff9133356edc68f9835803cd2 |
| Independent023 源 | 15 / 252,641 | 64d18fc4861f5d3dbebd10e4d78df4773c4996024ba221602676639e69c8bf47 / a2ca5c8808bbc3f55de0d7ba1723ac9ecbc7809eb21846f534dcb5a46e0c4315 | approve，绑定 1453b01e76acfb4a90ce03c23e67ac8b99ac90509807d0cf3b6c10f1dbb9d53e |
| 本轮九维新稿 | 19 / 267,581 | 5827c3e15aa1cc54a48c72998e616ff22a88705329bda555929425c133b27851 / c725f60cc04c5309623749e9e5c5510a34a6e0efa1869e1ffba6d6cedfd63438 | 已冻结候选，待下一位不同作者实质复核 |

Independent022 出版正文 44,548 字节。3,801 字节前言后接 40,747 字节源稿，两个本地目标共三处替换可逐字节逆还原 40,552 字节原稿。逐项核对 registration、八个归属物、copy manifest 和唯一指向母题 OPEN 的 context edge。V1 的独立摘要使用“该原模型”而省略模型条件，故要求修订。V2 改为逐字拼接已登记的完整模型和已审原结论，连同纠正说明与四项 V1 历史证据。其余源、正文、清单、登记与图边均保留原字节，两版都没有纳入 independent023 的结果。

## 本轮文件和可重算证据

| 文件 | 字节 | SHA-256 |
| --- | ---: | --- |
| [九维数学稿](ninefold_frobenius_determinant_fixed_fourfold_term_r23.md) | 27,017 | a415635522fa7705fbabae3bc159fb02427cabef961b89a96ccae8b265271005 |
| [九维算术检验](ninefold_two_slot_checks_r23.py) | 2,897 | 5c6d9ed4d7eb4a969fee067838a78d5e92bc59610e97d3bfd4fdaf73fb40a4d6 |
| [Independent022 审核](review_k3_second_tangent_global_lifts_r23.md) | 27,520 | fe753cc89988bb1f9f180ce6f99480a26dd467cc8cf1cd903034004ea0ad833d |
| [Independent022 声明](../records/review_k3_second_tangent_global_lifts_r23.json) | 4,036 | be66f6af247d476901e7cd4820fa1a355883df9f5a60c3894a2c9c382352c9b9 |
| [Independent022 复算](k3_second_tangent_recompute_r23.py) | 3,351 | 7eb61a1451a10a3033dafb8055696c5ac4ee3656a8f8270139e08fbdd126af62 |
| [出版 V1 审核](review_k3_second_tangent_publication_v1_r23.md) | 10,637 | b6228e10c7b965c882676320a58bebfefa9b148496fe30e2f13e3815909c71cc |
| [出版 V1 声明](../records/review_k3_second_tangent_publication_v1_r23.json) | 5,723 | 44b0d20e1c441f3769951843e69a77fafaf608abd13ff7a43025e592b14b2dbb |
| [出版 V2 审核](review_k3_second_tangent_publication_v2_r23.md) | 10,541 | 6e450e51f7ac86fed7e268aefbdad038ba9e9708bfee424798d751fcf4e86a54 |
| [出版 V2 声明](../records/review_k3_second_tangent_publication_v2_r23.json) | 6,746 | 73fbd177948f75f429aee3622e027baf1a21136b09d7d27d314dcf12fcc1440a |
| [Independent023 审核](review_k3_competing_fibre_valuations_r23.md) | 35,632 | 1787124520cef18649bf07af228322521b65c36c11975800efcb36712dbd7424 |
| [Independent023 声明](../records/review_k3_competing_fibre_valuations_r23.json) | 4,301 | 47e673759c166fccfdc1fa9931fcbe25eace3cb60d823582ad3fff521c0c64ac |
| [Independent023 复算](k3_competing_valuations_recompute_r23.py) | 4,807 | 0bf06bd179af7566dd1df8ee7e2ba6f3a9b8e98ccdbeba200f533eccff555cea |

四维输入的审查人和本轮九维新稿的作者各异。两份 K3 数学审查针对各自冻结，两个出版比较各有单独的实际决定。任意维复射影 klt 数值 Calabi–Yau 对的绝对及相对普通 MKC-ULTIMATE A+B+C、实际自同构和伪自同构的忠实数值作用、未标记极小模型与收缩有限性，以及 effective/rational-hull、非 \(\mathbb Q\) 因子化和非连通纤维表述间的桥梁，均继续 OPEN。
