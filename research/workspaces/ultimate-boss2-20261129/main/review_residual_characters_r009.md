# Nonauthor audit of weighted residual character lifting

**Approve** the exact scope of MKC-B2-WEIGHTED-RESIDUAL-CHARACTER-LIFTING-R008-V1, revision f16eabde35c6d5faac8b12033a136a8a1fd04d1ffad84e7d04d72977be8ad32c, raw freeze SHA-256 1ab972211c8988bbad70a9d2084d6ad32142106f16665ce962701b4b98fa5b34. The exact manuscript is e54cf67afaa45b4c391654c90a6b4446806d8a916662b6d9d7dbf1dedcb1cd44. Reviewer /root is an informed nonauthor, distinct from /root/boss2_ideas_r008. Evidence is internal-independent.

The conclusion is a generated two-section subsystem of the actual line bundle of \(rW\). It retains the normal connected projective Gorenstein ambient variety, its trivial dualizing line and vanishing first coherent cohomology, the connected reduced Du Bois Cartier support, finite exact normal order, actual residual torsion, and the characterwise cohomology assumption on the full covered residual. These are not inferred for every original Calabi–Yau pair.

## Residual triviality and the initial lift

I checked the theorem against the whole B006 arbitrary-residual and two-multiplicity arguments, and A005 normal-order proof. The weakening is substantive: the invariant part of the covered residual's first cohomology need not vanish. A residual normal condition is retained separately; it has not been deduced from that weaker vanishing.

For proper reduced connected \(R\), a nonzero section of a torsion line has a nonzero constant power and therefore trivializes the line. This proves connectedness of the intrinsic cover at the exact order. Every component of the reduction of a proper nilpotent thickening has only constant global functions. Their tuples lift, since the open-and-closed decomposition also lifts. The units exact sequence and the finite logarithm therefore identify the Picard kernel with the additive group of \(H^1\) of the nilradical; it is torsion-free. Applied to \(A'\), the assumed trivial \(r\)-th power and trivial reduction of \(\Lambda_1|_{A'}\) imply its actual triviality. Conversely the norm gives the residual \(r\)-th-power condition. This uses the entire scheme \(A'\).

Finite étale covers, their morphisms and deck actions lift over nilpotent immersions. The compatible \(S_j\) exist without extending the cover to \(X\). [Stacks, Lemma 58.8.3](https://stacks.math.columbia.edu/tag/0BTT)

For the initial lift, the Cartier-factor ideal is \((h)/(hg)\), even when the factors share primes. The constant-sheaf comparison on the proper Du Bois cover factors through the structure sheaf of its weighted thickening because the underlying analytic spaces agree. The top cohomology injection dualizes on the proper Gorenstein schemes. Evaluation at \(h\), keeping its transition unit, identifies the dual map with ordinary restriction of the adjunction line to \(A'\). No duality for a non-Cohen–Macaulay scheme is assumed. The comparison is the proper global map in Kollár–Kovács Remark 1.9, not its non-surjective top local analogue. [Primary text, Remark 1.9](https://www.cambridge.org/core/journals/moduli/article/ksb-stability-is-automatic-in-codimension-boldsymbolgeq-3/2F73E325219D856B838F0F794A856B2B)

The lift of a residual generator is nonzero on the reduction somewhere. Relative to the tautological generator it is a constant on connected \(S\), hence nonzero everywhere, and Nakayama gives a generator on \(S_1\). Taking its \(\chi\)-component preserves that reduced value. This projection is legitimate in characteristic zero. The further claim that \(A'\) is connected follows: otherwise a residual section supported on one connected component would lift to a constant on \(S\) having both zero and nonzero values.

## Tracking the characters in duality

The pulled-back ambient trivial dualizing line has its canonical trivial deck action. Adjunction is equivariant, and after choosing the generator of \(\Lambda_1\),

\[
 I=\mathcal O_{A'}(-R)=\omega_{A'}\otimes\mathbf C_{\chi^{-1}}.
\]

For \(1\le j<r\), the required weight is \(\lambda_j=\chi^{-(j+1)}\). Twisting and then dualizing gives

\[
 H^{d-1}(I)_{\lambda_j}
 =H^{d-1}(\omega_{A'})_{\chi^{-j}}
 =H^1(\mathcal O_{A'})_{\chi^j}^{\vee}=0.
\]

The trace pairing is invariant, so the inverse weight in the last equality is necessary and correct. Restriction from \(S_1\) to \(S\) in degree \(d-1\) is injective in exactly \(\lambda_j\). Its composite with the equivariant topological comparison is surjective. Thus comparison onto \(S_1\) is surjective in that weight; factorization through \(S_{j+1}\) kills the corresponding coboundary. Top duality gives restriction of sections of weight \(\chi^{j+1}\), the weight of the required power of the previous generator. At \(j=r-1\) the output is invariant, but the vanished input was \(\chi^{r-1}\), still nontrivial. The invariant \(H^1\) was never discarded.

Lifting a generator of \(\Lambda_j^{j+1}\) trivializes \(\Lambda_{j+1}^{j+1}\) by Nakayama. Torsion-freeness of the Picard kernel trivializes \(\Lambda_{j+1}\); its \(\chi\)-projection fixes the next equivariant generator. Norm at \(j=r\) trivializes \(\mathcal O_{rW}(rW)\). Its generator lifts by the assumed \(H^1(X,\mathcal O_X)=0\). This section generates on \(W\), the canonical one generates off \(W\), and their restrictions give independence. When \(r=1\) there are no later character steps; the initial lift and norm suffice.

## The projective example

I checked the Kummer construction in coordinates. The point \(a=(1+i)/2\) is nonzero two-torsion and \(ia=a\) modulo the lattice. The stated maps descend to commuting involutions and preserve the two-form. The fibre multiplicities \(2,1,1,1,1\) follow from the local \(A_1\) quotient equation and resolution, and agree with the known product example. [Sawon, §2.2](https://arxiv.org/pdf/1406.1233)

The action on the even-dimensional abelian factor makes every element preserve the total volume and makes the chosen base-point stabilizer free on the total fibre. A finite-order volume-preserving automorphism has no fixed divisor: linearization at a generic fixed-divisor point would force its entire derivative to be the identity. Thus the quotient has klt quotient singularities and trivial canonical reflexive line; Cohen–Macaulayness makes it Gorenstein. Invariants of \(H^1\) vanish because the second generator acts by minus one there. A neighbourhood of the two selected fibres has an étale quotient, so both the descended weighted fibre and its reduction are Cartier, with \(2W=f^*p\). This is a local Cartier check at the support; away from it the equation is a unit.

The connected reduced cover of that fibre is the intrinsic order-two torsor. The normal character is minus one from the tangent action on the base. A downstairs generator would pull back to a nonzero invariant generator, whereas all functions on the connected proper cover are constants; hence the order is exactly two. The covered residual is \(\mathbf P^1\times T\) with its asserted scheme structure. Its entire \(H^1\) is invariant under the translation. Residual torsion follows from \(2W=f^*p\). Connected fibres give \(h^0(2W)=2\). Two independent sections of \(W\) would have three independent quadratic monomials, contradicting this dimension. Thus two is the first moving order. The positive irregularity of the quasi-étale cover remains explicit; this is not a rigid augmented-irregularity-zero example.

All eleven ordered references have been read or checked at their exact identities, and the source manuscript equals its frozen snapshot. Both conditions on the full residual remain sufficient conditions. This approval supplies no ordinary cone domain, no general fibration-orbit finiteness and no closure of original A/B/C. Main's audit and binding count as zero worker rounds.
