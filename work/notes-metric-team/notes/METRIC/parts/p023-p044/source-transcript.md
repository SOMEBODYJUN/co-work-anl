# 《带度量的空间》物理页 23–44 保真转写（提议稿）

> 原件：input/pdf/带度量的空间.pdf，SHA-256 e0085f736735c095d32df2337d8447905f22f9089a9d5ea6a3350e13ff15801a。黑色为原稿黑字，蓝色/紫色为原稿批注或证明，红色为原稿疑问。⟦…⟧ 表示字迹无法唯一恢复。

## p23（证据：project/pages/p0023.png；局部 p23_0.png–p23_3.png）

[黑] Thm 任意（线性）映射都可以写成如下形式（标题末疑似“分解”）。

[蓝] proof：设 V 中取正交规范基 a_1,…,a_n，W 中取 β_1,…,β_m。
\[
\alpha=(a_i)^T,\quad \beta=(\beta_i)^T,\quad \delta a=(\beta_1-\beta_m)A\beta.
\]
[蓝]
\[
(\delta a,\beta)=(A\delta)^T\beta=\delta^TA\beta,\qquad
\delta^*(\beta_1-\beta_m)=(a_1,\ldots,a_n)A^T.
\]
[蓝] 记 δ^*(β_1−β_m)=(a_1,…,a_n)A^T，r=rank(δ)。

[黑] “奇异值”：
\[
\dim V=n,\quad\dim W=m,\quad a\in V,\quad\beta\in W,\quad
\delta a=\lambda\beta,\quad\delta^*\beta=\lambda a,\quad\lambda>0.
\]
[黑] “a …奇异向量 / β …奇异向量”（原字迹疑似“右/左奇异向量”）。

[黑] Thm δ 存在奇异值分解（标题中的“任意”字样不清）。
[蓝]
\[
\delta(a_1-\cdots-a_n)=(\beta_1-\cdots-\beta_n)
\begin{pmatrix}\lambda_1&&&0\\&\ddots&&\\&&\lambda_r&\\0&&&0\end{pmatrix},\qquad r=\operatorname{rank}(\delta).
\]

## p24（证据：project/pages/p0024.png；局部 p24_0.png–p24_2.png）

[蓝] proof：
\[
V\xrightarrow{\ \delta\ }W\xrightarrow{\ \delta^*\ }V,\qquad
\delta^*\delta\in\operatorname{End}(V),\quad\delta\delta^*\in\operatorname{End}(W).
\]
\[
(\delta^*\delta a,a)\ge0,\qquad \delta a\in V.
\]
[蓝] 取正交规范基并记特征值：
\[
\delta^*\delta(a_i)=\begin{cases}\lambda_i^2a_i,&i\le r,\\0,&i>r,\end{cases}\qquad
\beta_i=\frac1{\lambda_i}\delta(a_i)\quad(1\le i\le r).
\]
[紫] “由正交可知：若不同特征值，对应特征向量正交”。
[蓝]
\[
(\delta^*\delta a,a)=(A^*Aa,a)=\delta^*(\delta a,a)\ge0,\qquad
\delta^*(a_i)=\begin{cases}\lambda_i a_i,&i\le r,\\0,&i>r.\end{cases}
\]
[蓝]
\[
(\beta_i,\beta_j)=\left(\frac{\delta a_i}{\lambda_i},\frac{\delta a_j}{\lambda_j}\right)=\frac1{\lambda_i\lambda_j}(\delta a_i,\delta a_j).
\]

## p25（证据：project/pages/p0025.png；局部 p25_0.png–p25_3.png）

[蓝] 续正交计算：
\[
(\beta_i,\beta_j)=\frac1{\lambda_i\lambda_j}(\delta a_i,\delta a_j)
=\frac1{\lambda_i\lambda_j}(a_i,\delta^*\delta a_j)=\delta_{ij}.
\]
[蓝]
\[
\delta(a_1-\cdots-a_n)=(\beta_1-\cdots-\beta_r)
\begin{pmatrix}\lambda_1&&&0\\&\ddots&&\\&&\lambda_r&\\0&&&0\end{pmatrix},\qquad
(\delta a_{r+1})^2=(a_{r+1},\delta^*\delta a_{r+1})=0.
\]
[蓝]
\[
(\delta a_i,\beta_j)=\lambda_j(a_i,\beta_j)=\lambda_j\delta_{ij},\qquad
(a_j,\delta^*\beta_i)=\lambda_i(a_j,a_i)=\lambda_i\delta_{ij}.
\]
[紫] 页下部另列“注意/另一条证明”式的 β_i−β_r 与 (a_i−a_r) 关系，公式有擦淡，见 U23-25-1。

## p26（证据：project/pages/p0026.png）

[黑] 复数的二维实矩阵表示：
\[
a+bi\longmapsto\begin{pmatrix}a&-b\\b&a\end{pmatrix},\qquad z=re^{i\theta}.
\]
\[
\begin{pmatrix}a&-b\\b&a\end{pmatrix}=
\begin{pmatrix}\sqrt{a^2+b^2}&0\\0&\sqrt{a^2+b^2}\end{pmatrix}
\begin{pmatrix}\dfrac a{\sqrt{a^2+b^2}}&-\dfrac b{\sqrt{a^2+b^2}}\\[2pt]\dfrac b{\sqrt{a^2+b^2}}&\dfrac a{\sqrt{a^2+b^2}}\end{pmatrix}.
\]
[黑] A∈M_n(C)，写“存在 P∈M_n(C)”及对角化形式。蓝笔出现
\[
A=Q\Lambda Q^{-1},\qquad A^*=Q\Lambda^*Q^{-1},\qquad A^*A=Q\Lambda^*\Lambda Q^{-1}.
\]
[蓝] “若 A 可对角化”后写 \(P^{-1}AP=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)\)，并注明“注意 AA^* 可对角化”。

## p27（证据：project/pages/p0027.png）

[蓝]
\[
P^*CP=P^{-1}CP,\qquad P^{-1}(\lambda)=\begin{pmatrix}\lambda_1&&\\&\ddots&\\&&\lambda_n\end{pmatrix}.
\]
[蓝] 对特征向量写
\[
Av=\lambda v,\qquad A^*v=\overline\lambda\,v\quad\text{（页上有橙色问号）}.
\]
[蓝] 取 u_i 的共轭/复共轭后写 \(U^{-1}BU=(\lambda_i\delta_{ij})\)，并注明“同时对角化”。
[黑] Def：G 是 V 上的（共轭）双线性型；
\[
G(a,b)\ge0\quad\text{（“正定/半正定”候选）}.
\]

## p28（证据：project/pages/p0028.png）

[黑] “复空间（复数） 1. Hermite 型”。
[黑] Def \(f:V\times V\to\mathbb C\)，满足
\[
\begin{aligned}
f(a,\lambda\beta_1+\beta_2)&=\lambda f(a,\beta_1)+f(a,\beta_2),\\
f(\lambda_1a_1+\lambda_2a_2,\beta)&=\bar\lambda_1f(a_1,\beta)+\bar\lambda_2f(a_2,\beta).
\end{aligned}
\]
若还满足 \(\overline{h(a,\beta)}=h(\beta,a)\)，称为 Hermite 型（原稿 f/h 交替，保留）。
[黑] “因而 Hermite 型可由 f(a,a) 唯一决定”。
[蓝]
\[
\begin{aligned}
f(a+\beta,a+\beta)&=f(a,a)+f(a,\beta)+f(\beta,a)+f(\beta,\beta),\\
f(a+\beta,a-\beta)&=f(a,a)-f(a,\beta)+f(\beta,a)-f(\beta,\beta).
\end{aligned}
\]
[蓝]
\[
f(a,\beta)+f(\beta,a)=f(a+\beta,a+\beta)-f(a,a)-f(\beta,\beta),
\]
并以 iβ、−iβ 得差值。页底极化式候选：
\[
f(a,\beta)=\frac14\sum_{k=0}^{3}i^k f(i^ka+\beta,i^ka+\beta).
\]

## p29（证据：project/pages/p0029.png）

[蓝]
\[
\begin{aligned}
H(a+\beta)&=H(a)+H(a,\beta)+H(\beta,a)+H(\beta),\\
H(-a+\beta)&=H(a)-H(a,\beta)-H(\beta,a)+H(\beta),\\
H(a+\beta)-H(-a+\beta)&=4\operatorname{Re}H(a,\beta).
\end{aligned}
\]
[蓝]
\[
\tfrac14H(a,\beta)-\tfrac14H(-a,\beta)=\operatorname{Re}H(a,\beta),\qquad
iH(a+\beta)-iH(-ia+\beta)=\operatorname{Im}H(a,\beta).
\]
[黑] “如用 \(H(a,\beta)=\bar a^TA\beta\)，A 为度量矩阵；从定义可知 \(A^*=A\) 为 Hermite 矩阵”。“Hermite 型 iff 任意复数域上的 Hermite 矩阵”。
[黑] Thm \(A\in M_n(\mathbb C), A=A^*\)，存在 \(P\in GL_n(\mathbb C)\)，使
\[
P^*AP=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)\quad\text{（原稿另处写 \(P^{-1}AP\)）}.
\]
[黑] Definition（正定型）列出正定性、对称/Hermite 对称、相似形式及 A 的特征值均 \(>0\)。

## p30（证据：project/pages/p0030.png；局部 p30_0.png–p30_2.png）

[黑] “欧式空间（基本知识）”（也可能是“内积空间（基本知识）”）。
[黑] \((V,\mathbb C,\langle\ ,\ \rangle)\) 为内积空间，
\[
|a|=\sqrt{\langle a,a\rangle}.
\]
[黑] 列“柯西不等式、三角不等式、勾股定理、正交向量、正交基”，并写
\[
\frac{|\langle a,\beta\rangle|}{|a|\,|\beta|}\in[0,1].
\]
[黑] “内变换，Hermite 变换”（疑似“内积变换/酉变换”）。
[黑] 定义保持范数的线性映射；Lemma：V 为 n 维复空间，若相关型满足 Hermite 对称，则矩阵为 Hermite 型。
[黑] Thm \(A^*=A\)，存在 \(P\in U_n(\mathbb C)\) 使
\[
P^{-1}AP=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)\quad\text{（原稿写法）}.
\]
[紫] “将任意复矩阵的形状写成 \(A^*A\)”；另记 \(\langle a+\tau,\beta+\tau\rangle=\langle a,\beta\rangle\)（疑）。

## p31（证据：project/pages/p0031.png）

[蓝] proof 段以伴随定义展开：
\[
 (\beta,\delta^*a)=(\delta\beta,a)\Rightarrow 0
\]
（首行量词与向量符号有疑，见 U31-1）。[黑] 记 \(\dim V=n\)，以正交规范基 \(\xi_1,\ldots,\xi_n\) 写矩阵/特征向量关系；页中出现
\[
\delta(\xi_1-\cdots-\xi_n)=(\xi_1-\cdots-\xi_n)\operatorname{diag}(\lambda_1,\ldots,\lambda_n)
\]
及 \(\delta^*(\xi_1-\cdots-\xi_n)\) 的对应列式（部分下标淡）。[黑] 有 \(\delta\delta^*=\delta^*\delta\) 的正规性条件。

[黑] Def：\(\delta^*\delta=\delta^*\delta\)（应为“正规变换/正规矩阵”，原字首项模糊）；并写“\(AA^H=A^HA\) 为正规矩阵”。[黑] Lemma：
\[
A=\begin{pmatrix}A_1&A_2\\0&A_3\end{pmatrix}\in M_n(\mathbb C),
\]
若 \(A^*A=AA^*\)，则（由块乘法及迹）\(A_2=0\)。[蓝] “做 Schur 分解”；写出 \(A^*A,AA^*\) 的块并比较 \(\operatorname{tr}(A_2^*A_2)\) 与 \(\operatorname{tr}(A_2A_2^*)\)，再由 \(\operatorname{tr}(A_2^*A_2)=0\) 得 \(A_2=0\)。[蓝] 进一步记 \(n=\operatorname{span}(\xi_1-\cdots-\xi_m)\)、\(n^\perp\)，以及 \(V=n\oplus n^\perp\)；下方写矩阵分块的伴随关系（具体下标不清）。

## p32（证据：project/pages/p0032.png）

[蓝] proof：对 \(w\in W\)、\(w'\in W'\) 写
\[
(\delta^*w,w')=(\delta^*w',w)^*\quad\text{（页上写作 }(\delta^*w)=(\delta w)^*\text{ 的等价式）}.
\]
[黑] proposition：在“面空间/内积空间”上，一定存在正交规范基。记
\[
\delta(\xi_1-\cdots-\xi_n)=(\xi_1-\cdots-\xi_n)\operatorname{diag}(\lambda_1,\ldots,\lambda_n).
\]
[蓝/紫] 取不变子空间
\[
V=V_1\oplus V_1^\perp.
\]
由 \(\delta(\xi_i)=\lambda_i\xi_i\)（\(\lambda_i\) 为特征值）及正交性，得到 \(\delta^*\) 对每个特征子空间也不变；写“特征值对应的特征空间正交，正规矩阵可酉对角化”。[蓝] 若 \(\lambda_i\ne\lambda_j\)，则
\[
(\xi_i,\xi_j)=0,\qquad \dim V_{\lambda_i}<n,
\]
并用归纳/正交补降维证明。页中紫色记 \(A=\begin{pmatrix}a&-b\\b&a\end{pmatrix}\)、\(\begin{pmatrix}a&b\\b&a\end{pmatrix}\)，指出二维实块可由旋转矩阵 \(e^{i\theta}\)（页写作 \(e^{i\theta}\)）化简。[黑] 下方定义“正交对称变换/正规变换”：在正交基下矩阵可由酉（或正交）变换化为对角形。

## p33（证据：project/pages/p0033.png）

[紫] “也有从 \(V\to V'\) 都可以嵌入（置换）”的旁注（字样略）。[黑] **Witt 消去定理/引理**（标题首字可能为 Witt）：\(V'\) 是内积空间，若 \(V\) 的内积限制与 \(V'\) 相同，则存在保持内积的线性映射/同构；“若 \(V\) 有正交基，则 …”。

[蓝] proof：取正交规范基，以 Gram 矩阵写
\[
(a_i,a_j)\;\Longrightarrow\; (\delta_{ij}),\qquad (\alpha_i,\alpha_j)\;\Longrightarrow\;(\delta_{ij}).
\]
记 \(E=\operatorname{span}(\alpha_i)\)，\(\beta=P^*AP\)（原稿写作 \(\beta=P^TAP\) 亦可能），并将
\[
(r_1- r_n)=(a_1- a_n)P
\]
作为基变换。蓝字写“把 \(V\to V'\)，正交基对应映射”；后续“满秩/延拓到 \(V'\)”（原稿符号残缺）。

[黑] Witt 相关结论/例：设 \(A=\operatorname{diag}(A_1,A_2)\)、\(B=\operatorname{diag}(B_1,B_2)\)，则在正交基下可分块处理；“若 \(V=V_1\oplus V_1^\perp\)，则 \(V' =V_1'\oplus (V_1')^\perp\)”。

## p34（证据：project/pages/p0034.png）

[蓝] “同构 A 与 \(\delta\) 的关系；同一 \((\ ,\ )\) 内积下为酉/正交同构”。[黑] Witt 延拓（续）：若 \((V,\langle\ ,\ \rangle)\) 与 \((V',\langle\ ,\ \rangle')\) 等距，取 \(w\in W^\perp\)，则存在 \(w'\in (W')^\perp\) 使相应内积保持；若 \(w\mapsto w'\) 为同构，则其逆也保持内积。

[蓝] 由分解
\[
V=W\oplus W^\perp,
\qquad V'=\delta(W)\oplus\delta(W)^\perp
\]
（页中另写 \(V'=\delta W\oplus(\delta W)^\perp\)）证明延拓；并记 \(\dim W^\perp=\dim V-\dim W\)。[紫] 旁注“当 \(w\) 直时，将 \(w\) 投影到某个 \(\hat w\)，再作正交补”；红色问号标记“是否任何向量均可如此延拓”。

[黑] Lemma：若 \(V\) 有正交规范基，且 \(V\) 由 \(k=\dim V\) 个向量生成，则 \(V=\operatorname{Rad}f\oplus V_1\)（页上写“\(V\) 是 Rad f 的正交补/非退化部分”）；\(V\) 不是 Rad 的情形记为 \(V=\operatorname{Rad}f\oplus V_1\)。[蓝] proof：对 \(a\in V\)、\(\beta\in V\) 取 \(f(a,\beta)=0\)，故 \(a\perp\operatorname{Rad}f\)；并写 \(\operatorname{Rad}f^\perp\) 的限制。

## p35（证据：project/pages/p0035.png）

[黑] Lemma：若 \(V\) 是内积空间，\(a\in V\) 且 \(a\perp V\)，则 \(a=0\)。[黑] “\(\operatorname{Rad}f\) 中 \(a\) 满足 \((a,\beta)=0\;(\forall\beta\in V)\)；若 \(a\in\operatorname{Rad}f\cap V\)，则 \((a,\beta)=0\)”。[紫] 注：对非退化内积 \(|a|=\sqrt{(a,a)}\)；若 \(\beta\in V\) 且 \((a,\beta)=1\)，取 \(\beta-(\beta,a)a\) 作正交化。

[蓝] proof：伴随满足 \((w')^*=w\)（页上解释“\(w\) 为正交规范/内积共轭”）；\(\dim V-\dim V'=\dim V^\perp\)。若 \(a\in W\)、\(\eta\in W^\perp\)，则
\[
(a,\eta)=0.
\]
由此取 \(\beta\in W^\perp\) 使 \((a,\beta)=1\)，并令 \(\beta' = \beta-(\beta,a)a\)，得到 \(\beta'\perp a\)。[蓝] 写出 \(a\notin W\)、\((a,\beta)=0\Rightarrow a\perp\beta\) 的两个对称情形。

[黑] Thm：\(V\) 有正交规范基，且 \(W=\operatorname{Rad}f\)，则 \(W^\perp\) 为非退化子空间；若 \(W\) 非退化，存在正交分解 \(V=W\oplus W^\perp\)。列出证明步骤：1) \(\beta\in W^\perp\)；2) \(w\in W^\perp\Rightarrow \hat w\)；3) 定义正交投影后得到 \(W'\)。

## p36（证据：project/pages/p0036.png）

[蓝] proof 续：先取 \(d=1\)，则存在 \(\beta\perp W\)。记
\[
W=\langle a_1\rangle^\perp\oplus\langle a_2,\ldots,a_n\rangle^\perp,
\qquad W_2=\langle a_1\rangle^\perp\oplus W_1.
\]
以 \(\operatorname{Rad}W_2\) 表示相对于内积的根空间，并写
\[
\operatorname{Rad}W_2=\{a\in W_2:(a,\beta)=0,\ \forall\beta\in W_2\}.
\]
[蓝] 逐步取 \(a_2,\ldots,a_n\)，得到 \(W\subset\langle a_1\rangle^\perp\oplus H_1\)，再证 \(\operatorname{Rad}H_2=H_1\)。[蓝] 关键正交计算：若 \(a\in W\)，\(\beta\in W^\perp\)，则 \((a,\beta)=0\)；于是 \(\operatorname{Rad}W_2=\operatorname{Rad}W_1\)。[蓝] 归纳构造
\[
W=\operatorname{Rad}W\oplus W_1,
\qquad W'=\operatorname{Rad}W'\oplus W_1'.
\]
[蓝] 将 \(w,w'\) 分解为正交部分，记 \(\widehat{W}\) 与 \(\widehat{W'}\)，并写
\[
\langle a_1-\cdots-a_r,\beta_1-\cdots-\beta_r\rangle,
\quad
\langle a_1-\cdots-a_r,\beta_1'-\cdots-\beta_r'\rangle.
\]

## p37（证据：project/pages/p0037.png）

[蓝] 归纳证明的结尾：“由此归纳，\(\widehat W\) 可与 \(\widehat{W'}\) 对应”。[黑] **极大正交组/正交基**：1) \(V\) 是正交空间，\(V\) 的正交部分为正交规范；2) 若 \(W\perp W'\)，则 \(V=W\oplus W'\)。[黑] 例：\((\xi_1,\ldots,\xi_n)\) 的标准正交变换/矩阵，页上画出带 \(\pm1\)、\(\alpha\) 的块矩阵。

[紫] 矩阵变换示意
\[
\begin{pmatrix}p&\cdots& p\\ \cdots&1&\cdots\\ q&\cdots&-1\end{pmatrix},
\qquad
\begin{pmatrix}p&\cdots\\ \cdots&0&\cdots\\ q&\cdots\end{pmatrix},
\]
并写 \((\xi_i+\xi_{n+1},\xi_i-\xi_{n+1})=0\)、\((\xi_i+\xi_{n+1},\xi_i-\xi_{n+1})=2\)（第二式原稿可能为范数平方）。

[黑] “对角化”：\(\{\xi_1,\ldots,\xi_n\}\) 下矩阵为对角形；正交规范化后得到 \(\operatorname{diag}(\pm1)\)。[黑] \(G\)-型定义：\((a\alpha,\beta)=(a,\alpha\beta)\)（首项符号疑），并写“\((a,\beta)=(\alpha,\beta)\) 为内积/配对”。

## p38（证据：project/pages/p0038.png）

[黑] **幺正变换**（标题也可能为“酉变换”）。Def：\(\lVert v\rVert\)（或 \(|v|\)）为长度；变换保持长度与内积。Thm：在标准正交基下矩阵
\[
\begin{pmatrix}0&I_m\\-I_m&0\end{pmatrix}
\]
为幺正/正交变换；另列 \(\begin{pmatrix}0&I_m\\ I_m&0\end{pmatrix}\) 的对称情形。

[黑] Thm：若 \(W\subset V\)，则
\[
\dim W+\dim W^\perp=\dim V,
\qquad
\dim W^\perp=\dim V-\dim W.
\]
[黑] Definition：\(w\subset W^\perp\) 的正交补；若 \(w=w^\perp\) 则为自正交/全等向量（原稿词义不清）。[紫] 注：“同构对应下内积保持，\(w\) 非退化”。[黑] Lemma：\(W^\perp\) 是子空间，且
\[
W\cap W^\perp=\{0\},\qquad W^{\perp\perp}=W
\]
（后者在有限维情形）。

## p39（证据：project/pages/p0039.png）

[蓝] 若 \((\xi_i,\xi_j)=0\)（\(i\ne j\)），令
\[
W_i=\langle\xi_1,\ldots,\xi_{i-1},\xi_{i+1},\ldots,\xi_m\rangle\subset W,
\]
则 \(\dim W_i=\dim W-1\)；\(\dim W_i^\perp=\dim W^\perp+1\)。[蓝] 由 \((\xi_i,\xi_i)=1\)，存在 \(\beta\in W_i^\perp\) 使 \((\beta,\xi_i)=1\)，且 \(W_i^\perp\) 中满足 \((a,\xi_i)=0\) 的向量构成 \(W^\perp\)。[蓝] 记
\[
\dim W_i^\perp=\dim W+1,\qquad \xi_i\notin W_i^\perp\;(\text{若不然矛盾}).
\]

[黑] “正交投影”：对 \((a,\beta)=(a,\beta)\) 且 \(A=A^*\)，由 \(A^TA=I\)（或 \(A^*A=I\)）保持内积。proof 写 \((Aa,A\beta)=(a,A^*A\beta)=(a,\beta)\)。[蓝] \(A^TA=I\Rightarrow \det A=\pm1\)；\(A\in O(n)\) 时 \(\det A=\pm1\)。

[黑] 定义平移
\[
\tau_\eta(a)=a+\eta,qquad \eta\in\mathbb R^n,
\]
并列性质
\[
\tau_0=\mathrm{id},\qquad \tau_{\eta_1}\tau_{\eta_2}=\tau_{\eta_1+\eta_2},\qquad \tau_\eta^{-1}=\tau_{-\eta}.
\]

## p40（证据：project/pages/p0040.png）

[黑] 平移的第4条：\(\tau_{c,\eta}=\tau_{c\eta}\)（原稿左侧下标/上标有疑）。Lemma：设 \(V\) 为内积空间。

1. 若 \(u,u'\in V\)，则存在等距变换 \(\tau\) 使 \(\tau(u)=u'\)。
2. 令 \(\mu=\langle u,v\rangle\)、\(\mu'=\langle u',v'\rangle\)。若
\[
(u,v)=(u',v')=1,
\]
则存在 \(\tau\) 使 \(\tau(u)=u'\)、\(\tau(v)=v'\)。
3. 若 \(\mu=\langle u,v\rangle\)、\(\mu'=\langle u',v'\rangle\)，且
\[
(u,v)=1=(u',v'),
\]
则存在 \(\tau\) 使 \(\tau(u)=u'\)、\(\tau(v)=v'\)。

[蓝] proof 1：取
\[
\eta=\frac{1}{(u,u')}\tau_\eta,
\]
令 \(\eta=u'-u\)，则 \((u,u')=0\) 的情形先取与 \(u,u') 正交的向量，再令 \(v=u+w\)。由 \((u,w)=0\)、\((u',w')=0\) 和 \(\dim V\) 归纳，得到保持内积的 \(\tau\)。[蓝] proof 2：设 \(c=1/(u,u')\)，若 \((u,w)=0\)，则 \((u',w')=0\)；取 \(w'=w+\eta\) 使 \((u',w')=(u,w)\)。[蓝] proof 3：若 \(u=w+w'\) 且 \((u,w)=0=(u',w')\)，则 \(\tau(u)=u'\)。

[蓝] 结尾写 \(\langle u,v\rangle\xrightarrow{\tau}\langle u',v'\rangle\)，以及“由 \(n=2\) 归纳”；下端为正交补/反射的补充证明（符号 \(\tau^{-1}(u)=u\)）。

## p41（证据：project/pages/p0041.png）

[蓝] 续证：若 \(\tau(u)=u'\)、\(\tau(v)=v'\)，记 \(\mu=\langle u,v\rangle\)、\(\mu'=\langle u',v'\rangle\)，则存在 \(\tau\) 保持配对。由 \(\tau^{-1}\) 同样保持内积，得 \(\tau^{-1}(u')=u\)、\(\tau^{-1}(v')=v\)。[黑] Lemma：若 \(V\) 是有限维内积空间，且 \(\sigma\) 是 \(V\) 上等距变换，则 \(\sigma\) 可延拓到整个空间；在 \(W\subset V\) 上给定等距 \(\sigma:W\to W'\)，可延拓到 \(V\to V\)。

[蓝] proof：取 \(W\) 的正交基 \((a_1-\cdots-a_r)\)，令 \(\sigma(a_i)=a_i'\)，并将 \(W^\perp\) 中基映到 \((W')^\perp\) 中基。若 \(n=\dim W\)，则 \(\langle W,W\rangle\) 与 \(\langle W',W'\rangle\) 相同；由 p40 的引理逐层延拓。结尾写“候选 \(\sigma\) 的定义在 \(W^\perp\) 上任意，只要保持内积”。

## p42（证据：project/pages/p0042.png）

[蓝] **Householder/正交反射的构造**：记 \(V=H\oplus H^\perp\)，取 \(\eta\in H^\perp\)，定义平移/反射 \(\tau_\eta\)，使
\[
\tau_\eta(a)=a\quad(a\in H),
\qquad
\tau_\eta(\eta)=-\eta.
\]
[蓝] 若 \(\tau_i-1\) 为可逆算子，令
\[
\tau_i^{-1}\eta=\eta',\qquad \tau_i(a)=a\ (a\in H),
\]
并把 \(\eta\) 分解为 \(\eta=\sum_i x_i\xi_i+\sum_j y_j\xi_j'\)。[蓝] 记 \(\phi=\tau_i^{-1}b=\tau_i'-\cdots-\tau_s\)，其中 \(\tau_i\) 为逐步反射，\(\phi=\tau_i^{-1}b\) 与 \(\sigma=\tau_i^{-1}\tau_r\)（下标有疑）用于消去坐标。

[蓝] 取 \(V\) 的正交基 \(\xi_1,\ldots,\xi_m\)，构造
\[
\tau_i(\xi_i)=\xi_i+a_i\Big(\sum_jx_j\xi_j+\sum_jy_j\xi_j'\Big).
\]
矩阵写成
\[
A=I_m+B,
\qquad
B=\begin{pmatrix}x_1\\ \vdots\\ x_m\end{pmatrix}
\begin{pmatrix}y_1&-y_1&\cdots&y_m&-y_m\end{pmatrix},
\]
并记
\[
\det A=\det(I+B)=1
\]
（原稿底部“\(\det(I+\rho^i)=1\)”疑似同式）。

## p43（证据：project/pages/p0043.png）

[黑] “特征多项式的特征值/根”：
\[
\chi_B(\lambda)=\lambda^n\chi_B(\lambda^{-1})
\]
（原稿写作 \(\chi_B(\lambda)=\lambda^n\chi_B(\lambda^{-1})\)；可能应带 \((-1)^n\) 因子）。[紫] 注：“正交矩阵的特征值模为 1”。[蓝] proof：设 \(AJA=J\)（或 \(A^TJA=J\)），且 \(\det A=\det J=1\)。令
\[
\chi(\lambda)=\det(\lambda I-A),
\qquad A=J(AJ)^{-1}J
\]
（等式局部字迹不清），则
\[
\chi(\lambda)=\det(\lambda I-A)
=\det(\lambda A^{-1}-I)\det A
=\lambda^n\det(\lambda^{-1}I-A)
\]
并得到倒数根关系。

[黑] Thm：若 \(\lambda\) 是正交变换的特征值，则 \(|\lambda|=1\)。[蓝] proof 1：若 \(\delta a=\lambda a\)、\(\delta\beta=\mu\beta\)，则
\[
(a,\beta)=\lambda\mu(a,\beta)
\]
（复内积应为 \(\lambda\bar\mu\)；原稿写法保留），若 \(\lambda\mu\ne1\)，则 \((a,\beta)=0\)。proof 2：取 \(a\perp\beta\)，由 \(\delta\) 保持内积得 \(\lambda^2(a,\beta)=(a,\beta)\)，故不同特征值的特征向量正交。

## p44（证据：project/pages/p0044.png）

[黑] 空白页，无可读数学内容；保留页序与空白来源记录。
