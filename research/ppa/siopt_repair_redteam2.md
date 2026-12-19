# SIAM 修复稿第二轮反方验收清单

## 0. 本轮裁决对象

本清单针对一个假定已经加入两项修复的候选版本。

1. 有一个从原始算子数据编译出 coverage、profile、真残差和收敛前件的上游编译定理。
2. 有一个声称在同一对象、同一 oracle 和同一目标下严格优于现有基线的应用。

这两项名称本身不构成证据。只有把原始对象、量词、输出纤维、残差、oracle 成本和基线条件逐项固定，修复才可能关闭第一轮的五个阻断。若以下任一硬门失败，结论最多是条件性的一步 profile 引理，不能恢复“统一 PPA 理论”或“超越现有理论”的主张。

本文件只作反方验收，不修改主稿的任何措辞或定理。

## 1. 先固定对象和量词

候选稿必须在编译定理前给出以下对象，且应用中只能使用同一版本。

- 设 (F:\mathcal H\rightrightarrows\mathcal H)，
$$
  Z:=\operatorname{zer}F=\{y:0\in F(y)\},qquad
  r_F(y):=\inf_{w\in F(y)}\|w\|.
$$
- 对固定 (lambda>0)，定义完整 resolvent 纤维
$$
  \mathcal R_lambda(x):=\{(y,v):v\in F(y), x=y+\lambda v\},qquad
  J_lambda(x):=\{y:(y,v)\in\mathcal R_lambda(x)\text{ for some }v\}.
$$
- “完整 coverage”必须写成
$$
  \forall x\in X,\quad J_lambda(x)\ne\varnothing,
$$
  其中 (X) 是明确的输入集，而不是一个没有定义的“工作邻域”。
- “全部 roots”必须写成对每个 ((y,v)\in\mathcal R_lambda(x)) 的全称结论。若只选一个根，必须称为 selected relation，并且不得将其称为完整 PPA 或完整 resolvent。
- profile 的 (S) 必须与应用中的目标身份分开登记。若主张 (S=Z)，必须证明双包含。若只知道 (S\subsetneq Z)，则所有 (y\in Z\setminus S) 都是零残差测试点。
- 每个 profile 结论都要说明是对所有 graph pairs ((y,v)) 成立，还是只对某个可测选支成立。选支结论不能自动升级为 (r_F) 结论。

最低可接受的符号合同是把 (X)、(lambda)、(F)、(S)、(mathcal R_lambda(x))、(J_lambda(x)) 和 quantifier scope 放在同一个定理中，而不是散落在应用段落中。

## 2. 上游编译定理的硬验收门

### C0. 原始数据门

编译器的输入必须是应用实际给出的 (F) 数据，例如 (F(y)=Dy+mathcal E(y)) 的矩阵、纤维、半连续性和谱门。不能把 coverage、真实 EB、近端输出窗口或 (H) 直接作为输入后又称为“由原模型编译”。所有常数都要说明由哪些模型数据计算，是否需要知道 (d(y,S))、精确 resolvent 根或未来轨道。

**击穿方法。** 若给定一条已经生成的轨道，事后令 (h(t,s)) 足够大，任意轨道都能满足 profile 不等式。这类 (h) 没有编译意义。编译定理必须在运行前由原始数据产出，并在未选根的情况下仍然有效。

### C1. 全 coverage 门

必须证明对目标输入集的每个 (x)，完整纤维 (J_lambda(x)) 非空。证明允许使用的条件、输入集边界和闭性都要显式列出。只证明一个连续选支存在、只在整数层有根、只在管内定义关系、或只对算法当前的输入成立，都不算完整 coverage。

**反例 1，奇异 Minty 映射。** 在 (mathbb R) 取
$$
F(y)=-y/\lambda.
$$
此时 (Z=\{0\})，而 (x=y+\lambda F(y)=0) 对所有 (y) 恒成立。因此 (J_lambda(0)=mathbb R)，且 (J_lambda(x)=\varnothing) 对每个 (x\ne0)。任何省略奇异值门的全域 coverage 声明都被击穿。若编译定理排除此例，必须在定理前件中明确排除，并在应用中核验该门。

**反例 2，管内空关系。** 若候选稿先把关系限制在 (U) 内，再把 (U^c) 的图值定义为空，那么它得到的是一个人工的允许子关系。必须另行证明原始全域 (F) 的所有 roots 均在 (U)，否则不能把管内 coverage 写成原 PPA coverage。

### C2. 全部 resolvent roots 门

非单调问题中，同一个 (x) 可能有多个输出根。编译定理必须同时证明根存在、根的完整枚举或对所有根统一给出结论。一个 Brouwer 根、Newton 选中的根或内层求解器返回的根都不代表全部 roots。

**反例 3，单值非线性远根。** 取
$$
F(y)=y e^{-y^2},qquad \lambda=10,qquad x=3,qquad S=\{0\}.
$$
方程 (x=y+\lambda F(y)) 有三个实根，数值为
$$
 y_1\approx0.2951015331,quad y_2\approx1.5309787697,quad
 y_3\approx2.9962175520.
$$
对应的 (v=F(y)) 约为 (0.2704898467,0.1469021230,0.0003782448)。若只检查第一根，第二根和第三根会被静默漏掉。第三根还显示了“输出远离 (S) 而 true residual 很小”的危险。任何局部 EB、距离收缩或物理步长结论都必须对三个根逐一核验，或证明其余根不在声明的输入窗内。

### C3. 真残差门

所有 residual 结论必须使用
$$
 r_F(y)=\inf_{w\in F(y)}\|w\|,
$$
而非所选 graph value 的 (|v|)。对于每个 resolvent pair，候选稿应给出
$$
 d(y,S)\le \psi(r_F(y))
$$
的完整量词，并说明评价窗。若只证明 (d(y,S)\le\psi(\|v\|))，那是 selected-value 估计，不是真 EB。

**反例 4，非线性多值残差。** 取
$$
 F(y)=\{y,y^3\},qquad S=\{0\}.
$$
在 (0<|y|<1) 时
$$
 r_F(y)=|y|^3,
$$
但选取 (v=y) 会把 residual 写成 (|y|)。于是虚假的线性 EB
$$
 |y|\le L\,|v|
$$
不能替代所需的
$$
 |y|\le L,r_F(y)=L|y|^3.
$$
后一个不等式在任何固定 (L) 下都失败。若编译器把此模型排除，必须在假设中排除它并且不能再用“所有多值模型”措辞。若保留该模型，必须以 (r_F) 而不是选支范数重做全部 profile 和收敛结论。

### C4. 每个 graph pair 的 profile 门

对 (q_{y,v}) 和 (H_{y,v}) 的每个不等于零的 graph pair，必须说明 (S)、参数窗和曲率条件均相同。若同一个 (y) 有多个 (v)，不能把某一支的 (H) 当作该 (y) 的唯一 profile。对 (v=0) 的根，原 profile 公式没有定义，必须单独证明该根属于 (S) 并验证吸收性。

**反例 5，选快支掩盖坏支。** 取
$$
F(y)=\{y,-2y\},qquad \lambda=1,qquad S=\{0\}.
$$
每个 (x\ne0) 都有两组 resolvent pairs
$$
(y,v)=(x/2,x/2),qquad (y,v)=(-x,2x).
$$
第一支把距离缩为 (|x|/2)，第二支保持距离 (|x|)。两支的 true residual 都满足 (r_F(y)=|y|)，所以失败来自遗漏 root，而不是残差定义。只在第一支上验证 profile 会错误地产生“所有输出收缩”。

### C5. 零集身份门

必须证明 (S=Z)，或者将定理明确写成相对于指定 (S) 的条件性结论并排除 (Z\setminus S)。不能使用“(S\subseteq Z)”后再在零残差处调用严格 EB。

**反例 6，目标子集不是零集。** 取单值
$$
F(y)=y(y-1),qquad S=\{0\}.
$$
在 (y=1) 时 (0\in F(1))，所以 (r_F(1)=0)，但 (d(1,S)=1)。输入 (x=1) 的 resolvent 根包含 (y=1)，且 (v=0)。任何声称对完整零残差成立的 EB、距离收缩或 (H)-profile 结论都被击穿。最低修复是把目标改成 (Z=\{0,1\})，或在定理前件中强制 (S=Z) 并对所有应用验证。

### C6. 零输入和零速度门

候选稿不得用 (v\ne0) 的 profile 假设掩盖 (v=0) 的 resolvent 根。必须证明
$$
0\in F(y)\Longrightarrow y\in S,
$$
并说明算法在 (x\in S) 时不会把零点送到 (S) 外的输出。此项与 C5 分开登记，因为即使 (S=Z)，完整 coverage 仍可能在零输入产生多根，且 profile 的分母 (|v|^2) 为零。

### C7. completion 保真门

若编译器使用 Hilbert embedding、Kirszbraun 扩张、LMI 或 profile completion，必须逐项证明扩张后的对象保留以下身份。

- 原始 (F) 的图和所有 roots。
- (S=Z) 的零集身份。
- 完整 (r_F) 和 true EB。
- 评价窗、曲率方向及所有物理步长约束。
- 原始 oracle 能够返回的输出，而不是仅存在于扩张图中的虚构输出。

只保持一个差预算 (|Q(C(p)-Az)|^2\le K(p,q)) 不足以推出以上任一项。

**反例 7，非条件负定预算。** 取
$$
 p_0=1/2,quad p_1=0,quad p_2=1,quad
 a=(-1,1/2,1/2).
$$
对 (omega(t)=t) 的平方预算有
$$
\sum_{i,j}a_i a_j\omega(|p_i-p_j|)^2=3/8>0.
$$
因此不能无条件声称存在相应 Hilbert 嵌入。编译定理必须把条件负定或等价的截面条件列为输入假设，并在应用中验证，而不能把一般非负模直接完成。

### C8. 状态和可执行性门

编译定理产出的 (H)、(Theta)、窗口和步长必须在算法运行前可计算或有明确的半代数、解析证书。若它们依赖未知的 (d(x,S))、未计算的最近锚、全部 roots 的事后比较或未来轨道，则只是存在性证明，不是可执行规则。

对多值模型，若采用联合 profile，必须给出状态合同。每一条外包络边都要说明由同一原始 graph 实现，或明确它只是安全外松弛。不能把不同根的最坏值独立拼接成不可实现的路径，再声称 Bellman 势是实际轨道的长度。

### C9. 窗口和远根门

若结论只在 (U) 或 (B_R(S)) 中成立，必须证明
$$
 x^k\in U\Longrightarrow y^k\in U
$$
对所有 roots 成立，且 (U) 的边界不被远根穿出。不能由算法选择的一支留域替代全纤维留域。任何“管外关系为空”的写法都要在标题和摘要中标为允许子关系。

## 3. 曲率、移动核和应用接口的附加攻击

### C10. 曲面曲率门

若修复把 affine profile 的结论推广到一般 (C^2) 零流形，必须包括 shape operator 影响并限制曲率指数。单位圆内侧的模型
$$
 y=(1-q)e_r,qquad w=-mq e_r+\tau q^\gamma e_\theta
$$
满足
$$
 |y+\lambda w|^2=[1-(1+\lambda m)q]^2+lambda^2\tau^2q^{2\gamma}.
$$
当 (gamma<1/2) 时，(q^{2\gamma}) 项压过 (O(q)) 法向余量。缩小管半径不能修复该失配。最低版本必须限制 (gamma\ge1/2)，在临界点另加系数门，并处理远根。

### C11. 移动 SPD 门

若修复保留移动核，固定核的 profile 定理不能直接套用。显式反例为
$$
F=I+3J,quad J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\quad \lambda=0.1,
\]
每一步取以 ((x,Jx)) 为基的
$$
 M_x=\operatorname{diag}(1,0.1).
$$
精确更新为
$$
 y=\frac{20I-30J}{31}x,qquad
 \frac{\|y\|}{\|x\|}=\frac{\sqrt{1300}}{31}>1.
$$
因此强单调、零误差和统一 SPD 谱界仍不足以保证距离收缩。必须加入相邻核比较、共同度量或一个统一 Lyapunov 条件，并逐步证明。

### C12. 应用接口门

每个应用都必须把编译器的输入和输出逐项实例化。尤其要检查以下两类当前稿件接口。

- saddle 应用的 (S=\{0\}) 使每个固定 graph pair 的 (H) 实际上是 affine。若严格优势来自 skew-coupling 的向量下界，而不是 profile 的新机制，必须明确把它归为独立结构定理，不能把同一常数包装成 H-profile 优势。
- critical Chambolle--Pock 应用必须先给出一个固定的 (F) 和 (lambda)，证明 reduced update 对所有状态真的是 (x-y\in\lambda F(y))。还要把内层求解 (v+\nabla h(v)=pz)、梯度访问、停止误差和原始变量恢复的成本计入 oracle。只在 reduced scalar recurrence 上收敛，不能自动得到一个与 PPA baseline 同 oracle 的比较。

## 4. 同 oracle 严格优势的反方验收

### O0. 先写 oracle transcript

候选应用必须列出一次迭代调用的完整 transcript。

| 项目 | 必须固定 |
| --- | --- |
| 图对象 | 同一个 (F) 或同一个 saddle/splitting 图，不能换成代理图 |
| 输入输出 | 同一个 (x)、(y)、所有 (v\in F(y)) 的返回规则 |
| 步长与范数 | 同一 (lambda)、预条件、内积和停止容差 |
| 目标 | 同一个 (S=Z) 或同一个完整零集 |
| 访问成本 | 图查询、梯度、投影、内层 resolvent 和最近点计算全部计入 |
| 保证范围 | 同一输入窗、同一概率或确定性量词、同一 root scope |

如果 candidate 取得更好的数字却改变了任何一列，不能称为 strict same-oracle advantage。

### O1. 基线条件矩阵

至少要逐项列出 Rockafellar PPA、metric-subregular PPA、weak-Minty/cohypomonotone 或 semimonotone PPPA、Luke--Tam generalized monotonicity，以及 KL/Fejer 后端在同一对象上的前件和结论。每个比较都要标出条件是等强、严格更强还是不可比。不能将自己的一个显示充分条件当作“现有理论”。

### O2. 严格性 witness

必须给出一个固定的 (F,S,lambda) 和输入窗，使

1. baseline 的全部前件在该对象上成立，或已证明某个 baseline 门确实失败。
2. candidate 的全部编译前件、coverage、全根和 true EB 成立。
3. candidate 允许的步长区间、最坏距离率、总长度、停止精度或 oracle 次数中至少一项严格更好。
4. strict inequality 在解析证明中成立，不以有限网格或四舍五入为证据。

若 candidate 只显示“自己的常数小于自己推导的 scalar bound”，却没有把 scalar bound 映射为一个已有定理在同一对象上的完整前件，O2 失败。

### O3. 反写 identity test

在 (F=I)、(S=\{0\}) 时，
$$
J_lambda(x)=x/(1+\lambda),
$$
profile 是一个没有 anchor switching 的二次对象，结论必须退化为标准 PPA 的 Fejer/ resolvent 结论。若所谓严格优势仍声称存在，通常说明基线改变了对象或隐藏了 oracle 成本。

在 (F(y)=\{y,-2y\})、(lambda=1) 时，任何只选 (y=x/2) 的优势都不合格，因为同一 oracle 返回的另一根 (y=-x) 不收缩。该模型是检验“selected relation 冒充 full relation”的固定回归测试。

### O4. 文献同对象映射

对于每个声称优于的先行结果，必须把本稿的 (F)、(S)、(lambda)、norm、coverage、residual、root scope 和 oracle access 映射到先行定理的符号。若比较中偷偷改成不同图块、不同零集、不同内层精度或不同输出选支，则只能称为条件不可比，不能称为严格优越。

## 5. “只是重写”测试

以下测试全部通过后，才有资格称 profile 带来新机制。

1. **恒等算子测试。** 在 (F=I) 和 affine (S) 上，逐式化简 (H=q-\tau^2)、残差门和距离率。若它们逐字回到标准 Fejer/EB 证明，这一类只能作为 sanity check。
2. **零集为一点测试。** 在 saddle 应用中 (S=\{0\})，每个 (H_{y,v}) 是 affine。若严格优势完全来自已有 skew-symmetric norm inequality，必须把贡献归入 skew 结构，而不是宣称 profile 的 anchor-switching 新机制。
3. **已知后端测试。** 若主证明最终只用 (d(y,S)\le\psi(r_F(y)))、(d(y,S)\le\rho d(x,S)) 和可和尾和，那么它与已有 quasi-Fejer、Caristi 或 metric-subregular 后端的差异必须在原始数据生成器或 sharp counterexample 上体现。换符号不能算新定理。
4. **基线反向测试。** 将 candidate 的常数代入 baseline 的最强已知门。若 baseline 在相同对象和 oracle 下已经给出相同或更强结论，strict claim 必须删除。

## 6. Major Revision 关闭标准

### 6.1 必须完成的数学义务

以下项目全部为硬门。

- **M1 原始类闭合。** 给出一个明确的原始算子类、定义域、图闭性或半连续性、纤维条件、零集和步长域。
- **M2 编译定理。** 从这些原始数据推导完整 coverage、所有 roots 的几何界、真残差 EB、profile 曲率和可和势。不得把任何一个目标结论作为前件。
- **M3 全纤维审计。** 对应用中的每个 (x) 和每个 ((y,v)\in\mathcal R_\lambda(x)) 验证结论，另行处理 (v=0)。
- **M4 零集审计。** 证明 (S=\operatorname{zer}F)，或明确收缩主张并排除目标外零点。
- **M5 多值量词。** 对 (F(y)) 的全部值使用 (inf) 定义 (r_F)，说明 graph pair、输出根和选支三种量词不能互换。至少提供一个非线性多值回归例并报告全部分支。
- **M6 不变量和远根。** 证明输入窗对所有 roots 留域，排除或定位远根，不能以管外空关系规避。
- **M7 同 oracle 严格 witness。** 给出 O0--O4 的对象矩阵、解析严格差距和复现实验。访问最近点、内层 resolvent 或 branch selection 的成本不能隐藏。
- **M8 先行理论映射。** 对至少三个同对象基线提供逐条件映射，并证明 candidate 的优势不是重写或不可比。
- **M9 失败边界。** 对 C0--C12 的排除条件给出明确反例或定理边界，摘要和标题同步收窄。

### 6.2 可以接受的最低版本

若作者不愿承担全局统一主张，最低可接受版本是一个诚实收缩稿。

1. 把 profile 结果命名为 sharp one-step geometric theorem，不称为完整 PPA coverage theorem。
2. 只保留一个原始类，给出该类的全 coverage 和 all-root 定理。若只能得到选支，全文统一称 selected relation。
3. 选一个自然的非线性多值应用，逐根验证 (r_F)、零集和窗口，或者改成诚实的单值应用并删除多值普遍性措辞。
4. 给出一个同 (F,S,lambda)、同 norm、同 oracle transcript 的严格 witness。若没有严格差距，只保留 compatibility 或 sharpened certificate 的表述。
5. 将曲管、移动核、拓扑和未完成的 profile completion 降为条件性附录或未来工作。
6. 公开脚本、参数、容差和失败实例。有限数值 PASS 只能作为复现辅助，不能关闭全称数学义务。

### 6.3 仍然不能关闭修复的情形

以下任一情况都会维持 Reject 或至少维持“只可重投的局部理论”裁决。

- 只新增一个 compiler theorem 的名称，前件仍然包含 coverage、真 EB、全部输出或 (Theta)。
- 只验证算法选择的根，或把 selected relation 的根写成 full resolvent。
- 用 (|v|) 代替 (r_F(y))，或者把 (S\subseteq\operatorname{zer}F) 当成等号。
- 在一个自然模型上改善自己的显示充分条件，却没有 O0--O4 的同对象 baseline。
- 通过 Kirszbraun、LMI 或管内扩张得到新图，却没有保留原始零集、全部 roots 和 oracle 身份。
- 把 saddle 的 skew norm 估计、CP 的内层隐式解或 Hölder 例的后端望远镜包装成 H-profile 的普适机制。
- 用有限网格、单支模拟或四舍五入差值代替全称证明。

## 7. 反方结论模板

最终评审应逐项填入 `PASS`、`FAIL` 或 `OPEN`，并记录反例、定理编号、输入窗和复现日志。若 M1--M9 中有任何 `FAIL`，不能关闭第一轮五个阻断。若全部硬门通过，但 strict witness 只在一个严格收缩的原始类成立，建议将题目、摘要和贡献表同步改为“一个原始类上的全纤维 profile 证书及其同 oracle 严格改进”。只有在此最低版本之外还证明了可迁移的原始数据生成机制，才可保留更宽的统一叙事。


## 8. 对非线性旋转 VI 候选的定点复核

若候选严格应用采用
\[
 F(z)=(\mu+\beta\|z\|^2)z+\gamma Rz,\qquad R^\top=-R,\qquad S=\{0\},
\]
则应把下列结果逐项登记，而不能用“profile interpretation is immediate”代替。

- 这是全域连续单值模型。强单调、满射、唯一根、零集身份和真残差可以通过原始公式直接验证。
- 对 \(y\ne0\)，完整图边的 profile 是
  \[
  H_{y,v}(\tau)=\frac{1+2(\mu+\beta\|y\|^2)\tau}
  {(\mu+\beta\|y\|^2)^2+\gamma^2}.
  \]
  因而 \(H\) 是 affine，profile curvature 参数为零。该应用本身不提供非零曲率或 anchor-switching 机制。
- 径向恒等式
  \[
  \|x\|^2=\|y\|^2\left[(1+\lambda(\mu+\beta\|y\|^2))^2+(\lambda\gamma)^2\right]
  \]
  确实给出
  \[
  \|y\|\le\rho_H\|x\|,\qquad
  \rho_H=\frac1{\sqrt{(1+\lambda\mu)^2+(\lambda\gamma)^2}}.
  \]
  但这一步使用 skew 正交的向量恒等式。按当前两支 profile theorem 的 residual intercept 和非负 slope 代入，得到的普遍能量支一般严格弱于 \(\rho_H\)。因此必须补一个明确的 compiler lemma，证明该径向恒等式是编译器输出的 profile 可审计数据，并证明主定理真正推出 \(\rho_H\)。否则只能把结果命名为 skew-aware sharpened certificate，而不能把它计作 profile theorem 的严格应用。
- \(\beta>0\) 只保证模型全域非线性。最坏常数在 \(\|y\|\downarrow0\) 处达到上确界，严格因子主要来自 \(\gamma R\)，不是四次项。若摘要宣称“非线性 profile 产生优势”，必须给出一个内点参数上依赖 \(\beta\) 的结论，或删除该归因。
- \(\rho_H<\rho_{\rm sc}=1/(1+\lambda\mu)\) 是相对于“只用 \(\mu\)-强单调标量不等式”的严格证书比较。它不是相对于所有同图模型专用分析的严格下界。若把 \(N_H<N_{\rm sc}\) 写成算法实际 oracle 复杂度改进，必须区分 certified upper bound 和实际最少迭代数。最低可接受措辞是“同一 oracle 下的严格收缩证书改进”。

因此该候选可以关闭 B5 的一个收缩版本，前提是标题、摘要和比较表都限定为一个完整单值 VI 类及其 scalar-certificate baseline。它不能单独关闭“普适 H-profile 超越现有 PPA/VI/KL 理论”的版本。


## 9. 当前上游编译器与旋转 VI 候选的接口攻击

若上游编译器采用条件 \(\mathcal E(y)\subseteq\varepsilon\|y\|\mathbb B\)，则必须把它与严格应用的原始模型逐项对接。当前候选
\[
 F(z)=(\mu+\beta\|z\|^2)z+\gamma Rz
\]
在 \(\beta>0\) 时可写成
\[
 D=\mu I+\gamma R,\qquad \mathcal E(z)=\beta\|z\|^2z.
\]
但 \(\|\mathcal E(z)\|/\|z\|=\beta\|z\|^2\) 在全空间无界。因此它不满足全域相对线性门
\[
 \mathcal E(z)\subseteq\varepsilon\|z\|\mathbb B
\]
的任何有限 \(\varepsilon\)。这不是记号问题，而是上游编译器与应用类不相交。

若改成局部版本，必须选定半径 \(R\)，置 \(\varepsilon_R=\beta R^2\)，并逐项证明
\[
 \delta_R=\sigma_{\min}(D)-\varepsilon_R>0,\qquad
 \alpha_R=\sigma_{\min}(I+\lambda D)-\lambda\varepsilon_R>1,
\]
同时把输入窗限制为 \(\|x\|\le\alpha_R R\)，核验所有完整 roots 留在该窗内。若应用仍声称全域 coverage 或全局收缩，则该接口验收失败。若应用独立使用强单调径向方程证明全域 coverage，就必须把它作为另一条编译器定理，不能说由相对线性编译器产生。

还要检查主稿参数的身份。编译器 C13--C18 对 \(S=\{0\}\) 产生的是每个 graph pair 的 affine \(H_{y,w}\)，而 C12a 的 \(H_v(t)=\beta t\) 是物理步长包络。二者的自变量、单位和量词不同。任何把 C12a 直接代入主稿 sharp profile theorem 的证明都应判为 FAIL，除非补出明确的转换引理并证明它保留 \(q_{y,w}\)、真残差和全部根的前件。

最后，编译器门 \(\alpha>1\) 已直接给出 \(\|y\|\le\alpha^{-1}\|x\|\)。若严格应用的最终收缩率仍是这一 raw singular-value 结果，profile theorem 只是伴随审计，不能计作严格优势来源。候选稿应在贡献表中分开列出 raw compiler、exact affine profile 和 scalar-baseline comparison，避免把三个不同层次的结果合并成一个“统一 profile 机制”。

