# Paper #3：多维／k-单纯形距离轮廓

<a id="multidimensional-mdph"></a>

作者当前唯一首要主线。非空闭 \(S\subset\mathbb R^n\)、\(V=[v_1,\ldots,v_k]\)，令
\[
 q(t)=d_S(y+Vt)^2,\qquad G=V^\top V,\qquad H(t)=q(t)-t^\top Gt.
\]
\(H\) 全域凹是经典Asplund恒等式的直接推论。本框架另用明确凸窗内的 \(H+t^\top Kt\) 凹，\(K\succeq0\)。求距节点均在同一受检窗口，所用最近锚均来自同一S；锚本身可以位于切片之外。\(G-K\) 不预设半正定，避免不必要的曲率上界。固定正定物理度量可先白化；半正定度量的像闭性与原变量恢复未由本页自动解决。

[Paper #3中文研究初稿](../../manuscripts/multidimensional_mdph/main_zh.md)已将下列四项组织为一篇文章；[稿件说明](../../manuscripts/multidimensional_mdph/README.md)标记初稿身份、权威来源与尚未闭合的统一范围。规范数学身份仍以下列正文为准。

| 结果 | 已证范围 | 正文 |
| --- | --- | --- |
| C544 单纯形与精确势差 | 任意k的Jensen、单侧支持和带历史的流量模板；余维至少1、有界窗、零总质量势差及有限线性斜率信息下，最坏值精确等于LP；可行且上界有限时由真实紧集达到 | [simplex_master.md](simplex_master.md#simplex-master) |
| C545 曲率障碍与信息边界 | 满维开放物理窗的全部K恰为0≼K≼P_W，W为全部活动法向共同正交空间；有效切片上rankK≤dim_H S；任意方向标量证书可恢复矩阵，但固定轴信息不能 | [curvature_obstructions.md](curvature_obstructions.md#curvature-obstructions) |
| C546 二维四算法及惯性新门 | 同一式容纳EG+、OGDA+、惯性PPA、Halpern松弛PPA；逐项恢复已核基线。球面非共单调算子具有全域唯一预解，在一个开初态集内满秩K使势下降，而同实际Gram下对角或任一共同秩一证书失效 | [plane_algorithms.md](plane_algorithms.md#plane-algorithms) |
| C547 三算子与真实步长红利 | 非凸、非交换双prox原生DY及三块松弛：锐局部矩阵门、独立立方半径0.3069417、同边际异相关路径分离；同一原变量尺度下γ的严格局部降距窗不连通 | [three_operator.md](three_operator.md#three-operator-profile) |

**增量的精确含义。** 全矩阵相对固定物理列的逐轴信息或一个共同秩一证书有严格、可实现增量；若允许分别查询所有实际弦的最优一维曲率，这些一维证书可逐项支配统一矩阵。因此没有声称多维表示比全部一维信息更强。非凸DY的三块是实际选参自由度，等参时仍退为单方向标准DY。二维惯性例使用当前旧点最近锚，不能换称原始固定零锚WMVI的全类改进。

**当前仍开放。** 全部非单调一阶算法的统一最优界、无需额外锚假设的固定零锚到非单点目标桥、全局PDHG或一般ADMM三维定理、对所有允许一维/变度量方法的严格优势及完整全球新颖性均未证明。四算法已统一几何代数，未声称所有文献最优常数均由同一短推导重得。已有最强一维条件与变度量EG可以覆盖的部分已明确剔除原创主张。

[研究任务](../../runs/RUN-20261227-multidimensional-mdph/SPEC.md)与[独立重构报告](../../runs/RUN-20261227-multidimensional-mdph/BOARD.md)保留探索和接收范围；[复算](../../code/multidimensional_mdph/README.md)使用有理恒等式、根隔离和原始近端数值。有限验证不承担整窗／全轨道证明。目标期刊属于研究志向，不是已获得的评审结论。
