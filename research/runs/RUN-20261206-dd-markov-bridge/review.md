# DD 到 Markov 核桥的独立复核

- **复核角色**：反驳者
- **输入**：BRIDGE.md、verify_bridge.py、bridge_probe.json
- **结论**：修正后通过
- **精确范围**：B1、B4、B5 的条件性不等式成立；B2、B3 尚未由现有 DD 条件自动推出；当前只能登记为 conditional candidate

## 1. Minkowski 部分

在已有同一概率空间和同一耦合上，令 Delta 为 y_hat-y_hat_prime，R 为 y-y_hat，R_prime 为 y_prime-y_hat_prime。

若 B2 逐样本成立，即 norm(R) <= qE、norm(R_prime) <= qE_prime，则

norm(y-y_prime)_L2 <= norm(Delta)_L2 + q norm(E+E_prime)_L2

并且 norm(E+E_prime)_L2 <= sqrt(2) times the square root of E(E^2+E_prime^2)。因此 B1 和 B3 确实给出 B4，B5 也确实是严格收缩门。这里没有发现 Minkowski 或平方根因子错误。

verify_bridge.py 的 5/8、sqrt(5/8)、epsilon=1/20 和 9/10 检查也没有代数错误。它只检查一个数值阈值，不能验证下列概率和图条件。

## 2. B1 的必要修正

BRIDGE 需要明确两个核：

- 精确分支输出的核记为 K_hat(x, dot)；
- 实际近似求根器输出的核记为 K(x, dot)。

B1 中的 y_hat 和 y_hat_prime 必须是 K_hat(x, dot) 与 K_hat(x_prime, dot) 的合法耦合。否则“任意一个构造出的耦合给出 W2 上界”不能成立，因为构造出的随机变量可能没有目标核的正确边缘。

建议把 B1 改成：对每个 x,x_prime，存在一个可测耦合核 Gamma_(x,x_prime)，其前两边缘分别是 K_hat(x,dot) 和 K_hat(x_prime,dot)，并满足 B1。共同分支变量也必须在该核上可测。

若只需要逐点的 W2 收缩，可以先给每个输入对一个合法耦合。若要推出概率律空间上的 Markov 算子收缩，还必须有可测的输入对到输出耦合选择，或引用适用的 measurable selection 定理。BRIDGE 当前没有写出这一层。

## 3. B2 的量词和真图条件

B2 不是一个普通的算法残差界。它必须对同一个联合耦合中的每个样本成立，并且比较实际输出 y 与该样本对应的精确输出 y_hat：

norm(y-y_hat) <= qE。

其中 E 必须由 w in F(y) 的真实图值构造。若求解器只给出 KKT 残差、固定点残差、同步 law-step 或其他算法残差，不能直接代入 B2。需要额外的真图误差界、强单调逆 Lipschitz 界或明确分支证书，把算法残差转换成真实输出误差。

还要明确 B2 的量词是对所有输入对、所有被接受分支和联合耦合中的几乎处处样本成立。只有平均的输出误差不能直接代入逐样本 B2；若只拥有均方输出误差，应把 B2 改写成单独的 L2 条件并重新计算常数。

## 4. B3 的量词是最强的未闭义务

B3 要求 square-root of E(E^2+E_prime^2) <= epsilon times norm(x-x_prime)，对每个输入对和同一 B1 耦合成立。这个量词是成对输入的相对误差预算，不能由通常的 DD 距离目标预算自动推出。

一个最小障碍是 S={0}，固定 x=t not equal to 0，令 x_prime=t+h 且 h tends to 0。如果 DD 只给出 E<=eta d(x,S) 和 E_prime<=eta d(x_prime,S)，那么左侧一般保持在正的 O(t) 量级，而 B3 右侧为 O(abs(h))，不可能统一成立。

因此，DD 的单点目标残差合同与 B3 是不同对象：

- DD 通常按 d(x,S)、真实步长或样本路径预算控制误差；
- B3 按输入对距离 norm(x-x_prime) 控制两条分支的联合误差。

要让桥成立，必须新增 pairwise Lipschitz residual 假设，或只在输入对满足 norm(x-x_prime) 与两点目标距离同阶的受限域内使用。也可以改成带加性误差的结论 W2(K(x),K(x_prime)) <= c norm(x-x_prime) + delta，此时得到的是邻域或不变球结论，而不是全局严格收缩。

## 5. Markov 结论的边界

在补齐可测耦合、有限二阶矩和核的正确边缘后，若 B4 的系数 rho=c+q sqrt(2) epsilon<1 对所有输入对成立，则点态 W2 收缩成立。要把它提升为 P2(H) 上的 Markov 算子 Banach 收缩，还需：

1. H 是完备可分或使用适用的标准 Borel 结构；
2. K 把有限二阶矩律映到有限二阶矩律；
3. 输入耦合上的输出耦合选择可测。

这些条件满足后，唯一不变律和几何 W2 收敛是标准 Banach 推论。它们不是 DD 单独推出的结论。

## 6. 精确原型的裁决

bridge_probe.json 只说明一个分支因子为 2 的模型可以同时拥有平方平均因子 5/8 和正的收缩余量。它没有验证：

- 两个精确输出边缘是否真的是同一 K_hat 的边缘；
- 近似输出是否构成目标 K 的边缘；
- B2 的真实图值和输出误差；
- B3 的成对输入量词；
- 分支耦合的可测性；
- 任何 DD 超边的完整前提。

因此其状态应保持 candidate-observation，不能写成 DD-Markov 一般桥已验证。

## 7. 最终结论和修复建议

B1 + B2 + B3 推 B4 + B5 的证明通过，但当前 BRIDGE 仍缺少两项承重修正：

1. 把 B1 改成带正确边缘和可测选择的精确核耦合；
2. 把 B2、B3 明确为新增的真实图和 pairwise 条件，不从算法残差或单点 DD 预算偷换得到。

完成这两项后，B1–B5 可作为一个条件接口定理。若无法建立 B3，只保留加性误差版本或单点样本路径版本，并放弃“DD 自动保持 Markov W2 收缩”的强表述。
