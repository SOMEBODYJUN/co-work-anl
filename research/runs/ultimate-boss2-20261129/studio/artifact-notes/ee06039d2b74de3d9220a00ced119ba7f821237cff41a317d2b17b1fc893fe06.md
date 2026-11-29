# Numerical dimension one and extension from the whole threshold divisor

Main R007 candidate, authored by `/root`, pending a different-author mathematical review. This is a scoped consequence of published extension and numerical-zero theorems, with no claim of priority. The analytic hypothesis below remains unpaid for the original conjecture. All statements are absolute over the complex numbers and use rational divisors; no unrestricted relative or real-boundary conclusion is asserted.

## 1. Statement with its exact metric assumption

Let `(X, Delta)` be a normal projective klt pair with effective rational boundary. Suppose

\[
 L=K_X+\Delta\sim_{\mathbb Q}D\geq0,
 \qquad L\text{ is nef},\qquad\nu(L)=1.
\]

Assume that a positive Cartier multiple of the pullback of `L` to a projective smooth birational model admits a singular Hermitian metric with semipositive curvature current and **zero point Lelong number at every point of the support of the pulled-back effective divisor `D`**.

**Claim.** Then `L` is semiample. The proof does not require the abundance conjecture in lower dimensions, a bound on the multiplicities of `D`, a reduced Du Bois hypothesis on its original support, or a residual cohomology vanishing.

The metric assumption is stronger than the assertion that `L` is nef. In particular the current given by integration over `D` does not meet it. The existence of an effective divisor gives a semipositive singular metric, but gives no vanishing of its Lelong numbers on that divisor.

The two primary inputs are the published Gongyo–Matsumura extension result and Gongyo's numerical-zero theorem for the **whole** semi-log canonical scheme. In the published 2017 numbering the relevant extension statement is Corollary 4.2, the pure case is Corollary 4.4, modification invariance of zero point Lelong numbers is Lemma 4.5, and the singular dlt passage is Claim 5.2. Their general Theorem 5.1 retains a lower-dimensional abundance hypothesis; we do not cite that theorem as unconditional. Instead the numerical-dimension-one calculation below supplies the particular boundary abundance used in its proof. [Gongyo–Matsumura, pp. 495–499](https://numdam.org/item/10.24033/asens.2325.pdf) · [Gongyo, Theorem 1.5](https://www.ms.u-tokyo.ac.jp/~gongyo/papers/abundance_sub6.pdf).

## 2. Every component of the effective null divisor is numerically null

We use the following elementary consequence of nefness. Let `V` be a projective normal variety of dimension at least two, `M` a nef rational Cartier divisor with numerical dimension one, and `E` an effective rational divisor rationally linearly equivalent to a positive multiple of `M`. For an ample `H`,

\[
 0=M\cdot E\cdot H^{\dim V-2}
   =\sum_P e_P\,M\cdot P\cdot H^{\dim V-2}.
\]

Every summand is nonnegative: restrict `M` to the normalization of the prime `P` and use its nefness. All coefficients `e_P` are positive, so each summand vanishes. A nef divisor with zero degree against an ample class to the complementary power is numerically trivial. Here is a direct projective argument valid also for the normalizations. On a projective variety of dimension `d>=2`, an arbitrary integral curve is a component of a proper intersection of `d-1` sufficiently high multiples of a given ample divisor: take general sections of its ideal sheaf after it is globally generated. The resulting intersection cycle is effective and contains that curve with positive multiplicity. If its intersection with a nef divisor is zero, the degree on the chosen curve is zero. Apply this to every curve. For `d=1` the conclusion is the degree condition itself. It follows that

\[
                       M|_{P^\nu}\equiv0
                       \quad(P\subset\operatorname{Supp}E).
\tag{1}
\]

In dimension one the main claim is immediate from positive degree. We henceforth work in dimension at least two.

## 3. Threshold adjunction pays the entire boundary

It suffices to exclude `kappa(L)=0`. Indeed effectivity gives nonnegative Kodaira dimension, and nefness gives `kappa(L) <= nu(L)=1`. Once the Kodaira dimension is one, `L` is nef and abundant. The established nef-and-log-abundant theorem applies to the original klt pair: it has no log canonical centres on which an extra abundance condition could be required. Thus it is semiample. [Fujino–Gongyo, Theorem 1.4 / Theorem 4.2](https://www.ms.u-tokyo.ac.jp/~gongyo/papers/fg-abundance14.pdf).

Suppose for a contradiction that `kappa(L)=0`. In particular `D` is nonzero, since its numerical class has dimension one. Put

\[
                 t=\operatorname{lct}(X,\Delta;D)>0.
\]

The threshold is finite and rational, as is seen on a log resolution; positive multiplicities of `D` give at least one finite threshold. The pair `(X, Delta+tD)` is log canonical and not klt. A projective crepant dlt modification gives

\[
 \pi:(Y,S+B)\longrightarrow(X,\Delta+tD),\qquad
 K_Y+S+B=\pi^*(K_X+\Delta+tD)
       \sim_{\mathbb Q}(1+t)\pi^*D,
\tag{2}
\]

with `Y` normal and Q-factorial, `S=floor(S+B)` nonzero, and `(Y,S+B)` dlt. This modification is the unconditional dlt blow-up, not an assumed good minimal model. Every prime component of `S` maps to a log canonical centre of the threshold pair. Since the initial pair was klt, its centre lies in `Supp D`; its order on the pullback of `D` is therefore positive. Consequently

\[
                      S\subset\operatorname{Supp}\pi^*D.
\tag{3}
\]

The nef divisor `pi*L` still has numerical dimension one. Apply (1) to the positive effective divisor `pi*D`. Thus its restriction is numerically trivial on every component of `S`. Adjunction on the entire reduced floor gives a projective semi-log canonical pair

\[
  (S,B_S),\qquad
  K_S+B_S=(K_Y+S+B)|_S\equiv0.
\]

Gongyo's slc numerical-zero theorem yields

\[
                         K_S+B_S\sim_{\mathbb Q}0.
\tag{4}
\]

This statement is on the whole scheme, including its conductor identifications. Applying numerical-zero abundance only to the normalization components and omitting their gluing would not justify (4). If `S` is disconnected, choose a common multiple for its finitely many connected components. For sufficiently divisible `m`, (4) supplies a section of `m(K_S+B_S)` which is nonzero, and indeed nonvanishing, on each component.

## 4. Extension on a smooth model and the contradiction

Here the metric assumption is used. The supplied smooth metric model need not already be an adapted resolution of the dlt pair. To compare smooth models, take a common smooth resolution. Pull the metric up from its supplied model. A semipositive metric on the pullback of a line bundle by a smooth-target modification descends: in a local frame its plurisubharmonic weight, transported away from the exceptional image, is locally bounded above by properness, so its upper semicontinuous extension is plurisubharmonic. Its pullback agrees almost everywhere with the original weight, hence everywhere as a plurisubharmonic function. The weights glue by the original transition functions. Lemma 4.5 of Gongyo–Matsumura then transfers zero point Lelong numbers in both directions across the two smooth modifications, on the entire inverse image of any specified subset of `X`. In particular it transfers the hypothesis over `Supp D`.

Choose a log resolution `f:Z -> Y` which is isomorphic over the generic point of every lc centre of the dlt pair, and transfer the metric to it by that argument. As in their Claim 5.2, it has

\[
 K_Z+S_Z+B_Z=f^*(K_Y+S+B)+E,
\tag{5}
\]

where `S_Z` is the strict transform of `S`, `B_Z` has coefficients in `[0,1)`, `E` is effective and exceptional, all supports have simple normal crossings, and no two of `S_Z`, `B_Z`, `E` share a component. No exceptional discrepancy is minus one for this chosen resolution. The comparison through a common smooth model was used to transport the metric; that common model need not itself have this discrepancy property. This separates the two choices and does not assume that the original `D` was reduced or log canonical.

Set `F=(1+t)f*pi*D`. It is effective, and its rational line bundle has the scaled pullback metric. This metric has semipositive curvature and zero point Lelong numbers on `S_Z` by (3) and the hypothesis. Equation (5) has the form required in Corollary 4.2,

\[
                    K_Z+S_Z+B_Z\sim_{\mathbb Q}F+E.
\]

The theorem extends the product of the pullback of the section in (4) with the canonical section of `mE` from `S_Z` to a section of `m(K_Z+S_Z+B_Z)`. It applies to the full reduced `S_Z`. We are using the corollary with `E` retained, not asserting that the original adjoint itself acquires a smooth metric or that all exceptional discrepancies disappear.

Multiplication by that exceptional section identifies the global sections of `m(K_Y+S+B)` with those of `m(K_Z+S_Z+B_Z)`. The corresponding map on the floor is injective; it is the restriction map used in Claim 5.2, with the connectedness/structure-sheaf identification there. Hence the extended section descends to a section on `Y` whose restriction to `S` is the original nonzero section. This is precisely the surjectivity part of that claim and requires no abundance theorem.

But (2) and `kappa(L)=0` imply that every sufficiently divisible global section on `Y` is a scalar multiple of the section of `m(1+t)pi*D`. By (3) that section vanishes on all of `S`. The same restriction map is therefore zero. This contradicts the nonzero section from (4). Thus `kappa(L)=1`, and the klt nef-and-abundant theorem completes the proof of the claim.

The comparison with the published general proof is exact: the preliminary reduction to Kodaira dimension zero is unnecessary here because the only other allowed dimension is one, and the final invocation of abundance for arbitrary boundary restrictions is replaced by the numerical-zero theorem (4). The intervening extension proof is unchanged.

## 5. A localized obstruction on a smooth Calabi–Yau source

There is a useful more local formulation. Suppose `X` is smooth projective, `K_X ~Q 0`, and `W` is a nonzero effective rational Cartier divisor with `W` nef, `nu(W)=1` and `kappa(W)=0`. Put `c=lct(X,0;W)` and

\[
                   T=\operatorname{Nklt}(X,cW).
\]

Then **every** semipositive singular Hermitian metric on **every** positive Cartier multiple of `W` has positive point Lelong number at some point of `T`.

To prove this, suppose one such metric had zero Lelong number at every point of `T`. Take a small rational `epsilon>0` with `(X,epsilon W)` klt. Its adjoint is rationally linearly equivalent to `epsilon W`, and scaling the given metric supplies the corresponding metric. At its threshold the pair is `(X,cW)`. The dlt floor maps into `T`. Lemma 4.5 therefore makes the pulled-back metric zero in Lelong number along the whole floor on the adapted resolution. Corollary 4.2 only needs vanishing there; it does not require vanishing along the other parts of `W`. The numerical-zero adjunction and contradiction of §§3–4 consequently apply, contradicting rigidity.

For a smooth source with SNC support `W=sum m_i P_i`, write `M=max m_i`. Then `c=1/M` and `T` is the union of the components with multiplicity `M`, including their intersections. The obstruction is thus located on this maximal-weight union. This does not assert a positive **generic divisorial** Lelong number: the forced point may lie in higher codimension. Nor does it provide a uniform positive lower bound independent of the metric. A hypothetical rigid divisor can satisfy the conclusion of this obstruction without being ruled out.

## 6. Relationship to the residual criterion and the outstanding problem

The weighted residual method in the B006 line pays movement by finite normal order and coherent cohomology on a covered nonreduced residual. The criterion here instead pays extension on a crepant dlt threshold model by a semipositive metric with the indicated pointwise Lelong vanishing. Neither set of hypotheses is asserted automatic. In particular one must not replace zero point Lelong numbers by numerical nefness, by the existence of approximating metrics with curvature bounded below by a small negative form, or by a divisor's actual effectivity.

Koike's recent smooth compact Kähler theorem supplies a different description under a stronger metric assumption: an effective nef divisor of numerical dimension one is smoothly Hermitian semipositive exactly when its line is unitary flat near the whole support. With finite order on the reduced support, smooth semipositivity gives a multiple which is a fibre. This statement does not construct the required metric on an arbitrary Calabi–Yau divisor, and its Calabi–Yau Corollary 5.3 concerns Levi-flat hypersurfaces rather than unconditional semiampleness. [Koike, Theorems 1.1–1.2 and Corollary 5.3, v1](https://arxiv.org/html/2511.13903v1).

The new precise outstanding analytic question is whether the hypothetical rigid numerical-dimension-one branch in the original problem admits a semipositive metric with zero Lelong numbers at all points over its threshold non-klt locus. Proving this would exclude that branch; this manuscript does not prove it. Arbitrary numerical dimensions, all actual real cone domains, prescribed-base group actions and both unmarked finiteness conclusions remain outside this scoped implication. Original A/B/C remain OPEN.
