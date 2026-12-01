# A Chern-class bound for directed smooth threefold flops

Boss4, permanent main proof line, round 001, 2026-12-01, RUN
**ultimate-boss4-20261201**. Candidate for independent review. This round
addresses the global movable endpoint in the absolute zero-boundary problem.

## Input and notation

Let \(X\) be a smooth complex projective Calabi–Yau threefold in Wilson's
sense (\(K_X\sim0\) and \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\)
suffices). Identify divisor numerical spaces of marked small modifications by
strict transform. Write \(M\) for the closed movable cone. A divisor
in \(M\) need not have an effective representative or be nef on the current
model. Write \(c_Y(d)=c_2(Y)\cdot d_Y\).

For a primitive nontrivial flopping contraction from a smooth model \(Y\)
onto its wall model, let \(\eta\) denote the old positive primitive
homological curve class modulo torsion and let \(n_d\) be Wilson's
nonnegative integral local deformation counts. The opposite model \(Y'\)
is smooth and projective. With \(b=\sum_{d>0}d n_d\) and
\(a=\sum_{d>0}d^3 n_d\), his wall formulas are
\[
 c_{Y'}(v)-c_Y(v)=2b\,v_Y\cdot\eta,\qquad
 v_{Y'}^3-v_Y^3=-a(v_Y\cdot\eta)^3 .
\]
The sum is finite. It is nonempty for a nontrivial flop. Alternatively
the strict cubic inequality proved by the normalized-graph calculation in
round 002 forces \(a>0\), which gives \(b>0\). These are formulas across an
elementary **small** wall. Divisorial contractions use different formulas.
[Wilson, Proposition 2.1 and equations (2.1.1)–(2.1.2), printed pp. 3–5](https://arxiv.org/pdf/alg-geom/9707008)

## Nonnegativity on the entire closed movable cone

For each smooth marked model \(Y\) reached by such flops,
\[
                     c_Y(v)\ \geq\ 0\quad(v\in M).
\tag{1}
\]
Here is the argument extending Miyaoka's nef inequality to these particular
linear forms on \(M\). First let \(v\) be rational, big and movable in
numerical class. Choose an effective rational representative of a big
rational divisor in this class and make its coefficient sufficiently small
for klt. A threefold MMP for this big adjoint ends with \(v\) nef. A
negative divisorial or fibre-type contraction would supply contracted curves
covering a divisor or the variety. Their common ray has nonnegative
intersection with every movable system: a general point of a swept divisor
lies outside its base locus and a member avoiding that point does not
contain the chosen curve. The inequality is closed in the testing class.
The same argument applies after every small modification since the
movability of a linear system in codimension one is preserved. Thus all
steps are flops, and they are smooth by Wilson. For every step in this
finite sequence \(v_Y\cdot\eta<0\). The change in \(c_Y(v)\) is negative.
On the last model Miyaoka's inequality gives \(c_{\rm last}(v)\ge0\),
so \(c_Y(v)\ge0\) on the starting model. Rational classes in the interior
of \(M\) are dense in \(M\) and are big. Continuity of a single linear
form gives (1). The proof uses a different finite auxiliary MMP for each
rational big input if necessary.
[BCHM, Theorem 1.2 and Corollary 1.4.2](https://arxiv.org/pdf/math/0610203) ·
[Miyaoka, Theorem 1.1](https://doi.org/10.2969/aspm/01010449)

Wilson previously gave (1) explicitly in Remark 1.2 and the bound
\(c_X(v)/2\) for the MMP of a **big** movable integral class in the proof
of Proposition 1.1. The boundary use below combines those results with
the separately constructed next step for a class known only to be in
the closed movable cone. The nonnegativity theorem and the big-class
estimate are prior results.
[Wilson, Proposition 1.1 and Remark 1.2](https://arxiv.org/pdf/1706.01268)

## Summable wall degrees without endpoint nefness

Let \(Y_0=X\dashrightarrow Y_1\dashrightarrow\cdots\) be a sequence of
primitive smooth flops. Suppose a fixed \(v\in M\) is negative on the old
contracted ray of every step. For every finite initial segment, the preceding
identities give
\[
  2\sum_{i=0}^{n-1} b_i\,|v_{Y_i}\cdot\eta_i|
       = c_X(v)-c_{Y_n}(v)\ \le c_X(v).
\tag{2}
\]
The last inequality uses (1) on \(Y_n\), not nefness of \(v\) there. We
obtain an absolutely summable series for a hypothetical infinite segment.
For an integral divisor on a smooth source its strict transforms are
integral Cartier on every smooth model. Every \(|v_{Y_i}\cdot\eta_i|\) is
a positive integer whenever the step is \(v\)-negative, and each \(b_i\)
is a positive integer. Consequently
\[
              n\le\lfloor c_X(v)/2\rfloor .
\tag{3}
\]
For a rational class, first scale to an integral Cartier class. These
bounds do not require Picard rank two or a finite pseudo-automorphism group.
For a rank-two directed chain with walls preceding an outer ray, that ray
is strictly on the new side of each crossed line, so (2) applies to it.

This yields a direct termination argument for a rational movable outer ray
even when no effective representative on the starting model is available.
At every non-nef model choose an ample class \(H\) there and a small positive
rational \(\epsilon\) such that \(v+\epsilon H\) is big, movable in class
and still non-nef. A negative extremal ray for the corresponding effective
big klt adjoint is strictly \(v\)-negative and its contraction is small as
above. Repeating this choice cannot pass (3). The last model carries \(v\)
as a nef numerical class. Numerical effectivity of a nonbig nef class is a
separate input to translate this into an actual effective endpoint.

## Backward incidence and remaining task

The parent is MKC-ULTIMATE, and the rank-two reduction is
[Boss1–3 synthesis, §§4–5](../../../state/rank_two_threefold_cone_synthesis.md).
The earlier [minimum ample degree criterion](../../../state/bounded_polarization_marked_models_and_rank_two_endpoint.md)
assumed rational polyhedrality and supplied no uniform upper bound. Here
the decreasing quantity belongs to a fixed rational divisor while its actual
model varies. An irrational ray has no minimum positive lattice degree in
(2). For an infinite chain its old normalized curve degrees tend to zero.
No hyperbolic pseudo-automorphism or period is produced. The finite-image
irrational endpoint remains the next main problem. The cubic argument in
round 002 treats arbitrary \(\mathbb Q\)-factorial klt threefolds.
