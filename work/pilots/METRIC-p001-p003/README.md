# 《带度量的空间》三页识图试跑

试读原 PDF 的物理第 1–3 页。第 1 页只有一处淡折痕，第 2、3 页有数学正文。原件共 44 页，已按 Git LFS 字节数和 SHA-256 校对。两人各自查看了三张整页图与 18 张重叠裁图，协调者根据独立对照修改了两份初稿。这是三页试跑记录，整书任务仍为待认领。

| 交付 | 用途 |
| --- | --- |
| [保真转写](source-transcript.md) | 按物理页序，保留异色笔记、原式和未能定读的笔迹 |
| [复习稿](study-notes.md) | 整理双线性型、合同、左右根和正定性例题，补齐推导 |
| [试跑提示词](../../../prompts/ocr-page-pilot.md) | 首读、独立二读、合稿与交接的可复制任务词 |
| [原图清单](pilot-source.json) | 完整原件指纹、三页图与十八区的坐标、定向裁片和哈希 |
| [二读盲记](visual-second-blind.md) · [两稿对照报告](visual-second-report.md) | 实际审阅线程 `metric_visual_second`，模型 `gpt-6.3-astra`，推理强度 `xhigh`。对照报告的哈希对应修改前的两份初稿 |

## 来源定位

页区由上至下为 r1–r3、由左至右为 c1–c2。坐标以 240 dpi 整页左上为原点。已提交的定向裁片以原 PDF 重新渲染至 600 dpi，完整坐标见原图清单。

| 物理页 | 页区 | 转写单元 | 复习稿位置 |
| --- | --- | --- | --- |
| 1 | r1c2 | [P01-A](source-transcript.md#p01-a) 淡线和短痕，其余五区留白 | [页序说明](study-notes.md#scope) |
| 2 | r1c1、r2c1 | [P02-A/B](source-transcript.md#p02-a) 内积、迹、矩阵和唯一性 | [双线性型与矩阵表示](study-notes.md#双线性型与矩阵表示) |
| 2 | r2c1 | [P02-C](source-transcript.md#p02-c) 同构及箭头 | [双线性型与矩阵表示](study-notes.md#双线性型与矩阵表示) |
| 2 | r2c1、r3c1、r1c2 | [P02-D/E](source-transcript.md#p02-d) 合同、蓝笔计算、紫笔注及印刷字 | [换基、合同与秩](study-notes.md#换基合同与秩)及[两个例子](study-notes.md#双线性型与矩阵表示) |
| 3 | r1c1、r2c1、r3c1 | [P03-A 至 C](source-transcript.md#p03-a) 两根定义、序列例、非退化 | [左根、右根与非退化](study-notes.md#左根右根与非退化) |
| 3 | r3c1 | [P03-D/E](source-transcript.md#p03-d) 秩与对称性 | [秩](study-notes.md#换基合同与秩)及[对称性](study-notes.md#对称与斜对称) |
| 3 | r1c2、r2c2、r3c2 | [P03-F 至 H](source-transcript.md#p03-f) 三道习题 | [三题与补完解答](study-notes.md#三道习题) |

第 2 页左侧黑笔第 4 项续至第 3 页左栏第 5 项。第 3 页右栏独立为习题，搭到裁图边缘的笔画按整页版面归位。

## 二读后保留的读法

| 编号 | 位置及候选 | 处理 |
| --- | --- | --- |
| P2-Q1 | 标准内积括注「欧氏／欧几」，列末及度量矩阵右下角 $n/m$ 近形 | 行首「标准」的同页字形支持「$n$ 维标准」；末下标仍列两读。维数只确定标准计算的下标，无法确定原笔。 [内积裁片](evidence/p02-dot-product.png) · [矩阵右下角](evidence/p02-matrix-corner.png) |
| P2-Q2 | 同构项首行近 $\forall\in\operatorname{End}_F V$，末词「函数／映射」 | 转写保留残式。复习稿明示采用有限维与固定基的前提，补齐单射和满射。 [原图裁片](evidence/p02-prop.png) |
| P3-Q1 | 左右根定义末字近「奇／异」，序列包含链末字近 $K/R$ | 转写保留字形疑点和包含链。复习稿按实序列说明三类空间的包含关系。 [定义裁片](evidence/p03-definition.png) · [序列裁片](evidence/p03-sequence.png) |
| P3-Q2 | 第一题最后一行近「记 $\lambda$ 是」，首笔也像数字连笔 | 转写保留残句。标准形另由正交投影给出完整推导。 [原图裁片](evidence/p03-eigenvalue.png) |
| P3-Q3 | Cartan 题全 $1$ 向量记号近 $\xi/g$ | 转写标明近读，复习稿明示自定 $g$。示意矩阵保留底端并列的 $-1,2,-1$，复习中由基差向量计算完整方阵。 [原图裁片](evidence/p03-cartan.png) |
| P3-Q4 | 非退化证明中列向量与 $0$ 之间近点／简略等号 | 原式保持点形。蓝色补证完整解释左右核。 [原图裁片](evidence/p03-nondegenerate.png) |
| P3-Q5 | 积分矩阵末行的指数各有附笔，近 $i-1,j-1$，字母细节仍有歧义 | 保留指数近读和分母原式。复习稿明确公式对应的指标起点。 [原图裁片](evidence/p03-hilbert.png) |

换基处还保留了原蓝笔的 $B$ 与末尾的 $X$。用一般坐标代入可核对 $B=P^TAP$ 的来源，正文中的蓝色补证给出坐标等式与完整推导。 [原图裁片](evidence/p02-change-of-basis.png)

三道题核对了通用推导，也对维数 1–5 做了精确算术抽检，分别检查投影矩阵、积分矩阵的顺序主子式和 Cartan 的 Gram 表示。
