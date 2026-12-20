# Thread ZH-960C1AA1E9

## ZH-960C1AA1E9

Metadata: {"source_id": "ZH-960C1AA1E9", "thread_id": "ZH-960C1AA1E9", "kind": "article", "year": 2026, "meta": "{\"author_key_hash\":\"2db0373382dbf816f362\",\"platform\":\"zhihu\"}", "sha": "8ff6d0d1579233cfde4165cc94a5cb742e6442c138b894be801910d1a5302fea"}

[ZH-960C1AA1E9#title:0001]
2025南京大学人工智能学院夏令营题目整理

[ZH-960C1AA1E9#text:0001]
前言本文整理自两位学长在2025年参加南大AI学院夏令营的亲历回忆，涵盖LAMDA实验室面试、学院笔试、机试及面试等内容。问题的来源是和两位学长的聊天记录，所以可能会与真实情况略有偏差。每道题附有详细解答与知识点整理，如有错误，欢迎指正。如果对读者有帮助，可以点赞支持一下~收集问题、整理答案、码字等前前后后花了一周多的时间。一、总体考核形式LAMDA 实验室：一面：博士生面试，约10分钟，基于简历提问+ML/数学基础二面：教授亲自面试，自我介绍→限时5分钟读论文→智力题→未来规划视频提交（5 分钟自我介绍视频）+ 线下面谈（获优营后与导师双选）需要注意的是，即使拿到了LAMDA实验室的offer，仍然需要参加学院夏令营并获优营才能最终录取。学院夏令营：笔试 + 机试合并，共 2 小时（时间非常紧张，优先拿容易得到的分）面试约 12 分钟，4 位老师同时面试、轮流提问（含英文环节）笔试题型包括填空题（数据结构 + 概率论）、选择题、简答题（ML/概率论/数据结构/离散数学/算法分析）以及英文题机试涵盖文件读写、数据处理、ML算法手写实现等我个人听两位学长的描述，NJUAI的考核十分硬核，对基础知识考察十分重视，对代码功底要求也十分高。此外，导师对学生本人更看重科研潜力，以及能否把某个idea迅速验证等科研基本功。二、数学基础2.1 洛必达法则的使用条件洛必达法则用于求  型极限，需同时满足以下条件：不定式：极限为  或  型。 和  在  的去心邻域内可导，且 。 存在（或为 ）。注意到，条件3是充分不必要条件。如果求导后的极限不存在，可能是振荡等情况，则洛必达法则不适用，但原极限可能仍然存在。经典例子：但  不存在（振荡），所以此时不能使用洛必达法则，需用夹逼准则等其他方法。2.2 贝叶斯定理其中 （全概率公式）。此外，我们一般称  为后验，  是先验。 称为似然，  称为证据，或者是边际似然。在机器学习中，贝叶斯定理用在朴素贝叶斯分类器。给定特征向量 ，朴素贝叶斯假设各特征条件独立：分类时选择后验概率最大的类别。贝叶斯定理也用于贝叶斯推断和MAP估计。

[ZH-960C1AA1E9#text:0002]
2.3 中心极限定理设  为 i.i.d. 随机变量，均值 ，方差 ，则当  足够大时：无论原始分布是什么形状，样本均值的分布都趋近于正态分布。这一定理是统计推断中构造置信区间和假设检验的理论基础，也解释了为什么正态分布在自然和社会科学中如此普遍。2.4 矩阵的秩矩阵的秩是其行（列）向量组的极大线性无关组所含向量个数，等价于将矩阵化为行阶梯形后非零行的数目。核心性质： 阶方阵可逆当且仅当秩为 （Sylvester 不等式）对于实对称矩阵，秩等于非零特征值的个数2.5 线性回归的解析解与线性方程组对于线性回归 ，对  求导并令导数为零：解得：存在解析解的前提是  可逆，即  列满秩。若不满秩，可以通过加正则化解决，如岭回归。线性方程组解的判定定理：对于 ，有解  有唯一解  （ 为未知数个数）有无穷多解  2.6 卡方检验卡方检验用于检验观测频率与期望频率是否一致（拟合优度检验）或两个分类变量是否独立（独立性检验）。拟合优度检验：自由度 （ 为类别数）独立性检验（列联表）：自由度 在机器学习中，卡方检验常用于特征选择：衡量某个分类特征与标签之间的相关性， 值越大说明特征与标签越相关。2.7 用概率论方法快速判断（Freivalds算法）问题背景：给定三个  矩阵 （），判断  是否成立。直接计算矩阵乘法需要 ，甚至最好的算法也需要 ，对于  这个规模完全不可行。Freivalds算法是一个经典的随机化算法：算法步骤：随机生成一个向量 ，其中每个分量独立地以相等概率取 0 或 1。计算 。注意计算顺序：先算 （），再算 （），再算 （），最后相减。若 ，则 （确定性结论）。若 ，则输出 （可能是误判）。重复  次，若每次都输出相等，则以高概率认为 。复杂度分析：每次验证只需三次矩阵-向量乘，时间复杂度为 。重复  次总复杂度为 。正确性证明：设 。若 ，则 ，此时  恒成立，算法必定输出正确。若 ，则 ，至少存在某个元素 。考虑  的第  行：令 ，则 。 要求 。

[ZH-960C1AA1E9#text:0003]
由于  独立于 （ 只依赖于 ），且  只能取 0 或 1，所以无论  取什么值， 恰好等于  的概率至多为 。因此重复  次独立实验后，误判概率至多为 。取  时，误判概率低于十亿分之一。这是一个典型的单边错误的蒙特卡洛算法：如果判定 ，则必然正确；如果判定 ，则可能有至多  的错误概率。三、机器学习3.1 偏差-方差分解对于回归任务，模型的期望泛化误差可以分解为三个部分。设真实关系为 ，其中  是均值为 0、方差为  的噪声， 是在随机训练集  上学到的模型。对于某个测试点 ：详细推导过程：为了简化记号，省略  的显式标注，记 。期望同时对训练集  和噪声  取。第一步：拆项 将  拆为三段：其中，  ：真实观测值（带噪声），  ；  ：真实函数（ground truth），真正的、客观存在的映射关系，不可观测；  ：用训练数据训练得到的模型，依赖训练集，是随机的；  ：模型的“期望预测”，训练无数次模型，然后对预测取平均。记这三项为 ，，，则：第二步：完全展开平方取期望：第三步：逐项计算主项：（噪声方差）（ 是关于  的确定量，不含随机性，平方即为 ）（方差项的定义）交叉项都是零：交叉项 ： 是关于  的确定值（不依赖  和 ），可以提到期望外面：因为噪声均值为零 。交叉项 ： 是测试样本  中的噪声， 是在训练集  上学到的模型。由于测试噪声与训练集独立（ 不参与训练过程），所以  与  独立， 与  也独立：交叉项 ： 是确定常数，可以提出：而 （因为  就是  的期望），所以：第四步：合并三个交叉项全部为零，因此：偏差（Bias）：模型预测的期望值与真实值之间的差距，反映模型的拟合能力。高偏差 → 欠拟合。方差（Variance）：模型预测在不同训练集上的波动程度，反映模型的稳定性。高方差 → 过拟合。噪声（）：数据本身的不可约误差，无论什么模型都无法消除。简单模型（如线性回归）主要问题是高偏差低方差；复杂模型（如深度网络）主要问题是低偏差高方差，也就是要提高模型的泛化能力。正则化、集成学习、早停等都是在两者之间寻找平衡。

[ZH-960C1AA1E9#text:0004]
3.2 特征值分解在机器学习中的应用特征值分解：对于  实对称矩阵 ，可以分解为 ，其中  是正交矩阵（列向量为特征向量）， 是对角矩阵（对角元素为特征值）。其推广形式是奇异值分解（SVD）：对于任意  矩阵 ，可以分解为 ，其中  是  正交矩阵， 是  正交矩阵， 是  奇异值矩阵。奇异值满足  ,  。在机器学习中的核心应用：1. 主成分分析（PCA）PCA 的目标是将  维数据投影到  维（），使投影后方差最大（信息损失最小）。步骤为：对数据矩阵  中心化（减去均值）计算协方差矩阵 对  做特征值分解 取最大的  个特征值对应的特征向量构成投影矩阵 降维后数据 最大的特征值对应的特征向量方向上数据方差最大，即信息量最丰富的方向。2. 谱聚类谱聚类基于图拉普拉斯矩阵的特征值分解。给定相似度图的拉普拉斯矩阵 （ 是度矩阵， 是邻接矩阵），取其最小的  个特征向量作为新的特征表示，再用K-Means聚类。拉普拉斯矩阵最小特征值为 0（对应常数特征向量），第二小特征值（Fiedler 值）反映图的连通性。3. PageRankPageRank是Google创始人Larry Page和Sergey Brin在 1998年提出的网页排序算法，是Google搜索引擎早期的核心技术。其思想是将整个互联网建模为有向图，每个网页是节点，超链接是边。定义转移矩阵  ，其中  ，  是页面  的出链数。  表示从页面  随机跳转到页面  的概率。为了处理&#34;死胡同&#34;页面（无出链）和保证收敛，引入阻尼因子 ，通常取 0.85：  其中  是各页面的PageRank值向量，  是总页面数。这等价于求矩阵  的主特征向量（对应特征值 1）。 幂迭代法：直接对  矩阵做特征值分解在互联网规模（数十亿页面）下不可行。幂迭代法则非常简单高效：从任意初始向量  出发，反复做矩阵-向量乘： 由于加入阻尼因子后的矩阵满足Perron-Frobenius定理的条件（不可约、非周期），幂迭代保证收敛到唯一的主特征向量。

[ZH-960C1AA1E9#text:0005]
每次迭代只需一次稀疏矩阵-向量乘（  ，  为非零元素数，即链接总数），通常50-100次迭代即可收敛，这使得PageRank可以在数十亿网页的规模上实际计算。这是一种十分高效求解超大规模矩阵主特征向量的算法了。这个应用算我印象比较深刻的了。当时在上最优化方法这门课，老师在讲解矩阵奇异值分解时还专门提到了PageRank，这是Google提出的很经典的算法，并且说了可以通过幂迭代算法求解出主奇异值，思想类似于根号下求极限。4. SVD在推荐系统中的应用将用户-物品评分矩阵做 SVD 分解 ，取前  个奇异值和对应向量进行低秩近似，用于预测缺失评分和发现潜在兴趣模式。在NLP中的LSA种也涉及到于推荐系统很类似的思想，本质是把一个高维稀疏矩阵分解成低维表示。3.3 K-Means 为什么能收敛K-Means交替执行两步：E 步（分配）：将每个数据点分配到距离最近的簇心M 步（更新）：重新计算每个簇的中心为簇内所有点的均值目标函数为：收敛性证明：E 步：在簇心固定的条件下，将每个点分配到最近的簇心，是在所有可能分配方案中使  最小的选择。因此 E 步后  不增。M 步：在分配固定的条件下，对  关于  求导令其为零，得 ，即均值。这是使  最小的簇心位置。因此 M 步后  不增。由于  有下界，且每一步都单调不增，所以  必然收敛。结合上述分析可知，K-Means只保证收敛到局部最优，不保证全局最优。实践中常用两种策略缓解局部最优的问题：一是多次随机初始化，取目标函数最小的那次结果；二是使用K-Means++初始化。第一个簇心随机选取，后续簇心以与已有簇心距离的平方为概率采样，使初始簇心尽量分散，大幅提高收敛质量。3.4 逻辑回归与 Softmax逻辑回归（二分类）：模型将线性函数的输出通过 sigmoid 函数映射到 ，作为正类的概率：损失函数为二元交叉熵： 其中 。对  求梯度：使用梯度下降法更新参数。逻辑回归的优点是简单高效、可解释性强、输出概率。

[ZH-960C1AA1E9#text:0006]
Softmax（多分类）：对于  个类别，模型输出  个 logits ，通过 softmax 函数转换为概率：损失函数为多类交叉熵：，其中  是 one-hot 编码。数值稳定性：直接计算  可能溢出，由  ，实践中需要减去最大值 ：这不改变结果，但避免了指数溢出。3.5 AutoEncoder与 Variational AutoEncoder3.5.1 AutoEncoder (AE)自编码器是一种无监督学习模型，目标是学习数据的压缩表示。它由两部分组成：编码器 ：将输入  映射到隐空间中的一个确定性向量 解码器 ：将  映射回重构 训练目标是最小化重构误差：通常隐空间维度 ，形成瓶颈结构，迫使模型学到数据最重要的特征。AE 的局限性：隐空间没有结构约束，不同数据点的编码可能聚集在隐空间的零散位置无法从隐空间采样来生成新数据，因为隐空间中大部分区域没有被编码覆盖隐空间不连续，两个编码之间的区域解码后可能产生无意义的输出3.5.2 Variational AutoEncoder (VAE)VAE解决了AE的上述问题，核心思想是将编码器的输出从确定性向量变为概率分布。编码器：不再直接输出  ，而是输出分布参数  和  ，表示后验分布  。 解码器：从分布中采样  ，然后通过解码器网络  得到重构  。 损失函数由ELBO（Evidence Lower Bound）的负数推导而来，包含两项：其中  是标准正态先验，  是解码器定义的条件分布。 重构损失：负对数似然  ，保证解码器能还原输入。当假设解码器输出服从高斯分布  时，该项正比于MSE：  （  是解码器网络的确定性输出）。若解码器输出为伯努利分布，如二值图像，则该项对应二元交叉熵。 KL 散度：将编码分布  拉向标准正态先验，使隐空间有规律、连续、可采样。对于高斯分布，KL散度有解析形式：重参数化技巧：直接从  采样是不可微的，采样操作阻断了梯度回传。VAE 使用重参数化技巧解决这个问题：这样随机性被移到了与参数无关的  上， 对  可微，可以正常进行反向传播。

[ZH-960C1AA1E9#text:0007]
VAE 的优势：隐空间平滑连续，附近的点解码后产生相似的输出可以从  中采样 ，通过解码器生成全新的数据隐空间具有语义结构，可以进行插值、属性编辑等操作3.6 SVM原始公式硬间隔 SVM（假设数据线性可分）：目标是最大化分类间隔 ，等价于最小化 。软间隔 SVM（允许部分样本违反间隔约束）：其中  为松弛变量， 为正则化系数。 越大越不容忍误分类，趋近硬间隔； 越小允许更多违反约束。这部分内容在之前的文章里已经讲解过，这里不做多余的阐述。3.7 类别不平衡的处理方法为什么类别不平衡会导致问题？从损失函数的角度理解，在标准交叉熵损失中，每个样本的贡献相同。当多数类有 1000 个样本、少数类只有 1 个样本时，优化过程几乎完全由多数类主导。模型只需将所有样本判为多数类，即可获得 99.9% 的准确率，而少数类的损失贡献微乎其微。解决方法可以从四个层面考虑：1. 数据层面过采样少数类（Oversampling）：最简单的方法是对少数类样本进行复制。更好的方法是 SMOTE，它在少数类样本之间进行插值生成新的合成样本。具体做法是：对于少数类中的每个样本 ，在它的  近邻中随机选一个样本 ，生成新样本 ，其中  随机。欠采样多数类（Undersampling）：随机删除多数类样本使两类数量平衡。缺点是丢失了大量信息。改进方法包括Tomek Links（删除多数类中与少数类距离最近的样本对）和 Edited Nearest Neighbors（删除被 k 近邻中多数类误判的样本）。数据增强：对于图像等领域，可以对少数类样本进行旋转、翻转、裁剪、颜色变换等操作来增加样本量。此外，这类操作必须结合真实世界的物理规律。之前我在做一道关于地震波的题目时，就是用了数据增强技术。因为在现实生活中，地震波是对称的，我们可以通过对称来对原有的数据点进行增强，这使得我的模型效果上升一大截。2. 损失函数层面加权交叉熵：为少数类赋予更大的损失权重。若类别  的样本数为 ，常见的权重设置为 （ 为总样本数， 为类别数），使每个类别的总权重相等。

[ZH-960C1AA1E9#text:0008]
Focal Loss：在交叉熵的基础上加入调制因子 ：其中  是模型对正确类别的预测概率， 通常取 2。这个设计使得模型对容易分类的样本（ 接近 1）自动降低权重，将注意力集中在难分类的样本上。Focal Loss最早用于目标检测中解决正负样本极端不均衡的问题。 处理类别不平衡 处理难易样本不平衡3. 算法层面集成方法：如 Balanced Random Forest，对每棵树进行有放回的平衡采样、EasyEnsemble，从多数类中多次采样，每次与全部少数类组合训练多个基学习器，最后集成。调整决策阈值：默认情况下分类阈值为 0.5，但在不均衡场景下可以降低阈值（如 0.3）来提高少数类的召回率。最优阈值可以通过 PR 曲线或 ROC 曲线来确定。代价敏感学习（Cost-Sensitive Learning）：为不同类型的错误（假阳性 vs 假阴性）赋予不同的代价。4. 评估指标层面在不平衡场景下，准确率Accuracy完全不能作为评估指标。应该使用：Precision（查准率） ：预测为正的样本中真正是正的比例Recall（查全率） ：实际为正的样本中被正确预测的比例F1 Score ：Precision 和 Recall 的调和均值AUC（Area Under ROC Curve）：衡量模型在各阈值下的综合性能，不受阈值选择影响PR 曲线下面积（AP）：在严重不平衡时比 AUC 更有判别力3.8 model.eval() 的作用model.eval() 将 PyTorch 模型切换到评估模式，主要影响两类层的行为：BatchNorm：训练时使用当前 mini-batch 的均值和方差进行归一化；评估时使用训练阶段积累的全局移动平均均值/方差，确保推理结果不随 batch 大小和组成而变化。Dropout：训练时随机将一部分神经元置零（概率  ），并将存活神经元的输出除以  进行放大（即 inverted dropout，PyTorch的默认实现）；评估时关闭 dropout，直接使用全部神经元的原始输出，无需额外缩放。

[ZH-960C1AA1E9#text:0009]
注意，model.eval() 不等于 torch.no_grad()。前者只改变某些层的行为模式，后者用于关闭自动微分以节省显存和加速计算。推理时通常两者一起使用。model.eval()
with torch.no_grad():
    output = model(input)四、数据结构与算法4.1 找第  大的数问题：给定一个无序数组，找到其中第  大的元素。方法一：排序直接排序后取第  个。时间 O(。n \log n)，空间 方法二：最小堆维护一个大小为  的最小堆，遍历数组。若当前元素大于堆顶，则替换堆顶并调整堆。遍历完成后堆顶即为第  大元素。时间 ，空间 。当  较小时非常高效。import heapq



[ZH-960C1AA1E9#text:0010]
def kth_largest_heap(nums, k):
    &#34;&#34;&#34;使用最小堆找第k大元素，时间 O(n log k)&#34;&#34;&#34;
    heap = nums[:k]
    heapq.heapify(heap)           # O(k)
    for num in nums[k:]:          # O(n-k)
        if num &gt; heap[0]:
            heapq.heapreplace(heap, num)  # O(log k)
    return heap[0]方法三：快速选择算法（Quickselect）——最优方法基于快排的 partition 操作，每次只递归一侧。核心思想：选择一个 pivot，将数组分为三部分——大于 pivot 的、等于 pivot 的、小于 pivot 的。根据各部分的大小决定第  大的元素在哪一部分，只递归进入那一部分。import random



[ZH-960C1AA1E9#text:0011]
def kth_largest_quickselect(nums, k):
    &#34;&#34;&#34;
    快速选择算法找第 k 大元素
    平均时间 O(n)，最坏 O(n^2)（随机化后概率极低）
    &#34;&#34;&#34;
    def quickselect(left, right, k_smallest):
        &#34;&#34;&#34;在 nums[left..right] 中找第 k_smallest 小的元素&#34;&#34;&#34;
        if left == right:
            return nums[left]
        
        

[ZH-960C1AA1E9#text:0012]
# 随机选择 pivot，避免最坏情况
        pivot_index = random.randint(left, right)
        pivot = nums[pivot_index]
        
        

[ZH-960C1AA1E9#text:0013]
# 将 pivot 移到末尾
        nums[pivot_index], nums[right] = nums[right], nums[pivot_index]
        
        

[ZH-960C1AA1E9#text:0014]
# 三向切分 partition
        # 最终: nums[left..lt-1] &lt; pivot, nums[lt..gt] == pivot, nums[gt+1..right] &gt; pivot
        lt = left    # lt: less than 区域的右边界+1
        gt = right   # gt: greater than 区域的左边界-1
        i = left
        while i &lt;= gt:
            if nums[i] &lt; pivot:
                nums[i], nums[lt] = nums[lt], nums[i]
                lt += 1
                i += 1
            elif nums[i] &gt; pivot:
                nums[i], nums[gt] = nums[gt], nums[i]
                gt -= 1
                # i 不动，因为交换来的元素还没检查
            else:
                i += 1
        
        

[ZH-960C1AA1E9#text:0015]
# 判断 k_smallest 落在哪个区间
        if k_smallest &lt; lt:
            return quickselect(left, lt - 1, k_smallest)
        elif k_smallest &gt; gt:
            return quickselect(gt + 1, right, k_smallest)
        else:
            return nums[lt]  # pivot 就是答案
    
    

[ZH-960C1AA1E9#text:0016]
# 第 k 大 = 第 (n - k) 小（0-indexed）
    n = len(nums)
    return quickselect(0, n - 1, n - k)复杂度分析：平均时间：。每次 partition 后大约将问题规模减半，总工作量为 。最坏时间：。当每次选到的 pivot 恰好是最大或最小值时退化。通过随机化 pivot 选择，最坏情况出现的概率极低。空间：，递归栈深度平均 ，最坏 。方法四：BFPRT 算法（中位数的中位数）——严格最坏 &lt;img eeimg=&#34;1&#34; src=&#34;//http://www.zhihu.com/equation?tex=O(n)&#34; alt=&#34;O(n)&#34;/&gt;核心思想是用中位数的中位数作为pivot，保证每次partition至少去掉30%的元素：将数组分成  组，每组 5 个元素对每组排序（ 每组），取中位数递归求这些中位数的中位数，作为 pivot用该 pivot 进行 partition，递归这保证了pivot至少大于30%的元素、小于30%的元素，所以每次递归问题规模至多为 ，时间复杂度满足 。在实际使用的时候，由于常数因子大，通常不如随机 Quickselect。4.2 归并排序 vs 快速排序归并排序快速排序平均时间O(nlogn)O(nlogn)最坏时间O(nlogn)O(n²)（随机化后期望 O(nlogn)）空间O(n)O(log n)稳定性稳定不稳定缓存性能较差（非连续内存访问）优秀（连续内存访问，缓存友好）实际性能常数因子较大常数因子小，通常更快快排最坏情况可通过随机化pivot降至期望 。在实际应用中，快排通常比归并排序快 2-3 倍。Python的Timsort是归并排序的变种，对部分有序数据有优化。4.3 斐波那契递归的时间和空间复杂度朴素递归实现 fib(n) = fib(n-1) + fib(n-2)：时间：，其中 。这是因为递归树中存在大量重复计算，递归调用次数恰好等于  的量级，而 。更宽松的上界是 。空间：。

[ZH-960C1AA1E9#text:0017]
优化方法：动态规划： 时间， 或  空间（只保留最后两个值）矩阵快速幂：， 时间这部分内容在之前的文章有涉及，此处不再赘述。4.4 编辑距离（Levenshtein Distance）这道题也是去年算法期末考试的题目，当时似乎做错了。。。遗憾问题定义：给定两个字符串 （长度 ）和 （长度 ），编辑距离是将  变换为  所需的最少操作数，允许三种操作：插入一个字符、删除一个字符、替换一个字符。动态规划思路：定义  为  变为  的最小编辑距离。边界条件：（空串变为  需要插入  次）（ 变为空串需要删除  次）状态转移：这里知乎的排版似乎有问题，修了好久。。。考虑将  变为  的最后一步操作：如果 ，则无需操作，问题规约为 否则有三种选择：①删除 ，则需将  变为 （）；②在  末尾插入 ，则需将  变为 （）；③将  替换为 ，则需将  变为 （）。取三者最小值。示例： “kitten”,  “sitting”””sitting””01234567k11234567i22123456t33212345t44321234e55432234n66543323结果：。三步操作为：k→s（替换）、e→i（替换）、末尾插入 g。代码实现：def edit_distance(s, t):
    &#34;&#34;&#34;
    计算两个字符串的编辑距离
    时间 O(mn)，空间 O(mn)（可优化至 O(min(m,n))）
    &#34;&#34;&#34;
    m, n = len(s), len(t)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    

[ZH-960C1AA1E9#text:0018]
# 边界条件
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    
    

[ZH-960C1AA1E9#text:0019]
# 状态转移
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s[i-1] == t[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(
                    dp[i-1][j],      # 删除
                    dp[i][j-1],      # 插入
                    dp[i-1][j-1]     # 替换
                )
    return dp[m][n]空间优化：由于  只依赖 、、，可以用滚动数组将空间降为 ：def edit_distance_optimized(s, t):
    &#34;&#34;&#34;空间优化版本，O(min(m,n)) 空间&#34;&#34;&#34;
    if len(s) &lt; len(t):
        s, t = t, s  # 让 t 是较短的那个
    m, n = len(s), len(t)
    
    

[ZH-960C1AA1E9#text:0020]
prev = list(range(n + 1))  # dp[i-1][*]
    curr = [0] * (n + 1)
    
    

[ZH-960C1AA1E9#text:0021]
for i in range(1, m + 1):
        curr[0] = i
        for j in range(1, n + 1):
            if s[i-1] == t[j-1]:
                curr[j] = prev[j-1]
            else:
                curr[j] = 1 + min(prev[j], curr[j-1], prev[j-1])
        prev, curr = curr, prev
    
    

[ZH-960C1AA1E9#text:0022]
return prev[n]4.5 TF-IDF详解TF-IDF（Term Frequency - Inverse Document Frequency）是信息检索和文本挖掘中最经典的特征表示方法之一，用于评估一个词对于一个文档集中某篇文档的重要程度。核心思想：一个词的重要性与它在当前文档中出现的频率成正比（TF），与它在所有文档中出现的普遍程度成反比（IDF）。换言之，如果一个词在某篇文档中频繁出现，但在其他文档中很少出现，那么它对这篇文档的区分度就很高。TF（Term Frequency，词频）：IDF（Inverse Document Frequency，逆文档频率）：其中  是文档总数， 是包含词  的文档数量。分母加 1 是为了防止分母为 0。IDF 的含义是，如果一个词在几乎所有文档中都出现（如”的”、”是”），它的IDF接近 0，说明没有区分度；如果一个词只在少数文档中出现，它的IDF较大。TF-IDF：计算示例：假设有 3 篇文档：文档 1：”机器学习是人工智能的分支”文档 2：”深度学习是机器学习的子领域”文档 3：”自然语言处理使用深度学习技术”对于词“机器学习”在文档1中的TF-IDF：（出现1次，文档1共5个词）（文档 1和2包含该词）TF-IDF = 0。这是因为“机器学习”出现在 2⁄3 的文档中，区分度不高。对于词“人工智能”在文档 1 中：TF-IDF 。“人工智能”只在文档 1 中出现，对文档1有较强的区分度。代码实现（不使用 sklearn）：import numpy as np
from collections import Counter
import math



[ZH-960C1AA1E9#text:0023]
def compute_tfidf(documents):
    &#34;&#34;&#34;
    计算 TF-IDF 矩阵
    documents: list of list of str，每个文档已分词
    返回: tfidf_matrix (n_docs x n_vocab), vocab (list of str)
    &#34;&#34;&#34;
    N = len(documents)
    
    

[ZH-960C1AA1E9#text:0024]
# 构建词汇表
    vocab = sorted(set(word for doc in documents for word in doc))
    word2idx = {w: i for i, w in enumerate(vocab)}
    V = len(vocab)
    
    

[ZH-960C1AA1E9#text:0025]
# 计算 DF（包含每个词的文档数）
    df = np.zeros(V)
    for doc in documents:
        unique_words = set(doc)
        for word in unique_words:
            df[word2idx[word]] += 1
    
    

[ZH-960C1AA1E9#text:0026]
# 计算 IDF
    idf = np.log(N / (1 + df))
    
    

[ZH-960C1AA1E9#text:0027]
# 计算每篇文档的 TF-IDF
    tfidf_matrix = np.zeros((N, V))
    for i, doc in enumerate(documents):
        word_count = Counter(doc)
        doc_len = len(doc)
        for word, count in word_count.items():
            j = word2idx[word]
            tf = count / doc_len
            tfidf_matrix[i, j] = tf * idf[j]
    
    

[ZH-960C1AA1E9#text:0028]
return tfidf_matrix, vocabTF-IDF 的应用：文本分类：将文档表示为TF-IDF向量后，用逻辑回归、SVM 等分类器进行文本分类信息检索：计算查询与文档之间的余弦相似度，进行文档排序关键词提取：一篇文档中 TF-IDF 最高的词就是该文档的关键词文本聚类：基于 TF-IDF 向量计算文档间距离进行聚类五、深度学习5.1 Transformer vs LSTMLSTM（Long Short-Term Memory）LSTM是RNN的改进版本，通过门控机制解决了传统RNN的梯度消失问题。其核心是三个门和一个细胞状态：遗忘门（决定丢弃哪些旧信息）：输入门（决定存储哪些新信息）：细胞状态更新：输出门（决定输出哪些信息）：其中  是sigmoid函数， 是逐元素乘法。LSTM 的缺点：由于递归结构，必须逐步处理序列，无法并行化时间步，训练速度慢。TransformerTransformer 完全抛弃了递归结构，基于自注意力机制（Self-Attention）来建模序列中任意两个位置之间的关系。自注意力的计算：对于输入序列 （ 个 token，每个  维），通过三个线性变换得到 Query、Key、Value：注意力输出为：其中  是 Key 的维度，除以  是为了防止点积过大导致 softmax 进入饱和区，导致梯度消失。多头注意力（Multi-Head Attention）：将  分为  个头，每个头独立计算注意力后拼接：多头注意力让模型可以同时关注不同子空间中的不同位置。位置编码：由于 Transformer 没有递归或卷积结构，需要显式注入位置信息。原始论文使用正弦/余弦位置编码：完整Transformer编码器层由以下组件堆叠而成：多头自注意力 + 残差连接 + LayerNorm前馈网络（FFN：两层线性变换 + ReLU）+ 残差连接 + LayerNorm对于Transformer架构的更多讲解，可以参考我的“手搓Transformer系列”，大概4个小时就能够从零开始写基于其原始论文的Transformer架构代码。

[ZH-960C1AA1E9#text:0029]
LSTMTransformer序列建模方式递归，逐步处理自注意力，全局并行长距离依赖受限（虽有门控但信息仍会衰减）直接建模任意两个位置的关系训练并行性无法并行化时间步高度并行（矩阵运算）位置信息隐含在递归结构中需要显式位置编码复杂度时间 O(n²)，空间 O(nd)时间 O(n² d)，空间 O(n²+ nd)适用场景短序列、在线推理长序列、大规模预训练5.2 池化操作（Pooling）池化是 CNN 中的关键操作，对特征图进行空间下采样。最大池化（Max Pooling）：在每个局部区域内取最大值。例如对于  窗口、步长 2 的最大池化：其中  是窗口大小， 是步长。最大池化保留最显著的特征激活，对微小的位移具有不变性。反向传播时，梯度只传给窗口中取到最大值的位置，其余位置梯度为 0。平均池化（Average Pooling）：取窗口内所有值的均值。保留更多整体信息，但可能削弱显著特征。全局平均池化（Global Average Pooling, GAP）：将每个通道的整个特征图压缩为一个标量，即对整个  取均值。常用于分类网络的最后一层替代全连接层，可以大幅减少参数量。ResNet、GoogLeNet等架构都使用 GAP。池化的作用：降低特征图的空间维度，减少后续层的计算量和参数量增大感受野（receptive field）提供一定的平移不变性，对微小的输入位移不敏感防止过拟合，相当于一种正则化5.3 反向传播（Backpropagation）反向传播是训练神经网络的核心算法，本质是链式法则（Chain Rule）在计算图上的高效应用。以一个简单的两层网络为例：损失函数 （交叉熵）。前向传播：从输入  逐层计算到损失 。反向传播：从  逐层计算梯度：反向传播的时间复杂度与前向传播同阶，都是 ， 为参数量，因为每层只需一次矩阵乘法。空间上需要保存前向传播的中间结果，这也是显存开销的主要来源。六、操作系统6.1 操作系统中的锁互斥锁（Mutex）：最基本的同步原语，同一时刻只有一个线程可以持有锁，其他线程阻塞并进入等待队列。适用于保护临界区。

[ZH-960C1AA1E9#text:0030]
自旋锁（Spinlock）：忙等待锁，线程反复检查锁是否可用，不会让出 CPU。适用于临界区非常短（如几条指令）且不会嵌套的场景。在多核系统上避免了线程上下文切换的开销，但在单核上可能导致其他线程无法运行。读写锁（RWLock）：区分读操作和写操作。多个读者可以并发持有读锁，因为读不修改数据，但写者需要独占锁。适用于读多写少的场景，提高了并发性。条件变量（Condition Variable）：不是锁，而是配合互斥锁使用的同步机制，允许线程在某个条件不满足时阻塞等待（wait），在条件满足时被唤醒（signal / broadcast）。经典应用是生产者-消费者模型。信号量（Semaphore）：广义计数器，初始值为 ，P 操作（wait）将计数器减 1（若已为 0 则阻塞），V 操作（signal）将计数器加 1。当  时退化为互斥锁。可用于限制同时访问资源的线程数量。七、离散数学7.1 偏序关系定义：设  是集合  上的二元关系。若  满足以下三个性质，则称  是  上的偏序关系（Partial Order），记作 ， 称为偏序集（Poset）。自反性：反对称性：传递性：如果还满足完全性（），则称为全序关系（Total Order）。

[ZH-960C1AA1E9#text:0031]
 是全序集（集合的幂集配上子集关系）是偏序集但不是全序——例如  和  不可比（正整数集配上整除关系）是偏序集——如  但 一些基本概念：极大元：不存在比它更大的元素，即 极小元：不存在比它更小的元素最大元：大于等于所有元素，即 （最多一个）最小元：小于等于所有元素（最多一个）上确界 ： 的所有上界中最小的那个下确界 ： 的所有下界中最大的那个7.2 一阶谓词逻辑推导基本语法：一阶谓词逻辑在命题逻辑的基础上引入了量词和谓词：个体变量：谓词：（ 具有性质 ）、（ 和  之间有关系 ）全称量词：（对所有 ， 成立）存在量词：（存在某个 ，使得  成立）逻辑连接词：（非）、（与）、（或）、（蕴含）、（等价）核心推理规则：1.全称实例化：2. 全称推广：3.存在实例化：（条件： 必须是之前未使用过的新常量）4. 存在推广：常用等价关系：（否定全称 = 存在否定）（否定存在 = 全称否定）这部分内容实在是太多了，加之大一的时候学习的，所以很多内容都不记得了，当时学习的时候只觉得很抽象。八、智力题8.1 黑白帽子问题问题： 个人排成一列，每人头上随机戴黑或白帽子。每人只能看到自己前方所有人的帽子颜色，看不到自己的和身后的。从最后一个人开始，依次猜测自己帽子的颜色，每人只能说”黑”或”白”，所有人都能听到之前所有人的回答。设计一种策略，使得猜对人数尽可能多。最优策略：至少保证  人猜对。策略：令黑色 = 1，白色 = 0。约定如下：最后一个人（第  号）：计算他看到的所有帽子颜色的异或，并说出该值对应的颜色。第  号（）：根据以下信息推算自己的颜色——  第  号所报出的总异或值 第  号已报出的颜色自己所看到的前方所有人的颜色正确性分析：设所有人的帽子颜色为 。第  号报出的值为：第  号知道  和 ，因此可以计算：以此类推，第  号知道 、和 ，因此：结果：前  人都能确定性地猜对自己的颜色。第  号的猜测等价于一次随机猜测，正确概率为 。因此最坏情况下保证猜对  人，期望猜对  人。

[ZH-960C1AA1E9#text:0032]
可以证明这是最优策略：无论如何设计策略，至少有一个人（第  号）完全没有关于自己帽子的信息，只能猜测。8.2 双蛋问题问题：一栋  层楼（如 ），有 2 个完全相同的鸡蛋。存在一个临界楼层 ：从第  层或更高的楼层扔鸡蛋会碎，从低于  层的楼层扔不会碎。 可能是 0（任何楼层都碎）到 （任何楼层都不碎）。问最少需要多少次尝试，才能在最坏情况下确定 ？分析：关键约束是只有 2 个蛋：如果第一个蛋碎了，只剩一个蛋，只能从下到上逐层试如果第一个蛋没碎，可以继续用两个蛋搜索更高的区间设最少需要  次尝试。第一个蛋应该从哪层开始扔？如果第一次从第  层扔：若碎了：只剩 1 个蛋，需要逐层检查第  到第  层，最多  次，加上已用的 1 次共  次。若没碎：还有 2 个蛋，还剩  次机会。所以第二次应该再往上跳  层（即从第  层扔）。以此类推，第一个蛋的扔掷楼层依次为：能覆盖的最高楼层为：要求 ，解：：，。第一次从第 14 层扔，第二次从第 27 层扔（），第三次从第 39 层扔（），以此类推。推广：若有  个蛋、 次尝试，最多能确定  层楼。2 蛋时退化为 ，与上面一致。8.3 三升和五升瓶子装四升水在抖音上玩过类似的小游戏~问题：只有一个 3 升容器和一个 5 升容器（无刻度），如何精确量出 4 升水？解法（共 6 步）：步骤操作5 升瓶3 升瓶0初始状态001装满 5 升瓶502从 5 升瓶倒入 3 升瓶至满233倒空 3 升瓶204将 5 升瓶中的 2 升倒入 3 升瓶025装满 5 升瓶526从 5 升瓶倒入 3 升瓶至满（倒入 1 升）43最终 5 升瓶中恰好有 4 升水。数学本质：这是一个丢番图方程问题。我们需要找到整数  使得 。一组解为 （即”倒掉 1 次 5 升 + 装入 3 次 3 升”），上面的操作序列正是对这个解的物理实现。根据裴蜀定理（Bézout’s identity）， 可以表示任何  的倍数，即任意整数，所以 1 到 5 升的任意整数量都可以量出。丢番图方程，就是只要求整数解的方程。

[ZH-960C1AA1E9#text:0033]
对于二元一次丢番图方程  ，它有整数解的充要条件是  ，也就是  的最大公约数必须整除  。注意这里是“除”不是“除以”。若  ，则  必须是偶数。九、机试机试采用线下编程形式，2 小时内完成，只能使用基础库（numpy、math 等），不能使用 sklearn 等高级库。以下内容仅仅是我根据学长们的回忆整理的。大部分是只记得操作是什么，不记得题目。目前的题目是在我理解的基础上编写的。9.1 文件读写与异常值处理机试第一大题通常从文件读写开始。常见格式为CSV或TXT。import numpy as np



[ZH-960C1AA1E9#text:0034]
def read_csv(filepath, delimiter=&#39;,&#39;, has_header=True):
    &#34;&#34;&#34;读取 CSV 文件，返回数据矩阵和表头&#34;&#34;&#34;
    with open(filepath, &#39;r&#39;, encoding=&#39;utf-8&#39;) as f:
        lines = f.readlines()
    
    

[ZH-960C1AA1E9#text:0035]
header = None
    start = 0
    if has_header:
        header = lines[0].strip().split(delimiter)
        start = 1
    
    

[ZH-960C1AA1E9#text:0036]
data = []
    for line in lines[start:]:
        row = line.strip().split(delimiter)
        data.append([float(x) if x != &#39;&#39; else np.nan for x in row])
    
    

[ZH-960C1AA1E9#text:0037]
return np.array(data), header异常值检测与处理：def detect_outliers_iqr(data, column_idx):
    &#34;&#34;&#34;基于 IQR 方法检测异常值&#34;&#34;&#34;
    col = data[:, column_idx]
    col_clean = col[~np.isnan(col)]
    
    

[ZH-960C1AA1E9#text:0038]
Q1 = np.percentile(col_clean, 25)
    Q3 = np.percentile(col_clean, 75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    
    

[ZH-960C1AA1E9#text:0039]
mask = (col &lt; lower) | (col &gt; upper)
    return mask



[ZH-960C1AA1E9#text:0040]
def handle_outliers(data, column_idx, method=&#39;median&#39;):
    &#34;&#34;&#34;处理异常值：用中位数或均值替换&#34;&#34;&#34;
    mask = detect_outliers_iqr(data, column_idx)
    col = data[:, column_idx].copy()
    clean_values = col[~mask &amp; ~np.isnan(col)]
    
    

[ZH-960C1AA1E9#text:0041]
if method == &#39;median&#39;:
        fill_value = np.median(clean_values)
    else:
        fill_value = np.mean(clean_values)
    
    

[ZH-960C1AA1E9#text:0042]
col[mask | np.isnan(col)] = fill_value
    data[:, column_idx] = col
    return data9.2 逻辑回归手写实现import numpy as np



[ZH-960C1AA1E9#text:0043]
class LogisticRegression:
    &#34;&#34;&#34;手写逻辑回归（二分类）&#34;&#34;&#34;
    
    

[ZH-960C1AA1E9#text:0044]
def __init__(self, lr=0.01, n_iter=1000):
        self.lr = lr
        self.n_iter = n_iter
    
    

[ZH-960C1AA1E9#text:0045]
def sigmoid(self, z):
        # 数值稳定版本
        return np.where(z &gt;= 0, 1 / (1 + np.exp(-z)),np.exp(z) / (1 + np.exp(z)))
    
    

[ZH-960C1AA1E9#text:0046]
def fit(self, X, y):
        &#34;&#34;&#34;训练模型
        X: (n_samples, n_features)
        y: (n_samples,)，取值 0 或 1
        &#34;&#34;&#34;
        n, d = X.shape
        self.w = np.zeros(d)
        self.b = 0.0
        
        

[ZH-960C1AA1E9#text:0047]
for _ in range(self.n_iter):
            z = X @ self.w + self.b
            y_pred = self.sigmoid(z)
            
            

[ZH-960C1AA1E9#text:0048]
# 梯度
            error = y_pred - y          # (n,)
            grad_w = (X.T @ error) / n  # (d,)
            grad_b = np.mean(error)     # scalar
            
            

[ZH-960C1AA1E9#text:0049]
# 更新
            self.w -= self.lr * grad_w
            self.b -= self.lr * grad_b
    
    

[ZH-960C1AA1E9#text:0050]
def predict_proba(self, X):
        return self.sigmoid(X @ self.w + self.b)
    
    

[ZH-960C1AA1E9#text:0051]
def predict(self, X, threshold=0.5):
        return (self.predict_proba(X) &gt;= threshold).astype(int)9.3 Softmax 回归（多分类）class SoftmaxRegression:
    &#34;&#34;&#34;手写 Softmax 回归（多分类）&#34;&#34;&#34;
    
    

[ZH-960C1AA1E9#text:0052]
def __init__(self, lr=0.01, n_iter=1000):
        self.lr = lr
        self.n_iter = n_iter
    
    

[ZH-960C1AA1E9#text:0053]
def softmax(self, z):
        &#34;&#34;&#34;数值稳定的 softmax&#34;&#34;&#34;
        z_shifted = z - np.max(z, axis=1, keepdims=True)
        exp_z = np.exp(z_shifted)
        return exp_z / np.sum(exp_z, axis=1, keepdims=True)
    
    

[ZH-960C1AA1E9#text:0054]
def one_hot(self, y, K):
        n = len(y)
        oh = np.zeros((n, K))
        oh[np.arange(n), y.astype(int)] = 1
        return oh
    
    

[ZH-960C1AA1E9#text:0055]
def fit(self, X, y):
        n, d = X.shape
        K = len(np.unique(y))
        Y = self.one_hot(y, K)
        
        

[ZH-960C1AA1E9#text:0056]
self.W = np.zeros((d, K))
        self.b = np.zeros(K)
        
        

[ZH-960C1AA1E9#text:0057]
for _ in range(self.n_iter):
            z = X @ self.W + self.b
            probs = self.softmax(z)      # (n, K)
            
            

[ZH-960C1AA1E9#text:0058]
error = probs - Y            # (n, K)
            self.W -= self.lr * (X.T @ error) / n
            self.b -= self.lr * np.mean(error, axis=0)
    
    

[ZH-960C1AA1E9#text:0059]
def predict(self, X):
        z = X @ self.W + self.b
        probs = self.softmax(z)
        return np.argmax(probs, axis=1)9.4 评估指标手写实现def confusion_matrix(y_true, y_pred):
    &#34;&#34;&#34;二分类混淆矩阵&#34;&#34;&#34;
    TP = np.sum((y_true == 1) &amp; (y_pred == 1))
    FP = np.sum((y_true == 0) &amp; (y_pred == 1))
    FN = np.sum((y_true == 1) &amp; (y_pred == 0))
    TN = np.sum((y_true == 0) &amp; (y_pred == 0))
    return TP, FP, FN, TN



[ZH-960C1AA1E9#text:0060]
def precision_recall_f1(y_true, y_pred):
    TP, FP, FN, TN = confusion_matrix(y_true, y_pred)
    precision = TP / (TP + FP) if (TP + FP) &gt; 0 else 0
    recall = TP / (TP + FN) if (TP + FN) &gt; 0 else 0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) &gt; 0 else 0
    return precision, recall, f1



[ZH-960C1AA1E9#text:0061]
def auc_score(y_true, y_scores):
    &#34;&#34;&#34;
    计算 AUC（Mann-Whitney U 定义）
    &#34;&#34;&#34;
    pos = y_scores[y_true == 1]
    neg = y_scores[y_true == 0]
    
    

[ZH-960C1AA1E9#text:0062]
total = 0
    for p in pos:
        total += np.sum(neg &lt; p) + 0.5 * np.sum(neg == p)
    
    

[ZH-960C1AA1E9#text:0063]
return total / (len(pos) * len(neg)) if len(pos) * len(neg) &gt; 0 else 09.5 距离计算def euclidean_distance(a, b):
    &#34;&#34;&#34;欧氏距离&#34;&#34;&#34;
    return np.sqrt(np.sum((a - b) ** 2))



[ZH-960C1AA1E9#text:0064]
def manhattan_distance(a, b):
    &#34;&#34;&#34;曼哈顿距离&#34;&#34;&#34;
    return np.sum(np.abs(a - b))



[ZH-960C1AA1E9#text:0065]
def cosine_similarity(a, b):
    &#34;&#34;&#34;余弦相似度&#34;&#34;&#34;
    dot = np.dot(a, b)
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)9.6 TF-IDF 手写实现（完整代码见 4.5 节）9.7 编辑距离手写实现（完整代码见 4.4 节）9.8 反向传播手写实现（简单两层网络）import numpy as np



[ZH-960C1AA1E9#text:0066]
class SimpleMLP:
    &#34;&#34;&#34;两层全连接网络，手写前向和反向传播&#34;&#34;&#34;
    
    

[ZH-960C1AA1E9#text:0067]
def __init__(self, input_dim, hidden_dim, output_dim, lr=0.01):
        # Xavier 初始化
        self.W1 = np.random.randn(input_dim, hidden_dim) * np.sqrt(2.0 / input_dim)
        self.b1 = np.zeros(hidden_dim)
        self.W2 = np.random.randn(hidden_dim, output_dim) * np.sqrt(2.0 / hidden_dim)
        self.b2 = np.zeros(output_dim)
        self.lr = lr
    
    

[ZH-960C1AA1E9#text:0068]
def relu(self, z):
        return np.maximum(0, z)
    
    

[ZH-960C1AA1E9#text:0069]
def softmax(self, z):
        z -= np.max(z, axis=1, keepdims=True)
        exp_z = np.exp(z)
        return exp_z / np.sum(exp_z, axis=1, keepdims=True)
    
    

[ZH-960C1AA1E9#text:0070]
def forward(self, X):
        self.z1 = X @ self.W1 + self.b1
        self.a1 = self.relu(self.z1)
        self.z2 = self.a1 @ self.W2 + self.b2
        self.probs = self.softmax(self.z2)
        return self.probs
    
    

[ZH-960C1AA1E9#text:0071]
def backward(self, X, y_onehot):
        n = X.shape[0]
        
        

[ZH-960C1AA1E9#text:0072]
# 输出层梯度（softmax + cross-entropy）
        dz2 = self.probs - y_onehot           # (n, output_dim)
        dW2 = (self.a1.T @ dz2) / n
        db2 = np.mean(dz2, axis=0)
        
        

[ZH-960C1AA1E9#text:0073]
# 隐藏层梯度
        da1 = dz2 @ self.W2.T                 # (n, hidden_dim)
        dz1 = da1 * (self.z1 &gt; 0)             # ReLU 导数
        dW1 = (X.T @ dz1) / n
        db1 = np.mean(dz1, axis=0)
        
        

[ZH-960C1AA1E9#text:0074]
# 参数更新
        self.W2 -= self.lr * dW2
        self.b2 -= self.lr * db2
        self.W1 -= self.lr * dW1
        self.b1 -= self.lr * db1
    
    

[ZH-960C1AA1E9#text:0075]
def train_step(self, X, y_onehot):
        self.forward(X)
        self.backward(X, y_onehot)
        # 交叉熵损失
        loss = -np.mean(np.sum(y_onehot * np.log(self.probs + 1e-8), axis=1))
        return loss前文笔记里肯定会存在一些错误，如有问题可以及时指正~
