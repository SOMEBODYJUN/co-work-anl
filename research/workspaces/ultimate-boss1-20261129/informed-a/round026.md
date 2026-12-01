# Informed-a 第 026 轮回执

研究员 /root/mkc_ordinary_high_point_audit_horizontal_conductor_r26，Boss1，RUN ultimate-boss1-20261129。本轮完成一次新数学工作和同轮不同作者承重审查，合计一个研究轮次。原日志 56,373 字节，SHA-256 1616842fc629f8578bf733da00d2550ae41ce7081f07d9aab7a5adf6e9e02146。前轮回执 13,448 字节，SHA-256 8f2ec319aec7fe7756afebfe819c2b6cac19f007dbd566ba1554925fc9a974df。新源及本轮审查均未改变旧稿。

## 原四维上的分裂双曲面强制垂直

[新数学全文](fourfold_double_conductor_hodge_residues_r26.md) 为 32,677 字节，SHA-256 bf1077bf601c70c533a497cf40d6dd34e78226754835441c38a3100604f3665f。工作于复射影 \(\mathbb Q\)-因子化终端四维 \(X\)，\(K_X\sim0,\rho(X)=2\)。给定原 nef Cartier \(P\)，\(\nu_X(P)=2\)，以及已经存在的 nef Cartier 素除子 \(T\equiv\lambda P,\lambda>0\)。假定 \(T\) 沿 \(X_{\rm sm}\) 内一个光滑连通曲面 \(Z\) 处处仅有横截普通双支，其余处光滑或原对在该处 plt。原归一化的两支若分裂，则 \(T\) 半丰、像为曲面且 \(n_X(P)=2\)。不需要 \(H^1(X,\mathcal O_X)=0\)。前轮阈值源在派工时待其他作者另审，本轮对使用的普通双支结论重新给出证明。

在原中心的 blowup \(g:Y\to X\) 上，严格变换 \(T'\to T\) 是有限归一化，\(g^*T=T'+2E\)，\(H=g^*(K_X+T)=K_Y+T'+E\)。\(L=H|_{T'}=K_{T'}+Z_1+Z_2\) 是 nef 的三维 lc 伴随。用从原 \(X\) 同一个很充足 \(J\) 拉回的 \(A\) 得 \(L^2A=T^3J=0,\ LA^2=T^2J^2>0\)，故其半丰映射 \(f:T'\to B\) 到曲线。原二次方程的两条零线给 \(M_i=N_{Z_i/T'}\)， \(M_1\otimes M_2=\mathcal O_X(T)|_Z=K_Z\)。在一项沿两支均是同构的解消上，以同一个 \(J\) 切光滑整曲面 \(S\)，并分别记 \(C_i=S\cap Z_i\)。解消后用的是 nef 且无基点的拉回。\(L_S^2=0\)，且它与同一拉回极化之交为 \(LA^2>0\)。因为 \(C_i\) 均对应 \(J|_Z\) 切出的同一曲线，\(L_S(C_1-C_2)=0\)。Hodge 指标给 \((C_1-C_2)^2\le0\)。另一方面，两曲线不交，自交度数分别是 \(M_iJ|_Z\)，故其差平方恰为 \(K_ZJ|_Z=L_SC_1\ge0\)。水平情形要求严格正，遂排除。解消例外集不碰两条 conductor，故此处没有遗漏的自交修正。

两分支垂直时，scheme fibre \(m_iZ_i+R_i\) 有 \(m_i M_i=-R_i|_{Z_i}\)；共同 ample 测试迫使这两个有效剩余均为零，连通性再给 \(R_i=0\) 和 \(M_i\) 挠。于是 \(H-\delta E\) 对充分小的正有理 \(\delta\) 在 \(T'\) 只损失两项基曲线度数，在 \(E\) 是数值零水平项加 nef 相对 \(\mathcal O(1)\)。其他曲线测试有效代表 \(T'+(2-\delta)E\)。单 floor plt 延拓在 \(Y\) 造出两截面，乘例外典范截面后回到原 \(X\) 的同一 \(mT\)。取得正 Iitaka 维数后才用 Fujino 四维定理。多个互不相交的光滑分裂双曲面可同时处理。

## 一次留数、对照及非分裂新结论

双点的实际映射是两次普通留数运至同一个 \(Z\) 后之和。局部生成元的两值是 \(dx/x\wedge\beta,-dy/y\wedge\beta\)。对保留分裂和原同构的抽象光滑水平归一化，先不施加四维法线乘积：同一 \(K_Z\) 的 Stein 曲线 \(B_0\) 给两个有限 \(h_i:B_0\to B\)。一般 \(F\) 的对数典范为挠，剖面有 \(\deg h_1+\deg h_2\ge2\) 个椭圆曲线。若 \(F\) 有理，留数序列给至少两截面，与数值零至多一截面矛盾。非有理 ruled \(F\) 的基必为椭圆曲线，而每个截面在一般 ruling 线上的度数之和必须是二。故 \(h_i\) 各为同构，两条椭圆曲线各是一次截面，其中任一截面即检出挠线为平凡。ruling 给两支间实际自同构 \(\theta\)，限制 \(H^2(\mathcal O_{T'})\) 为 \((v,\theta^*v)\)。其 Serre 对偶精确给留数对 \((\alpha,-\theta^*\alpha)\)，所以一次留数和为 \(1-\theta^*\)，核是 \(H^0(K_Z)^{\theta^*}\)。对原四维施加法线关系后，水平模型已由 Hodge 排除。

射影二边形乘积的自由有限商确实实现两个留数的符号。在 \(Z=Q\times B\) 上，恒等与 \((-1)_Q\) 粘合分别给核维数 \(g(B)\) 和零。取椭圆平移与超椭圆对合 对 \(Q\times C_g\) 的自由商作 \(Z\)，则 \(K_Z\) 仍半丰、数值维数一，但整个一次正规化源为零。三个模型的两条法线都平凡，不能满足原水平四维所需的正 \(K_Z\) 关系。高次截面并不自动使原 \(H^1(X,(m-1)T)\) 消失。

对连通非分裂导子 \(\pi:D\to Z\)，它为 étale 双覆盖，\(M=N_{D/T'}\)。在 \(D\) 上两零线分别为 \(M,\iota^*M\)，乘积为 \(\pi^*\mathcal O_X(T)|_Z=K_D\)。在 \(Z\) 上方程线和 \(\det N\) 可相差定序覆盖的二挠符号线。若 \(D\) 垂直，以同一 \(\pi^*J|_Z\) 测试后证明它是一个 scheme fibre 的全部支撑且 \(M\) 挠；再将 \(N^\vee\) 拉至 étale 覆盖即可检验 nef。这给原 \(X\) 的同样半丰结论。

若 \(D\) 水平且一般曲面纤维光滑，其 Stein 分解 \(D\xrightarrow{u}B'\xrightarrow{h}B\) 的次数至多二。二次 \(h\) 无分歧时，\(T'\times_BB'\) 中两升支不交，各自法线均为原 \(M\)。原 Hodge 测试要求 \(2M\pi^*J|_Z\le0\)，与正 \(K_D\pi^*J|_Z\) 矛盾。二次 \(h\) 有分歧时，若 \(f\) 在分歧值上沿 \(D\) 光滑且 \(u\) 在分歧点上光滑，坐标中 \(x=s^2-t^2\)，两升支为 \(s=\pm t\)，交为约化 \((s,t)\)，再切一般共同 \(J\)。设 \(e=(u^*R_h)\pi^*J|_Z\)，两自交各为 \(M\pi^*J|_Z-e\)，互交为 \(e\)。解消在这两支附近同构；Hodge 得 \(\deg h^*A_B\le4\deg R_h\)，其中 \(L\sim_{\mathbb Q}f^*A_B\)。

再取 Stein 度一，一般 \(F\) 椭圆 ruled，\(D|_F\) 是连通椭圆二截面。它在 ruling 基上的二覆盖 étale；留数连接图对偶于非零 isogeny 的 \(H^1(\mathcal O)\) 拉回，所以实际 \(L|_F\) 是非平凡二挠。若 \(K_D=u^*M_B\) 是原线束拉回，\(\mathcal U=L-f^*M_B\) 在 \(D\) 上平凡，某次幂从 \(B\) 拉回。\(u\) 有连通纤维使该幂全局平凡。\(\mathcal U\) 的非平凡循环 étale 覆盖在 \(D\) 上完全分裂，再获上述 Hodge 矛盾。更精确地，选 \(K_D\) 的实际有理微分，其除子为 \(\sum q_bu^*b\)。记 \(m_D(b),m_{T'}(b)\) 为两映射的 scheme fibre 重数的最大公因子，则前者可被后者整除。必有一处 \(m_D(b)q_b\in\mathbb Z\) 但 \(m_{T'}(b)q_b\notin\mathbb Z\)。否则 \(L-\sum q_b f^*b\) 是沿 \(D\) Cartier 的整 Weil 挠类，限制于 \(D\) 平凡而在一般 \(F\) 非平凡。取其准确阶的 Kummer 正规覆盖，在 \(D\) 附近由单位开根为 étale，在 \(D\) 上分裂，仍然矛盾。此处不要求远离 \(D\) 的 fibre 分量全局 Cartier。特别排除了 \(u\) 无多重纤维或两处 scheme fibre 指标处处相同的实际原模型。

[新源独立有限检验](fourfold_double_conductor_checks_r26.py) 为 3,851 字节，SHA-256 eaedf2545bd0c71cfd18c1d93fafd6785c30a9be2f2c392c35daaa0b3f2f0a35，标准输出 382 字节，SHA-256 55d7be084477933d088864ee9bee3931df56c8316e0d20c9106b08ce4caf47ae。[七项重放](round026_mathematical_replays.json) 为 11,517 字节，SHA-256 6bdeddfefb851a72c68f17dbdc04b228bfa6e8192be3dd0ac34430604d47210e。新证明须另由不同数学作者阅读全文并复核。

## 普通高重点冻结源的不同作者审查

[完整承重报告](review_ordinary_high_point_exclusion_r26.md) 为 37,495 字节，SHA-256 a9a6a2c8daa5b44d7678ce252199a672334e73b6e6031accc0c05bc4df531260。[准确审查声明](review_ordinary_high_point_exclusion_r26.json) 为 8,997 字节，SHA-256 4f389ab44ee3de54be73d3e600826086dec703c1edc3e1902bcbfeeb00755ea6，语义 SHA-256 45242c22dbc99d93e4e6ac182ee54b3304eae7ec1154b4000677643ba8f335a7。与两个作者均不同，裁决通过 MKC-ANTICANONICAL-PENCIL-ORDINARY-HIGH-POINT-EXCLUSION-V1-REV1，修订 986ab12ec6f48ebcee9c5fc2f1a029376b5b0000bf279637a60585a2d583c937，raw 1ea23c0e0338af48199d8ca1ad3f419e9ddb341489abd19d4583aabd1446911a。第一件逐字等于 50,176 字节原稿，SHA-256 8d5caa3703ad813e7455f392d401f3403fe04ef1b888058ed683d5f1f34d8b57，33 件共 516,839 字节。此轮不另收一次审查轮数。

固定原绝对实边界秩二 klt 复射影四维、实际光滑小标记上 Iitaka 维一的反典范系统。其两个实际无共同素分量截面的 normal integral scheme 基面不可能恰有一个 \(r\ge4\) 的普通重点且其他处光滑，普通性指射影化的平面切锥光滑。图的 Rees 关系、例外直线的 Stein 截面、完整二元环及同一个很一般实际成员的全部内在截面均重新推导。三维负程序使有效总拉回真正例外，逐余数类的固定 ample 扭曲线性界给四维正确的 \(\kappa_\sigma=1\)。原标记上的数值零 real 对、分块有理近似和上调有理 klt 边界取得有限 negative small 程序。它第一次在源 flipping locus 遇到仍双有理的原基面泛点，此时才用负收缩的覆盖有理曲线证明其解消 \(S\) uniruled。光滑三维负极端收缩的五种类型及 \(m\) 的 Cartier 整除性给原成员 \(K_P\sim0,\ m=1\)。

对 \(M=\operatorname{Bl}_oP,\ T_{\mathrm{red}}=S\cup E\)，先从真实态射 \(\mathcal O_Z\to R(\rho_T)_*\mathcal O_{T_{\mathrm{red}}}\) 的对偶求 trace：正典模的直接像正是 \(\mathfrak m^{r-3}_{Z,o}\omega_Z\)，非例外开集的恒等和目标无挠固定自然包含及标量。有限模 \(J_r^\vee[-1]\) 的黏接映射对偶于真正的 jet 商，长度 \(\binom{r-1}3\)，\(r\ge5\) 时保留非平凡最大理想作用。原 Cartier 连接图的对偶满射、反全纯二形式在 \(S,E\) 上分别恒零，以及交曲线移位项上的实际零分量，一同给 \(H^2(\mathcal O_{T_{\mathrm{red}}})=0\)。SNC、正亏格 ruling 和 Riemann–Hurwitz 强迫例外 \(C\) 同构于 ruling 基，推出 \(H^1(\mathcal O_{T_{\mathrm{red}}})=0\)，全局 jet 商恰同构。原光滑 \(P\) 的向量场给 \(v(F)\bmod F\)，阶 \(\ge r-1\)，故落进无全局截面的 trace 理想。其流固定唯一奇点，Ricci-flat Bochner 在光滑 \(P\) 上迫使场为零，与原 Cartier 连接图给出的正亏格矛盾。此第一映射证明只需 \(h^0(P,Z)=1\)。四重点另由二次 Cartier 图得到 \(q(P)\ge2\)，而正规导数单射给 \(q(P)\le1\)。两种射影对照均复算，包括实际反典范无截面但另一线束有完整二元环的卷展，以及大 \(\mathbb P^2\times\mathbb P^2\) 上两种负例外阈值的正确取等。

[独立高重点复算](ordinary_high_point_independent_checks_r26.py) 为 3,937 字节，SHA-256 38a6a10e1707ace3aaab4064f48ef5ddddc96a84dd062df61ec35eb1687cec5d。输出 479 字节，SHA-256 bd5d1df9e9c8176613b38805feff79089bef6b7d768a155a1de657a2111203c1。没有将原作者重放或有限次数检验表述为一般证明。

**下一项原模型工作。** 在连通水平、Stein 度一、真实单一椭圆二截面情形，固定满足 \(m_{T'}(b)q_b\notin\mathbb Z\) 的一个特殊 fibre。构造允许该分数系数的正规循环覆盖，解出经过导子的分歧、其在一个横截曲面上两升支的接触阶与例外修正，再和必要的 \(K_DJ_D>0\) 精确比较。一次留数、特殊 fibre ramification 或本轮普通重点排除均没有建立未限制的任意维绝对和相对 ordinary A+B+C、实际群作用与未标记有限性。
