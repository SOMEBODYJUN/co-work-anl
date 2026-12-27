# Paper #3：多维／k-单纯形距离轮廓

<a id="multidimensional-mdph"></a>

本目录为已保存的常数矩阵切片资产。作者当前优先[寻找1D背后的母体对象](../../runs/RUN-20261227-mdph-mother-object/SPEC.md)，本轮[四候选五门零幸存](../../runs/RUN-20261227-mdph-mother-object/DECISION.md)不改变下列既有结果的精确范围，也不把它们自动认证为新任务答案。非空闭 \(S\subset\mathbb R^n\)、\(V=[v_1,\ldots,v_k]\)，令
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
| C548 任意有限记忆与原生PDHG | 非负多滞后同一非负势、最优统一平方和系数、正惯性临界N⁻¹ᐟ²阶；两次真实近端到白化图值与真残差；同假设恢复CEG+、OGDA+及含误差Halpern | [finite_memory.md](finite_memory.md#lags) |
| C549 有符号历史 | 稳定历史滤波的精确频率门、固定近端递推的最优统一最佳迭代/平方和系数、中心最近锚与迁移代价；最优性在单锚闭图类，不是跨算法oracle下界 | [signed_memory.md](signed_memory.md#signed) |
| C550 真四方向ADMM | 两变量原生非凸ADMM的四组坐标松弛，参数盒锐半径7/25；任意三坐标全过程同分布却一收一离管；共同rank4/≤3及固定SPD同锚证书分离；局部与全局门分开 | [four_block_admm.md](four_block_admm.md#admm-four) |

**可用工具。** [有限势差证书器](../../code/multidimensional_mdph/certifier/README.md)从精确有限节点和选定锚斜率搜索非负乘子，标准库有理数独立核验界／Farkas矛盾／无界射线。它既有几何单纯形测试，也有[真实四列近端边](finite_memory.md#example)，精确最优势差−3001/2400。给定K的全窗有效性仍是模型前提。

**证明是否更简便。** [逐篇同输出对照](finite_memory.md#sources)给出OGDA+的一次平方支付、惯性PDHG的定量改进和含误差Halpern恒等式；CEG+定步长及单一径向步不承诺更短。既有PEP/IQC骨架与尚未核完的MiKM等参数全文明确保留边界。

**增量的精确含义。** 全矩阵相对固定物理列的逐轴信息或一个共同秩一证书有严格、可实现增量；若允许分别查询所有实际弦的最优一维曲率，这些一维证书可逐项支配统一矩阵。因此没有声称多维表示比全部一维信息更强。非凸DY的三块是实际选参自由度，等参时仍退为单方向标准DY。二维惯性例使用当前旧点最近锚，不能换称原始固定零锚WMVI的全类改进。

**当前仍开放。** 全部非单调一阶算法的统一最优界、无需额外锚假设的固定零锚到非单点目标桥、任意非凸PDHG／ADMM不加图条件的收敛、对所有允许一维/变度量方法的严格优势及完整全球新颖性均未证明。现已给条件明确的任意有限记忆PDHG定理和四方向ADMM完整模型，不再把它们记为“尚未试做”；也不将指定模型的局部结论改称一般ADMM全局结论。

[研究任务](../../runs/RUN-20261227-multidimensional-mdph/SPEC.md)与[独立重构报告](../../runs/RUN-20261227-multidimensional-mdph/BOARD.md)保留探索和接收范围；[复算](../../code/multidimensional_mdph/README.md)使用有理恒等式、根隔离和原始近端数值。有限验证不承担整窗／全轨道证明。目标期刊属于研究志向，不是已获得的评审结论。
