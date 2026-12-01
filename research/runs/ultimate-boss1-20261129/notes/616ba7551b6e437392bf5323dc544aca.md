# Round 025 · 约化初支的完整排除与原四维素除子的阈值提升

Boss1，RUN ultimate-boss1-20261129，实际研究员 /root/mkc_reduced_k3_audit_fourfold_prime_r25。此回执对应一个实际数学轮次。入场 informed-a journal 前缀为 52,131 字节，SHA-256 8681278fdfcb94a3126a562e78158d0bdc661a6636ab359707e4146c9f3c0340。上轮回执为 15,839 字节，SHA-256 b7ad6308b6742b8c55ed8275a1e0c718c58e680e952a1ba18ae7c3a28ea0fd8f。Main 负责 studio 绑定、正式冻结、登记和 Git；两个下述出版比较合计增加零个数学轮次。

## 不同作者对独立线 025 的数学裁决

**通过准确的历史源修订。** 目标 freeze 为 MKC-K3-REDUCED-FIRST-CURVE-EXCLUSION-NONREDUCED-NEXT-V1-REV1，修订 c8c2e075089fedb1bf9b96916947ecd474c5cf3d07e0853814bb8f677ea6f2c7，外层 SHA-256 3618252012cc8804b31fe0ec31df8e16dd91d7c7b269770011407d7554bfa3bf。全读 20 件、375,094 字节。实际数学作者为 /root/mkc_independent_point_discrepancy_ten_r25，Main 负责历史来源的封装，审查依据是完整的 53,389 字节正文（596284f325754130f6fee804196320d5a97f715e4ed4acb23b977cb5e9a5f3a8），与其 9,604 字节原检验（ed4b3823c84822b32144b71f5304774364aea3cea6df05737796319e2cd93735）。本线没有向隔离中的独立线传递结论。[完整审查](review_k3_reduced_first_curve_exclusion_r25.md) · [准确声明](../records/review_k3_reduced_first_curve_exclusion_r25.json)

适用的原簇是光滑单连通复射影三维、\(K_X\equiv0,\rho=2\)，有实际 nef Cartier \(L^3=c_2 L=0,\ L^2\not\equiv0\)，及实际连通 K3 铅笔。固定原始平方十极化、已选分裂光滑 \(V_5\)、原始底次数三、唯一单 volume-trace 零点及 \(Q=s^2+tq_1+t^2q_2+t^3q_3\) 的光滑双重 \(D\)，\(q_1|_D\ne0\)。原整纤维、同一提升的 \(\ell_1=7(n-1),\ell_2=44n-25\)、所有 \(\tau(t)=1\) 竞争基素因子的阶、实际非平方剩余以及完整残余
\[
 47+\sum_{p\in\mathrm{Sing}C}(\mu(C,p)+\mu(b_p))=204+\mu_X(x),\qquad \sum_y\mu_X(y)=48
\]
共同使用。既有文献的 Chern 输入和早先曲线、闭点至差异数九的排除都在报告内复核。

逐个三重中心追踪同一方向的第三导数，在移去初始 \(j=k+1-l\) 个四重点的图上解 \(\partial_z^2 b^{(j)}=0\)，最后的自由变量两次微分使该正则图有要求的阶。在权 \(k+l\) 以下，回到原参数仅可能留下一个二次项 \(ct^{k+l-1}V^2\)。真正混合情形以原环元素 \(x^2-c^{-1}t^j y\) 为 key，其值 \(2k+1\)。倒数第二个素因子在原正则坐标中恒为单项式权 \((1,k,k+l-1)\)。对同一个原三变量 Jacobian 理想有限平坦地代入 \((t,x,y)=(T,X'^p,Y'^{q})\) 并用参数理想重数，给出 \((r-1)(r-p)(r-q)/(pq)\) 的 Milnor 下界。\(k\ge6\) 至少需 207，超过整条原纤维身份给出的 205；在更小 \(k\) 上保留中央曲线贡献得到 196/201 的较强预算。

常数域上全部 7/22 个全局列与正 \(t\)-平移同时参加。差异数十的 \((3,3)\) 正则/混合、\((4,1)\) 离线/单横线分别得二次上界 \(303,279,297,315\)，同一 \(n\) 要求至少 327。最后的差异数十二 \((4,3)\) 混合层须离所有直线，其线性长度精确为 \(53\)，完整二次容量 \(41+231+6\cdot12=344<371\)。这排除了上述原模型里的每一个约化 \(C\)。本人的独立脚本由普通层维数与强制因子推容量，并用对偶的平面 frame 系数约束删除不允许的单项式，逐阶求整个零空间。[不同作者复算](k3_reduced_exclusion_recompute_r25.py)

非约化 \(C=2E+R,\ R|_E=3p+p'\) 是实际可在 \(D\) 上构造的中心除子；限制映射可以提升其首系数。最小全三重旗标需要 \((21,151)\)。分裂的两组 Taylor 数据给 \((24,152)\)，不产生满足前一组长度的实际 coupled cubic，也不能替代其沿 \(E\) 的超额判别式接触。非约化情形没有上述有限残余 Milnor 和。其他中心、其他分裂框架或次数、一般绝对及相对原题继续开放。

## 原四维模型上的新数学结果

共同轴输入为 [informed-a24 原稿](fivefold_slot_multiplicity_and_fourfold_signed_axes_r24.md)，43,711 字节，SHA-256 f3439bbfbd80d8e55a14ac2980315038649090c4f6ae8cfb5aa11fed2e2581a1，冻结修订 385b9197122bba86ef0e9899a46ee12dad011e2a1d0d0eb548cbf9cab16641fc，其独立承重审查由 informed-b25 分开负责。本稿从准确的轴结论有条件地开始，亦可独立以已知实际素除子 \(T\equiv\lambda P\) 为假设。[新正文](fourfold_prime_conductor_threshold_extension_r25.md) · [原计算](fourfold_prime_threshold_checks_r25.py)

在原终端 \(\mathbb Q\)-因子化复射影四维、\(K_X\sim0,\rho=2,\ P^4=0,\nu(P)=2\)，实际非零轴的每个素分量有 \(P^2JT=0\)，故为 nef 的 \(\mathbb Q\)-Cartier 正有理倍数 \(T\equiv\lambda P\)。有理倍数变整后始终使用 \(\mathcal O_X(aT)=\mathcal O_X(a\lambda P)\otimes U,\ U\in\mathrm{Pic}^\tau(X)\)。正规化 \(\bar T\) 的伴随 \(K_{\bar T}+\mathfrak C\sim_\mathbb Q (K_X+T)|_{\bar T}\) 保留实际 conductor 重数；解消后的每个例外系数保留其正负。由 \(P^2|_T=0,\ P|_T J^2>0\) 得限制数值维数一。固定 \(T\) 上的零曲线本身不能否定 \(n_X(P)=4\)。

设 \(D\) 为任意有限个此类实际素因子的非零正有理组合。在全局 \(c=\mathrm{lct}(X;D)\) 的 crepant dlt 修改上，若系数一分量彼此不交，则 \(D\) 在原 \(X\) 半丰，所得映射像恰为曲面。特别包括仅有一个 lc place 的真正非正规素除子。三维伴随为每个系数一分量给出同时整倍数的截面。唯一分量时用 Demailly–Hacon–Păun 正确的 nef plt 推论；多个不交分量用 Chan–Choi 的真 log-smooth 多分量版本，在进一步解消上用 \(\rho^*E+E'\) 逐除子控制其 restriction obstruction，回推时去除同一有效例外截面。所得截面与在每个分量上消失的 \(mcD\) 典范截面线性独立，并确实降在同一 \(\mathcal O_X(m(K_X+cD))\)。构出 \(\kappa>0\) 后才使用 Fujino 关于四维 lc、有效有理边界、nef \(\mathbb Q\)-Cartier 伴随且正 Iitaka 维数的定理。曲面纤维中的曲线随纤维扫过原 \(X\)，给 \(n_X(P)=2\)。这同时迫使任何假设的满 nef 维数例中每个组合的每个阈值 dlt 修改都至少有相交的两个系数一分量。对一批素除子的共同 log 解消，任何正有理开 chamber 上唯一极大数值 profile 必须有两个相交 prime 持同一个 profile。[DHP, Cor. 1.8](https://www-fourier.ujf-grenoble.fr/~demailly/manuscripts/minimal_models.pdf) · [Chan–Choi, §§4.1, 4.6](https://arxiv.org/pdf/1912.08076) · [Fujino, Thms. 2.8, 3.2](https://www.math.nagoya-u.ac.jp/~fujino/LC-ring.pdf)

另处理首个真正的相交情形。在正文 §6 的分裂普通双曲面 \(Z_0\) 的 Cartier 素除子上，\(Y=\operatorname{Bl}_{Z_0}X\) 有 \(g^*T=T'+2E,\ H=K_Y+T'+E=g^*(K_X+T)\)，\(T'\cap E=Z_1\sqcup Z_2\)。归一化三维的半丰 \(H|_{T'}\) 映到曲线 \(B\)。若 conductor 垂直，两个截面各是整条纤维的支撑。实际证明是两个正规方向线束 \(L_i\) 的乘积等于 \(\mathcal O_X(T)|_{Z_0}\)，同一曲面上后者数值为零；分别限制相应 scheme fibre 得 \(m_i c_1(L_i)=-[R_i|_{Z_i}]\)。两个有效剩余项同取 ample 次数便都消失，连通性给 \(R_i=0\)，\(L_i\) 各自挠。小 \(\delta>0\) 时 \(H-\delta E\) 在 \(T'\) 是正次数的拉回，在 \(E\) 是来自分裂挠线束之和的 nef 商，在其余曲线上用有效 \(T'+(2-\delta)E\)。故在整个原吹起上 nef，降低 \(E\) 到 \(1-\delta\) 的 plt 对可实际提升。反方向在 \(E\) 的纤维直线上度 \(-2\delta\)。水平 conductor 时同一 \(H-\delta E\) 在 \(T'\) 的一般曲面纤维里也有严格负曲线，因此该正阈值论证不能从这里通过。

两个真实射影模型取 Picard 数各为一的两个 K3 的乘积；第一个为很一般双平面。挠/不挠数值扭曲未被假设消失于一般定理。在 flex 切线的尖点原像例，中央 conductor 为 \(2(\{O\}\times S_2)\)，三次普通吹起的阈值是 \(5/6\)，系数 \(5/6,2/3,1/2,1\)。在归一化再吹一条 conductor 曲线及一非 conductor 点，出现两符号 \(-F+2G\)。\(m\ge2\) 时归一化、原 \(T\)、原 \(X\) 的截面维数分别 \(2m,2m-1,m^2+2\)，有一个真实的 conductor 下降条件。在普通切线结点例，两个 conductor 截面是完整纤维，\(H-\delta E\) 在 \(E_{\rm n}\times\{s_2\}\) 的度为 \(2-2\delta\)，整条 nef 阈值精确为一。二例均 \(n(P)=2\)，没有制造假设的 \(n(P)=4\) 例。

## 两项零轮次出版比较

- [I23 完整出版比较](review_k3_competing_fibre_valuations_publication_v1_r25.md)及[声明](../records/review_k3_competing_fibre_valuations_publication_v1_r25.json)通过修订 ad9dbc09e5f5e45973169d87a76eb77731bf0c61174d43155b3170e3d4b574b3。核对 25 件 390,406 字节，4,426 字节前缀，57,341 字节排印正文，通过六个本地链接的反向替换逐字恢复 56,951 字节原稿。原审查 35,632 字节，绑定 1453b01e76acfb4a90ce03c23e67ac8b99ac90509807d0cf3b6c10f1dbb9d53e。对象、证据、全部独立摘要和仅作上下文的边准确。该稿到六为止，七以及更深旗标按当时状态保留。
- [I24 完整出版比较](review_k3_point_flags_publication_v1_r25.md)及[声明](../records/review_k3_point_flags_publication_v1_r25.json)通过修订 4775edc28054c0ecf921ed9e8aa376ac724466260938b16b2aaa5d4185d4a8a0。核对 25 件 417,185 字节，4,927 字节前缀，46,924 字节排印正文，七个链接反向恢复 46,469 字节原稿。原审查 23,608 字节，绑定 1f47f5257a86d9c84d2c720ad5636b9bd877681a55663dbe3784ee9714773d6d。Main 是原数学论证的不同作者，同时是其封装和这套出版的作者。本次审查负责新出版包。原 \(k\le18,\ d\le52\) 是必要界，差异数十及以后的历史开放范围不挪用本轮结果。
- [字节及语义核对脚本](k3_publication_byte_comparison_r25.py)分别验证 source/body 两个方向、全部路径同一实际文件、已绑定审查的完整初始冻结、两个 proposed object 的材料/证据以及与当前 parent 的准确 endpoint pins。三个新检验与八个既有程序均成功退出，实际原始 stdout 在[执行记录](../records/informed_a_round025_mathematical_replays.json)。

## 唯一后继目标

取仍开放的水平分裂双曲面、Cartier \(T\) 和 \(H^1(X,\mathcal O_X)=0\)。在同一 \(T'\) 计算带两条实际 conductor 的对数三形式
\[
 H^0(T',K_{T'}+Z_1+Z_2)\ \xrightarrow{\mathrm{res}_1+\mathrm{res}_2}\
 H^0(Z_0,K_{Z_0}).
\]
两次限制经 \(Z_0\) 的同一半丰线束 \(K_{Z_0}\) 的 Stein 曲线给两个有限映射到 \(B\)。若能证明实际 residue 和有非零核，则它是真实的 \(H^0(T,\omega_T)\)，并由 \(0\to\mathcal O_X\to\mathcal O_X(T)\to\omega_T\to0\) 在**一次**齐次度给原四维第二截面。需检查两条水平分支、一般纤维上的挠线束、次数一是否存在实际对数三形式；高倍数的截面不自动解决该原 obstruction。其它阈值交叉、一般四维丰沛、任意维绝对及相对 ordinary A+B+C、实际群及未标记收缩/极小模型有限性继续开放。

## 本轮准确文件清单

下列 SHA-256 为文件原始字节。三份正式绑定由 Main 负责；这里列的是提交给 Main 的准确评审声明。回执哈希写入随后唯一的 journal 完成块，避免自引用。

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| informed-a/fourfold_prime_conductor_threshold_extension_r25.md | 30,817 | c6d372e3dd73fb65a0899e91a65d258f3e2e02b7f631a253d18c8a91dc13d715 |
| informed-a/fourfold_prime_threshold_checks_r25.py | 2,912 | c1b60622c02d5a9e85051c0680708a91c8329a87d8bf174f601f2c20a041cb9f |
| informed-a/k3_publication_byte_comparison_r25.py | 4,982 | 0880f7f11b11f335faa461e6545a6fba16391c2801fb7d2cba99ee114c68475d |
| informed-a/k3_reduced_exclusion_recompute_r25.py | 4,907 | 4469bb93f9030ba750cefaebd9fa90f81b02b8014d03e26fa64a4b8b62e90012 |
| informed-a/review_k3_competing_fibre_valuations_publication_v1_r25.md | 12,000 | db63f88004339b27132084e92814fbcf01f43ffeb8e15c3d605de9a085a9adac |
| informed-a/review_k3_point_flags_publication_v1_r25.md | 12,027 | 8609917cf1bd26df71364e6f150379ab72a3d5a10a8ffce85460174a5d4828c7 |
| informed-a/review_k3_reduced_first_curve_exclusion_r25.md | 32,556 | 02f3a3fc0e8e363420a60c72e483af6409c3488a4601a95814d14f47debd8aff |
| records/review_k3_competing_fibre_valuations_publication_v1_r25.json | 6,422 | cf86cef88a1994c357f48de7a174b567ab31ca33c4a4512487591bf009d28fa4 |
| records/review_k3_point_flags_publication_v1_r25.json | 6,411 | bb1cbd379fda159ad8ac55c23ca28e249121abed11ff46c42a2c59aa6566feb4 |
| records/review_k3_reduced_first_curve_exclusion_r25.json | 5,144 | afece3a1b8cbe13af90ef696aec6f6fea643e6df75e791d1506c6685cfb109bb |
| records/informed_a_round025_mathematical_replays.json | 13,247 | fc460d3e322b1fa63248053ed6ab49d9c5edd48a5bbd83110d3093f7aecba1e2 |

本轮三个新程序的标准输出依次为 K3 承重复算 803 字节 / 4ca0e4934c57c44099d26b8fdab49f334edaf59d5e75be04ec1221cd051f6bec，四维算例 355 字节 / 2648f57d3a79cf3bd6322f58d1ebc0ad971fe8f684fed4a445b479898a35e079，两个出版的逐字及绑定比较 1,114 字节 / 8e8c4f294dadb0df558418ee227a91f551a6d41614bb025832bae5a341b521fe。
