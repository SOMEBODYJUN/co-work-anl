# Vertical boundary addition and canonical covers over the original base

Author /root, Main R018. Complete candidate for a fresh different-author audit. Let \(f:(X,\Delta)\to S\) be a projective surjection of normal integral projective complex varieties, with effective real klt boundary and \(K_X+\Delta\equiv_S0\). The base in every conclusion is this original \(S\), including disconnected fibres. The first boundary-addition theorem allows real coefficients. The covering construction later requires standard coefficients. Neither theorem supplies a general relative cone cover. Main research adds zero worker rounds; unrestricted A/B/C remain OPEN.

## 1. Statements and the exact direction of transfer

Write the connected Stein factorization as
\[
                  X\xrightarrow{f_0}S_0\xrightarrow{s}S.
 \tag{1.1}
\]
The normal projective \(S_0\) and finite map \(s\) are retained as part of the data. Put
\[
 J=\operatorname{Aut}(S_0/S),\quad
 P=\operatorname{PsAut}(X/S,\Delta),\quad
 H=\operatorname{image}(P\longrightarrow J).
 \tag{1.2}
\]
The group \(J\), and hence \(H\), is finite. It is not assumed that \(H\) has a finite subgroup lifting it inside \(P\).

**Theorem 1 (an invariant vertical addition).** Suppose \(\dim S_0>0\). There is a nonzero reduced effective Cartier divisor \(B_0\) on \(S_0\), invariant under \(H\), such that \(C=f_0^*B_0\) is reduced, shares no prime with \(\Delta\), and for every \(0<c<1\)
\[
                         \Delta^+=\Delta+cC
 \tag{1.3}
\]
is klt. The choice has the following properties.

* The full actual groups on the source are equal:
\[
 \operatorname{PsAut}(X/S,\Delta^+)=\operatorname{PsAut}(X/S,\Delta),
 \quad
 \operatorname{Aut}(X/S,\Delta^+)=\operatorname{Aut}(X/S,\Delta).
 \tag{1.4}
\]
* The two pairs have exactly the same underlying marked weak-model maps over \(S\). Their weak boundaries differ by \(c f_{Y,0}^*B_0\) on every marked target \(Y\).
* Their sets of underlying connected contraction targets from all weak models are the same. Forgetting the added boundary gives a well-defined surjection from unmarked weak-pair classes for \(\Delta^+\) onto those for \(\Delta\).

No bijection of the latter unmarked classes is asserted. An isomorphism of two original weak pairs need not preserve this chosen addition.

Consequently A and B on the source, and both finitenesses C, transfer from \((X,\Delta^+)/S\) to \((X,\Delta)/S\). The ordinary strength and full actual source groups are unchanged, rather than replaced by a finite-index approximation. If every modified weak target has an ordinary actual effective nef domain, the same is true for the corresponding original weak target under its possibly larger full boundary-preserving regular group. Any actual-line semiampleness statement on these identical varieties is independent of which of the two boundaries labels them.

The divisor \(B_0\) can be chosen as the pullback of a general member of any sufficiently positive complete linear system on \(S_0/H\). In particular it can satisfy the line-class constraint in the next theorem.

**Theorem 2 (a relative boundary-zero canonical cover after that addition).** Suppose that every coefficient of \(\Delta\) is standard, of the form \(1-1/m\). If \(\dim S_0>0\), one can choose an integer \(r\ge2\) and the divisor in Theorem 1 so that, for \(c=1-1/r\), there is a finite connected cyclic cover
\[
                         \pi:Z\longrightarrow X
 \tag{1.5}
\]
of degree \(r\), with faithful regular deck group \(\mu_r\), whose actual quotient pair is exactly \((X,\Delta^+)\). The upstairs boundary is zero, \(Z\) is canonical, \(K_Z\) is Cartier, and
\[
 K_Z\sim \pi^*f_0^*R_0\quad\hbox{for an actual Cartier divisor }R_0
       \hbox{ on }S_0.
 \tag{1.6}
\]
Thus \(K_Z\equiv_S0\). Neither \(X\), \(Z\), nor the target of the original task is replaced by a variety over a new requested base. The cover's Stein factor over \(S\) may grow; this is allowed and is not discarded. The auxiliary quotient \(S_0/H\) is used only to choose a line and a divisor.

If the adjoint is already a Cartier base pullback and the boundary is zero, one may instead use the identity cover. If \(\dim S_0=0\), use the absolute standard index-one cover in the companion Main R018 manuscript; no vertical addition is needed.

**Conditional cone consequence.** If the zero-boundary source \(Z/S\) in Theorem 2 satisfies either of the two exact source packages in Main R017 Theorem 3, then the complete original relative A/B/C hold for \((X,\Delta)/S\), as do the asserted ordinary effective nef domains on all weak and connected targets. On a nonfactorial source B means the necessary intrinsic-Weil version already specified in I002; the Cartier nef assertion is unchanged. This is a condition on \(Z\), not a proof that every constructed cover satisfies either package.

## 2. The finite Stein action on every marking

The field \(\mathbb C(S_0)\) is the algebraic closure of \(\mathbb C(S)\) inside \(\mathbb C(X)\), and \(S_0\) is its finite normalization over \(S\). Hence a field automorphism of \(\mathbb C(X)\) over \(\mathbb C(S)\) induces a regular automorphism of \(S_0/S\). Its group is finite since the characteristic-zero extension \(\mathbb C(S_0)/\mathbb C(S)\) is finite. This gives (1.2) for the full actual pseudo-group, including elements invisible on the relative divisor space.

Every normal proper birational \(S\)-model \(Y\) of \(X\) also has a canonical morphism \(f_{Y,0}:Y\to S_0\). On an affine open of \(S\), each element of the finite normalization algebra is an element of \(\mathbb C(Y)\) integral over the base functions. It is integral over each local ring of the normal \(Y\), hence belongs to that ring. These regular elements give the morphism. Its connected Stein factor is again \(S_0\), by the same field and normalization description. This argument uses no smallness or factoriality of \(Y\).

An isomorphism of two such models over \(S\), after identifying their fields by the given markings, induces some \(j\in J\). It need not induce an element of \(H\). This distinction accounts for the surjection of unmarked weak-pair classes instead of an asserted equality.

Relative numerical spaces throughout use degrees on all \(S\)-contracted curves. Since \(S_0\to S\) is finite, exactly the same curves are contracted by \(f_0\), and a Cartier pullback from \(S_0\) has degree zero on all of them. No identification with a quotient by base Néron–Severi classes is needed.

## 3. Choosing a divisor with exactly the required stabilizer

Let \(q:S_0\to T=S_0/H\) be the finite normal projective quotient. Consider a sufficiently positive very ample line \(N\) on \(T\), and its complete family of hyperplane divisors. For a general \(B_T\in|N|\), set \(B_0=q^*B_T\).

There are two types of conditions to impose, each avoiding finitely many proper closed subsets of the parameter space. First, choose a log resolution \(p:R\to(X,\Delta)\), including all boundary components. On the smooth \(R\), the pullback of \(|N|\) by \(qf_0p\) is basepoint free. Bertini applied also to the finitely many strata of the fixed resolution divisor makes its general member reduced and smooth, with simple normal crossings against the fixed support. Avoid members containing the images of exceptional divisors or of old vertical boundary primes. Avoid their finitely many \(J\)-translates on \(S_0\) as well. These are avoidance of **containment** of those subvarieties, not disjointness from every positive-dimensional subvariety.

A general member does not contain a branch prime of \(q\), so \(B_0\) is reduced. Its pullback to \(R\), and consequently \(C\) on \(X\), is reduced. No exceptional divisor of \(p\) is a component of that pullback. The new strict components have coefficient \(c<1\); all old log-resolution coefficients remain \(<1\). The normal-crossing criterion now gives klt for every \(0<c<1\), without requiring \(c\) to be small. The same general member shares no prime with the old boundary. All these assertions also hold when \(T\) is a curve: choose general points avoiding the finite bad values and use generic smoothness for their pullbacks.

Second, require
\[
                   \operatorname{Stab}_J(\operatorname{Supp}B_0)=H.
 \tag{3.1}
\]
For a fixed \(j\in J\setminus H\), the condition \(j^*B_0=B_0\) on this complete family is a proper closed condition. To prove properness, suppose every divisor in the family were fixed. Pullbacks of ratios of its sections would then be fixed by \(j\): the resulting projective linear action fixes every divisor, hence every one-dimensional section subspace, so is scalar. Since the very ample system embeds \(T\), these ratios generate \(\mathbb C(T)\). Thus \(j\) would fix \(\mathbb C(S_0)^H\) pointwise. The Galois theorem for a finite group acting on a field gives
\[
         \operatorname{Aut}\bigl(\mathbb C(S_0)/\mathbb C(S_0)^H\bigr)=H,
\]
contradicting \(j\notin H\). Closedness follows equally from the equality of the two effective Cartier divisors in their projective divisor family. When their line classes differ, the condition is empty. Since \(J\) is finite, all such conditions can be avoided simultaneously. Reducedness identifies equality of supports with equality of divisors for this argument.

For clarity concerning the original centres, let \(Z_1,\ldots,Z_a\subsetneq S_0\) be the images of the vertical boundary primes of \(\Delta\). We have chosen \(B_0\) not to contain any \(jZ_l\), for all \(j\in J\). Therefore the centre of any prime component of \(C\), which is contained in \(B_0\), is distinct from every such \(jZ_l\). This conclusion remains true even if some vertical source prime has a higher-codimension base image. No finiteness of all possible weak targets was used to make the choice.

## 4. Equality of the full source groups

Every \(g\in P\) induces \(h\in H\). Since \(h^*B_0=B_0\), its strict action preserves the entire Cartier pullback \(C\) in codimension one. It already preserves \(\Delta\), so it preserves \(\Delta^+\). Thus \(P\) is contained in the new pseudo-group.

Conversely let \(g\) preserve \(\Delta^+\), and let \(j\in J\) be its base action. A horizontal prime stays horizontal. An added vertical prime cannot be sent to an old boundary prime: its base centre would then equal \(j^{-1}Z_l\), contrary to the avoidance in §3. Applying the same argument to \(g^{-1}\) proves that \(g\) preserves the added-prime set. The added primes collectively dominate every component of \(B_0\). Indeed the proper surjective morphism \(f_0\) has a nonempty Cartier pullback above its generic point. It follows that \(j\) preserves \(\operatorname{Supp}B_0\). By (3.1), \(j\in H\), so \(g\) preserves the actual Cartier divisor \(C\), including its multiplicities. Subtracting \(cC\) from the preserved \(\Delta^+\) proves that \(g\) preserves the original \(\Delta\).

This proves equality of the actual pseudo-groups, before any numerical quotient. Intersecting them with \(\operatorname{Aut}(X/S)\) proves equality of the actual regular groups. The faithful numerical images are therefore exactly equal in whichever legitimate representation is used, including the intrinsic representation on a nonfactorial source. The effective, nef and movable cones themselves depend only on the underlying variety over \(S\), which has not changed.

## 5. All weak markings and all unmarked targets

Let \(\varphi:X\dashrightarrow Y\) be a nonextracting birational \(S\)-marking with \(Y\) normal and projective. By §2 the morphism \(f_{Y,0}\) exists. A \(Y\)-prime is an \(X\)-prime under this nonextracting marking. Their orders on every rational base function agree, and hence
\[
                \varphi_*C=f_{Y,0}^*B_0=:C_Y.
 \tag{5.1}
\]
Both sides are actual Cartier divisors on the indicated spaces; (5.1) is an equality of Weil divisors, not just of relative classes. Thus
\[
        K_Y+\varphi_*\Delta^+
             =K_Y+\varphi_*\Delta+cC_Y .
 \tag{5.2}
\]
Target real Cartierness of either adjoint is equivalent to that of the other. Their relative nefness is also equivalent, since \(C_Y\) has degree zero over \(S\).

The neutral nonextraction lemma of Main R014 applies to either pair once target Cartierness is known. On a common graph the difference of log adjoints is exceptional over \(Y\), and its degree on every curve contracted to \(Y\) is zero. Both signs of the negativity lemma give zero. Thus the marking is crepant, the target is klt, and it remains neutral. Equivalently, the two graph differences themselves are equal by (5.1), because the added terms are the same pullback from \(S_0\). This proves equality of the full marked weak-model maps, with all the original discrepancy conditions, without an assumption that \(Y\) is factorial or that \(\varphi\) is small.

The collection of underlying weak varieties is therefore the same, and every connected contraction of any of them is the same morphism with either boundary label. The sets of connected targets coincide even before taking their isomorphism classes.

Now suppose two modified marked weak pairs are isomorphic over \(S\). Let \(j\in J\) be the induced base automorphism. Every old surviving vertical boundary centre is one of the \(Z_l\); every surviving added centre is contained in \(B_0\). The same avoidance proof as in §4 prevents the isomorphism from mixing these sets. Every component of \(B_0\) still has a prime above it on the proper surjective \(Y\), and (5.1) identifies such a prime with a surviving original added prime. Thus \(j\) preserves the entire support of \(B_0\), so \(j\in H\). The isomorphism preserves \(C_Y\) and, after subtraction in (5.2), the original weak boundaries. Forgetting the addition is therefore well-defined on unmarked pair classes. Every original marked weak pair has a modified counterpart, so the map on classes is surjective. This proves the two finiteness transfers.

For a fixed weak \(Y\), the new coefficient-preserving regular group is a subgroup of the old one by the same argument. A rational effective nef cone covering under the smaller group still covers under the larger full group. The relative nef cone is pointed in the space defined by all contracted curves, and its interior consists of relative ample classes, which are numerically effective after adding a sufficiently ample pullback from the projective base. Looijenga Proposition–Definition 4.1 makes a rational polyhedral cover of this interior a cover of the rational nef hull. Since the supplied cone was effective and the original effective nef cone was already covered, that hull equals this effective cone. The ordinary-domain conclusion for the faithful larger group then follows from the same rational polyhedral construction, including trivial stabilizer and separation from whole closed translates. [Looijenga, §4](https://arxiv.org/pdf/0908.0165)

This final overgroup argument is used only for the pointed nef cone on an individual weak target. The potentially nonpointed movable cone on the source does not use it; its two full groups are exactly equal by (1.4).

## 6. Descending the adjoint base line without an actual finite lift

Now assume standard coefficients. Numerical-zero abundance for the rational klt pair gives relative semiampleness. Because the adjoint has degree zero on every contracted curve, its associated connected map is the Stein factor \(f_0\). Thus, after choosing an integer \(r_0>0\), there is an actual line bundle \(L_0\) on \(S_0\) such that
\[
              \mathcal O_X(r_0(K_X+\Delta))\simeq f_0^*L_0 .
 \tag{6.1}
\]
The divisor on the left is integral Cartier. The use of the connected Stein base in this equality is necessary; one cannot simply replace \(S_0\) by the original \(S\). This is the same actual-line consequence of Hacon–Xu Corollary 1.6 used in Main R017 §1. [Hacon–Xu](https://arxiv.org/pdf/1107.4149)

For every \(h\in H\), choose an actual \(g\in P\) inducing it. On the common big open set where \(g\) is an isomorphism, the actual log adjoint in (6.1) has its canonical isomorphism with its transform. Both sheaves in (6.1) are invertible and reflexive, so the isomorphism across the complement of codimension at least two extends over normal \(X\). Hence
\[
                           f_0^*h^*L_0\simeq f_0^*L_0.
 \tag{6.2}
\]
Push forward using \(f_{0*}\mathcal O_X=\mathcal O_{S_0}\) and the projection formula. It follows that \(h^*L_0\simeq L_0\).

Let \(h_0=|H|\). The orbit tensor line
\[
                    N_0=\bigotimes_{h\in H}h^*L_0
 \tag{6.3}
\]
has its natural \(H\)-linearization by reindexing factors. Its underlying class is \(L_0^{\otimes h_0}\), since the class of \(L_0\) is invariant. On a fixed-point fibre, each stabilizer acts on this one-dimensional space by a character whose order divides \(h_0\). Consequently \(N_0^{\otimes h_0}\) has trivial stabilizer action on every fibre, and descends to a line \(L_T\) on \(T=S_0/H\).

Here the usual finite-group line descent can be seen locally. Pull back an affine neighborhood of a quotient point; the result is an invariant affine neighborhood of its finite orbit. Choose compatible nonzero vectors in the fibres on that orbit, which is possible precisely because its stabilizers act trivially. A section with these prescribed values exists by the Chinese remainder theorem. Averaging its translates preserves these values and gives an invariant section. Remove its invariant zero locus and descend this invariant trivialization. These local trivializations give an invertible sheaf on the quotient and pull back to the original linearized line. Characteristic zero permits averaging. This step is on the base alone; it does not choose a finite subgroup of \(P\) above \(H\).

The resulting actual line identity is
\[
           L_0^{\otimes h_0^2}\simeq q^*L_T .
 \tag{6.4}
\]
Increase \(r_0\) to \(r=r_0h_0^2\) in (6.1). If necessary multiply \(r\) and replace \(L_T\) by the same tensor power to ensure \(r\ge2\). Then
\[
            \mathcal O_X(r(K_X+\Delta))\simeq f_0^*q^*L_T .
 \tag{6.5}
\]
All original boundary denominators divide this \(r\). No bound on \(r\) independent of the pair is claimed.

## 7. The constrained general divisor and the actual cyclic cover

Choose a sufficiently ample line \(M_T\) on \(T\) so that \(L_T\otimes M_T^{\otimes r}\) is very ample. Apply §3 to a general member
\[
 B_T\in|L_T\otimes M_T^{\otimes r}|,\qquad B_0=q^*B_T,\qquad
 C=f_0^*B_0,\qquad c=1-\frac1r .
 \tag{7.1}
\]
All conclusions of Theorem 1 hold. Since \(C\) is reduced and disjoint in prime support from \(\Delta\), \(\Delta^+=\Delta+cC\) still has standard coefficients.

In the Picard group of \(T\),
\[
 [L_T]+(r-1)[B_T]
           =r\bigl([L_T]+(r-1)[M_T]\bigr).
 \tag{7.2}
\]
Choose a Cartier divisor \(R_0\) representing \(q^*(L_T\otimes M_T^{\otimes(r-1)})\). Equations (6.5) and (7.2) yield
\[
 r\bigl(K_X+\Delta^+-f_0^*R_0\bigr)=\operatorname{div}(\phi)
 \tag{7.3}
\]
for an actual rational function \(\phi\), after compatible choices of Cartier representatives. Set \(A=K_X+\Delta^+-f_0^*R_0\), and normalize in \(t^r=\phi\).

This extension has degree exactly \(r\) and is connected. There is an added prime, since the positive-dimensional \(T\) has a nonempty general ample divisor and its pullback is nonempty. Its valuation of \(rA\) is congruent to \(r-1\) modulo \(r\), because \(C\) is reduced and the old boundary has no component there. Any extension containing an \(r\)-th root of \(\phi\) has ramification index divisible by \(r\) at this valuation. Its degree is at most \(r\), so its degree and that ramification index are exactly \(r\). Since the base field contains \(\mu_r\), the extension is cyclic Galois and normalization gives a faithful regular \(\mu_r\)-action with quotient exactly \(X\).

At an original boundary prime of coefficient \(1-1/m\), the valuation of \(\phi\) modulo \(r\) is \(r-r/m\), so the inertia is \(m\). At an added prime it is \(r\). At every other prime it is one. The integral canonical coefficient and the integral base-Cartier coefficient in (7.3) change valuations only by multiples of \(r\). The usual discrete valuation root calculation therefore gives, everywhere in codimension one,
\[
                       \pi^*\Delta^+=\operatorname{Ram}_\pi.
 \tag{7.4}
\]
With compatible canonical differentials the Hurwitz formula now reads
\[
 K_Z=\pi^*(K_X+\Delta^+),\qquad
 K_Z-\pi^*f_0^*R_0=\pi^*A=\operatorname{div}(t).
 \tag{7.5}
\]
This proves actual Cartierness and (1.6), rather than only rational Cartierness. Finite discrepancy comparison with the klt pair \((X,\Delta^+)\) makes \(Z\) klt. Integral exceptional discrepancies for the Cartier \(K_Z\) make it canonical. Normalization is finite for complex varieties, so \(Z\) is projective. The morphism \(Z\to S\) is still the given composite with \(\pi\), and the Cartier line in (7.5) is pulled back from a finite \(S\)-space. Thus it has degree zero on every \(S\)-contracted curve. Theorem 2 follows.

No assertion was made that the original adjoint base line was already an \(r\)-th power. Equation (7.2), achieved by the added vertical branch, is precisely what resolves that obstruction.

## 8. Why an exact relative boundary-removing cover can fail

The need to allow the vertical addition is real. Take
\[
 X=\mathbb P^1_x\times\mathbb P^1_t,\quad f=\operatorname{pr}_t,\quad
 D=\{t=h(x)\},\quad \Delta=\tfrac12D,
 \tag{8.1}
\]
where \(h:\mathbb P^1_x\to\mathbb P^1_t\) is any degree-four morphism. Its graph is a smooth divisor of bidegree \((4,1)\), so the pair is klt and
\[
                        K_X+\Delta\sim_{\mathbb Q} f^*\mathcal O_{\mathbb P^1}(-3/2).
 \tag{8.2}
\]
It is relatively neutral. Its generic fibre has the usual double cover branched at the four points \(h(x)=t\), a smooth genus-one curve.

There is nevertheless no finite connected boundary-zero cover of \(X\) whose actual Hurwitz boundary is exactly \(\Delta\). Such a map would have inertia two above \(D\) and inertia one above every other prime. By purity of the branch locus over the smooth \(X\), it would restrict to a finite étale cover of \(U=X\setminus D\).

Projection \(U\to\mathbb P^1_x\) is an algebraic affine-line bundle: on each open set of the base an automorphism of the \(\mathbb P^1_t\)-bundle sends the graph section to infinity, and the transition maps on the complements are affine transformations. Its complex analytic fibres are contractible and it is locally trivial. Therefore \(\pi_1(U)=\pi_1(\mathbb P^1)=0\). Every connected finite étale cover of \(U\) has degree one. The restriction of a finite connected normal cover of \(X\) is connected, since it is a nonempty open subset of the integral source. Its degree would consequently be one, contradicting inertia two along \(D\).

This example obstructs a particular exact covering construction, not the Morrison–Kawamata conjecture, and not a cover with the additional vertical branch in Theorem 2. It also explains why existence of a generic-fibre index-one cover does not by itself provide a finite cover of the specified total space with the same boundary.

## 9. Conditional descent and what is still missing

The deck action in Theorem 2 is already regular on the actual normal \(Z\). The quotient in Main R017 Theorem 3 may therefore be taken to be this \(Z\) itself; its actual quotient is \((X,\Delta^+)\). If that theorem's pointed source package or its precise one-dimensional-affine-block product package holds on \(Z/S\), it gives the complete effective ordinary A/B/C and target nef assertions on the modified pair. Theorem 1 transfers them to the original pair over the original \(S\), with equality of the actual source groups. The optional actual-line semiampleness input in Main R017 transfers to the same target lines without further boundary reasoning.

Neither a boundary-zero canonical cover nor Cartierness of \(K_Z\) proves those source packages. In particular the construction does not control arbitrary movable lineality, does not upgrade a dense interior cover to a complete relative effective boundary cover, and does not prove a finite set of marked nef pieces. The full relative zero-boundary conjecture has not been shown here to descend in every possible nonpointed geometry.

For a nonstandard rational coefficient, the equation \(e a=e-1\) still prevents removal by an exact boundary-zero finite cover. Adding vertical boundary does not change a horizontal nonstandard coefficient. The rational comparison in Main R014 therefore does not convert the complete real-boundary problem into Theorem 2.

The new content is the exact full-group and all-weak-target vertical-addition argument, the base-line descent using only the finite Stein image, and the resulting canonical cover without changing the requested base. The companion addresses the separate absolute standard-boundary canonical-core reduction. Both are subject to exact different-author review. The original arbitrary-dimensional absolute and relative A/B/C remain **OPEN**.
