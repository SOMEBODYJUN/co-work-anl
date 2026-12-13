# DD 中文论文

暂题《非单调近端点算法中次单调性与残差正则性的定量补偿》。作者与单位待定。[阅读 21 页编译稿](DD_draft.pdf) · [打开 LaTeX 入口](main.tex)

## 编译

安装带中文支持的 TeX Live，包括 XeLaTeX、BibTeX、latexmk、CTeX、Fandol 字体、AMS、TikZ、natbib、booktabs、tabularx、enumitem、geometry、needspace、hyperref、cleveref 与 fancyhdr。在本目录执行

    bash build.sh

生成 DD_draft.pdf，中间文件在 build/。源稿由 main.tex、sections/ 下九个 TeX 文件与 references.bib 组成。图 1 和图 2 均在正文中用 TikZ 绘制。版式为 A4、11pt、25mm 页边距。

## 阅读顺序与研究依据

| 节次与源文件 | 内容 | 研究依据 |
| --- | --- | --- |
| 摘要与第 1 节 [frontmatter](sections/frontmatter.tex)、[introduction](sections/introduction.tex) | 从给定的距离收缩目标提出正反两个问题，表 1 对比归一化常数。 | [参考文献](references.bib) |
| 第 2 节 [geometry](sections/geometry.tex) | 定义允许的近端对、原算子残差与两个控制函数，证明近端三角形的两个距离下界。 | [共同单步条件](../../research/topics/dd2/core.md) |
| 第 3 节 [dd1](sections/dd1.tex) | 线性误差界下的双向补偿、分段阈值和局部收敛。射线例区分固定权重估计和允许自由权重的命题。 | [DD11 和 DD12](../../research/topics/dd2/dd1_recovery.md) |
| 第 4 节 [global](sections/global.tex) | 闭凸解集的一步定理、一般闭集的反例及相邻两步的收敛条件。 | [C522–C523](../../research/topics/dd2/one_step_point_convergence.md)、[C521](../../research/topics/dd2/two_edge_index.md) |
| 第 5 节 [dd2](sections/dd2.tex) | 一般残差界的三段补偿、反向判据、投影序列与轨道长度。 | [三段定理](../../research/topics/dd2/core.md)、[投影估计](../../research/topics/dd2/convex_target_integral_thresholds.md#dd2-projection-bellman)、[长度势](../../research/topics/dd2/original_f_conditions.md) |
| 第 6 节 [dd3](sections/dd3.tex)、[parameters](sections/parameters.tex) | 有限维满射性与局部限制，目标降距的参数反演，原算子角度条件和双线性耦合鞍点例。 | [C477–C478](../../research/topics/dd2/global_proximal_solvability.md)、[C479–C481](../../research/topics/dd2/parameter_selection.md) |
| 第 7 节 [conclusion](sections/conclusion.tex) | 闭仿射包中无内球时的点收敛与一般情形下的有限长度问题。 | [一步收敛](../../research/topics/dd2/one_step_point_convergence.md)、[长度势](../../research/topics/dd2/original_f_conditions.md) |

## 定理和比较的范围

- 第 2–5 节在实 Hilbert 空间中讨论。凡使用一般闭集的最近点，假设中均包含其存在性。定理 4.2 的低 \(L\) 分支使用解集在闭仿射包中含有内球的条件。有限维非空凸集自动满足此条件。第 6 节以有限维不动点原理或度理论证明的存在性结论保留有限维假设。
- 第 5 节的单步定理允许残差界函数不单调。若严格超水平集的下确界属于该集合，需区分严格端点。图 2 的阴影区涉及固定尺度上可改变算子的单步构形。由投影变差得到点收敛时又加上了严格递增同胚等条件。
- 表 1 对照 Luke 与 Tam 的假设 2(d)(ii)、定理 2 及 Alcantara 的 arXiv:2611.20523v2 注 3.5。例 3.5 超出后者的固定权重范围，注 3.6 验证它仍满足命题 3.4(b)。第 6 节将同伦先验界与 Brito、Lara 和 Yuan 的 arXiv:2611.23997v1 定理 3.1、推论 3.12 比较。
- 本稿沿用[作者大纲](../../research/manuscripts/dd2/DD2_outline_and_pro_handoff.md#dd-paper-author-outline)的研究内容。各节的编排与论证以本目录源稿为准。论文修订不改变研究台账的验收状态，也未对文献优先权作出认定。
