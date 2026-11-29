# Dispatch 006 — exceptional divisors and the rank-two threefold

Boss1, RUN ultimate-boss1-20261129. The fresh informed-b author was \(\texttt{/root/mkc_flop_r6}\), using the full informed profile, gpt-6.2-astra and max reasoning. The target is the possible geometric realization of the smooth, Picard-rank-two numerical cubic from dispatch 003. This receipt records a new conventional proof submission for independent review.

| Case | Consequence of the hypothetical realization |
| --- | --- |
| Every contraction of \(H\) | The fundamental group is finite, \(K_X\sim0\), \(h^1(\mathcal O_X)=h^2(\mathcal O_X)=0\). The numerical pseudo-automorphism image has order at most two and the automorphism image is trivial. A realization would violate both absolute cone-domain conclusions. |
| Small contraction with \(N\ge7\) | Excluded on all later chambers. On the first flopped model an actual nonbig prime on the pseudoeffective boundary would have cube greater than nine. Directed flops and the geometric classification of primitive exceptional surfaces give a universal upper bound of nine. |
| Small contraction with \(N=6\) | Exactly two marked smooth projective ample chambers. The other ray of the flopped nef cone is necessarily \(H-B\). This nef class has numerical dimension two and no nonzero effective numerical multiple. Its model must have \(c_3=0\) and Hodge numbers \((h^{1,1},h^{2,1})=(2,2)\). |
| Small contraction with \(1\le N\le5\) | A further big wall is required by the earlier paper. Any infinite chain of subsequent small walls has an irrational limiting slope obeying both moment conditions (4) and strict inequality (5). These leave actual realization and the nature of the later walls open. |
| Divisorial contraction | Its exceptional prime is \(-mB\), \(m=1\) or \(2\), and its base curve has genus one. The generically smooth conic case is a smooth ruling, and the generically reducible case forces \(m=1\). |

The calculations with the linear system give an additional construction test. In the small-contraction case the base of the primitive pencil is a Gorenstein complete-intersection curve of arithmetic genus seven with an acyclic half-canonical line bundle of degree six. The full section ring of every integral big nef class on the original \(X\) fails the Hilbert-series test for a positively graded complete intersection.

The proof tracks cubic and Chern changes in the direction of each effective prime's flops. Euler characteristics are computed only on the final exceptional surface. It addresses the generically reducible Type III contractions, including the rational and the elliptic exceptions in Wilson's reduction. Main suggested applying Liu–Svaldi's published Theorem 1.3 directly after the étale pullback. Every prime upstairs has positive intersection with the square of the lifted nef divisor, so the theorem applies with \(r=0\), independently of the cover's Picard number. The geometric inputs and their primary sources are set out in the manuscript.

| Output | SHA-256 |
| --- | --- |
| [Manuscript](cubic_continuation_v1.md) | \(\texttt{cca35d310e6d7196901387877b2e6289be0b5e60e80353235fe25afb2a510822}\) |
| [Exact arithmetic checker](cubic_continuation_checks.py) | \(\texttt{6ce763b6d3c695fd7a7583141bdeb3542c33321be544114c4e6f863aafeb387a}\) |

Both the new checker and the previous five exterior certificates ran successfully with Python 3. The new checker reconstructs the endpoint intersection numbers, universal lower-bound arithmetic, a two-wall sign example, the exact Hilbert numerator as a fourth difference, its three exceptional discriminants, and the curve and generator counts. The geometric arguments require conventional nonauthor review.

| Informed input | SHA-256 |
| --- | --- |
| [Arithmetic source](../informed-a/round003.md) | \(\texttt{eb7a5aee31c0fa1af48805cc32a36846a0eb148d3d0345095ba5bfef781b0d45}\) |
| [Initial review](review_absolute_r3.md) | \(\texttt{15c336a610d592f0ae2e9032c0bde66987335a5afc3d9a66fa2acfecc2c63362}\) |
| [Frozen first-flop proof](flop_cubic_obstruction_v1.md) | \(\texttt{6c337873f1b9d846597b6e75be82942cd0dc8a779c04167861d52d5375c0fe2a}\) |
| [Its checker](flop_rr_certificates.py) | \(\texttt{eb26d7386432dae2df0ab104220d35b9f6d12e5810ec53bafd2ce1987d1fbfe5}\) |
| [Its nonauthor review](review_flop_r4.md) | \(\texttt{52c107d403774bd3a366e36e581443dd6cc203b4b72396c3159139af69f413f2}\) |

The earlier restricted theorem is MKC-CUBIC-FLOP-OBSTRUCTION-V1-REV1, revision \(\texttt{08b1fda77f94d9dcdb33161655ba9d3789c8f6430c9b3eeeff1df8b57832f2d0}\). The new contribution does not rely on an unfinished contemporaneous line. A new nonauthor audit is pending. The divisorial branch, the later walls at one through five and the zero-Euler-characteristic model at six remain unresolved. No realization or counterexample has been produced. The unrestricted parent mission remains **OPEN/PARTIAL**.
