# RA13 学习稿补证提议

以下文字均为学习稿的蓝色补证或订正，适用位置标在标题。原图转写及颜色类别以各页 JSON、原图和复核结果为准。

## p0001 简单函数积分与唯一性

> [!info] 补证
> 写 $f=\sum_{i=0}^k c_i\chi_{E_i}$，其中 $E_i$ 是可测的不交水平集，$c_i\ge0$。约定 $0\cdot\infty=0$。给出同一简单函数的两个可测分割时，将两分割取所有非空交集。交集上函数值由 $f$ 确定，把每个 $m(E_i)$ 按交集的不交并拆开，所得有限和完全相同。因此积分与分割方式无关。
>
> 对可测 $A\subset E$，限制函数的水平集为 $A\cap E_i$，故 $\int_A f=\sum_i c_i m(A\cap E_i)$。例如 $D=\chi_{\mathbb Q\cap[0,1]}$ 若取通常的 Dirichlet 函数定义，有理数集可数且 Lebesgue 测度为零，故 $\int_{[0,1]}D=0$。
>
> 若非负线性泛函 $I$ 对每个可测 $A\subset E$ 都有 $I(\chi_A)=m(A)$，则 $I(f)=\sum_i c_i I(\chi_{E_i})=\sum_i c_i m(E_i)$。积分本身满足这些条件，故存在且唯一。原稿只列 $I(\chi_E)=m(E)$ 时需要补充对子集的量词。以两个点 $a,b$ 的计数测度为例，$I_1(f)=2f(a)$ 和 $I_2(f)=2f(b)$ 均满足全集正规化，对单点示性函数则给出不同的值。一般积分可能取 $+\infty$，此时泛函值域取 $[0,\infty]$。

## p0002 简单函数的可加、单调与集合连续性

> [!info] 补证
> 若 $E=A\dot\cup B$，则每层 $E_i=(E_i\cap A)\dot\cup(E_i\cap B)$。将测度加法代入每层的和，得到 $\int_E f=\int_A f+\int_B f$。
>
> 第一条单调性路线把 $f,g$ 的两个分割取交。每个交集上 $f$ 的系数不超过 $g$ 的系数，逐项乘同一测度再求和即可。第二条路线写 $g=(g-f)+f$，对非负简单函数直接应用可加性，得 $\int_E g=\int_E(g-f)+\int_Ef\ge\int_Ef$。采用加法等式即可覆盖 $\int_E f=+\infty$，这时减法形式会出现未定义的 $\infty-\infty$。
>
> 若 $E_n\uparrow E=\bigcup_n E_n$，则 $E_n\cap E_i\uparrow E_i$。由测度从下连续性，$m(E_n\cap E_i)\uparrow m(E_i)$；将此代入有限项 $\int_{E_n}f=\sum_i c_i m(E_n\cap E_i)$ 得 $\lim_n\int_{E_n}f=\int_E f$。一般非负可测 $f$ 的同一结论也由 $f\chi_{E_n}\uparrow f\chi_E$ 与单调收敛得到。

## p0002–p0004 两种积分定义及零扩张

> [!info] 补证
> 任意非负可测 $f$ 可选 $0\le\varphi_n\uparrow f$，例如 $\varphi_n=2^{-n}\lfloor2^n(f\wedge n)\rfloor$，在 $\{f=+\infty\}$ 上取 $\varphi_n=n$。对固定的有限 $f(x)$，截断逐步放开且网格逐步细化。相邻两层网格嵌套，所以 $\varphi_n$ 递增，且点态极限为 $f$。
>
> 用 $I(f)=\sup_{\varphi\in S_f(E)}\int_E\varphi$ 定义积分后，单调收敛定理给出 $I(f)=\lim_nI(\varphi_n)$，因而极限与递增简单逼近列的选择无关。若只假定逐点收敛，便不足以作为这项定义。在 $(0,1)$ 上，$\varphi_n=n\chi_{(0,1/n)}\to0$ 逐点收敛，但每一项的积分均为 1。
>
> 对 $A$ 上的简单函数 $\varphi$ 作零扩张 $\widetilde\varphi$，可得 $E$ 上的简单函数，且 $\int_A\varphi=\int_E\widetilde\varphi$。反过来，若 $0\le\psi\le f\chi_A$，则 $\psi$ 在 $E\setminus A$ 上为零，又可由 $\psi|_A$ 唯一扩张得到。两边的简单下逼近及积分值一一对应，取上确界即得 $\int_A f=\int_E f\chi_A$。同一关系配合函数单调性也给出 $\int_A f\le\int_Ef$。

## p0004–p0005 七条性质及完备性练习

> [!info] 补证
> 若 $m(E)=0$，每个简单下逼近的积分都为零，故 $\int_E f=0$。逐点 $f\le g$ 时 $S_f(E)\subset S_g(E)$。若 $E=A\dot\cup B$，任意全域简单下逼近的积分至多为 $\int_A f+\int_B f$。反方向，将 $A,B$ 上的任意两个简单下逼近分别零扩张并相加，得到全域简单下逼近，其积分正好是两项积分之和。分别对两项取上确界得到相反不等式。
>
> 若 $f\le g$ 在可测零测集外成立，在该零测集补零，并用积分对不交集合的可加性及零测上的零积分，可推出 $\int_E f\le\int_Eg$。若 $f=g$ a.e.，互用两次即可。
>
> 对 $c>0$，由 $f\ge c\chi_{E(f\ge c)}$ 得 $m(E(f\ge c))\le c^{-1}\int_E f$。若 $\int_E f<\infty$，则 $m(E(f=+\infty))\le m(E(f\ge n))\le n^{-1}\int_Ef$ 对所有正整数成立，故 $f$ a.e. 有限。若 $\int_E f=0$，则每个 $E(f\ge1/n)$ 都零测，取其并得 $f=0$ a.e.。反向应用 a.e. 相等的积分不变性。
>
> 若 $(X,\mathcal M,m)$ 完备且 $f=g$ 在可测零测集 $N$ 外成立，对任一 Borel 集 $B$，$g^{-1}(B)$ 在 $X\setminus N$ 上等于 $f^{-1}(B)$，与 $N$ 的交是可测零测集的子集，因完备性可测，故 $g$ 可测。反过来，对任一 $N$ 的子集 $A$，取 $f=0$、$g=\chi_A$。两者 a.e. 相等，若零测修改一律保可测，则 $A=g^{-1}(\{1\})$ 可测，故空间完备。
>
> 常见不完备的情形是取 $[0,1]$ 上 Borel 集族与 Lebesgue 概率测度。零测 Cantor 集有连续统多个点。它的所有子集的集合大小严格大于可数基生成的 Borel 集族大小，因而存在非 Borel 子集。Lebesgue 完备化把这些子集纳入可测集。另一个原稿小例仅提醒，零测集 $N$ 上的常值 1 与常值 0 在 a.e. 意义下相等。

## p0006 层饼原理和 Markov

> [!info] 补证
> 在 $E\times(0,\infty)$ 中记 $H=\{(x,t):0<t<f(x)\}$。因为 $H=\bigcup_{q\in\mathbb Q,\ q>0}\{x:f(x)>q\}\times(0,q)$，所以它在乘积 σ 代数中可测。对每个 $x$，其纵切片的 Lebesgue 测度为 $f(x)$，包括 $f(x)=0$ 和 $+\infty$。对每个 $t>0$，其横切片是 $E(f>t)$。对 $\chi_H$ 用 Tonelli 得
>
> $$\int_E f\,dm=(m\times\lambda)(H)=\int_0^\infty m(E(f>t))\,dt.$$
>
> 该证明采用可使用 Tonelli 的标准 Lebesgue 测度情形。若把层切片改为 $E(f\ge t)$，纵切片只改变一个端点，积分同样成立。对 $0<t<c$ 有 $E(f\ge c)\subset E(f>t)$，从而 $\int_Ef\ge c\,m(E(f\ge c))$。这保留了层饼推 Markov 的路线。

## p0006–p0010 子列条件下的积分收敛

> [!info] 补证
> 在扩展非负实轴上，若某数列不收敛到 $a$，可取一个 $a$ 的邻域，并选所有项都留在该邻域外的子列。它不可能有子子列收敛到 $a$。反之，整列收敛必然使每一子列收敛。对 $a=+\infty$，可取邻域 $(M,\infty]$。
>
> 缩放引理覆盖无穷端点。如果 $b<\infty$，令 $\lambda\uparrow1$。若 $b=+\infty$，任意 $\lambda>0$ 都已给 $a\ge+\infty$。
>
> 设 $0\le f_n\le f$，且其任意子列有进一步子列 a.e. 收敛到 $f$。由单调性立得 $\limsup_n\int_E f_n\le\int_Ef$。为证明另一方向，取 $\varphi=\sum_{i=1}^{\ell} c_i\chi_{E_i}\le f$，其中各 $E_i$ 不交。固定 $0<\alpha<1$，令 $E_{n,i}=E_i\cap\{f_n\ge\alpha c_i\}$。
>
> 任取指标子列 $n_k$，进一步取 $n_{k_j}$ 使得 $f_{n_{k_j}}\to f$ 在可测零测集 $N$ 外逐点成立。对 $x\in E_i\setminus N$，若 $c_i>0$，由 $f(x)\ge c_i>\alpha c_i$，最终有 $f_{n_{k_j}}(x)>\alpha c_i$。若 $c_i=0$，弱不等式每项都成立。令 $G_{i,j}=\bigcap_{r\ge j}E_{n_{k_r},i}$，则
>
> $$E_i\setminus N\subset\bigcup_jG_{i,j}\subset E_i,\qquad G_{i,j}\uparrow\bigcup_jG_{i,j}.$$
>
> 由于 $N$ 零测，测度从下连续性给出 $m(G_{i,j})\to m(E_i)$。由 $G_{i,j}\subset E_{n_{k_j},i}\subset E_i$ 得 $m(E_{n_{k_j},i})\to m(E_i)$。上述数列引理把此结论推进整列。该夹逼允许 $m(E_i)=+\infty$。
>
> 令 $E_n=\bigcup_iE_{n,i}$。因为这些集合不交，
>
> $$\int_Ef_n\ge\int_{E_n}f_n=\sum_i\int_{E_{n,i}}f_n\ge\alpha\sum_i c_i m(E_{n,i}).$$
>
> 对 $n$ 取下极限，只有有限多个非负项，右边趋于 $\alpha\sum_i c_i m(E_i)=\alpha\int_E\varphi$。这里 $c_i=0$ 对应恒为零的项。再令 $\alpha\uparrow1$，包括 $\int_E\varphi=+\infty$ 的情形。最后对 $\varphi$ 取上确界，得 $\liminf_n\int_Ef_n\ge\int_Ef$。

## p0007 与 p0010 收敛类型的推论

> [!info] 补证
> 若 $f_n$ 逐点递增，则逐点极限为 $g=\sup_n f_n$。若整列 a.e. 收敛到 $f$，每一子列都有同一 a.e. 极限。反过来，只需对整列取一个 a.e. 收敛子列，便知 $g=f$ a.e.，故整列 a.e. 收敛。
>
> 若 $f_n\to f$ 依测度，则对任意子列都能再选一列，使 $\mu\{|f_{n_{k_j}}-f|>2^{-j}\}\le2^{-j}$。对这些坏集使用并集估计，得到几乎处处最终避开坏集，因此 a.e. 收敛。这个方向可用于上一个命题，在单调情形尤其给整列 a.e. 收敛。逆向在有限测度空间成立，因每个 $\varepsilon>0$ 的坏集指示函数 a.e. 归零，并且不断缩小的尾并集有有限初始测度。在无限测度空间上，$\chi_{[n,\infty)}$ 单调递减到零，但坏集有无限测度。若要求单调递增，取 $f_n=\chi_{[0,n]}$、$f=\chi_{[0,\infty)}$，结论同样失败。
>
> Levi 情形取 $f=\sup_n f_n$，满足统一上界及整列逐点收敛。若递增列依测度收敛到 $f$，其逐点上确界与 $f$ a.e. 相等。积分交换随后从 Levi 定理和 a.e. 不变性得到。

## p0011–p0012 非负线性、逐项积分与原问

> [!info] 补证与题解
> 取 $\varphi_n\uparrow f$、$\psi_n\uparrow g$ 为非负简单函数列。对 $a,b\ge0$，$a\varphi_n+b\psi_n\uparrow af+bg$。在简单函数上应用线性等式之后，对等式两侧逐项用单调收敛，得到一般非负可测函数的线性性质。系数为零时采用 $0\cdot+\infty=0$。
>
> 对 $f_n\in M^+(E)$，部分和 $S_N=\sum_{n=1}^N f_n$ 单调递增，并逐点趋于扩展非负值 $\sum_{n\ge1}f_n$。有限线性给出 $\int_E S_N=\sum_{n=1}^N\int_E f_n$，对 $N$ 用单调收敛，得到无限和公式。p0012 所问的有界性以及收敛到有限值都无需事先假定。部分和递增已经保证其在 $[0,\infty]$ 中存在极限。例如 $f_n=\chi_{[0,1]}$，函数级数在 $[0,1]$ 上为 $+\infty$，积分级数也为 $+\infty$，两边依旧相等。
