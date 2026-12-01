# Main proposal: finish the global cones of the original elliptic scroll fourfolds

Boss1, RUN ultimate-boss1-20261129. This is a new mathematical proposal by `/root` for fresh informed-b round 028. It is **not yet an independently reviewed theorem**. If the next researcher uses the contraction or cone arguments below, Main is a mathematical coauthor of that resulting argument. This note does not alter the isolated line, and it does not add a completed research round.

## 1. Exact starting family and the point of the next attempt

Use the actual two original fourfolds in [B27](../informed-b/anticanonical_pencil_degree_one_two_elliptic_scrolls_r27.md), final author source SHA-256 `0d65ca0df171ba3e721f37769f6d629755ebb1cde97ba21706e6549a8d654a00`, 36,269 bytes. That new source awaits its own full different-author bearing review. The following proposals depend on its stated original construction, rather than on a local analytic surface alone.

Let V be the smooth degree-one or degree-two index-two weighted del Pezzo threefold with ample Cartier H, rho(V)=1, K_V=-2H and H^3=d in {1,2}. On T=P_V(O+H+H), in the quotient convention, let xi=O_T(1). The smooth fourfold U is the prescribed member of |2xi+H| with equation

    w a^2 + a b Q_b + a c Q_c + b^2 C_bb + b c C_bc + c^2 C_cc = 0.

Here b,c are sections of D=xi-H=-K_U. Their complete ring is C[b,c], with scheme base Z=(b=c=0)=(w=0) inside the zero section V_0. The surface Z is normal integral, with one simple elliptic point of degree d. On U, H|Z is ample and xi|Z=O_Z. The given real-labelled boundary is Delta=lambda P_b+(1-lambda)P_c for distinct smooth pencil members and 0<lambda<1. The original pair is klt and K_U+Delta is R-linearly trivial. Keep these actual labels throughout.

The two concrete examples show that an exclusion of every positive-genus exceptional centre cannot be the route. The immediate goal is to compute their actual nef and effective closed movable cones, the numerical images of the actual labelled groups, and unmarked models and contraction targets. This would settle A/B/C for these explicit families only. The unrestricted parent remains open.

## 2. Two contractions already visible on U

First check the following directly on the complete coordinate systems, including connected fibres and Stein normal targets.

1. The projection U to V has plane-conic fibres. It is surjective, and its generic conic is geometrically integral for the stipulated general coefficient choice. The semiample H has Iitaka dimension three. If a special coefficient choice changes connectedness, take the exact Stein factor rather than identifying it silently with V.
2. A high multiple of xi gives a birational morphism c:U to W, with normal Stein target, contracting exactly Z to one point. On T, the corresponding morphism contracts its zero section V_0; off V_0, high adjacent powers of H recover the base coordinates, the ratio b:c, and the remaining fibre coordinate a. This needs the full recovery argument for the rank-three scroll, not just the rank-two member calculation already in B27.
3. Since rho(U)=2, the curves in a general conic fibre and curves in Z are independent. Their degrees show Nef(U)=cone(H,xi), provided the preceding morphisms have the claimed exceptional sets. Both rays are semiample. The small contraction c is D-negative, as D|Z=-H|Z.

The fact that xi is big follows from birationality of c; it is not an extra positivity assumption. A connected Z is enough for the exceptional fibre of its Stein contraction to be one point.

## 3. Construct the other small model from the actual graph

Let p:B=Bl_Z U to U be the graph of the complete pencil, f:B to P1, and F=f^*O(1). The regular sequence b,c gives E=Z x P1 as its exceptional Cartier divisor, and

    p^*D = E+F,                 K_B = p^*K_U+E = -F.

At the singular point of Z, choose one smooth pencil member as a regular ambient parameter. The incidence equation is the actual hypersurface F_Z(x,y,z)=s v, so B is normal and is smooth except possibly at the one corresponding incidence point. Check this for both d=1,2 and the actual local analytic changes. The formula for K_B is the Cartier adjunction formula on this incidence, even before choosing a resolution.

Consider the projective morphism (c p,f):B to W x P1 and let q:B to U_plus be its Stein factor. Its fibres should be precisely the connected Z x {t} inside E, and points outside E. Therefore q contracts E to a curve C_plus=P1; U_plus to W is small, with exceptional curve C_plus. The birational map U dashed-arrow U_plus is an isomorphism in codimension one. The pullback of the two factors gives semiample classes xi_plus and F_plus on U_plus, and strict transform should identify

    D_plus = F_plus,            H_plus = xi_plus-F_plus.

This graph construction is the proposed contraction. A different construction using the double cover of V x P1 with branch A_t^2-4w Q_t does **not** by itself contract Z: over w=0 one sheet still carries a copy of Z. It must not be substituted for the morphism just defined.

Important unpaid checks are projectivity and normality of U_plus, the exact fibres and isomorphism off E, and Q-factoriality. A possible direct Q-factoriality argument is as follows. Smooth Fano V has Pic^0=0. Its Picard rank is one, and H^3=1 or 2 should force H to be primitive after verifying torsion-freeness. Smooth ample Picard restriction then gives Pic(U)=Z H+Z xi. Alternatively Pic(U)_Q=N^1(U)_Q with these two generators may suffice. Every Weil divisor on U_plus corresponds, under the small map, to a divisor on smooth U, and a rational multiple of its class is a rational linear combination of H and xi. Both transforms are Cartier, because xi_plus and F_plus descend. This would prove Q-factoriality; explain why numerical equivalence alone has not been mistaken for Q-linear equivalence.

The canonical and boundary claims should be proved on this same graph. The transformed canonical Weil divisor is -F_plus, a Cartier class, and hence q is crepant for K. The actual strict transforms of P_b and P_c are f-fibres on B. Since their coefficients sum to one, p^*Delta equals their strict transform plus E. Thus

    K_B+Delta_B = p^*(K_U+Delta) = q^*(K_U_plus+Delta_plus).

This should prove klt of the actual labelled pair on U_plus directly from the original klt pair. It avoids an unproved assertion that the unlabelled target is terminal. In fact the crepant divisor E indicates a canonical, nonterminal target for K alone if the graph is canonical. Record that distinction.

## 4. The two chambers and the actual numerical groups

The hoped-for formulas are

    Nef(U)       = cone(H,xi),
    Nef(U_plus)  = cone(xi,D),
    Eff(U)       = closure(Mov(U)) = cone(H,D),
    xi           = H+D.

Here Eff is the ordinary effective cone of finite nonnegative combinations, not its closure. Both endpoints H and D are actually effective and movable. The pseudo-effective cone of a projective variety is pointed in this two-dimensional space. Because H and D are independent nonbig classes and their sum is big, they should be its two boundary rays. This supplies the closed effective cone equality, including all real points, without assuming that every nef boundary is effective in an unrelated model. On U_plus, xi_plus is supported by its small morphism to W, and F_plus by its morphism to P1; appropriate actual curves should show that these are its two nef boundaries.

If these assertions hold, the two semiample chambers cover the entire movable cone. Verify Pic_Q=N^1_Q and the projective Q-factorial small modification first, then apply the original Hu--Keel definition and its consequences. The source checked by Main is [Hu--Keel, arXiv:math/0004017v1, Definition 1.10 and Proposition 1.11](https://arxiv.org/pdf/math/0004017). It gives the precise finite-chamber and rational-contraction conclusion once its definition is satisfied; it does not prove the proposed geometric construction.

The actual coefficient-preserving and support-preserving pseudo-automorphism groups preserve the ordinary movable cone. Integral lattice automorphisms preserving two rational extreme rays can only fix the primitive generators or exchange the rays. Iitaka dimensions kappa(H)=3 and kappa(D)=1 should exclude exchange: section spaces are preserved by an isomorphism in codimension one, and Pic_Q=N^1_Q is needed to remove a possible invisible twist. Thus both faithful numerical group images should be trivial, without claiming that the groups themselves are finite or trivial. The same conclusion for automorphisms follows either by restriction or by their preservation of the nef cone. If this is correct, the entire respective rational cone is an ordinary fundamental domain for the actual group image. No enlargement to a convenient arithmetic group is involved.

## 5. Relative cones and unmarked targets are part of the attempt

For each actual surjective projective f_0:U to S, compute N^1(U/S) by degrees on curves contracted by f_0. Do not replace it with an unproved quotient by pullbacks from S. A possible reduction is to the face of the absolute semiample nef cone containing f_0^*A for an ample A on its projective image, followed by the actual Stein factor. Positive combinations of H and xi are ample; the two boundaries give the conic morphism and c. A finite final map out of the Stein base contracts no additional curves. Check the use of projectivity of S or its image in every step.

The resulting candidate table for U is:

| Connected Stein contraction | Relative space | Effective nef cone | Effective closed movable cone |
| --- | --- | --- | --- |
| to a point | N^1(U)_R | cone(H,xi) | cone(H,D) |
| conic map to V | R[xi], H=0 | nonnegative ray | nonnegative ray |
| small map c to W | R[H], xi=0, D=-H | nonnegative H ray | the whole line |
| finite morphism | zero space | {0} | {0} |

In the conic row an effective divisor has nonnegative degree on a general moving fibre, giving one useful proof of the effective half-line. In the small row H and D are actual globally movable effective classes of opposite nonzero relative signs. This yields a concrete degenerate relative movable cone, with no need to throw away its lineality. The group images over S are subgroups of the already trivial absolute numerical image, provided the actual relative action is verified to be induced by the natural quotient on contracted curves. Repeat the relevant rows for U_plus if claiming the models' relative versions as well.

For C use exactly the unmarked notion in [Li 2309.04673v1, Conjecture 1.1 and section 2.2](https://arxiv.org/html/2309.04673v1). Its minimal models include the weak-log-canonical targets in that source, not only Q-factorial small models. A two-chamber calculation alone must not be misreported as two and only two such targets. The candidate fan has two two-dimensional chambers, three nonzero rays H,xi,D, and its zero face. It suggests normal rational-contraction targets U, U_plus, V, W, P1 and a point; determine which are birational minimal targets, which are regular contractions from the original U, and which only arise from its other model. Prove uniqueness up to the required isomorphism, also over a fixed S. In particular U and U_plus may be the only Q-factorial small models while W is an additional non-Q-factorial minimal target. Check the actual canonical and labelled adjoint descent before including W.

Finiteness over S needs a direct factorization/section-ring argument or a precise theorem for relative Mori dream spaces. An absolute finite list of isomorphism classes is insufficient if different morphisms to S have not been identified. Li's Lemma 2.1 may help reduce a weak model to a Q-factorial small model and a crepant morphism, but its hypotheses and the precise coefficient conventions must be checked.

## 6. Boundaries of this proposal and continuation

The author in B27 proposed an additional A1 point together with the degree-one elliptic point as the next local target. Preserve that unattempted target. The present Main choice prioritizes the global cone problem because it directly tests every A/B/C interface on examples that actually meet the original fourfold hypotheses. It need not consume a separate research round for each lemma or table row.

If the graph or Q-factorial descent fails, identify the precise failed assertion and produce an explicit fibre, Weil divisor or class witnessing it; do not replace the target by a smooth approximation. If the two-chamber theorem succeeds, ask which hypotheses generalize beyond these two scrolls and select the first remaining genuinely nonpolyhedral original model. No outcome here closes the arbitrary-dimensional, arbitrary-rank, absolute and relative MKC-ULTIMATE parent.
