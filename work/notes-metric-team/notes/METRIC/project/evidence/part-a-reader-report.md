# METRIC 首读报告（物理页 1–22）

## 任务与原件

- RUN：`notes-metric-team`
- 读者身份：`Boss-METRIC-A`
- 原件：`input/pdf/带度量的空间.pdf`
- SHA-256：`e0085f736735c095d32df2337d8447905f22f9089a9d5ea6a3350e13ff15801a`
- 物理范围：第 1–22 页，共 22 页
- 输出目录：`work/notes-metric-team/notes/METRIC/parts/p001-p022/`

## 实际使用的工具与视觉证据

1. 先读取 `metric-notes/AGENTS.md`、`math-notes-evidence-audit/SKILL.md`、`references/protocol.md` 和 `references/tools.md`。
2. 运行 `python .agents/skills/math-notes-evidence-audit/scripts/selftest.py`，47 项回归测试通过。
3. 检查已有准备清单 `work/notes-metric-team/notes/METRIC/project/manifest.json`，确认物理页图和六区网格图已由 `prepare_pdf.py` 生成。
4. 首读先查看整页 montage：
   - `../../project/fullsheet-01-04.jpg`
   - `../../project/fullsheet-05-08.jpg`
   - `../../project/fullsheet-09-12.jpg`
   - `../../project/fullsheet-13-16.jpg`
   - `../../project/fullsheet-17-20.jpg`
   - `../../project/fullsheet-21-22.jpg`
5. 再用 `view_image` 查看原始整页 `../../project/pages/p0001.png`–`p0022.png`，并在公式或页边字较小时查看对应的 `../../project/regions/pXXXX-rYcZ.png`。本次实际放大抽查包括 P04、P05、P06、P10 等页的区域图，所有页均在整页图上做版面和留白检查。
6. 只在独立首读完成后对照 `work/pilots/METRIC-p001-p003/source-transcript.md` 和 `study-notes.md`，P01–P03 保留 pilot 的来源锚点，并在本稿中继续标记疑字。

## 页码覆盖与主要观察

| 页 | 覆盖 | 版面/内容观察 |
|---:|---|---|
| 1 | 整页 + 六区 | 几乎空白，仅偏右上淡弧痕。 |
| 2 | 整页 + 六区 | 右上紫色注记和蓝色印刷提示；中部双线性型、矩阵表示与合同变换。 |
| 3 | 整页 + 六区 | 左栏根、非退化、秩和对称；右栏三道习题与 Cartan 三对角矩阵。 |
| 4 | 整页 + 六区 | 左栏正交补定义和维数公式，右栏 Rayleigh 商与正定例。 |
| 5 | 整页 + 六区 | Gram–Schmidt 逐步消元，页右积分矩阵正定、Hadamard 不等式。 |
| 6 | 整页 + 六区 | 分块矩阵与 Witt 消去，蓝笔 Schur 补证明。 |
| 7 | 整页 + 六区 | P06 参数方程接续，列出合同变换参数和 $Q\in GL$。 |
| 8 | 整页 + 六区 | 惯性指标、初等合同变换、标准块示意和直和记号。 |
| 9 | 整页 + 六区 | 斜对称型消元递推、二维斜块、偶数维结论。 |
| 10 | 整页 + 六区 | 正交化与正定型等价判据，$P^TAP=I$ 处保留红色待证。 |
| 11 | 整页 + 六区 | P10 待证的块消元、顺序主子式和对角化。 |
| 12 | 整页 + 六区 | 球面上的二次型极值和正定充要判据。 |
| 13 | 整页 + 六区 | 二次型极化、级数/函数列旁注、多元 Taylor 与 Hessian。 |
| 14 | 整页 + 六区 | Hessian 续式，欧氏空间范数、Cauchy、三角不等式和距离。 |
| 15 | 整页 + 六区 | Gram–Schmidt 公式、投影图、$W\oplus W^\perp$ 分解。 |
| 16 | 整页 + 六区 | 最近点勾股分解和最小二乘正规方程。 |
| 17 | 整页 + 六区 | 欧氏空间定义、极化、正交基与正交矩阵。 |
| 18 | 整页 + 六区 | $SO(n)$、反射/旋转二维矩阵、正交补 Lemma。 |
| 19 | 整页 + 六区 | 特征值、实/复特征向量、二维不变平面和旋转块。 |
| 20 | 整页 + 六区 | 旋转块的逐项构造、块直和、复特征向量。 |
| 21 | 整页 + 六区 | 自伴条件与 $A^T=A$，不同特征值的特征向量正交。 |
| 22 | 整页 + 六区 | 对称矩阵正交对角化归纳证明，页底定义伴随映射。 |

## 已写入的交付物

- `source-transcript.md`：按物理页序 P01–P22，保留公式、题目、旁注、颜色和疑字。
- `study-notes.md`：按双线性型、正交补、正定型、斜对称型、欧氏空间、正交/自伴谱分解重排，补证用蓝色 callout 说明。
- `source-map.md`：Pxx 单元到整页/区域图和学习稿章节的映射。
- `uncertainties.md`：30 项仍需第二读者复核的疑点，逐项给出页码与图像证据路径。

## P22 → P23 接缝提示

P22-C 在页底刚定义

$$
(T\alpha,\beta)=(\alpha,T^*\beta),
$$

并写 $T^*:V\to V$。第 23 页应从伴随映射的存在/唯一性、矩阵表示 $[T^*]=A^T$（在标准正交基或一般 Gram 矩阵下的相应公式）继续。P22 还刚结束对称矩阵正交对角化归纳，下一页若转到自伴/正规算子，应先承接“正交补在 $A$ 下不变”和不同特征值正交，避免把 P22 的 $A$（对称矩阵）与 P22-C 的 $T$（一般线性算子）混为一物。

## 内容状态与下一步

这是独立首读提议稿，不是最终冻结稿。当前已覆盖物理第 1–22 页全部整页和六区网格，仍有 `uncertainties.md` 所列 30 项疑点，主要集中于 P06–P08 分块合同参数、P12–P14 极值/Hessian 条件和 P17–P20 旋转块符号。下一步应由新的非作者读者先盲读原图，再逐区对照本稿，尤其核验 P06–P08 的参数方程、P10 红色待证处、P22-C 与 P23 的伴随接缝。完成第二读后再生成正式 ledger 和审计报告，不应把本报告当作三轮终审通过。
