# A nef model for a rational class in the closed movable cone of a klt threefold

**Publication provenance.** The complete author proof below is preserved from `archives/morrison-kawamata-cone/workspaces/Boss4/main_conjecture/r002_klt_rational_movable_nef_model.md`, SHA-256 `2e432627d9dca4d9fa9e0fd1ff0844d375a0883577e3ea5949de480e07cbbd00`. The different-author substantive report is `archives/morrison-kawamata-cone/workspaces/Boss4/relative_bridge/003_independent_review_rational_movable_attainment.md`, SHA-256 `80e6fe0dbfb74fb6e5392455586935cc00c0cd505e23ce44ca53cd24f465aff9`. Internal mathematical review is distinct from external peer review or formal certification. This canonical copy adds this provenance and relocates repository links only. The original draft-status wording below is historical; the mathematical statements retain their reviewed scope.

Boss4 permanent main proof line, round 002, 2026-12-01, RUN
**ultimate-boss4-20261201**. Candidate proof for independent reading. The
threefold and the divisor class are fixed. No bound on the Picard number is
needed. The independent absolute line also derived the graph sign and
volume upper bound. The uniform index input below permits singular models.

## Statement

Let \(X/\mathbb C\) be a normal projective \(\mathbb Q\)-factorial klt
threefold with \(K_X\equiv0\). Let \(M\) be the closure of the cone spanned
by divisors whose linear systems have no fixed prime component. For any
\(D\in M\cap N^1(X)_{\mathbb Q}\) there is a projective marked
\(\mathbb Q\)-factorial small modification \(X\dashrightarrow Y\) such that
\(D_Y\) is nef. More precisely, scale \(D\) to be the class of an integral
Cartier divisor. There is an integer \(I=I(X)>0\), independent of \(D\)
and all the steps, such that any chain of \(D\)-negative elementary flops
has length at most
\[
       \big\lfloor I^3(\operatorname{vol}_X(D)-D_X^3)\big\rfloor .
\tag{1}
\]
Here and below a \(D\)-negative step means that the old contracted ray has
strictly negative \(D\)-degree. For smooth models one can take \(I=1\).
The proof separates availability of an elementary step, its strict
signed cubic change, discretization, and a global upper bound. It uses no
effectivity of \(D\).

## 1. Strict cubic increase across a threefold wall

Let \(V\to Z\leftarrow V'\) be an elementary projective nontrivial small
flip or flop of normal \(\mathbb Q\)-factorial projective threefolds with
relative Picard number one on both sides. Let \(L\) be a rational Cartier
divisor on \(V\) with negative degree on the contracted ray and \(L'\) its
actual strict transform. Normalize the closure of the graph in
\(V\times_Z V'\), calling the result \(W\) with projections \(p,q\).
The map of \(W\) to the graph is finite. Put \(A=p^*L\), \(B=q^*L'\),
\(F=A-B\). The equality of the actual strict transforms makes \(F\)
exceptional for both projections. For a \(q\)-contracted curve, its image
under \(p\) is contracted over \(Z\), hence \(F\) is \(q\)-anti-nef.
Negativity gives \(F\ge0\).

The map \(q\) cannot be an isomorphism. Otherwise \(p\) would be a
projective small birational morphism \(V'\to V\) with \(\mathbb Q\)-factorial
target. A relative ample divisor would be the pullback of its
\(\mathbb Q\)-Cartier pushforward, which rules out every contracted curve.
The supposed flop would be an isomorphism. Thus some \(q\)-fiber contains
a curve. It maps onto an old contracted curve by \(p\), since \(W\) is
finite over the graph in the product. Its \(F\)-degree is strictly
negative. Therefore \(F\ne0\). If \(L'\) were nonpositive on the new
relative ray, \(F\) would be \(p\)-nef; negativity would also give
\(F\le0\). It follows that \(L'\) is positive on that ray.

For any prime component \(T\) of \(F\), the centers \(p(T)\) and \(q(T)\)
have dimension at most one. Their common image in \(Z\) is a point: the
exceptional locus of either small threefold contraction is a finite union
of curves contracted to points. The two-dimensional \(T\) maps finitely
onto its image in the product of its two centers. Consequently both
centers are curves \(C,C'\), and the whole product \(C\times C'\) is the
image. The projection formula, also valid with singular curves and
non-normal \(T\), gives
\[
 A^2T=B^2T=0,\qquad
 ABT=\deg(T\to C\times C')\, (L\cdot C)(L'\cdot C')<0 .
\]
Expanding \(B^3-A^3=-F(A^2+AB+B^2)\) and summing over the positive
coefficients of \(F\) yields
\[
                         (L')^3-L^3=-ABF>0 .
\tag{2}
\]
This is local in the sign of \(L\) on one wall. It does not identify
the numerical cubic forms of distinct models.

## 2. A single Cartier multiple for the small crepant birational class

Choose a rational trivialization \(mK_X\sim0\) by numerical-dimension-zero
abundance. On every marked SQM \(Y\), choose the compatible canonical Weil
divisor. Then \(mK_Y\) is the divisor of exactly the same rational function.
On a common resolution \(K_X\) and \(K_Y\) have equal pullbacks. Their
discrepancies coincide for every divisorial valuation. A valuation has
divisorial center on \(X\) exactly when it has divisorial center on \(Y\),
because their codimension-one points and associated valuations correspond.
In particular all such \(Y\) are klt.
[Gongyo, Theorem 1.2](https://www.ms.u-tokyo.ac.jp/~gongyo/papers/abundance_sub6.pdf)

The exact index input is Kollár, chapter 6 of *Flips and abundance for
algebraic threefolds*, Astérisque 211 (1992), printed pp. 79–83.
The paragraph numbering matters for the singular case.

| Source paragraph | Mathematical input used |
| --- | --- |
| Definition 6.6 | \(e(Y,0)\) counts the exceptional divisorial valuations with log discrepancy at most one. The number is finite for a klt threefold. |
| Proposition 6.7.2 | For a terminal threefold, the canonical Cartier index kills the local Cartier obstruction of any \(\mathbb Q\)-Cartier integral Weil divisor. |
| Definition 6.9.8.3 after Proposition 6.9.2 | The parameter \(r(Y,0)\) is defined through the terminal pair of 6.9.4. The source identifies the discrepancy used to compute it with the minimum of the positive discrepancies of exceptional divisors over \((Y,0)\). The choice of terminal model therefore gives the same parameter. |
| Theorem 6.11.5 | For a threefold klt pair \((Y,B)\) and any \(\mathbb Q\)-Cartier integral Weil divisor \(E\), an integer \(m_E\) in a finite interval depending only on \(r(Y,B),e(Y,B)\), and \(\operatorname{logdiscrep}(Y,B)\) makes \(m_E E\) Cartier. Subpart 5 imposes no effectivity condition on \(E\). |

All three parameters are the same for every small crepant \(Y\) by the
valuation argument. The divisors which already lie on the models also
correspond, should they be included in the minimum log discrepancy
convention. The fixed principal multiple of \(K\) makes all discrepancies
belong to a fixed discrete rational lattice. In the terminal case one can
use 6.7.2 directly with \(mK_Y\) principal. In the other cases let \(I\)
be the factorial of any integral upper bound from 6.11.5. If the bound is
read locally, this same factorial is a Cartier multiple at every point,
hence globally. The strict transform \(D_Y\) of the initial integral
divisor is integral Weil and \(\mathbb Q\)-Cartier. Thus
\[
                      D_Y^3\in I^{-3}\mathbb Z .
\tag{3}
\]
Only dependence and finiteness of the bound are used, so no numerical
constant from OCR of the scanned formula is needed. The argument neither
equates the original and transformed Cartier lattices nor assumes the
terminalizations of different models coincide.
[Kollár, chapter 6, printed pp. 79–83](https://www.numdam.org/item/AST_1992__211__1_0.pdf#page=80) ·
[Volume catalogue and bibliography](https://www.numdam.org/item/AST_1992__211__1_0/)

## 3. Volume bounds all the marked cubics evaluated at the same movable class

For a marked projective \(\mathbb Q\)-factorial SQM \(Y\) and
\(v\in M\),
\[
                       v_Y^3\ \le\ \operatorname{vol}_X(v).
\tag{4}
\]
Under a small modification, actual Weil divisors and their complete
linear systems correspond by testing rational functions at the same prime
valuations. Passing to a common Cartier multiple gives volume invariance
and preservation of movability in codimension one. The induced
identification of \(N^1\) is the usual one for \(\mathbb Q\)-factorial
small modifications. Hence \(v_Y\) is in the closed movable cone of \(Y\).
[GLSW, §§2.2.4 and 4.3](https://arxiv.org/html/2406.07307v2)

First take \(v\) rational, big and in the closed movable cone. Choose an
effective rational representative of the underlying big divisor on \(Y\).
A sufficiently small coefficient gives a klt pair with big adjoint
numerically proportional to \(v_Y\). Run its terminating MMP with scaling.
At any negative step, a divisorial contraction would supply curves in
the contracted ray sweeping an exceptional divisor. Since movable
systems have no fixed prime, such a ray has nonnegative degree on every
movable class and its closure. The same argument excludes a covering
ray from a fibre-type contraction. Thus every step is small, preserves
the closed movable class, is crepant for the zero-boundary \(K\) and
increases the cubic by (2). The final model \(Y_*\) has \(v_{Y_*}\) nef
and big, so \(v_{Y_*}^3=\operatorname{vol}_X(v)\). This proves (4) for
these inputs. The rational points in the interior of the closed movable
cone are dense in it, and interior points are big because the movable cone
is contained in the pseudoeffective cone. Divisor volume is continuous in
numerical classes (on a singular model one can also pull to a fixed
resolution), and the cubic on the fixed \(Y\) is continuous.
This proves (4).
[BCHM, Theorem 1.2 and Corollary 1.4.2](https://arxiv.org/pdf/math/0610203) ·
[Ein–Lazarsfeld–Mustaţă–Nakamaye–Popa, §2](https://arxiv.org/pdf/math/0505054)

## 4. Producing a negative flop until the class is nef

Suppose \(D_Y\) is not nef. Choose a curve with negative degree and an
ample Cartier \(H\) on this **current** \(Y\). For a small positive rational
\(\epsilon\), \(P=D_Y+\epsilon H\) has negative degree on that same curve.
At the same time \(P\) is big and in the interior of the closed movable
cone. Choose an effective rational representative \(G\sim_{\mathbb Q}P\)
and a sufficiently small rational \(\delta>0\) such that \((Y,\delta G)\)
is klt. Its adjoint is not nef because \(K_Y\equiv0\). Cone and contraction
give a negative ray (the first step of a big klt adjoint MMP). For a
nonzero curve on that ray,
\[
             D_Y\cdot C=P\cdot C-\epsilon H\cdot C<0 .
\]
The smallness argument from §3 applies to \(P\). Its flip gives the next
projective small crepant model, with relative Picard number one on both
sides. Thus we have produced a \(D\)-negative flop from every non-nef
current model. No MMP for an ineffective boundary was invoked.

For a chain of \(n\) such flops, (2), (3) and (4) give
\[
        D_X^3+n/I^3\ \le D_{Y_n}^3\ \le\operatorname{vol}_X(D).
\]
This proves (1), and the iterative construction ends with a nef model.

## 5. Consequence for the rank-two incidence of MKC-ULTIMATE

For the zero-boundary absolute rank-two branch, the construction locates
**each rational ray of the closed movable cone**, including its outer rays,
on a nef SQM. It supplies the nef-model half of the old finite-image
endpoint criterion. To infer its actual effectivity one still uses the
archive's numerical effectivity or semiampleness input on that final model.
With the fixed-model inputs as explicitly stated in §5 of the existing
synthesis, finite numerical image therefore reduces B and corresponding C
to rationality of both **global** outer rays. The proof neither forces this
rationality nor constructs a pseudo-automorphism from an irrational limit.
A and B/C in the unrestricted parent remain open. For a big endpoint (4)
still holds, but no assertion that every outer ray is nonbig is used.
[Existing reduction, §§3–5](rank_two_threefold_cone_synthesis.md)

The smooth second-Chern budget in [round 001](../workspaces/Boss4/main_conjecture/r001_smooth_c2_wall_budget.md)
retains information for a real limiting direction even when the
integrality estimate disappears. The next round studies whether that
information yields a geometric repetition or a separate rationality test
for an outer ray.
