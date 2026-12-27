# Paper #3：多维度量距离轮廓

**唯一当前稿件：** [main_zh.md](main_zh.md)。标题为《多维度量距离轮廓：单纯形势不等式、曲率障碍与分裂算法》。状态为 `working-draft / not-submission-ready`，2026-12-27已扩展到任意有限记忆与真四方向。作者可将[Paper3_Gemini_Review.zip](Paper3_Gemini_Review.zip)交独立复核；先读[GEMINI_HANDOFF.md](GEMINI_HANDOFF.md)。未向Gemini发送或上传。

稿件以Markdown保存，包含完整定理、证明、原始算法、真残差、局部留域和可执行算例。尚未导出LaTeX或PDF，未按某一家刊物排版；未知署名、单位与资助没有填入。目标读者熟悉一阶优化、近端和分裂方法，不需先读仓库历史。

## 正文与数学权威

| 正文 | 已证内容 | 权威来源 |
| --- | --- | --- |
| §§1–2 | 任意k主式、有限线性势差与正余维有界窗真实紧集实现 | [C544](../../topics/multidimensional_mdph/simplex_master.md#simplex-master) |
| §3 | 满维曲率障碍及所有方向1D信息边界 | [C545](../../topics/multidimensional_mdph/curvature_obstructions.md#curvature-obstructions) |
| §§4–5 | 四算法二维模板、球面惯性分离、原生三算子 | [C546](../../topics/multidimensional_mdph/plane_algorithms.md#plane-algorithms)、[C547](../../topics/multidimensional_mdph/three_operator.md#three-operator-profile) |
| §6 | 任意非负滞后、最优平方和、临界阶、原生PDHG、共同证书、同假设原文比较及实际四列输入 | [C548](../../topics/multidimensional_mdph/finite_memory.md#lags) |
| §7 | 有符号历史频率判据、固定递推单锚类最优统一常数与中心锚迁移 | [C549](../../topics/multidimensional_mdph/signed_memory.md#signed) |
| §8 | 两变量非凸ADMM的四组坐标松弛、局部锐门、三重过程边际及rank4证书分离、等参全局端点 | [C550](../../topics/multidimensional_mdph/four_block_admm.md#admm-four) |
| §§9–10 | 有理证书工具接口、原锚反例、实际收益和后续边界 | 上述结果与[工具](../../code/multidimensional_mdph/certifier/README.md)，不新增全算法定理 |

规范身份以CLAIMS中的C544–C550为准。稿件统一编排和编号；若更改对象、量词、假设或结论，须先更新规范身份再同步稿件。旧首稿沿同一文件演进，没有另建重复章节。

## 价值与范围

- 任意k几何式与任意有限记忆的非负权/有符号主定理已建立；四维有三滞后原生近端/PDHG及四参数ADMM两种具体入口。k为实际独立方向数，不是算法数量或环境维数。
- C548平方和常数在其两点类中最优。C549最佳迭代最优性是固定递推、常历史、单锚闭图类，不是跨所有算法的oracle下界；它不能直接转入原生PDHG。
- C550的四块为两变量ADMM约束坐标，正定K限非共线开角域。相同的是任意三固定坐标的全过程分布，不是任意三维投影；离管不等于之后发散。全局驻点端点允许命中非极小驻点。
- 同假设的OGDA+、PDHG及含误差Halpern对照已明确哪些步骤被压缩、哪些常数更小；CEG+定步长与单径向步不承诺更短。所有方向最强一维弦信息仍可复得固定矩阵支撑。
- 有理工具只认证给定有限择锚几何的LP；K全窗有效性、原图、近端可达和真实残差须由模型另证。
- PEP/IQC、谱因子、矩阵松弛与奇偶边际构造的已有骨架不单列原创。MiKM等近例的完整参数比较、自然模型在线取得K、一般多块全局定理和投稿准备仍待后续。

## 精确候选与复核

最终本轮候选为1524行，SHA256 `077e8e7f0b55e513b921f663ec8c1d7bdddf733ecccaf99fb01f849ead7ced74`。数学席与语言/读者席分别复读同一字节，核摘要、结论、式号、外文原式、同锚、常历史、近端覆盖、真残差、临界阶及四维开角域范围，未发现阻塞性异议。源码的68个公式标签唯一，数学定界符平衡；本地链接按本轮文件检查。

[扩展执行记录](../../runs/RUN-20261227-multidimensional-mdph/artifacts/extension_checks.json)保存实际命令、环境、脚本哈希和输出。非负记忆/PDHG、有符号谱因子、四块原近端、有限证书及其标准库独立验证均由主代理运行；解析全称与概率结论不由有限验证代替。初轮四个验证器及其输出保持原范围。

没有PDF、插图、期刊版式或作者身份变更，相关检查不适用。全库校验中的稀疏历史缺件和旧链接与本轮新问题分开，不将代码或链接检查称作数学正确性或全球新颖性认证。
