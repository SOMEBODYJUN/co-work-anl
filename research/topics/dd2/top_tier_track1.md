# DD1 与自由权重的比较

<a id="track-1-1"></a>
## 1.1 普通近端法的强正则支

**结论。** 对原关系的全部近端对作全局认证，且零输入驻定、近端映射处处非空、目标为完整零集时，DD1 的整个
\[
0<L=\ell/\lambda<\tfrac12,\qquad 0\le \sigma<\frac{1-L}{L^2}
\]
都满足 Alcantara 命题 3.4(b) 的前件。标量权重已经足够。此处比较同一迭代的局部线性收敛条件，不主张原命题给出 DD1 的最优因子。下文将[现行稿](../../../发表成果整理/DD/sections/dd1.tex)中有关自由权重的注写成显式公式，并检查等号边界。

### 原命题与对象对应

[Alcantara, arXiv:2611.20523v2](https://arxiv.org/pdf/2611.20523v2)，定义 2.1(ii)、式 (6)、定义 3.3、命题 3.4(b) 与式 (10)–(11)（第 5、6、8–11 页）。将原文的前向算子改记为 \(\mathcal A\)，松弛参数改记为 \(\alpha_k\)，以区别于 DD 的 \(F,\lambda\)。原命题要求对所有 \((x,q)\in\operatorname{gph}\mathcal A\) 和所有 \(w\in\operatorname{zer}\mathcal A\ne\varnothing\) 有
\[
\langle q,x-w\rangle\ge
\langle x-w,U(x-w)\rangle+\langle q,Vq\rangle ,
\quad U\succeq-\varepsilon I,\quad V\succeq\eta I,
\quad \varepsilon\ge0,\quad\eta>0,
\]
其中 \(U,V\) 为有界自伴算子。固定 \(z^\star\in\operatorname{zer}\mathcal A\)。在同一球 \(B_R(z^\star)\) 上，\(\mathcal A\) 要处处非空，\(G=(\mathcal A^{-1}-I)^{-1}\) 要满足
\(d(y,\operatorname{zer}G)\le\widehat\chi\,d(0,G(y))\)，其中 \(\widehat\chi>0\)。令 \(q^k\in\mathcal A(x^k)\)，\(x^{k+1}=x^k-\alpha_k q^k\)，并要求
\[
\beta_k\ge\eta,\quad \langle q^k,Vq^k\rangle\ge\beta_k\|q^k\|^2,\quad
0<\alpha_k\le 2\beta_k,\quad
\Delta_k=\alpha_k[2\beta_k-\alpha_k-2\varepsilon(\widehat\chi+|1-\alpha_k|)^2]\ge\kappa>0.
\]
定义 2.1(ii) 允许只对部分零点比较，命题 3.4 的陈述明确取全部零点。

在实 Hilbert 空间 \(H\) 上取 \(M=I\)，\(\lambda,\ell>0\)，\(F:H\rightrightarrows H\)，非空闭集 \(S=\operatorname{zer}F\)。令
\[
J_\lambda=(I+\lambda F)^{-1},\qquad
\mathcal A=I-J_\lambda,\qquad \alpha_k=1 .
\]
于是 \(q\in\mathcal A(x)\iff q\in\lambda F(x-q)\)，故 \(G=\lambda F\)，\(\operatorname{zer}\mathcal A=\operatorname{zer}G=S\)。取 \(y=x-q\) 正好是普通近端步。假设每个 \(x\in H\) 都有 \(J_\lambda(x)\ne\varnothing\)，每条 \(y\in J_\lambda(x)\) 都满足
\[
d(y,S)\le\ell r_F(y),\quad r_F(y)=\inf_{u\in F(y)}\|u\|,\qquad
\begin{cases}
\exists p\in P_S(x),\ \langle x-y,y-p\rangle\ge-\sigma t^2,& t=d(x,S)>0,\\
y=x,&t=0 .
\end{cases}
\]
第一支由 [DD1 的有符号下界](dd1_recovery.md#dd1-assumption-source) 及 \([-\Phi(t)]_+\le\sigma t^2\) 得到。第二支可由 \(\Phi(0)\ge0\) 保证，单凭正尺度的上确界推不出[零输入驻定](dd1_recovery.md#dd1-zero-obstruction)。

任取 \(u\in F(y)\)，用 \(x=y+\lambda u\) 即知 \(y\in J_\lambda(x)\)。故在每个非空纤维处
\[
d(y,S)\le\ell r_F(y)=L\,d(0,G(y)).
\]
空纤维的真残差为 \(+\infty\)。这给出任意球上的 \(\widehat\chi=L\)，无须假设选中的 \(q=x-y\) 是最短向量。处处非空的 \(J_\lambda\) 同时保证 \(\mathcal A\) 在该球非空。

### 显式权重

令 \(B=(1+\sqrt{1+4\sigma})/2\)。在 \(t>0\) 时，令 \(s=\|q\|\)，由同一近端对的最近输入锚得
\[
s^2-\sigma t^2\le\langle q,x-p\rangle\le st .
\]
解二次不等式得 \(s\le Bt\)，零输入由驻定也满足此式。令 \(D_*=1-L^2B^2\)。因 \(B\ge1\)，且 \(B(B-1)=\sigma\)，本支内
\[
\sigma<(1-L)/L^2\iff B<1/L\iff D_*>0 .
\]
对全部 \((L,\sigma)\) 取同一公式
\[
\boxed{\quad U=-\frac{B(B+1)}{D_*}I=-\varepsilon I,\qquad
 V=\frac{1+L^2B}{D_*}I=\gamma I .\quad}
\]
于是 \(\varepsilon=\gamma B^2+B\)。任意 \(w\in S\) 均满足 \(\|q\|\le B\|x-w\|\)，从而
\[
\langle q,x-w\rangle
\ge -B\|x-w\|^2
\ge \gamma\|q\|^2-\varepsilon\|x-w\|^2 .
\]
这个估计把逐边存在的最近锚转换为全部零点上的不等式。取 \(\beta_k=\eta=\gamma>1\)，包括 \(q^k=0\) 的情形，则 \(1\le 2\beta_k\)，且
\[
\Delta_k=2\gamma-1-2\varepsilon L^2
=2\gamma D_*-1-2L^2B=1 .
\]
故可取 \(\kappa=1\)。\(\sigma=0\) 时 \(D_*=1-L^2>0\) 也无例外。命题 3.4(b) 由此保证在每个 \(z^\star\in S\) 附近，所有选择的距离以统一因子严格收缩，步长按几何级数衰减，迭代强收敛到 \(S\) 中的一点。固定余量不表示收缩因子在参数逼近边界时仍一致远离 \(1\)，因为权重依赖于 \(D_*\)。

### 严格边界

等号 \(\sigma=(1-L)/L^2\) 时，\(B=1/L>2\)。此时没有涵盖全类的自由权重保证。以下从 \(s=Bt\)、\(d(y,S)=Ls=t\) 两个取等条件直接构造一条分支。在 \(\mathbb R^2\) 取
\[
S=\mathbb R_+e_1,\quad
b=(\sqrt{(B-1)^2-1},1),\quad c=-b/(B-1),\qquad
\operatorname{gph}J=\operatorname{gph}P_S\ \cup\ \{(\xi c,\xi b):\xi>0\}.
\]
定义 \(F=(J^{-1}-I)/\lambda\)，则 \(J_\lambda=J\) 处处非空，\(\operatorname{zer}F=S\)，在 \(S\) 上驻定。投影分支取锚 \(p=y\)，输出真残差及锚积都为零。新增分支 \(x=\xi c,\ y=\xi b\) 的最近输入锚为 \(0\)，且
\[
\|c\|=1,\quad q=x-y=Bx,\quad t=d(y,S)=\xi,\quad
\langle q,y\rangle=-B(B-1)\xi^2 .
\]
由于 \(y\notin S\)，它仅有上述一个原像，故 \(G(y)=\{q\}\)。这给出精确比值 \(d(y,S)/d(0,G(y))=1/B=L\)，在原点的每个球上均迫使 \(\widehat\chi\ge L\)。

若命题 3.4(b) 能在原点附近涵盖全部选择，则可从任意小的 \(x^0=\xi c\) 选取上述 \(q^0=Bx^0\)。即使允许一般算子权重，取 \(w=0\) 仍有
\[
B\|x^0\|^2\ge -\varepsilon\|x^0\|^2+\beta_0 B^2\|x^0\|^2 .
\]
所以 \(\varepsilon\ge\beta_0 B^2-B\)，单位松弛给出
\[
\Delta_0\le 2\beta_0-1-2(\beta_0 B^2-B)L^2=2L-1<0 .
\]
该例仅排除把统一保证延伸到等号。对于个别算子或仅选择投影分支的迭代，不能据此断言不存在权重。

### 局部关系与目标集

全域假设方便直接套用原命题。原命题只需在同一球内验证非空性及辅助图误差界，但其相对半单调性仍对前向算子的全图和全部零点量化。若 DD1 只验证局部输入或 \(\mathcal J\subsetneq J_\lambda\)，上面的步长界仅覆盖受检边，\(x=y+\lambda u\) 也可能落在受检范围外。直接改用 \(I-\mathcal J\) 会改变辅助图，需重新核对零集、球上覆盖和误差界。

若保留完整图且在全域对所有输出验证真残差界，任意 \(z\in\operatorname{zer}F\) 的恒等步 \((z,z)\) 即给 \(d(z,S)=0\)，闭性迫使 \(S=\operatorname{zer}F\)。受限图或局部窗内这一步可能缺失。对 \(S\subsetneq\operatorname{zer}F\) 的步长界不能直接用于 \(w\in\operatorname{zer}F\setminus S\)。

例如在 \(\mathbb R\) 上令 \(J(x)=\{0,1\}\)、\(F=J^{-1}-I\)、\(\lambda=1\)，从而 \(\operatorname{zer}F=\{0,1\}\)。限定 \(\mathcal J(x)=\{0\}\)，则以下两种情形对任意 \(0<L<1/2\) 和 \(\sigma=0\) 均满足 DD1，取 \(p=y=0\) 即可。

- 取完整零集，限于 \(|x|<1/2\)。原图在 \(x=w=0\) 另有未经检验的 \(q=-1\)。
- 取 \(S=\{0\}\)，允许全部输入。原图在 \(x=w=1\) 有经过检验的 \(q=1\)，但 \(w\) 不在所选目标中。

两者在原图上都会要求 \(0\ge\langle q,Vq\rangle\ge\eta>0\)。因此上述包含结论不能无条件移回原图。
