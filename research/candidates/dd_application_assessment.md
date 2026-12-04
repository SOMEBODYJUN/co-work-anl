# DD1–DD3 的应用调查

本页记录首次筛选。后续证明和四组仿真见[有限感知网络的隐式分支认证](dd_application_classes.md)。有限感知网络已能证明整类的连通分支存在和剩余位移界，且能在同一方程中辨别零残差的断连根。摩擦接触仍是高精度性能验证方向。

优先验证刚体库仑摩擦接触的高精度求解。这个场景已有近端算法、公开算例和性能对照，也确实用到了选步和内层停机。DD 能提供的是原算子的解存在性、下降和误差证书。本次在公开算例上确认了一个模型接口差异，在库内合成模型上测到了计算量差异。工程算例的 DD 误差界和性能对照仍未闭合。

## 三个结论怎样进入求解器

| 内容 | 工程问题 | 使用条件 |
| --- | --- | --- |
| [DD1](../topics/dd2/core.md#dd2-linear-recovery) | 在线性误差界下给统一收缩门。用 [C455](../topics/dd2/inexact.md#dd1-observable-margin) 接受达到指定精度的近似根，省掉过度内迭代 | 同一原图的距离误差界、最近输入零锚下界、真实图值和工作窗 |
| [DD2](../topics/dd2/core.md#dd2-main-theorem) 与 [C479](../topics/dd2/parameter_selection.md#dd-parameter-inversion) | 由目标下降曲线反求可接受的步长，配合累计位移判断何时可停机或继续留在认证区 | 原算子残差与到解集距离之间的误差模。近端参数改变时，缺陷证书须在所选参数上有效。续接和有限长度另需覆盖和预算 |
| [DD3](../topics/dd2/global_proximal_solvability.md#dd3-global-coverage) | 区分“求解器没找到根”和“隐式方程没有根” | C477 直接适用于有限维、全域非空值及相应拓扑条件。接触算子的定义域为摩擦锥，下文用约束变分不等式补这一环 |

单步的自由类锐性给定了所用信息下的最坏值。固定模型可保留接触模式、法切分量和矩阵结构以求更紧的证书。库内 [C320/C322](../canonical/ppa_native_alignment_and_transverse_test.md#native-strict) 已有方向信息严格胜过标量球的见证。

## 库仑摩擦接触

### 公开算法表现

Acary、Brémond、Huber 的 §9.4 和 §10 报告，高精度 \(10^{-8}\) 的多组刚体算例（Bridge_PR、Chain、Capsules、BoxesStack）中，近端算法总体表现出效率和稳健性优势。柔性满秩例常由直接非光滑 Newton 占优，多组精度 \(10^{-4}\) 的刚体例由 NSGS 占优。作者的 Algorithm 8 已写出未松弛 PPA 的同型子问题、内层容差和随步调整的 \(\alpha=1/\lambda\)。Siconos 有对应求解实现。公开对比属于既有方法，DD 的验证必须在此基线上增加可测收益。[论文 §6.2–6.4、§9.4、§10](https://tripop.inrialpes.fr/people/acary/publications/Acary_Bremond_Huber.pdf) · [FCLIB](https://frictionalcontactlibrary.github.io/) · [Siconos API](https://nonsmooth.gricad-pages.univ-grenoble-alpes.fr/siconos/reference/index.html)

### 原模型与正则化位置

记 \(K\) 为摩擦锥直积，\(y\) 为接触反力或离散冲量，\(v=Wy+q\)，\(G(y)=v+g(v)\)，其中每个接触的 \(g_i(v_i)=(\mu_i\|(v_i)_T\|,0,0)\)。取 \(F=G+N_K\)。原始问题为 \(0\in F(y)\)。若输入为 \(x\)，DD 的真实近端步解
\[
0\in Wy+q+g(Wy+q)+\alpha(y-x)+N_K(y).
\]
在 Siconos 源码所核路径，先修改 \(W\) 的对角项和 \(q\)，再调用原摩擦问题的内层求解器。故内层使用 \(g(Wy+q+\alpha(y-x))\)。差值在滑动分量发生变化时可能非零。已有实现可作为工程基线。比较纯容差收益则应固定同一个原图子问题，内层也固定。[公开公式 §2、§4.1、§6.2](https://tripop.inrialpes.fr/people/acary/publications/Acary_Bremond_Huber.pdf) · [Siconos 固定版本的实现](https://github.com/siconos/siconos/blob/12e5bd0ef1f1496ffd836cfbed5959c712cafa4f/numerics/src/FrictionContact/fc3d_proximal.c#L277)

用公开的单接触文件 \(\mathtt{FrictionContact3D\_1c.dat}\)，取 \(x=0,\alpha=10,\gamma=1/(\|W\|_2+\alpha)\)。用同一个投影自然映射和 SciPy 求根。两个方程各自的残差均小于 \(10^{-12}\)。将 Siconos 式正则化的输出代回原 PPA 方程，投影残差为 \(1.4065254\times10^{-4}\)，法向反力两结果分别约为 \(0.03964828\) 与 \(0.03949170\)。这里用 SciPy 重建两条方程。数据和排序固定，未运行 Siconos 的完整求解器。[单接触文件](https://github.com/siconos/siconos/blob/12e5bd0ef1f1496ffd836cfbed5959c712cafa4f/numerics/src/FrictionContact/test/data/FrictionContact3D_1c.dat)

另外读取两个公开仿真快照。以 \(10^{-10}\lambda_{\max}\) 为阈值，BoxesStack 的 \(156\times156\) 对称部分有 78 个正特征值过阈，Capsules 的 \(828\times828\) 对称部分有 549 个。Capsules 的相对 Frobenius 非对称度约为 \(1.96\times10^{-4}\)。这是选取的两个快照上的谱诊断。应用中应确认 \(W\) 的构造与数值边界，不能以同一个强单调常数替代所有接触工况的误差界。[算例目录](https://github.com/siconos/siconos/tree/12e5bd0ef1f1496ffd836cfbed5959c712cafa4f/numerics/src/FrictionContact/test/data)

### 可直接使用的实现接口

若 \(W\) 的对称部分半正定，可用标准的变分不等式有界球论证保证原 PPA 子问题对每个 \(x\) 和 \(\lambda>0\) 有根。对 \(y\in K\)，令 \(T(y)=G(y)+(y-x)/\lambda\)。由 \(y^\top g(v)\ge0\)，得
\[
\langle T(y),y\rangle\ge \frac{\|y\|}{\lambda}
\bigl(\|y\|-\|x-\lambda q\|\bigr).
\]
在 \(K\cap\overline B(0,R)\) 取投影不动点，\(R>\|x-\lambda q\|\)。以 \(0\) 测试其变分不等式，排除球面。内点解对 \(K\) 上的任意测试方向都有效，故为原子问题解。用同一不等式得每个根均满足 \(\|y\|\le\|x-\lambda q\|\)。这提供存在性和全根位置帽。指定局部窗和收敛还要继续验证。

内层的任意试探点 \(z\) 可通过一次投影生成真实图对。对任意 \(\gamma>0\)，计算
\[
y=P_K(z-\gamma T(z)),\qquad n=(z-y)/\gamma-T(z)\in N_K(y),\qquad w=G(y)+n\in F(y).
\]
因此可直接评价 C455 的 \(\|y+\lambda w-x\|\) 及 \(\lambda\|w\|\)，其中
\[
y+\lambda w-x=(1-\lambda/\gamma)(y-z)+\lambda(G(y)-G(z)).
\]
真实误差界使用 \(r_F(y)=\operatorname{dist}(-G(y),N_K(y))\)。对可行 \(y\)，原问题的投影自然残差满足 \(\|y-P_K(y-\gamma G(y))\|\le\gamma r_F(y)\)，来自投影的非扩张性。若能从接触结构证明 \(d(y,S)\le\chi(\|y-P_K(y-\gamma G(y))\|)\) 且 \(\chi\) 非减，便得到 DD 用的 \(\psi(\rho)=\chi(\gamma\rho)\)。下一道门是在同一数据窗由黏着、滑动、分离等模式核实这个误差界与锚缺陷，覆盖模式切换及允许根。样本估计不能作为全窗证书。

## 同求解器成本复算

用 [C455 的 RM11–RM13](../topics/dd2/inexact.md#dd1-observable-margin)，固定 \(\lambda=\ell=1\)、目标 \(\kappa=19/20\)、初值 \((1,0)\)、外停机距离 \(10^{-8}\)。相同内层迭代每次从当前外层输入开始。旋转伸缩不变性使内层停机次数在每个非零外步相同。I13 比较值采用其最佳充分系数的极限 \(3/16\)，对该基线更有利。这个模型中两条规则实际都达到每步 \(\kappa\) 目标。

| 停止规则 | 相对容差 | 每外步内更新 | 外步 | \(F\) 调用 |
| --- | ---: | ---: | ---: | ---: |
| C455 | \(15/76\) | 8 | 53 | 477 |
| I13 的极限 | \(3/16\) | 9 | 70 | 700 |

该例少了 \(31.9\%\) 的 \(F\) 调用。线性合成模型已由仓库 [C283](../../CLAIMS.md#c283) 给出同一容差，直接求解线性系统也是更强的工程对照。这里证实的是两条指定停止规则的成本差异。外部已有 Solodov–Svaiter 的单调 HPE 相对容差，以及 ICLR 2025 的非单调弱 Minty 情形误差修正和复杂度。后者与原样更新 \(x^+=y\) 的 DD 证书须在各自适用类和相同成本下对照。[HPE](https://pages.cs.wisc.edu/~solodov/solsva99Teps.pdf) · [非单调基线](https://proceedings.iclr.cc/paper_files/paper/2025/hash/7f44f98e5e70dea605d0c5baca231c58-Abstract-Conference.html)

## 另外两个应用入口

| 方向 | 已有证据 | 优先级依据 |
| --- | --- | --- |
| 多智能体或粒子速度对齐 | [C322](../canonical/ppa_native_alignment_and_transverse_test.md#native-alignment) 已对原 Cucker–Smale 场的全隐式离散证明所有根的条件性收敛，且同一算例存在不同根导致聚集或分离。对真实鸟群，GPS 研究报告了领导层级，超出本仓库的对称通信核。 | 适合展示全部根和尾长的价值。该模型本身也有直接耗散证明。先用可控通信网络验证根选择、最终位置与显式/半隐式基线。[原模型](https://home.ttic.edu/~smale/papers/flock.pdf) · [GPS 实证](https://pubmed.ncbi.nlm.nih.gov/20376149/) |
| 非单调博弈及成像反问题 | 循环 Nash 模型有近似全输出证书，也由经典逆亚单调/收缩恢复。相位恢复有锐性和 prox-linear、次梯度等算法及成像实验。原问题的驻点还需与目标解集分辨。 | 先找到旧证书失败而 DD 仍可按原变量低成本认证的具体模型。相位不唯一或存在旋转分量本身不足以证明性能优势。[仓库筛选](inexact_application_selection.md) · [相位恢复对照](https://arxiv.org/abs/1711.03247) |

对摩擦接触的下一次对照，选 BoxesStack 与 Capsules 的高精度子集，并保留一个较易的算例。第一组用同一原图算法和内层，比较当前残差规则与 DD 规则。第二组对照现有 PPA-NSN、直接非光滑 Newton 和 NSGS。在相同原问题残差、动力学可行性和初值下，记录成功率、累计内层线性求解和矩阵乘法次数、认证成本及总耗时。遇到锚缺陷或误差界无法认证的模式，记录失败比例和具体机制。通过这个比较才能判定额外证书在真实仿真负荷下是否省成本。

<a id="reproduction"></a>
## 复现

使用 Python 3.12.16、NumPy 2.3.5、SciPy 1.17.0。单接触求根和谱诊断用 binary64，停止规则的齐次迭代用 80 位 Decimal。固定输入，无随机种子。公开算例来自 Siconos 提交 \(\mathtt{12e5bd0ef1f1496ffd836cfbed5959c712cafa4f}\)，三个测试文件的 Git blob 依次为 \(\mathtt{18e8114a71af1f1b5a547d82801dfce93e9dd0b8}\)、\(\mathtt{f7517a1321c2bcfe2d390c38796746be37d69b9d}\)、\(\mathtt{dc35890aaec9e7fe98a72530828cd5b3ed071d84}\)。运行输出中的实际最终距离依次约 \(7.9259771\times10^{-9}\) 和 \(9.7100629\times10^{-9}\)。[复算程序](../code/dd_application_probe/verify.py)

~~~sh
OPENBLAS_NUM_THREADS=1 python research/code/dd_application_probe/verify.py \
  /path/to/siconos/numerics/src/FrictionContact/test/data
~~~
