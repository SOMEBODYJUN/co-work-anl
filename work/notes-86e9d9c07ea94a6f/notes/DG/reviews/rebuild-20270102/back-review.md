# DG 物理页 45–67 返工复核

范围：output/DG/study-notes.md、output/DG/source-transcript.md，以及 work/notes-86e9d9c07ea94a6f/notes/DG/parts/p045-p067/。行号按当前文件内容记录。报告只记录问题与建议，不修改正式稿或工作段。

## 结论摘要

- **高风险合并缺漏**：output/DG/study-notes.md 的物理页 45–67 仍主要是源稿式转录。工作段 work/notes-86e9d9c07ea94a6f/notes/DG/parts/p045-p067/study-notes.md 中已有的大量蓝色订正、推导和概念补全没有合入正式 study notes，尤其集中在页 45–46、51、53–62、64–66。建议以工作段 study notes 为基准逐页合并，保留 source-transcript 的原文证据。
- **高风险公式渲染损坏**：页 53–60 多处 \nabla 被合并成 abla，使联络、平行移动和曲率公式不可读。页末复核摘要的 \nabla\cdot B 也被断成两行。
- **主题组织问题**：页 45–52 在正式 study notes 中各出现两次通用页眉，打断连续主题和目录定位。
- **图像/证据链接**：对两份正式输出中的图像引用做了相对路径和文件可读性检查。共 68 个引用，均能解析，未发现缺失或零尺寸图；details/45…46、evidence p0047–p0066、figures DG-053…DG-060 等证据入口存在。当前主要问题在文字合并和公式，而非链接缺失。

## 严重度：阻断阅读或会导致数学含义错误

### 1. 页 45–67 的正式 study notes 未合入工作段订正

- **文件/行号**：output/DG/study-notes.md:3356–4478，对照 work/notes-86e9d9c07ea94a6f/notes/DG/parts/p045-p067/study-notes.md:1–1194。
- **问题**：正式段保留了大量源稿式的半成品公式和原图缺字，却没有工作段中已完成的蓝色纠正、推导、术语解释和证据说明。页 45 的二阶项/测地圆展开、页 46 的度量纠正、页 51 的测地线分量式、页 53–60 的联络/曲率定义、页 62 的 Gauss–Bonnet 证明、页 64–66 的拓扑与闭曲面结论均受影响。
- **建议**：按物理页逐页把工作段 study notes 合并进正式稿。原始不确定字样保留在 source-transcript.md，正式 study notes 中应给出蓝色“原式/订正”配对，避免把源稿残缺内容当作最终公式。

### 2. 页 53–60 的 \nabla 全部损坏

- **文件/行号**：output/DG/study-notes.md:3771,3784,3801,3916,3942,4062–4066,4070,4076–4079。output/DG/source-transcript.md 的对应公式段仍保留了正确的 \nabla 写法，可作为恢复依据；页末复核摘要在 output/DG/study-notes.md:4464–4465 将 \nabla\cdot B 断成反斜杠行与 abla 行。
- **问题**：abla_XY 等文本会直接破坏 LaTeX，联络、协变导数、曲率张量和 Maxwell 复核式均无法按数学表达式渲染。
- **建议**：恢复为字面量 \nabla（例如 \nabla_XY、\nabla_{\dot\gamma(t)}V(t)、R(X,Y)Z=\nabla_X\nabla_YZ-...）。重新渲染页 53–60，并检查 Markdown 处理链不要把反斜杠吞掉。

### 3. 页 46 长度积分公式错误且无订正

- **文件/行号**：output/DG/study-notes.md:3415。
- **问题**：当前为 L=\int_0^1\frac{\sqrt{(dt/dt)^2}\,dt}{t^2}=\infty，既把路径参数的根式写成无信息的 dt/dt，又沿用图中文字的 t^2 分母。按该页度量，竖线应为 ds=|dt|/t，从 \epsilon 到 1 的长度为 \int_\epsilon^1dt/t=-\log\epsilon\to\infty。
- **建议**：在 study notes 中明确标注原图公式的疑点，给出上述订正。原图原样可留在 source-transcript。

### 4. 页 46 双曲盘度量缺少平方，未说明根式关系

- **文件/行号**：output/DG/study-notes.md:3425。
- **问题**：写成 ds=4(dx^2+dy^2)/(1-(x^2+y^2))^2=4|dw|^2/(1-|w|^2)^2，而图中公式是 ds^2=...。这会把长度元和长度平方混用。
- **建议**：改为 ds^2=4(dx^2+dy^2)/(1-|w|^2)^2=4|dw|^2/(1-|w|^2)^2，并在需要时补 ds=2|dw|/(1-|w|^2)。

### 5. 页 51 测地线分量式残缺

- **文件/行号**：output/DG/study-notes.md:3681。
- **问题**：当前仅有 d u^\alpha/ds+\sum \Gamma^\alpha_{\beta\gamma}X^\beta d u^\gamma/ds，缺少二阶导数、一个速度因子以及等式右端，容易被读成错误的测地线方程。
- **建议**：补成 d^2u^\alpha/ds^2+\sum_{\beta,\gamma}\Gamma^\alpha_{\beta\gamma}(du^\beta/ds)(du^\gamma/ds)=0，并解释 X 若代表切向量必须与 \dot\gamma 一致。

### 6. 页 53 方向导数公理把 Y 漏在左侧

- **文件/行号**：output/DG/study-notes.md:3786。
- **问题**：写成 D_{f\cdot X}=fD_XY，左侧缺 Y，算子与作用结果混在一起。
- **建议**：采用 D_{fX}Y=fD_XY，或者先说明 D_X 是作用于向量场的算子再写 D_{fX}=fD_X。工作段 study-notes.md:370–375 已给出订正。

### 7. 页 54 Lie 导数定义留下空白等号

- **文件/行号**：output/DG/study-notes.md:3833。
- **问题**：L_XY=〔原等号右侧未填〕作为正式学习稿仍是空缺。
- **建议**：补 L_XY=[X,Y]，并注明在坐标中为 X(Y)-Y(X) 的分量表达。图中红色空白仍可作为原图证据保留。

### 8. 页 56 平行移动公式缺少等号和定义

- **文件/行号**：output/DG/study-notes.md:3936。
- **问题**：当前为 \widetilde X(t)\,\Pi_{p\leftarrow\gamma(t)}(X(\gamma(t)))\in T_pM，两项连写，未定义 \widetilde X(t)，无法判断是乘法还是等式。
- **建议**：补 \widetilde X(t)=\Pi_{p\leftarrow\gamma(t)}X(\gamma(t))\in T_pM，并说明 \Pi 是沿路径的平行移动。工作段 study-notes.md:566–579 已完成该定义和用途说明。

### 9. 页 57 向量场展开误用 X^\beta

- **文件/行号**：output/DG/study-notes.md:3965，后文 3980 已改用 Y^\beta，前后不一致。
- **问题**：上下文是在展开 Y，当前却写 Y|_U=\sum X^\beta\partial/\partial u^\beta，导致系数变量错名。
- **建议**：统一为 Y|_U=\sum Y^\beta\partial/\partial u^\beta，再按工作段 study-notes.md:604–635 说明 Christoffel 符号的指标约定。

### 10. 页 59 把任意平行向量场误称为测地线

- **文件/行号**：output/DG/study-notes.md:4046。
- **问题**：D_{\dot\gamma(t)}(X)=0 后直接标注“测地线”。这只是沿曲线的平行场条件，只有取 X=\dot\gamma 时才给出测地线条件。
- **建议**：改为 D_{\dot\gamma}X=0 表示 X 沿 \gamma 平行；测地线另写 D_{\dot\gamma}\dot\gamma=0，并给出分量方程。工作段 study-notes.md:724–727 已作区分。

### 11. 页 60 曲率张量展开缺少输入分量

- **文件/行号**：output/DG/study-notes.md:4100。
- **问题**：当前 R(X,Y,Z)=\sum(R^\alpha_{\delta\beta\gamma}\partial/\partial u^\alpha) 没有 X^\beta Y^\gamma Z^\delta，表达式不依赖输入向量，数学上不完整。
- **建议**：补成带系数的展开，例如 R(X,Y)Z=\sum_{\alpha,\beta,\gamma,\delta}R^\alpha_{\delta\beta\gamma}X^\beta Y^\gamma Z^\delta\partial_{u^\alpha}，并与采用的指标顺序约定保持一致。工作段 study-notes.md:809–814 有完整写法。

### 12. 页 62 Gauss–Bonnet 公式遗漏 ds

- **文件/行号**：output/DG/study-notes.md:4178。
- **问题**：当前 \oint k_g+\iint_DK\,d\sigma=\oint_Cd\theta，边界积分缺少弧长元 ds，且 d\theta 两侧的积分记号粘连。
- **建议**：恢复 \oint_C k_g\,ds+\iint_DK\,d\sigma=\oint_Cd\theta，并说明沿有向边界积分。

### 13. 页 62 三角形角度项括号错位

- **文件/行号**：output/DG/study-notes.md:4210–4213。
- **问题**：写成 2\pi-\alpha_1+\alpha_2+\alpha_3，等价于只减去 \alpha_1，随后又写 \theta_1+\theta_2+\theta_3-\pi，缺少清晰的角和括号。
- **建议**：改为 2\pi-(\alpha_1+\alpha_2+\alpha_3)=\theta_1+\theta_2+\theta_3-\pi，并保留工作段对内角/外角约定的说明。

### 14. 页 65 闭曲面 Gauss–Bonnet 被写成只适用于球面

- **文件/行号**：output/DG/study-notes.md:4361。
- **问题**：标题是一般闭曲面公式，正文却直接写 \iint_SK\,d\sigma=2\pi\chi=4\pi(1-0)，把属数 g=0 的球面特例当成一般式。
- **建议**：先给 \iint_SK\,d\sigma=2\pi\chi=4\pi(1-g)，再另列球面 g=0 时为 4\pi。工作段 study-notes.md:1092–1097 已作区分。

### 15. 页 65 两个半曲面方程被合并成悬空等号

- **文件/行号**：output/DG/study-notes.md:4375–4382。
- **问题**：公式从 &=\iint K... 开始，单独出现 &\qquad +\\，再接第二个 \iint，既缺左端对象，也没有清楚写出两片曲面的关系和相加结果。
- **建议**：拆成两条完整式，分别写 \iint_{S_1}K\,d\sigma=2\pi-\oint_Ck_gds 与 \iint_{S_2}K\,d\sigma=2\pi-\int_{-C}k_gds，随后明确相加为 4\pi，并说明边界项因方向相反而抵消。工作段 study-notes.md:1100–1113 已有可直接采用的整理。

## 严重度：应在本轮修订中补齐，避免概念误读

### 16. 页 64 Euler 示性数 \chi=2 未限定曲面类型

- **文件/行号**：output/DG/study-notes.md:4323。
- **问题**：\chi=v-e+f=2 只适用于球面型闭曲面（属数 0），当前上下文没有限制说明。
- **建议**：写一般式 \chi=2-2g，并注明球面/凸多面体时 g=0 才等于 2。工作段 study-notes.md:1059–1060 有对应说明。

### 17. 页 66 负曲率反证缺少符号解释

- **文件/行号**：output/DG/study-notes.md:4403。
- **问题**：直接写 \iint -k(s)\,d\sigma=4\pi，没有说明 K=-k<0 时左侧应为负，而闭曲面 Gauss–Bonnet 在球面型情形要求 4\pi，矛盾由此产生。
- **建议**：补上 K=-k、k>0 和积分符号的解释，避免读者误以为 -k 本身可正积出 4\pi。

### 18. 页 66 g=0、g=1 例子未标为特例

- **文件/行号**：output/DG/study-notes.md:4416–4418。
- **问题**：g=0 K=1、g=1 K\equiv0 以断行短句出现，未说明这是示例或特定归一化下的模型。
- **建议**：标成“例/特例”，并说明 g 是曲面属数，K=1 不是所有 genus-0 曲面的唯一点态曲率描述。

### 19. 页 66 末尾 ③ theta、S、K 语义悬空

- **文件/行号**：output/DG/study-notes.md:4439。
- **问题**：只留下符号串，缺少前后句连接，无法判断是在列举参数、结论还是下一页标题。
- **建议**：参照工作段 study-notes.md:1188–1190 补成完整说明，至少写清 theta、曲面 S、高斯曲率 K 三者在该段中的角色；若是页边注，改成明确的注释格式。

## 页眉与段落组织

### 20. 页 45–52 每页出现重复通用页眉

- **文件/行号**：
  - p45 output/DG/study-notes.md:3356,3360
  - p46 3400,3404
  - p47 3450,3454
  - p48 3484,3488
  - p49 3529,3533
  - p50 3590,3594
  - p51 3641,3645
  - p52 3694,3698
- **问题**：同一物理页先出现“复习稿对应页段”通用占位页眉，紧接着又出现相同物理页的正式内容。目录、页内链接和主题连续性会被打断，也使读者误判为重复内容。
- **建议**：每页只保留一个物理页标题。若通用页眉用于机器合并标记，应移到 HTML 注释或合并前中间文件，不要出现在正式 study notes。

## 证据和图像核验结果

- output/DG/study-notes.md 与 output/DG/source-transcript.md 的 Markdown 图像引用各 68 个，按相对 output/DG 路径检查均存在且可读，尺寸均大于 10×10。
- 页 45–46 的 details/45…46、页 47–66 的 evidence p0047…p0066，以及 figures DG-053…DG-060 入口存在。未发现“重画图/原图证据链接缺失”这一类问题。
- 因而建议优先修复文字合并、公式反斜杠和页眉去重，再回看渲染图确认公式显示；当前图像链接本身无需重建。
