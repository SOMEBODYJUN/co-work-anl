# 多维MDPH的复算

从仓库根运行：

```sh
python3 research/code/multidimensional_mdph/master/check.py
python3 research/code/multidimensional_mdph/plane/check_plane.py
python3 research/code/multidimensional_mdph/splitting/verify.py
python3 research/code/multidimensional_mdph/splitting/verify_gamma.py
```

- `master/check.py`：Python3.12.16标准库有理数，核两组非二次目标的同坐标曲率及EG+信息分离。该例可由既有固定变度量EG理论覆盖，不登记为独立新算法门。
- `plane/check_plane.py`：标准库有理/复有理运算，核球面惯性族的全时模态包络、开初态扰动、LipF≤.9826、负法向块、整三角K=.999Gram、真实最近锚亏损、势下降>.07以及共同rank1/对角证书损失。没有用采样推断全时界。
- `splitting/verify.py`：SymPy1.14.0精确核原始非交换prox消元、八个参数角点、3D/6D曲面切向Gram和系数。mpmath1.3.0以80位在原近端公式上穷举64个实际步，绝对容差10⁻⁶⁵，核对相关/反相关路径的距比。有限步不是整个局部管定理的证明。
- `splitting/verify_gamma.py`：SymPy1.14.0有理消元、八次P的全系数及Sturm正根隔离，核原生DY内步长的非连通局部降距窗。所用步长区间在两个prox均全域强凸的范围内。

[实际输出与范围](../../runs/RUN-20261227-multidimensional-mdph/artifacts/checks.json)保存主代理运行记录。四个脚本都无随机抽样、无SDP。单纯形流量／LP最优性、实际距离可实现性、满维刚性、整窗曲率及全轨道结论均由[规范证明](../../topics/multidimensional_mdph/README.md)承担。
