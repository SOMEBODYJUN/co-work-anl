# H-profile 在 AC 电网潮流中的完整应用说明

## 先给结论

当前证据支持的结论是：**我们已经在真实的公开 pandapower 主机里复现了“方程求解成功、但落到错误电压分支”的事件，并用 H-inspired branch guard 把这个事件拦住了。**

当前证据不支持以下更强说法：电网运营商一直没有任何办法；H 已经证明可以避免真实电网停电；H 已经在 IEEE 大系统和 GMD 工况上优于 MATPOWER continuation；或 H 已经带来经过测量的美元节省。

最准确的论文级表述是：

> 在同一 AC 潮流方程、同一 Newton 主机和同一残差容差下，如果存在一个已认证的高电压运行分支和一个替代分支，H 分支证书能够在候选解提交给后续安全分析之前拒绝离开高电压工作管的候选，并在唯一根控制上保持主机结果。

这是一项**分支身份认证**，不是新的潮流求解器，也不是 OPF、调度器或电网保护系统的替代品。

## 1. 电网里到底发生了什么

AC power flow 的主机求解的是节点有功、无功平衡方程。Newton 方法报告的核心条件是

\[
\|g(\theta,V)\|\leq \varepsilon.
\]

这个条件说明“候选点满足方程”，但不说明“候选点属于运营者想要的物理分支”。在非线性潮流中，同一组注入可能有高电压正常解，也可能有低电压替代解。后者同样可以有很小的方程残差。

这不是说电网每天都会因为 Newton 直接停电。成熟运营流程通常已经使用 warm start、运行限值、continuation power flow、灵敏度分析、N-1/N-k 检查和人工/自动复核。MATPOWER 的 `runcpf` 本身就是沿着带参数的解曲线做 predictor-corrector continuation，用来追踪电压稳定曲线和鼻点。genui{"citation":{"refs":["turn560783802search0","turn560783802search1"]}}

问题仍然存在于这些边界：

- 拓扑刚改变，普通 Newton 重新求解而没有完整 continuation 轨迹；
- GMD 或无功注入扰动把工作点推近电压稳定边界；
- 分布式、局部或批量重算只拿到一个低残差候选；
- 后续模块只看到“收敛”和“电压限值”，看不到候选是否仍在之前认证的运行分支上。

公开电力系统研究已经把 alternative solution 作为 GMD 分析中的实际问题：低电压或替代分支可能被误认为正常收敛，单纯残差或固定电压阈值不足以表达分支身份。genui{"citation":{"ref":"turn933293804search3"}}

## 2. 我们真正跑了什么

### 2.1 真实主机

实验使用 pandapower 3.5.6 的公开 API 和 Newton AC power flow：

- 两个 10 kV 母线；
- 一个外部电网 slack bus；
- 一个真实 line element；
- 一个负荷母线；
- `runpp(algorithm="nr")`；
- 固定残差容差和最大迭代次数；
- 高电压初值与低电压初值都由 pandapower 真实运行产生。

pandapower 文档公开了 Newton、Iwamoto Newton、fast-decoupled、Gauss-Seidel 等算法以及 `init_vm_pu` 初始化接口，所以这个实验不是手写方程的假模拟。genui{"citation":{"ref":"turn365147379search0"}}

### 2.2 四个臂

| 臂 | 做法 | 作用 |
|---|---|---|
| host | 直接接受 Newton 收敛候选 | 模拟普通主机输出 |
| residual-only | 只检查 AC 残差 | 隔离“残差信息”能做到什么 |
| H guard | 残差 + 高电压工作管距离 | 测试 H 的分支拒绝作用 |
| high-voltage reference | 从高电压初始化得到的参考解 | 作为安全分支参照 |

同一网络、同一负荷、同一算法、同一容差和同一候选流被四个臂重复使用。H 臂不是重新优化目标，也没有偷偷改动电网模型；候选离开高电压工作管时，它回退到已认证的高电压解。

### 2.3 真实 host 结果

每个线路参数做 20 个配对种子，测试了轻线路、名义线路和分支歧义线路。结果如下：

| 线路情形 | host / residual-only 错分支率 | host / residual-only 成功率 | H 成功率 | H 回退率 |
|---|---:|---:|---:|---:|
| light line | 0.350 | 0.650 | 1.000 | 0.350 |
| nominal line | 0.350 | 0.650 | 1.000 | 0.350 |
| branch ambiguity | 0.350 | 0.650 | 1.000 | 0.350 |

代表性的 branch ambiguity 两个根是：

| 候选 | 电压幅值 | 相角 | AC 残差 | residual-only | H guard |
|---|---:|---:|---:|---|---|
| high-voltage | 0.8341487 pu | -17.440° | \(1.61\times10^{-13}\) | 接受 | 接受 |
| low-voltage | 0.3227941 pu | -50.759° | \(1.67\times10^{-14}\) | 接受 | 拒绝 |

这个表就是 H 的应用价值：低电压候选的残差甚至更小，但它不属于预先认证的高电压运行分支。残差-only 无法区分，H 可以区分。

### 2.4 IEEE 控制结果

后来又加入了 pandapower 的 IEEE14 和 IEEE30 stressed-load controls。修正残差计算后：

- case14 的 load scale 1、2、3：主机收敛，残差低于 \(10^{-8}\) MVA，H 不误拒；
- case30 的 load scale 2、3：主机收敛，残差低于 \(10^{-8}\) MVA，H 不误拒；
- case14 scale 4 和 case30 scale 4 进入极端/不收敛或超容差控制区；
- 这些控制点只产生一个被观察到的收敛根，不能被包装成 H 的正面分支收益。

因此当前实验的逻辑是：**IEEE 控制证明 H 不应该在普通唯一根场景乱拦；两母线事件证明 H 在真正的双根场景会改变决定。**

## 3. “被你解决了吗？”的准确回答

### 已经解决的部分

在当前 host-level witness 中，已经解决了下面这个具体问题：

> 同一电网方程有两个低残差 Newton 根，其中一个是高电压运行分支，另一个是低电压替代分支；residual-only 接受错误根，H guard 在提交前拒绝错误根并回退到安全根。

这不是理论纸面上的根，而是 pandapower 的 `runpp` 真实输出。仓库中有原始脚本、CSV、JSON、Markdown 报告和 IEEE 控制结果。

### 尚未解决的部分

还没有证明：

1. 真实电网运营商普遍会以这个比例遇到错误分支；
2. H 已经优于 MATPOWER `runcpf`、VeraGrid continuation 或 PowerWorld 的现有替代根检测；
3. H 已经减少了真实调度费用、负荷切除、停电小时或设备损耗；
4. H 已经在 IEEE39/118、大规模 GMD 工况、拓扑故障和 N-1/N-k 组合上通过；
5. H 可以替代现有电网安全流程。

所以不能说“行业一直没解决，现在你彻底解决了”。更准确的说法是：**行业已有很多分支追踪和安全检查，但我们提出并初步验证了一个可以包在普通 Newton/局部重算外面的、可审计的分支认证层。**

## 4. H 理论在应用里到底起什么作用

对算子图边 \((y,v)\)，定义

\[
H_{y,v}(\tau)=
\frac{d(y+\tau v,S)^2}{\|v\|^2}-\tau^2.
\]

它不是额外训练出来的分类器，而是把一次近端/隐式更新的几何信息拆成三个读数：

- \(H(0)\)：当前点到目标分支的距离，体现真残差正则性；
- \(H'_-(\lambda)\)：沿候选方向的方向缺陷，体现局部斜率；
- 凹性 surplus：最近锚发生变化时留下的换锚能量。

在电网映射中，目标集合不是“所有 AC 根的并集”，而是

\[
S_{HV}=\{(\theta_{HV}(\ell),V_{HV}(\ell),\ell):\ell\in I\},
\]

也就是从已验证运行点沿 continuation 路径得到的高电压分支。候选 Newton 根要同时满足：

1. AC 方程残差足够小；
2. 候选仍在高电压分支的工作管内；
3. 分支距离和 profile surplus 没有超出预算；
4. 若失败，回退到上一认证点、缩小修正步或调用 continuation。

这解释了为什么普通残差不够：如果把 \(S\) 定义成所有根，错误根到 \(S\) 的距离也是零。应用必须先定义安全分支，再让 H 认证“候选是否还在这个分支上”。

## 5. SIAM Optimization 论文怎么写

当前 v2 稿件的工作标题是：

> **Sharp Distance-Profile Certificates for Complete Proximal Steps**

SIAM 主稿不应写成“我们解决了所有非单调 PPA”，而应写成下面这条清楚的逻辑链。

### 第 1 节：问题和贡献

说明残差、次单调方向和解集距离常被分开使用；本文发现同一条一维距离剖面可以同时表达它们，并给出 sharp one-step certificate。明确写出：这不是自动的 coverage、KL、finite-length 或 ADMM 定理。

### 第 2 节：共同对象

定义 \(H_{y,v}\)，证明凹性、抛物线下界，以及截距、左导数和凹性 surplus 的几何含义。这里回答导师追问的本质性质 \(M\)。

### 第 3 节：sharp profile theorem

在有限维闭凸目标集和明确强凹曲率条件下，给出两支最坏界和分段阈值 \(T_\kappa(L)\)。证明两支分别由不换锚的线性剖面和换锚的折线/凸锥剖面取等。这里是论文的数学旗舰结果。

### 第 4 节：coverage compiler

对指定 skew-coupled nonconvex--nonconcave saddle class，单独证明：

- resolvent 对每个输入有根；
- 零集和 true residual 可识别；
- 结论对完整 fiber 中每个 root 成立；
- 不是观察一条轨道后再补假设。

### 第 5 节：same-oracle comparison

在同一个 operator、同一个 step、同一个 zero set、同一个 proximal oracle 上比较 residual-only、angle-only 和 skew-aware certificate。严格比较只声称优于列出的 scalar baselines，不声称击败所有保留完整矩阵结构的专用分析。

### 第 6 节：边界和反例

说明 profile 本身不自动提供 coverage；距离收敛也不自动给出原轨道有限长。把边界写进正文，避免审稿人认为我们把 one-step 结论偷换成全局算法定理。

### 第 7 节：非孤立零集和选择律

展示 surplus 如何同时控制切向锚漂移和初始化依赖的解点选择。这一节体现“法向耗散和切向漂移由同一笔账连接”的核心思想。

### 第 8 节：应用和限制

当前 v2 已有有限感知 formation 的确定性机制验证。电网应用应在完成 continuation/GMD/IEEE 大系统实验后加入为独立应用节；在此之前，不能把两母线 host witness 写成电网产业结论。

### SIAM 论文真正能承诺的贡献

1. 一个精确的一维 profile 对象；
2. 一个 sharp、可取等的 two-branch one-step theorem；
3. 一个对指定 saddle class 的完整 coverage/true-residual compiler；
4. 一个同 oracle 的严格 scalar-baseline comparison；
5. 一个诚实的应用翻译：H 是分支认证层，不是万能求解器。

## 6. 电网应用报告怎么做

报告不能只放一张“高电压/低电压”表，而应按运营者能读懂的顺序组织。

### A. Executive summary

一句话：

> Newton 把两个根都判为收敛；H 在同一残差容差下识别并拒绝离开高电压运行分支的根。

紧接着写适用边界：这是 branch-certification witness，不是停电概率或美元收益测量。

### B. 运行流程图

```text
网络/负荷/拓扑输入
        ↓
现有 Newton 或 OPF 主机生成候选
        ↓
残差、运行限值、H 分支证书
        ↓
接受高电压分支 / 回退 / 缩小步长 / 调 continuation
        ↓
潮流安全分析、N-1、调度和控制
```

### C. A/B/C/D 对照表

每一行必须记录：同一 case、同一随机种子、同一初值、同一容差、候选根、残差、分支距离、是否回退、耗时。

| 对照 | 目的 |
|---|---|
| A host | 现有主机行为 |
| B residual-only | 只给残差时会发生什么 |
| C host + H | 加入 H 后分支决定是否改善 |
| D continuation reference | 防止把已有 continuation 的能力冒充成 H 独有 |

### D. 必须报告的指标

- wrong-branch acceptance rate；
- 正常分支接受率；
- fallback/restart 次数；
- AC residual；
- 高电压分支距离；
- 最低母线电压和低电压母线集合；
- dV/dQ 或 Jacobian 条件指标；
- continuation 步数；
- host 时间与 H 检查时间；
- 后续 redispatch/load shedding 代价；
- unique-root 控制中的 false rejection。

### E. 结果判定规则

只有同时满足下面条件，报告才能写“工程优势”：

1. B 接受了错误分支，C 拒绝了错误分支；
2. C 接受了正确高电压分支；
3. unique-root 和正常 continuation 控制中 C 不明显误拒；
4. H 的检查成本小于它避免的重算、完整 continuation 或错误分支后处理成本；
5. 与 D 比较后，明确 H 是节省 continuation 成本、补足局部重算，还是没有增益。

## 7. 下一版实验的硬门

当前结果足以作为真实 host 机制论文的第一证据，但还不够作为“电网运营级解决方案”。下一步必须按顺序完成：

1. 用 MATPOWER `runcpf` 或 VeraGrid continuation 生成真正的高电压分支 chart；
2. 在 pandapower IEEE14、IEEE30、IEEE39 或 MATPOWER 对应 case 上做负荷和无功扰动；
3. 加入 GMD-like reactive injection sweep；
4. 比较 host、residual-only、H guard、continuation reference 四个臂；
5. 每个 case 至少 30 个预注册配对种子；
6. 加入唯一根、正确 continuation 和极端不收敛的负控制；
7. 报告 H 检查成本、fallback 成本和后续 redispatch/load-shedding 代理；
8. 如果 H 只在两母线或特定初始化下有效，就把结论收窄，而不是扩大。

## 8. 当前仓库证据

- SIAM v2 主稿：[main.tex](../manuscripts/siopt_distance_profile_v2/main.tex)
- SIAM revision note：[SUBMISSION_NOTE.md](../manuscripts/siopt_distance_profile_v2/SUBMISSION_NOTE.md)
- 电网候选说明：[candidate_powerflow.md](candidate_powerflow.md)
- 真实 pandapower 脚本：[pandapower_real_host_experiment.py](../code/powerflow_branch/pandapower_real_host_experiment.py)
- 小网络真实 host 报告：[pandapower_real_host_report.md](../code/powerflow_branch/pandapower_real_host_report.md)
- IEEE14/30 控制和两根事件报告：[REPORT.md](../code/powerflow_branch/results/pandapower_ieee_branch_run/REPORT.md)

这套完整说明对应仓库提交 `55adcdf`，已经推送到 `research/ppa`。
