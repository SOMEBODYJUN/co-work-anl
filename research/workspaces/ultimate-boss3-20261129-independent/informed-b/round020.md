# A sixteen-dimensional conic obstruction and two different quadratic boundary thresholds

**Boss3 informed-b, actual round 020. Same-agent continuation after the fresh-agent dispatch failed. Author candidate pending independent review.** On the fixed very general complex diagonal banana, allow independently real first and second old Mordell–Weil vectors at \(P_5=(\begin{smallmatrix}2&1\\1&3\end{smallmatrix})\). All actual **old-group** translates of the section-surface conic test reduce to three lattice parity families and finitely many active inequalities on a compact marking. They can hold simultaneously on a class strictly outside the closed pseudoeffective cone. A rational example has a positive height gap of at least \(1/163840\) above its strongest old conic inequality before even closed pseudoeffectivity is possible.

Actual elliptic translations on a different fibration detect this class. At the transverse section \(x(\epsilon,\tau)=D+\epsilon\Delta+\tau z\) through a big-base point of the B15 genus-one fibration, we find the genuine thresholds
\[
 \tau_{\overline{\mathrm{Eff}}}(\epsilon)=\tfrac12\epsilon^2+O(\epsilon^4),
 \qquad
 \tau_{\overline{\mathrm{Mov}}}(\epsilon)=2\epsilon^2+O(\epsilon^4).
\]
Both estimates hold on either side of zero. The upper bounds use positive real combinations of actual section classes and genuinely varying integral words. These are thresholds with respect to the old fibre height while the whole absolute twenty-vector varies. The construction supplies big classes outside the closed movable cone and actually effective movable classes with a nonintegral first old vector. The theorem concerns a specific two-dimensional transverse section inside the unrestricted marked family. The original all-dimensional absolute and relative A+B+C problem remains open. [Mission](../../../../archives/morrison-kawamata-cone/state/mission_original.md) · [Definitions](../../../../archives/morrison-kawamata-cone/state/definitions.md) · [B19](round019.md)

## 1. Three families of inequalities for arbitrary real first and second vectors

Use B18/B19’s full absolute coordinates on the smooth projective small resolution \(X=\mathrm{Bl}_{\Delta_R}(R\times_{\mathbf P^1}R)\) over \(\mathbf C\). Here \(R\) is the marked cubic-pencil surface, \(F\) its old fibre, \(O=E_9\) its old zero and \(\Lambda=(F,O)^\perp=E_8\) with the positive height pairing. The old identity-base group \(J=\Lambda^2\rtimes\mathrm{GL}_2(\mathbf Z)\) lies in the faithful numerical image \(\Psi\) of the actual absolute pseudo-automorphisms. Set \(E\) equal to the finite nonnegative real sums of actual effective Cartier divisors, \(\bar E\) equal to its closure and \(\mathcal M=\overline{\mathrm{Mov}}(X)\). A small actual map preserves all three cones. The old trace \(a=p+q\) is nonnegative on \(\bar E\) by the two axis degrees on the old generic abelian surface.

For \(P=P_5\), choose arbitrary \(m_1,m_2\in\Lambda_{\mathbf R}\) and arbitrary real old fibre coordinate \(k\). Use the invertible **linear change of numerical coordinates**
\[
 r=m_1,\qquad s=2m_2-m_1,\qquad t=s/5,\qquad
 I=k-\tfrac14(\|r\|^2+5\|t\|^2).
\]
This performs no group action. The old translations change \((r,t)\) by elements \((2u+v,v)\), \(u,v\in\Lambda\), with the quadratic correction to \(k\) preserving \(I\). At fixed \(P_5\) the first-vector coset modulo \(\Lambda\) is preserved up to sign by the old stabilizer, since the only shortest integral binary columns are \(\pm(1,0)^t\). In particular we cannot center an arbitrary real first vector.

For any primitive binary first column \(a'=(a_1,a_2)^t\) and any old integral translation \(w\), the honest section-surface conic pencils have parameters \(\alpha\in\Lambda\) congruent to a vector of norm squared four modulo \(2\Lambda\). Their necessary inequalities arise by restricting movable divisors to an actual prime \(p_2^{-1}(O)\) after the indicated old map. Write \(y=w+a'\alpha/2\), \(z'=2y_1+y_2,\ v'=y_2\) (\(z'\) here is a lattice-space vector, while \(z\) below is always the old fibre divisor). Square completion in B19 (1) gives
\[
 k\ge\tfrac12(\langle r,z'\rangle+\langle s,v'\rangle)
       -\tfrac14(\|z'\|^2+5\|v'\|^2)-\tfrac12(a')^tP_5a'.           \tag{1}
\]
Indeed \(m'_1=(a')^t(m-Pw)\) and \(k'=k-\langle m,w\rangle+\langle w,Pw\rangle/2\). The completed normal is \(y\); \(\langle m,y\rangle=(\langle r,z'\rangle+\langle s,v'\rangle)/2\) and \(\langle y,Py\rangle/2=(\|z'\|^2+5\|v'\|^2)/4\). Equivalently, the right side for \(I\) is minus \((a')^tP_5a'/2+(\|r-z'\|^2+5\|t-v'\|^2)/4\), with the minus sign applying to the entire sum. Every primitive column completes to an integral unimodular matrix; the second column plays no role in this particular test. [B18 §§1,3](round018.md) · [B19 §§1–2](round019.md)

The center sets \(w+a'\alpha/2\) depend only on \(a'\bmod2\). The three primitive parity types have minimal squared lengths \(2,3,3\), achieved by \((1,0),(0,1),(1,-1)\). Indeed the form is \(2(a_1+a_2/2)^2+5a_2^2/2\); compare \(a_2=0,\pm1\) and \(|a_2|\ge2\). A longer same-parity column weakens the inequality with the very same centers. All three minimal costs are attained by actual words.

| Column | Exactly the available \((z',v')\) |
|---|---|
| \((1,0)\) | \(v',z'\in\Lambda\), and \(z'-v'\) is in a norm-four conic residue modulo \(2\Lambda\) |
| \((0,1)\) | \(j=2v'\in\Lambda\) is in a norm-four conic residue, and \(2z'\equiv j\pmod{4\Lambda}\) |
| \((1,-1)\) | \(j=2v'\in\Lambda\) is in a norm-four conic residue, and \(2z'\equiv-j\pmod{4\Lambda}\) |

For example the second line has \(y_2=w_2+\alpha/2\), \(z'-v'=2w_1\). Conversely choose a norm-four \(\alpha\) in the residue of \(j\), then solve integrally for \(w_2,w_1\). The other two rows follow by \(z'-v'=2w_1+\alpha\) or \(z'+v'=2(w_1+w_2)\), respectively, with the indicated \(y_2\). Thus there is no relaxation of the discrete geometry in the table.

One genuine compact marking suffices to bound all relevant centers, even for irrational inputs. Write \(t\) in the simple-root basis, subtract its coefficientwise nearest lattice vector via \(w_2\), then reduce \(r-w_2\) modulo \(2\Lambda\) via \(w_1\). Now \(\|t\|\le4\sqrt2,\ \|r\|\le8\sqrt2\). Fixing any actual norm-four \(\alpha\), the first-family center \((\alpha,0)\) has cost at most
\[
 K=1+((8\sqrt2+2)^2+5(4\sqrt2)^2)/4.
\]
Every active center of the full maximum therefore satisfies \(\|r-z'\|^2+5\|t-v'\|^2\le4(K-1)\). These are explicit finite-search bounds on the discrete half-lattice for **every** reduced real pair. Within a compact parallelepiped the maximum of the resulting finitely many affine forms is a rational polyhedral graph. This establishes finite chamber control for the old conic test alone.

## 2. A rational strict gap for the complete old conic test

Use the B19 simple roots \(r_0=H-E_1-E_2-E_3\), \(r_i=E_i-E_{i+1}\), their dual weights \(\omega_i\), and marks \((3,2,4,6,5,4,3,2)\). At the centroid of the B19 tetrahedron the folded coordinates are
\[
 \beta=(15/16)\omega_5+\omega_6/4+\omega_7/8,\qquad
 r=0,\quad s=2\beta,\quad k=7/8,\quad I=-733/320.
\]
Perturb only \(r=\epsilon r_0\), leaving \(s,k\) at these values. This changes both old real vectors \(m_1,m_2\). We prove that (1) still holds for **all** old conics whenever \(|\epsilon|\le1/256\), with the strongest inequality still an equality at this unshifted \(k\).

At \(r=0\) the first family has exactly the B19 three folded candidates (norm-zero, root and norm-four parity type), with values \(-2,3/4,7/8\) for \(k\). For the last type the minimal squared norm of \(z'\) is zero. Every first-family inequality tight at the centroid has \(z'=0\), including all unfolded centers; folded dominant type and equality of the distance term force this. Its derivative in \(r\) vanishes.

For either of the last two families, at \(r=0\) first minimize \(\|2z'\|^2\) in the coset \(\pm j+4\Lambda\). This minimum is invariant under \(W(E_8)\ltimes4\Lambda\). The other squared term is \(5\|j-2t\|^2\), with \(2t=4\beta/5\) in the level-four alcove. Folding \(j\) reduces this distance, and at a folded \(j\) the minimal coset norm is \(\|j\|^2\), by the same closest-orbit fact with target zero. The only integral conic-residue representatives in that alcove are \(\omega_1,\omega_0,\omega_5\). Substitution gives the following exact results.

| \(j\) | \(\|j\|^2\) | Lower bound on \(I\) | Slack at the centroid |
|---|---:|---:|---:|
| \(\omega_1\) | 4 | \(-873/320\) | \(7/16\) |
| \(\omega_0\) | 8 | \(-803/320\) | \(7/32\) |
| \(\omega_5\) | 12 | \(-733/320\) | 0 |

In this computation the bound is \(-3/2-(\|j\|^2+5\|j-2t\|^2)/16\). A folding step preserving distance to \(2t\) must use a wall through that target. The only such simple walls are numbered 0–4; the highest-root pairing of \(2t\) is \(19/5<4\). All these reflections fix \(\omega_5\), so \(j=\omega_5\) is the *unique* unfolded maximizing \(j\). The possible tight \(2z'\) are the four shortest vectors in \(\omega_5+4\Lambda\) or their negatives. Writing \(2z'=\omega_5+4v\) gives \(\langle\omega_5,v\rangle=-2\|v\|^2\) and hence \(\|v\|^2\le3\). Thus \(v=0\) or one of the 240 roots. The four resulting simple-root label tuples are
\[
 (0,0,0,0,0,1,0,0),\quad(0,0,0,0,0,-3,4,0),\quad
 (0,0,0,0,0,1,0,-4),\quad(0,0,0,0,0,1,-4,4).
\]
All pair to zero with \(r_0\). This uses exact finite root enumeration, reproduced below, after excluding every other possible vector by the norm bound.

At \(r=0\), each right side of (1) is in \((1/32)\mathbf Z\), since \(16\beta\in\Lambda\), \(2z',2v'\in\Lambda\) and the lattice is even. Every strict inequality with \(\|z'\|\le8\) remains strict: its change is at most \(4\sqrt2/256<1/32\). For \(\|z'\|>8\), maximize the \(v'\) term over all real vectors and use \(\|s\|^2/20=1013/320\). The right side is at most
\[
 1013/320-\|z'\|^2/4+\sqrt2\|z'\|/512-1<7/8 .
\]
The quadratic is decreasing for \(\|z'\|\ge8\) and the last inequality holds already at 8. All previously tight tests have zero derivative. This proves the asserted full neighbourhood along the line.

**A geometric representative.** Work on the original B15 model with \(U,V,W_i\) the old absolute transforms of \(f^*u,f^*v,f^*w_i\) for the flat genus-one morphism \(f:X'\to B=\mathrm{Bl}_3(\mathbf P^1\times\mathbf P^1)\). Let
\[
 D_0=u+15v/16-w_1/2-w_2/4-w_3/8,\quad D=f^*D_0,\quad
 d=E_5-E_6,\quad \Delta=p_1^*d+\tfrac12p_2^*d.
\]
The four cube vertices in B19 average to \((1/2,1/4,1/8)\). Its fixed finite coordinate change sends \(d\) to \(r_0\). Use the **fixed integral** old translation that centers the unperturbed cube (its second vector is the re-marked \(\mu(E_1+E_2+E_3)\)), followed by the same fixed residual translation as in B19. The perturbed first vector stays \(\epsilon r_0\). The centering changes the differential of \(k\) by \(-\langle d,\mu(E_1+E_2+E_3)\rangle/2=0\), and its residual shift leaves this differential unchanged because the differential of \(s\) is zero. Thus (1) on \(D+\epsilon\Delta\) is exactly the preceding arithmetic after the indicated change of data. This use of \(W(E_8)\) only permutes the exhaustive lattice tests for actual conics. The true geometric statement on \(D+\epsilon\Delta\) will be proved on the specified original model, without postulating a Weyl automorphism of \(X\).

The generic \(f\)-degree of \(\Delta\) is zero. Its generic Jacobian component is \(b_5-b_6\ne0\), with \(b_j=p_1^*E_j-2p_1^*E_4\), \(5\le j\le8\), in the field basis of B15 (7). Indeed the second-factor primes over \(E_5,E_6\) are both vertical. The generic numerical/Picard ranks are 1 and 6, the vertical span has rank 14 and the full relative Cartier dimension is 15. No generic numerical quotient detects this perturbation by itself. [Reviewed B15 §§4–7](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md)

Let \(T=T_{2(b_5-b_6)}\) be the actual doubled field Jacobian translation with the sign convention \(m_f\mapsto m_f+h_f\gamma\). Put
\[
 B_0=32u+24v-16(w_1+w_2+w_3),\qquad B_*=f^*B_0.
\]
On the **full absolute twenty-space**, its restricted action is
\[
 T^n z=z+8n\Delta+n^2 B_*,\qquad
 T^n\Delta=\Delta+nB_*/4,\qquad T^n f^*L=f^*L
 \quad (n\in\mathbf Z).                                            \tag{2}
\]
In particular no split-prime correction is omitted in these literal vector identities. B15 proves the actual doubled action and its full-vector form (10). The B16 nonauthor review §§8–9 reconstructs the five full matrices by the actual mixed intersection forms on the flopped model, fixed split components and the field generators. Its explicit matrix computation itself is reviewer evidence, a dependency for separate nonauthor checking here. The replay below forms \(T=T_{2b_5}T_{2b_6}^{-1}\) and verifies (2) for \(n=1\) in all twenty coordinates. The fixed base then gives the formula for all positive and negative integers by the group law. [B16 review §§8–9](round016-review-k3-and-elliptic-base-covers.md) · [Full matrix source](round016_review_certificate.json)

Since \(a(D)=5,\ a(\Delta)=a(z)=0,\ a(B_*)=128\), every class \(x(\epsilon,\tau)=D+\epsilon\Delta+\tau z\) in \(\bar E\) must satisfy
\[
                     5+32n\epsilon+128n^2\tau\ge0
                     \quad\text{for every } n\in\mathbf Z.           \tag{3}
\]
For \(\epsilon=1/256,\tau=0,n=-41\) the trace is \(-1/8\); hence this rational class lies outside even \(\bar E\), strictly. With \(n=-80\), (3) requires \(\tau\ge1/163840\). Every actual-effective roof built from integral lifts therefore has a positive gap above the complete old conic bound at this real pair. This refutes the proposed sufficiency of that family of necessary inequalities. It does not refute that a menu could cover all *true* movable inputs.

For any fixed \(g\in\Psi\), \(a(gD)\ge5\) by B19’s cube-corner argument using the reviewed B15 ray minima. For any finite list of such \(g\), continuity gives \(a(g(D+\epsilon\Delta))>0\) simultaneously for sufficiently small \(|\epsilon|\). Equation (3) nevertheless detects every nonzero \(\epsilon\) at \(\tau=0\). Thus testing finitely many fixed full-group words with the old trace cannot characterize pseudoeffectivity in any neighbourhood of this point. The words used here are genuine powers of a single doubled field translation.

## 3. A dimension-independent lemma on a unipotent orbit

Let \(C\) be a closed convex cone in a finite-dimensional real vector space. Suppose a linear automorphism \(T\) preserves \(C\) in both directions and fixes a subspace \(F\) pointwise. Take \(D,B\in F\), \(Z\in C\), a vector \(\Delta\), and \(A>0\) satisfying
\[
       TZ=Z+A\Delta+B,\qquad T\Delta=\Delta+2B/A .
\]
Assume there is a linear \(h\ge0\) on \(C\) with \(h(D)=h(\Delta)=0\), \(h(Z)>0\). Assume \(-B\notin C\), and
\[
      \{b\ge0:D-bB\in C\}=[0,b_*],\qquad 0<b_*<\infty .
\]
Only the one-dimensional section of \(C\cap F\) in this last display has to be known. For each \(e\), put \(t_C(e)=\inf\{t:D+e\Delta+tZ\in C\}\).

Then the infimum is finite and achieved for all sufficiently small \(|e|\). For \(e\ne0\) there, it is positive, and
\[
                \lim_{e\to0}\frac{t_C(e)}{e^2}=\frac1{A^2b_*}.       \tag{4}
\]
If the segment \(D-bB\), \(0\le b<b_*\), lies in a possibly nonclosed convex subcone \(C_{\rm act}\subset C\) containing all \(T^nZ\), the upper constructions below belong to that subcone with finite presentations.

**Upper construction.** By induction \(T^nZ=Z+An\Delta+n^2B\) for every signed integer. For \(t>0\) let \(\lambda=e/(At), n=\lfloor\lambda\rfloor,\ u=\lambda-n\). The sum of two actual orbit classes is
\[
 t[(1-u)T^nZ+uT^{n+1}Z]
   =tZ+e\Delta+\big(e^2/(A^2t)+tu(1-u)\big)B.
\]
The rounding error is in \([0,t/4]\), uniformly for either sign and all words. Consequently
\[
                 e^2/(A^2t)+t/4\le b_*                              \tag{5}
\]
is sufficient. The line of admissible heights is upward closed since \(Z\in C\); it is closed since \(C\) is closed and bounded below by zero by \(h\). For fixed \(c>1/(A^2b_*)\), \(t=ce^2\) satisfies (5) strictly for all sufficiently small \(|e|>0\).

**Lower necessity.** If \(D+e\Delta\in C\) with \(e\ne0\), its integer translates are \(D+e\Delta+2neB/A\). By scaling the sequence with sign chosen to decrease the \(B\) coefficient, closedness would give \(-B\in C\). Thus \(t_C(e)>0\). For threshold points choose \(n\) nearest to \(-e/(At)\), \(v=n+e/(At)\in[-1/2,1/2]\). Their actual transforms have the exact form
\[
       D-\frac{e^2}{A^2t}B+tZ+Atv\Delta+tv^2B .                       \tag{6}
\]
The three remainder coefficients have absolute values at most \(t,At/2,t/4\), including when \(n\) diverges. If \(t_C(e)/e^2\to0\) along a sequence, the coefficient of \(-B\) tends to infinity while all remainders tend to zero; divide (6) by \(e^2/(A^2t)\) to contradict \(-B\notin C\). Any other convergent ratio subsequence has positive limit \(c\) bounded above by the upper construction. Taking the limit in (6) gives \(D-B/(A^2c)\in C\), hence \(c\ge1/(A^2b_*)\). This proves (4).

**Quantitative version.** Suppose a global supporting linear form \(L\ge0\) on \(C\) has \(L(B)>0\) and \(L(D)=b_*L(B)\). Applying \(L\) to (6) gives the necessary inequality
\[
 e^2/(A^2t)\le b_*+K t,\qquad
 K=\tfrac14+\tfrac{A|L(\Delta)|}{2L(B)}+\tfrac{|L(Z)|}{L(B)} .        \tag{7}
\]
Write \(q=e^2/A^2\). The smaller solution of equality in (5) is \(2q/(b_*+\sqrt{b_*^2-q})\), valid for \(q\le b_*^2\). Inequality (7) implies the lower bound \(2q/(b_*+\sqrt{b_*^2+4Kq})\). Both expressions are \(q/b_*+O(q^2)\), by Taylor expansion at the strictly positive \(b_*\) or by rationalizing their differences. This proves \(t_C(e)=e^2/(A^2b_*)+O(e^4)\), with constants depending on the fixed marked data. Interior thresholds at a fixed finite \(e\) need not equal their leading quadratic term.

## 4. The two genuine boundary thresholds on the original model

Apply the lemma with \(A=8, Z=z, F=f^*N^1(B)_\mathbf R\) and \(B=B_*\) as a vector. The functional \(h\) is the generic genus-one degree, with \(h(z)=4\), \(h(D)=h(\Delta)=0\) and \(h\ge0\) on \(\bar E\). The old fibre \(z\) has a free pencil on the original model, so all its actual transforms are effective and movable. The cone \(\bar E\) and its subcone \(\mathcal M\) are closed and convex. Actual translations fix the base and preserve them. Finally \(a(-B_*)=-128<0\), so \(-B_*\) belongs to neither.

For a real base divisor \(L_0\), \(f^*L_0\in\bar E\) if and only if \(L_0\) is pseudoeffective on \(B\). For necessity, on the projective smooth model \(X'\) intersect with a very ample total-space Cartier class \(H'\) and push down by \(f\). This linear map takes pseudoeffective divisor classes to pseudoeffective divisor classes on the surface: for individual effective divisors choose a general very ample member meeting them properly and use continuity for the closure. On base pullbacks it is multiplication by \(h(H')>0\). Sufficiency follows by pullback and continuity. On this del Pezzo the effective cone is closed and generated by the ten actual \((-1)\)-curves: its dual is the nef cone cut out by those ten inequalities, and surface numerical curves and divisors have the same intersection pairing. For the movable cone, the reviewed B15 degree-zero face gives \(f^*L_0\in\mathcal M\) if and only if \(L_0\) is nef on the base. The ten base-nef generators are actual free lines. [B15 §§6,8 and B16 review](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md)

The limiting \(b_*\) is the minimum of the strictly positive ratios \((D_0\cdot J)/(B_0\cdot J)\) over the ten rays of the relevant dual surface cone. The table gives the least ratio in each displayed type; \(i,j\in\{1,2,3\}\) and \(i\ne j\).

| Cone tested on base | Test \(J\) | Least ratio |
|---|---|---:|
| Effective | \(u\) | \(5/128\) |
| Effective | \(v\) | \(1/32\) |
| Effective | \(u+v-w_i-w_j\) | \(19/384\) |
| Effective | \(u+v-w_i\) | \(23/640\) |
| Effective | \(u+2v-\sum w_i\) | \(33/640\) |
| Effective | \(2u+v-\sum w_i\) | \(1/16\) |
| Nef | \(w_i\) | \(1/128\) |
| Nef | \(u-w_i\) | \(7/128\) |
| Nef | \(v-w_i\) | \(1/32\) |
| Nef | \(u+v-\sum w_i\) | \(17/128\) |

Thus \(b_{\bar E}=1/32\) from \(v\), and \(b_{\mathcal M}=1/128\) from \(w_3\). Their supports extend to the total-space cones. With the same very ample \(H'\) take \(L_E(x)=H' f^*v\,x\) and \(L_M(x)=H' f^*w_3\,x\). The first is nonnegative on every effective class since \(v\) is a free base ruling. The second is nonnegative on movable divisors by choosing a member avoiding the effective pullback prime components of \(w_3\) and intersecting the proper effective intersection with \(H'\). Both pass to limits. Their restrictions to the base space are \(h(H')\) times the corresponding surface pairings. They therefore satisfy (7). The first paragraph’s two quartic-error statements follow.

The upper constructions pay actual effectivity: whenever (5) holds, the residual base divisor is a finite nonnegative sum of the appropriate ten actual generators; add to it the two actual translated old-fibre classes. For example, with \(0<|\epsilon|\le1/256\), \(\tau=4\epsilon^2\) suffices for actual effective movability: the worst coefficient is \(1/256+\epsilon^2\le1/128\). For every fixed \(1/2<c<2\), these arguments give actually effective, big, nonmovable \(D+\epsilon\Delta+c\epsilon^2z\) for all sufficiently small nonzero \(\epsilon\). For bigness choose \(1/2<c'<c\): the constructed class at \(c'\epsilon^2\) is actually effective with ample restriction \(P_5\) to the old generic abelian surface. It is a finite sum of rational effective witnesses; alternatively the explicit two translated fibre and base terms are rational classes regardless of their real coefficients. A positive old-fibre addition to any effective real combination with ample old generic restriction is big: for a rational class with big generic restriction extend a generic section after an ample base twist, then use convexity; for a real combination, approximate its finitely many positive weights from below by rational ones retaining generic ampleness, and add the effective remainder. The lower threshold for \(\mathcal M\) excludes movability at \(c\epsilon^2\). For any fixed \(c>2\), the actual effective movable construction applies for sufficiently small \(\epsilon\). Both statements allow irrational input.

**Comparison with the existing germ.** B15 already provides one finite effective cone family near this face for original full-minimum movable-interior inputs and every fixed actual transport. The present lemma takes points before such minimization, determines two distinct transverse orders with their leading constants, and produces both a necessary full-group separation and sufficient actual effective combinations. Applying just the two signs of a Jacobian basis once does not give the global inequality (3). At \(\tau=0\) along this perturbation, a single translation and its inverse both have positive trace for small \(\epsilon\). At positive height of order \(\epsilon^2\), the actual exponent in (5) or (6) has order \(1/|\epsilon|\). The parabolic reduction uses those powers. It neither establishes finite word detection nor extends B15’s fixed-transport constants to arbitrary varying full-group markings.

The *full-minimum comparisons* for the two signs must also be distinguished from their nonnegativity tests. If the point itself is asserted minimal, then on this transverse plane \(a(T^{\pm1}x)\ge a(x)\), hence \(|\epsilon|\le4\tau\) by (3). At \(\tau=0\) these two comparisons force \(\epsilon=0\), correctly recovering the original base class. More generally at fibre degree zero the two signs of a doubled basis force \(Q_a(m_f,\gamma_i)=0\) for each basis element, hence \(m_f=0\) by the positive-definite actual height. The direction \(b_5-b_6\) is primitive and can be chosen in such a basis. On this specific plane with \(0<\tau\le1/64\), the short comparison for our single direction already gives a **sufficient actual movable presentation** on the reduced sector: \(\epsilon^2/(64\tau)+\tau/4\le\tau/2\le1/128\). The interpolation therefore uses only \(Z,TZ,T^{-1}Z\) and the ten free base generators, since \(|\epsilon/(8\tau)|\le1/2\). Outside that reduced sector, including where the two different quadratic thresholds occur, the same comparison can reject genuine effective and movable points as nonminimal; it is not a necessary test for their cone membership. This supplies the exact short-word conclusion on the stated transverse section and leaves the previous B15 ambient full-minimum germ at its original scope.

## 5. Exact replay and input status

The script below uses the standard library, the pinned B19 lattice routines and the frozen B16 integer matrices. It independently verifies the three level-four minima, all short directions at the active coset, the sign-insensitive directional flats, all twenty coordinates in (2), the two rational witness traces, and the two surface dual minima. To run without creating another file, read this manuscript in its own directory and execute the single Python fenced block, for example using the delimiter `w = chr(96)*3` and then `exec(open("round020.md").read().split("\n"+w+"python\n")[1].split("\n"+w)[0])` under `python -B`. The numerical source matrices in the exact B16 review evidence require nonauthor confirmation for a separate theorem that depends on these entries. The B15 abstract positive-definite height and (10) suffice for sign separation without the explicit coefficient 32.

```python
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json
import round019_verify as a

b = a.b
def hashed(path):
    return sha256(Path(path).read_bytes()).hexdigest()

assert hashed("round019_verify.py") == "cd4d3d188c66b5b30e398759ab011eb0f9f2291c71e010f10a49c3e57f50f328"
assert hashed("round019_certificate.json") == "2dd4b56d7844dece6b3158d4ddd8b1cd82df6fd8f755c2408aef4f4d5e0616ce"
assert hashed("round016_review_certificate.json") == "7dda63e5759c0f327882dda2b77f8c9b233b5df8d6c3aebb3a1473e82141f5ed"
assert hashed("round019.md") == "3dc7da20b30d1160b98e6da2a6c80c37ae90334b710182b5e4972f3574ccb1f2"
centroid = (0,0,0,0,0,Q(15,16),Q(1,4),Q(1,8))
k0 = Q(7,8)
s = a.fmul(2,centroid)
two_t = a.fmul(Q(2,5),s)
I0 = k0-Q(a.norm(s),20)
assert I0 == -Q(733,320) and a.dot(a.MARKS,two_t)==Q(19,5)
conic_planes = json.loads(Path("round019_certificate.json").read_bytes())["three_conic_cells"]
assert [a.affine_value(tuple(map(Q,z["plane"])),centroid) for z in conic_planes] == [-2,Q(3,4),k0]
costs = {}
for j in a.lattice_alcove(4):
    if a.norm(j)%4==0 and any(v%2 for v in j):
        costs[j] = -Q(3,2)-(a.norm(j)+5*a.norm(a.fsub(j,two_t)))/16
assert costs == {a.UNIT[1]:-Q(873,320),a.UNIT[0]:-Q(803,320),a.UNIT[5]:I0}
target = a.raw(a.UNIT[5])
roots = a.b18.full_short_ball()[2]
shortest = [target]+[b.add(target,b.mul(4,v)) for v in roots if b.height(v,target)==-4]
assert len(roots)==240 and len(shortest)==4
assert all(b.height(x,x)==12 and b.height(x,a.ROOTS[0])==0 for x in shortest)
d = b.sub(b.E[5],b.E[6])
assert a.action(d,a.CUBE_WORD,False)==a.ROOTS[0] and b.height(b.mu(b.A),d)==0
Dlt = b.absolute(d,b.mul(Q(1,2),d))
Z = b.absolute(b.F)
U = b.absolute(b.add(b.A,b.F),b.A,-1)
V = b.absolute(right=b.N)
W = [b.absolute(right=b.E[i]) for i in (1,2,3)]
def lifted(x):
    return b.add(b.mul(x[0],U),b.mul(x[1],V),*[b.mul(-c,w) for c,w in zip(x[2:],W)])
D0 = (1,Q(15,16),Q(1,2),Q(1,4),Q(1,8))
B0 = (32,24,16,16,16)
D,B = lifted(D0),lifted(B0)
j16 = json.loads(Path("round016_review_certificate.json").read_bytes())["absolute_computation"]
T1,T2 = j16["five_integral_20_by_20_generators_rows"][:2]
def apply(M,x):
    return tuple(a.dot(row,x) for row in M)
# T=T1*T2^{-1}, with commuting geometric translations, so T(x)=y iff T1(x)=T2(y).
for x,y in [(Z,b.add(Z,b.mul(8,Dlt),B)),(Dlt,b.add(Dlt,b.mul(Q(1,4),B)))]+[(x,x) for x in [U,V,*W]]:
    assert apply(T1,x)==apply(T2,y)
def trace(x):
    p,off,q=b.binary(x)
    return p+q
assert [trace(x) for x in (D,Dlt,Z,B)]==[5,0,0,128]
eps = Q(1,256)
assert 5+32*(-41)*eps==-Q(1,8)
assert -(5+32*(-80)*eps)/(128*80**2)==Q(1,163840)
def surf(p,q):
    return p[0]*q[1]+p[1]*q[0]-a.dot(p[2:],q[2:])
u,v0=(1,0,0,0,0),(0,1,0,0,0)
ex=[(0,0)+tuple(-int(i==j) for j in range(3)) for i in range(3)]
nef=[u,v0]+[b.sub(b.add(u,v0),b.add(ex[i],ex[j])) for i,j in combinations(range(3),2)]
nef += [b.sub(b.add(u,v0),x) for x in ex]
nef += [b.sub(b.add(u,b.mul(2,v0)),b.add(*ex)),b.sub(b.add(b.mul(2,u),v0),b.add(*ex))]
minus_one=ex+[b.sub(t,x) for t in (u,v0) for x in ex]+[b.sub(b.add(u,v0),b.add(*ex))]
def base_limit(tests):
    assert len(tests)==10
    return min(Q(surf(D0,t),surf(B0,t)) for t in tests)
assert (base_limit(nef),base_limit(minus_one))==(Q(1,32),Q(1,128))
print("3 column parities; 4 tight half-lattice directions; full 20-coordinate T identities")
print("trace -1/8; necessary fibre shift 1/163840; leading thresholds 1/2 and 2")
```

**Dependencies and next obligation.** B17, B18 and B19 remain author candidates pending nonauthor review. Here B19 §§1–2,5 provides the conic parameters, the tetrahedron-centroid marking and its word; the full roof classification in B19 §§3–4 and the all-order B18 spaces are unnecessary. The model and actual base/Jacobian facts are B15 §§2,4–8 in the reviewed [canonical source](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md), SHA-256 `810131235a853f026c08211e70369d5eab19294ceb054843f20407c7ab7c3cb1`. Equations (2) and the constants depend on B16 §§8–9 and its matrix evidence pinned in the replay; proving the primary geometry requires the genuine field Jacobian and the two flop stages. The original B19 author-source hash was `62b545ec0502046d1f557fd919dfe760dfad9492f5f52c13a3e0994e7b8b23c8`; the script binds Main’s subsequent two-space normalization without a mathematical change. The exact B17/B18 manuscript hashes are `610db927c38a03d6acbb4fb2d355a93d1f80e8ca578ee2480abc9ccad029cf0b` and `5606bb5e8b6be580f8104bc2fd5e56976b10183d1d066f634557f1274c5eefdb`.

The old-conic polyhedron is too large on unrestricted paired real directions. The next positive test is to use transformed *actual elliptic fibre degrees* to identify which part of that larger polyhedron can contain an unclassified nonbig closed-movable limit, keeping the joint old torus and the full height and vertical coordinates. The dimension-free lemma applies only when its genuine group action and one-dimensional base-face section are known. It provides neither a finite list of all cusps nor a uniform estimate over unrelated actual markings. No unclassified residual movable point has been exhibited. The global finite ambient effective cover and the unrestricted ordinary domains and original unmarked finiteness remain OPEN.
