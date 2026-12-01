# 三维终端模型上的同一多截面与双轴

取复射影 \(\mathbb Q\) 因子化终端三维簇 \(X\)，\(K_X\sim0\)，整 nef Cartier 除子 \(L\) 满足 \(n(X,L)=3,\ L^3=0\)。固定 ample Cartier 除子 \(H\)。令 \(\epsilon=1/256\)，\(t>0\) 有理且趋于零，\(P=r(L+tH)\) 为有理 Cartier 类，\(\epsilon^3/2\le v=P^3\le2\epsilon^3\)。于是 \(r\to\infty\)。在充分靠后的每一项，单槽空间 \(Z_s=\mathbb P_X(\mathcal O\oplus\mathcal O(L))\) 上存在一个不含于任一坐标轴、对 \(X\) 泛有限支配的整三维多截面 \(F\)。它与两个轴的交推至 \(X\)，同时给出
\[
 D_1,D_2\ge0,\qquad D_1-D_2\sim\pm eL,\qquad
 0\le D_iP^2\le56\epsilon^3=7/2097152\quad (i=1,2),
\]
其中 \(D_i\) 为整 Weil 循环，\(e=[\mathbb C(F):\mathbb C(X)]>0\)。该结论容许一侧推下为零。若给定的正体积区间为 \([a,b]\)，取一个固定整数 \(s\ge1\) 使 \(b/s^3\le2\epsilon^3\)。以下构造改用 \(\bar P=P/s\) 并以 \(\alpha=a/s^3\) 替代体积下界。取 \(140\bar q\alpha^2>16^7,\ q=s\bar q\)。实际系统相差固定倍数，原指定 \(P\) 的统一界为 \(56s^2\epsilon^3\)。

## 曲线、曲面与单点阶数

在非常一般点之上的光滑 \(f\) 维测量成员，记 \(N\) 为 \(L\) 的拉回，假设泛有限到其正维像。此时 \(N\) 仍整、nef、满 nef 维数，成员非单有理，\(K\) 伪有效。曲线上 \(K+N\) 的度正。曲面上取光滑极小模型 \(b:Y\to S\)。推前 \(N_S\) nef 且满 nef 维数，因为 \(E_N=b^*N_S-N\ge0\) 为例外除子，与非例外曲线的严格变换交数非负。\(K_S\) nef，Lazić–Peternell 曲面定理给 \(K_S+N_S\) 数值半丰，满 nef 维数使其为大。\(E_K=K_Y-b^*K_S\) 在每个例外素除子上系数正。小 \(u>0\) 有 \(E_K-uE_N\ge0\)，故 \(K_Y+N=b^*(K_S+uN_S)+(E_K-uE_N)+(1-u)N\) 在实际成员上大。

若 \(K_Y+N\) 大，测量类 \(T\) 满足 \(T-rN\) nef、\(0<T^f\le B\)、\(K_YT^{f-1}\le cT^f\)，则 \(r\le[m_f(c+1)]^{f-1}B\)。Birkar–Zhang 在极化 Cartier 指数一给 \(|m_f(K_Y+N)|\) 双有理。其自由部分 \(M\) 满足 \(MT^{f-1}\le m_f(c+1)T^f\)。混合交数的对数凹性给 \(TM^{f-1}\le[m_f(c+1)]^{f-1}T^f\)。切过非常一般点的像，至少一条曲线分量的 \(N\) 度为正整数。这给出所需不等式，称为曲线检验。 [Birkar–Zhang, Theorem 1.3](https://arxiv.org/pdf/1410.0938) · [Lazić–Peternell, Corollary C](https://arxiv.org/pdf/1808.00438)

光滑一般基点处，非零 \(kP\) 截面的阶至多 \(4k\rho,\ \rho=v^{1/3}\)。否则在违反项上取可除倍数，对四个相邻 jet 水平 \(3\rho/2+2i\rho/3\ (0\le i\le3)\) 比较完整核。最低核若孤立，局部参数理想的重数给 \(1\le v/(3\rho/2)^3\)，矛盾。对正维基分量升链，两个相邻水平的分量相同。先对标记点参数微分较高核，阶数小于 \(\lceil k\delta/2\rceil\) 的每个导数仍在较低核。在基分量的关联族对空间投影为浸没处，参数横坐标给出其法向坐标，故有普通理想幂包含。然后才限制到一般参数及对实际像的一般纤维。取 \(f=1,2\)，由局部重数及泛点次伴随分别得 \(T^f\le(3/\rho)^{3-f}v,\ K_{Y}T^{f-1}\le3(3-f)T^f/\rho\)，其中 \(T=P|_Y\)。曲线检验矛盾。次伴随只需对中心泛点处 lc；dlt 吹起后取最小覆盖层，作 Stein 分解并对有限覆盖推回典范循环。原基底判别项有效、模部分 b-nef，给实际解消上的不等式。 [九月原稿，common-tools](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Log-abundance-in-characteristic-zero-September-24-2026/build/sections/common-tools.tex)

## 双槽行列式和移动分量

用商线丛约定，在 \(Z=\mathbb P_{X^2}(\mathcal O(L)_1\oplus\mathcal O(L)_2)\) 记 \(\xi=\mathcal O(1)\)，\(R=P_1+P_2+q\xi\)，槽纤维上 \(R_s=P+q\xi\)。以 \(m=P^2L\le v/r,\ z=PL^2\le v/r^2\) 展开
\[
 R^7=140qv^2+420q^2vm+280q^3vz+210q^3m^2+210q^4mz+42q^5z^2,\quad R_s^4=4qv+6q^2m+4q^3z.
\]
先取 \(q>16^7/(35\epsilon^6)\)，再取 \(r>q+1\)。于是 \(16^7<R^7\le5208q\epsilon^6,\ R_s^4\le28q\epsilon^3\)。奇异底空间的 jet 在平滑开集测量；需因子化时分别在双槽和纤维取小 crepant \(\mathbb Q\) 因子化，平滑开集上是同构，公共解消与投影公式保留测量。

固定一个 \(t\)。若有开环面点的 Seshadri 常数大于 8，取一个 \(k_0\) 的有限截面生成到 \(8k_0\) 阶的普通 jet。在 \(w:W\to X\) 上写 \(D=w^*P,\ S=w^*L,\ K_W=E\ge0\)，\(ED^2=0\)。取邻近 \(D\) 的 ample 有理 \(A\) 使 \(A^3\le(2\epsilon)^3,\ K_WA^2\le2A^3/r,\ (2D+qS)A^2\le4A^3\)；普通 cotangent 最小斜率非负的充分一般完全交曲线给固定旗标。独立选另一个标量良点 \(x\)。因 \(w_*\mathcal O(jE)=\mathcal O_X\)，\(2D+E\) 的可除截面在 \(x\) 的单位阶小于 \(16\epsilon\)。吹起 \(x\) 得 \(\pi:\widehat W\to W\)，例外 \(J\)。类 \(\pi^*(2D+E)-40\epsilon J\) 不伪有效，BDPP 给一个具体强可动完整交曲线类 \(\gamma\)，使对 \(0\le\lambda\le q\)
\[
 \pi^*(D+K_W/2+\lambda S)\gamma\le40\epsilon J\gamma,\quad J\gamma>0 .
\]

把这一个 \(t\) 的旗标、普通 HN 数据、\(\gamma\)、有限余数补充截面和 jet 小行列式一起摊开。取任意充分大好特征 \(p\)，令 \(u=\lfloor p/k_0\rfloor,\ B_p=k_0uD+T_0\)。\(u\) 个 jet 生成元的乘积加固定余数截面生成七维 Frobenius jet，最高总次数 \(7(p-1)\le8k_0u\)。投影局部自由基 \(1,z,\ldots,z^{p-1}\) 的常数项，留下恰好 \(p\) 的倍数权重，给两个三维底的 Frobenius 截面乘积矩阵泛秩 \(M=p^6\)。沿 Frobenius 对角，各列来自同一线丛；其理想幂滤过的商是 \((2B_p+pqS)\otimes A_j(\Omega_W^1)\)，\(A_j\) 为截断对称次幂。互补单项式配对到 \((\det\Omega_W^1)^{p-1}\)。Langer 对旗标曲线上普通 HN 的极限斜率估计给 \(\mu_{\max}(A_j)\le(p-1)K_W C+O(1)\)，余项对 \(j,p\) 一致。对每个 \(p,i\) 先令曲线 Frobenius 拉回阶趋于无穷获得张量幂斜率界，再令 \(p\) 变。旗标限制给全部滤过商总截面数 \(\le M(7^3 A^3+O(1/p))<M/4\)。

取 \(M\) 个独立实际列形成行列式。每槽除以 \(M\) 的第一陈类为 \(D+K_W/2+\lambda_iS+O(1/p)\)，\(0\le\lambda_i\le q\)，误差来自有限固定列表。用 \(\gamma\) 检验零除子的严格变换并在两槽取按阶适配的基，同一个非零行列式在独立标量点 \((x',x')\) 的阶至多 \(M(80\epsilon+O(1/p))\)。对角秩小于 \(M/4\) 又给阶至少 \(3M/4\)，与 \(80\epsilon=5/16\) 矛盾。没有跨 \(t\) 传递任何正特征数据。 [十月原稿，完整有限数据证明](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Numerical-Semiampleness-of-Nef-Adjoint-Divisors-October-3-2026/build/sections/frobenius.tex)

所有良点的 Seshadri 常数遂至多 8；取水平 9 至 16，由体积保证各完整核非零，低度过点曲线给最低水平的正维基分量。按前述次序微分和切纤维。全分量 \(V^f\) 有 \(R^f[V]\le2^{7-f}R^7,\ K_{V^*}R^{f-1}\le2(7-f)R^f[V]\)。一般槽纤维分量 \(F^h,\ 1\le h\le3\) 有 \(R_s^h[F]\le2^{4-h}R_s^4\) 和 \(K_{F^*}R_s^{h-1}\le(K_{Z_s}+2(4-h)R_s)|_F R_s^{h-1}\)。泛有限到对槽曲线或曲面的分量由曲线检验排除。满 \(\mathbb P^1\) 在一点上方时其度 \(q\le8R_s^4<q\) 不可能；在曲线或曲面上方时拉回相对典范，\(-2\xi+L\) 与环境相对项抵消。设基底维数 \(w\)；有 \((w+1)qT^w\le R_s^{w+1}[F]\le(2^{w+1}-1)qT^w\)，而基底典范的最低项为 \(wqK T^{w-1}\)，其余非负。原基底成员再次满足曲线检验。若一个槽有四维纤维，对槽有已处理的一至三维纤维。投影都泛有限且全分量维数小于三亦由曲线检验排除。

## 从测量对应到同一多截面

余下的非目标分量是同时支配两槽的三维对应。记其光滑解消上 \(T=R|_{V^*},\ B=16R^7\)。\(T^3\le B,\ KT^2\le8T^3,\ d_iv\le T^3\)。雅可比除子中映至分歧面的素因子 \(E_J\) 推下为 \(mJ,\ m\ge1\)，因而 \(0<JP^2\le mJP^2=E_Jg_i^*P^2\le KT^2\le8B\)。泛点次伴随及 Hodge 指数给 \(K_{J^*}P\le J^2P\le (JP^2)^2/v\)。若这些分歧面扫过 \(X\)，在实际成员上曲线检验矛盾。在此同一个 \(t\) 的相对有限型族去掉不扫动的分歧像和奇点。纯性给共同开集上的有限 étale 覆盖；该开集的基本群有限生成，而两次数有界，所以正规覆盖只有有限对。

固定一对覆盖 \(c_i:T_i\to X\)。令 \(U_a\) 为原对应的光滑测量成员，参数化所有三元组 \((a,h_1,h_2)\)，其中 \(h_i:U_a\to T_i,\ c_i h_i=g_{i,a}\)。用相对图的 Hilbert 概形和图落在纤维积中的闭条件，得到可数多个有限型层。每个已测量成员的 Stein 分解给一组这样的实际提升，其两映射由次数相等都是双有理。原双槽关联支配，经不可数性，有一个实际覆盖对的一个层的图支配 \(T_1\times T_2\)。Hanamura 在非单有理情形的正则化把这族的一个陪集移到光滑模型上正则作用的阿贝尔簇。一般点的轨道在该模型中稠密且闭，故模型双有理于阿贝尔簇。

回取上述对的一项**实际测量成员**，再解消至阿贝尔模型 \(p:Y\to A_0\)。原 \(T^3,KT^2\) 在更高解消不变。\(N\) 原样拉回，仍整、nef、满 nef 维数。\(N_A=p_*N\) 伪有效，平移给 nef。其不大将使整数半正 Hermitian 形式的有理核定义正维阿贝尔子簇。一般陪集与例外像相交余维至少二，其中过非常一般点的曲线可避开例外像，提升为 \(N\)-零曲线，矛盾。于是 \(N_A\) 大。\(p^*N_A-N=E_N\ge0\) 例外，而 \(K_Y=E_A\) 在每个例外素除子有正系数。小 \(u>0\) 使 \(K_Y+N\sim_{\mathbb Q}up^*N_A+(E_A-uE_N)+(1-u)N\) 大。三维曲线检验用回同一测量 \(T\)，给统一 \(r\le[9m_3]^2 B\)，排除最终对应。 [十月原稿，geometry](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Numerical-Semiampleness-of-Nef-Adjoint-Divisors-October-3-2026/build/sections/geometry.tex) · [Hanamura](https://doi.org/10.1007/BF01394338) · [Blanc，定理 3.8–3.9](https://libra.unine.ch/server/api/core/bitstreams/7dc4c3a9-a46c-479f-af9c-de9d71b18e4c/content)

故充分靠后总有一槽三维纤维分量泛有限支配另一 \(X\)，即所需整 \(F\)。在 \(F\) 的正规化上限制两个轴截面；其比值推前取函数域范数，得 \(D_1-D_2\sim\pm eL\)。由于 \(R_s-P,\ R_s-qS_i\) 均 nef，对每个实际交循环分别有
\[
 qD_iP^2\le q S_i[F]R_s^2\le R_s^3[F]\le2R_s^4\le56q\epsilon^3 .
\]
两侧共用原同一 \(P,F\)。证明在取轴的这一步结束。

本稿为 Boss1 informed-a 第 020 轮独立重建的可分发数学短稿。详细审查稿保存原冻结版本、逐项来源、全套量词与计算；紧凑稿与详细稿为同一位作者，内部证据计为一份。[详细审查，§§1–6](review_threefold_bounded_signed_axes_r20.md)
