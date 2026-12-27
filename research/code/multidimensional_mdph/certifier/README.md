# 有理数 MDPH 有限势差证书

这段工具把 C544 的固定有限几何模型编译为线性规划，输出非负边流量与斜率约束乘子。SciPy 只负责寻找候选，SymPy重构有理解；接受结论前，程序用Python标准库的Fraction逐项检查全部变量的精确消去和常数。数值最优并不自动获得证书。单独的verify命令不导入SciPy、NumPy或SymPy。

从仓库根目录运行：

```sh
python research/code/multidimensional_mdph/certifier/mdph_certify.py solve research/code/multidimensional_mdph/certifier/simplex_4d.json --output /tmp/mdph-certificate.json
python -S research/code/multidimensional_mdph/certifier/mdph_certify.py verify research/code/multidimensional_mdph/certifier/simplex_4d.json /tmp/mdph-certificate.json
python research/code/multidimensional_mdph/certifier/check.py
```

`solve`需要NumPy、SciPy和SymPy；`verify`只需Python标准库。CLI把JSON小数词法直接保留为字符串，再转成精确有理数，不先转二进制float；程序接口拒绝float。建议使用`"1/3"`而非小数近似。零总质量权重定义目标`sum objective[i]*q_i`，变量为各节点的相对距离高度和一组选定最近锚的斜率。有限LP不固定绝对高度，因此真实距离实现可添加同一个足够大的高度。

输入字段：`nodes`为切片坐标，`gram`为物理方向Gram正定矩阵，`curvature`为所给共同窗口的PSD证书，`objective`为零总质量权重。每条`slope_constraints`用一个节点数乘切片维数的`coefficients`矩阵及`upper`表示联合线性斜率上界。相关方向必须先降到独立物理基；本实现拒绝奇异Gram，未自动做商空间。

输出有三类：`finite_bound`用精确对偶证书证明上界，另有同值可行原始表时标记`exact_lp_optimum`；`infeasible`返回精确Farkas证书；`unbounded`给精确可行表和改进射线。无界只说明这些有限几何资料不足以控制目标，不能据此断言原算法不收敛。相应真实紧集实现或无界实现仍受C544的窗口、余维、择锚及无绝对高度约束前提限制。

| 输入 | 精确结果 | 所隔离的功能 |
| --- | --- | --- |
| simplex_2d.json | 5/18 | 三角形共同矩阵曲率 |
| simplex_3d.json | 51/160 | 四面体共同矩阵曲率 |
| simplex_4d.json | 46/125 | 四维单纯形共同矩阵曲率 |
| slope_bound.json | 5/2 | 外推势差由一条指定斜率支付 |
| unbounded.json | 无界射线 | 删去必要斜率后不虚报有限界 |
| infeasible.json | Farkas矛盾 | 识别不相容的输入斜率资料 |

每个输入附一份可独立检验的`.certificate.json`。曲率扣减`curvature_deduction_for_this_flow`针对本证书使用的流量，不等于重新优化K=0时的最优值差。

**假设边界。** 工具仅检查K本身半正定，不检查它是否在未知目标集上有效；同一S、整个凸窗强凹、实际图点和所选最近锚斜率须由算法／模型证明提供。本工具不把单固定锚条件改写为移动最近锚，也不把择锚约束升级成所有锚约束。这里不是完整算子图、近端可达或黑盒oracle的插值工具。
