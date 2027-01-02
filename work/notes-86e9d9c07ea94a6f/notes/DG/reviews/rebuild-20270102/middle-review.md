# DG 物理页 23–44 独立复核

复核对象为正式稿 'co-work-anl-notes/output/DG/source-transcript.md'、'co-work-anl-notes/output/DG/study-notes.md'，以及分段稿 'co-work-anl-notes/work/notes-86e9d9c07ea94a6f/notes/DG/parts/p023-p044/'。只读对照了页图 project/pages/p0023.png–p0045.png 和必要的 regions/crops，没有改动正式稿。

## 总体结果

- 页序完整。正式稿和 study 稿均连续列出物理页 23–44，未见整页缺失或 23–44 内的重复页标题。
- 左右栏标题顺序基本保持，未发现整页左右栏互换。
- 22→23 接缝语义连续。第 22 页的 n_u=-c r_u,n_v=-c r_v 继续到第 23 页球面/平面证明，但第 23 页证明中的系数误抄会使接缝后的推导失效。
- 44→45 接缝语义连续。第 44 页以测地极坐标结束，第 45 页进入高斯曲率几何意义和测地平行坐标，没有明显漏段。
- 正式 source/study 在本范围各有 7 个图片引用，全部能解析到文件。分段 source 的 7 个图片引用、分段 study 的 8 个图片引用也全部存在。分段 study 中的目录锚点不计作图片引用。

## 严重

### 1. 第 23 页 II=cI 证明的两个关键系数和外积对象误抄

- 文件和行号
  - co-work-anl-notes/output/DG/source-transcript.md:1610,1612
  - co-work-anl-notes/output/DG/study-notes.md:1615,1617
  - 分段 source 同样出现在 co-work-anl-notes/work/notes-86e9d9c07ea94a6f/notes/DG/parts/p023-p044/source-transcript.md:69,71
- 正式稿写成了
  dr·(n_u du+n_v dv+c r_u du+r_v dv)
  和
  dn·((n_u+c r_u)du+(n_v+r_v)dv)。
  页图应读为第一行含 c r_v dv，第二行的分组应为
  dr·((n_u+c r_u)du+(n_v+c r_v)dv)。
- 分段 study 已在 work/.../study-notes.md:52-56 明确指出两处漏写 c 以及 dn 应改为 dr，但该订正没有进入正式 study。请把这条订正带入两份正式稿，否则后面推出 a=b=0 的球面证明不成立。

## 高

### 2. 第 24 页把法向导数系数误等同于 II^{-1}

- output/DG/source-transcript.md:1667
- output/DG/study-notes.md:1672
- 现文为 D^gamma_beta=-b^gamma_beta=II^{-1}。一般应只写 D^gamma_beta=-b^gamma_beta，或按度量矩阵明确写出 D=-G^{-1}B。平面上 B=0,D=0，末尾的 II^{-1} 不能作为一般恒等式。分段 study 的反例订正在 work/.../study-notes.md:196。

### 3. 第 25 页 Rayleigh 商分子留下自由指标 j

- output/DG/source-transcript.md:1805
- output/DG/study-notes.md:1810
- 页图是双重求和，或随后化为 sum_i lambda_i x_i^2。当前 sum lambda_i x_i x_j f(v_i,v_j) 的 j 没有求和号，公式不闭合。建议写成 sum_{i,j} 或直接写 sum_i lambda_i x_i^2。

### 4. 第 27 页第二基本形式交叉项把横线抄成减号

- output/DG/source-transcript.md:1923
- output/DG/study-notes.md:1928
- 现文为 M=b_21-b_12。由 r_12=r_21 应为 M=b_21=b_12。保留减号会推出 M=0，和同页的 II 及一般曲面矛盾。分段 study 在 work/.../study-notes.md:208,211 已给出订正和反例。

### 5. 第 28 页降指标求和下标重复

- output/DG/source-transcript.md:2033
- output/DG/study-notes.md:2038
- 现文 w_i=sum_{i=1}^2 g_ij v^j 同时把 i 当自由指标和求和指标。应为 w_i=sum_{j=1}^2 g_ij v^j。分段 study 订正在 work/.../study-notes.md:100,107。

### 6. 第 29 页测地线判别句缺少“平行”

- output/DG/source-transcript.md:2075-2077
- output/DG/study-notes.md:2080-2082
- 当前断为“主法向量与法向量处处 / 或是直线”。页图语义是“主法向量与曲面法向量处处平行，或是直线（n=±beta）”。建议补回“平行”，并把两种情形的逻辑关系写清。

### 7. 第 30 页法向导数分量的固定指标被错换

- output/DG/source-transcript.md:2173,2177,2184
- output/DG/study-notes.md:2178,2182,2189
- 页图的一般式应为 (n_beta·r_1,n_beta·r_2)^T=I(D^1_beta,D^2_beta)^T=-(b_beta1,b_beta2)^T。正式稿首式写成 n_1r_1,n_2r_2，系数列写成 D^1_1,D^2_1，下一式又写成 D^1_1,D^1_2，均与页图不符。指标式的 D·r_gamma·r_xi 也有多余点号，应写成 D^gamma_beta(r_gamma·r_xi)。分段 study 在 work/.../study-notes.md:254 已逐项指出。
- 同页 source-transcript.md:2163、study-notes.md:2168 的 S=R^2/0 建议改为 R^2 minus {0}，否则穿孔平面的例子不明确。

### 8. 第 32 页欧拉–拉格朗日推导有三处会改变公式含义的抄写错误

- output/DG/source-transcript.md:2300,2317,2320
- output/DG/study-notes.md:2301,2318,2321
- 端点条件写成 y(x_1)=y_2(x_2)=0，页图应为 y(x_1)=y(x_2)=0。
- 分部积分后写成 d(partial L/partial y)/dx，应为 d(partial L/partial y')/dx。
- “不妨取 eta=...”把测试函数直接取成 Euler 算子，既未保证端点为零，也不是变分法的合法一般论证。应保留任意允许扰动并用基本引理，或采用分段 study 的局部同号测试函数证明。分段 study 已在 work/.../study-notes.md:588,608,611-616 订正。

### 9. 第 33 页变分族遗漏 t，并有一个 V/b 误符号

- output/DG/source-transcript.md:2380,2430
- output/DG/study-notes.md:2381,2431
- 页图为 u^alpha(s,t)=u^alpha(s)+t V^alpha(s)，正式稿漏掉 t。
- sum_eta V_{alpha eta} g^{eta1}=b_alpha^1 中左侧的 V_{alpha eta} 应与上下文一致改为 b_{alpha eta}。

### 10. 第 35 页牛顿项抄成 d(x^2)/dt^2，study 版 Maxwell 公式还发生反斜杠断行

- 牛顿项
  - output/DG/source-transcript.md:2515
  - output/DG/study-notes.md:2516
  - 页图和下文 mx'' 应为 F=m d^2x/dt^2，当前 m dx^2/dt^2 会被读成 x^2 的二阶时间导数。分段 study 在 work/.../study-notes.md:784,789-790 已明确订正。
- study 版反斜杠断行
  - output/DG/study-notes.md:2545,2550,2555,2560
  - 文件字节内容实际是换行后 abla，渲染后缺少 n\\abla 的 n。应恢复为 n\\abla·E、n\\abla×B、n\\abla·B、n\\abla×E。source 版和分段稿对应位置没有这个断行问题。
- 第三条 Maxwell 式页图停在 n\\abla·B。若按教学稿补全，应在 study 中明确标注原稿停笔并写 =0。分段 study 在 work/.../study-notes.md:829-837 已处理，正式 study 仍只有未完成式。

### 11. 第 36 页曲率矩阵偏导中的 Gamma 被误读为 F

- output/DG/source-transcript.md:2651,2659
- output/DG/study-notes.md:2656,2664
- 页图矩阵上下文全是 Christoffel 符号，偏导项应为 partial Gamma^1_{1 beta}/partial u^gamma 和 partial Gamma^1_{2 gamma}/partial u^beta，正式稿却写成 F^1_{1 beta}、F^1_{2 gamma}。分段 study 在 work/.../study-notes.md:1134 也确认 F 形笔画对应 Gamma。

### 12. 第 37 页把 Gamma !=0 与外力作双向等价，物理含义过强

- output/DG/source-transcript.md:2697-2705
- output/DG/study-notes.md:2697-2705
- 正式稿保留了“Gamma !=0 iff 是外力”和“该力与 m 无关”的直述。Christoffel 符号依赖坐标，非零本身不能等价于真实外力。建议按分段 study 的澄清改成“等效惯性项/坐标加速度的比喻”，并说明平面极坐标中 Gamma !=0 仍可无外力。分段 study 在 work/.../study-notes.md:878,893 已给出辨析。

### 13. 第 43 页第二条展开的混合项上标写错

- output/DG/source-transcript.md:3132
- output/DG/study-notes.md:3135
- 页图及一般式要求第二行混合项为 2 Gamma^2_{12}(u^1)'(u^2)'，正式稿写成 2 Gamma^1_{12}。分段 study 在 work/.../study-notes.md:1371-1375 已给出订正。

## 中

### 14. 第 39 页 Darboux/Frenet 型矩阵的挠率下标仍不确定

- output/DG/source-transcript.md:2869,2872
- output/DG/study-notes.md:2872,2875
- 正式稿写 tau_0,tau_n，并承认原字形像 0,n。页图和同页文字使用 tau_g 的可能性较高，但当前图不足以把两个字形都强改。建议定点确认 crop，或保留“不确定”标记，避免把 tau_0 当成已核定记号。

### 15. 第 41 页 Gamma^2_{11} 计算少写了被求和的 Christoffel 分量

- output/DG/source-transcript.md:3001-3002
- output/DG/study-notes.md:3004-3005
- 页图应为 Gamma^2_{11}=sum_eta g^{2 eta} Gamma_{eta11}=g^{22} Gamma_{211}=c^{-2}(-v)=-v/c^2。现文把 g^{2 eta} 直接等同于数值 c^{-2}(-v)。分段 study 在 work/.../study-notes.md:1435-1436 已明确补足。

## 建议复核顺序

1. 先修第 23 页证明和第 30 页法向导数矩阵，这两处会直接破坏后续论证。
2. 再修第 32–37 页的变分、牛顿/Maxwell、曲率矩阵和物理解释。
3. 最后统一第 28、29、33、39、41、43 页的下标与符号，并复跑 Markdown 数学渲染，重点检查 output/DG/study-notes.md:2545-2560 的反斜杠断行。
