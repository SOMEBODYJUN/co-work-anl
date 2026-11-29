# Finite birational Wehler actions, equivariant wall models and their actual quotient cones

Main R008 candidate by `/root`. This is a proposed extension of the frozen A007 diagonal-torsor construction, not a review of that construction. Its new inputs are the finite tree action, a Cartier descent argument through necessary wall contractions, and the resulting effective-cone reduction. Both this deduction and the A007 dependency require different-author review. No unrestricted Calabi–Yau cone theorem is asserted.

## 1. The class of actions and the proposed conclusion

Let `k` have characteristic zero, let `L/k` be finite Galois, and put

\[
 Z=Q\times_L\prod_{\alpha\in I}W_\alpha.
\]

Here `Q` is a torsor under an abelian variety over `L`. Each `W_alpha` is a smooth geometrically integral hypersurface of multidegree `(2,...,2)` in `(P^1_L)^(n_alpha+1)`, with `n_alpha>=3`. For every omitted coordinate, the common zero scheme of its three quadratic coefficients has geometric codimension at least three. These are exactly the marked Wehler hypotheses used in A006/A007. Empty products and a zero-dimensional torsor are allowed.

Suppose a finite group `G` acts **birationally and semilinearly** on `Z` and maps onto `Gal(L/k)`. No factorwise action is assumed. Section 2 proves that every such map is small and decomposes as a product of marked deck words followed by a regular torsor map and regular isomorphisms permuting whole Wehler factors. Thus a factorwise action on their chamber trees is a conclusion from the geometry of this product. The common geometric and arithmetic coupling may be arbitrary. Remove an ineffective kernel.

**Candidate theorem.** After conjugating this action by a product of actual Wehler deck words, there is a `G`-equivariant projective small crepant morphism

\[
     Z\longrightarrow Y=Q\times_L\prod_\alpha V_\alpha
\tag{1}
\]

where each `V_alpha` is either `W_alpha` itself or the normal Stein double-cover target of one omitted-coordinate projection. The group acts regularly on `Y`. If `X/k` is its geometric quotient followed by arithmetic descent and `B` is the finite-quotient branch boundary, then:

1. `X` is projective, normal, **Q-factorial over k**, geometrically klt as a pair with `B`, and `K_X+B~Q0`.
2. On this one `X` there is a rational polyhedral cone `Pi` with actual semiample Cartier generators over `k`. A regular subgroup `J_A` and a commuting subgroup `J_W` of actual coefficient-preserving small self-maps satisfy
   \[
   J_A\Pi=\operatorname{Nef}(X)\cap\operatorname{Eff}(X),\qquad
   J_AJ_W\Pi=\operatorname{Eff}(X)
       =\operatorname{cone}\{\text{actual movable effective Cartier classes}\}.
   \tag{2}
   \]
   All cones in (2) use finite real sums, including irrational coefficients.
3. Both full faithful numerical groups of `(X,B)` have ordinary rational polyhedral domains on their corresponding actual effective nef and effective closed-movable cones.

The assertion about Q-factoriality is over the given field. A wall can be forced only by arithmetic descent, and the geometric base change of `X` need not be Q-factorial. For the absolute complex case the two notions coincide. Nor is `Y` asserted Q-factorial: the specified wall factors are non-Q-factorial. It is the invariant Weil divisor calculation below that makes their quotient Q-factorial.

The construction is a statement about the displayed birational quotient and the particular model it produces. It does not assume that an arbitrary chosen projective model of its invariant field already has these properties. For an original complex compact fibration whose **actual arithmetic generic pair** is isomorphic to this constructed `(X,B)`, (2) is a new input to the separately reviewed A006 finite-semiample-block implication. This does not cover arbitrary strict Calabi–Yau generic fibres.

## 2. The chamber tree and all actual factor maps

Write `m=n+1` for the number of rulings of a single factor, and `H_i` for their line bundles. Lefschetz gives

\[
 \operatorname{Pic}(W_{\bar k})=\bigoplus_{i=1}^m\mathbb Z H_i,
 \qquad\operatorname{Pic}^0(W_{\bar k})=0,
 \qquad\operatorname{Nef}(W_{\bar k})=\sum_i\mathbb R_{\ge0}H_i.
\]

The omitted-coordinate involution `s_i` is an actual small map, with

\[
 s_i^*H_i=-H_i+2\sum_{j\ne i}H_j,
 \qquad s_i^*H_j=H_j\quad(j\ne i).
\tag{3}
\]

For an effective class `sum a_i H_i`, the ruling intersection gives `a_i+a_j>=0` for each distinct pair. Thus at most one coefficient is negative and its reflection strictly lowers the total height by `2(n-1)a_i`. For any fixed finite real effective expression, the heights of its transformed integral effective summands are nonnegative integers and are individually bounded by the initial total height divided by their positive weights. There are finitely many tuples of these heights. The reflection reduction therefore terminates for all such real classes. This is the direct proof in A006; the published integral Wehler calculation supplies (3), with the height checked from the matrix. [A006 arithmetic proof](../informed-a/arithmetic_wehler_quotient_blocks_r006.md) · [Cantat–Oguiso, §§3–4](https://arxiv.org/pdf/1107.5862).

The deck words give the universal Coxeter group

\[
             U_m=\mathop{*}_{i=1}^m\langle s_i\mid s_i^2=1\rangle.
\]

Here faithfulness and separation require no generic automorphism hypothesis. A nonempty reduced word takes a strictly positive vector to one with a negative pivot `-b` and all other coordinates greater than `b`. Reflecting at a different pivot `c>b` makes that pivot negative, while the former negative entry becomes `2c-b>c`. Induction proves that a nonempty reduced word cannot preserve the ample orthant. A regular isomorphism of two marked factors permutes their primitive nef ruling rays, so it permutes the corresponding generators by conjugation, by uniqueness of the nontrivial automorphism of the quadratic projection extension.

Every actual small semilinear map between two of these factors is a deck word followed by a regular semilinear isomorphism. To see this, transport an ample integral class from its source. Its image is an actual effective class on the target; a target deck word makes that image nef. A small map which takes an ample class to a nef class is an isomorphism. For this last assertion use the two negativity inequalities for the actual strict-transform divisors on a graph, then the equality of their pullbacks. The resulting inverse is a morphism, and no nontrivial small projective morphism can have a Q-factorial target: a relatively ample divisor would be a rational Cartier pullback. This is also the ample-to-nef argument in the A006 full-group proof. Thus, for a self-map,

\[
                   \operatorname{PsAut}(W)=U_m\rtimes\operatorname{Aut}(W)
\tag{4}
\]

as actual groups, with the stated permutation action on `U_m`. The intersection is trivial by the preceding positive-vector argument. The regular group is not being replaced by its numerical image in (4); any regular kernel remains a vertex stabilizer. The same unique decomposition gives an action of actual isomorphisms between different factors on their chamber trees. [A006 full-group argument](../informed-a/symmetric_wehler_targets_r006.md).

### Why an arbitrary birational map of the entire product has this form

First, any birational self-map of the smooth projective `Z` is small. Its canonical line is trivial. Birational invariance of global top forms identifies a nowhere-vanishing form on each side up to a nonzero constant. On a common resolution, the zero divisor of its pullback is exactly the effective relative canonical divisor for each projection. Every exceptional prime of a birational morphism to a smooth variety has positive coefficient, whereas a nonexceptional prime has coefficient zero. Equality of these zero divisors shows that neither direction contracts a divisor. This argument also applies to a semilinear map after its indicated change of constants.

Write `P=product W_alpha`. Its Picard and Albanese varieties vanish. Consequently every geometric line on `Q times P` is an exterior tensor product of a line on `Q` and the ruling lines, and the same holds numerically. An effective integral line has effective factors by Künneth. Its abelian factor is nef, since a general translation of an effective abelian divisor avoids containing any prescribed curve. Apply the preceding finite reflection reduction to all its Wehler factors. Thus every actual effective class on the entire product can be made nef by a product of its deck words, without changing the abelian class.

In particular, for an arbitrary small self-map `phi` of `Z`, apply this reduction to the strict transform of an ample effective integral divisor. The composite of `phi` with the resulting product word takes an ample class to a nef class and is therefore regular by the ample-to-nef lemma. All deck words are defined over `L`, so an isomorphism proved after algebraic closure descends to the given field. We have reduced all birational maps of the entire product to its regular automorphisms, not just maps initially presented factorwise.

We determine those regular maps. After choosing a geometric origin on `Q`, the Albanese map of `Z` is its projection to `Q`. A regular automorphism induces an affine automorphism of this Albanese torsor. Remove this map on the first factor. The remaining automorphism is a family of automorphisms of `P` parametrized by the connected variety `Q`. The automorphism scheme of `P` has zero-dimensional identity component: indeed `H^0(T_{W_alpha})=H^0(Omega^{n_alpha-1}_{W_alpha})=0`, by contraction with its top form and Lefschetz, and hence `H^0(T_P)=0`. The family is therefore constant. This proves the split description between `Q` and `P`, including any torsor translations. In characteristic zero the Lefschetz/Hodge calculation is valid by descent of the finite defining data to an embedded finitely generated field.

It remains to identify the regular maps of `P` without assuming that its factors have no unexpected isomorphisms. Its Picard lattice has the primitive ruling basis and its nef cone is the orthant. A regular map permutes these primitive rays. For any set `J` of ruling labels, the generated line with class `sum_{v in J} H_v` has Iitaka dimension

\[
       r(J)=\sum_\alpha\min\bigl(|J\cap I_\alpha|,n_\alpha\bigr),
\tag{4a}
\]

where `I_alpha` is the full set of `n_alpha+1` labels of that factor. Indeed a projection of `W_alpha` onto any proper subset of its coordinates is surjective, since the residual positive-degree hypersurface in the remaining projective product is nonempty. The full coordinate embedding has dimension `n_alpha`. Products and the Segre embedding give (4a). The minimal sets with `r(J)<|J|` are exactly the whole blocks `I_alpha`. Since a regular map preserves these Iitaka dimensions and literal ruling lines, it permutes those blocks. Each individual ruling system has exactly two sections: restrict its ambient ruling sequence; the term of degree minus one in its own coordinate has no cohomology. Thus its complete system is the coordinate map to `P^1`. Their product embeds each `W_alpha`. An automorphism preserving the ruling blocks is consequently a product of regular factor isomorphisms, with their block permutation. This description is intrinsic and descends, including for semilinear maps.

We have therefore proved that every birational map of `Z` has the factorwise description needed below. More precisely its deck part is in `product U_{n_alpha+1}`, its regular part is an affine torsor map times regular factor isomorphisms, and the decomposition is unique because a nontrivial deck word in any factor cannot preserve the ample orthant. Conjugation permutes the deck generators according to the transported rulings. In particular **every finite birational group** in §1 has a genuine action on the following product of trees.

Define the tree `T_alpha` with vertices `U_m` and edges `{v,v s_i}`. It is a tree because the free product has a unique reduced word. A map `u a` as in (4) acts by `v -> u a(v)`. The stabilizer of the identity vertex is the regular group. The setwise stabilizer of the standard edge `{1,s_i}` consists of

\[
                  \langle s_i\rangle\times\operatorname{Aut}(W)_i,
\tag{5}
\]

where the second group preserves the ruling label `i`. The edge is reversed exactly when the first factor is `s_i`. Formula (3) then negates the `i`th coefficient. These descriptions hold for the semilinear stabilizers as well, interpreting their regular parts as semilinear isomorphisms.

## 3. Choosing only necessary walls

The given finite `G` acts on the product of these trees, allowing factor permutations. The following elementary construction avoids imposing an unnecessary contraction.

For one representative `alpha` of a factor orbit, restrict to its finite stabilizer `G_alpha`. The convex hull of the finite orbit of a vertex is a finite invariant tree. Its centre is a vertex or an unoriented edge. If the centre is an edge and the group fixes both endpoints, choose one endpoint. Otherwise the edge is actually reversed by an element of `G_alpha`. In all cases we obtain an invariant cell `C_alpha` which is either a vertex or an edge **with a reversing element in that factor stabilizer**. Transport this cell to all factors in its orbit. The choice is well defined because `G_alpha` preserves the cell.

Conjugate by a product of deck words so each chosen vertex becomes `1` and each chosen edge becomes `{1,s_i}` for a specified `i=i_alpha`. All words are actual maps over `L`, since the marked projection involutions are defined there. The resulting semilinear action preserves this product cell. It maps vertex factors to vertex factors and edge factors to edge factors. In a vertex factor its component is regular. In an edge factor its component is regular up to one omitted-coordinate involution, by (5).

An edge is used only when its factor stabilizer has a reversing element. This condition will force the missing coefficient to vanish for every invariant Weil class. A generic fixed point in a product of trees would not by itself justify that conclusion. The example in §8 shows why retaining the condition matters.

## 4. The actual wall targets

For a chosen `i` write the equation of `W` as `a x_i^2+b x_i y_i+c y_i^2=0` over

\[
         P_i=(\mathbb P^1)^{m-1},\qquad
         \mathcal L=\mathcal O_{P_i}(2,\ldots,2).
\]

The Stein factor `V_i` of `W -> P_i` is normal. Pushing the hypersurface sequence through the `P^1` projection gives a rank-two locally free algebra with trace decomposition `O_{P_i} + L^{-1}`. Thus `V_i -> P_i` is a finite flat double cover. Its dualizing line is the pullback of `K_{P_i}+L`, hence is trivial. The map `p_i:W -> V_i` is small: the only positive-dimensional fibres lie over `a=b=c=0`, whose inverse image has codimension at least two by the assumed codimension-three condition. This map is projective, crepant and birational. Since `W` is smooth, `V_i` is terminal, in particular klt. Its deck involution is regular and realizes `s_i` on the common function field.

The common coefficient locus is nonempty. Otherwise the three coefficients would give a nowhere vanishing section of `L^{\oplus3}`, contradicting its nonzero third Chern class on `P_i`, of dimension at least three. A complete `i`th ruling is therefore contracted, so `p_i` is nontrivial. It cannot have a Q-factorial target by the relatively ample divisor argument above.

Most importantly, strict transform identifies its Weil classes with the line bundles on `W`, and its actual Cartier subgroup is

\[
 p_i^*\operatorname{Pic}(V_{i,\bar k})
                =\bigoplus_{j\ne i}\mathbb Z H_j
                \subset\operatorname{Pic}(W_{\bar k}).
\tag{6}
\]

Necessity follows by intersection with the contracted ruling curve, on which `H_i` has degree one and all other `H_j` have degree zero. Sufficiency is literal line-bundle descent: the other ruling lines pull back from `P_i`, and `Pic(W)` has no further classes. There is no Picard-flat correction on this factor. Equality of two pullback lines descends using `p_{i*}O_W=O_{V_i}`. Thus (6) concerns Cartier divisors, not merely numerical classes.

A regular factor isomorphism preserving the omitted ruling carries the projection and its Stein algebra to the transported one. Together with the regular deck involution, (5) therefore descends to a regular action on the chosen wall target. The product gives (1), with the full `G` action regular on `Y`.

## 5. Why the quotient is Q-factorial

Over an algebraic closure, the original smooth product has

\[
 \operatorname{Pic}(Z_{\bar k})
       =\operatorname{Pic}(Q_{\bar k})\oplus
                     \bigoplus_{\alpha,j}\mathbb Z H_{\alpha j}.
\tag{7}
\]

There are no mixed Picard terms, since each Wehler factor has zero Albanese and Picard variety. As (1) is small, every integral Weil divisor on `Y` has a Cartier strict transform on `Z`, with the literal decomposition (7). Its class descends to a Cartier class on `Y` if all the coefficients `a_{alpha,i_alpha}` at the contracted labels are zero; its abelian line and all its remaining ruling lines are already lines on `Y`. This sufficient condition follows from (6) and equality in the divisor class group, so it handles every Weil divisor with these coefficients.

Now let `D` be an arbitrary integral Weil divisor on the quotient `X/k`, and pull it back as a Weil divisor to `Y`. Its strict transform on `Z` is invariant under the complete semilinear `G`. For each contracted factor `alpha`, choose the reversing element of `G_alpha` furnished in §3. It preserves that factor and its distinguished label. Its action on this coefficient is multiplication by minus one; the regular part preserves the distinguished coefficient, and the abelian component contributes no mixed term by (7). Hence

\[
                         a_{\alpha,i_\alpha}=0.
\tag{8}
\]

Consequently the geometric pullback of `D` is Cartier on `Y`. Cartierness descends by faithful flat base change from the algebraic closure to `L`. Finally let `q:Y -> X` be the finite map, including the extension of constants. A Cartier equation for `q^*D` can be chosen on a neighborhood of the finite semilocal fibre over any given point of `X`: an invertible module over a semilocal ring is free. Shrink this neighborhood and take the field norm of the equation. Its Weil divisor is `(deg q)D` there. Thus `(deg q)D` is Cartier locally at every point of `X`.

This proves Q-factoriality and gives one **uniform** Cartier denominator `deg q` for all integral Weil divisors on `X`. It does not use Q-factoriality of `Y`, nor does it assert its preservation under an arbitrary finite or étale pullback. Arithmetic reversing elements suffice for (8) for divisors over `k`; after changing the ground field they may no longer be part of the stabilizer, which explains the field qualification in §1.

The finite projective quotient exists by a product of translates of an ample line on `Y` and its invariant section ring; arithmetic descent is compatible. Each wall has trivial canonical line and klt singularities. The finite canonical formula, with inertia coefficients `1-1/e`, gives `K_Y=q^*(K_X+B)` after the separable extension of constants. Finite log discrepancy comparison gives klt of `(X,B)`, also geometrically, and the norm of a trivializing pluricanonical section gives `K_X+B~Q0`.

Pullback also identifies `N^1(X)_Q` with the `G`-invariant numerical subspace of `N^1(Z)_Q`. Injection follows by curve projection. For surjectivity, an invariant rational class satisfies (8); its representative on a sufficiently large finite normal field is a rational Cartier class on `Y`. Push down a representative and take a Cartier multiple downstairs. The finite pull-push formula averages it to a positive multiple of the invariant class. In this fixed subspace the wall reflections act trivially, since the coefficient they could negate and use for their shears is zero. The remaining action on the ruling labels is a permutation action on the surviving labels.

## 6. A finite actual semiample orbit cover

Let `I_e` and `I_v` denote the contracted and uncontracted factor orbits. An actual effective class on `X` pulls back to an effective class on the smooth product `Z`; Künneth with (7) makes each integral factor class effective. In a contracted factor its distinguished coefficient is zero by (8). The tests `a_i+a_j>=0` therefore imply

\[
              a_{\alpha j}\ge0\quad(\alpha\in I_e, j\ne i_\alpha).
\tag{9}
\]

Thus no negative coefficient needs to be folded in a contracted factor. This is essential: the other reflection generators there need not centralize its chosen wall involution and are not being descended.

On uncontracted factors the finite group acts by regular semilinear maps, hence by permutations of their ruling labels. If an invariant real effective class has a negative coefficient there, its whole label orbit is negative. The pairwise tests exclude two such labels in one factor. Their deck involutions consequently commute across factors. Their product `w_O`, extended by the identity on every contracted factor and on `Q`, commutes with the full `G` action. It is an actual small map of `Y`, and its finite quotient is an actual small map of `X`. Intersecting the finitely many relevant big opens verifies smallness after quotient. These maps preserve branch coefficients because they carry divisorial inertia groups to the corresponding groups. Let `J_W` be their descended group.

The sum of heights over uncontracted factors decreases strictly at each negative-orbit fold. For a fixed positive finite real combination of integral effective divisors, the transformed individual heights remain nonnegative integers bounded by the initial total divided by the fixed positive weights. The process therefore terminates. Contracted coefficients stay nonnegative and unchanged throughout. This proves the finite-sum real reduction on the Wehler part, not only a reduction of rational interior points.

The abelian part is handled by the exact arithmetic affine-centralizer argument in frozen A007. That argument uses only the finite semilinear torsor action. It first recentres all affine cocycles into one torsion group, then chooses a larger level detecting the finite kernel of the numerical origin-preserving representation. A unit fixing that torsion group and centralizing numerically actually centralizes every affine map. Its image is of finite index in the invariant abelian cone centralizer furnished by Gachet's Theorem 1.8. The resulting group acts regularly on `Q`, trivially on all the `V_alpha`, and commutes with the full `G` and `J_W`. It therefore descends to `J_A`. A finite cone `Theta_A` of invariant rational nef rays covers the entire actual finite-sum abelian effective part. No assumption about a well-clipped whole Wehler cone is used. [A007 actual torsor centralizer](../informed-a/diagonal_torsor_wehler_centralizers_r007.md) · [Gachet v4, Theorem 1.8](https://arxiv.org/html/2504.01753v4).

For the Wehler part, take the orbit sums of all surviving labels: every coordinate for `I_v`, and all labels other than `i_alpha` for `I_e`. The corresponding lines are generated on `Y`, including the wall targets because they come from their finite-cover bases. Each generator of `Theta_A` likewise has a generated geometric representative after a multiple, including degenerate abelian polarizations, as in A007. Extend representatives to a finite normal field, push down effective members, and use the uniform Cartier denominator from §5. Pullback of the resulting line is a tensor of the conjugate generated lines. A section avoiding a finite geometric quotient fibre exists over the infinite algebraic closure. Multiplying its translates gives an invariant section of a fixed power nonzero on that fibre. Flat base change descends generation to `k`. Thus these are **actual** semiample generators on `X`.

Let `Pi` be the cone they generate. The two reductions prove the second equality in (2). Conversely each group transform of a semiample generator is a movable effective Cartier class after a multiple, since `X` is Q-factorial and the maps are small. If the starting class is nef, finite pullback and then (1) make it nef on `Z`, so all its uncontracted coordinates are already nonnegative. Only `J_A` is required. This proves the first equality in (2).

## 7. Ordinary domains and the limits of the construction

The full numerical groups preserve lattices. For the small group use the numerical image of integral Weil divisors on `X`. Section 5 places it between the Cartier lattice and its rescaling by `1/(deg q)`. Strict transform preserves this lattice; numerical compatibility on a Q-factorial source follows from a common resolution. The regular group preserves the Cartier lattice.

Both target cones in (2) have ample interior directions and pointed closure. In the pullback coordinates their closure lies in the direct sum of the pointed abelian nef cone and the cones given by every pairwise inequality `a_i+a_j>=0`; contracted factors satisfy the stronger (9). A vector and its negative satisfy the pairwise inequalities only when all coordinates in a block with at least three labels vanish. Hence the closure contains no line. The actual cones are convex and contain the ample cone; their open interiors and rational hulls have the usual full dimension.

The full groups' translates of `Pi` cover these open interiors. Looijenga's polyhedral-type theorem extends this very rational cover to the rational hull, which consequently equals the corresponding actual target because the translates remain effective. Its Dirichlet construction gives an ordinary rational polyhedral domain for each faithful group. One can choose a rational centre in the dual interior with trivial stabilizer: proper discontinuity on a small compact neighborhood leaves only finitely many possible fixed subspaces to avoid. The strict comparisons on the domain interior give separation from every nonidentity **whole** translate. This is the same pointed-domain use as in A007. In numerical dimension zero use the zero cone. [Looijenga, Theorem 3.8, Proposition–Definition 4.1 and Application 4.14](https://webspace.science.uu.nl/~looij101/conepaper.pdf).

Over `C`, the already internally reviewed A006 compact-block theorem, applied with base a point and the actual cone `Pi`, then yields finiteness of the stipulated unmarked weak models and contraction targets for this class. Over a function field the same cone pays its arithmetic premise for an original compact Q-factorial klt numerical-CY source whose actual generic pair is this `(X,B)`. This application retains that theorem's full source, boundary and prescribed-base hypotheses. [A006 conditional compact theorem](../informed-a/global_semiample_blocks_domains_r006.md) · [B007 complete nonauthor audit](../informed-b/review_global_semiample_block_domains_r007.md).

Nothing in the argument constructs a chamber tree for an arbitrary strict Calabi–Yau factor. The derivation of the full factorwise action in §2 uses the exact Picard splitting, effective reflection reduction and ruling systems of these Wehler products. Those hypotheses are not available for an arbitrary Calabi–Yau decomposition. The original arbitrary-dimensional A/B/C remain OPEN.

## 8. Geometric checks and an arithmetic qualification

**One reversed edge.** Take `G=<s_i>` on a single `W`, with trivial torsor. There is no fixed vertex in its chamber tree. The necessary wall model is `V_i`, and its quotient by the regular deck involution is exactly `P_i=(P^1)^n`. The discriminant is `b^2-4ac`, a section of `L^2`. It is reduced in codimension one because the normal flat double cover is smooth in codimension one. The pair is `(P_i, (1/2)Disc)` and its adjoint is rationally trivial. Its actual effective nef cone is the ruling orthant. This test both uses a non-Q-factorial intermediate wall and has a Q-factorial final quotient. Its construction does not require the original birational involution to become regular on the original smooth `W`.

**A transported edge that must not be collapsed.** On `W^2` take

\[
                     h(x,y)=(s_i(y),s_i(x)).
\]

This is an involution. For the ample class `u=sum_j H_j`, put `v=s_i*u`. It is an actual movable effective class, with coefficient `-1` at `i` and `3` elsewhere. The exterior-sum class `(u,v)` is invariant under `h`, and its two distinguished coefficients are `1,-1`. Thus invariance alone would not force them individually to vanish. The action is conjugate to the ordinary swap by `(1,s_i)`, which takes this class to `(u,u)`. The factor stabilizer is trivial and §3 chooses vertices, not edges. Its regularized quotient is the known `Sym^2 W`. Contracting both displayed `i` walls merely because their product has a fixed midpoint would lose genuine invariant divisor classes. The factor-stabilizer construction prevents that mistake.

**A free quotient with a non-Q-factorial étale cover.** Let `E/C` be an elliptic curve, let `b` be a nonzero two-torsion point, and start with `(x,w)->(x+b,s_i(w))` on `E times W`. The regular wall model is `E times V_i`. Its involution is free, so the quotient is covered étale by this non-Q-factorial variety and has zero branch boundary. Nevertheless it is Q-factorial: the invariant Weil coefficient at `i` is zero, and all other literal lines descend as in §5. Its canonical class is rationally trivial. Its whole effective cone equals its nef cone, generated by the elliptic degree ray and the `n` surviving ruling rays. All generators have actual semiample multiples after quotient. In particular this is an actual complex projective case of the construction, with a nontrivial torsor coupling and no use of geometric Q-factoriality of the covering wall.

**Arithmetic walls.** Over `k=C(t)`, let `L=C(u)` with `u^2=t` and let a constant `W/C` carry the semilinear involution consisting of `s_i` and `u -> -u`. Its geometric kernel is trivial. Section 3 still chooses the reversed wall. The resulting `X/k` is the descent of `V_i` by its deck involution and is Q-factorial over `k` by §5. After adjoining `u`, it becomes the non-Q-factorial `V_i`. This is why the theorem does not assert geometric Q-factoriality for an arbitrary arithmetic reversing action. The semilinear descent is an actual finite-order action on the regular wall target, and the branch boundary over `k` is zero, since the map after extending constants is the identity. The canonical class is torsion by descent. This example concerns the constructed arithmetic quotient and does not contradict any of the quotient assertions over `C`.
