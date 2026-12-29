# 对偶测地线 Bregman MDPH

作者2026-12-29指定的当前研究主线。本主题保存一组完整证明和反例，尚不是投稿定稿。原1D定义保持；新对象在合法域内为左/右 Bregman 距离的仿射下包络。基本距离/共轭表示已有先例；本文的内部核验不认证全球优先性。

| 正文 | 内容与精确边界 |
| --- | --- |
| [calculus.md](calculus.md#bregman-calculus) | C551：合法域、取到与ε-活跃微分、漂移、静态曲率、非欧双支、固定射线代价的一步极值和局部化 |
| [ppa.md](ppa.md#bregman-ppa) | C552：Lee–Kim同量词常数；C553：anisotropic PPA等高比阈值与原变量聚点结论。两算法不同；单点增益κ=0 |
| [splitting_games.md](splitting_games.md#bregman-games-splitting) | C554：harmonic零曲率与原OFTRL/EGFTRL步长门；C556：真实四人非调和熵博弈；C557：TP/BADMM原量词、原生凸BDRS显式界、分裂距离反例 |
| [models.md](models.md#bregman-models) | C555：Burg与径向四次核原生BPP的先验不变窗、α=3、正曲率；明确三角结构可消元 |

[综合结果与同量词表](../../runs/RUN-20261229-bregman-mdph/DECISION.md)按作者四项输出要求汇合。完整程序、数值和真实运行输出在[复算目录](../../code/bregman_mdph/README.md)。[任务规格](../../runs/RUN-20261229-bregman-mdph/SPEC.md)与[公屏](../../runs/RUN-20261229-bregman-mdph/BOARD.md)保留独立席及交叉重构范围。

可内部引用的结论均保留核域、原图、有效锚、实际残差、算法和局部窗。不把最佳步量当末步残差，不把像空间收敛当核方向恢复，不把静态正曲率对某方向成立当所有方向统一正曲率。一般非凸Bregman分裂的完整同域嵌入和严格参数改进仍开放。
