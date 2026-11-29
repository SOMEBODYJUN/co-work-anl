# Finite fixed groups, actual centralizers, and descent of cone covers

Authors: /root and /root/boss2_ideas_r011. Main R011, joint proof candidate. The fixed-fan argument was developed in parallel and reconciled by these authors; Main supplies the complex geometric kernel and conjugacy argument below. A separate informed-A manuscript handles arithmetic descent and model applications. This file contributes zero additional completed worker rounds. It requires a full nonauthor mathematical review. The original arbitrary-dimensional absolute and relative Morrison–Kawamata A/B/C remain OPEN.

## 1. Exact statement and scope

Let (X,Delta) be a normal Q-factorial projective complex klt pair, with Delta an actual effective real divisor and K_X+Delta numerically trivial. Let G be a finite subgroup of the group of actual automorphisms preserving every coefficient of Delta. Put pi:X -> Y=X/G and define Delta_Y by the actual ramification identity

    K_X+Delta = pi^*(K_Y+Delta_Y).

Use the Cartier rational numerical spaces, the finite-sum effective cone E, and either of the following two choices:

* K_X=Nef(X), with P_X=Aut(X,Delta);
* K_X=closed Mov(X), with P_X=PsAut(X,Delta).

Write Gamma_X for the faithful numerical image, using strict pushforward, so that the representation is a homomorphism. Suppose an actual-effective rational polyhedral cone Pi_X satisfies

    Pi_X subset E_X intersection K_X,
    Gamma_X Pi_X = E_X intersection K_X.                 (1)

Then the corresponding actual-effective cone on (Y,Delta_Y) admits an ordinary rational polyhedral fundamental domain under the faithful image of the corresponding full coefficient-preserving group P_Y. The dimension and irregularity of X are unrestricted. A finite family of covering cones may replace Pi_X, by taking its conical convex hull.

There is also a purely numerical variant: if Gamma_X is of polyhedral type on (K_X)_+, the corresponding full group downstairs is of polyhedral type on (K_Y)_+. This variant alone does not identify either rational hull with the actual effective cone. For the actual-effective assertion we use the stronger hypothesis (1).

This is a descent implication. It does not supply the upstairs cover, does not prove abundance, and does not by itself prove finiteness of all weak models. The initial source in this manuscript is Q-factorial. No replacement of the original non-Q-factorial Cartier convention is made.

The argument has two distinct parts. A finite fixed slice of a polyhedral-type cone has a finite polyhedral cover under its numerical centralizer. The image of the *actual* geometric centralizer has finite index in that numerical centralizer. The second statement is necessary: commutation of numerical matrices alone is insufficient for descent of birational maps.

## 2. The convex input and the fixed slice

Let V_Q be finite dimensional, L a full lattice, C an open full-dimensional convex cone whose closure contains no line, and Gamma subset GL(L) a group preserving C. Write

    C_+ = cone(closure(C) intersection V_Q).

Assume (C_+,Gamma) is of polyhedral type. The inputs from Looijenga [L, Definition 3.3, Proposition-Definition 4.1 and Application 4.14] are: a finite polyhedral interior cover yields polyhedral type; and polyhedral type supplies a Gamma-invariant rational polyhedral fan Sigma covering C_+, with finitely many cone orbits and an ordinary fundamental chamber for a faithful action. In Application 4.14 all maximal cones form one orbit; their finitely many faces give the asserted finite orbit count. We use that entire fan, not just disjoint interiors of maximal chambers.

Let H be a finite subgroup of Gamma and put U=V^H. Averaging any point of C gives a point p in C intersection U. Therefore C_U=C intersection U is a nonempty open full-dimensional pointed cone in U. Also

    closure_U(C_U) = closure(C) intersection U.          (2)

For the nontrivial inclusion, add epsilon p to any point of the right-hand side and let epsilon decrease to zero. The same averaging map R_H=|H|^{-1} sum_h h proves

    (C_U)_+ = C_+ intersection U.                       (3)

Indeed, if x=sum_i a_i v_i belongs to the right-hand side, with a_i>=0 and rational v_i in closure(C), then x=sum_i a_i R_H(v_i). Every averaged vector is rational, fixed, and in closure(C). The reverse inclusion follows directly from (2).

### 2.1. Finite stabilizers of the relevant fan cones

The stabilizer in GL(L) of any p in C, among transformations preserving C, is finite. To see this without a properness assumption left unstated, consider the order interval

    B_p = {v in V : p+v and p-v belong to closure(C)}.

It is closed, convex, centrally symmetric and has nonempty interior. It is bounded: an unbounded sequence, divided by its norm and passed to a subsequence, would give a nonzero vector v with both v and -v in closure(C). This contradicts pointedness. Any transformation fixing p and preserving C preserves B_p. Such transformations and their inverses have uniformly bounded operator norms. Their intersection with the discrete set GL(L) is finite.

Now let sigma be a rational polyhedral cone in Sigma that meets C. Its setwise Gamma-stabilizer Gamma_sigma permutes the finitely many extremal rays, preserving their primitive lattice generators. The kernel of this permutation fixes their span pointwise, hence fixes a point of sigma intersection C. That kernel is finite by the preceding paragraph, and the permutation image is finite. Thus Gamma_sigma is finite. It is not asserted that boundary-only cones have finite stabilizer.

### 2.2. Finitely many centralizer orbits of fixed cells

Choose representatives tau_1,...,tau_s for the Gamma-orbits of cones of Sigma that meet C. For a translate sigma=gamma tau_i that is H-stable, conjugation defines a homomorphism

    rho_gamma : H -> Gamma_tau_i,
    h |-> gamma^{-1} h gamma.                           (4)

There are finitely many such homomorphisms, because both groups are finite. For each homomorphism that occurs, choose one gamma_{i,rho}. If gamma realizes the same homomorphism, then

    gamma gamma_{i,rho}^{-1} belongs to C_Gamma(H).      (5)

This follows by multiplying the equality of the two conjugation maps, for every h. Consequently the H-stable cones meeting C form finitely many C_Gamma(H)-orbits. This counts actual embeddings of the fixed group H; it does not use a claim that all lattice symmetries are geometrically realizable.

For x in C_U, the unique fan cone sigma with x in relint(sigma) is H-stable: each h fixes x and the relative interiors of fan cones are disjoint. That cone meets C. Hence the finitely many rational polyhedral slices

    Q_{i,rho}=gamma_{i,rho} tau_i intersection U

cover C_U under C_Gamma(H). Their conical convex hull Q is a rational polyhedral cone in C_+ intersection U=(C_U)_+. The faithful restriction image of C_Gamma(H) preserves the full lattice L intersection U. Looijenga's interior-cover criterion therefore gives

    C_Gamma(H) Q = (C_U)_+.                            (6)

The kernel of restriction to U is finite, since it fixes the previously chosen p in C. It is harmless to pass to the faithful restriction image throughout. Application 4.14 then gives an ordinary fundamental domain for that image.

This proves the fixed-slice theorem without a hypothesis that C_U meets the interior of a maximal chamber. U can lie in walls of every chamber. Taking the unique *minimal* fan cone at each point is what includes this case.

### 2.3. Finite extensions and finite index

The same theorem applies if a finite lattice group H normalizes Gamma instead of lying in Gamma. The group Gamma'=Gamma H is a finite extension preserving a full lattice and the cone. It still has the stipulated finite cover, so use the preceding argument with Gamma'. The subgroup C_Gamma(H) has finite index in C_Gamma'(H), bounded by [Gamma':Gamma].

More generally, if Gamma_0 has finite index in a group with polyhedral cover Q, choose representatives r_i for the left cosets Gamma_0 r_i. The conical convex hull of the finitely many r_i Q lies in the same convex target and its Gamma_0-translates cover. Thus finite-index restriction preserves polyhedral type. All such cones are finite positive hulls; no locally finite but infinite union is being renamed polyhedral.

## 3. A finite-conjugacy lemma with a divisible kernel

Here is an abstract group lemma that will correct the lift of a numerical symmetry.

Suppose 1 -> A -> T -> Q -> 1 is an exact sequence of abstract groups, Q finite, and A abelian, divisible, with A[m] finite for every positive integer m. If F is finite, then Hom(F,T) has finitely many orbits under conjugation by A, and hence under any subgroup of T containing A.

There are finitely many homomorphisms F -> Q. For one that has a lift u_0:F -> T, every other lift with the same projection is uniquely of the form

    u(g)=z(g) u_0(g),

where z is a 1-cocycle for the F-action on A given by conjugation through u_0. Conjugation by A changes z by a coboundary. Thus the possible A-conjugacy classes are H^1(F,A).

For completeness, put m=|F| and let z be any additive cocycle. Set S=sum_{g in F} z(g). The cocycle identity gives

    m z(h)=S-hS       for every h in F.

Choose b in A with m b=S, using divisibility. The cocycle

    z'(h)=z(h)-(b-hb)

has every value in A[m]. It represents the same cohomology class as z. There are finitely many maps F -> A[m], hence finitely many such cocycles. This proves the assertion directly. No finite generation of A is needed; A itself can be uncountable.

We will use A=A_0(C) for an abelian variety A_0. Multiplication by m is surjective and its kernel is finite, as required.

## 4. The actual numerical kernel for a real klt Calabi–Yau pair

Let P denote either P_X in Section 1, rho:P -> Gamma its strict-pushforward representation, and K=ker(rho).

### 4.1. Numerical-trivial pseudo-automorphisms are regular

If u is a pseudo-automorphism and rho(u) fixes the class of an ample Cartier divisor H, its strict transform u_*H is Q-Cartier and ample, because ampleness depends only on its numerical class. Choose r>0 making both rH and r u_*H Cartier. The codimension-one isomorphism identifies their section rings: on a normal variety sections of a divisorial sheaf are rational functions subject to the inequalities along all prime divisors, and the prime divisors correspond under u. Taking Proj of these ample section rings extends u to an isomorphism X -> X. Therefore K is a subgroup of Aut(X,Delta).

### 4.2. Its identity component is an abelian variety

Write Delta=sum_i a_i D_i with all a_i>0 on its finite support. Since X is Q-factorial, the equation K_X+sum_i b_i D_i=0 in N^1(X)_R is rational affine. Choose rational b_i close to a_i in this affine space, with b_i>0 and the resulting pair klt. Such choices exist because the fixed-support klt condition is open, as seen on a log resolution. Call the resulting boundary Delta_0. Numerical-zero abundance [G] gives K_X+Delta_0 ~_Q 0.

The connected stabilizer of the real boundary Delta fixes every D_i. It is therefore exactly the connected stabilizer of the reduced support of Delta_0. Xu [X, Theorem 4.5] says that this connected group is an abelian variety A_0. This use of rational approximation changes only an auxiliary boundary for a structural theorem; all actual maps in P continue to preserve the originally specified coefficients of Delta.

Brion [B, Theorem 2.10] states that the stabilizer of an ample numerical class in Aut(X) has finitely many connected components. Intersect that algebraic group with the stabilizer of the finite weighted divisor Delta. The latter is closed: it is a finite union of the closed conditions sending each prime divisor to a prime with the same coefficient. The resulting numerical kernel K is an algebraic group of finite type, with K^0=A_0. Thus

    A=A_0(C) subset K,       K/A finite.                (7)

For clarity, K can also be described as the simultaneous stabilizer of a finite numerical Cartier basis inside the ample-class stabilizer; hence it is a closed algebraic subgroup. The identity component of a projective automorphism group acts trivially on N^1, so no further component is lost at the identity.

The subgroup A is normal under the possibly nonregular group P. An algebraicity assertion about conjugation by a birational map is not necessary here. For p in P, conjugation preserves K. The composite of the homomorphism A -> p A p^{-1} subset K with K -> K/A has finite image. That image is abelian and divisible, hence trivial. Thus p A p^{-1} subset A. The inverse argument gives equality. This uses the divisibility of A(C), already recorded in Section 3.

## 5. Numerical centralizers lift after finite index

Keep the actual finite subgroup G subset Aut(X,Delta), put H=rho(G), and define T=rho^{-1}(H). The group H may be a proper quotient of G; numerical faithfulness of G is not assumed. By (7), A is normal in T and

    1 -> K/A -> T/A -> H -> 1

shows that T/A is finite. Section 3, with F=G, implies that Hom(G,T) has finitely many K-conjugacy classes. In particular the set Omega of homomorphisms v:G -> T satisfying rho(v(g))=rho(g) has finitely many K-conjugacy classes.

The numerical centralizer C_Gamma(H) acts on Omega/K. To define the action of c, choose p in P with rho(p)=c and send v to p v p^{-1}. This stays in Omega because c centralizes every rho(g). A different lift differs by an element of K and gives the same K-conjugacy class. The construction respects multiplication and hence is an action on a finite set.

Let i:G -> T be the given inclusion. Its class has a finite-index stabilizer C_0 in C_Gamma(H). If c in C_0 has lift p, there exists k in K such that

    k p g p^{-1} k^{-1}=g       for all g in G.

Consequently kp belongs to the *actual* centralizer C_P(G), and rho(kp)=c. Conversely every element of C_P(G) maps to the stabilizer. We have proved

    rho(C_P(G))=C_0,
    [C_Gamma(H):rho(C_P(G))]<infinity.                  (8)

This proof accounts for the connected numerical kernel and for finite elements of G acting trivially numerically. It does not assume that a chosen lift p already commutes with G. In the pseudo-automorphism case, T itself is regular: for every h choose an actual g_h in G with rho(g_h)=h, and then rho^{-1}(h)=g_h K. Regularity is not required for the abstract conjugacy proof, but verifies its compatibility with the geometric kernel description.

## 6. The quotient pair and the exact cones

We give the descent details so that no invariant numerical cone is silently substituted for the requested geometric cone.

### 6.1. Q-factoriality and boundary

The projective finite quotient Y is normal. It is Q-factorial. Indeed, the pullback as a Weil divisor of a prime B on Y is Q-Cartier on X. A suitable multiple is a G-invariant Cartier divisor. Its line bundle has the natural G-linearization; raising to |G| makes all stabilizer characters trivial, so it descends locally to a line bundle on the quotient. The descended divisor is the corresponding multiple of B. Equivalently this is the local norm argument for finite quotients: the product of local defining functions over the finite orbit gives a local equation for a positive multiple of B. Thus every prime on Y is Q-Cartier.

Along a prime with ramification index e and upstairs boundary coefficient a, the downstairs coefficient is

    (e-1+a)/e.

The coefficients are effective and less than one. The finite ramification formula on birational normalizations gives A_X(E)=e A_Y(F) for log discrepancies over corresponding valuations. Since the upstairs discrepancies are positive, (Y,Delta_Y) is klt. Pullback is numerically injective, so K_Y+Delta_Y is numerically trivial.

### 6.2. Numerical spaces and finite-sum effectivity

Pullback identifies N^1(Y)_Q with N^1(X)_Q^G. Injectivity follows by testing a divisor on a curve in Y and on a curve upstairs mapping finitely onto it. For surjectivity, represent a rational invariant numerical class by a Q-Cartier divisor D and average its actual G-transforms. The resulting invariant Q-divisor is the pullback of a Q-divisor on Y, which is Q-Cartier by the previous paragraph. Averaging does not change the invariant numerical class. The real-space statement follows by scalar extension.

Under this identification,

    pi^* E_Y = E_X intersection U,
    pi^* Nef(Y) = Nef(X) intersection U,
    pi^* closed Mov(Y) = closed Mov(X) intersection U,  (9)

where U=N^1(X)_R^G. Effectivity in both directions concerns actual finite sums: average an actual finite effective representative upstairs, then divide its invariant prime-orbit coefficients by the ramification indices to descend it. Conversely finite pullback preserves actual effectivity. Nefness is tested on the finite covers of curves just used.

Here is a norm argument for the movable equality. Given a movable Cartier line bundle M on X, tensor its translates over G. This has a canonical linearization, and a positive power descends to a line bundle N on Y. For any prime B on Y, choose a section of M that vanishes along none of the finitely many primes over B. This is possible because the linear system of M has no fixed prime and a finite union of proper subspaces does not fill its section space. The product of the translates is an invariant section of the tensor product and hence, after the chosen power, descends to a section of N nonvanishing generically along B. Therefore N has no fixed prime. Its pulled-back numerical class is a positive multiple of sum_g g[M]. This proves that averaging the movable cone lands in the pulled-back movable cone. Approximate any fixed point of the *closed* movable cone by finite nonnegative sums of movable Cartier classes, average the approximants, and take limits. Pullback identifies finite-dimensional closed subspaces, so the limit descends. The other inclusion follows by pulling back movable systems: the inverse image under a finite map of a locus of codimension at least two still has codimension at least two.

The preceding argument also explains why a merely invariant numerical class need not itself carry a chosen G-linearization. We first average actual divisors or tensor actual systems, and allow a finite power.

### 6.3. Actual maps descend

An element of C_Aut(X,Delta)(G) descends to a coefficient-preserving automorphism of (Y,Delta_Y). For a centralizing pseudo-automorphism u, take an isomorphism u:U_1 -> U_2 with codimension-at-least-two complements. Intersect its domain with its finitely many G-translates and do the same equivariantly for the image. Since u commutes with G as a rational map, this gives G-stable big open sets on which u is an equivariant isomorphism. Their finite quotients are big open subsets of Y, so the induced rational selfmap is a pseudo-automorphism.

It preserves Delta_Y as an actual weighted divisor. Away from codimension two the map upstairs preserves Delta and the finite inertia data, hence the coefficient formula of Section 6.1 preserves every descended boundary coefficient. Numerical pullback intertwines this descended action with the restriction to U of rho(u).

## 7. Application of the two centralizer statements

The closed cones Nef(X) and closed Mov(X) are full dimensional and pointed. They lie in the pointed pseudoeffective cone, and their interiors contain ample classes. Their actual-effective intersections contain their interiors: ample classes are effective in the finite-sum real sense, while an interior movable class is big and has a finite real effective representative.

For Aut the numerical Cartier lattice is invariant. For PsAut one may use the full lattice of numerical integral Weil classes on the Q-factorial source. To verify this lattice, choose a projective resolution r:Z -> X. Pushforward of integral divisors gives a surjective rational map N^1(Z)_Q -> N^1(X)_Q. It is numerically well-defined by proper pushforward of divisor cycles and the Cartier-to-cycle injection on X; every integral Weil divisor is the image of its strict transform. The image of the finite-rank integral numerical lattice of Z under this rational linear map is a discrete full lattice. Strict transforms by pseudo-automorphisms permute its generators as a set, so preserve it. This argument needs no unproved uniform Cartier index. The numerical-cycle facts used here are recorded in Fulger–Lehmann [FL, Remark 2.4 and Example 2.7].

Set C=int(K_X). The cover (1) lies in C_+, since it is rational polyhedral inside closure(C). It covers C. Looijenga's criterion then gives

    Gamma_X Pi_X = C_+ = E_X intersection K_X.          (10)

This equality uses the given *full* actual-effective cover in (1); it does not invoke a general nonvanishing conjecture for rational boundary classes.

Apply Section 2 to H=rho(G) subset Gamma_X. Its numerical centralizer is of polyhedral type on C_+ intersection U. Section 5 and finite-index invariance show the same for the restricted image of C_P_X(G). Sections 6.2 and 6.3 identify its cover with an actual-effective rational polyhedral cover downstairs under a subgroup of the actual P_Y image. In detail, by (9) and (10),

    pi^*(E_Y intersection K_Y)
       = (E_X intersection K_X) intersection U
       = C_+ intersection U = (C_U)_+.                 (11)

The fixed average of an ample class lies in U intersection int(K_X), so under pullback int(K_Y) is exactly C_U. Thus the rational structure and ordinary interior used for the downstairs domain are the requested ones on N^1(Y)_R.

The full group Gamma_Y preserves the actual target and has its own invariant lattice of the type just verified. Since its subgroup already has a finite cover, the same covering cone works for Gamma_Y. Application 4.14 supplies a closed rational polyhedral chamber whose translates cover (11), whose stabilizer in the faithful Gamma_Y is trivial, and whose interior is missed by every nonidentity closed translate. One may choose a rational dual vector with trivial stabilizer: on a compact ball in the open dual, proper discontinuity leaves only finitely many possible nontrivial stabilizers, and their fixed proper rational subspaces cannot contain every rational point. The rank-zero case is the trivial group acting on {0}.

If only upstairs polyhedral type on C_+ is assumed, repeat this argument omitting the two effective-cone equalities in (10) and (11). Equations (2), (3), and (9) still identify the downstairs rational hull and yield the purely numerical variant of Section 1.

## 8. A nef consequence and the limits of this implication

In the nef case, finite faces of the descended covering cone also give finitely many connected contraction targets from Y up to the actual coefficient-preserving automorphism action and normal-target isomorphism. For any such contraction q:Y -> Z, choose the pullback of an ample class on Z, move it into the covering cone, and take the smallest face whose relative interior contains it. The contracted curves are precisely those on which every generator of that face has zero degree, since all generators are nef. Two contractions with those same curves factor through each other: on each connected projective fibre, the other map must be constant, as a nonconstant image would yield a curve with positive ample degree. Normal targets and connected fibres then identify the targets. There are finitely many faces.

This argument concerns contractions from the fixed Y. It supplies neither a finite list of all weak minimal models nor a globally terminating sequence of small modifications. Those conclusions require the separately specified model-transfer hypotheses and proofs. Nor does it prove a relative statement over an arbitrary original base. The compact algebraic numerical kernel, the proper pointed absolute cones, and the complex-point divisibility are used explicitly. The arithmetic extension is a separate manuscript.

Gachet [Ga, Question 1.3] formulates finite-quotient descent of the movable cone conjecture and proves it under additional cone-structure assumptions. The present proposed proof replaces that structure by the fixed-fan argument and supplements numerical commutation with the actual finite-conjugacy correction. Because this would broaden the available descent implication, it merits adversarial review at precisely these two steps. No claim of priority or universal solution is made.

## 9. Source and dependency record

* [L] E. Looijenga, *Discrete automorphism groups of convex cones of finite type*, Compositio Math. 150 (2014), 1939–1962; [author PDF](https://webspace.science.uu.nl/~looij101/conepaper.pdf), [arXiv version](https://arxiv.org/pdf/0908.0165). Definition 3.3, Proposition-Definition 4.1, and Application 4.14 supply the stated fan and cover facts; Section 2 proves the additional fixed-group statement.
* [B] M. Brion, *Notes on automorphism groups of projective varieties*, [author PDF](https://www-fourier.univ-grenoble-alpes.fr/~mbrion/autos_final.pdf), Theorem 2.10 and Corollary 2.11.
* [X] Jinsong Xu, *Homogeneous fibrations on log Calabi–Yau varieties*, Manuscripta Math. 162 (2020), 389–401; [arXiv:1611.01804v2](https://arxiv.org/pdf/1611.01804), Theorem 4.5. The connected group of the rational log Calabi–Yau support is an abelian variety. The real-boundary reduction is given in Section 4 above.
* [G] Y. Gongyo, *Abundance theorem for numerically trivial log canonical divisors of semi-log canonical pairs*, [arXiv:1005.2796](https://arxiv.org/abs/1005.2796), used only for a numerically trivial rational auxiliary adjoint.
* [FL] M. Fulger and B. Lehmann, *Positive cones of dual cycle classes*, [arXiv:1408.5154](https://arxiv.org/pdf/1408.5154), Remark 2.4 and Example 2.7, for proper numerical cycle pushforward and the divisor-class injection. The same lattice argument appears in Main R010, but the present cover theorem does not depend on its stronger dense-cover-to-actual-boundary assertion.
* [Ga] C. Gachet, *Well-clipped cones under finite quotients and applications to the cone conjecture*, [arXiv:2504.01753v3](https://arxiv.org/html/2504.01753v3), used for comparison of scope and the open descent question, not as a premise for the proposed new centralizer proof.

The full original source-pair orbit cover, arbitrary non-Q-factorial Cartier action, general relative base, and all weak-model finiteness obligations remain as in the unchanged original mission. This manuscript proves only the implications stated at its start, subject to independent mathematical review.
