# Additional checks used in the comparison

## A, Proposition 6(b): a quantitative conversion

The public publisher text gives τ = 2σ/(1−σ), for
σ = σ₁σ₂/(σ₁+σ₂) < 1/2. Let F = −I/2 on R, take σ₁=1/2
for F and σ₂=2 for its inverse. Then σ=2/5 and the printed formula gives
τ=4/3. The graph points (1,−1/2) and (0,0) would have to satisfy

\[
-\frac12\ge-\frac43\left|1-\frac12\right|^2=-\frac13,
\]

which is false. In fact τ≥2 is necessary for this example. Applying the stated
characterization with σ≤τ/(1+2τ) instead gives the sufficient conversion
τ≥σ/(1−2σ)=2. This concerns an ancillary quantitative implication, not a
counterexample to the main PPA distance-contraction mechanism.

## B, preprint Lemma 4.1: an endpoint assumption

This check is ONLY about arXiv:2406.13207v1, not the inaccessible final journal
version. Page3 defines admissibility by β(0)=0 and β(t)→0 ⇒ t→0.
It does not require the reverse implication t→0 ⇒ β(t)→0. The original PDF
page was visually inspected to check this direction of implication.

Let f(x)=x² on R, β(0)=0 and β(t)=1 for t>0. Put

\[
x^k=1+\frac1{k+1},\qquad
e_k=\frac1{(k+1)(k+2)},\qquad b=3,
\qquad w^{k+1}=2x^{k+1}.
\]

Then β is admissible under the printed definition. The objective is decreasing,
the step is exactly e_k→0, and
\(\lvert w^{k+1}\rvert=2+2/(k+2)\le3=b\beta(e_k)\).
Continuity and bounded sublevels hold. Thus the printed H0–H3 and boundedness
assumptions of Lemma4.1 are met, yet the sole accumulation point is1 and is
not stationary. Adding continuity/right-limit zero of β at zero fixes this
part of the lemma. The power functions in the main Newton applications already
have that property, so this example does not invalidate those model-specific
results. The comparative review does not claim to know whether the 2026 journal
version has already corrected it.

## C, existing checks retained

The preceding assessment's explicit counterexamples to the nonmonotone
BΦ series criterion (Theorem5.4) and the missing zero-distance hypothesis in
Theorem5.2 remain applicable to the unchanged source. All three fresh readers
independently identified these issues. They do not refute the linear theorem
with its explicit stationarity assumption, or the limiting convex projection
argument. See the previous report and the independent comparative reviews for
full constructions.

## Reading standard

These are ordinary mathematical counterexamples, not machine-checked formal
proofs. No paper is declared fully verified because several central arguments
were reconstructed. A corrected auxiliary statement can preserve a valuable
contribution. The same distinction is applied to all three sources.
