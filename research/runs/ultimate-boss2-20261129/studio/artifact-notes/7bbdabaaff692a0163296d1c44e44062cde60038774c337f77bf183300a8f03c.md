# Standard boundaries and the remaining absolute canonical core

Author /root, Main R018. Complete candidate for a fresh different-author audit. All varieties are normal integral projective complex varieties. This manuscript concerns the absolute original A/B/C, with the explicitly required intrinsic-Weil correction to B on a nonfactorial source. It does not prove the remaining canonical core, does not remove arbitrary rational coefficients, and does not prove the relative conjecture. Main work adds zero worker rounds.

## 1. Precise reduction and its unpaid hypothesis

Put
\[
 \Phi_{\mathrm{st}}=\{\,1-1/m:m\in\mathbb Z_{\ge1}\,\}.
\]
A standard neutral pair is an effective klt pair \((X,\Delta)\) with coefficients in this set and \(K_X+\Delta\equiv0\). The finite boundary is rational. Actual automorphisms always preserve its individual coefficients. Weak pairs and connected targets have the full original quantifiers: nonextracting birational maps, divisorial as well as small weak targets, normal nonfactorial targets, and connected projective contractions from every weak model.

For \(d\ge0\), let \(\mathsf C_d\) be the following **unpaid** assertion. For every projective \(\mathbb Q\)-factorial canonical variety \(F\) with
\[
 K_F\sim0,\qquad q(F)=0,\qquad \dim F\le d,
 \tag{1.1}
\]
where \(K_F\) is Cartier and the displayed equivalence is actual integral linear equivalence:

1. Its full actual regular numerical group has the original ordinary rational polyhedral domain on the finite-sum effective nef cone.
2. It has finitely many unmarked projective small \(\mathbb Q\)-factorial models.

The nef condition is required for every variety in this class and consequently for each of its small models. Neither condition is supplied in general dimension.

**Theorem 1.** In dimensions at most \(n\), the full absolute A/B/C for all standard neutral pairs, with the intrinsic correction on nonfactorial sources, is equivalent to \(\mathsf C_n\).

Under \(\mathsf C_n\), every weak target and every connected target asserted here also has an ordinary domain on its actual effective Cartier nef cone. The actual boundary-preserving group is used for a weak target and the full regular group for a general contraction target. The conclusions persist through every finite succession of regular coefficient-preserving quotients with their actual quotient boundaries. Such a quotient of a standard pair is again standard.

The implication from the full standard conjecture to \(\mathsf C_n\) is immediate only after keeping the model condition: zero boundary is standard, a small factorial model is a weak model, and the assumed A applies to that model as well. The other implication is proved below. In particular, this theorem does not infer small-model finiteness from a nef domain on one chosen source.

## 2. The existing absolute index-one construction

Numerical-zero abundance gives \(K_X+\Delta\sim_{\mathbb Q}0\). Choose its least positive index \(r\) and compatible canonical divisor, so
\[
                r(K_X+\Delta)=\operatorname{div}(\phi).
 \tag{2.1}
\]
Here \(r(K_X+\Delta)\) is an integral Cartier divisor. The normalization \(Z\) of \(X\) in
\[
                \mathbb C(X)(t),\qquad t^r=\phi
 \tag{2.2}
\]
is the standard cyclic index-one cover. It is connected: a proper degree would, by Kummer theory over a field containing all roots of unity, make \(\phi\) a \(p\)-th power for a prime \(p\mid r\). Equation (2.1) would then make \((r/p)(K_X+\Delta)\) principal, contradicting minimality. When \(r=1\) the cover is the identity and the standard boundary is zero.

This construction is an existing input, rather than a new claim about indices. It is stated in Kollár, *Singularities of the Minimal Model Program*, Corollary 2.51, and used explicitly in Masamura, Proposition 3.1. The latter reference uses Kollár's 2013 book, not the similarly numbered results in Kollár–Mori. [Masamura, arXiv:2312.16077v3, Proposition 3.1](https://arxiv.org/html/2312.16077v3) · [Kollár, 2013](https://doi.org/10.1017/CBO9781139547895) · [Hacon–Xu, Corollary 1.6](https://arxiv.org/pdf/1107.4149)

For completeness the coefficient calculation is exact. If \(\Delta\) has coefficient \(1-1/m\) at a prime \(D\), then \(m\mid r\), and the valuation of \(\phi\) modulo \(r\) is \(r-r/m\). The ramification index of (2.2) there is
\[
          e_D=\frac r{\gcd(r,r-r/m)}=m.
 \tag{2.3}
\]
It is one away from the boundary. Thus the actual Hurwitz boundary upstairs vanishes:
\[
 \pi^*\Delta-\operatorname{Ram}_\pi=0,\qquad
 K_Z=\pi^*(K_X+\Delta)=\operatorname{div}(t).
 \tag{2.4}
\]
The equality of canonical divisors uses compatible differentials; it is not merely a numerical equality. In particular \(K_Z\) is Cartier and actually linearly trivial. Finite discrepancy comparison makes \(Z\) klt. Cartierness of \(K_Z\) makes its exceptional discrepancies integral, so klt implies canonical. The finite cover is projective, and its faithful regular deck group is \(\mu_r\); its actual quotient pair is exactly \((X,\Delta)\). No factoriality of \(Z\) has been assumed.

## 3. Restricting the Albanese argument to Cartier-trivial canonical varieties

Use the marked-source property \(\mathsf S(U,0)\) from Main R015 §3: finitely many unmarked projective small factorial models, and the original actual effective nef assertion on each. The extension of that section to a nonfactorial actual source is essential here. A finite cover of a factorial variety has not been assumed factorial.

We prove that \(\mathsf C_n\) implies \(\mathsf S(U,0)\) for every canonical Cartier-trivial \(U\) of dimension at most \(n\). More generally the same induction gives \(\mathsf S(A\times U,0)\) for every abelian \(A\), without bounding the dimension accumulated in that abelian factor.

If \(q(U)=0\), choose a projective small factorialization \(U'\to U\). It is crepant. The canonical differential whose divisor on \(U\) is zero still has zero divisor on \(U'\), since the marking is small. Therefore \(K_{U'}\sim0\) as an actual Cartier divisor, and \(U'\) is canonical. Klt rational singularities and a common resolution preserve irregularity, so \(q(U')=0\). Every further small factorial model has exactly the same properties. Hence \(\mathsf C_n\) supplies \(\mathsf S(U,0)\).

For a product with an abelian variety, Main R015 §2 applies to this exact \(q=0\) factor. Its section-ring argument proves that every actual small model is an abelian product \(A\times U''\), with \(U''\) a small model of \(U'\). It does not merely split the numerical space. The nef cones and actual effective classes split, and the regular product action contains the product of the two full factor actions. The abelian nef-domain theorem and the factor hypothesis give the product cover and ordinary full-group domain as in that section. Thus \(\mathsf S(A\times U,0)\) holds in the zero-irregularity case. [Prendergast-Smith, Theorem 0.1](https://arxiv.org/pdf/1008.4509)

If \(q(U)>0\), Xu's Albanese presentation used in Main R015 §4 gives a finite étale cover, with its actual finite regular quotient presentation,
\[
                 B\times U_1\longrightarrow U,
       \qquad \dim U_1=\dim U-q(U)<\dim U .
 \tag{3.1}
\]
The pair has zero boundary. Consequently its pulled boundary and the boundary on \(U_1\) are zero as well. The product is canonical and has Cartier trivial canonical divisor. These properties hold on \(U_1\): take a resolution of \(U_1\) and its product with the smooth \(B\) to compare discrepancies. For Cartier triviality, either restrict the canonical product line to \(\{b\}\times U_1\), or use the reflexive product formula and that restriction; a rank-one reflexive sheaf pulled to this product is a trivial line only if the original sheaf is that trivial line. Hence \(K_{U_1}\sim0\) integrally, rather than only numerically or torsion. [Xu, Theorem 4.5](https://arxiv.org/pdf/1611.01804)

Apply induction to the strictly smaller \(U_1\), with the accumulated abelian factor \(A\times B\). Main R015 §3 then descends \(\mathsf S\) through the finite regular quotient in (3.1), including the actual small models and all targets. The original presentation is étale, so its original quotient boundary is zero. The proof does not require that an auxiliary factorialization carry the finite action regularly. Further arbitrary finite quotients are handled by the same \(\mathsf S\)-descent proposition and do not become new induction hypotheses.

This is the dimension induction of Main R015, with its class narrowed explicitly at each recursive use. One cannot simply substitute \(\mathsf C_n\) for that manuscript's \(\mathsf H_n\) without checking (3.1): the verification above ensures that every new factor on which the induction uses a source hypothesis is still canonical with Cartier trivial \(K\) and zero boundary.

Apply this result to the cover \(Z\) of §2. Main R015 §3, for its actual regular deck group, gives the complete original absolute A/B/C on \((X,\Delta)\), all its weak targets and their connected targets, and ordinary target nef domains. It also propagates \(\mathsf S\) downstairs, so successive quotients are allowed without lifting later groups. This proves the forward direction in Theorem 1; the converse was explained in §1.

For the last coefficient assertion, let \(a=1-1/m\) be an upstairs coefficient at a prime with inertia \(e\). Its downstairs actual quotient coefficient is
\[
                         \frac{e-1+a}{e}=1-\frac1{em}.
 \tag{3.2}
\]
It is standard, including \(m=1\) for a prime with zero upstairs coefficient.

## 4. A branched-cover high-irregularity consequence

The quasi-étale hypothesis in Main R015 Theorem B can be replaced here by the specified **log-crepant zero-boundary** cover. This does not assert that augmented irregularity of the underlying variety is preserved by a branched cover.

**Theorem 2.** Let \((X,\Delta)\) be a projective effective klt neutral \(n\)-fold. Suppose there is a finite connected surjective morphism \(\pi:Z\to X\) whose Hurwitz boundary upstairs is zero,
\[
                        \pi^*\Delta=\operatorname{Ram}_\pi,
 \tag{4.1}
\]
and \(q(Z)\ge n-2\). Then the full original absolute A/B/C hold in the original Cartier space. In fact \(X\) is \(\mathbb Q\)-factorial, its closed movable and nef cones agree, and every projective nonextracting birational map from \(X\) is a morphism. The same statements hold through every finite regular quotient tower with the actual boundaries.

Condition (4.1) is part of the hypothesis; the much weaker relation \(K_Z\sim_{\mathbb Q}\pi^*(K_X+\Delta)\) alone is not substituted for it.

First (4.1) implies that every downstairs coefficient is standard. At every prime \(E\) over \(D\),
\[
                     e(E/D)\operatorname{coeff}_D\Delta=e(E/D)-1 .
 \tag{4.2}
\]
In particular all inertia indices above a given \(D\) are the same integer, and there is no codimension-one ramification outside the boundary. The finite discrepancy formula gives an effective zero-boundary klt neutral pair \(Z\).

Let \(\widehat Z\) be the normalization in the finite Galois closure of \(\mathbb C(Z)/\mathbb C(X)\). Equation (4.1) still holds for \(\widehat Z\to X\). Indeed, at a prime of \(X\), pass to the strict henselization of its characteristic-zero discrete valuation ring. Every conjugate extension has the same tame inertia index \(m\) from (4.2). Over this strictly henselian trait the totally tamely ramified extension of degree \(m\) is unique inside a fixed separable closure. Taking their compositum therefore retains index \(m\); when \(m=1\) it is unramified. The downstairs ramification coefficient is unchanged. Higher-codimension branch behavior is handled by the finite discrepancy formula, not by declaring the whole cover étale.

The trace splitting for the finite normal map \(\widehat Z\to Z\), as in Main R015 §5, injects \(H^1(Z,\mathcal O_Z)\) into \(H^1(\widehat Z,\mathcal O_{\widehat Z})\). Normality makes the field trace of an integral local function regular, and division by the positive degree splits the unit. No flatness is required. Thus
\[
                         q(\widehat Z)\ge q(Z)\ge n-2.
 \tag{4.3}
\]
The direct high-irregularity case in Main R015 §5 applies to \((\widehat Z,0)\). It is \(\mathbb Q\)-factorial, has equal closed movable and nef cones, has its actual effective nef domain, and all its nonextracting maps are morphisms. Take its actual finite regular deck quotient. The local Cartier norm descends factoriality over \(\mathbb Q\); finite pullback identifies the nef and closed movable cones with the invariant slices; Main R015's actual finite-group descent gives the original effective domain. Its section-ring observation makes every downstairs nonextracting map morphic and proves all C, including divisorial and nonfactorial weak targets and their connected contractions. Subsequent regular quotients preserve these established properties by the same argument, regardless of later lifting. This proves Theorem 2.

For a standard pair the cover in §2 always exists, but its irregularity need not be large. When that particular cover, or another cover satisfying (4.1), has the bound in Theorem 2, the conclusion is unconditional relative to the checked low-dimensional and Albanese inputs. The condition is not inferred for a general pair. No degree bound on this cover is needed or claimed.

## 5. The coefficient obstruction and the open core

For any finite map from a zero-boundary variety, an actual crepant quotient boundary has coefficient \((e-1)/e\) at a prime. Thus a nonstandard rational coefficient cannot be removed by such an exact finite cover. This elementary obstruction is independent of whether the upstairs variety is factorial, whether the extension is cyclic or Galois, and whether its degree is bounded. Passing to a larger finite extension does not change the required equation \(a=1-1/e\).

Main R014's rational approximation preserves the actual groups and all original weak targets, but it does not put all resulting rational coefficients in \(\Phi_{\mathrm{st}}\). Theorem 1 therefore is not a reduction of the entire real-boundary mission to (1.1). Nor does it supply either clause of \(\mathsf C_n\) when \(n\) is general. The absolute \(q=0\) Cartier-trivial canonical cone and model problems, the nonstandard rational-boundary problem, and the full prescribed-base relative problem remain unpaid.

Dependencies are the exact frozen Main R015 all-model argument, Main R013 intrinsic finite quotient descent, Main R014 coefficient comparison, I002 intrinsic-Weil identification, and the cited primary theorems. This candidate must be checked at its complete byte version by a different author. The unrestricted original A/B/C remain **OPEN**.
