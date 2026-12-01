# 已给有理 nef 射线上的三维秩二推下

令 \(X\) 是复射影正规 \(\mathbb Q\) 因子化 klt 三维簇，边界为零，\(K_X\equiv0,\ \rho(X)=2\)，基底为点。**给定**非零有理 nef 射线，取其上的非零整 Cartier 除子 \(L\)。在下述终端三维双轴结论下，这个 \(L\) 在原 \(X\) 上有数值等价的半丰有理 Cartier 代表。

所需的非常规输入只涉及 \(K_Y\sim0\) 的 \(\mathbb Q\) 因子化终端三维簇 \(Y\) 上非大、整 Cartier 且满 nef 维数的 \(N\)。对固定 ample Cartier \(J\)，令 \(Q=r(N+tJ),\ t\to0\)，\(Q^3\) 留在固定正体积区间。所需输出是同一项上的两个有效整 Weil 除子 \(D_1,D_2\) 及 \(e>0\)，满足 \(D_1-D_2\sim\pm eN,\ 0\le Q^2D_i\le C\ (i=1,2)\)，而 \(C\) 与项无关。上述确切三维命题已有本轮独立重建。 [紧凑证明](threefold_bounded_signed_axes_reconstruction_r20.md) · [完整核验](review_threefold_bounded_signed_axes_r20.md)

若 \(L\) 大，普通无基点定理直接适用。以下设 \(L^3=0\)。三维普通对数丰沛给 \(K_X\sim_{\mathbb Q}0\)。取指数一准 étale 循环盖，其 klt 奇点因 \(K\) Cartier 而为 canonical；再取射影 crepant \(\mathbb Q\) 因子化终端化。合成记作 \(f:Y\to X,\ d=\deg f,\ K_Y\sim0\)。设 \(N=f^*L\)，在 \(X,Y\) 分别取 ample Cartier \(H,J\)，并取固定 \(\delta>0\) 使 \(J-\delta f^*H\) nef。投影与 nef 交数的单调性给
\[
 N^3=0,\quad NJ^2\ge\delta^2dLH^2>0,\qquad N^2J\ge\delta dL^2H .
\]
若 \(\nu(L)=1\)，有 \(L^2H=0\)。对任意有理 Cartier \(B\)，取 \(mH\pm B\) nef 得 \(L^2B=0\)。因为 \(f_*J\) 是有理 Cartier，\(N^2J=L^2 f_*J=0\)。故在两种情形均有 \(\nu(N)=\nu(L)\)。此处仅在原空间限制 Picard 数。 [Fujino, Theorem 0.1](https://www.math.kyoto-u.ac.jp/~fujino/Abundance.pdf) · [BCHM, Corollary 1.4.3](https://arxiv.org/pdf/math/0610203)

先设 \(n(Y,N)=3\)，用同一指定 \(Q\) 的双轴估计。整 Cartier 类在有效整 Weil 循环上的混合交数为非负整数。

| 数值维数 | 两侧共同的整数消失 | 推至 \(X\) |
| --- | --- | --- |
| \(\nu(L)=2\) | \(0\le r^2N^2D_i\le C\)，\(r\to\infty\)，故 \(N^2D_i=0\) | \(L^2 f_*D_i=0\) |
| \(\nu(L)=1\) | \(Q^3=r^3t^2(3NJ^2+tJ^3)\)，所以 \(r^3t^2\) 有正下界，\(r^2t=(r^3t^2)^{2/3}t^{-1/3}\to\infty\)。\(0\le2r^2t NJD_i\le C\) 强迫 \(NJD_i=0\) | \(0\le\delta Nf^*H D_i\le NJD_i=0\)，得 \(LH f_*D_i=0\) |

函数域范数给
\[
 f_*D_1-f_*D_2\sim\pm edL .
\]
\(L\) 数值非零，故至少一个有效推下 \(D=f_*D_i\) 非零。因 \(f\) 有双有理终端化部分，某些素除子确可推成零；同时控制两侧消除了对选符号的依赖。取 \(\ell=L^2\cdot-\) 或 \(LH\cdot-\)，依次对应数值维数二、一。在 \(N^1(X)_{\mathbb R}\) 上，\(\ell(L)=0,\ \ell(H)>0\)。秩二强迫 \(\ker\ell=\mathbb R L\)。所以 \(D\equiv cL\)，其中 \(c=H^2D/(H^2L)\) 是正有理数。有效有理 Cartier 除子 \(G_X=D/c\) 就是 \(L\) 的一个数值代表。

若 \(n(Y,N)=1\) 或 2，分别用 Bauer 等的光滑模型到曲线的 nef reduction 或 Chaudhuri Corollary 3(1) 的二维 nef 维数情形（在 \(Y\) 上取 \(K_Y=0\)）。它们给 \(G\equiv aN,\ a>0\) 的有效整 Cartier 除子。第一种情形在解消 \(b:V\to Y\) 上先得 \(G_V\equiv b^*(aN)\)；\(b^*b_*G_V-G_V\) 是相对数值平凡的例外除子，负性引理迫使其为零，清分母下降。现有 \(G(f^*H)^2=adLH^2>0\)，故 \(f_*G\ne0\)；对应上表，\(\ell(f_*G)\) 分别为 \(N^2G=aN^3=0\) 或 \(Nf^*HG=aN^2 f^*H=0\)。同一秩二核论证仍给 \(G_X\equiv L\)。维数零与 \(NJ^2>0\) 不相容。 [Bauer 等，§2.4.4](https://arxiv.org/pdf/math/0106147) · [Chaudhuri, Corollary 3](https://www.numdam.org/item/10.5802/crmath.420.pdf)

最后选小的正有理 \(b\) 使 \((X,bG_X)\) klt。普通对数除子 \(K_X+bG_X\equiv bL\) nef，在原三维 \(X\) 上半丰，除以 \(b\) 即为所求数值代表。预先指定的线丛允许有数值平凡扭曲。任意实 nef 极端射线的有理性、全局 movable 外端是否落室、普通群域及未标记模型有限性均需各自输入。 [Fujino, Theorem 0.1](https://www.math.kyoto-u.ac.jp/~fujino/Abundance.pdf)

本稿是 Boss1 informed-a 第 020 轮对既有秩二合成 §3 的独立推导，精确对照版本 b498cb457b8518c9d25729b25e21b29bc5587132dd35be737cb9bf8125b33435。 [秩二合成](../../../../archives/morrison-kawamata-cone/state/rank_two_threefold_cone_synthesis.md)
