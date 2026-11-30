# A new normal-base route: global multiplication maps on projective torsors

Boss3 Main, 30 November 2026. Author of this dispatch seed: `/root`. These are proposals for the next informed-a AUTHOR round, not a reviewed theorem. The complete arbitrary-dimensional Morrison–Kawamata mission remains OPEN.

## Task and proposed scope

Try to extend the already source-reviewed smooth-base abelian-torsor and finite-quotient criteria to a connected normal complex quasi-projective base S. To keep the birational and canonical clauses honest, initially assume S is klt and the total projective torsor T under an abelian scheme A/S is Q-factorial. With a finite faithful S-action G, put X=T/G. Retain the NATURAL branch boundary Δ_G and only an additional effective real Cartier pullback f*D for which the pair is klt. Arbitrary horizontal boundary changes and degenerate abelian fibres are outside this proposal.

The intended four conclusions are the actual all-fibre numerical/ample/nef/effective cone comparison, ordinary domains for the FULL actual coefficient-preserving group, every nonextracting normal projective-over-S target being isomorphic to X, and finite unmarked connected-fibre contraction targets. Try to prove or break each conclusion. Do not silently assume regularity of S or T; normality does not extend arbitrary generic rational maps to an abelian scheme.

The potential replacement is a construction over the WHOLE base, followed only by extension of group homomorphisms, not extension of arbitrary torsor rational maps.

## 1. Finite torsor order from projectivity

Let ξ be the class of T in H¹_fppf(S,A), and choose an actual relatively ample line bundle H on T. Its translation homomorphism λ:A→A∨ is a polarization. On an étale cover with chosen origins of T, let L_i be the corresponding line bundles on A. Let P be the global Poincaré line bundle on A×_S A∨, and M=(id,λ)*P. The usual formula gives φ_M=2λ. The fibrewise algebraically trivial classes of L_i²⊗M⁻¹ define local sections a_i of A∨. The proposed transition identity is a_j−a_i=±2λ(c_ij), with the sign depending on the chosen torsor cocycle convention.

If that identity is made exact, it proves (2λ)_*ξ=0. Since 2λ is an isogeny and its kernel is killed by an integer m, a complementary isogeny gives mξ=0. A trivialization of the pushout torsor [m]_*T then supplies an ACTUAL S-morphism

    β:T→A,     β(z+a)=β(z)+m a.

Check this construction without assuming a finite étale multisection, without replacing a sheaf Picard class by an unjustified global line bundle, and without invoking the false normal-source Weil extension assertion. The map β should be finite flat, being locally a translate of [m].

## 2. Global affine centralization, without a generic splitting field

For each g∈G, let h_g∈Aut_S(A) be its global linear part. The difference

    c_g=β(gz)−h_gβ(z)

is invariant under the A-action, hence should descend to a section c_g∈A(S), satisfying the usual G-cocycle identity. Set n=|G| and s=Σ_g c_g. Then h_gs=s−n c_g. Consequently

    β'=nβ−s,       M=mn,

is M-equivariant for A and obeys β'(gz)=h_gβ'(z). Let R=End_S(A), J={h_g}, C=Cent_(R_Q)(J), and O=C∩R. For u=1+Mv in the finite-index congruence subgroup O×(M), consider

    a_u(z)=z+vβ'(z).

Verify as equalities of S-morphisms that a_u is u-equivariant, is an automorphism, satisfies a_ua_w=a_(uw), and centralizes the ORIGINAL affine G-action, including translations and noncommuting elements. Its numerical action is the expected congruence action. It should descend to X and preserve Δ_G+f*D coefficient by coefficient. This would produce the actual arithmetic subgroup without extending any generic affine map over a singular base.

## 3. Rational numerical classes and all-fibre positivity

The appropriate extension theorem is only for GROUP HOMOMORPHISMS: over a normal Noetherian S a homomorphism of abelian schemes defined on a dense open extends uniquely. A primary statement is Achter–Casalaina-Martin–Vial, Proposition 4.5(ii), citing Faltings–Chai I.2.7:

https://www.math.uni-bielefeld.de/~vial/algrep-functor.pdf

This differs from Proposition 4.5(i), whose ordinary rational-map extension requires a regular source. Verify the bearing theorem and all applications. It should give End_S(A)=End_K(A_η) and extension of rational symmetric homomorphisms after clearing denominators.

A line bundle on T still defines a global φ_L:A→A∨. Generic numerical triviality should force all-fibre numerical triviality. For surjectivity of the rational generic restriction map, do NOT close a Cartier divisor on singular T. Instead extend a generic symmetric homomorphism u, construct the global Poincaré line (id,u)*P on A with associated homomorphism 2u, and pull back by β, which multiplies the corresponding rational class by m². Check this supplies every arithmetic generic numerical class, including the torsor descent comparison.

For all-fibre positivity, the characteristic polynomial of a global endomorphism on R¹A_*Q_l is constant on connected S. A global polarization supplies Rosati selfadjointness on each complex fibre. Generic ampleness spreads to a fibre and the fixed spectrum should imply ampleness on all fibres; use the proper fibrewise ampleness criterion. Check every step when S is singular, and do not assume a topological smooth bundle over a manifold. Nefness should follow by adding rational εH and taking limits.

## 4. Actual effectivity by finitely many squares

One possible way to avoid Cartier closure and unnecessary semiampleness is an elementary positive-square decomposition. For a rational Rosati-selfadjoint positive semidefinite element a∈R_Q, its faithful real spectrum is nonnegative and it is semisimple. The finite algebra Q[a] is a product of totally real fields, with the zero eigenspace separated by a rational idempotent. On the nonzero factors a is totally positive.

The proposed elementary statement is

    a=Σ_i q_i v_i†v_i,     q_i∈Q_{>0}, v_i∈Q[a],

with finitely many terms, and all v_i zero on the zero factor. Reason to test: rational elements are dense in the real algebra; their coordinatewise squares are dense in the positive orthant; choose finitely many such squared vectors whose convex cone contains a in its interior; the linear system has rational coefficients, so a strictly positive real solution can be replaced by a strictly positive rational one. This is a finite positive-combination assertion, not a claim that a has a rational square root.

Clear denominators in v_i to global endomorphisms, compose v_iβ:T→A, and pull back a fixed ample line bundle on A associated with the polarization. After a positive multiple and a base twist, choose a globally generated representative not vanishing identically on that image. Its pullback should be an ACTUAL effective Cartier divisor on T of the required positive multiple of v_i†v_i. Check all polarization and m² factors. A finite sum then realizes the rational nef class; no limiting effective cone is substituted. For X, use finite effective pushforward plus Q-factoriality and push-pull exactly as in the smooth-base proof.

## 5. Remaining inherited arguments and a negative control

The full algebraic image of C×, finite-index real-component intersection, Ash open-cone cover and Looijenga ordinary full-group argument should work once the preceding bridges are paid. The centralizer bimodule/Lenstra–Oort–Zarhin proof and all-fibre rational-projector target recognition should also persist; verify them with the newly constructed actual lifts. Source Q-factoriality is needed for the strict transform of an ample target divisor and its exact relative section algebra. Do not impose Q-factoriality on the target Y.

Test the need for that source hypothesis on the affine threefold node

    S={xy−zw=0}⊂A⁴_C.

It is normal Gorenstein klt and has a projective small resolution S'→S. For a positive-dimensional abelian variety A₀, let T=A₀×S and Y=A₀×S'. Both are projective over S; T/S is a smooth projective abelian scheme, but T is not Q-factorial. The rational map T⇢Y is nonextracting because the inverse is small, yet is not an isomorphism. Verify this example and the relative K-triviality carefully. It refutes the proposed ONE-MODEL conclusion with source Q-factoriality dropped; it does not refute Morrison–Kawamata finiteness, and it does not settle the parent non-Q-factorial representation obligation.

## Source context and output

Read the exact smooth-torsor V2 and finite-quotient V2, their A30/A31 reports, and the original mission/definitions/formulation. Preserve both historical V1 defects and V2 approvals. A new author theorem needs a fresh nonauthor review; the next report is not approval of this seed. Deliver a complete scoped argument or a counterexample/unpaid bridge, with exact primary references and concrete tests. The starting ideas above are Main coauthored; identify any adopted proposal accordingly. Do not contact the isolated independent line, alter its inputs, mutate Git/RUN/studio/registry, or modify already frozen sources.
