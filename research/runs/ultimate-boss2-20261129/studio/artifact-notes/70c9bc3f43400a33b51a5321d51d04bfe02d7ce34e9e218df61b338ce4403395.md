# Global movable obstructions and strict irrational bounds

Use the absolute threefold, the independent shallow triple, its effective divisor \(P\), and the old fiber \(F\) of central_fiber_jets_011.md. The maps constructed in R008–010 are \(R\dashrightarrow R^+\to W\leftarrow R^{++}\); write \(D^+\) for transform to the first smooth projective flop. A multiple of the nef big \(P^+\) defines the small birational contraction to \(W\). The second projective model is smooth near the 27 known supports. Unknown exceptional fibers away from these supports are allowed.

For every such \(Y\), including the fixed symmetric example, membership of \(P-sF\), \(s\ge0\), in **closed movability** implies \(s\le 6-3\sqrt3\). Membership in the actual target \(C_B=\overline{\mathrm{Mov}}\cap\mathrm{Eff}\) implies the strict inequality
\[
                          s<6-3\sqrt3=0.8038475\ldots .            \tag{1}
\]
For very general \(Y\), closed movability implies \(s\le b\), and membership in \(C_B\) implies
\[
               s<b=\frac{6474+3\sqrt{39}}{8099}
                       =0.8016711\ldots .                         \tag{2}
\]
There is also a noncentral quadratic obstruction for every real closed movable class on the very general model:
\[
 P^+(D^+)^2\ \ge\
        12\sum_{C\in\mathcal C}\max\{0,-D^{++}C\}^2 .            \tag{3}
\]
Here \(\mathcal C\) consists of the 162 actual ordinary curves of generic_shallow_quadric_010.md, and the degree is taken in the smooth neighborhood of each curve. The analogous inequality with empty \(\mathcal C\) holds for every \(Y\).

## Restricting to a moving hyperplane

Choose \(n\) so \(nP^+\) is the pullback of a very ample class on \(W\), and choose a very general member \(Z\) of its complete system. The exceptional loci of the two small threefold contractions have dimension at most one. Their positive-dimensional fibers have only finitely many images, since a birational morphism to a normal variety is an isomorphism wherever it is quasi-finite. A general hyperplane misses these images. Thus \(Z\) is a smooth irreducible projective surface in a common smooth neighborhood of the two models; Bertini applies on smooth \(R^+\) and the morphism is birational. The class \(P_Z=P^+|_Z\) is ample. The class \(F_Z=F^+|_Z\) is integral.

For the very general case, on each of the 27 six-point quadric blowups \(T\) the previous proof gives six distinct smooth rational curves \(C_i=2H-\sum_{l=1}^6E_l-E_i\), where \(H\) is the \((1,1)\) class. They are all ordinary on \(R^{++}\) and the 162 curves on the different supports are distinct. Their degrees are \(P^{++}C_i=12,\ F^{++}C_i=15\). This follows also from \(P^{++}|_T=3H,\ F^{++}|_T=2H+\sum E_l\). General \(Z\) meets each of these curves transversely in \(12n\) distinct points, away from every intersection of two different curves and from both exceptional loci. The individual curves are not required to be pairwise disjoint on the threefold.

Let \(\pi:\widetilde Z\to Z\) blow up the resulting \(1944n\) distinct points, with \(E_{C,p}\) its exceptional curves. For every real closed movable \(D\) the surface class
\[
 H(D)=\pi^*(D^+|_Z)
           -\sum_{C\in\mathcal C}\max\{0,-D^{++}C\}
                                  \sum_{p\in C\cap Z}E_{C,p}       \tag{4}
\]
is nef. To prove this first take an integral movable system on the threefold. Its transform is movable through every small modification. Its restricted system has no fixed curve on a very general \(Z\), since its base locus in the common smooth open has dimension at most one. Each section vanishes along an ordinary \(C\) to at least \(\max(0,-D^{++}C)\) by the conormal argument of the companion proof. Consequently after the subtraction in (4) the restricted system has effective members, and any fixed curves can only be exceptional. A nonexceptional curve can be avoided by some member; every exceptional curve has the prescribed nonnegative degree. This proves nefness, including when the actual vanishing order exceeds the subtracted one. Rational nonnegative sums of integral movable classes have movable integral multiples by multiplying sections. For a given real \(D\) take a sequence of such rational classes converging to it. A single very general \(Z\) works for those countably many systems; the curve functionals are linear and continuous by the corrected restriction procedure of R010 in the smooth neighborhoods. Taking limits proves (4). The same proof with no points blown up applies without a very general hypothesis on \(Y\).

Squaring the nef class (4) and dividing by \(n\) gives (3). It is also possible to obtain just the numerical inequality by intersecting two general restricted members and counting their forced local intersection multiplicities. The nef statement is needed to treat actual effectivity on an irrational equality ray.

## The central calculation and the finite-sum condition

On \(R^+\) the three products \( (P^+)^3,(P^+)^2F^+,P^+(F^+)^2\) are \(486,324,54\). For the last one, on \(R\) one has \(PF^2=0\) and each of the 18 first ordinary flops subtracts \((-3)\cdot1^2\). The other values are proved in R008. Thus empty-set (3) reads \(486-648s+54s^2\ge0\). Also \((P^+)^2(P^+-sF^+)=486-324s\ge0\) for every closed movable class, since the restriction to \(Z\) is nef. This discards the other branch of the quadratic and proves the weak version of (1).

For very general \(Y\), the right side of (3) becomes \(1944\max(15s-12,0)^2\). For \(s\ge4/5\), moving it to the left leaves
\[
          -54(8099s^2-12948s+5175)\ge0 .                        \tag{5}
\]
Its two roots are \((6474\pm3\sqrt{39})/8099\); \(4/5\) lies strictly between. This proves the indicated upper bound, which is strictly below both the universal movable bound and the R010 very general *surface* effective bound \(21/26\).

Now suppose \(D=P-sF\) also has an actual finite expression in effective Cartier prime classes. Both modifications are small, and all terms are Cartier locally near \(Z\) and near every known \(C\) where needed. Restrict their transforms to a sufficiently general \(Z\), avoiding inclusion in their supports. This yields an effective real divisor after the corrections in (4): for each prime the order along \(C\) is at least its negative degree when that degree is negative. The weighted sum of the resulting orders is at least \(\max(0,-D^{++}C)\), and restriction at a transverse point preserves at least that order. The same \(Z\) may be chosen to satisfy these finitely many additional requirements and the countably many already imposed.

At equality in (1) using the empty set, \(H(D)=P_Z-sF_Z\) is nef of square zero. Every integral curve \(B\subset Z\) gives \(P_Z B\) a strictly positive integer and \(F_Z B\) an integer. Hence \(H(D)B\ne0\) for that irrational \(s\); nefness makes it strictly positive. At equality in (2), use (4) with all the points. Every exceptional curve has strictly positive degree \(15s-12\). For the strict transform of an integral curve \(B\subset Z\), put \(m_B=\sum_{p}\operatorname{mult}_p B\). Its degree is
\[
                 (P_Z B+12m_B)-s(F_Z B+15m_B).
\]
The first number is a strictly positive integer and the second coefficient is integral. The same irrationality argument proves strict positivity on every integral curve. The corrected class has square zero by (5). In either case it cannot be effective: a nonzero finite nonnegative sum of integral curves would have strictly positive intersection with it. It cannot be the zero class since its degrees are strictly positive. This proves the strict (1) and (2) for the original finite-sum effective movable target, without assuming the effective representation itself consists of movable primes.

These obstructions concern global threefold movability and do not assert failure of pseudoeffectivity throughout the same range. In particular the very general surface restrictions can remain effective even after (2) has excluded the actual movable threefold class. The exact threefold thresholds and sufficiency of the displayed quadratic tests are open.
