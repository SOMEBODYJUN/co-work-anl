# 资料范围与核验清单

本轮对照了原始论文，未把上传报告或用户粘贴的旧 AI 答复作为权威来源。这里记录当前能采用的范围；完整实读位置见两份 Astra 文献/博弈研究记录。

| 资料中的说法 | 本轮判断 | 对本题的用途与边界 |
| --- | --- | --- |
| Lawvere：无不动点的否定排除完备内部编码 | 可采用准确版本 | 若 E:A×A→B 的行能表示全部 A→B 函数，则每个 B→B 自映射有不动点。逆否给编码障碍；不是任何映射都不可能，也不直接说明市场无收益。原文定理及其有限积版本。 |
| Wolpert：两个“可区分”装置不能互相预测 | 必须限定 | setup-distinguishable 要求每对设定值可同时实现，不只是装置不同。定理1排除双向弱推断；可单向。强推断还含强制另一装置设定的要求。 |
| 宇宙最多一个强智能或全知主体 | 原说法过强 | §6.1 的唯一性针对指定装置族/待推断函数族上的 universal device；未保证存在。不能把定义里的“strong inference”直接等同智力。 |
| BK：逻辑全知仍无法装进全部交互信念 | 可用，但重写“完备” | 一阶语言下双向 assumption-completeness 不成立；assumption 是可能集恰等于该命题。并非证明论不完备。受限正语言有完备模型。原文定理5.4/5.7及第9–10节。 |
| Heifetz–Samet：不存在万有知识空间 | 必须指定类别 | 分割知识空间在指定态射下无统一接收模型；概率可测类型空间在另一篇同年论文中恰有终对象。两者不矛盾。 |
| Foster–Young：所有无限理性双方都无法预测 | 原说法过强 | 先固定依公共动作史的预测规则，允许私有收益与逐史最优，结论针对特定私有扰动族。准确预测的是下一期混合分布，不是一次抽签。不能删掉规则、信息和扰动量词。 |
| Nachbar：可学性、丰富策略类与最优反应封闭冲突 | 可作准确条件路线 | 2005文定理1使用弱可学性、CSP丰富性和一致近优条件，不是任意神谕在每一条路径都学不会。 |
| Milionis 等：排除所有确定性动力学收敛 | 需要实质收窄 | 采用论文自己的 Nash-stationarity 与 Nash-convergence：连续自治动态、固定全部均衡、具有指定连续 Lyapunov 函数。后者在各均衡连通分支常值、在外严格下降。不能扩成任意神谕无法选点或任意意义的逐点收敛。 |
| Aumann：同先验就无收益/无交易 | 不能这样采用 | 同先验且后验成为共同知识时，相关后验相等；不是单靠同模型就无收益。 |
| Milgrom–Stokey：共享 AI 必然没有交易 | 不能这样采用 | 原论文假设事前 Pareto 最优分配等，后续信息与交易的可行/个体理性成为共同知识。存在其他交易动机时不能直接使用。 |
| Kleinberg–Raghavan：更准共享模型必然使市场变差 | “必然”须删 | 特定竞争筛选模型存在精度区间，使个体采用而总福利更差；不是一切更准模型都更差，也不是人能永久战胜无噪神谕。 |
| Sion–Wolfe：下值1/3、上值3/7 | 博弈线已核指定例 | 依赖特定不连续支付和允许的混合策略。对 ε-均衡，若双方偏离收益均≤ε，则极小极大差≤2ε；因此 ε<1/21 时不存在该意义的 ε-均衡。不得推广到有限零和。 |
| Myerson–Satterthwaite：最优效率84.375% | 有严格条件，非普遍常数 | 9/64与1/6之比来自特定独立均匀双边贸易、参与/预算/激励合同。没有在本轮正式对象中采用这一数字；不能把“逻辑全知”说成能看到私有估值。 |
| 无限完全信息博弈在 ZFC 下可能无必胜方 | 可作为后续集合论线索 | 对象、胜集和纯必胜策略要写清；无必胜方不等于无随机保证，也不表示人类可以赢。Borel决定性和AD/AC的具体关系另立子题。 |
| 新公理、AFA、Ludics 能防 AI | 没有这条推论 | 循环对象、行为等价或更强决定性改变表达/存在性。若人和AI同样可用，未制造物种差异。 |
| ZFC句子代数可数无原子 | 研究解读给出条件证明 | 指全部句子模可证等价的 Lindenbaum–Tarski 代数，须假设一致性等。只取公理全落在顶元；可数不等于可决定。非本轮结构极限的主证据。 |

## 尚未逐条复核的来源和数字

上传报告中 2026 年的模型实验百分比72/31、27/4，约2个独立投资者、5.7倍冲击，以及新增同调论文、有限匹配PoA=2、声称绕过显示原理的2026机制论文等，均保留原文但**未成为本轮已证节点**。本轮没有据检索未命中断言论文不存在。后续若实际采用，须定位原论文、样本、版本与准确假设。

忙碌海狸状态数、停机归约、量子谱隙算法不可判定、PPAD/PSPACE、逻辑归纳的计算预算，只作原报告的背景记录。本题不据它们解释无限能力主体的结构限制。

## 已打开的一手来源

1. Lawvere, *Diagonal Arguments and Cartesian Closed Categories*：https://www.its.caltech.edu/~matilde/LawvereDiagonalArgCartesianClosedCats.pdf
2. Wolpert, *Physical limits of inference*：https://arxiv.org/pdf/0708.1362
3. Brandenburger–Keisler, *An Impossibility Theorem on Beliefs in Games*：https://people.math.wisc.edu/~hkeisler/itbg-08-03-06.pdf
4. Abramsky–Zvesper：https://arxiv.org/pdf/1006.0992
5. Heifetz–Samet, *Knowledge Spaces with Arbitrarily High Rank*：https://www.tau.ac.il/~samet/papers/high-rank.pdf
6. Heifetz–Samet, *Topology-Free Typology of Beliefs*：https://www.tau.ac.il/~samet/papers/topology-free.pdf
7. Foster–Young, *On the impossibility of predicting the behavior of rational agents*：https://repository.upenn.edu/bitstreams/ad52d1e3-3217-4098-8661-c10c64a9d430/download
8. Nachbar, *Beliefs in Repeated Games*：https://www.eecs.harvard.edu/cs286r/courses/spring06/papers/nachbar_brp05.pdf
9. Milionis–Papadimitriou–Piliouras–Spendlove，2023期刊版：https://pmc.ncbi.nlm.nih.gov/articles/PMC10576106/ （博弈线实读定义1与定理1–4）。2022预印本：https://arxiv.org/pdf/2203.14129 （不同版本不可混作相同定义）。
10. Milgrom–Stokey： https://web.stanford.edu/~milgrom/publishedarticles/Information%20Trade%20and%20Common%20Knowledge.pdf
11. Kleinberg–Raghavan, *Algorithmic monoculture and social welfare*：https://pmc.ncbi.nlm.nih.gov/articles/PMC8179131/

这些资料支持各自的条件结论，尚未形成一个把所有壁垒等同的统一定理。
