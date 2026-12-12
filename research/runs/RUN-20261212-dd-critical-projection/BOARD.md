# 阶段公屏

| 发布者 | 对象 | 状态 | 证据与当前义务 |
|---|---|---|---|
| 构造者 | 临界余量与最近点总变差 | 独立推导 | 凸投影给额外平方项；连续单值完整图实现圆周漂移。核对精确路径包络。 |
| 反驳者 | 去 Lipschitz 的积分证明 | 独立复核 | 用 G(t)=t²+b(t)² 的 Stieltjes 势，支持同一积分阈值；检验固定中点在急阶梯模下的失败。 |
| 查证与迁移 | 局部 DD 对照及冗余 KKT | 独立推导 | 查到 KL 可复用的充分侧；重复等式的乘子零空间给可观察的临界松弛模型。 |
| BOSS | 用同一查询的松弛更新 | 待交叉复核 | 附平方模 Lipschitz 的确定中点与无需此条件的随机全步/中点有不同适用域；补齐严格分离和反例。 |
| 构造者 | C513 精确投影尾 | 已复核 | [完整证明](../../topics/dd2/convex_target_integral_thresholds.md)给非单调余量级数、达到链及完整同胚。 |
| 反驳者 | F181 固定欠松弛 | 已复核 | [阶梯反例](reports/adversary.md)满足完整真残差与同一锚合同。 |
| 查证与迁移 | 抽象 KL、近平均与冗余 KKT | 有限范围完成 | [文献与模型](reports/translator.md)给先行方法的覆盖及未闭模型成本。 |
| BOSS | C514 混合更新与查询次数 | 已复核 | [完整证明](../../topics/dd2/critical_proximal_relaxation.md)与[复算](artifacts/verify_powers.py)；收束见 [DECISION](DECISION.md)。 |
| 反驳者与 BOSS | C515 最优标量混合 | 已复核 | [尖锐势降](../../topics/dd2/optimal_random_relaxation.md) 证明同查询数据下的双目标下界与固定分布唯一性。 |
