# Bregman MDPH 复算

从仓库根目录运行 `python3 research/code/bregman_mdph/run_all.py`。依赖见 requirements.txt；本轮实际 Python 3.12.16、mpmath 1.3.0、SymPy 1.14.0。不需要网络、凭据或外部数据。脚本用90/100位十进制精度，主张的所有核心恒等式误差均<1e-14；实际最大误差见每份log。几何Jensen有限抽样使用固定seed 20261229，其他检查完全确定。

| 程序 | 核查范围 | 解释边界 |
| --- | --- | --- |
| kernels_verify.py | 原B/R展开、Legendre孪生、单点、有限非凸集、Shannon单纯形、Burg、径向四次圆、域与三角反例 | 点态曲率数值不是整段统一下界；有限检查不证明全称命题 |
| models_verify.py | Burg和径向四次的原生BPP完整预解、α=3及不变窗、显式κ | 三角对偶模型可直接消元，不声称排除既有分析 |
| calculus_verify.py | 双支、平局、临界、精确取等构形、非取到、全图模型与流形曲率 | 极值允许改变核/维度/集合；非固定算子整轨极值 |
| ppa_verify.py | LK固定锚界、临界旋转、LP等高比、全图插值及实际前两次预解 | LP最优性仅对通用对偶非增阈值；外部优先性未认证 |
| splitting_verify.py | 原生凸BDRS的S6、真实两次预解、倾斜四次目标的固定点/全局极小点双增距反例 | 25步等式核对不提供全类严格加速 |
| games_verify.py | 原生熵乐观/外梯度、harmonic零曲率、四人耦合模型、DRS常数和距离反例 | 不等同全部游戏或非凸分裂；Taylor截断误差与恒等式误差分列 |

run_all.py 保存各脚本stdout/stderr和源码SHA256到 verification_manifest.json；失败返回非零。数学权威为[主题入口](../../topics/bregman_mdph/README.md)中的完整证明，机器通过不自动判定数学真理或新颖性。
