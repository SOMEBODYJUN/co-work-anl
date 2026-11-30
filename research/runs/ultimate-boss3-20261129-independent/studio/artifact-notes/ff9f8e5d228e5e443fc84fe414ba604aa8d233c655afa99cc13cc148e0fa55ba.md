# Finite-index extension of generic boundary automorphisms with horizontal exceptional places

Boss3 Main (/root), 30 November 2026. **Author candidate; not independently reviewed.** The discrepancy-iteration method is already in the reviewed Boss1 abelian-generic proof, credited there to its independent review. The proposed extension here treats the horizontal exceptional places that can occur for a nonzero generic boundary. No novelty claim is made for the general statement. This is a group-extension lemma, not a cone-domain or complete Morrison–Kawamata theorem.

## 1. Proposed theorem

Let f:X→S be a projective surjective morphism with f_*O_X=O_S, where X is a normal Q-factorial complex quasi-projective variety and S is a normal complex quasi-projective variety. Let Delta be an effective real divisor with (X,Delta) klt and K_X+Delta numerically trivial over S. Put K=C(S), F=X_eta, and assume the generic fibre is geometrically integral. Let

    Gamma=Aut_K(F,Delta_eta)

be the group of actual regular generic automorphisms preserving every boundary coefficient. Then the subgroup of Gamma whose induced birational transformations of X extend to coefficient-preserving pseudo-automorphisms over the identity of S has finite index.

More precisely, a finite Gamma-stable set of divisorial valuations can be specified such that the kernel of its permutation action consists of such pseudo-automorphisms. Generic automorphisms preserve all divisorial log discrepancies for a coefficient-pattern-preserving rational replacement of Delta. The same assertion for the original real boundary follows by a finite rational convex decomposition. No statement that every generic automorphism itself extends regularly is made.

This theorem needs no abelian generic-fibre premise. Its application to a generic finite abelian-torsor quotient will also need the separate fact that a generic pseudo-automorphism of that quotient is regular. That is supplied by the absolute one-model argument in the finite-quotient criterion, not by this lemma.

## 2. A rational replacement preserving the actual coefficient pattern

Let D_1,...,D_t be the prime support of Delta. Partition these primes by equality of their original nonzero real coefficients. Work in the finite-dimensional rational coefficient space with a single variable for each such class. The equation K_X+Theta≡_S0 is a system of rational affine linear equations: K_X and the D_i are Q-Cartier, and the numerical relative space has a rational structure. Even if one initially writes all curve degree equations, their row span is finite dimensional and defined over Q. Their solution set is a rational affine subspace containing Delta.

Inside this affine subspace positivity, the inequalities separating the originally different coefficients, and klt on the fixed support hold in an open neighbourhood of Delta. For the klt assertion take one fixed log resolution; the finitely many log-smooth boundary coefficients are affine functions of these variables, and having all of them less than one is an open condition implying klt. Choose a small rational simplex in this neighbourhood whose convex hull contains Delta. Its rational vertices Theta_j are effective klt, have exactly the same coefficient equality pattern and coefficient ordering as Delta, and satisfy K_X+Theta_j≡_S0. If the solution space has dimension zero, its point is rational and use that single vertex.

For each rational vertex, Hacon–Xu Corollary 1.6 gives

    K_X+Theta_j ~_(Q,S) 0.

Its statement covers a projective morphism of semi-log canonical pairs, so the present klt pair is a special case; it does not require projectivity of S. [Hacon–Xu, On finiteness of B-representations and semi-log canonical abundance, Corollary 1.6](https://arxiv.org/pdf/1107.4149v2#page=3).

Fix one vertex Delta_0. A generic automorphism preserving Delta_eta preserves (Delta_0)_eta: generic horizontal prime divisors have unique closures on X, and the rational replacement uses one value for each original coefficient class. Vertical primes disappear generically. Distinct original coefficients retain distinct replacement values, including their distinction from zero; this will be needed in §5.

After choosing an integer r>0 clearing all denominators, there is a Cartier divisor B_S on S and a rational absolute r-pluricanonical form Phi on X with

    div_X(Phi)+r Delta_0=f^*B_S.                       (2.1)

To explain the global assertion, relative rational linear triviality first gives trivializations of a common power of O_X(K_X+Delta_0) over inverse images of a finite base open cover. On overlaps their transition functions are units on X; these descend to units on S because f_*O_X=O_S. They define an invertible sheaf on S whose pullback is that power. Choose a rational section on the integral S, giving its Cartier divisor B_S and the rational form in (2.1). If relative linear equivalence is defined directly by pullbacks, this is already its definition. The use of a Cartier divisor on the base avoids pullback of a non-Cartier Weil representative.

This is the same coefficient and pluriform construction as [Boss1, abelian generic klt cone domains, §1](../../../../archives/morrison-kawamata-cone/state/abelian_generic_klt_cone_domains.md). Here it is applied before imposing any generic abelian hypothesis.

## 3. Discrepancy iteration for every generic regular automorphism

Each g∈Gamma acts on C(X) fixing K, hence gives a birational selfmap of X over S. Choose a rational top differential on the function field K/C. Dividing Phi by its r-th power gives the corresponding relative pluricanonical form on F. Equation (2.1) says its divisor is −r(Delta_0)_eta. Because g is a regular automorphism of this pair, the ratio of the pulled-back relative form and the original form has no zero or pole on the proper normal F. Geometric integrality gives H^0(F,O_F)=K, so the ratio is lambda_g∈K^*. The determinant sequence for field differentials, with the chosen base form fixed by g, yields

    g^*Phi=lambda_g Phi.                              (3.1)

Let v be a divisorial valuation of C(X) with centre on X, normalized by value group Z. For the transported valuation g·v, use the convention (g·v)(a)=v(g^*a). All integer iterates have the same restriction to K. Their centres on S agree and they have centres on X by properness over S. The order of a rational pluricanonical form along a divisorial valuation is computed on a smooth birational model on which that valuation is a prime. From (2.1), log discrepancy has the expression

    A_(X,Delta_0)(v)=1+(ord_v(Phi)−v(f^*B_S))/r.       (3.2)

Local equations of B_S near the fixed base centre can be used in this formula. The form order transforms naturally under the field automorphism, while v(f^*B_S) is unchanged. Since g fixes lambda_g∈K^*, (3.1) and (3.2) give, for every integer n,

    A_(X,Delta_0)(g^n·v)=A_(X,Delta_0)(v)+n v(lambda_g)/r.   (3.3)

All terms on the left are strictly positive by klt. A doubly infinite arithmetic progression bounded below has zero slope. Consequently v(lambda_g)=0 and g preserves A_(X,Delta_0) on every divisorial valuation with centre on X.

The proof applies independently to every rational vertex Theta_j, because g preserves each generic coefficient pattern. Since log discrepancy is affine in the boundary, the rational convex decomposition of Delta proves preservation of A_(X,Delta) as well. This observation does not require the smallness conclusion first. The discrepancy-iteration idea and the importance of both positive and negative iterates are already explicit in [Boss1 §2 and its cited independent review](../../../../archives/morrison-kawamata-cone/state/abelian_generic_klt_cone_domains.md).

## 4. A finite invariant set with horizontal and vertical places

Let E be the set of exceptional divisorial valuations over X with A_(X,Delta_0)≤1. It is finite for a fixed klt pair, including equality. This is the ordinary-discrepancy ≤0 consequence of Kollár–Mori Proposition 2.36(2); Chan et al. explicitly invoke precisely this finite set at the beginning of their proof of Proposition 2.31. Only that finiteness fact is used, not an extraction theorem or a b-divisor conclusion. [Chan et al., The minimal model program for b-log canonical divisors and applications, proof of Proposition 2.31](https://web.maths.unsw.edu.au/~danielch/paper/brauermmp.pdf#page=13).

Write E=E_h union E_v according as the centre dominates S or is vertical.

For v∈E_h, its restriction to the generic fibre is an exceptional divisorial valuation over F. Indeed a codimension at least two centre dominating S still has codimension at least two on the generic fibre, while the corresponding prime on a model dominates S. A regular automorphism of F preserves this property. Thus g·v remains exceptional over F, and its centre on X is again horizontal of codimension at least two. Equation (3.3) gives A(g·v)≤1, so g·v∈E_h. Applying the inverse shows that E_h is a finite Gamma-stable set. Horizontal exceptional places are therefore allowed; their disappearance in the abelian zero-boundary case is not used.

For a vertical valuation v∈E_v, let Z_v be the closure of its centre on S. This is a proper closed irreducible subset and is fixed by every g, since the action is over the identity of S. An image g·v is either another member of E_v with this same base centre, or the valuation of a prime divisor of X whose image in S is Z_v. For each fixed proper Z_v there are only finitely many such prime divisors: each has dimension dim X−1 and is contained in the proper closed subset f^{-1}(Z_v), whose dimension is at most dim X−1. It must therefore be one of that closed subset's finitely many irreducible components. Properness gives the indicated closed image; no flatness or relative equidimensionality is assumed.

Let Z be the finite set of base centres arising from E_v. Let P_Z be all on-model prime valuations whose image on S is a member of Z. This set is finite by the preceding argument. Every on-model prime has log discrepancy at most one because Delta_0 is effective. Therefore

    W=E_h union E_v union P_Z                         (4.1)

is finite and Gamma-stable. To check stability for a member of P_Z, discrepancy preservation makes its image either an exceptional member of E_v or another on-model prime over the same base centre. It cannot become horizontal, and the finite list Z does not change. E_h is already stable separately. The inverse action proves permutation rather than mere inclusion.

In particular Gamma acts on W through a finite permutation group. Its kernel Gamma_0 has finite index (at most |W|!, with the empty case interpreted as one), and fixes every exceptional member of E.

## 5. Smallness and the original real coefficients

Let g∈Gamma_0. Suppose an on-model prime valuation p were transported to an exceptional valuation v over X. Effectivity gives A(p)≤1, so discrepancy preservation gives v∈E. But Gamma_0 fixes E pointwise, so p=g^{-1}·v=v, a contradiction. The same argument for g^{-1} proves that both maps permute all on-model prime valuations.

The valuative criterion for properness over S makes the rational map defined at the generic point of each prime and sends it to the generic point of the transported prime. The inverse has the same property. Restrict the domains of definition so that both compositions are defined; the compositions equal the identity because they do so on the common function field. These open sets contain the generic point of every divisor. Thus g is a pseudo-automorphism over S.

At an on-model prime p, A_(X,Delta_0)(p)=1−coeff_p(Delta_0). Since all these discrepancies are preserved, g preserves the coefficients of Delta_0. By construction, replacement coefficients are distinct exactly when the original positive real coefficients are distinct, and zero stays distinct from every positive coefficient. Therefore g preserves the original Delta coefficient by coefficient, including on vertical components. This proves Gamma_0 belongs to PsAut_S(X,Delta).

The collection of elements of Gamma extending to these coefficient-preserving pseudo-automorphisms is itself a subgroup and contains Gamma_0. Its index in Gamma is consequently finite. The proof does not identify an arbitrary element of Gamma with a regular automorphism of X, and it does not impose Q-factoriality on an unmentioned birational target.

## 6. Scope and exact next use

This lemma addresses step 2 of the degenerating finite-quotient seed. For an actual arithmetic generic quotient U/G, the separate boundary argument supplies coefficient-preserving arithmetic automorphisms of the generic cone, and this lemma would make their extendable subgroup finite index. The connected-Picard-kernel manuscript would then apply to that subgroup once the finite-dimensional quotient of relative Cartier classes has been established.

What remains is the effective geometry: generic endomorphism stability of the numerical kernel, an actual positive operator pencil, the full finite-sum effective fibres over each rational boundary face, and an ordinary domain for the full faithful group on the possibly nonpointed relative cone. None follows from finite-index extension alone. The arbitrary-dimensional absolute and relative Morrison–Kawamata A+B+C mission remains OPEN.

The exact Boss1 canonical antecedent read for the comparison has SHA256 `57fe201fc9e2c0ba4faf5364bf9759d7fc7620e19d52b54394dc395002efee03`. Its theorem is not resubmitted here. A fresh nonauthor must review the actual horizontal-place argument, all valuation conventions and the rational coefficient and descent steps in this new candidate before it is treated as an approved lemma.
