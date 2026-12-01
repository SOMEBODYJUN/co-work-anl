# Two disjoint small contractions on the nodal Halphen Fermat suspension

Informed A027. Author /root/boss2_ideas_r027, original RUN ultimate-boss2-20261129. Author candidate for independent review. The argument is over the original B=ℙ¹. It uses no general relative geography conjecture.

## 1. The example and its chambers

Take an index-two rational Halphen surface S→B as in A026, with smooth multiple fibre 2C at o, all remaining fibre supports irreducible and nonconstant j. Let s∈B be a distinct point whose fibre is an ordinary I₁. Blow up its node g:X→S. Write E for the exceptional curve, R for the strict transform of that fibre, C also for its pullback, and L=O_X(C−E). The two multiplicity-one branches of the node give two distinct transverse intersections on R∩E. The fibre is R+2E and (R²,R·E,E²)=(−4,2,−1). Choose nonzero sections τ_o,τ_s of A=O_B(1) vanishing at the two indicated points and h=τ_s/τ_o. Let ℓ,e cut out C,E. The actual section

    z_R = h (ℓ/e)² ∈ H⁰(X,2L)

has divisor R. For r=2k≥6 set σ=z_R^k. A harmless scalar rescaling gives any prescribed section with the same divisor. In the quotient bundle P_X(O^{r−1}⊕L) take

    Z : U(u)+σ v^r=0,       U(u)=Σ_{i=1}^{r−1}u_i^r.

Write p:Z→X and H=O_Z(1). The coefficients of the pair on Z are zero. The source is projective locally factorial, Gorenstein canonical, with K_Z linearly trivial. It is smooth off the vertex R_v over R. Its actual integral Cartier coordinates over B, in the order used in this paper, are

    (a,d,c),     aH+p*D,      d=(D·F)/2,      c=D·E.

Each coordinate is an arbitrary integer. Thus the b of A026 is 2d. Put δ=a+c−d. A026 proves that finite-real movement and its effective closed cone are

    P={a,d≥0, −a≤c≤d}.

Use the following actual integral rays. A letter in a chamber refers to its positive hull, including the boundary.

| Ray | (a,d,c) | Representative or construction |
|---|---|---|
| A₀ | (0,1,0) | pullback of a positive-degree line on the minimal surface |
| A₁ | (0,1,1) | pullback of a relatively nef positive-degree line on X vanishing on R |
| H | (1,0,0) | tautological hyperplane |
| J | (1,0,−1) | H+p*E |
| M | (1,1,0) | relatively nef big wall line on Z |

In particular A₀ and A₁ can use a degree-two exceptional multisection on S and, for A₁, subtract E on X. The chamber fan is

| Small model | Signs inside P | Entire nef cone |
|---|---|---|
| Z | c≥0, δ≤0 | M,A₀,A₁ |
| Z_R | c≥0, δ≥0 | M,A₁,H |
| Z_E | c≤0, δ≤0 | M,J,A₀ |
| Z_RE | c≤0, δ≥0 | M,H,J |

All four are projective Q-factorial small modifications and are pairwise nonisomorphic over B. All five rays have actual semiample representatives on the indicated models. Five additional small birational targets are non-Q-factorial, and two further birational targets are divisorial. Adding seven nonbirational targets gives eighteen distinct unmarked target varieties. The next sections prove the rings, chamber assertions and both exhaustions separately.

## 2. The uncompleted algebra of the H-flip

Let γ:Z→W be the contraction of any integral class in the relative interior of the first R wall. For instance choose (a,d,c)=(1,2,1). The proof in A026 shows that exactly R_v is contracted, to one point w. On this curve H=L|R=O(−2). The birational map is a flop for K_Z and a flip for a small effective rational multiple of a hyperplane.

The surface line A₁ contracts R and only R to a normal surface X_R over B. Denote this map by l:X→X_R and the image point by x. The morphism lp factors through γ by connectedness. Over X_R the Cartier divisor H−p*L is nef and big. On a curve above R its degree is bounded below by the minimum of −L and zero; equality for a curve dominating R forces the negative quotient and therefore the vertex. On every p-fibre H is ample. The stated bigness is on the generic p-fibre. On a curve passing above any other point of X_R the p-fibre test suffices. Relative basepoint freeness yields a morphism with exactly the same contracted curves as γ. The two connected morphisms therefore have the same target over X_R. The nonvanishing chart of the section v of H−p*L is affine on W over X_R: after a generated power, v to that power is a graded section of a relatively ample line on W. This chart contains w.

The following gives the ordinary algebra on an affine open U⊂X_R about x, before completing. Write X_U=l^{-1}U and V for that affine chart of W over U. On its inverse image by γ the line H identifies with p*L via v, and the points are vectors y_i in L satisfying U(y)+σ=0. For n≥0 put

    C_n(U)= ⨁_{I∈ℕ^{r−1}, I₁<r} H⁰(X_U,(n−|I|)L) y^I.

Products use y₁^r=−Σ_{i>1}y_i^r−σ. Tensor powers use the actual line L. The direct sum follows from the affine vector-bundle chart and monic division, including arbitrary negative coefficients of L. Sections commute with these direct sums since X_U is quasi-compact separated. Consequently V=Spec C₀(U), Γ(V,γ_*O(nH))=C_n(U), and the H-flip over V is Proj over C₀(U) of ⊕_{n≥0}C_n(U). Off w it glues by the original Cartier line on the isomorphism locus. This description uses the algebraic surface over B. The following polynomial formula evaluates its completed stalk and describes the entire exceptional fibre scheme.

## 3. The vertex algebra and the parameter of the original base

The formal completion of X along R admits coordinates that remember both points where E meets R. Its ideal powers have successive quotients O_R(4j). The restriction of formal Picard groups to R is an isomorphism since H¹(O(4j)) and H²(O(4j)) vanish for j≥1. In this formal neighbourhood the Cartier divisor E splits as two disjoint formal effective divisors E₀,E₁, each meeting R transversely at just one of the two points. Indeed its completed restriction has support at those two closed points, so the two local ideals glue separately to the unit ideal on the complement. Both O(E_i) restrict to O_R(1), hence they are isomorphic on the completion. Use their canonical sections x₀,x₁ in one such line. They have no common zero and define a morphism ρ to ℙ¹ which restricts to an isomorphism on R. With a compatible frame for L=O(−E) near R (ℓ has no zero here), this makes e=x₀x₁ and z_R a transverse coordinate z in ρ*O(−4). The induced morphism to the total space of O(−4) is a formal isomorphism along the zero section: it is an isomorphism on R and on the invertible conormal, hence on each successive quotient and each infinitesimal thickening. In these coordinates the original parameter is exactly

    h=(x₀x₁)² z.

Thus even the assignment of the base coordinate is determined. No substitution by a product after a root cover enters the calculation.

Give the ring

    T=ℂ[x₀,x₁,u₁,…,u_{r−1},z]/(U(u)+z^k)

the integer weights +1,+1, −2 on each u_i, and −4 on z. Let T_j be the weight-j part, m the cone-vertex ideal of T₀. On the chamber (x₀,x₁)≠(0,0) the quotient is the hypersurface over ℙ¹ in O(−2)^{r−1}⊕O(−4). Its formal neighbourhood of the zero section is precisely the preceding vertex chart of Z. Its character −2 line identifies with H. The ring of degree-n sections on this uncompleted polynomial model is T_{−2n}. For example a weighted monomial in u,z of weight −2q requires a homogeneous polynomial in x of degree 2q−2n. Equivalently this follows by taking sections on ℙ¹ in its affine bundle pushforward and eliminating u₁^r. Its morphism to Spec T₀ is projective: adjoining positive characters gives the quotient with x₀ or x₁ nonzero (the same construction is the closed incidence model in Spec T₀×ℙ¹). It is an isomorphism off the cone point; on x_i≠0 the invariants x_i²u_j and x_i⁴z recover the fibre variables, and whenever one is nonzero their adjacent x-monomials recover x₁/x₀ or x₀/x₁. The ideal of the scheme fibre at the vertex on this chart is exactly (u,z).

The theorem on formal functions applied to γ and to this polynomial contraction now gives multiplicative identifications degree by degree. The ideals defining their set-theoretic exceptional curves induce the same adic topology as the pullbacks of the vertex ideals, by noetherianity. Thus

    completed O_{W,w} = (T₀)^∧_m,
    (γ_*O_Z(nH))^∧_w = T_{−2n} ⊗_{T₀}(T₀)^∧_m,       n≥0.

The completed-base flip is the relative Proj of the direct sum of these completed modules, with multiplication inherited from T. Completion is degreewise, not a power-series replacement of the Proj grading. Formula h=(x₀x₁)²z is a genuine weight-zero element. [Formal functions, Theorem 30.20.5](https://stacks.math.columbia.edu/tag/02O7)

Here is a finite generating description. T₀ is generated by the x-degree-two monomials times u_j and the x-degree-four monomials times z. Over it the flip algebra is generated by all u_j and the three x-degree-two monomials times z, of H-degree one, together with z in H-degree two. Indeed assign the x-factors of any even-weight semi-invariant monomial in pairs to its negative factors. Each u absorbs at most one pair and each z at most two. Terms absorbing their full allowance are invariants. The displayed list supplies every remainder. Reduction by the one Fermat equation supplies the indicated relations inside T; the weight-space presentation specifies the entire kernel as well as the products.

On Proj the u_i charts already cover: z^k=−U, and (x_jx_l z)²=(x_j²x_l² z)z. Choosing u_i=1 leaves a residual μ₂ acting by sign on x₀,x₁ only. The other parameters are the smooth chart of

    D={U(u)+z^k=0} ⊂ ℙ(1^{r−1},2).

There is always a nonzero u_i, and on such a chart either another nonzero u_j or z≠0 makes the derivative nonzero. Thus D is smooth, irreducible, of dimension r−2. The local ring on this quotient chart is the product of the chart of D and the ring of ℂ²/{±1}, with invariants X=x₀²,Y=x₀x₁,Z=x₁² and XZ=Y². The images of the vertex invariants x₀²u_i,x₀x₁u_i,x₁²u_i generate (X,Y,Z) here. The exceptional fibre is consequently D with its **reduced scheme structure**. Along D the transverse completed singularity is A₁ and there are no other singularities on Z_R. The line H becomes Cartier and restricts to O_D(1), generated by the ordinary coordinates. The whole relative flip is projective by A026 and relative Proj commutes with the flat completion, so this calculation describes the actual flip fibre. No analytic identification with a Zariski open of the polynomial model is required.

For a source line aH+p*D₀ its local character is its degree on R_v, namely 2d−2c−2a=−2δ. Indeed every surface line formally restricts via ρ to its degree on R. On the flipped fibre its restriction is O_D(δ). In particular every global Weil divisor, represented on Z by an actual line, remains Cartier on this model. To see the assertion at a point over w, take its strict rank-one reflexive sheaf, which on the small chamber is obtained from the corresponding character. On the u_i chart the residual sign acts trivially on every even character. The resulting module is invertible after completion, hence invertible by faithfully flat descent (equivalently use the common dense isomorphism locus and reflexive extension on the completed normal models). The parity uses the genuine even generic genus-one degree. The completed A₁ transverse rings themselves admit the sign character. No algebraic divisor of odd old degree on R has been assumed. Q-factoriality also follows directly for the projective klt flip.

The new H is globally generated: away from the exceptional set its ordinary sections have no common zero, and on D the preceding u_i generate it. Both common wall rays A₁,M have generated powers pulled from W. A semiample line killing R_v factors through W on a power, because its morphism is constant on every connected fibre and the target W is normal. Thus M,A₁,H are nef on Z_R. The v=0 constant sections of R and E are disjoint from the flipped vertex and give c≤d and c≥0. The curve test on the positive-dimensional D gives δ≥0. Conversely every point satisfying these three inequalities is c A₁+(d−c)M+δ H. This proves the whole first new chamber.

## 4. The second wall and the simultaneous model

First take an old-nef wall class (1,2,0) in (a,d,c) coordinates. It is relatively big and its only zero curves occur over E. On a curve mapping onto E, the quotient must have degree zero although L|E=O(1). Hence v vanishes and the map to the ordinary Fermat hypersurface

    D₀={U=0} ⊂ ℙ^{r−2}

is constant. This is because the ordinary hyperplane degree of that map is zero. The exceptional locus is exactly E×D₀, with exceptional fibres E×{t}. This locus is smooth and disjoint from R_v even above the two intersections of R with E. The same curve tests for M=(1,1,0) give exactly the union of these two exceptional loci. Positive-dimensional connected fibres consist of chains of contracted curves, so their two images in the M-target are disjoint. M gives a common projective contraction over B.

Near E×D₀ the source is smooth. On u_i=1 one can eliminate a different nonzero ordinary coordinate by the étale or formal implicit function theorem. The remaining r−3 Fermat parameters, a coordinate in the normal line of E, and the coordinate v give the local model. More explicitly, take formal surface parameters s₀,s₁ at the node with h=s₀s₁; the ordinary nodal divisor gives these parameters, absorbing a unit in one branch. In the blowup write s_j=X_j e in homogeneous coordinates on E. After trivializing C and H locally, e and v are in O_E(−1); the weights on (X₀,X₁,e,v) are (1,1,−1,−1). The implicit-function chart is taken along each whole E×{t}, so the product description retains the exceptional ℙ¹, not just a point of it. In the ordinary rank-one matrix of invariants m_{ij}=X_i j with j=e,v the wall algebra is det(m)=0. The original parameter is m_{0e}m_{1e}. The two projective small resolutions choose respectively a nonzero X and a nonzero (e,v). Their exceptional ℙ¹ fibres are reduced and smooth. On the latter the strict transform of a line of old degree c has degree −c. This gives the family version of the Atiyah flop by an explicit section algebra: for the negative character the entire algebra is the direct sum of the negative weight spaces of the four-variable polynomial ring over the smooth parameter chart.

Globally the old centre is the transverse complete intersection (e=v=0). Its normal bundle on E×D₀ is

    O_E(−1) ⊠ (O_{D₀} ⊕ O_{D₀}(1)).

Blowing up the centre gives the common exceptional divisor E×P_lines(O_{D₀}⊕O_{D₀}(1)). Contracting its E ruling replaces the centre by the displayed ℙ¹-bundle over D₀. The local quotient charts prove the assertion about the second contraction and its smoothness. Projective existence also follows by applying the klt flip theorem to a small multiple of an effective divisor of J, whose degree on the old E ruling is −1.

For clarity about doing both operations projectively, let µ:Z→W_M be the common M-contraction. Form over W_M the relative Proj of the complete algebra of any actual line with either chosen **strict** sign for c and δ. Near the R image its degree is −2δ and §3 identifies either the original chamber or its opposite. Near the E image its degree is c and the four-coordinate calculation identifies either original or opposite. Outside those two disjoint images the original map is an isomorphism. Local finite generation on each single-wall chart follows also from existence of its projective flip (for its negative side) and relative ampleness (positive side); taking a Veronese or the inverse character gives the relevant local model. More directly a surface line of degree c on E is formally the character c, and over R the character is −2δ: finite generation in the two formal charts descends, degree by degree, from finitely many generators by the surjective multiplication tests and faithful flatness. To obtain a uniform open without an infinite intersection, one may use the following algebraic argument. On either open of W_M omitting the other centre, take its single projective small model of the chosen sign. The transform of the proposed Cartier line is Q-Cartier there and has strictly positive degree on every contracted curve, hence is relatively ample. Its Veronese section ring is finite type and recovers that model; each remaining congruence class is a finite section module by relative ampleness. The ordinary complete sheaves agree by smallness. The single-wall model over this open is supplied by the individual projective contraction: the M-map factors through the one-wall contraction, and its further contraction changes only the other locus. This proves local finite generation algebraically on this two-open cover. Relative Proj glues and is projective over W_M and over B. A character positive on either new fibre exists in the genuine lattice for each of the four strict sign patterns. All models have the same canonical volume form and canonical singularities, by smallness from a common crepant canonical contraction or the explicit charts. The E change is smooth in the modified locus and the R change is as in §3.

The complete system J has a particularly simple generated subsystem on the E-flopped model. On Z use the global sections

    e u₁,…,e u_{r−1}, ℓ v.

Away from E their only possible common zero would have been a vertex over R. There ℓ is nonzero. On E the common zero set is exactly E×D₀, since ℓ is nonzero there as well. Its base ideal near this centre is (e,v), because some u_i is nonzero at each point. On the blowup, divide by the common exceptional factor. The resulting system is generated, and its restriction [e u : ℓ v] is constant along each E ruling contracted on the other side, because ℓ trivializes its surface line along E, and all u_i specify the same Fermat point there. More intrinsically its line restricts with degree −1−(−1)=0 on that ruling. It factors through the E-flopped model, and is generated there. J has δ=0 and descends through the R contraction whenever the other modification is performed. Similarly H has c=0 and is generated after the R change, on either side of the E change. A₀ has c=0, A₁ has δ=0 and M has both wall degrees zero, so the required generated wall lines survive in all the chambers displayed in §1.

Every nef cone on a small model is contained in P after strict transform: approximate by relatively ample rational lines, push their moving systems through the codimension-one isomorphism, and use closedness of the explicit P. The real numerical identification used here is valid over the original B. On a common resolution a relatively numerically trivial old class and the pullback of its Q-Cartier strict transform differ by an exceptional class numerically trivial on the new resolution fibres, hence zero by the negativity lemma. Apply the inverse argument as well. Each of our small models is Q-factorial by the local models or the klt construction. The local fibre tests impose the indicated signs independently. Conversely inside P the linear decompositions of (a,d,c) in the listed generators have coefficients

| Model | Decomposition |
|---|---|
| Z | a M + (−δ) A₀ + c A₁ |
| Z_R | (d−c) M + c A₁ + δ H |
| Z_E | (a+c) M + (−c) J + (−δ) A₀ |
| Z_RE | d M + δ H + (−c) J |

These coefficients are nonnegative precisely in the claimed sign regions. Every real boundary class thus lies in an actual semiample-generated nef cone. This proves the four chamber formulas without inferring them from a finite test.

## 5. All weak models and normal connected targets

Over K=ℂ(B) there is a natural trivialization by ℓ/e and the generic fibre is T×G. Here T=S_η is the original genus-one torsor and

    G={U(u)+h^k v^r=0} ⊂ ℙ_K^{r−1}.

Every line restricts as an external product of an actual line of degree 2d on T with O_G(a). Thus the generic divisor is big exactly when a,d>0 for classes in P. In these two strict inequalities it is actually ample, regardless of its invisible degree-zero twist. For a generically effective specified line with d=0 its factor on T is trivial after a power; the degree-zero lattice of A026 is torsion-free, so any nontrivial twist there prevents sections in every positive power.

Let Z⇢Y over B be an arbitrary nonextracting birational map to a normal projective target. Pull a relatively very ample Cartier divisor on Y to a common resolution, then push to Z to obtain an actual Cartier line N. Complete section sheaves in all powers agree, on every open of B, by the two valuation inequalities: a target section pulls and pushes effectively, and nonextraction makes every target prime one of the source tests. The moving system from Y has no fixed prime. Generic Hilbert growth forces a,d>0 for N as above. Some one of the four small models has its **strict transform N** nef. There it is relatively big and Q-Cartier, so basepoint freeness for the canonical zero-boundary pair makes a Cartier multiple relatively semiample. The complete section algebra identifies its contraction with the given marking, even when Y is non-Q-factorial. Conversely every face with a,d>0 in its relative interior gives a nonextracting birational weak model. Its restriction over the generic point is an isomorphism. The common rational top form has zero divisor on Y, which is consequently Cartier, and crepant pullback from the canonical small source proves Y canonical. This covers the full weak-model quantifier.

On any one small model a semiample class in the relative interior of a face contracts the curves killed by every ray of that face. Two connected contractions with the same contracted curves give the same marked map: each is constant on the connected projective fibres of the other, and the normal Stein targets identify. Conversely, if a polarization of a face gives µ_i:Z_i→Y_F, each generated ray in that face factors through µ_i on a power. The pullback of any ample class on Y_F is in that same relative interior. Indeed one can subtract a small positive multiple of the first ample polarization from the second on Y_F preserving ampleness, and conversely, so both pullbacks lie in exactly the same minimal face. Across adjacent small models the same generated polarisation on a shared face defines the same marked section map on the dense common open. If two faces from different models gave the same marked map, the pullbacks of one ample polarization would agree as strict transforms on their common codimension-one open, because the maps agree there. It would belong to the relative interiors of both faces of this fan, forcing equality. Every normal connected contraction of every weak Y is already counted by composition with its connected small-source contraction. The same argument on a single small model applies to every connected morphism, without needing semiampleness for every ineffective representative of a numerical ray.

The face enumeration uses the cyclic order A₀,A₁,H,J on the boundary.

| Faces | Count | Generic target |
|---|---:|---|
| Four 3-cones | 4 | T×G |
| Four 2-cones spanned by M and one boundary ray | 4 | T×G |
| Outer 2-cones A₁H and JA₀ | 2 | T×G |
| The ray M | 1 | T×G |
| Outer 2-cone A₀A₁, and the rays A₀,A₁ | 3 | T |
| Outer 2-cone HJ, and the rays H,J | 3 | G |
| Zero face | 1 | Spec K |

The four interior 2-faces are small contractions on either adjacent model and M simultaneously contracts the two disjoint loci (or their alternatives). There are 11 marked weak targets and 18 marked normal connected targets, where repeated maps from different weak models are identified through their common rational marking from Z. The three surface targets are X, S and X_R. X_R has completed surface singularity 1/4(1,1), by the O(−4) calculation without the u-variables. The three targets with generic fibre G are described further below.

## 6. The actual groups and unmarked counts

On the smooth arithmetic generic product the full pseudo-group is already regular. Here is a verification that also rules out mixed group elements. A rational map from the product to the genus-one curve T induced by a pseudo-automorphism factors through its first projection. Over an algebraic closure resolve the rational map: exceptional rational curves do not map nontrivially to T, or use extension of rational maps from a smooth variety to an abelian variety. The resulting morphism is constant on every G-slice because H¹(G,O_G)=0 by the hypersurface sequence (equivalently its Albanese is zero). The same reasoning for the inverse induces an automorphism of T, and descent gives it over K with no choice of origin. After composing its inverse, restrict to the generic point of T. The resulting pseudo-automorphism of G over K(T) is regular: its Picard group is ℤO(1) by Lefschetz, the effective hyperplane is fixed, and the equal complete section ring gives a polarized automorphism. A monomial matrix is forced by the reduced Hessian hyperplanes. The class h^k is not an rth power even in K(T): if an rth root existed it would be algebraic over K, which is algebraically closed in K(T), while the valuation at s of h^k is k. The ordinary-to-ordinary coordinate forces the multiplier to be an rth power, the singled-out coordinate is fixed, and all diagonal ratios are constant rth roots of unity. Thus the fibre automorphism is actually one of the indicated constant matrices. This proves the full product description for generic pseudo-automorphisms. An alternative to the abelian extension input is to apply the section-ring argument to any nonextracting generic self-map. If the strict transform of a generic product polarization is considered, Pic(T×G)=Pic(T)⊕ℤH by the same prime argument with generic hypersurface fibre over T. Growth forces positive degree in both factors, hence ampleness and regularity; the two axis projections are then the only generic connected maps of their respective target dimensions by the two curve tests. This proves the same factorization over K directly.

All these generic automorphisms extend on the actual initial Z. Every arithmetic automorphism of T extends on minimal S and preserves the node of the unique chosen fibre over s. It lifts to X preserving C,E. The divisor C−E provides a functorial linearization fixing its rational section ℓ/e, and every such map fixes the base function h. The equation is therefore preserved with no scalar-root obstruction. The ordinary permutations and constant phases on the distinguished and ordinary summands commute with the surface action. All act trivially on a,d,c, since they preserve H,E and the fibre. In particular

    PsAut(Z/B)=Aut(Z/B)
       ≅ (ℤ⁸ ⋊ {±1}) × ((μ_r^r/μ_r) ⋊ S_{r−1}).

The split involution in the first factor depends on an actual degree-two line on T. All these automorphisms also act regularly on each small model, by the invariant centres and equivariance of the complete relative Proj constructions (H, J can use their invariant geometric representatives). They descend through every face contraction by the killed-curve criterion since their numerical action is trivial. An arbitrary isomorphism between two birational targets induces an automorphism of their common generic fibre T×G, since their generic markings are isomorphisms. That automorphism extends to Z as just proved and fixes each marked target type. After its removal, the isomorphism would identify the two original marked maps. The faces must be the same. The same reasoning applies to the three T targets or the three G targets separately: their generic projections are the canonical respective factor projections up to target isomorphism, and every automorphism of either factor extends independently to Z. The three different positive-dimensional generic target types and the point have different dimensions. Thus the numbers 11 and 18 also count unmarked types over the actual B. In particular Z_R is distinct from Z even intrinsically: their singular loci have dimensions r−2 and 1, respectively.

On every birational weak target all pseudo-automorphisms are regular as well: restrict to the arithmetic generic product, then extend the unique corresponding source automorphism and descend it. This proves equality of the two actual groups even on weak targets which need not be Q-factorial. On the connected targets with generic fibres T or G the analogous argument gives their generic factor groups. A pseudo-action on a generic G again preserves the hyperplane by Lefschetz. All these actions on relative Cartier numerical classes are trivial, by the injective pullback to the small model and numerical triviality there. The nef cone of each connected target pulls back exactly onto its defining face: every generated face ray descends on a power and nef classes pull back into that face by perturbing with the target polarization. This gives its full effective ordinary nef domain. On the four small models P is also the entire ordinary effective movable domain for the full group. Section 8 records the movable statement on the remaining weak models.

## 7. Three Fermat targets over the same projective line

For the H axis, the coefficient sheaf of v^j in the complete direct image is π_*O_X(jC−jE), where π:X→B. Its sections are rational multiples from B of (ℓ/e)^j. Comparing orders along C,R,E gives

    O_B(floor(j/2)o − ceil(j/2)s).

The even powers have global generator z_R^{j/2} in their actual line; an odd power uses (ℓ/e) times that generator and a base coefficient vanishing at s. Equivalently set y=z_R v², of degree two with no base twist, and w=τ_s(ℓ/e)v, of degree one with base twist +A. Together with u they present the relative H-target by

    w²=τ_o τ_s y,                 U(u)+y^k=0.                 (H)

Here w is a global section of H+A, or a local weight-one coordinate after choosing a frame of A. The coefficient module for its odd powers in the untwisted direct image transforms accordingly. First eliminate u₁^r, then w². The resulting monomials agree bijectively with the coefficient sheaves above, and their multiplication gives exactly (H). This is the complete ring for Z_R as well, by smallness. The ordinary u_i have no common zero on the model given by this relative Proj. In particular this is the connected Stein target of H on Z_R. At both o and s the scheme fibre has multiplicity two. Its reduced component is the same smooth weighted D from §3, and the transverse singularity along its y=w=0 stratum is A₁, by taking t a local parameter and solving a nonzero ordinary partial in w²=t y. Off that stratum the generically ramified fibre parameter has order two.

For the J axis a monomial with n total ambient coordinates and v-exponent j instead has coefficient line

    jC+(n−j)E,     0≤j≤n.

In the rational frame ℓ^j e^{n−j} the R inequality gives ord_s≥0, which already implies the E inequality. The coefficient sheaf is O_B(floor(j/2)o). Write u'_i=e u_i, w'=ℓ v, and let y' be the base-twisted degree-two coordinate defined by w'²=τ_o y'. Then the full J-target ring has the two relations

    w'²=τ_o y',                   U(u')+τ_s^k y'^k=0.        (J)

The coordinate y' has twist −A. Again successive monic divisions identify every summand and its products. The fibre at s is now a reduced ordinary projective cone. In the w'≠0 chart its unique vertex has local hypersurface equation U(u')+t^k=0 for a uniformizer t=h. The fibre at o has multiplicity two. This also distinguishes the H and J targets directly over the original line.

In the relative interior of HJ both systems are generated on Z_RE. Their combined map to the two targets is an isomorphism on the generic G after projecting to either factor. Let Γ be the closure in W_H×_B W_J of the graph of this generic identification. The HJ target is the **normalization of Γ**. Indeed the induced morphism from the connected H+J target to Γ is proper and finite, since its pullback of the exterior product of the two relatively ample polarizations is relatively ample there. It is birational by the generic graph. This supplies a projective description of the third target even at the special fibres. Absolute Proj has not replaced any of these original-base contractions.

## 8. Divisorial faces and the movable cones of all weak targets

The four interior spokes and M are small: on the common M-target only the two loci of §§3–4 are contracted. On every small-source choice the alternative exceptional locus is either R_v, D (codimension two), or the old or new E ruling (again codimension two). Any refinement of the M contraction has exceptional locus contained in their union.

Each of the outer big pairs A₁H and JA₀ gives a divisorial contraction from its adjacent small model. Here are details that avoid assuming all possible extractions have already been classified. The kernel on curves over this contraction is a single ray, since its defining face is a facet, the target pullback has dimension two by §6, and the source has rank three. Its orientation on divisor classes is respectively d−c or a+c. The effective strict transform of p*R in the first case and p*E in the second has strictly negative degree on that ray. If the contraction were small, the klt flip for a sufficiently small coefficient of this effective Q-Cartier prime would exist. On the opposite side its strict transform is relatively ample. Adding a sufficiently large multiple of the pullback of a relatively ample polarization of the wall target makes it ample over B, while its marked old coordinates still violate d−c≥0 or a+c≥0. A relatively ample line on a small model pushes to the closed moving cone P, a contradiction. Thus a prime is contracted. Every contracted curve lies in the support of the indicated effective prime by negative degree; its support is irreducible by flatness of p and the integral Fermat fibres at the generic points of R and E. Hence it is the only contracted divisor.

Both these rank-two targets Q are Q-factorial. For any Weil divisor on Q, take its Q-Cartier strict transform on the chosen small source. Add a rational multiple of the exceptional prime to kill the one relative curve degree. The corrected line is nef over the contraction and relatively big since it is birational. Relative basepoint freeness for K=0 gives a relatively generated Cartier multiple; its induced map is constant on every connected contraction fibre. Hence that multiple descends to a line on Q and pushes to the corresponding multiple of the prescribed Weil divisor. The other five proper birational faces (the four spokes and M) give non-Q-factorial targets: a nontrivial projective small morphism to a Q-factorial target cannot exist from a Q-factorial source, as a relatively ample line would equal the pullback of its Q-Cartier pushdown.

For either divisorial small-source map h_i:Z_i→Q, pushforward on relative numerical spaces is the quotient by the single exceptional direction ℝ(0,0,1), hence has coordinates (a,d). To justify this on the actual numerical spaces, each divisor splits into the pullback of its Q-Cartier pushforward and an exceptional multiple. The latter coefficient is detected by intersection with the contracted ray, so a relatively trivial source class has coefficient zero; lifting curves proves its pushdown trivial over B. Surjectivity follows from pullback. Moving systems push to moving systems because every target prime has a surviving strict transform and multiplication by a Cartier index does not introduce a fixed prime into their subsystem. The image of P is the entire closed quadrant a,d≥0 with actual moving rays. Conversely the generic product excludes either negative coordinate from effectivity. Thus the quadrant is exactly the finite-real movable cone and its effective closed version on Q.

For a remaining small contraction t:Z_i→Y_F, identify the intrinsic Weil numerical space with that of its small Q-factorial source, giving whole effective movable cone P. The actual Cartier numerical space identifies by pullback with span(F): it contains all semiample rays of F and no larger subspace, since the pullbacks of the ample open cone on the target lie in the same minimal face. Its effective Cartier movable cone, including the closed-movable intersection, is exactly

    P ∩ span(F).

For necessity the small pullback preserves effective and moving Cartier systems and their numerical limits. For sufficiency take any rational generator of this rational polyhedral intersection. On Z_i it is represented, up to an integer multiple, by an actual relatively moving Cartier line: take a nonnegative rational combination of the four moving rays, and use smallness and index clearing. Its degree on every t-curve is zero by membership in span(F). This particular line is therefore t-nef, t-big because t is birational, and relatively semiample **over t** by K=0. The resulting morphism is constant on all t-fibres and yields a line on Y_F with a multiple equal to the original pullback. Under the small map the complete systems agree and move on Y_F. This pays every rational ray, hence every real point of the cut by a finite sum. Since all actual pseudo-automorphisms are regular and act trivially in this example, both the entire Cartier cone and the larger intrinsic Weil cone are ordinary B-domains in their respective spaces. This computation is independent of Main R033 and does not assert a Cartier action on arbitrary non-Q-factorial sources.

## 9. Scope and next example

The construction pays both cone questions and the unmarked weak and normal target counts for this relative family, with the projective base fixed pointwise. It applies for every even r≥6 and every index-two Halphen surface satisfying §1. The finite checker is an arithmetic audit of the presentations and the fan, not a substitute for formal functions, semiample descent or the nonextracting section argument. This is a candidate for a different author's full review. The arbitrary-dimensional absolute and relative MKC conjecture remains open.

Here is a first computation for the next example. Assume instead that the chosen reduced fibre of an index-two surface is an ordinary cusp. Formally at that surface point choose coordinates x,y and a base uniformizer h with h=y²−x³ (the ordinary cusp has this right-equivalence in characteristic zero). In a blowup chart x=e, y=e b the strict transform R is z=b²−e=0. At the tangency the original base map on the vertex chart is therefore

    h=z(b²−z)²,            U(u)+z^k=0.

The unmarked formal vertex contraction after forgetting h has the same polynomial model as §3: extend O_R(1) to its formal completion by H¹(O_R(4j))=H²(O_R(4j))=0 and extend two basis sections by H¹(O_R(1+4j))=0. Their ratio gives ρ, and the transverse section of 2L gives the formal normal coordinate. The split sections defining e=x₀x₁ in §3 are no longer available. On the E-wall rank-one matrix chart, retain the entries X=m_{0e}, Y=m_{1e} giving the actual two surface functions downstairs. Its base element in the conifold algebra is Y²−X³. On the opposite v=1 chart with e=T it reads T²(X₁²−T X₀³), replacing the two transverse nodal factors by an ordinary cusp. These expressions distinguish the marked base morphisms without a base extension.

The coefficient inequalities along C,R,E underlying both one-axis target rings depend only on the multiplicities 2,1,2. They therefore give the same presentations (H) and (J) in this cuspidal variant, whenever the stated surface exists. Neither individual one-axis Fermat Stein target detects the original tangency. The full central graph/comparison of all base-marked local models for this variant is the next specific problem; the present complete node classification used two transverse points.
