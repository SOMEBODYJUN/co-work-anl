# Terminal isolated rational curves and the limits of the LCI deformation bound

**Exact publication of an independently reviewed source.** The entire separately approved root construction including section6a, for every dimension at least four. It disproves a smooth/LCI deformation inequality on general terminal Gorenstein targets, including projective K-linearly-trivial sources. No pure-field-norm example or Morrison–Kawamata counterexample is claimed. The complete historical manuscript follows; its original candidate wording is preserved as provenance. This editorial notice adds no mathematical claim.

---

# Isolated rational curves on projective terminal log Calabi–Yau pairs in every dimension at least four

**Boss3 Main, 30 November 2026. Author: `/root`. Candidate construction pending nonauthor mathematical review.** This note tests the proposed extension of a smooth rational-curve deformation argument to singular varieties. It constructs actual projective pairs, rather than only a local numerical configuration. It is not a counterexample to the Morrison–Kawamata conjecture and is not an example with the pure field-norm intersection form. The latter remains an additional, highly restrictive hypothesis in A27.

## 1. Statement and scope

For every integer n >= 4, there is a normal complex projective Q-factorial n-fold X with the following properties.

1. X has exactly one singular point. It is terminal and Gorenstein, of cyclic quotient type 1/(n−2)(1,−1,...,−1), with n−1 copies of −1. In particular the singular locus contains no rational curve.
2. There is a projective elementary small birational contraction f:X→W whose reduced exceptional locus is one curve C≅P¹. The morphism is an isomorphism away from C, and K_X·C=0. The source curve meets X_reg.
3. An effective rational boundary Δ can be chosen disjoint from C so that (X,Δ) is klt and K_X+Δ∼_Q0.
4. If ν:P¹→C⊂X is the degree-one parametrization, then the local dimension of Hom(P¹,X) at ν is exactly 3. Thus the smooth/LCI lower bound n−K_X·C would be false here.
5. The other side of the actual projective crepant flop is the smooth projective bundle of lines
   Y=P_{P^{n−2}}(O⊕O(−1)⊕O(−(n−2))).
   Its exceptional locus is the zero section P^{n−2}, of codimension two.
6. A connected double cover of this construction gives a second projective Q-factorial terminal Gorenstein family with K linearly trivial and zero boundary. It has two isolated singular points and two isolated rational curves with the same local Hom dimension three. The other small model is smooth.

The construction excludes a proposed general inference from isolated terminal, Gorenstein, or klt singularities to the smooth deformation bound. It preserves the distinction between an isolated curve in the whole projective variety and an isolated curve within one contraction. Our C is locally isolated in the space of image curves. No assertion that X has no other complete curves globally is made.

The familiar bound for LCI targets whose image meets the smooth locus is stated precisely in Chen–Tseng, *Cone theorem via Deligne–Mumford stacks*, [Lemma 4.1](https://arxiv.org/pdf/math/0505043). We use that theorem only after giving the explicit construction and dimension computation. The torus quotient and contraction calculations below are given directly; standard toric quotient language can be found in Cox–Little–Schenck, *Toric Varieties*, Chapters 5, 8, 11 and 14 ([authors' contents page](https://dacox.people.amherst.edu/toric.html)).

## 2. Two projective quotients with specified charts

Put a=n−2, so a>=2. Use coordinates

    t, u, v, y_0,...,y_a

on A^{a+4}, and let T=(G_m)^2 act by

    (λ,μ)·(t,u,v,y)=(λt, λμu, λμ^a v, μ^(−1)y).

The character weights are

| Coordinates | Weight in Z² |
|---|---|
| t | (1,0) |
| u | (1,1) |
| v | (1,a) |
| each y_i | (0,−1) |

For an integral character θ, the quotient is the Proj of the ring whose kth graded piece consists of semi-invariant polynomials of character kθ. This ring is a finitely generated normal monomial ring: its exponent vectors are the lattice points of a rational polyhedral cone, and the semigroup is saturated in its group. Finiteness follows from the usual rational-cone semigroup argument. The degree-zero part is C. Indeed a T-invariant monomial first has zero total exponent among t,u,v, and then zero total y exponent. Thus every nonempty quotient under consideration is projective over C, not merely projective over an affine base.

Take θ_+=(2,1), in the chamber strictly between (1,0) and (1,1). Its semistable locus is exactly

    U_+ = {(u,v) != (0,0)} ∩ {t != 0 or y != 0}.

To check this, a monomial of positive character k(2,1) must contain u or v. If all y vanish, a factor t is also required because without it the slope is at least one. Conversely the pairs (t,u), (t,v), (u,y_i), (v,y_i) each span a cone containing (2,1) in its interior. Their nonvanishing loci cover U_+. The character lies on no nonzero weight ray, so all these points are stable; each pair has full rank. Write X=U_+/T for the geometric coarse quotient.

The charts are particularly explicit:

- t and u nonzero: use λ and μ to set both to one. The quotient is A^n.
- t and v nonzero: set t=v=1. The residual group is μ_a, acting on the n remaining coordinates (u,y_0,...,y_a) with weights (1,−1,...,−1).
- u and y_i nonzero, or v and y_i nonzero: the two selected weights have determinant −1. Both coordinates can be set to one uniquely, and the quotient is A^n.

There are 2+2(a+1) charts; exactly one has a nontrivial finite quotient presentation. On that chart every nonidentity group element acts without a nonzero fixed vector, since 1 and −1 are coprime to a. It follows that X is smooth except at the single origin of this chart. The normal charts are finite abelian quotients of smooth affine space. Their cones are simplicial, so X is Q-factorial. This is an actual statement about its Weil divisors, not only its numerical Cartier space.

Take instead θ_-=(1,−1). Its semistable locus is

    U_- = {y != 0} ∩ {(t,u,v) != (0,0)}.

For example, each of (t,y_i), (u,y_i), (v,y_i) spans a cone with θ_- in its interior. The same necessity argument proves the converse. First quotienting the nonzero y tuple by μ identifies the base with P^a. The three remaining fibre coordinates transform as O, O(−1), O(−a), and λ projectivizes their lines. Therefore

    Y=U_-/T=P_{P^a}(O⊕O(−1)⊕O(−a))

is smooth and projective. We always use the convention that P parametrizes one-dimensional subspaces and H is the dual of its tautological subline.

## 3. The common wall and the actual exceptional sets

Let H denote the wall character (1,0). Its section ring is generated in degree one by

    t;  u y_i;  v y_0^{b_0}...y_a^{b_a},  with sum b_i=a.

Every monomial of weight (m,0) factors into these generators: pair each factor u with one y, each factor v with a y-monomial of degree a, and leave the t factors alone. Consequently W=Proj R_H is a normal projective variety with an invertible globally generated O_W(1). Both quotient chambers give projective morphisms

    f:X→W,       g:Y→W.

This can also be seen from the displayed global sections on the chart covers. At any point of X with t≠0 the section t is nonzero; at a point with t=0 both x=(u,v) and y are nonzero, and an indicated monomial is nonzero. The same verification applies to Y. Thus H descends to an actual Cartier globally generated line bundle on both sources and equals the pullback of O_W(1).

The only strictly semistable orbit class on this wall is

    o=[1:0:...:0] in W.

Away from o, a wall-semistable point has (u,v)≠0 and y≠0, and both chamber quotients are the same free geometric quotient. Hence both morphisms are isomorphisms over W\{o}. The reduced exceptional fibres are

    f^−1(o)_red = {t != 0, y=0, (u,v) != 0}/T
                   ≅ P(1,a) ≅ P¹ = C,

    g^−1(o)_red = {t != 0, u=v=0, y != 0}/T
                   ≅ P^a.

The identification P(1,a)≅P¹ is the coarse scheme isomorphism induced by [u:v]↦[u^a:v]. It does not assert that the quotient stack has trivial inertia at [0:1]. That point is precisely the singular point of X.

Both contractions are birational and small: codim_X C=n−1>=3, while codim_Y P^a=2. Proper birationality to normal W gives connected fibres. The relative numerical curve space of f has dimension one, because all its contracted curves are supported on C and an ample divisor has positive degree on C. Thus it is elementary in the actual relative numerical sense. The same is true on Y because all curves in its exceptional P^a have the same numerical direction for ambient divisor restrictions.

On the open set t≠0, W is the affine invariant quotient

    Z=Spec C[u,v,y_0,...,y_a]^{G_m}

for weights (1,a,−1,...,−1). In this open set, f is an isomorphism away from the vertex and has just the reduced exceptional curve C. This affine neighbourhood will control actual deformations of C in §6.

## 4. Terminality, canonical divisors, and crepancy

The only singular chart has quotient type 1/a(1,−1^{a+1}). Its lattice is

    N=Z^n + Z·(1/a)(1,−1,...,−1)

and its cone is the positive orthant. The ray generators are the coordinate basis vectors. The canonical height is m=(1,...,1), which belongs to the dual lattice because its value on the displayed fractional generator is −1. In particular the singularity is Gorenstein.

For j=1,...,a−1, the representative of the jth fractional coset in the half-open unit cube is

    (j/a, 1−j/a,...,1−j/a).

Its height is

    j/a+(a+1)(1−j/a)=a+1−j>=2.

Any nonnegative point in that coset has at least this height. An integral nonnegative lattice point other than zero or a primitive coordinate vector also has height at least two. Therefore the only cone lattice points at height at most one are zero and its ray generators. The toric discrepancy of a new primitive ray w is <m,w>−1, so every exceptional ray has strictly positive discrepancy. A smooth toric refinement gives a resolution with positive discrepancies. This proves terminality; see Cox–Little–Schenck Proposition 11.4.12 for this lattice criterion, with the discrepancy formula proved there. No three-dimensional classification is used.

The sum of the global Cox weights is

    (3, 1+a−(a+1)) = (3,0).

Equivalently, using the invariant canonical volume form on the free chart locus and extending reflexively across codimension two, the anticanonical class is 3H. Since H is Cartier, globally

    K_X ≅ −3H.

One can independently check the sign on the smooth side. For the projective bundle of lines above, with L=π^*O_{P^a}(1),

    K_Y=−3H+π^*(K_{P^a}−c_1(O⊕O(−1)⊕O(−a)))=−3H.

Both K_X and K_Y descend to −3O_W(1). Indeed W\{o} is the common smooth locus, and its canonical line bundle there is −3O_W(1). The canonical rank-one reflexive sheaf on normal W is therefore the extension of this actual line bundle, giving K_W≅−3O_W(1). Thus f and g are crepant. The rational map X⇢Y is a genuine small crepant birational transformation with the relatively ample direction reversed across H. In particular K_X·C=0.

For completeness H is big. On Y, the projective bundle relation and pushforward give

    H(H−L)(H−aL)=0,
    ∫_Y H^n = sum_{j=0}^a a^j > 0.

The same H^n holds on X by the two birational pullbacks from W. For n=4 this number is 7. Thus −K_X is nef and big. The construction is globally projective and has Picard number two; it is not a pure degree-n field-norm source with rho=n.

## 5. An actual klt log Calabi–Yau boundary

Choose m>=2. A general divisor D_W in |O_W(3m)| avoids the single point o and is smooth on W\{o} by Bertini. Its pullback D=f^*D_W is a smooth effective Cartier divisor on X, disjoint from C and from the singular point. Put

    Δ=(1/m)D.

At the only singular point the boundary is absent and X is terminal, hence klt. Everywhere along D the ambient variety and D are smooth and the coefficient is less than one. Elsewhere there is no boundary. Consequently (X,Δ) is klt and

    K_X+Δ ∼_Q −3H+(1/m)(3mH)=0.

The boundary is actual and all its coefficients are retained. Its strict transform on Y gives the same equality. Both projective pairs are therefore legitimate numerical log Calabi–Yau inputs and actual small models of one another. This example does not contradict any of the conjectured cone or model finiteness statements.

## 6. Exact dimension of the curve's morphism space

Let U⊂X be the open neighbourhood t≠0, and let q:U→Z be the projective contraction to the affine variety in §3. Every morphism from a complete integral curve to affine Z is constant. A nonconstant morphism P¹→U must therefore be contained in a fibre of q. All fibres other than the one over the vertex are points. Hence every such morphism has image C.

Let ν:P¹→C⊂U be a degree-one parametrization. Because the source P¹ is proper, Hom(P¹,U) is open in Hom(P¹,X): in a family, meeting X\U is a closed condition on the parameter space after projection from P¹. Take a Cartier ample divisor A on X. In a connected neighbourhood of ν the degree of the pullback of A is constant, equal to A·C>0. Every closed point of this neighbourhood is thus a nonconstant map into C. Its degree onto C must be one, since its A-degree equals A·C. The reduced space of these maps is exactly

    Hom_1(P¹,P¹)=PGL_2,

which has dimension three. A possibly nonreduced thickening does not change its Krull dimension. The closed immersion Hom(P¹,C)→Hom(P¹,U), together with the preceding description of all nearby closed points, shows

    dim_ν Hom(P¹,X)=3.

In contrast n−K_X·C=n>=4. This is an actual failure of the proposed lower bound on the singular source, despite terminal Gorenstein singularities, a zero-dimensional singular locus, an elementary crepant contraction and an actual klt log Calabi–Yau boundary.

The source is not LCI at its one singular point. This already follows from the verified dimension computation and Chen–Tseng Lemma 4.1, since C meets the smooth locus. In dimension four there is a direct local check: the invariant ring C[z_1,...,z_4]^{±1} has ten minimal quadratic generators. Its degree-two relation space in these ten generators has dimension

    dim Sym²(C^10) − dim Sym⁴(C^4)=55−35=20.

There are no linear relations. Thus its ideal in a regular local ring of embedding dimension ten needs at least twenty generators, whereas its codimension is six. It is not a complete intersection. This independently confirms the missing hypothesis without relying on the deformation theorem in the fourfold case.

## 6a. A projective example with globally trivial canonical bundle and zero boundary

The failure persists when the underlying projective variety itself has trivial canonical bundle; no nonzero boundary is needed. This is useful because A27's remaining singular branch also includes Δ=0.

Choose a general B_W∈|O_W(6)| avoiding o, with smooth pullback B_X and B_Y. Let M_W=O_W(3). Form the degree-two cover

    W'=Spec_W(O_W ⊕ M_W^(−1)),

where multiplication of the second summand is defined by the section cutting out B_W. Define X' and Y' by the same construction on X and Y with M_X=3H and M_Y=3H. Because these line bundles and sections are pulled back from W, the covers fit into Cartesian squares with f and g. The branch divisor is nonempty and reduced, so the corresponding quadratic extension of function fields is nontrivial. The covers are connected and integral. They are finite over the projective original varieties, hence projective.

The cover is smooth over a smooth point off the branch or at a smooth branch point. It is étale near the singular point of X because B_X avoids C. Thus X' has precisely the two cyclic quotient singularities lying over that point, with the same local analytic quotient type as before. Quotient singularities are locally Q-factorial and terminal here by the chart computation. Away from those two points X' is smooth. Its canonical sheaf is an actual line bundle. The standard double-cover ramification computation gives

    K_{X'}=π_X^*(K_X+M_X)∼0,
    K_{Y'}=π_Y^*(K_Y+M_Y)∼0.

For clarity this formula is local on the unramified and smooth branch loci: if w²=b, the ramification divisor has line bundle π^*M, and the canonical divisor formula adds that divisor to π^*K. These loci contain all codimension-one points. Extending the equality of rank-one reflexive sheaves gives the displayed global equality on normal X'. This calculation uses no smoothness assertion at its two quotient points. Y' is smooth everywhere, since Y is smooth and its branch divisor is smooth.

On C, H is trivial and the branch section is a nonzero constant in this trivialization. Consequently π_X^−1(C) is a disjoint union C_1⊔C_2 of two copies of P¹. The two points of W' over o have these as their reduced fibres under f':X'→W'. Likewise the other source has two copies of P^a above o. These are actual projective small birational morphisms, obtained by the base changes; they are isomorphisms away from the respective exceptional sets. Normality of W' can be checked locally: away from the branch it is étale over normal W, and near the branch W is smooth. Each pair of sources is related by a crepant small birational map.

The local Hom calculation applies separately to C_1 and C_2. The preimage Z' of the affine chart Z is finite over Z and hence affine. Its contraction has no other positive-dimensional fibres. Any nonconstant complete curve in its source is contained in C_1 or C_2. Around a degree-one parametrization of C_1, take the open set avoiding C_2 and fix the degree of an ample Cartier divisor. All nearby maps again parametrize the same C_1, giving local Hom dimension three. The argument for C_2 is identical. Their canonical degrees vanish, and each meets the smooth locus. Thus the smooth inequality would demand at least n but the actual dimension is three, even for projective terminal Gorenstein varieties with K∼0 and empty boundary.

This cover is a geometric extension of the explicit construction, not an assumption about compactifying an arbitrary local singularity. Neither X' nor Y' is asserted to have a pure field-norm divisor intersection form. We do not assert the relative Picard number of the combined two-fibre base change, since no such assertion is needed for this zero-boundary deformation counterexample.

## 7. Consequence for the current proof programme

A27's surface argument for pure norm sources, if approved, can force elementary exceptional loci to have no surface and hence to consist of isolated curves. This alone does not eliminate those curves on a general klt source. The example above proves that a further geometric input is necessary: even isolated terminal Gorenstein singularities can support an isolated crepant rational curve meeting the smooth locus, and its local deformation dimension can remain three in arbitrarily high dimension. Section 6a gives this failure even with K globally linearly trivial and Δ=0.

The construction pays a falsification obligation, not the remaining global norm obligation. It has Picard number two and no assertion of a field-norm top polynomial. It does not refute the stronger conjectural possibility that a projective pure-norm source excludes these local singular configurations for a different reason. It also does not refute the proved LCI-target deformation statement or the candidate LCI pure-norm theorem. A new argument must use the global geometry or genuinely stronger singularity information; simply replacing “smooth/LCI” by “terminal” in the deformation estimate is invalid.

The companion exact checker verifies the two-dimensional chamber charts, the ages and canonical weights for sample dimensions, the first top-intersection numbers, and the four-dimensional relation count. The unrestricted a>=2 construction and terminality follow from the formulas in the text, not the finite sample. No computer check establishes a mathematical review. The full arbitrary-dimensional absolute and relative Morrison–Kawamata mission remains OPEN.

---

## Exact source and review

Source: [session-20261130-terminal-isolated-curve-flops.md](../../../research/workspaces/ultimate-boss3-20261129-independent/main/session-20261130-terminal-isolated-curve-flops.md), SHA256 `77538ffc703de18d377b789a4508bbdc61e3349b039a439cee67d353fc3aac8b`.

Independent mathematical review: [round028-review-terminal-isolated-curves.md](../../../research/workspaces/ultimate-boss3-20261129-independent/informed-a/round028-review-terminal-isolated-curves.md), SHA256 `d85b23ea52769f238de1c6a4f53746f53190f3b74086eb73ca4ed3e4f985d33f`.
