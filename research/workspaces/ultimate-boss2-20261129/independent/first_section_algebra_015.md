# The first four direct images and the remaining section test

Independent R015 author candidate. The setting is the absolute diagonal threefold \(R\) with zero boundary and any of the independently marked triples on any twelve-integral-nodal rational elliptic surface described in marked_pencil_overlaps_015.md. The old fibration is \(r:R\to B=\mathbb P^1\). Put \(P=3L\), \(H=4L-F\) and \(V_k=r_*\mathcal O_R(kL)\). Write \(Q(D)=\sum_{i=1}^3a_i(D)v_i^{\mathsf T}v_i\), and \(a(D)=\sum a_i(D)\). Thus \(a(S)=1\) on every mark, \(a(L)=9\), \(a(F)=0\). The facet functional \(\mathcal L_x\) vanishes on the 27 marks and takes value one on \(F\). All spaces of sections here are complete.

The first three direct images are determined integrally. The fourth has one undetermined multiplicity \(n=h^0(R,4L-F)\) with \(0\le n\le4\). The table lists the multiplicity of each \(\mathcal O_B(d)\).

| \(k\) | \(d=1\) | \(d=0\) | \(d=-1\) | \(d=-2\) | \(d=-3\) | \(d=-4\) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 9 | 18 | 0 | 0 | 0 |
| 2 | 0 | 36 | 54 | 18 | 0 | 0 |
| 3 | 0 | 99 | 90 | 36 | 18 | 0 |
| 4 | \(n\) | \(216-2n\) | \(108+n\) | 54 | 36 | 18 |

Any divisor in \(|H|\) contains at most one marked surface, of multiplicity one. A changed-pencil equality of independent R014 requires \(n=2\). Equivalently it requires the rank of the restriction of the 216 global sections of \(4L\) to any one smooth old fiber to equal 214. This rank lies between 212 and 216 on all the indicated members. Even rank 214 would still require a proof of the birational identification.

## All 27 opposite anticanonical classes are ample on every member

On each first-model mark, let \(\pi:Y\to S^+\) contract its two disjoint old sections \(E_a,E_b\). Then
\[
                     \pi^*(-K_{S^+})=F_Y+E_a+E_b .
\]
Every horizontal curve other than these two has positive \(F_Y\)-degree and nonnegative intersection with them. An irreducible vertical curve is a whole fiber and meets both sections. Hence the anticanonical class is positive on every curve on \(S^+\), and its square is two. The surface Nakai criterion proves ampleness. By the explicit R014 isomorphism of polarized six-point blowups, every opposite mark \(T\) is isomorphic to its \(S^+\). Thus \(-K_T\) is ample on every member, including the explicit symmetric Weierstrass equation. The proof uses no general-position assumption on \(Y\).

For precision the strengthened surface and threefold inequalities of independent generic_shallow_quadric_010.md now apply throughout this family. On \(T\) write \(J\) for the pullback of the \((1,1)\) class and \(E_l\) for the six point exceptionals. Set \(C_l=2J-\sum E_j-E_l\). A \((2,2)\) curve can meet these eight linear point conditions since its space of sections has dimension nine. Each resulting effective class has anticanonical degree one. Ampleness forces its divisor to be reduced and irreducible, and its square \(-1\) and adjunction make it a smooth rational curve. The six are pairwise disjoint by intersection. Thus \(Z=\sum C_l=12J-7\sum E_l\) is effective and \(N=7J-4\sum E_l=(4Z+J)/7\) is nef. It vanishes on all \(C_l\) and is nonnegative on every remaining curve by the effective expression. For \(P-sF\) the restriction to \(T\) is \((3-2s)J-s\sum E_l\). At \(s=4/5\) it is \(N/5\), and each \(C_l\) has intersection \(12-15s\). At \(s=21/26\) it is \(3Z/26\), and \(N\) has intersection \(42-52s\). With convexity from \(s=0\), the exact nef threshold on each surface is \(4/5\) and the exact finite-sum effective and closed pseudoeffective thresholds are \(21/26\).

The resulting all-member threefold bound is
\[
              \mathcal L_x(D)+\frac7{234}a(D)\ge0
                     \qquad(D\in\overline{\mathrm{Eff}}(R)).               \tag{1}
\]
Indeed summing \(N\cdot D|_T\) over the 27 marked supports gives a nonnegative functional on each effective prime excluding the marks themselves. The restriction is computed in the smooth neighborhood of each \(T\), or on the common blowup used in R010. Its value on each mark is \(42\), and its value on \(F\) is \(1404\). For example \(N=4(-K_T)-J\); the old sum of anticanonical tests takes values 12 and 378, and the summed \(J\) term takes values 6 and 108, respectively, by the R010 intersection calculation. The marks span the 19-dimensional kernel of \(\mathcal L_x\). Division by 1404 now proves (1), including real limits. This is a necessary threefold inequality. The exact central surface thresholds do not give the threefold thresholds.

## Marked components of the candidate system

On each opposite mark \(T\), \(H|_T=-K_T\). This follows from \(L|_T=J\) and \(F|_T=2J+\sum E_l\). Smoothness is only needed in the known neighborhood of the union of these supports. Any section on \(R\) has a strict effective divisor on the opposite small model, and its restrictions there use the same divisorial section as in codimension one.

No divisor of class \(H\) contains three marks counted with multiplicity: after subtracting them the left side of (1) would be \(-1+33\cdot7/234<0\). In fact no divisor of class \(H\) contains two marks counted with multiplicity. For every pair \(S_i,S_j\) of marks on the opposite model, there exists a third distinct mark \(T\) for which \(S_i|_T,S_j|_T\) are curves of anticanonical degree one. If \(i\ne j\), they have intersection zero or one there. For clarity, this incidence calculation is independent of whether there is any equality map. Below is a reproducible proof.

Before the 18 first flops, distinct colors intersect along an old section pair; three distinct colors have cubic intersection \(|t_3-t_1-t_2|^2/2-1\). A repeated mark and one mark of another color give \(-1\) by the normal class \(-F_Y\). Remaining triples have old product zero. At a first center, then at a second center, subtract the product of the three old divisor degrees there. The 81 known second centers were disjoint from the first centers and from each other, and any additional second center lies away from every mark. Thus all these triples are computed by the ordinary flop formula in a smooth neighborhood of the marks. For a pair meeting \(T\), the anticanonical degree is \(-T^2 S\) by adjunction. The replay evaluates all marked triples from the two lists of centers and the old section degree \(|t-s|^2/2-1\). Every mark meets 14 others with anticanonical degree one. Among the 378 unordered pairs allowing repetition, every pair has at least five witnesses \(T\) satisfying the claimed conditions. For a repeated mark the condition uses only its degree on \(T\). The exact counts are in marked_pencil_checks_015.out. The R009 classification transports these intersection calculations to all independent triples.

Every effective degree-one class on a smooth degree-two del Pezzo surface has a single irreducible reduced representative when it has a representative at all. Its square is \(-1\) by adjunction and Hodge index, so two different divisors of its class would contradict negativity of self-intersection. If an anticanonical divisor contained both curves from a witness \(T\), its remaining effective degree would be zero: it would equal their sum. For distinct curves this would require intersection two, since \((-K_T)\cdot C=1\) and \(C^2=-1\). For two copies of one curve the equality contradicts the same intersection. The distinct-index witnesses have intersection zero or one, which also prevents the two curves from coinciding. If an effective divisor of class \(H\) contained \(S_i,S_j\), restriction at \(T\) would therefore force \(T\) to be a third component, contradicting (1). This proves the multiplicity assertion.

On any \(T\), \(h^0(-K_T)=3\) by surface Riemann–Roch and Kodaira vanishing. The kernel of restriction of \(H^0(R,H)\) there has dimension at most one. Indeed, choose a neighboring \(T'\) whose intersection with \(T\) has anticanonical degree one. Restriction on this kernel to \(T'\) is injective by the two-mark exclusion. Its image vanishes on \(C=T|_{T'}\), so lies in \(H^0(T',-K_{T'}-C)\). This class has anticanonical degree one, giving dimension at most one by the preceding paragraph. It follows that \(0\le n\le4\).

## Computing the full splitting in degrees one through four

The sheaf \(V_k\) is locally free on the smooth curve \(B\): it is torsion-free because \(R\) is integral and dominates \(B\). On a smooth old abelian fiber \(A\) the positive matrix of \(L\) has determinant 27. Riemann–Roch and vanishing for an ample line bundle on an abelian surface give \(\operatorname{rank}V_k=27k^2\) for \(k>0\). The projection formula identifies its sections after twisting by \(t\) with \(H^0(R,kL+tF)\).

For \(0\le t\le k\) the transform of \(kL+tF\) on \(R^+\) is the sum \((k-t)L^++t(L+F)^+\) of nef classes. Both \(L^+\) and \((L+F)^+\) are nef and big: the first gives the second contraction and the second descends from the first contraction, since \(3(L+F)=P+3F\) on \(R\). Strict sections are invariant under the small birational maps. On this smooth \(K\)-trivial Calabi–Yau model the nef big integral sums have no higher cohomology by Kawamata–Viehweg vanishing. In the order \(L^3,L^2F,LF^2,F^3\), the first-model products are \(18,36,18,-18\); its \(c_2\)-degrees are \(72,36\). These follow from R008/R014, including the changes at 18 disjoint ordinary curves with old \(L\)-degree \(-1\) and old \(F\)-degree one. Riemann–Roch gives
\[
 h^0(R,kL+tF)=3k^3+18k^2t+9kt^2-3t^3+6k+3t \quad(0\le t\le k).        \tag{2}
\]
For \(t\ge k\) work on the original smooth model with the nef big class \(k(L+F)+(t-k)F\). Its old ingredients are \(L^3=LF^2=F^3=0\), \(L^2F=54\), \(c_2 L=108\), \(c_2 F=0\), by undoing the same flops. Thus
\[
                     h^0(R,kL+tF)=27k^2t+9k \quad(t\ge k).              \tag{3}
\]
At negative integral \(t\), (1) requires \(t+7k/26\ge0\) for even pseudoeffectivity. For \(k=1,2,3\) there are no sections there; for \(k=4\) only \(t=-1\) remains.

Finally, a vector bundle on \(\mathbb P^1\) splits into line bundles. If \(h(t)=h^0(R,kL+tF)\), the multiplicity of degree \(d\) in this splitting equals \(h(-d)-2h(-d-1)+h(-d-2)\). Substituting (2), (3), and the negative-twist result gives the table. The replay independently checks the second differences, the ranks, and the induced dimensions of sections for every listed possibility. For any smooth old fiber the kernel of restriction of \(H^0(R,4L)\) equals \(H^0(R,4L-F)\) via its defining section, which proves the rank criterion. The R014 condition also requires \(h^0(mH)=m+1\) for every \(m\ge0\) and the marked projective identification. Neither the integer \(n\) nor that identification is determined here. The full original absolute and relative A/B/C statements remain open.
