# Round 024 · 五维实际槽的重数、四维共同多截面与反典范铅笔的奇异中心

Boss1，RUN ultimate-boss1-20261129，informed-a。实际研究员 /root/mkc_a2_klt_audit_fivefold_slots_r24。完成一个新的数学研究轮次。在原模型上建立两个有效整系数除子的同一多截面候选，同时完成不同作者的 \(A_2\)/一般 klt 概形中心承重审查。出版版本的复制与量词核对计零轮次。

入场[日志](journal.md)的完整 47,304 字节 SHA-256 f3b655728c229ec3d73840e705492ac00ba8f444dd0b5d9c8c14bc8c21d8eaed。[上一轮回执](round023.md) 14,641 字节，SHA-256 2e8e4f81cd6f5dae4fc9a136080d613ad13dad1fc63c32223df8c24d4d5f98fe。[本轮任务](../main/informed_a_round024_task.md) 7,419 字节，SHA-256 206188d800ca703b4bd9ed1f714341f74165b2f80f81ded19055d2d0fea7d3ed；dispatch event 2c38b73afc294ffc90718f18255a79de。原任务、术语与表述精度、完整 packet、该线完整入场日志、前轮回执和指定冻结字节供本轮使用。全部任意维绝对及相对普通 MKC-ULTIMATE A+B+C 的实际群以及未标记模型/收缩有限性仍 OPEN。

## 每个充分晚的同一有理项上取得共同的有效双轴

[新候选正文](fivefold_slot_multiplicity_and_fourfold_signed_axes_r24.md) 43,711 字节，SHA-256 f3439bbfbd80d8e55a14ac2980315038649090c4f6ae8cfb5aa11fed2e2581a1。[独立可运行的精确检验程序](fivefold_slot_multiplicity_checks_r24.py) 7,127 字节，SHA-256 0eac1696ed6c8a2f505c57247a923128dce33f6e02ae8d3dd2302e854f8adf4b。五维截面、四维对应的排除、双轴和末项的数值推论均为本人的新数学候选，须由不同作者对原几何证明全文复核。程序退出 0；stdout 为 565 字节，SHA-256 256ae8f6f472c401d2c9629d7972ab8e742a26d5b193008c2f5af037d925e20e，stderr 为空。 Main 的[独立算术复演记录](../records/fivefold_slot_multiplicity_r24_root_replay.json) 1,313 字节，SHA-256 d6ec4c54dbab3d94371248bd4db6c82ac8d3aab8532dcb7c5572d60c1dcb633d。新稿冻结 MKC-FIVEFOLD-SLOT-MULTIPLICITY-FOURFOLD-SIGNED-AXES-V1-REV1 的语义修订为 385b9197122bba86ef0e9899a46ee12dad011e2a1d0d0eb548cbf9cab16641fc，外层 6,390 字节，原始 SHA-256 385ee2f03d2d9d5c13e85bb190b58d7437edbd6140ac5fb538fdd7626cfbf559；核对其 24 个有序引用共 349,973 字节，状态 candidate。

取正则性条件为整、正规、复射影、\(\mathbb Q\)-因子化终端的四维 \(X\)，\(K_X\sim0\)。在原 \(X\) 上 \(P\) 为整 nef Cartier、\(P^4=0,\ n(P)=4\)，\(J\) 为 ample Cartier，\(\epsilon=1/256\)。假定存在 \(t\downarrow0\) 的尾项，\(Q=a(P+tJ)\) 为正有理 Cartier，\(\epsilon^4/2\le v=Q^4\le2\epsilon^4\)。先取
\[
 q>\frac{2\cdot20^9}{315\epsilon^8},\qquad
 B=53880q\epsilon^8,\qquad S_5=60q\epsilon^4 ,
\]
其中 \(q\) 为固定整数，再取 \(a\ge q\) 且超过正文 (10) 固定有限阈值的同一实际项。该阈值还保留四维标量尾估计 \(a/v^{1/4}>\max\{27,63m_2,48m_3^2\}\) 及 \(a>1\)。先前九维 Frobenius 极限固定该项后才令特征增大。本轮在特征零中取同一项的大整除度 \(k\)。

在 \(S=\mathbb P_X(\mathcal O\oplus\mathcal O(P))\) 上，每个充分晚的项产生一个四维整多截面 \(F\)，其泛点落在两轴补集，且在稠密开上有限支配 \(X\)。在同一 \(F^\nu\) 上分别拉回两个轴，再推到同一 \(X\)，得有效整系数 Weil 除子 \(D_0,D_\infty\)，允许其中之一为零，满足
\[
 D_0-D_\infty\sim eP,\qquad
 e=[\mathbb C(F):\mathbb C(X)]>0,\qquad
        0\le Q^3D_i\le60\epsilon^4=\frac{15}{1073741824}.
\]
每一项的 \(F,e,D_0,D_\infty\) 可变。对任意 \(\nu=\nu(P)\in\{1,2,3\}\)，展开 \(Q^3D_i\)，其 \(P^\nu J^{3-\nu}D_i\) 项前系数按 \(t^{-\nu/4}\) 增长而该交数为非负整数，因此它在两个轴上均为零。若再加 \(\rho(X)=2\)，该非零线性泛函的核恰为 \(\mathbb RP\)，而 \(D_0,D_\infty\) 至少一个非零。由 \(J^3D_i>0\) 及整有理类，可在原终端四维模型上取实际有效 \(\mathbb Q\)-除子 \(G\equiv P\)。

## 完整移动核、实纤维和典范界

固定九维 \(Z=\mathbb P_{X^2}(\mathcal O(P)_1\oplus\mathcal O(P)_2)\)，\(R=Q_1+Q_2+q\xi\)。原九维稿 27,017 字节 SHA-256 a415635522fa7705fbabae3bc159fb02427cabef961b89a96ccae8b265271005，冻结 5827c3e15aa1cc54a48c72998e616ff22a88705329bda555929425c133b27851。该稿已由不同作者 /root/mkc_ninefold_audit_simple_elliptic_r24 [全文审查](../informed-b/review_ninefold_frobenius_determinant_r24.md)通过，绑定 286ce96710f3c2bc3658bf8b2ee077b9b11ad6c8274f7630e091a80c358f5478；审查 23,244 字节、SHA-256 cd6a9381efd990193ae005a96338441934baedc78c832f3cf87dff15548d2d1c，19 件精确原材料共 267,581 字节。前稿允许在上述原条件下使用每个两因子光滑的 torus 点 \(\varepsilon(R;x)\le10\)。不相容的两种行列式阶数只在存在相反假设 \(\varepsilon(R;x)>10\) 的同一点时推出。保留原三维同一多截面双轴绑定 12201b39d9b4cf94734c853d409f88a75f2b8237a7f9ea521033f18431fe0762、同一光滑测量三维成员的伴随大性绑定 b629ec4ce3f0028f99ded5aad95f0e4a9931a7d2bf8919537649cbbc6d6bcea9、四维标量绑定 afe6a7eaf40ecec92da94093a4d19e11a15c9c72f83dbbaf6ba458066ba8668d。

\(R^9>20^9\) 给出全部十个 \(H^0(kR\otimes\mathfrak m_x^{kj})\)，\(11\le j\le20\)，同时非零。经过 \(x\) 的低度曲线迫使最低基底正维。十层选取包含 \(x\) 的嵌套极大分量，在 \(1,\ldots,8\) 的维数中有相邻两层同一不可约分量。扩张泛标记域并扩展整个数据，原关联 \(\Gamma\to Z\) 支配，\(\Gamma_b=V_b\) 是两层的实际基分量。在固定环境坐标、选任何除子之前，对完整高层核微分至 \(k\) 次，仍落在完整低层核。投到环境的原关联在一般点光滑；纯参数法向 Taylor 展开给普通幂 \(I_\Gamma^{H},\ H=k+1\)。把原成员投到它在第 \(i\) 个原因子的实际像，再在光滑开上取实纤维 \(F_i\)，\(h_i=\dim V_b-\dim g_i(V_b)\)。一般点的概形纤维光滑且约化，实五维槽上的限制基理想仍在 \(I_{F_i}^H\)，泛点为 primary（\(h_i<5\)）。其 \(5-h_i\) 个一般参数切割的 Hilbert–Samuel 重数至少 \(H^{5-h_i}\)。求总混合次数时丢弃其它已经固定的有效分量，保留 \(F_i\) 的局部完全交长度，得
\[
  R_s^{h_i}[F_i]\le\left(\frac{k}{k+1}\right)^{5-h_i}R_s^5,\qquad
  R_s=p^*Q+q\xi,\qquad R_s^5\le S_5 .
\]
故实际饱和整条 \(\mathbb P^1\) 将给出 \(q\le16R_s^5\le960q\epsilon^4<q\)。这个较弱的常数已经足够；(11) 的共同双轴从上面的普通理想幂直接得到。

对余维至少二的成员，在它的泛点用 primary 基理想的 log canonical threshold、一般线性组合、最小 dlt 层和有效不同，保留鉴别除子的非负贡献，以及模部分与测量极化的非负配对。余维一时，环境每个余维二点光滑，归一化的 conductor 以有效号出现。小 \(\mathbb Q\)-因子化及成员解消上的例外量用实际的拉回极化投影。截面为完整 \(\mathbb P^1\)-丛、其底维数 \(w=1,2,3\) 时，\(-2\xi+P\) 与环境典范恰好抵消，积分后的三个典范斜率系数为 \(9,7,5\)。结合已经审过的低维伴随界，所有正维真纤维或者是四维共同多截面，或者导致固定的 \(a\) 上界。若两投影的泛纤维皆零，维数至多三的情况也受同样上界排除。只剩 \(d=4\)，此时两个实际映射来自同一四维 \(Y\)，双双支配原 \(X\)，各自满足
\[
     d_iv\le T^4\le B,\qquad K_YT^3\le5T^4,\quad T=R|_Y.
\]

## 四维对应和实际的双轴推送

在原关联族内同时扩展解消和两投影。实际 Jacobian 的分量若在目标上有素除子像 \(J_0\)，则 \(0<J_0Q^3\le5B\)。在 \(J_0\) 的实际解消上用余维一 conductor 和原四维的两次一般 ample 切片得
\[
 K_{\widetilde J_0}Q^2\le J_0^2Q^2
              \le (J_0Q^3)^2/v .
\]
若这样的除子在原族中扫过 \(X\)，原三维伴随大性和有效双有理性作用于同一个 \(\widetilde J_0\)，产生独立于所选项的 \(a\) 上界。故晚项的各个分支素除子均落在本项的一个真闭集；去掉它和奇点后，由分支纯性以及有界次数的拓扑有限覆盖，对每个因子的正规有限 Stein 覆盖只余一份有限清单。这个开集及清单随项可变。

任一个实际出现的覆盖对都有共同的非单直纹双有理模型 \(M\)。Hanamura 的模型上，正则作用的恒等分量 \(G\) 为阿贝尔簇，全双有理群分成可数个 \(G\) 陪集。若所有 \(G\)-轨道维数至多三，则 \(M^2\) 中轨道关系 \(\{(m,hm)\}\) 是至多七维的闭集。对每个陪集及其固定有理投影取像闭包，可计数个至多七维的闭集覆盖所有实际成员投到 \(X^2\) 的完整闭像。原 \(\Gamma\to Z\to X^2\) 支配八维，因此有一个实际出现的模型有四维轨道。轨道闭且传递，\(M\) 为阿贝尔四维簇。在对应的原测量成员的解消 \(p:Y'\to M\) 上，\(N=g_i^*P\) 整 nef、nef 维数四。若 \(p_*N\) 非大，其数值核阿贝尔子簇的一般陪集遇到例外像至多余维二，将给经过非常一般点的 \(N\)-零曲线。故 \(p_*N\) 为大。每个 \(p\)-例外素因子在相对典范中系数严格为正，可以覆盖 \(u(p^*p_*N-N)\) 的有效误差，得到同一个 \(K_{Y'}+N\) 大。其 \(T^4,K_{Y'}T^3\) 保持 (6) 原值，经典四维有效双有理常数 \(m_4\) 给 \(a\le(6m_4)^3 B\)，与 (10) 矛盾。至此排除了原关联族的四维对应，并在留下的同一实际多截面上逐一把两个有效限制推到原 \(X\)。

检验程序独立计算十六个九维项的系数，首个 630，总和 13470；五维系数 \(5,10,10,5\)。它穷尽 19,448 条非降维数链、78 个可能的投影秩型，对 264,735 个移动核首层的非零参数导数、4,695 个法向 Taylor 导数和 160 个 Hilbert–Samuel 大小公式逐一检验，得到三组相同的饱和系数以及混合体积指数 \(-1/4,-1/2,-3/4\)。正文另行证明概形纤维、正规化、支配性、有限清单及轨道；程序只承担这些明确的有限算术检查。

## A₂ 及一般 klt 中心的完整不同作者审查

[承重报告](review_anticanonical_pencil_a2_klt_centres_r24.md) 32,298 字节，SHA-256 6fb09d7e7950778db2550333bc082ced955b1d51f3762bd1a2b99178da92e600；[精确声明](../records/review_anticanonical_pencil_a2_klt_centres_r24.json) 6,101 字节，SHA-256 20e83bcb010dbc8238a1d2858f92c4c988a16c29f10fca1ac5a8a8544efe0a0d。全部 21 件共 308,901 字节。不同原作者 /root/mkc_fourfold_nodal_audit_a2_centre_r23，源 43,580 字节 SHA-256 b60c09b62cc5b9a4431be7ec8828ef512f9f4cdf5e3563001c7edc5b4b3d748b；冻结修订 5141666777c75625b5794157d3be7a111ffb3cbf0fa1fec4de2ec86e8a0029c6，原始 SHA-256 cf0e86ed94f6e6f37346433c0aa169f4df1d1cc5dfcd2ebaf995036aa68acb55。本次裁决 approve，Main 已正式绑定 5bbc125f51418dccd4b50b94fa4a8232f493d6d709f1f38e9d4971cec00a6eed。

审查重建原绝对实标签 rank-two klt 对、非零边界、原已标记光滑小模型 \(U\) 上 \(D=-K_U\) 的非大闭可动方向与 \(\kappa(D)=1\)，两实际截面所定的非空整正规余维二概形基，以及图表正规性、Stein 次数一、所有正次的二元截面环和 \(h^0(P,kZ)=1\)。分别检验稳定图解消与成员解消；后者三次相关环境典范系数按次为 \(2,3,6\)，总中心系数为 \(2,3,5\)。Demailly–Hacon–Păun 定理 1.7 在申请延拓的原对上逐项检验，分离正的剩余分量后保留原 restricted negative part，桥的未截断下界至少一，capped 系数为零，单位截面取弱等号，最后 Hartogs 下降。

一般维数的 normal klt \(Z\) 另需很一般的原 pencil 成员 \(P\) 沿整个 \(Z\) 光滑。保留 Gorenstein、反伴随、非负整差异、额外吹起和有效误差。非 nef 的 \(D|_P\) 使用 Nakayama 固定 ample twist 的整数 \(\kappa_\sigma(P,D|_P)=0\)。到 generated marking 的有限 \(D\)-negative 小程序中，首次 flipping locus 包含仍双有理的 \(Z\) 严格变换的泛点；维数迫使它是整例外分量，方可使用 Fujino 实际收缩的单直纹结论。正规 klt 中心解消上的典范与 BDPP 正确给出此桥。四维环境的中心是曲面，丰沛性使两支穷尽；较高维剩余可能是中心典范伪有效而每个正 plurigenera 均为零。原 nodal 情形的各维正 plurigenera 消失一并核过。两个真正射影算例分别给出非大 Iitaka-one 铅笔的完整二元环与相反 factorial 端点，以及大 \(\mathbb P^2\times\mathbb P^2\) 上的实际单位比较，后者的 \(\kappa(D)=4\)。

## A₂ 发布包的逐字与独立摘要核对

[V1 比较](review_a2_klt_centres_publication_v1_r24.md) 14,241 字节，SHA-256 f82dcac7cb03f95be9a333ccbb4fcf66d4e3644b937d4409b3238274ccb7b15a；[声明](../records/review_a2_klt_centres_publication_v1_r24.json) 7,594 字节，SHA-256 8d8cc5344c4693d1860a91877f782eb56576845f632004c3fafc045c4e821e64。比较 29 件 422,988 字节，V1 冻结修订 9560f1cc0350524fc07f8ef2a1c6b5a7378d7115e48e2d22464f0779815ce694，原始 SHA-256 9d43efa08d962b347b9f08761bd6017b7f256168d5e21c1f83d5b41c1c3e78fb。43,580 字节全文以四个可逆本地链接替换完全复原。独立抽出的共用主张把非 nef 除子的整数固定 ample-twist \(\kappa_\sigma\) 缩成笼统“numerical dimension”，把第一个泛点被包含的 flipping locus 缩成“through \(Z\)”。故 V1 比较 changes-required，申请在独立摘要完整保留两项及剩余伪有效情形的所有正 plurigenera 消失。原承重通过继续有效。

Main 将 V1 的 changes-required 精确绑定在 a3896f915cc2c6a69b1406dd07a2cf553f39fb3c0ce30186f4a6865225e4f88d。[V2 完整发布比较](review_a2_klt_centres_publication_v2_r24.md) 16,094 字节，SHA-256 21a72990627b30c84b320f24d8998c62bd1eb76f9bb66fffb7329497c2dfa766；[V2 声明](../records/review_a2_klt_centres_publication_v2_r24.json) 8,842 字节，SHA-256 40b9e7b1f9bd2f58e45e458f435db804c8fb65eb638ef2597cf380f87896a806，语义声明修订 98d066929904abb32291c1668c69cf679a0e0d704c2d1f76861008f5a40a9d20。对 V2 冻结修订 7b16ca815248dd9a93a2aca77192265037346551e49fd515ae6629e06f6a39c3（8,510 字节，原始 SHA-256 68cbf9918018cfc75ab8764d340d82cfaf3a2b60a122414586c066d40ab8088a）逐一核对 33 有序件共 466,339 字节，裁决 approve。5,996 字节完整前言、43,608 字节正文、四次可逆链接替换、6 项材料处置、22 个对象证据及 V1 完整 adverse 链逐项通过。新独立摘要均明确在原非 nef 除子上使用整数 fixed-ample-twist \(\kappa_\sigma\)，在有限 \(D\)-negative 程序至 generated marking 内以含仍双有理严格变换泛点的第一个源 flipping locus 为准，并明确剩余伪有效情形的每个正 plurigenus 为零。边只给 MKC-ULTIMATE 上下文。两次出版核对合计零研究轮。

## 交给下一位的检验

先由不同作者完整复核本轮新四维证明，尤其是普通理想幂在实际五维槽的特殊化、余维一 conductor 和泛 lc 层的两种典范界、从原关联支配性到同一已测量阿贝尔双有理成员的桥。对新的数学问题，优先固定原 \(\rho(X)=2,\nu(P)=2\) 模型，取一个非零 \(D_i\) 的素分量 \(T\)。\(P^2JT=0\)，\(T\) 为有理 Cartier 且数值位于正 \(P\)-射线。计算 \(T^\nu\) 余维一 conductor 以及所诱导线丛，检查能否在原有标记四维上取得覆盖非常一般点的 \(P\)-零曲线，或由真正的截面提升得到数值等价且生成的代表。一般模型上的数值半丰沛性、高维归纳、实极端射线有理性及原任意维绝对/相对 A+B+C、实际群与未标记有限性仍待证。
