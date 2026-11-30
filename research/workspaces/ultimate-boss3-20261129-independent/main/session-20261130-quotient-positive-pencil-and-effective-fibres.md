# A positive operator pencil and actual effective affine fibres for an arithmetic abelian quotient

Boss3 Main (/root), 30 November 2026. **Author candidate awaiting independent reconstruction.** The model and operator strategy are inherited from the cited Boss1 abelian-generic proof. This manuscript proposes the finite-quotient modifications, including a negative scalar endomorphism that splits the rational Picard extension while preserving effectivity. It does not yet assert the full relative domain theorem or the arbitrary-dimensional Morrison–Kawamata mission.

## 1. Model and the exact intermediate conclusion

Let X be a normal projective Q-factorial complex variety, f:X→S a projective contraction to a normal quasi-projective variety, and Delta an effective real klt boundary with K_X+Delta≡_S0. Assume its arithmetic generic fibre F over K=C(S) is an actual K-defined finite affine quotient U/G of a projective torsor U under an abelian variety B/K of positive dimension. Let q:U→F be the quotient, J the finite group of linear parts of G, and D=(B^J)^0. All maps and line bundles below are over K unless an extension is explicitly mentioned.

Put V=N^1(X/S)_R. Let T be the real span of all vertical prime classes, p:V→L=V/T, R=N^1(F/K)_R, pi:L→R, and U_0=ker pi. The subscript distinguishes this vector space from the torsor U. Let M be the cone of finite nonnegative real sums of relative movable Cartier classes. Write E_F^Pic for the cone of finite nonnegative real sums of actual effective rational Picard classes of F. Its numerical image will be denoted B_gen.

The proposed intermediate conclusion is that there are a rational linear section s:R→L and a rational linear family of endomorphisms T_d of U_0, indexed by d∈R, with the following properties:

    T_H=1 for a chosen ample generic class H;
    T_d is selfadjoint and positive semidefinite for d nef,
    and positive definite for d ample;
    p(M) cap pi^{-1}(d)=s(d)+im T_d for every d∈B_gen.       (1.1)

Here B_gen is the finite rational hull of Nef(F/K), and (1.1) is an equality of actual finite-sum cones. No closure is taken. At d=0 its fibre is {0}. Every actual generic automorphism acts on the quotient only when the relevant numerical kernel is preserved; the construction below proves the required stability for the finite endomorphisms used in the pencil.

If the separate generic-boundary extension lemma and connected-Picard-kernel lemma pass review, the actual coefficient-preserving generic maps extending to X induce a full normal translation lattice on U_0, of finite index in the full faithful numerical kernel on L. This last assertion uses those exact candidate dependencies; it is not silently inferred from a geometric translation group over Kbar.

## 2. Generic finite endomorphisms with a single affine correction

Choose a finite Galois extension K'/K splitting the torsor and an origin o∈U(K'). The combined action of G and Gal(K'/K) on the split torsor is affine semilinear. Denote this finite group by F_0=G times Gal(K'/K); the two actions commute because G is defined over K. For f∈F_0 write its linear semilinear part as r_f and its translation as c_f. With composition applying the right factor first,

    c_(fg)=c_f+r_f c_g.

Set M_0=|F_0| and a_0=sum_(f∈F_0)c_f. Reindexing the sum gives r_f a_0=a_0−M_0 c_f. Let C=Cent_(End_K^0 B)(J), O=C cap End_K(B). If u=1+M_0 v with v∈O, then

    Phi_u(z)=u z−v a_0                                (2.1)

commutes with every f∈F_0. Indeed v commutes with J and with the semilinear Galois action since it is K-defined, and substituting the cocycle equality gives the same constant term on both sides. Therefore (2.1) descends to a K-map U→U centralizing G, and hence to a K-map phi_u:F→F. If u is an isogeny, these maps are finite and surjective. Finiteness upstairs can be checked after K'; downstairs properness and finite fibres follow through the finite quotient. No inverse of u is needed for this construction.

For any a∈O there is a nonzero integer n such that u=1+M_0 n a is an isogeny: its determinant on a faithful rational Tate representation is a polynomial in n nonzero at n=0 and hence has only finitely many roots. For a rational element of C clear a denominator first. Pullback on Pic^0(U) is u^vee; translations do not change it. Pullback on numerical classes is the congruence by u.

In particular choose a negative integer c=1−2M_0. Taking u=c times the identity yields one actual finite map phi_c:F→F. Its pullback Q=phi_c^* acts as multiplication by c on Pic^0(F)_Q and by c^2 on N^1(F/K)_Q. This follows after the injective rational pullback to U. Its possible affine correction affects the extension between those spaces, which is exactly why Q will be used to split it.

The formula is the finite-map version of the affine cocycle construction in the reviewed [Main finite-quotient V2, §4](session-20261130-finite-quotients-smooth-abelian-torsors-v2.md). Its use here is over the arithmetic generic field, with no regular extension of phi_u through bad fibres.

## 3. Cartier restriction and stability under the centralizer

Q-factoriality gives a surjection Pic(X)_Q→Pic(F)_Q by closing a Cartier divisor horizontally and taking a Cartier multiple. Its kernel has vertical representatives: a generic principal divisor is the divisor of the same rational function on X, and the difference from its closure is vertical. Let K_0 be the image in Pic(F)_Q of relatively numerically trivial rational divisors on X. Such a restriction is numerically trivial on F, by spreading a generic curve and its degree. Hence

    L_Q=Pic(F)_Q/K_0,
    U_(0,Q)=Pic^0(F)(K)_Q/K_0.                        (3.1)

For the second equality numerical and algebraic triviality differ only by torsion. There is no unexplained arithmetic Picard obstruction here. If H is the restriction of an actual relatively ample line on X, the translation map lambda_0:D→Pic^0(F) for H is a K-isogeny by the connected-Picard calculation. A K-defined quasi-inverse proves that a fixed multiple of every K-point of Pic^0(F) is the actual line t_a^*H−H for some a∈D(K). Thus rationalized Picard points and actual rational line bundles agree in this degree-zero group. The proof of that isogeny, including finite quotient cohomology invariants, is in the separate [connected-Picard manuscript, §2](session-20261130-quotient-connected-automorphisms-and-translation-lattice.md); it remains a review dependency.

Every finite generic phi_u induces a rational map of X over S. Resolve it as P:W→X birational and Q_u:W→X a morphism over S, with W smooth projective. For any rational Cartier D_X≡_S0, put D'_X=P_*Q_u^*D_X. It is Q-Cartier by Q-factoriality. The divisor

    P^*D'_X−Q_u^*D_X

is P-exceptional, and both of its summands have degree zero on P-contracted curves. For the second summand this uses Q_u being over S and D_X≡_S0. Negativity applied to both signs gives equality to zero. Lift any complete contracted-over-S curve on X generically finitely to W, using properness and hyperplane cuts if it lies in a centre of P. The projection formula now proves D'_X≡_S0. Its generic restriction is phi_u^*(D_X|_F). Thus K_0 is stable under phi_u^*.

Let lambda=phi_(q^*H):B→B^vee be the polarization and dagger its Rosati involution. The G-invariant polarization makes C dagger-stable. Pullback identifies Pic^0(F) up to isogeny with the connected J-invariant part of B^vee, and q^*lambda_0=lambda|_D. Consequently phi_u^* on Pic^0(F), transported to D by lambda_0, is u^dagger. Subtract the identity for u=1+M_0 n a and divide by M_0 n. The preceding stability proves that lambda_0^{-1}K_0 is stable under every a^dagger∈C, hence under C itself. All divisions occur in rationalized groups. No rational map in this calculation is declared to be a pseudo-automorphism of X.

## 4. The positive rational pencil

The rational numerical space of F identifies with C^(dagger=1): finite quotient pullback identifies it with the G-invariant space on U, a rational symmetric homomorphism over K is realized after a Cartier multiple on the torsor, and invariance for the polarization means commuting with J. One construction of the rational realization is to take a finite K-map U→B of scalar linear part, pull back the Poincare line of a symmetric K-homomorphism, and divide its homomorphism by the resulting factor 2m^2. Such a scalar map follows from the Galois part of §2. Finite Weil pushforward and Q-factoriality of F realize invariant numerical classes downstairs. This concerns K-defined classes, not all classes on a geometric generic fibre.

For d∈R_Q write alpha_d=lambda^{-1}phi_(q^*d)∈C^(dagger=1). It preserves D. The stability in §3 makes its action on

    U_(0,Q)=D(K)_Q/lambda_0^{-1}K_0

well-defined; denote it by T_d. This gives a rational linear pencil and T_H=1.

C is a semisimple algebra with a positive involution. For example regard End_K^0(B) as a right module over Q[J]^op tensor End_K^0(B), with left J-action and right multiplication. Both algebras are separable semisimple in characteristic zero, and its module endomorphism algebra is the centralizer C. Poincare complete reducibility gives semisimplicity of End_K^0(B). The finite-dimensional rational C-module U_(0,Q) embeds in a finite sum of copies of the regular left C-module. On C use the restriction of the rational Rosati trace form <a,b>=Tr(a b^dagger), and on its direct sum use the sum form. Its restriction to the embedded module is positive definite and makes T_d selfadjoint.

For a rational nef d, alpha_d has nonnegative eigenvalues in a faithful homology representation: spread the finite abelian, polarization and homomorphism data to a finitely generated characteristic-zero field and embed that field in C. The Hermitian form of q^*d is semipositive relative to the positive form of q^*H. Nefness is preserved by and detected after field extension. The real homology representation is faithful after tensoring from Q, so its annihilating polynomial for alpha_d also annihilates every rational C-module. Selfadjointness therefore gives nonnegative eigenvalues on U_0; they are positive when d is ample. Real nef classes follow by closure and rational ample perturbations. [Milne, Abelian Varieties, §§12, 15 and 17, in particular Theorem 17.3](https://www.jmilne.org/math/xnotes/AVs.pdf).

## 5. A negative scalar splits Picard classes positively

On Pic(F)_Q the operator Q of §2 satisfies

    (Q−c)(Q−c^2)=0.

Indeed Q−c^2 has image in Pic^0(F)_Q and Q−c is zero on that group. Since c<0, the two roots are distinct. For any rational numerical class d and any Picard lift M_d define

    s_Pic(d)=(Q−c)M_d/(c^2−c).                       (5.1)

Changing the lift by a degree-zero rational line changes the numerator by zero. Thus (5.1) is a rational linear section of the numerical map before taking the quotient by K_0. Its numerical class is d. Since Q preserves K_0, it also induces a rational section s:R→L.

If M_d is actual effective, both Q M_d and M_d have actual effective representatives: Q is pullback by a finite dominant morphism. Since −c>0 and c^2−c>0, formula (5.1) is a finite positive rational sum of these two representatives. Hence s_Pic(d) itself is actually effective. It is essential that the scalar c is negative; a formal eigenspace projector with arbitrary scalar would not give this sign argument. This avoids any use of a reflection on U that fails to descend to the quotient F.

## 6. Generic effectivity and its numerical image

On an abelian torsor an effective line bundle is nef. Translate its effective divisor away from a chosen point of any fixed curve to compute a nonnegative proper intersection, and use translation-invariance of the class. It is also semiample. To see the relevant geometric reason, let N be the connected kernel of its polarization map after a geometric origin is chosen. Restriction to every N-coset is numerically trivial and independent of the coset. A coset not contained in its divisor has no zero of the restricted section, since a nonempty effective divisor cannot have zero ample degree. Its divisor is consequently a union of N-cosets. The canonical linearization of O(divisor) under N descends it to the quotient torsor, where the induced polarization has zero connected kernel and is ample. After a positive multiple this is basepoint free. Generation descends under field extension by cohomology base change for a proper line bundle.

An effective line L on F pulls back to such a semiample line on U. Choose a basepoint-free power q^*L^k. For any finite G-orbit choose one section nonzero at every point of that orbit; the excluded conditions form finitely many proper linear subspaces, and the field is infinite. The product of its G-translates is invariant under the natural pullback linearization and nonzero at the orbit. It descends to a section of L^(k|G|), because (q_*O_U)^G=O_F and the projection formula identify invariant sections. Thus L is semiample. This argument uses no flatness of the finite quotient and no norm of an arbitrary non-Cartier line.

Conversely every rational nef numerical class of F has an actual effective rational representative. One explicit proof upstairs uses the same rational-square construction as A32 §6, which is algebraic over K. A rational selfadjoint semipositive element a has a semisimple totally real algebra Q[a]; remove its zero factor. In its realification choose a rational basis v_i near the coordinate axes, so that the squares v_i^2 are a rational basis and a=sum q_i v_i^2 with q_i>0 rational. All these v_i are selfadjoint. Clear denominators in v_i to actual K-endomorphisms. Pull back an ample Poincare line along these endomorphisms and along a scalar finite K-map U→B. A sufficiently large power is globally generated on B; choose a section nonzero somewhere on each image before pulling it back. The resulting actual effective Cartier divisors, with their positive rational weights, give a. The factors in the translation maps are 2k m^2 d_i^2 as in A32. Push an effective representative upstairs down to F as a Weil divisor; a Cartier multiple exists because F is Q-factorial, and finite pull-push verifies its prescribed numerical class.

Thus B_gen=cone(Nef(F/K) cap R_Q), with literal finite sums. Its open interior is the ample cone. The constructions are unchanged after taking a rational generic class in the relative space; they never replace the finite-sum cone by all real semipositive boundary rays.

## 7. The exact rational and real affine fibres

Take d rational and nef, and an actual effective rational Picard lift M_d. After clearing denominators, the pullbacks q^*M_d and q^*s_Pic(d) are effective lines of the same numerical class on U. Let N_d be the connected kernel of their polarization on B. With a geometric origin, each restricts trivially to N_d: independence of the restriction under translating a coset follows from i_(N_d)^vee phi_d=(phi_d i_(N_d))^vee=0, and a general coset carries a nonzero restricted section of numerical degree zero. Therefore the degree-zero difference

    q^*(M_d−s_Pic(d))

annihilates N_d under restriction. The dual abelian exact sequence identifies that annihilator with im(phi_d). At the same time it lies in the J-invariant Picard subvariety up to torsion.

The connected part of im(phi_d) intersect (B^vee)^J is lambda alpha_d(D). Indeed the rational projector e_J=|J|^{-1}sum h commutes with alpha_d; applying it to the image identifies the invariant tangent and abelian summand with alpha_d D. Finite components disappear after rationalization. Since q^*lambda_0=lambda|_D, the difference M_d−s_Pic(d), in degree-zero rational points, comes from alpha_d D.

This statement lifts over the actual K field. Use a K-quasi-inverse to the isogeny lambda_0 and multiply once to eliminate a finite component. The resulting z∈D(K)_Q lies in the abelian image alpha_d D. The selfadjoint alpha_d is semisimple, so a rational polynomial b(t) can be chosen with t b(t) equal to the projector onto its nonzero eigenspaces. Consequently alpha_d b(alpha_d)z=z. Thus z has an actual rational K-preimage under alpha_d, without lifting an arbitrary point through a non-split positive-dimensional kernel. Modulo K_0 this proves

    [M_d]−s(d)∈im T_d.                               (7.1)

For the converse direction, actual translations by D(K) preserve the effective Picard cone. Their displacement on a class d is the translation homomorphism for that class. The identity q^*lambda_0=lambda|_D gives exactly

    t_a^*s(d)=s(d)+T_d[lambda_0(a)].                  (7.2)

The classes [lambda_0(a)] span U_(0,Q), by the rational isogeny and (3.1). Finite nonnegative real combinations of their translates fill s(d)+im T_d: choose a finite subset of points whose classes span U_0, take their integer linear combinations, and express any desired vector as a finite convex combination of vertices of a lattice box. This is a convex-hull equality, not a density or closure argument. Negative directions come from inverse translations.

For d=sum_j t_j d_j with t_j>0 and d_j rational nef, the common positive scalar product gives

    ker T_d=intersection_j ker T_(d_j),
    im T_d=sum_j im T_(d_j).                          (7.3)

Every actual real effective Picard lift is a finite sum of rational effective ones; (7.1) and (7.3) give one inclusion. Adding the already established rational affine fibres gives the reverse inclusion. At d=0 any effective Cartier summand has zero numerical class, hence has empty divisor and trivial Picard class after taking its section. This proves the affine-fibre equality for the image of E_F^Pic in L at every d∈B_gen.

## 8. Passage to relative movable classes and an actual lattice

The image p(M) equals the image of E_F^Pic. One inclusion follows by generic restriction of relatively movable Cartier classes. For the other, take an actual effective rational Picard class on F and a basepoint-free Cartier multiple, using §6. Close one divisor in that generic system horizontally on X and call it D_X. It is effective, has no vertical component, and is Q-Cartier. The canonical section of a Cartier multiple of D_X excludes every vertical prime from its relative fixed locus. A horizontal prime cannot be relatively fixed either: on the generic fibre the complete system is generated, and its sections spread over an open of the base. Thus that Cartier multiple is relatively movable. It maps to the original Picard class in L. Finite positive sums prove the equality. In particular (1.1) concerns this actual relative movable cone, without having invoked a geography theorem to identify it with closed Mov intersect Eff.

For the lattice assertion, let E be the subgroup of Aut_K(F,Delta_eta) extending to actual coefficient-preserving pseudo-automorphisms of X. The separate extension manuscript proposes its finite index. Its action preserves the integral Weil numerical lattice on V. To justify this lattice, choose a smooth projective resolution W→X. Pushing forward a numerically trivial line bundle is relatively numerically trivial: its exceptional difference from the pullback of its pushforward vanishes by the same two-sided negativity calculation as §3, and degrees descend by lifting curves. Thus the pushforward of NS(W) is a finitely generated group of integral Weil numerical classes containing every prime class. It spans V_Q and is a full lattice. Projection along rational T gives a lattice on L preserved by actual small maps.

The image of E intersect D_bar(K), where D_bar is the characteristic abelian translation image on F, is a normal finite-index lattice in the numerical kernel on L by the separate connected-Picard lemma. For any such element a, a fixed multiple lifts to a point of D(K), since D→D_bar is a K-isogeny. Formula (7.2), divided in the rational vector space, therefore holds for it as well. Evaluation at H identifies its faithful shear operator with its displacement z∈U_0, because T_H=1. These z lie in the projected integral Weil lattice, and they span U_0 since a finite-index subgroup of D(K) extends. Hence they form a full lattice Lambda_bar. All translations by T_d Lambda_bar are actions of actual maps of X.

No infinite affine subgroup of Aut^0(F) is being declared finite. Its possible trivial action on Picard classes has already been accounted for in the separate lemma. No unproved lifting of all downstairs automorphisms to U is needed either.

## 9. Remaining domain obligations

With these exact statements reviewed, the multi-form Voronoi construction in the Boss1 canonical proof, §6, has the same algebraic inputs: a rational positive operator pencil, exact finite-sum affine fibres, a full normal actual translation lattice, and a finite extension for the faithful numerical kernel. A fresh proof must still verify the full group's pencil conjugation and section cocycle, each rational face radical, the finite Dickson inequality argument and finite stabilizer cut. The generic ordinary chamber must come from the actual coefficient-preserving extendable group, using the finite-index ramification subgroup and the generic-extension lemma.

Passing from L to V also needs finite geography on the exact effective cone, and the argument that the kernel on V is finite. The nef-domain and actual normal weak-model/contraction target conclusions need their separate section-algebra and face arguments, particularly for non-Q-factorial targets. These steps are not replaced by (1.1). The source Q-factoriality and the given arithmetic generic quotient remain essential scope restrictions here.

The antecedent [Boss1 canonical abelian-generic proof](../../../../archives/morrison-kawamata-cone/state/abelian_generic_klt_cone_domains.md) has SHA256 `57fe201fc9e2c0ba4faf5364bf9759d7fc7620e19d52b54394dc395002efee03`. This candidate introduces quotient-specific constructions and retains its debts explicitly. The complete arbitrary-dimensional absolute and relative Morrison–Kawamata A+B+C mission remains OPEN.
