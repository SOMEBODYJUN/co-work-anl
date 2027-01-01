# DG-A 物理页 8–14 source map

原始页图均来自 `input/pdf/微分几何.pdf`。本 continuation 目录下 `whole/` 为 300 dpi 页图，`hires/` 为 600 dpi 页图，`crops/` 为四分区复核图。区域编号按 `q1=左上、q2=右上、q3=左下、q4=右下`。

| 物理页 | 主要区域 | 原图证据 | 转写内容 |
|---|---|---|---|
| 7（边界） | whole | `whole/p-07.png` | 前页参数化/微分过渡，作为上下文边界 |
| 8 | q1 | `crops/p08-q1.png` | 曲面论、参数化、曲纹坐标、正则性 |
| 8 | q2 | `crops/p08-q2.png` | 参数变换、定向、圆周流形图 |
| 8 | q3–q4 | `crops/p08-q3.png`, `p08-q4.png` | 微分定义、切向量、参数面 `dr_q`、`T_pS` |
| 9 | q1 | `crops/p09-q1.png` | 内蕴/外在曲线、`dr`、对偶基与 `du,dv` |
| 9 | q2 | `crops/p09-q2.png` | 换参链式法则、`dφ(∂_{\bar v})` |
| 9 | q3 | `crops/p09-q3.png` | `r_{\bar u},r_{\bar v}`、叉积雅可比；保留黑字重复笔误 |
| 9 | q4 | `crops/p09-q4.png` | `df_p`、抛物面临界点例 |
| 10 | q1 | `crops/p10-q1.png` | 导数/微分、坐标微分、`J(f)=df` |
| 10 | q2 | `crops/p10-q2.png` | 临界点例、对偶坐标补充 |
| 10 | q3 | `crops/p10-q3.png` | 参数法/隐式法切平面 |
| 10 | q4 | `crops/p10-q4.png` | 球面两张立体投影及重叠换参 |
| 11 | q1 | `hires/p11-top-left.png`, `crops/p11-q1.png` | `d\tilde y` 坐标行、内蕴切空间定义 |
| 11 | q2 | `crops/p11-q2.png` | 正则参数变换、`D\tilde r=DrDφ` |
| 11 | q3 | `crops/p11-q3.png` | Monge 形式、反函数定理条件 |
| 11 | q4 | `crops/p11-q4.png` | `|r_u×r_v|²=EG−F²` 与原图缺范数行 |
| 12 | q1 | `hires/p-12.png`, `crops/p12-q1.png` | `g_{αβ}` 光滑性、方向量、二次微分式、疑难短注 |
| 12 | q2 | `crops/p12-q2.png` | 正定度量、`du,dv` 对偶疑问、矩阵换参原式 |
| 12 | q3 | `crops/p12-q3.png` | 第一基本形式、`E,F,G`、长度/正交 |
| 12 | q4 | `crops/p12-q4.png` | `S_1,g_1` 与 `S_2,g_2` 交换图、两步说明 |
| 13 | q1 | `hires/p-13.png`, `crops/p13-q1.png` | 曲线长度、面积积分、面积换元 |
| 13 | q2 | `crops/p13-q2.png` | 度量矩阵、`J^*I_2` 与面积行列式 |
| 13 | q3 | `crops/p13-q3.png` | 等距/保角/等长、橡胶面内蕴几何 |
| 13 | q4 | `crops/p13-q4.png` | 圆柱/圆锥例，消交叉项展开，平面极坐标例 |
| 14 | q1 | `hires/p-14.png`, `crops/p14-q1.png` | 保角定义、等温坐标标题、蓝笔 `W` 草算疑字 |
| 14 | q2 | `crops/p14-q2.png` | Mercator 投影剖面法、平面反演度量 |
| 14 | q3 | `crops/p14-q3.png` | 参数变换下拉回度量、`\sqrt{\det\tilde G}` |
| 14 | q4 | `crops/p14-q4.png` | 面积投影保角行、旋转面、球面度量、跨页 proof |
| 15（边界） | whole | `whole/p-15.png` | p14 末尾 `proof:` 的续页边界，未纳入转写 |

## 原图与转写的关键定位

- p9-q3 的黑色 `r_{\bar v}` 两项均写 `r_v`，而同一行红色矩阵显示正确的第一项应为 `r_u`。
- p11-q1 的首行系数确实是问号，不能从数学常识反补。
- p11-q4 的最后一行把叉积向量写成标量平方根，复习稿单独订正。
- p13-q4 可见完整展开和 `φ'(u)=u`，因此这里比旧提议稿增加了交叉项系数。
- p14-q3/q4 的保角面积草算只按原板书保留，二维面积缩放的数学解释放在 study-notes。
