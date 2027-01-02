# DG 物理页 1–22 内容复核

复核对象

- `co-work-anl-notes/output/DG/study-notes.md`
- `co-work-anl-notes/output/DG/source-transcript.md`
- 工作段 `work/notes-86e9d9c07ea94a6f/notes/DG/parts/p001-p022/`
- 原图证据 `work/notes-86e9d9c07ea94a6f/notes/DG/project/pages/` 与 `regions/`

## 总体结论

- 物理页 1–22 均有页标题，左右栏主题的排列总体正确，没有发现整页左右栏互换或把第 15–22 页主题错接到前一页。第 22 页的证明断点也正确保留到第 23 页。
- `study-notes.md` 和 `source-transcript.md` 当前页段已有的 10 个 Markdown 图链接（f1、f2、f3、f5）均能解析到 `output/DG/` 下的实际文件，没有断链。物理页 15–22 只有文字图示描述，没有正式 Markdown 图链接。若交付要求读者可直接打开这些图示证据，需另加对应链接。
- 下面列出会影响公式可读性、数学含义或内容保真的问题。`source-transcript` 中作者原笔的笔误仍可保留，但 `study-notes` 应在原式旁给出明确订正，不能只把订正藏在末尾复核附录。

## 严重问题

### DG-FRONT-01　学习稿中 `\ne`、`\nabla` 等命令被拆成换行

- 文件与行号 `output/DG/study-notes.md:65–66, 621–632, 660–661, 838–839, 916–925, 1254–1255, 1275–1276`。
- 例如 `r'(t)\ne0` 变成两行 `r'(t)` / `e0`，`\nabla f(p)` 变成 `\nabla` 的首字母缺失后留下 `abla`，`p\ne q` 和 `z\ne-3` 也被拆开。这是 Markdown/TeX 正文损坏，不是原稿笔误，读者会得到错误或无法渲染的公式。
- 建议把这些行恢复为单行命令，至少恢复为 `r'(t)\ne0`、`r_u\times r_v\ne0`、`\nabla f(p)\cdot h`、`p\ne q`、`z\ne-3` 等。`source-transcript.md` 对应内容没有这类拆行，应以它为恢复基准。

### DG-FRONT-02　物理页 19 的内积对象误写

- 文件与行号 `output/DG/source-transcript.md:1341`、`output/DG/study-notes.md:1346`。
- 当前为 `dr\cdot dr=(ds)^2`。原图 p0019-r1c1 和页段首读均为 `dr\cdot dn=(ds)^2`，下一行才是未完成的 `-dr\cdot dn=`。当前写法改变了关键推导对象。
- 建议改回 `dr\cdot dn=(ds)^2`，并保留下一行的原稿未完标记。

### DG-FRONT-03　物理页 13 的交叉项被写成逗号

- 文件与行号 `output/DG/source-transcript.md:1019`、`output/DG/study-notes.md:1024`。
- 当前为 `E(u)du^2+2F(u)du,dv+G(u)dv^2`。原图 p0013-r2c2 明确是乘积 `2F(u)\,du\,dv`，不是逗号分隔的两个量。该项是第一基本形式的核心交叉项。
- 建议在两份正文中统一为 `E(u)du^2+2F(u)\,du\,dv+G(u)dv^2`，必要时注明原图的字距而不是逗号。

## 中等问题

### DG-FRONT-04　物理页 4 的范数导数漏了撇号，且原式缺因子 2 未在主文旁明确

- 文件与行号 `output/DG/source-transcript.md:250`、`output/DG/study-notes.md:250`。
- 当前末项为 `\|r'(t)\|\|r(t)\|'`，应至少按可见对象写成 `\|r'(t)\|\|r'(t)\|'`。原图末项还少一个系数 2，复核附录提到了这类错误，但主段没有紧邻说明。
- 建议保真稿写出可见的 `\|r'(t)\|\|r'(t)\|'`，并在学习稿紧邻处加蓝色订正 `2\|r'(t)\|\|r'(t)\|'`，明确这是原板书缺因子。

### DG-FRONT-05　物理页 3 的 Frenet 矩阵与反对称性矛盾

- 文件与行号 `output/DG/source-transcript.md:192`、`output/DG/study-notes.md:192`。
- 当前矩阵第二行首项仍为 `+k(s)`，但前文明确说线性化矩阵反对称，Frenet 公式应给 `-k(s)`。末尾复核附录虽写了订正，正文公式本身仍会被读者当作成立结果。
- 建议保留原矩阵作为黑字转写，同时紧邻矩阵加蓝色订正“按反对称性第二行首项为 `-k(s)`”，或在学习稿正文直接展示订正矩阵并回链原图。

### DG-FRONT-06　物理页 14 的保角面积因子在正文仍是单个 `\lambda`

- 文件与行号 `output/DG/source-transcript.md:1113–1115`、`output/DG/study-notes.md:1118–1120`。
- 当前行写 `\sqrt{\det G}=\lambda\sqrt{\det\tilde G}|J|`，末端又保留 `\lambda^2=1`。二维保角变换把长度放大 `\lambda` 时，面积应放大 `\lambda^2`。附录 line 4161 只给了订正结论，未修正文中易误读的单因子行。
- 建议把学习稿的结论明确写成 `dA_2=\lambda^2dA_1`（取 `\lambda>0`），原始蓝笔行另以“原稿待核”保存。若保真稿继续保留单因子，必须在同一段清晰标注它是原笔错误。

### DG-FRONT-07　物理页 11 的叉积向量/标量错误只有说明，没有内联订正

- 文件与行号 `output/DG/source-transcript.md:886`、`output/DG/study-notes.md:891`。
- 当前保留 `r_u\times r_v=\sqrt{EG-F^2}`。原图确实如此，但左侧等式把向量直接等于标量。末尾附录 line 4160 才写出正确关系 `\lVert r_u\times r_v\rVert=\sqrt{EG-F^2}`。
- 建议在物理页 11 的学习段立即跟出正确的范数式，并将原式标为“原稿向量/标量混用”，避免读者把错误式当定义。

### DG-FRONT-08　物理页 6 的初始速度与单位切向量互相不相容

- 文件与行号 `output/DG/source-transcript.md:540–547`、`output/DG/study-notes.md:540–547`。
- 当前同时给出 `r_2'(0)=(-\sqrt6/2,\sqrt6/2,\sqrt2)` 和 `T_2(0)=(-\sqrt2/4,\sqrt6/4,\sqrt2/2)`。按页段复核，`g'(0)=2` 与旋转保持范数支持首分量应为 `-\sqrt2/2`，否则当前 `r_2'(0)` 无法归一化成所列 `T_2(0)`。
- 建议主段把原图候选和复算结果并列，明确采用哪一个值。末尾附录 line 4158 已指出差异，但没有把可用读法落到本页公式旁。

### DG-FRONT-09　物理页 22 的证明接缝把微分式写成 `dn+c,dr`

- 文件与行号 `output/DG/source-transcript.md:1543`、`output/DG/study-notes.md:1548`。
- 当前文字为“即 `dn+c,dr=0`”。这会把乘法写成逗号，且跨到 p23 的自然接缝应是 `dn+c\,dr=0` 或更清楚的 `d(n+cr)=0`。
- 建议改成带乘号的式子，并保留“证明跨到第 23 页”的边界说明。

### DG-FRONT-10　学习稿中物理页 17、19、22 的 `\qquad` 也发生了转义损坏

- 文件与行号 `output/DG/study-notes.md:1313, 1427, 1621`。
- p17 的圆柱式为 `R^2,qquad r(...)`，p19 和 p22 的行内公式出现 `,qquad` 而没有反斜杠。它们虽比 `\ne` 拆行更容易猜出含义，但会造成错误的 TeX 排版。
- 建议分别恢复为 `R^2,\qquad r(...)`、`(ds)^2,\qquad -dr\cdot dn`，以及 `r_\alpha=... ,\qquad n_\alpha=...`。

### DG-FRONT-11　物理页 21 的单位方向乘号在学习稿丢失

- 文件与行号 `output/DG/study-notes.md:1534`。
- 当前为 `e=\cos\theta,e_1+\sin\theta,e_2`，逗号替代了原式中的薄空格乘号 `\,`。这会被读成三个逗号分隔项，且与后面的二次型推导不一致。`source-transcript.md:1440` 保留了正确的 `e=\cos\theta\,e_1+\sin\theta\,e_2`。
- 建议按 source transcript 恢复该行。

### DG-FRONT-12　物理页 22 右栏的方向导数原式被压缩成概述

- 文件与行号 `output/DG/source-transcript.md:1617`、`output/DG/study-notes.md:1622`。
- p0022 右栏原图在链式法则后还写出 `\partial F/\partial\chi=\chi`（并注明坐标下，随后说明 `\chi\in T_pS` 一类的结论）。当前正文只写“方向导数为坐标系数的线性组合”，没有保留这条可见的原式。工作段 `p019-p022-source-transcript.md` 也保留了该行的直接读法。
- 建议在两份正文补出原式，字形不稳处加 `DG22-Q1`，不要用概述替代原稿可见公式。

## 复核附录已覆盖、但建议内联的项目

以下不是新发现的原图歧义，正式稿末尾“独立复核修订记录”已经提到，但当前主段仍保留易误读原式，故列出便于返工时一起处理

- p5 `F=-dV/dt`、`m\,dx^2/dt^2=F` 和能量草算的变量混用。对应 `study-notes.md:372–407`，附录 line 4157 给出 `F=-V'(x)`、`u=\dot x` 的复算。建议在 p5 主段旁加蓝色订正。
- p6 的 `B_2`/`T_2` 数值差异，附录 line 4158 说明了候选，但主段没有逐式对照。
- p9 黑字 `r_{\bar v}=u_{\bar v}r_v+v_{\bar v}r_v` 是原稿笔误，附录 line 4159 给出正确链式法则。建议把正确式放在同一段，而不是只放在末尾。
- p14、p11 的订正同上，末尾附录可作为来源记录，但不能替代复习段的可用公式。

## 复核后建议

先修复 DG-FRONT-01、02、03、10、11 的正文损坏和明显错位，再把 DG-FRONT-04、05、06、07、08、09 的订正内联到学习稿。修订后重新检查 p1–22 的 TeX 行，重新验证图链接和正文哈希。
