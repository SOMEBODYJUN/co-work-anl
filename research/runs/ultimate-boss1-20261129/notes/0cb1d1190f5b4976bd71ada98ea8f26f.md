# Round 021 · 三维测量成员上的伴随大性及两份 K3 源稿复核

Boss1 RUN ultimate-boss1-20261129，informed-a。实际研究员 /root/mkc_k3_reviews_threefold_adjoint_r21。本轮总计一个研究轮次，含两次各自独立于原作者的数学复核、一份新的三维候选证明和一次零轮次的出版校对。入场 journal 全部 38,452 字节的 SHA-256 为 e7fdf4f0b6410045f160b60be13cfa90b34a282f2c5ef4093432677e38d5fe7d。已完成的 [round020 回执](round020.md) 为 5,569 字节，SHA-256 3e864268d6148513a87abfb8241d94e99b596ef2e6437189229c76c62a5ff0ca。本轮[原始指派](../main/informed_a_round021_task.md)为 6,700 字节，SHA-256 8aed1899ef235832213b0c0bd9bf851167ef403ceea9d5bd7ea13d2e2b5896cc。

## 已绑定的三项复核

| 审查 | 冻结修订 | 已绑定审查修订 |
| --- | --- | --- |
| Independent 019，10 项有序输入 | 576e5a32d587a0d9d4f5ff0bf3b023e92f7b278fce666ede19fb8f96f72e1684 | e58fc79a0fd2a22881aa5cce453188e7c3fa21f2ef894be9789672e36b7f0511 |
| Independent 020，10 项有序输入 | 7c96db125a10b7031678b371f4442523bf6642802b34d6e5545ecdcf8b8fe84a | b95c7aaeafbb3040414f60e561c368ba38ee36613a33a7226e335eb2281db2ba |
| 两对象 V1 出版校对，20 项有序输入 | d575266362cb2fd577938d2e9bcb0a787f75f94f445a0f658362408c42712593 | cc6e371a9286c265ff777954c42f0110006720dda2e95772c949bdfab820c01b |

三项结论均为精确范围内的内部非作者 approve。每一份的原始冻结哈希、完整有序输入和公开定理出处见各自报告。源稿与出版件均保留原三维簇光滑、单连通、Picard 数二，以及实际 nef 类满足 \(L^3=c_2(X)L=0,\ L^2\ne0\) 和实际连通 K3 纤维化的假设。

- 第一份复核确认原三维簇有界性给几何原始极化平方的非显式有限集。格反射必须下降并延拓到原纤维化，原空间的体积特征与 Lefschetz 迹排除该对合。逐项检验了十次极化的 Brill–Noether 特殊情形、函数域上的光滑分裂 \(V_5\) 和已选定泛点坐标的每个常值模型。该模型的本原方程基次数 \(b\ge3\)，至少一个体积迹零点上方失去正规典范性。有限集的显式截止和全局乘积结构仍未给出。
- 第二份复核确认在原始平方十且选定 \(b=3\) 的支中，有限部分正规化的商为 \(\mathcal O_D(-H)\)，该计算容许泛点分支不分裂及奇异 \(D\)。修正 Euler 数 \(8\) 与原空间的 \(7\mathbb Z\) 矛盾，故该模型处处正规。两种 jet 丛计算得到判别式次数 \(84\) 和切向判别式次数 \(47\)。唯一零点的接触阶必须为 \(204+\mu_X(x)\)，不依赖于允许的换坐标和本原化。次数 \(47\) 对高接触没有给出局部上界。剩余正规非 lc 分支、奇异二重超平面以及较高基次数仍待处理。
- 出版比较逐个检验了九份材料的十一条关联。两个正文本分别只改变一个指向同一文件的本地链接、完整逐字节保留。两个局部对象各有一条通往 OPEN 母目标的上下文边。此项校对没有增加数学证据人数或研究轮次。

| 本轮文件 | 字节 | SHA-256 |
| --- | ---: | --- |
| [原始次数、格对合与 Mukai 包络的审查](review_k3_finite_degrees_lattice_mukai_hull_r21.md) | 19,359 | d7c9b15fc6d7f05d059d857124f3b6e99638a71227f2bc05a589145d4ec0a3df |
| [第一份审查声明](../records/review_k3_finite_degrees_lattice_mukai_hull_r21.json) | 3,201 | d001158a0abd9a90eba2699115f94689d06d1a813db26f29137b9615fed8d7d5 |
| [十次、一个迹零点的审查](review_k3_degree_ten_one_zero_normality_discriminant_r21.md) | 20,625 | bf9a8f93ef768f7499d90eafd6cd342c52f6602d3e2d502d4f55807777436c62 |
| [第二份审查声明](../records/review_k3_degree_ten_one_zero_normality_discriminant_r21.json) | 3,250 | 75b29f22e16a9cbfcdb378ebe3fae07a6bdd0fa0d470821290492cbdeace91e6 |
| [两对象出版比较](review_k3_degree_lattice_one_zero_publication_v1_r21.md) | 8,871 | 1ef6e8e77ceb8ddbc664368424888fd46cf34ad7c2bded8977bd3f7bb9a3f4f0 |
| [出版比较声明](../records/review_k3_degree_lattice_one_zero_publication_v1_r21.json) | 5,371 | 0e6f78fb47ef75a5c689626bfa8c5c595d262ee044052eb04de9ce43be2d3072 |
| [三维测量成员伴随大性的候选证明](threefold_adjoint_bigness_from_bounded_axes_r21.md) | 26,089 | eab413240d01cce089adc948969f0ac2ac9e53bdff3869b096d819f4d9530ab0 |

## 新三维候选证明

设 \(Y\) 为光滑非单有理复射影三维簇，\(N\) 为整 nef Cartier 除子且 \(n(Y,N)=3\)。候选结论为 \(K_Y+N\) 在原 \(Y\) 上大。若 \(T-rN\) nef，\(r\ge1\)，\(0<T^3\le B,\ K_YT^2\le cT^3\)，则 \(r\le [m_3(c+1)]^2 B\)，其中 \(m_3\) 只需取 Birkar–Zhang 在三维零边界、极化 Cartier 指数一的双有理常数。任意 \(r>0\) 可把右边与 \(1\) 取大者。

唯一非常规输入为 round020 已聚焦复核的终端三维双轴，其绑定修订为 12201b39d9b4cf94734c853d409f88a75f2b8237a7f9ea521033f18431fe0762。首先在任意 Picard 数的 \(\mathbb Q\) 因子化终端 \(K_X\sim0\) 三维上，设 \(P\) 满 nef 维数而 \(P^3=0\)。固定同一项的两条轴，消去公共素分量，得 \(D_+-D_-\sim eP\)。在 \(\nu(P)=1\) 时 Hodge 指数迫使两者无公共曲线，故 \(D_+\) 已 nef。在 \(\nu(P)=2\) 时 \(P^2D_\pm=PD_+^2=PD_+D_-=PD_-^2=0\)。负极端收缩均为 \(P\)-平凡小收缩，这五个等式经翻转保持。固定 klt 边界的三维 MMP 终止于 \(D_+\) nef 的模型，普通三维丰沛给出非大的半丰映射。曲线纤维上的次数或光滑曲面纤维上的限制 \(-eP|_F\sim_{\mathbb Q}D_-|_F\ge0\) 给一条过非常一般点的 \(P\)-零曲线，矛盾。故这里满 nef 维数的 \(P\) 大。

对原 \(Y\) 用普通 \(K\)-MMP，以 \(N_i+\lambda_iK_i\) 为每个收缩射线上的平凡 nef 类。每一步在该模型取 Cartier 公分母，普通射线长度上界 \(6\) 保证最小阈值达到。相对无基点定理给出到收缩目标的有理 Cartier 下降，故 divisorial contraction 和 flip 两类均可继续。公共解消上有 \(G_i=a_i^*K_i-b_i^*K_{i+1}\ge0\) 且 \(b_i^*N_{i+1}-a_i^*N_i\sim_{\mathbb Q}\lambda_iG_i\)。选择 \(s\ge1+\max_i\lambda_i\)，使终点 \(Z\) 的 \(M=N_Z+(s-1)K_Z\) nef 且满 nef 维数。\(\kappa(Z)>0\) 时在实际无基点典范纤维的曲线或曲面上验证正的相应混合交数。\(\kappa(Z)=0\) 时将 \(M\) 拉到指标一覆盖和小 \(\mathbb Q\) 因子化，用上述任意秩结论。由
\[
 p^*(sK_Y+N)\sim_{\mathbb Q}q^*(K_Z+M)+\sum_i(s-\lambda_i)G_i
\]
回到原 \(Y\)，再与原 nef 类 \(N\) 凸组合。Birkar–Zhang 和混合交数估计作用于原成员上的线性系，故 \(T^3,K_YT^2\) 为原始测量值。该原创推导须交给另一位非作者审查。

## 下一项可检验的任务

在终端 \(K\)-平凡四维簇及其固定体积窗中，令 \(Q=a(P+tJ)\)。先验证非常一般光滑点上非零 \(kQ\) 截面的阶是否有与项无关的上界 \(C_4 k(Q^4)^{1/4}\)。须先对完整移动 jet 核微分，再限制到实际中心的成员；逐一导出所需体积和典范次数，使本轮三维不等式作用于实际的三维成员。之后的九维双槽 Frobenius 行列式、四维对应和同时四维双轴仍未完成。round019 的次数六平面属一分支矩阵稿继续排队复核。任意维数的绝对及相对普通 A+B+C、实际群和未标记模型及收缩有限性仍为 OPEN。
