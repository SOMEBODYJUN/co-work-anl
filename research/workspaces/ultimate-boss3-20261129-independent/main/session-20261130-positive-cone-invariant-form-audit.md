# A positive trace pairing is not invariant under the entire integral cone group

Boss3 Main, 30 November 2026. Author: `/root`. This is a narrowly scoped author audit requiring nonauthor review. It does not assess the main theorems of either paper below, does not withdraw other researchers' results, and is not a counterexample to the Morrison–Kawamata conjecture.

## 1. Exact assertion being tested

[Gachet, arXiv:2504.01753v4, Lemma 2.8](https://arxiv.org/html/2504.01753v4), in the version dated 13 May 2026, asserts existence of an integral positive definite quadratic form for a self-dual homogeneous cone, with self-duality and invariance under its entire lattice-preserving automorphism group. The same assertion occurs as Lemma 2.6 in [v2](https://arxiv.org/html/2504.01753v2) and is repeated in [Faucher, arXiv:2603.22457v1, Lemma 2.11](https://arxiv.org/html/2603.22457v1). The reference to v4 is material: this audit is not merely of a superseded v2 statement.

The following example contradicts the POSITIVE DEFINITE and FULL GROUP INVARIANT part of that literal assertion. It does not challenge existence of a self-dualizing positive trace pairing, or an invariant indefinite form for a Lorentz cone.

## 2. Integral symmetric matrices give an explicit witness

Take V=Sym₂(R), Λ=Sym₂(Z), and let C be the open cone of positive definite matrices. The pairing (P,Q)↦tr(PQ) is positive definite on V and integral on Λ. The cone is self-dual with respect to this pairing: positive semidefinite matrices constitute the closed dual cone, whose interior is C. Congruences by GL₂(R) act transitively on C, so C is homogeneous. All data have the usual rational structure.

Put

    U = [[1,1],[0,1]],       g(Q)=Uᵀ Q U.

Both U and U⁻¹ are integral. Thus g is an automorphism of Λ and of C, hence belongs to Aut(C,Λ). In the coordinates Q=[[a,b],[b,c]], its matrix is

    M = [[1,0,0],[1,1,0],[1,2,1]].

For every integer k≥0,

    g^k(I₂) = [[1,k],[k,k²+1]].                         (1)

This orbit is unbounded in the finite-dimensional real vector space V. If a positive definite quadratic form q on V were invariant under all of Aut(C,Λ), it would in particular satisfy

    q(g^k(I₂))=q(I₂)   for every k.

A level set of a positive definite quadratic form is bounded. This contradicts (1). In fact no positive definite REAL quadratic form is invariant under this one cyclic subgroup; integrality of q and the desired self-duality play no role in the obstruction.

There is also a group-theoretic check: the isometry group of a positive definite form intersects GL(Λ) in a finite group, because bounded columns give finitely many integer matrices. The explicit nontrivial unipotent M has infinite order. Equivalently, a positive definite isometry is diagonalizable over C with eigenvalues of modulus one, whereas M is a nontrivial unipotent.

## 3. The obstruction also occurs outside the Lorentz factors

To avoid relying on Sym₂, whose positive cone is of Lorentz type, take V=Sym₃(R), Λ=Sym₃(Z), and C the positive definite cone. Let U be the block diagonal matrix diag(U₂,1), with U₂ as in §2. Congruence preserves Λ and C, and

    g^k(I₃) = diag([[1,k],[k,k²+1]],1)

is unbounded. The same positive-definite-level-set proof applies. The closed positive semidefinite 3×3 cone has a proper face of dimension three, consisting of matrices annihilating the third basis vector. Every nonzero proper face of a closed Lorentz cone is a ray, so these cones are not linearly isomorphic. Thus exempting Lorentz factors from a surrounding construction does not remove this literal full-group-invariance obstruction on all remaining factors.

Allowing a conformal scalar would not fix this example. If MᵀHM=tH with H positive definite and t>0, then determinants and det(M)=1 give t^dim(V)=1, hence t=1 and the same contradiction. The embedded Sym₃ congruence also has determinant one.

## 4. Scope, safe uses and unpaid work

For a FIXED finite subgroup, averaging a positive definite form does produce an invariant positive definite form. That observation alone does not prove that the averaged form still makes a prescribed cone self-dual; the latter claim would need its own argument. A positive trace form associated with a chosen point of a symmetric cone is naturally preserved by its compact stabilizer. Neither statement supplies invariance under the entire generally infinite integral cone group.

The Boss3 smooth-abelian-torsor V2 and finite-quotient V2 arguments do not invoke either paper's global quotient theorem or this full-group-invariant positive-form assertion. They use a polarization and positive Rosati involution to describe the cone, the actual algebraic congruence action for Ash reduction, and the full numerical group for Looijenga's domain. The trace pairing is allowed to change under a general congruence. Their centralizer kernel finiteness uses the explicit semisimple bimodule and the Lenstra–Oort–Zarhin proposition instead.

This audit isolates a failed auxiliary statement. The consequences for any proof elsewhere require tracing its exact applications and checking alternative arguments, rather than declaring a headline theorem false. No such whole-paper invalidation is established here. Before any formal registration or dependency change, a fresh nonauthor should verify the exact versions, the definitions of the cone group, both matrix examples, and the claimed limited impact. The complete arbitrary-dimensional absolute and relative Morrison–Kawamata mission remains OPEN.
