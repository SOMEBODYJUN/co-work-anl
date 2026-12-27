# 高维母体探索的复算

对应 [四候选结论与精确范围](../../runs/RUN-20261227-mdph-mother-object/DECISION.md)。本轮母体资格零幸存；代码验证指定数学见证，不证明一般新颖性或全部五门。

在仓库根执行：

```sh
python3 -S research/code/mdph_mother_object/explorer_a/verify.py
python3 -S research/code/mdph_mother_object/explorer_a/cross_polyak.py
python3 research/code/mdph_mother_object/explorer_b/verify.py
python3 -S research/code/mdph_mother_object/explorer_c/verify.py
```

| 程序 | 实际验证 | 环境与精度 |
| --- | --- | --- |
| explorer_a/verify.py | 双圆联合势、真实前向步、361项奇异仿射提升恒等式、两点算法锐系数 | Python3.12.16 标准库 Fraction，无随机数 |
| explorer_a/cross_polyak.py | 对C9用独立正交化算法构造各点；d=2,4,8,12的活动行、截断及极限比较 | 标准库有理运算，初值尺度2^−120；有限比值与极限相对差小于10^−30 |
| explorer_b/verify.py | 锐折线费用、CAA同参数新旧界、平局下界、四元数消去与坏例、圆切换反例；独立核A提升 | Python3.12.16、SymPy1.14.0，精确代数；不可加-S |
| explorer_c/verify.py | 原函数值及活动梯度驱动的Gram算法；C9维数下界族、真弯曲C10、临界截断、V形尖角 | 标准库 Decimal130位，行残差容许10^−100；尖角用Fraction |

C程序重写同目录 [results.json](explorer_c/results.json)，无随机数。它没有把理论点列作为迭代输入。A的双圆离散网格只给连续最小值的上界；严格分离由解析证明承担。B的折线费用锐性不等于完整CAA界常数最优；C的维数下界只涉及固定子程序。

主代理执行证据、返回码及源文件哈希见 [checks.json](../../runs/RUN-20261227-mdph-mother-object/artifacts/checks.json)。普遍数学结论及独立重构详见三席报告，不由有限数据替代。

复核包使用 `python3 -S research/code/mdph_mother_object/build_review_bundle.py` 生成 [MDPH_mother_object_review.zip](../../runs/RUN-20261227-mdph-mother-object/MDPH_mother_object_review.zip)，含总报告、三份完整证明与交叉反驳、程序/结果，以及原1D与M3/M4定义。它不是全仓库快照；历史正文的其他参考可沿原仓库继续读取。
