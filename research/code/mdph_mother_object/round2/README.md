# 原定义保真的接触关系：复算入口

数学结论见 [DECISION.md](../../../runs/RUN-20261227-mdph-mother-object/round2/DECISION.md)。三份独立报告与各自程序在同一个 RUN 内对应，原 1D 定义没有修改。

从仓库根运行：

    python3 research/code/mdph_mother_object/round2/a/verify.py
    python3 research/code/mdph_mother_object/round2/b/verify.py
    python3 research/code/mdph_mother_object/round2/c/verify.py

| 程序 | 依赖和计算 | 精确范围 |
| --- | --- | --- |
| [a/verify.py](a/verify.py) | Python、NumPy、mpmath；155 位十进制精度；固定种子 6122702 | 有理数探针穷举、共圆多边形权符号、圆/双曲线/尖角近似校准、四维有限样本风险和增距样本。离散高斯标架近似 Haar，不用有限样本证明精确极小极大定理。 |
| [b/verify.py](b/verify.py) | Python 标准库；精确分数为主 | 单纯形精确取等、近似布局锐系数取等、PPA 势系数、实际 ADMM KKT 取等、局部曲线 12 轮。没有穷尽 B4 临界参数或 KKM 的无穷连续系统。 |
| [c/verify.py](c/verify.py) | Python、mpmath；100 位十进制精度 | 逆像剖面候选与更便宜的中心差分在同一未知平移模型上的比较；支持淘汰候选，没有断言七次法逐实例占优。 |

原程序输出和说明见各子目录；主席复跑的命令、环境版本、源码 SHA256、退出码、标准输出及限定范围统一写入 [checks.json](../../../runs/RUN-20261227-mdph-mother-object/round2/artifacts/checks.json)。

证明在三份报告中。程序只验证列明的有限恒等式和实例，不证明一般定理、外部新颖性或有限位 oracle 的复杂度。
