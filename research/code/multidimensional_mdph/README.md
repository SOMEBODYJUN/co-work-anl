# 多维MDPH的复算

从仓库根运行：

```sh
python3 research/code/multidimensional_mdph/master/check.py
python3 research/code/multidimensional_mdph/plane/check_plane.py
python3 research/code/multidimensional_mdph/splitting/verify.py
python3 research/code/multidimensional_mdph/splitting/verify_gamma.py
python3 research/code/multidimensional_mdph/unified_calculus/verify.py
python3 research/code/multidimensional_mdph/pressure_test/verify.py
python3 research/code/multidimensional_mdph/four_dimensional/verify.py
python3 research/code/multidimensional_mdph/certifier/check.py
```

- `master/check.py`：Python3.12.16标准库有理数，核两组非二次目标的同坐标曲率及EG+信息分离。该例可由既有固定变度量EG理论覆盖，不登记为独立新算法门。
- `plane/check_plane.py`：标准库有理/复有理运算，核球面惯性族的全时模态包络、开初态扰动、LipF≤.9826、负法向块、整三角K=.999Gram、真实最近锚亏损、势下降>.07以及共同rank1/对角证书损失。没有用采样推断全时界。
- `splitting/verify.py`：SymPy1.14.0精确核原始非交换prox消元、八个参数角点、3D/6D曲面切向Gram和系数。mpmath1.3.0以80位在原近端公式上穷举64个实际步，绝对容差10⁻⁶⁵，核对相关/反相关路径的距比。有限步不是整个局部管定理的证明。
- `splitting/verify_gamma.py`：SymPy1.14.0有理消元、八次P的全系数及Sturm正根隔离，核原生DY内步长的非连通局部降距窗。所用步长区间在两个prox均全域强凸的范围内。
- `unified_calculus/verify.py`：多滞后系数、原生PDHG强凸近端、Schur–Cohn判根及离散Lyapunov无限和，另核预测步、含误差Halpern和四列实际PPA接口。`lag4.json`与`lag4.certificate.json`可直接由[有限证书器](certifier/README.md)复核−3001/2400最优势差；它不自动保证后续所有边满足同一图条件。
- `pressure_test/verify.py`：有符号历史频率极值、谱因子与不定记忆矩阵的中心化非负余量，以及择锚／全锚端点差别。一般定理由解析证明承担。
- `four_dimensional/verify.py`：原生ADMM四参数16顶点、32组三维面顶点、三重全过程边际、秩四与固定SPD证书障碍、42个原始近端/KKT回代和全局端点。无随机样本与浮点容差。
- `certifier/check.py`：六组有理有限模型、原始／对偶等值、Farkas与无界射线、15个篡改/无效输入拒绝、二进制float拒绝和十进制词法保全；用`python -S`独立验证存档证书。

[实际输出与范围](../../runs/RUN-20261227-multidimensional-mdph/artifacts/checks.json)保存首轮运行记录，本轮扩展另见同目录的`extension_checks.json`。数学验证脚本均无随机抽样。证书器的solve使用SciPy寻找数值LP候选，verify只用标准库有理数，不能把数值优化状态冒充精确结论。单纯形流量／LP最优性、实际距离可实现性、满维刚性、整窗曲率及全轨道结论均由[规范证明](../../topics/multidimensional_mdph/README.md)承担。
