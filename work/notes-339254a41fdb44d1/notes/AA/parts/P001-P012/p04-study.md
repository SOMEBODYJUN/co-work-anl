## 物理第 4 页

**AA-P004-U001｜Cor 6，$\mathbb Z_n$ 生成元。** $\mathbb Z_n=\langle\bar a\rangle$ iff $\gcd(a,n)=1$。正向由 $\mathbb Z_n=\langle\bar1\rangle=\langle\bar a\rangle$，得到 $\gcd(1,n)=\gcd(a,n)=1$；反向由互素及前页命题得 $\langle\bar a\rangle=\langle\bar1\rangle$。

**AA-P004-U002｜例，$\mathbb Z_{18}$ 的子群。** 页首列 $\langle\bar0\rangle,\langle\bar1\rangle$、$\langle\bar2\rangle\cong\mathbb Z_9\cong\langle\bar4\rangle$、$|\langle\bar6\rangle|=3$、$\langle\bar6\rangle\cong\mathbb Z_3$。图顶点为 $\langle1\rangle=\mathbb Z_{18}$，向下连接 $\langle2\rangle\cong\mathbb Z_9$、$\langle3\rangle\cong\mathbb Z_6$；前者连 $\langle6\rangle$，后者连 $\langle6\rangle$、$\langle9\rangle\cong\mathbb Z_2$；$\langle6\rangle$、$\langle9\rangle$ 都连 $\langle0\rangle$。图下另写 $|\langle\bar3\rangle|=6$、$\langle\bar9\rangle\cong\mathbb Z_2$。

**AA-P004-U003｜例 2，生成元集。** $G$ 是群，$A=\{a_i:i\in I\}$。$G$ 中包含 $A$ 的最小子群形如 $H=\{a_{i_1}^{r_1}\cdots a_{i_\ell}^{r_\ell}\mid\cdots\}$。末尾整数范围的连写近读为 $r_\ell\in\mathbb Z$，另见一个 $>0$ 形上笔 [待回看指数与长度的归属]。圈标 $H=\bigcap_{A\subset K,\ K<G}K$，旁记「生成元集」。

> [!info] 复习补证 · AA-P004-U002–U003
> $\mathbb Z_{18}$ 的子群由约数 $d=1,2,3,6,9,18$ 对应的 $\langle\bar d\rangle$ 给出，包含关系由整除反向决定。任意子集 $A$ 生成的群是有限个 $A$ 中元素的整数幂乘积（含空积 $e$）。相乘只需拼接，取逆使因子逆序并反号。任意包含 $A$ 的子群都包含所有这些乘积。
