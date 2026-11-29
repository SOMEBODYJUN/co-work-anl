# The fifth plane, its full-group trace, and 60,480 asymmetric section thresholds

**Boss3 informed-b, actual round 017. Candidate for independent mathematical review.** On the fixed very general complex diagonal banana threefold, the fifth del Pezzo plane class has full-group minimum trace **six**. Four contracted base curves each split into two rigid primes upstairs. Those primes survive every actual change of marking. This also gives the minimum over the full group on the entire real marked base nef cone as the smaller of two explicit old traces. The same formula extends to the six-dimensional cone obtained by adjoining the old abelian fibre, where the big and nonbig sectors can also be determined. For original full-minimum inputs, elliptic lattice rounding after any *fixed* transport has bounded exponents and moves the whole absolute class by at most a constant times its elliptic degree.

On the same threefold, repeat the construction in actual plane blowdown markings and return to one fixed plane by old elliptic translations. In 60,480 of the \(5^8\) trace-five translation residues the highest section shift in every order \(n\) is exactly \(n(H\cdot S_\eta)/5\). At that shift the invariant pointed-line jet space has dimension \(\binom{n+2}{2}\) and its trace-free companion vanishes. A marked quintic section gives an explicit threshold-one instance. Every plane in this family has a finite actual effective neighbourhood cone for the original full-minimum inputs in their original coordinates, at any fixed transport of a big base point. The unrestricted absolute and relative Morrison–Kawamata A+B+C problem, ordinary faithful domains and the original unmarked finiteness statements remain **OPEN**. Even on this threefold the compact remaining mixed boundary has no complete cover. [Mission](../../../../archives/morrison-kawamata-cone/state/mission_original.md) · [Exact conventions](../../../../archives/morrison-kawamata-cone/state/formulation_precision.md) · [Reviewed B14/B15 publication](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md)

## 1. The two morphisms and the numerical spaces

Let \(R\to B_0=\mathbf P^1\) be the very general rational elliptic surface obtained from a cubic pencil. Its old line, exceptional sections, fibre and origin are \(H,E_1,\ldots,E_9,F=3H-\sum E_i,O=E_9\). Its twelve singular fibres are integral nodal cubics. Let \(X=\mathrm{Bl}_\Delta(R\times_{B_0}R)\), with projections \(p_1,p_2\), strict diagonal \(\delta\) and \(z=p_1^*F=p_2^*F\). All projective small markings use the prime divisorial valuations of the same function field. The rank-twenty absolute Cartier lattice is the direct sum of the two surface Picards and \(\mathbf Z\delta\) modulo the indicated fibre relation. Numerical and line classes agree integrally. Write \(E\) for finite nonnegative real combinations of actual effective Cartier classes, \(\mathcal M=\overline{\operatorname{Mov}}(X)\), and \(C=E\cap\mathcal M\). The group \(\Psi\) is the faithful numerical image of actual absolute pseudo-automorphisms. We write matrices acting on divisor columns, including pullbacks and their composites. The old over-identity group \(J=\Lambda^2\rtimes{\rm GL}_2(\mathbf Z)\), where \(\Lambda=(O,F)^\perp\) with positive pairing \(\langle u,v\rangle=-u\cdot v\), is a specified subgroup. No generation assertion for the full \(\Psi\) is needed. [B14, §§1,5](round014.md) · [B16, §§1,3](round016-review-k3-and-elliptic-base-covers.md)

In old coordinates the divisor is \((P,m,k)\), where \(P=\left(\begin{smallmatrix}p&b\\b&q\end{smallmatrix}\right)\) is the generic elliptic-square polarization, \(m\in\Lambda^2\), and \(k\) is its degree on the pair of zero sections. In these coordinates
\[
 (D_1,D_2,-b)=((p+b)O+m_1,\,(q+b)O+m_2,\,-b),\quad
 x=p_1^*D_1+p_2^*D_2-b\delta+(k+p+q+b)z.
\]
The old fibre-affine change \((s,t)\mapsto G(s,t)+w\) has full pullback
\[
 (P,m,k)\longmapsto
 \big(G^tPG,\ G^t(m-Pw),\ k-\langle m,w\rangle+\tfrac12\langle w,Pw\rangle\big).
 \tag{1}
\]
The integral height is \(a(x)=p+q\). It is nonnegative on actual effective divisors, since the sum of the two old elliptic axes is ample on the generic elliptic square.

Put \(A=E_1+E_2+E_3,\ N=H-E_4,\ U=p_1^*A+p_2^*A-\delta+z,\ V=p_2^*N,\ W_i=p_2^*E_i\) for \(1\le i\le3\). The relative secant construction of B14 flops the six ordered curves \((E_i,E_j)\), \(i\ne j\le3\). On its projective smooth model \(X^+\), \(U\) gives a connected K3 pencil with precisely three reduced three-component fibres. The old map \(V\) has degree zero on those curves and descends. The product of these maps to \(Z=\mathbf P^1_\lambda\times\mathbf P^1_v\) has precisely the three point-image divisors \(W_i\), over \(q_i=(\lambda_i,v_i)\). The two point parameters have common factor \(W_i\). Off that factor the residual ideal is supported on the two section curves
\[
 (E_i,N-E_i),\qquad (Q,N-E_i),\qquad Q=2H-\sum_{j=5}^9E_j .
\]
The local form at their intersections with \(W_i\) is \((wx,wy)\). The six disjoint residual \((-1,-1)\) curves must be flopped as well. Blowing them up principalizes the ideals, and the projective opposite ruling contraction yields a smooth \(X'\) and the flat connected map
\[
 f:X'\longrightarrow B=\mathrm{Bl}_{q_1,q_2,q_3}Z,\qquad f^*e_i=W_i .
 \tag{2}
\]
Indeed those three original divisors each dominate their own exceptional curve on \(B\), ruling out divisors over points. This is the model used in the whole argument. The \(e_i\) here are the three exceptional lines of the quadric marking. [B14, §§4–5](round014.md) · [B15, §§2–3](round015.md) · [B16, §5](round016-review-k3-and-elliptic-base-covers.md)

The generic elliptic field is \(\mathbf C(\lambda,v)\). Its degree-one origin comes from \(p_1^*E_4\), and its actual rational Jacobian \(M\) is free of rank five. On the generic \(V\)-K3 the elliptic frame has discriminant 512 and exactly \(A_1^4\) of fibre roots. The absolute vertical span \(\mathcal W\) has dimension fourteen, generated by \(p_2^*N^\perp,\ U,\ p_1^*E_1,p_1^*E_2,p_1^*E_3,p_1^*Q\). Of these fourteen dimensions only the five base pullbacks die in the whole relative Cartier space. The nine split base curves are the three strict \(\lambda_i\)-lines, the five \(v_j\)-lines for \(5\le j\le9\), and the strict graph of bidegree \((1,1)\) through the \(q_i\). They give nine independent component directions modulo base. The eighty contracted section pairs of B15 §5 detect relative dimension fifteen by a minor of determinant \(-2\). The absolute, full relative, actual generic Picard and generic numerical dimensions are respectively \(20,15,6,1\). For the distinct K3 map \(U\) the full relative dimension is nineteen, the vertical rank is seven and generic restriction image rank is thirteen. [B15, §§4–5](round015.md) · [B16, §§6,8](round016-review-k3-and-elliptic-base-covers.md)

Let \(\mathcal T\) be the unit-norm movable-interior representatives whose old trace is minimal over the full \(\Psi\)-orbit and which satisfy the old binary Gauss and old translation reduction B12 (8). Put \(\mathcal L=\overline{\mathcal T}\) on the unit sphere. Write \(\mathcal F=f^*\operatorname{Nef}(B)\), \(h\) for generic degree under \(f\). The complete reviewed real-face result is \(\mathcal M\cap\ker h=\mathcal M\cap\mathcal W=\mathcal F\). In particular it applies to a closed movable limit with no given effective presentation. Its proof first eliminates the generic degree-zero Picard part by translation. On a very general base-curve slice the component inequalities of a signed vertical divisor force the coefficients to be multiples of the whole-fibre multiplicity vectors. Flatness ensures every vertical prime is tested. Moving tests on the surface primes then make the base divisor nef. All ten generators of the resulting face are actual basepoint-free lines. The reviewed covering theorem supplies *one* finite family of rational polyhedral cones in actual \(E\) for this normalized face and all its fixed actual transports. The neighbourhood and entry time can depend on the fixed transport and point. The corresponding B14 triple-pencil cone \(K_U\subset C\) covers each original full minimum satisfying \(a(x)\ge M_U\ell_U(gx)\) after the specified fixed transport. [B12, §§7–8](round012.md) · [B15, §§7–8](round015.md) · [B16 V2 ruling](round016-supplement-elliptic-publication-v2.md)

## 2. Split contracted curves distinguish the fifth plane

In formulas on \(B\) and their injective pullback, use \(u,v,w_i\) for the two ruling classes and three positive exceptional classes. The pullbacks are \(U,V,W_i\). Set
\[
 L=2u+v-\sum w_i,\quad e'_i=u-w_i\ (i=1,2,3),\quad
 e'_4=u+v-\sum w_i .
\]
The plane contraction with line \(L\) blows down the four disjoint \((-1)\)-curves \(e'_i\). These are the three strict \(\lambda_i\)-lines and the strict graph. Intersection on the blown-up quadric gives \(L^2=1,\ L e'_i=0,\ e'_i e'_j=-\delta_{ij}\). The pullback in (2) preserves the integral line identities
\[
 K_i=L-e'_i\ (1\le i\le4),\qquad
 V=2L-\sum_{i=1}^4 e'_i,\qquad J_i=V+e'_i\ (1\le i\le4).
 \tag{3}
\]
Here and below a base class in a threefold expression denotes its pullback. Specifically \(K_4=U\), and \(K_i=U+V-W_j-W_k\) for \(\{i,j,k\}=\{1,2,3\}\). The four \(K_i\) are the reviewed triple K3 pencils of full minimum four. The other four planes are \(J_i=U+V-W_i\) for \(i\le3\) and \(J_4=U+2V-\sum W_i\), all of full minimum five. The remaining conic pencil \(V\) has full minimum two. [B15, §6](round015.md) · [B16, §7](round016-review-k3-and-elliptic-base-covers.md)

Each \(f^*e'_i\) contains at least two distinct effective prime divisors. For \(i\le3\) its primes have classes
\[
  p_1^*E_i,\qquad U-W_i-p_1^*E_i.
\]
Both have multiplicity one from the reduced triple. Over the strict graph one is \(p_1^*Q\), the other the origin component. On the generic \(V\)-K3 the graph fibre has exactly two components, by the complete four-root list and its section. The nonidentity component is a smooth rational \((-2)\)-curve, and the section meets the other with multiplicity one in the whole fibre. The identity component is also a rational \((-2)\)-curve. Its square is negative by connectedness and the fibre intersection matrix, and adjunction on the K3 gives square at least \(-2\). Intersecting both components with the whole fibre then forces both multiplicities to be one. Thus the second prime has class \(U+V-\sum W_i-p_1^*Q\). Already the existence of two primes with positive multiplicities suffices for the lower bound.

For every integer \(n\ge1\), \(h^0(B,ne'_i)=1\), by the negative self-intersection and induction after removing the forced component. Connected Stein pushforward gives \(h^0(X',nf^*e'_i)=1\). For each prime \(P_i\) appearing in that pullback, multiplication by the equation of the complementary effective divisor embeds \(H^0(nP_i)\) into this one-dimensional space. Hence **each component is rigid at every power**. Under any actual pseudo-automorphism \(g\), its strict transform is still a prime, and the section spaces agree on normal small markings because they consist of the rational functions whose principal divisors plus the prescribed line are nonnegative at all prime valuations. This assertion uses actual divisor classes and smallness.

An effective old prime of trace zero must be a whole old fibre. In fact a prime dominating \(B_0\) restricts to a nonzero effective divisor on the old generic elliptic square. It has strictly positive intersection with the sum of the two axes, namely its trace. A vertical prime coincides with an old fibre because every fibre product of an old smooth or integral nodal cubic with itself is geometrically integral and generically reduced, and its small resolution adds no divisors. The old fibres on smooth \(X\) are Cartier and have no embedded primes, so their generic reducedness implies reducedness. All old fibres are linearly equivalent to \(z\), which lies in a moving pencil. Thus none of the transformed rigid primes has trace zero. Integrality gives \(a(gP_i)\ge1\) for **every** \(g\in\Psi\). By (3),
\[
 a(gL)=a(gK_i)+a(g f^*e'_i)\ \ge\ 4+1+1=6
 \qquad (g\in\Psi).
 \tag{4}
\]
The old matrix of \(L\) is \((p,b,q)=(4,2,3)\). With columns \((0,1)^t,(1,-1)^t\) the actual old matrix \(G\in{\rm GL}_2(\mathbf Z)\) gives trace six. Hence **the fifth primitive plane has full minimum six** and is inequivalent under \(\Psi\) to each of the other four planes. The proof makes no identification among those four or assumption on lifting a base permutation.

## 3. Exact minimum for all real base-nef classes

For \(D=d u+s v-\sum c_iw_i\in\operatorname{Nef}(B)_{\mathbf R}\), including its boundary and zero, the full-group minimum is attained and equals
\[
 \boxed{\displaystyle \min_{g\in\Psi} a(g f^*D)=
 \min\{\,4d+2s-\sum c_i,\quad 4d+4s-2\sum c_i\,\}.}
 \tag{5}
\]
The identity and the fixed old \(G\) in (4), with zero translation in (1), attain the two displayed linear functionals on the entire absolute lattice. On this marked subspace the old matrix is \((2d,d,2d+2s-\sum c_i)\). The second trace is \(p-2b+2q\). The minimizing choice changes across \(2s=\sum c_i\).

| Nef generator | Number | Original trace | Trace after \(G\) |
|---|---:|---:|---:|
| \(V\) | 1 | 2 | 4 |
| \(K_i\) | 4 | 4 | 4 |
| \(J_i\) | 4 | 5 | 6 |
| \(L\) | 1 | 7 | 6 |

For any actual \(g\), let \(l=a(gL)\). If \(l=6\), each \(a(g e'_i)\ge2\) and \(a(gK_i)\ge4\) give equality in both, by (3). The five classes \(L,e'_1,\ldots,e'_4\) span the base and hence specify this entire restricted trace. It equals the second column of values, since the marked \(G\) realizes six. In particular \(a(gV)=4\) and \(a(gJ_i)=6\). If \(l\ge7\), then on \(L\) this height dominates the original seven, and on \(V,K_i,J_i\) it dominates their respective full minima \(2,4,5\), attained simultaneously in the original marking. These ten rays generate the whole closed real nef cone, so linearity gives domination of the original trace there. The two integral alternatives exhaust all actual \(g\), even when \(D\) is irrational. This proves (5). At an interior point a strict inequality on any generator gives strict inequality for that branch, since an interior class has a positive contribution from each ray. Therefore only these two restricted functionals can minimize on the relative interior, with both possible on the equality wall. This describes restricted linear forms, not the group stabilizers.

For every actual \(g\) and \(s_0\in\mathcal F\) the ten-ray comparison also gives
\[
                          a(g s_0)\ge \tfrac67\,a(s_0).                  \tag{6}
\]
The constant is sharp on \(L\). For a transported class \(t f^*D\) with \(t\in\Psi\), the same minimum is realized by the two words \(t^{-1}\) and \(G t^{-1}\) as appropriate. Neither an assumed finite-index subgroup nor a sampled family of words entered (4)–(6).

**Extension off the marked face.** Let \(D\in\operatorname{Nef}(B)_{\mathbf R}\), \(t\in\mathbf R\). Then \(f^*D+tz\) is pseudoeffective exactly for \(t\ge0\), and every such allowed point belongs to the rational polyhedral cone \(\operatorname{cone}(\mathcal F,z)\subset C\) generated by the ten marked base rays and the actual old fibre. This cone has dimension six. For \(t\ge0\) the minimum of \(a(g(f^*D+tz))\) is exactly (5), independently of \(t\), with the same two attaining choices. Indeed \(z\) has nonnegative trace under every actual word, and both old attaining words fix \(z\) of trace zero. The generic elliptic degree of the whole vector is \(4t\), by the mixed intersection computation in §6. This detects the genuine closed pseudoeffective obstruction for every negative \(t\), proves the dimension claim, and supplies a single effective cone for all positive shifts on all real base directions in this marking.

For \(t=0\), the class is nef on \(X'\), pulled back from a surface, hence nonbig there and on the original small marking. For \(t>0\) and \(D\notin\mathbf R_{\ge0}V\) the vector is in the absolute movable interior and is big. Indeed in any generating expression for \(D\) at least one non-\(V\) generator occurs with positive coefficient. All nine such generators restrict amply to the old generic elliptic square by their positive definite matrices. The direct-image argument at the end of §7 shows that any one of these generators plus any positive old-fibre shift is movable interior. The rest is a sum of movable classes. Bigness also follows from the ample old generic restriction and the positive old-fibre shift argument of §6. On the remaining side \(D=sV,\ s\ge0\), the class is \(p_2^*(sN+tF)\), nef on the original model and nonbig by pullback from the surface. Thus all big/nonbig decisions use an actual nef model or moving sections. In particular every non-\(V\) real base direction has an old-reduced representative in \(\mathcal L\): choose an attaining old word in (5), add \(tz\) with \(t\downarrow0\), and use the same old reduction throughout. The old generic matrix is positive definite, so a closest integral translation exists for its \(k\)-quadratic. Both its linear part and the choice of binary Gauss basis are independent of the added constant \(t\).

## 4. Rounding in the transported original height

Let \(x\in C\) attain its full absolute trace minimum. Fix any actual \(g\) and set \(y=gx,\ a_g=a\circ g^{-1}\). Write \(h\) for the degree of an absolute divisor on the generic curve of (2), and \(m_f\in M_{\mathbf R}\) for its degree-zero Picard vector after removing \(h\) times the chosen origin. The common kernel of \((h,m_f)\) is the fourteen-dimensional \(\mathcal W\). Choose the fixed rational lifting \(l_M\) of B15 (7), with four first-factor section differences and one second-factor difference. The **actual** translations \(T_\gamma\), \(\gamma\in2M\), fix all of \(\mathcal W\), since all split curves have two primes and doubled translations act trivially on their permutations over the base. The group law and the generic action \(m_f\mapsto m_f+h\gamma\) give, on the entire twenty-dimensional space,
\[
 T_\gamma y-y=h(l_M+\mathsf A)(\gamma)+
         \mathsf B(m_f(y),\gamma)+\tfrac h2\mathsf B(\gamma,\gamma).
 \tag{7}
\]
Here \(\mathsf A:M_{\mathbf R}\to\mathcal W\) is rational linear, and \(\mathsf B:M_{\mathbf R}^2\to\mathcal W\) is rational symmetric bilinear. For example \(\mathsf B(\gamma,u)=(T_\gamma-I)l_M(u)\). Commutation and the transformed origin determine the remaining linear term. The reviewed \(Q=a\mathsf B\) is positive definite, as seen from the four-root K3 frame and semipositivity of the other old axis degree on translated effective sections. [B15, §§5,7](round015.md) · [B16, §§8–9](round016-review-k3-and-elliptic-base-covers.md)

**Where the leading vectors lie.** Take any ample integral \(H_X\) with \(h(H_X)>0\). For lattice \(\gamma\), (7) gives
\[
 \mathsf B(\gamma,\gamma)=
  \lim_{n\to\infty}\frac{2}{n^2h(H_X)}\,T_{n\gamma}H_X .
\]
Each term is an actual small transform of a positive multiple of an ample class and is in \(\mathcal M\). Its generic degree tends to zero. Thus the limit is in \(\mathcal M\cap\ker h=\mathcal F\), by the whole-real-face theorem with the signed component tests recalled in §1. Homogeneity and closedness give this for rational and then all real \(\gamma\). It is nonzero when \(\gamma\ne0\), by positivity of \(Q\). Applying (6) to these vectors proves, as real quadratic forms,
\[
                      Q_g:=a_g\mathsf B\ \succeq\ \tfrac67 Q>0
                      \qquad(g\in\Psi).                                  \tag{8}
\]
The constant is uniform as a lower bound. Equality for (6) on the entire face does not assert sharpness of (8) on the smaller set of leading vectors.

Let \(A_g=a_g(l_M+\mathsf A)\). Original minimality implies \(a_g(T_\gamma y)\ge a_g(y)\) since the word being compared on the original input is \(g^{-1}T_\gamma g\). For a fixed lattice basis \(\gamma_1,\ldots,\gamma_5\) of \(2M\), both signs in (7) give the ten necessary inequalities
\[
 |Q_g(m_f(y),\gamma_i)+h(y) A_g(\gamma_i)|
       \le \tfrac12 h(y)Q_g(\gamma_i,\gamma_i).
 \tag{9}
\]
For \(h>0\), invertibility of these five independent linear forms gives \(\|m_f(y)\|\le C_g h(y)\). For \(h=0\), (9) itself forces \(m_f=0\). The constants on the right and the linear part \(A_g\) can depend on \(g\). These conclusions hold simultaneously for every qualifying original input with this fixed \(g\).

Now minimize the *marked* \(a\)-trace in the \(2M\)-orbit of \(y\) when \(h>0\). Equivalently choose a nearest lattice point to \(-m_f(y)/h-\xi\) in the fixed \(Q\)-metric, with the fixed \(\xi\) of B15 (11). By (9) the search centers belong to a bounded set depending only on \(g\). The fixed lattice covering radius therefore bounds every such \(\gamma\) by a constant depending only on \(g\). Only finitely many actual lattice translations are needed for this specified transport. In any fixed norm on the **absolute** space, (7) now yields
\[
                  \|T_\gamma y-y\|\le C'_g h(y).                        \tag{10}
\]
Indeed the lift and its linear vertical correction have size \(O_g(h)\), the mixed vertical vector has size \(O_g(\|m_f\|)=O_g(h)\), and the quadratic vertical vector has size \(O_g(h)\). All these estimates take norms of the complete vectors in \(\mathcal W\). In coordinates given by five base pullbacks and nine prime components, *each of the nine component corrections and each base correction* has this bound. Any pre-existing arbitrary coefficient in \(\mathcal W\) cancels from the difference because \(T_\gamma\) fixes \(\mathcal W\) pointwise. Thus (10) compares actual absolute classes even when a translated sequence approaches a face with nonzero kernel coordinates. No bound on the unscaled input component coefficients by \(O(h)\) is being used. In particular, if \(gx_n\to s_0\in\mathcal F\) for original full minima \(x_n\), their elliptically rounded images tend to **that same** \(s_0\), since \(h(gx_n)\to0\). The uniform assertion for (8) and the fixed-\(g\) assertion for (9)–(10) have different quantifiers.

**A fixed cone at each big base point, in the original coordinates.** Fix \(x_0\in\mathcal L=\overline{\mathcal T}\) with \(g x_0=f^*D\) up to positive scaling, where \(D\) on \(B\) is big and nef. There is a rational polyhedral cone \(K_{g,x_0}\subset E\) and an open neighbourhood of \(x_0\) all of whose original full-minimum interior inputs \(x\) belong directly to \(K_{g,x_0}\).

To see this, absorb the positive scaling into \(D\). In the quotient \((h,m_f)\), (9) cuts out a rational polyhedral cone with bounded slice at \(h=1\), with no nonzero ray at \(h=0\). Each nonzero rational generating ray has positive degree. Lift a divisible integral point on it to an absolute line on \(X'\). Its generic restriction has a section by Riemann–Roch on the elliptic curve. A sufficiently ample twist from \(B\) makes a section global, since the direct image has positive generic rank. This gives a finite list of actual effective absolute lifts \(Y_j\). For a nonnegative combination giving the quotient of \(y=gx\), the total lift \(Y\) has norm \(O_g(h(y))\), because the finitely many fixed positive degrees sum with those same coefficients to \(h(y)\).

For clarity about \(\mathcal W\), take a basis of vertical prime classes, including the nine split directions modulo the base. For any such prime \(P\), a sufficiently ample base divisor containing its image curve gives an effective \(f^*A_P-P\). For \(D\) big, a small rational simplex of big classes about it and small shifts of its vertices by \(-\varepsilon A_P\) have effective rational presentations. This produces both signs of sufficiently small shifts of their pullbacks in each basis direction by actual effective classes. The convex hull of these rational cross-polytopes contains a relative neighbourhood of \(f^*D\) in \(\mathcal W\). For example, the base pullbacks of the vertices have \(f^*D\) in their convex hull, and the convex hull of a common small signed basis body translated to these vertices contains that body translated to \(f^*D\). Their finite rational generators give \(K^0\subset E\cap\mathcal W\). Hence \(y-Y\in K^0\) for \(y\) sufficiently close to \(f^*D\), since its quotient vanishes and \(Y\to0\). The original cone is
\[
                     K_{g,x_0}=g^{-1}\operatorname{cone}(K^0,Y_j).
 \tag{11}
\]
It lies in actual \(E\), since the fixed actual map preserves effective divisors. No input-dependent group element is required in (11). If one instead wants a *common* finite cone family independent of \(g,x_0\), the reviewed B15 family still applies, with input-dependent words allowed. On a compact set of marked big base points the formulation with (10) also allows a common marked family using ordinary finite subcovers and a \(g\)-dependent finite menu of elliptic words. The distinct five isotropic base pencils retain their reviewed K3 charts. We do not infer an ambient fixed cone for arbitrary approaching classes without the original full-minimum assumption.

## 5. Geometric changes of plane marking

We next construct new representatives of the fixed-plane asymmetric problem. The surface lattice is written as \(dH+\sum_{j=1}^9 c_jE_j\) with positive signs for the exceptional basis. For a surface class \(D\) define
\[
 \mu(D)=D-(FD)O-(FD+DO)F,\qquad
 S_\eta=O+\eta+\tfrac12\|\eta\|^2F\quad(\eta\in\Lambda).
\]
Every such \(S_\eta\) is the actual unique old section in that class. One justification is the integral old elliptic-surface Mordell–Weil identification \(\Lambda=E(B_0)\) and its section formula. Alternatively, surface Riemann–Roch gives effectivity for an integral square-minus-one class of fibre degree one. Its horizontal part is a single degree-one curve, hence a section, the rest an effective sum of old fibres. Adjunction gives square minus one for the section, forcing the vertical coefficient to vanish. [B10, §§1,5](round010.md) · [B14, §§1,3](round014.md)

Let \(\mathscr W\) be the finite Weyl group of the \(E_8\) lattice generated by the permutations of \(E_1,\ldots,E_8\) and reflection in \(r=H-E_1-E_2-E_3\), \(s_r(D)=D+(D r)r\). These fix \(F,O\). Finiteness follows already from the integral action on the positive definite \(\Lambda\). For each \(\omega\in\mathscr W\), the classes \(\omega E_1,\ldots,\omega E_9\) are nine actual disjoint exceptional sections by the preceding paragraph and preservation of pairings. They contract to a smooth rational surface of Picard rank one, hence to the plane. The orthogonal primitive class \(\omega H\) descends to its line with positive sign since \(F\cdot\omega H=3\). This also constructs the new marking by successive quadratic transformations of plane coordinates and point permutations. At one quadratic step the three centers are noncollinear because a line through three centers would be a vertical \((-2)\)-curve in the original rational elliptic surface with integral fibres. The three new exceptional directions are the transforms of lines through pairs of centers. The new anticanonical pencil cuts nine distinct simple base points because the contracted curves are disjoint sections, and its members are the same old fibres. These marking changes are birational correspondences on the open parameter space of marked pencils, with inverses given by inverse words. Very-generality, including the K3 Picard calculation, therefore holds simultaneously in these finitely many markings after excluding the inverse images of the associated countable proper exceptional loci. This is a repetition of a geometric construction *on the given surface*. We have not put the surface Weyl group into \(\Psi\).

Here are the maps, fibres and numerical representation in a new marking. Replace each \(H,E_i,A,N,Q\) of §1 by its \(\omega\)-image, using the same \(F,O\). The line \(T_{\omega A}+z\) comes from the secant construction for the three actual disjoint sections. The first modification flops their six ordered pairs. The second pencil is the conic line \(\omega N\) on the second factor. At each of its three marked product points the two residual centres are
\[
       (\omega E_i,\omega(N-E_i)),\qquad(\omega Q,\omega(N-E_i)).
\]
The old third-root relation and the local transverse pair of section coordinates give the same residual ideals as §1. Thus the second six disjoint projective flops yield the smooth flat model \(X'_\omega\to B_\omega\) over the new three-point blowup. All point-exceptional pullbacks have coefficient one. There are the same three strict triple-pencil lines, five other conic-parameter lines and strict graph with two prime divisors over each. For example the components chosen off the base span are \(p_1^*(\omega E_i)\) for \(i=1,2,3\), \(p_1^*(\omega Q)\), and \(p_2^*(\omega E_j)\) for \(5\le j\le9\). Every one of these statements follows by applying the B14/B15 proof to the newly constructed honest cubic-plane presentation, whose hypotheses were just checked. They do not follow from a claimed threefold symmetry.

For an explicit coordinate rule set \(S_\omega(p_1^*D+p_2^*D'+c\delta)=p_1^*(\omega D)+p_2^*(\omega D')+c\delta\). It is an integral unimodular *change of data* on the full twenty-space, well-defined since \(\omega F=F\). It preserves old trace, but need not move effective points of an arbitrary class by a field automorphism. All \(80\) actual contracted curves are recovered by taking \(T=\omega E_j,\omega(N-E_j)\), \(5\le j\le9\), \(P_0\in\{\omega E_1,\omega E_2,\omega E_3,\omega Q\}\), and \(P=P_0\) or the section obtained from \(\omega A-P_0-T\) by the unique fibre correction to square \(-1\). Their rows are \(P D+T D'+c\,P T\). In the remarked basis these are exactly the original rows, including the determinant \(-2\) relative minor. Both sets of six flop rows transform by the same dual change. The degree-one origin is \(p_1^*\omega E_4\). Four basis elements of the actual elliptic Jacobian are \(p_1^*(\omega E_j-2\omega E_4)\) for \(5\le j\le8\), with fifth \(p_2^*\omega E_4-2p_1^*\omega E_4\). On the remarked generic \(V\)-K3 the surface intersections of the base-changed generators are \(2D D'\), \(FD\), and \((\omega N)D\) as in B15 (4)–(6). Its full integral rank is eleven with the same \(A_1^4\) roots and the same degree-one section. This identifies the actual field points. It gives generic numerical/Picard dimensions \(1,6\), absolute vertical rank \(14\) and full relative dimension \(15\).

For completeness the doubled actions in the original absolute coordinates are \(S_\omega T_{2b_j}S_\omega^{-1}\), where \(b_j\) are the five prototype elliptic generators, and the five prototype matrices can be read in B16's exact certificate. The following identifies the conjugation with the *geometric* actions, without regarding \(S_\omega\) itself as a pseudo-automorphism. For each base line \(D\) use \(I_D(x,y)=xy f^*D\) on the appropriate final smooth model. Over a very general ample base curve its inverse is a smooth surface with nef canonical bundle by adjunction. Every base-preserving small map induces a birational map between these minimal surfaces and hence an isomorphism, agreeing on divisors away from finitely many points. Avoid the point images of exceptional curves and their curve images as entire components. Taking differences of very ample lines gives invariance of all five base intersection forms for each specified actual map. The old cubic intersection tensor before the flops uses only pairings on the two factors with \(F\), their pairings against \(\delta\), \(\delta^2p_i^*D=-FD\) and \(\delta^3=-12\), so it is invariant under the simultaneous change of surface data. At each flop its change is minus the tensor cube of that actual section-pair row. All five final forms in the remarked basis agree with the prototype forms. The positive origin, raw Jacobian lifts, nine component vectors and five base vectors form a unimodular basis in either marking, as the checker verifies in the prototype.

These facts determine the doubled actions uniquely. As in B16 §8, subtract components from the raw Jacobian lifts to make them perpendicular to the component basis on an anticanonical base slice, then subtract base terms to pair trivially with the origin in all five forms. The slice component matrix is nonsingular, diagonal \((-2,-2,-2,-2,-4,-4,-4,-4,-4)\) in the indicated order. The adjusted lift matrix \(L_*\) is perpendicular to the components for every base form, by the same finite mixed intersection calculation in the remarked basis. Let \(D_B\) be the base surface matrix, \(P_B\) its five pullback columns, \(H_i=-L_*^t I_i L_*\) the five height matrices, and \(m_f\) the generic Jacobian coordinates. Isometry against the fixed components forces the residual vertical corrections to be base classes. Pairing the translated origin with itself and a translated degree-zero lift with the translated origin determines those base classes against all five base directions, since the origin has degree one. This yields the actual formula
\[
 T_\gamma x=x+hL_*\gamma+
 P_B D_B^{-1}\big(\gamma^tH_i m_f(x)+\tfrac h2\gamma^t H_i\gamma\big)_{i=1}^5.
\]
All operations commute with the change of data \(S_\omega\). This establishes the conjugation for the actual in-field translations on the remarked fibrations, including every special-fibre coordinate. The arithmetic checker verifies transformed rows and matrices on all eight generating changes of plane data. Equations (4)–(11) also repeat in these markings. Their proofs use the actual rigid primes, the old group, and the full group of the same \(X\). The lower bound comes from these geometric conditions in each marking. [B16, §§6,8](round016-review-k3-and-elliptic-base-covers.md) · [Full matrix evidence](round016_review_certificate.json)

There is consequently one finite actual effective cone family for the union of these finitely many marked real base faces and **all** their fixed actual transports, by taking the union of their reviewed-type finite families. Each uses the full minimum of the original input and can choose its word separately. At a big point of any one transported face (11) additionally gives a single fixed cone in the original coordinates, allowed to depend on the point and transport. These conclusions assert coverage at the specified faces without asserting pairwise inequivalence of the fibrations or membership of a point in an earlier residual complement.

## 6. A uniform fixed-plane threshold and its orbit

Fix the **original** plane \(H\), and for any \(\eta\in\Lambda\) put \(P_\eta=T_H+p_2^*S_\eta\), with \(T_H=p_1^*H+p_2^*H-\delta\). Its old matrix \(P=\left(\begin{smallmatrix}2&1\\1&3\end{smallmatrix}\right)\) has determinant five. Define the centered seed
\[
 \beta_0=\mu(N-E_1)-2\mu(A),\qquad
 \mathscr O=\mathscr W[\beta_0]\ \subset\ \Lambda/5\Lambda,\qquad
 \mathscr R=2[\mu(H)]+\mathscr O .
\]
Brackets here mean reduction modulo \(5\Lambda\). For every lattice lift \(\eta\) of every residue in \(\mathscr R\), the integer
\[
                         \sigma_\eta=\frac{H\cdot S_\eta}{5}              \tag{12}
\]
is the old-base section threshold. Precisely, for every \(n\ge1\) and integral \(k\),
\[
 \max\{k:H^0(X,nP_\eta-kz)\ne0\}=n\sigma_\eta,\qquad
 H^0(X,n(P_\eta-\sigma_\eta z))=H^0(\mathbf P^2,\mathcal O(n)).
 \tag{13}
\]
The identifications over all \(n\) preserve multiplication. Both the integrality in (12) and geometric attainment in (13) will follow from an actual integral boundary representative. Every positive integer degree occurs.

To prove this, start in a plane marking with \(L_1=U+p_2^*C_1,\ C_1=N-E_1\). In the same notation the fourth trace-five plane is \(L_4=U+p_2^*C_4,\ C_4=2N-A\). We use either \(C_j\) in the following arithmetic. Under a change \(\omega\), take the integral plane class \(x=T_{\omega A}+z+p_2^*\omega C_j\) defined by the remarked morphism (2). Its old data are
\[
 m_1=\omega\mu(A),\quad m_2=\omega(\mu(A)+\mu(C_j)),\quad
             k=2 A O+2+C_j O=2 .
\]
The formula for \(k\) uses \(\delta\cdot(O,O)=-1\) and \(z\cdot(O,O)=1\). Apply the actual translation \(w_1=0,\ w_2=m_1-\mu(H)\) in (1). The result is \(T_H+p_2^*D\) with \(FD=1\),
\[
 \eta=\mu(D)=m_2-3m_1+2\mu(H),\qquad D=O+\eta+k'F
\]
where \(k'\) is the transformed value in (1). Indeed \(k(T_H)=1\) and \(O^2=-1\). All residual translations \(w=(v,-2v)\) preserve the first coordinate of \(m\) and change \(\eta\) to \(\eta+5v\). Thus using \(j=1\) gives **every** lift of \(\mathscr R\) by explicit geometric marking followed by an actual old translation. The fourth plane gives the same centered orbit as verified below.

The scalar
\[
 I(x)=k-\tfrac12\langle m,P^{-1}m\rangle
   =k-\tfrac1{10}
       (3\|m_1\|^2-2\langle m_1,m_2\rangle+2\|m_2\|^2)
\]
is invariant under integral old translations, by (1). In either prototype \(I=-12/5\), by surface intersection with \(A,C_j,F,O\), and it is unchanged by simultaneous \(\omega\) because that preserves these pairings. On a normalized class let \(\mu_H=\mu(H)=H-3O-3F\), of squared norm eight. Substituting \(m_1=\mu_H,m_2=\mu_H+\eta\) gives
\[
 k'=I+\tfrac1{10}(3\|\mu_H\|^2+2\langle\mu_H,\eta\rangle+2\|\eta\|^2),
 \qquad
 \tfrac12\|\eta\|^2-k'=
       \tfrac{3\|\eta\|^2-2\langle\mu_H,\eta\rangle}{10}
       =\tfrac15 H S_\eta .
\]
The last equality uses \(HO=0,\ HF=3\) and \(H\eta=-\langle\mu_H,\eta\rangle\). Both \(k'\) and \(\|\eta\|^2/2\) are integers, so \(H S_\eta\) is divisible by five throughout this family. The normalized divisor is exactly \(T_H+p_2^*(S_\eta-\sigma_\eta F)\) in the absolute Picard group. This proves integrality and realizes the claimed boundary by a genuine plane contraction on a small model in every lift.

On the marked model the entire section ring of this line is the plane polynomial ring, by connected pushforward through (2) and the birational plane contraction of \(B_\omega\). Its generic elliptic fibre is an actual moving curve of degree zero on the line and degree four on \(z\). Indeed the old elliptic square gives \(U V z=4\) from the polar pairing \((p,b,q),(p',b',q')\mapsto p q'+q p'-2bb'\). Both stages of flops leave this mixed intersection unchanged, by the zero degree of \(V\) at the first centres and of both base lines at the second. All old normalizing words fix \(z\). Generic elliptic degree is nonnegative on the closed pseudoeffective cone of that marked model. Therefore subtraction of any positive real old fibre multiple from the boundary is outside that closed cone, even after any positive rescaling of the boundary. At every lower integral \(k\) nonzero sections are obtained by multiplication by effective old fibre sections. This proves (13) and the equality of (12) with the supremum over all orders in B14 §8.

There is a corresponding real statement on every displayed two-plane. For \(t>0\) real and \(k\) real, \(tP_\eta-kz\) is actually effective and closed movable exactly for \(k\le t\sigma_\eta\), is big exactly for \(k<t\sigma_\eta\), and is outside the closed pseudoeffective cone for \(k>t\sigma_\eta\). For the positive old-fibre shift, note that the boundary line is effective and restricts to an ample line on the old generic square (its polarization \(P\) is positive definite). Subtracting a fixed very ample total-space divisor from a high multiple still gives a section on that square. A sufficiently ample old base twist extends a section by coherence. Thus the boundary plus some large old fibre multiple is big. Convexity with the effective boundary gives bigness for every strict positive shift. The boundary itself defines a map to a surface. All sums on the allowed side have actual effective movable presentations by the boundary and \(z\).

**Cardinality and actual old group.** Use coordinates \((d,c_1,\ldots,c_8,0)\) for \(\Lambda\), with \(3d+\sum c_j=0\). The first eight coordinates \((d,c_1,\ldots,c_7)\) are free integral coordinates. The nine retained entries modulo five therefore model \(\Lambda/5\Lambda\) without a larger kernel. For the first and fourth planes the centered vectors before reduction are
\[
 \beta_1=(16,-8,-7,-7,-6,-5,-5,-5,-5,0),\quad
 \beta_4=(17,-8,-8,-8,-7,-5,-5,-5,-5,0).
\]
The original corresponding fixed-plane representatives have thresholds three and five. To compute the orbit, interchange each adjacent \(c_i,c_{i+1}\) for \(i=1,\ldots,7\), and apply the quadratic reflection. The latter adds \(t=d+c_1+c_2+c_3\) to \(d\), subtracts it from \(c_1,c_2,c_3\), and fixes all other entries. Starting at \(\beta_1\bmod5\) and closing under these eight involutions gives **60,480** distinct centered keys out of 390,625. The fourth seed lies in that same orbit. The finite breadth-first closure certifies this exact count because each admitted key has a word from the seed and no outgoing generating edge leaves the final set. The SHA-256 of the concatenated ordered nine-byte keys is e414d4b301d29eaef9e2b80d1c45f7ed3f31e97fe4dcac28a3312a1c7589d590. The checker also checks the degree divisibility on one representative of every key. The proof for *all* lifts and all powers is the geometric and lattice argument above.

For a \(J\)-equivalence between two displayed primitive lines, the integral basis change must stabilize their common matrix \(P\). A shortest first column is \(\pm(1,0)^t\), by \(P(x,y)=2(x+y/2)^2+5y^2/2\). Unimodularity and the required mutual product give four integral isometries, generated by \(-I\) and \(\left(\begin{smallmatrix}1&1\\0&-1\end{smallmatrix}\right)\). On \([m_2-3m_1]\) they act by signs. Old translations leave that centered residue unchanged. Conversely the sign can be realized by \(-I\), and after matching the first coordinate the residual translations realize any multiple of five on the second. At matched \(m\), equality of the scalar \(I=-12/5\) also fixes the vertical coordinate \(k\). The 60,480 keys are nonzero and closed under negation, so they give exactly **30,240 primitive old \(J\)-types within this family**. This is neither an exhaustive trace-five census nor a count for the full \(\Psi\).

## 7. The two pointed-line summands and a threshold-one net

For \(n\ge1\) and a surface line \(D=S_\eta-\sigma_\eta F\), B14 (11)–(12) describes \(H^0(X,n(T_H+p_2^*D)-kz)\) as the direct sum of the pointed-plane Euler/jet spaces at
\[
 (m,N_s)=(n,n(H+D)-kF),\qquad
 (m,N_s)=(n-2,(n-1)H+nD-(k+1)F).
\]
If \(N_s=dH-\sum a_j E_j\), each space has polynomials of bidegree \((d,m)\) in \(x,v\) satisfying \(\sum x_i\partial_{v_i}P=0\) with every \(v^\alpha\) coefficient vanishing at each old base point to order at least \(\max(a_j,0)\). Negative symmetric degrees supply zero. At \(k=0\) their *individual*, ordered dimensions are
\[
                        \big(\tbinom{n+2}{2},\,0\big)
                       \qquad\text{for every }n\ge1.                    \tag{14}
\]
At \(k>0\) both spaces vanish. The second space is the trace-free summand of the actual finite flat double cover, so the total Hilbert function alone would not imply (14). [B14, §§2,8](round014.md)

In fact the pointed-cover deck involution in the original plane is
\[
 d_H(s,t)=(\mu_H-s-t,t)
\]
on the old generic square. In the \(\omega A\)-secant model the analogous \(d_{\omega A}\) fixes the secant and the second root. It fixes the two rational parameters \(\lambda,v\), hence the *entire* connected Iitaka base field \(\mathbf C(\lambda,v)\). All actual old translations used in normalizing have \(2w_1+w_2=\mu(\omega A)-\mu_H\), including the residual translations. For the resulting old word \(t_w\) one has \(t_w d_H=d_{\omega A}t_w\) on the function field. Thus the ratios of any two nonzero sections in a given power of the normalized plane line are invariant under \(d_H\), as they are rational functions on that plane base.

The natural linearization here is the pullback from the pointed quotient because \(T_H+p_2^*D\) is the pullback of \(\xi+\rho^*(H+D)\). The two spaces in (14) are precisely the \(+1,-1\) eigenspaces for this linearization by the trace splitting of the finite double-cover algebra. The action is scalar on the *whole* space of each power, because its nonzero ratios are invariant. Equivalently choose a nonzero eigenvector, which exists in characteristic zero, and compare the ratio of any other section with it. The scalar cannot be \(-1\). Over a very general old elliptic fibre and second point the first-point involution has the four fixed points \(2s=\mu_H-t\). Their closure contains a horizontal ramification divisor of the pointed double cover on smooth \(X\), by dimension and separability in characteristic zero. The deck transformation fixes each geometric point on a dense open of such a divisor, and acts trivially on the line fibre there for the pullback linearization. Any anti-invariant section must vanish along that divisor. All powers of the normalized line have no fixed prime, since they come from a basepoint-free plane system under a small marking. Consequently they cannot consist entirely of anti-invariants. This proves (14) even for \(n\ge2\) when the second symmetric degree is nonnegative. The argument applies to arbitrary linear combinations in the complete spaces.

**An explicit new residue.** Let \(r=H-E_1-E_2-E_3\) and re-mark by the one reflection \(s_r\). Its actual triple has sum \(A'=3H-2(E_1+E_2+E_3)\), its conic is \(N'=2H-E_1-E_2-E_3-E_4\), and \(s_r(C_1)=H-E_1-E_4\). Follow that geometric construction by just the old translation \(w=(r,0)\), which has \(2w_1+w_2=\mu(A')-\mu_H\). Formula (1) gives
\[
 \eta_*=-H-E_1+E_5+E_6+E_7+E_8,\qquad k'=1,\qquad
 S_*=5H-3E_1-2(E_2+E_3+E_4)-E_5-\cdots-E_9 .
\]
Indeed \(S_*^2=-1,\ FS_*=1\), and \(\mu(S_*)=\eta_*\). Its threshold is **one**. The boundary line is
\[
        P_{\eta_*}-z=T_H+p_2^*(2H-2E_1-E_2-E_3-E_4).
\]
This new fixed-plane class has the full plane ring, (14) for every power and the local effective cone (11) at any of its fixed actual transports in \(\mathcal L\). Its centered residue \((0,3,4,4,4,0,0,0,0)\bmod5\) differs from both signs of the original threshold-three example. It thus gives a distinct old-group type even with basis changes. The two constructed classes might be related under a larger actual pseudo-automorphism group.

There is an explicit basis of the three threshold-one sections. Choose point coordinates \((X,Y,Z)\) in which \(b_1,b_2,b_3\) are the coordinate points and \(b_4=(1,1,1)\), and denote the formal vector by \((a,b,c)\). In the invariant Euler summand a basis is
\[
 Z(Y-Z)(Xb-Ya),\qquad Z(X-Y)(Yc-Zb),\qquad Y(X-Z)(Yc-Zb).
\]
The two displayed minors are annihilated by the Euler contraction. The coefficients of each polynomial vanish to order two at \(b_1\) and at least once at \(b_2,b_3,b_4\), as one sees from the factors. These are exactly the first-row jets for \(H+D=3H-2E_1-E_2-E_3-E_4\), with no conditions at the other five marks. Only the first polynomial has an \(a\)-coefficient. The other two are independent since their factors \(Z(X-Y)\) and \(Y(X-Z)\) are independent quadrics. This gives three independent sections, hence the full basis by (13)–(14). The plane polynomial-ring identification now proves that their degree-\(n\) monomials give the complete threshold space for every \(n\).

These are actual possible limits of original trace minima. More precisely each of the constructed integral boundary rays, and also the fifth plane in its attaining old Gauss marking, has an old-reduced representative in \(\mathcal L\). To check accumulation, let \(D_0\) be the boundary line in an attaining old marking, so \(D_0\in C\) and its restriction to the old generic square is ample. For a finite integral absolute basis \(b_i\), choose \(m\) so \(mD_0\pm b_i\) are generated on that generic square. For each bundle, twisting its direct image by a sufficiently ample line on \(B_0\) generates the direct image everywhere, so the resulting absolute system has no horizontal fixed prime. It has no old vertical fixed prime either. At the local DVR of any base point the direct image is a nonzero free module. Sections vanishing on the entire fibre form precisely its parameter multiple, by the Cartier fibre sequence. Since each old fibre is integral and reduced, vanishing at its generic point implies vanishing on the whole fibre. Some generated section therefore avoids that prime. With a common sufficiently large \(k>0\), all \(mD_0+kz\pm b_i\) move in codimension one. The surrounding cross-polytope makes \(D_0+(k/m)z\) a movable interior point. Convexity with \(D_0\) and then addition of \(z\) show that \(D_0+t z\) is movable interior for all real \(t>0\). Since \(D_0\) and \(z\) both attain their full minimum in this marking, their positive sums do as well. Their old \(P,m\) are constant in \(t\), so a single old Gauss choice and a \(k\)-reducing old translation work throughout, since adding \(tz\) is a constant addition to every old translate's \(k\). Normalizing to unit norm and taking \(t\downarrow0\) gives the assertion. This argument does not locate the limit relative to any earlier arbitrarily chosen paid neighbourhood.

## 8. Remaining implication and reproducibility

Enlarge the B15 paid open union in \(\mathcal L\) by the neighbourhoods of the new marked base faces and their fixed actual transports, using their one common finite family as in §5. The residual is the closed complement *inside* \(\mathcal L\), after the previously paid big, old-fibre, diagonal, secant and K3 neighbourhoods as well. It is compact. Its nonemptiness is undetermined. Each point there, if any, is a real nonbig closed-movable limit. No fixed actual mark sends it into one of these added faces. Thus every one of these elliptic generic degrees is strictly positive at each remaining point after any fixed actual transport, by the full-face equality. This is a pointwise assertion indexed by the fixed transports. It gives no uniform positive lower bound when the words vary. Similarly (9) gives a necessary height inequality for any fixed conjugate, not a simultaneous bounded menu for all conjugates. The 330,145 other centered/translated residue slots do not receive a formula from (12), and general real mixed limit data need not be integral trace five. There is no claim that any of those slots represents a new nonbig movable point.

The earliest unpaid implication on this threefold is that every such residual \(x_0\) has an ambient neighbourhood in which all approaching original full-minimum movable interiors can be moved into finitely many rational polyhedral cones in **actual** \(E\). A local cover at every residual point would yield a finite subcover by compactness and the effective interior-cone criterion of GLSW v2, Theorem 6.1(2′). Solving the marked five-dimensional face or its finite re-marking family does not supply that implication. The ordinary faithful absolute domains and the requested unmarked minimal models and contraction targets for the entire example remain open on this route. The original arbitrary-dimensional absolute and relative A+B+C mission retains all scope and formulation bridges, including Cartier actions on non-\(\mathbf Q\)-factorial sources. [B12, §8](round012.md) · [B15, §9](round015.md) · [B16, §10](round016-review-k3-and-elliptic-base-covers.md) · [Original definitions](../../../../archives/morrison-kawamata-cone/state/definitions.md)

The [checker](round017_verify.py) revalidates the exact 34-reference V2 freeze, all ten original/Gauss ray values, the split pairs in twenty coordinates, the full marked basis, the eighty relative curve rows in the simple re-markings, their marked minor, and conjugation data for all five doubled actions. It closes the residue orbit under the eight involutions, checks both prototype and quintic translations, the four binary isometries and every residue's integral degree on a canonical lift. Run the checker with Python 3 and compare standard output byte for byte with the [certificate](round017_certificate.json). The [manifest](round017_manifest.json) gives the original inputs, prefix and output receipts. Orbit enumeration proves the finite arithmetic count. Rigidity, the real minimum, the bounded full-vector motion and both all-power jet dimensions use the preceding geometric arguments. All results new to this round await an independent reviewer at these exact bytes.
