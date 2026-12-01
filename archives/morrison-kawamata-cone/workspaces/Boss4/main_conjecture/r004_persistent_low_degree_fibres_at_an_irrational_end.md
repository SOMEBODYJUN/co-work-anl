# A persistent family of low-degree fibres at an irrational movable end

Boss4 permanent main proof line, round 004, 2026-12-01. Run
**ultimate-boss4-20261201**. Author proof for independent review.

Let \(X\) be a smooth complex projective threefold, \(K_X\sim0\),
\(h^1(\mathcal O_X)=h^2(\mathcal O_X)=0\), and \(\rho(X)=2\). Write
\(M=\overline{\operatorname{Mov}}(X)\). We use the integral numerical
Cartier lattice modulo torsion. Choose a primitive ample integral \(H\)
and complete it to a lattice basis \(V,H\), with the sign of \(V\)
chosen so the putative irrational outer ray has generator
\(u=V+\alpha H\). Then \(u+tH\) is interior for all \(t>0\).
Write \(F(t)=\operatorname{vol}(u+tH)\).

Take the ordinary upper convergents \(p_i/q_i>\alpha\), omitting a
finite prefix. Put \(r_i=p_i-q_i\alpha\), \(t_i=r_i/q_i\), and
\(D_i=q_iV+p_iH=q_i u+r_iH\). These approximate from inside the
movable cone. Thus \(0<q_i r_i<1\); each \(r_i\) is a strict record
for positive integral linear errors of denominator at most \(q_i\).
Let \(Y_i\) be successive smooth marked models on which \(D_i\) is nef
and big, chosen in order toward this end. Set
\(v_i=D_{i,Y_i}^3\), \(a_i=c_2(Y_i)\cdot D_{i,Y_i}\).

**Endpoint obstruction.** At every irrational outer movable ray,
\[
                    \lim_{i\to\infty}a_i/q_i=0.                     \tag{1}
\]
In particular the marked Chern evaluations obey
\[
       c_2(Y_i)\cdot u_{Y_i}\ \longrightarrow\ 0,\qquad
       t_i\,c_2(Y_i)\cdot H_{Y_i}\ \longrightarrow\ 0.              \tag{2}
\]
No Diophantine type of the slope or actual nefness of \(u_{Y_i}\)
is assumed. In the root's integral cubic/Chern Pell sequence with
positive limiting Chern value the conclusion (2) fails. This excludes
that numerical sequence from realization with these hypotheses.
For the proof we use a forward-degree observation of Boss4 root, an
extension of Boss1's curve-thickening argument to coincident numerical
classes, and descent from a single rational map with curve fibres.

## 1. Movable markings and the support of the effective cone

The big part of the movable cone is locally rational polyhedral in
the sense of the chamber decomposition, including any big outer boundary
point. In rank two an irrational outer ray therefore cannot be big.
It is a boundary ray of the closed pseudoeffective cone as well, since
the interior of the latter is the big cone. An integral nonzero effective
prime class on any \(Y_i\), marked back to \(X\), has the form
\(S=j u+sH\) with \(j\in\mathbb Z\), \(j\alpha+s\in\mathbb Z\),
and \(s>0\). The effective cones agree under small modifications by
strict transform. There is no integral point on the nonzero ray of \(u\).
For \(j<0\), there is a constant \(C>0\), independent of the marked
model, with \(j\ge-C s\), by intersection on the original \(X\) with
\(H^2\). Here \(H^2u>0\): it is nonnegative by effectivity limits;
\(H u^2\ge0\) by taking general distinct divisors from movable systems,
bilinearity and limits on \(X\). The Hodge index theorem for the form
\((D,E)\mapsto HDE\) rules out \(H^2u=0\) for the nonzero class \(u\).
[Kawamata, Theorem 2.6 and Corollary 2.7](https://arxiv.org/pdf/alg-geom/9701006)

The big movable \(D_i\) have marked nef models by the directed big
MMP. One can choose their chambers in the linear order of the rays
between \(H\) and \(u\); when a \(D_i\) is common to two chambers take
the chamber on its \(u\)-side. Every compact subsegment within the big
interior meets finitely many walls; consecutive chosen chambers are
thus linked by a finite sequence of elementary small flops. Adjacent
models are smooth for flops of smooth Calabi–Yau threefolds. If several
points use the same chamber the interposed sequence is empty. All class
coordinates refer to the fixed marking, including for intersections
evaluated on different threefolds.
[Kawamata, §2](https://arxiv.org/pdf/alg-geom/9701006) ·
[Wilson, §1–2](https://arxiv.org/pdf/alg-geom/9707008)

## 2. Every surface has large degree, while every member is integral

By differentiability of the volume and the definition of the boundary
positive product,
\[
 F'(t)=3\langle (u+tH)^2\rangle\cdot H,\qquad
 \gamma=F'(0+)=3\langle u^2\rangle\cdot H.
\]
The positive products decrease to their boundary limit as \(t\downarrow0\).
Integrating from \(0\), where \(F(0)=0\), yields
\(F(t)=\gamma t+o(t)\). Suppose (1) fails. The Chern evaluations on
the nef classes \(D_{i,Y_i}\) are nonnegative. After restricting to an
infinite subsequence, there is a fixed \(c>0\) with \(a_i\ge c q_i\).
By Liu's basepoint freeness of \(4D_{i,Y_i}\), vanishing and
Riemann–Roch, \(a_i\le160v_i+9\). Indeed the complete \(|4D_{i,Y_i}|\)
maps to a nondegenerate three-dimensional image of degree at most
\(64v_i\), giving \(h^0(4D_{i,Y_i})\le64v_i+3\), whereas its
Riemann–Roch value is \(64v_i/6+a_i/3\). Thus \(v_i\gg q_i\).
If \(\gamma=0\), then \(v_i=q_i^3o(t_i)=o(q_i^2r_i)=o(q_i)\)
since \(q_i r_i<1\), a contradiction. Hence \(\gamma>0\) and along
the chosen subsequence \(v_i\asymp q_i\) since \(F(t)=O(t)\).
From now onward subscripts range in this infinite subsequence; points
skipped between two of them need not supply any chosen curve families.
[Liu, Theorem 1.2](https://arxiv.org/pdf/1809.00481)

The derivative in any direction of a big class nef on \(Y_i\) is
computed by its ordinary square on \(Y_i\), since the marked volumes
agree and the positive product agrees with the ordinary product on a
nef model. Define \(\beta_i(S)=D_{i,Y_i}^2 S_{Y_i}\). Homogeneity gives
\[
 \beta_i(H)=q_i^2 F'(t_i)/3,\qquad
 \beta_i(u)=q_i^2\big(F(t_i)-t_i F'(t_i)/3\big).
\]
Hence \(\beta_i(H)/q_i^2\to\gamma/3\),
\(\beta_i(u)/(q_i^2t_i)\to2\gamma/3\), and
\(v_i/ (q_i^2 r_i)\to\gamma\).
[Boucksom–Favre–Jonsson, Definition 2.10, Proposition 2.12 and Theorem A](https://arxiv.org/pdf/math/0608260)

Fix a small constant \(\eta>0\) with \(C\eta<1\) and \(\eta<1\).
For an integral surface \(S=j u+sH\), if \(j<0\) then \(s\ge\eta\)
and \(\beta_i(S)\ge s(\beta_i(H)-C\beta_i(u))\gg q_i^2\).
If \(j=0\), \(s\) is a positive integer. If \(j>0\) and \(j\le q_i\),
the strict record property says \(s\ge r_i\), while if \(j\ge q_i\),
then \(t_i j\ge r_i\). Therefore, for all sufficiently large \(i\),
\[
             \min_{S\ {\rm prime\ on}\ Y_i}D_{i,Y_i}^2 S
                       \ \gg\ q_i^2 r_i \ \asymp\ v_i.              \tag{3}
\]
The constants are uniform in the surface and the marked model.

Moreover every effective integral divisor of class \(D_i\) is one
reduced prime for \(i\) sufficiently large. In a decomposition into its
prime summands counted with multiplicities, their positive errors sum
to \(r_i<\eta\), so their integral coefficients \(j\) must all be
positive. They sum to \(q_i\). Two summands would therefore give a
positive error less than \(r_i\) at a denominator smaller than \(q_i\),
contradicting the record. This also proves that the same bound holds for
every divisor in the complete linear system on a nef model. These
surface and divisor estimates use only the one-sided record, with no
bad-approximation assumption.

## 3. A uniform family of actual curves on each model

Since \(a_i\ge c q_i\) and \(v_i\asymp q_i\), Riemann–Roch and
vanishing give fixed \(\delta,\epsilon>0\) such that for all large \(i\)
\[
    h^0(Y_i,D_{i,Y_i})=v_i/6+a_i/12
                           \ \ge (1+\delta)v_i/6\ \ge\epsilon q_i .
\]
Fix \(s\ge1\) with \((1+3/s)^3<1+\delta\). The leading-exponent
argument of Boss1 Lemma 11.4 shows that \(D_{i,Y_i}\) cannot generate
\(s\)-jets at any smooth point. Indeed jet generation includes the
integer simplex of intercept \(s\) in the convex hull of the leading
exponents of sections. The translated unit boxes based at the exponents
fit in \(1+3/s\) times that convex hull; products of sections bound its
volume by \(\operatorname{vol}(D_{i,Y_i})/6=v_i/6\). For the nef and
big case the semigroup proof is unchanged, using the asymptotic leading
term of \(h^0(kD_{i,Y_i})\) in place of the ample Hilbert polynomial.
[Boss1, Lemma 11.4 and its proof](../../../state/rank_two_klt_threefold_nef_rationality.md)

For all large \(i\) we have \(v_i\ge[3(3+s)]^3\), and (3) gives
\(D_{i,Y_i}^2S\ge[2(3+s)]^2\) simultaneously for all integral surfaces.
Ein–Küchle–Lazarsfeld's Corollary 2 for the nef bundle \(D_{i,Y_i}\)
with \(K_{Y_i}\sim0\) therefore forces an actual dominating family of
integral curves of degree at most \(b=s+2\). In detail, if every family
of integral curves of smaller degree than \(3+s\) had nondense
evaluation, the countably many integral Hilbert strata of those degrees
would have evaluations contained in a countable union of proper closed
subsets. The hypotheses of Corollary 2 would hold off this union in
all three dimensions, giving the prohibited jets. Shrink a dominating
Hilbert stratum to an irreducible base with geometrically integral flat
projective fibres. Both \(b\) and \(s\) are independent of \(i\).
[Ein–Küchle–Lazarsfeld, Corollary 2](https://www.math.stonybrook.edu/~roblaz/Reprints/Ein.Kuchle.Laz.LPALB.pdf)

## 4. Low-degree curve families must agree as families of leaves

We use a geometric strengthening of Boss1 Lemma 11.6. Let two covering
Hilbert families of integral curves on a smooth projective threefold
have degrees at most \(a,b\) with respect to a line bundle \(N\),
where both bounds are nonnegative integers. Suppose that for a general
point of a general curve of the first family there is a curve of the
second family through this point different from the first curve as a
subvariety. For every \(\ell>0\) with
\[
          h^0(N)>\ell(a+1)\binom{b+2}{2},                            \tag{4}
\]
some member of \(|N|\) contains \(\ell\) distinct prime surfaces.
Equal numerical classes of the two families are allowed.

To see this, take a general smooth two-dimensional slice of the first
parameter space with dominant generically étale universal evaluation.
Such a slice is obtained at a good point by selecting two parameter
directions complementing the vertical tangent line in the image of the
evaluation differential. Local algebraic parameters realize the
transverse slice. On the base thicken a general point to order \(b\).
Flatness gives \(j+1\) copies of \(N|_{C}\) in layer \(j\), \(0\le j\le b\),
of the induced thickened fibre. Each copy has at most \(a+1\) sections,
by normalization and the degree bound. The kernel of restrictions of
global sections has codimension at most \((a+1)\binom{b+2}{2}\). At
general points \(x\) of this first curve \(C\) the sections in this
kernel vanish to order \(b+1\) by étaleness. On any second curve through
such \(x\) they vanish identically, by normalization and its degree bound.
The closure of the union of the different second curves through these
points lies in the zero set of every section in this kernel. Its
dimension is at most two by (4), and one of its surface components must
contain \(C\). Indeed if no surface component contained \(C\), all
surface components would meet \(C\) in finitely many points, as would
all one-dimensional components other than \(C\); a second curve in the
component \(C\) would be \(C\) itself. This would leave a general point
of \(C\) uncovered. Choose \(\ell\) successive general first-family
members not contained in the surfaces previously found, using dominance.
The combined kernels still contain a nonzero section by (4). Its
divisor contains the \(\ell\) surfaces as required.
[Boss1, proof of Lemma 11.6](../../../state/rank_two_klt_threefold_nef_rationality.md)

First take the same family twice with \(N=D_{i,Y_i}\), \(a=b\),
\(\ell=2\). If its members were not unique through a general point of
\(Y_i\), the hypothesis would apply to a general member and its general
point. This follows by removing the diagonal from the fibre product of
the universal family with itself over the ambient variety; a positive
dimensional general evaluation fibre or a finite general fibre of
cardinality at least two has a distinct second member. Different
Hilbert points of the integral locus give distinct curves. Since
\(h^0(N)\to\infty\), (4) contradicts the single-prime property.
Consequently the universal evaluation is generically one-to-one, thus
birational in characteristic zero. The inverse and the map to the
parameter surface define a dominant rational map with geometrically
integral general curve fibres. No genus assertion is used.

Fix a sufficiently large index \(i\) in the subsequence and transport
its family **forward** to any \(Y_j\), \(j>i\). On each flop crossed
from \(Y_i\) toward \(Y_j\), the class \(D_j\) has nonpositive degree
on the old contracted ray since its direction is at or beyond that wall.
On the normalized graph \(p:G\to Y_{\rm old},q:G\to Y_{\rm new}\),
the exceptional divisor
\[
       p^*D_j^{\rm old}-q^*D_j^{\rm new}
\]
is \(q\)-antinef, hence **effective** by negativity. The general strict
transform of a covering curve is not contained in its support, so its
degree with \(D_j\) on the **new** model is at most its degree on the
old model, including if it meets the flopping locus. Iterate along
the finite segment of flops. The strict transforms of general earlier
curves give a covering family on the later model by taking the
closure of the generic curve and shrinking the parameter space for
flatness. As \(r_j<r_i\) and \(q_j>q_i\), on \(Y_i\) we have
\[
        D_j=(q_j/q_i)D_i+
                   \big(r_j-(q_j/q_i)r_i\big)H .
\]
The marked \(H\) is movable and thus has nonnegative degree on the
covering curve class. Therefore on \(Y_j\) the transported general
curve satisfies
\[
         0\le D_{j,Y_j}\cdot C_i^{\rm new}\le b q_j/q_i.            \tag{5}
\]
If the rational maps defined by the transported family and local family
give different leaf relations, their integral leaves through a general
point are different curves. Apply (4) with the transported family first,
of degree at most \(\lceil bq_j/q_i\rceil\), the local family second,
of degree at most \(b\), and \(\ell=2\). The quantity on the right of
(4) is at most
\(2(b+2)\binom{b+2}{2}q_j/q_i\). Choose the fixed \(i\) initially
so large that \(2(b+2)\binom{b+2}{2}/q_i<\epsilon\).
By \(h^0(D_{j,Y_j})\ge\epsilon q_j\), inequality (4) holds for
**every** subsequent \(j\) in the chosen subsequence, irrespective of
the gap ratios. Its conclusion contradicts the prime-divisor bound.
Thus every one of these maps has the same general leaves as the map
from the single fixed \(Y_i\). Maps with these
same general connected fibres determine the same subfield of the
common function field, by the generic fibre criterion for a rational
function to factor over a base with geometrically integral generic
fibre. Equivalently the image in the product of the two bases projects
birationally to each. We obtain a single rational map to a surface
up to birational equivalence throughout this infinite subsequence.

## 5. Passing to a fixed smooth resolution

Fix a resolution \(\pi:U\to X\) of this common rational map and write
\(h:U\to S\) for its projective morphism with connected fibres, taking
the Stein factorization and a projective resolution if necessary. Its
general fibre \(F_h\) is a smooth integral curve. Put \(L=\pi^*u\).
The estimate needed on this fixed space is
\[
     0\ \le\ P_\sigma(\pi^*(D_i/q_i))\cdot F_h
                    \ \le\ b/q_i .                                 \tag{6}
\]
The use of the positive part accounts for base centres.

For each \(i\) take a common smooth resolution
\(a:W_i\to U,\ d:W_i\to Y_i\) and write \(c=\pi a\). The exceptional
primes of \(c\) and \(d\) are the same since the downstairs marking is
small. The class difference \(E=c^*D_i-d^*D_{i,Y_i}\), using strict
transform representatives, is exceptional and \(c\)-antinef. Thus
\(E\ge0\). A multiple of the nef and big \(D_{i,Y_i}\) is basepoint
free. For sufficiently divisible \(k\), the sections on the marked
models are exactly the same rational functions, and the whole fixed
divisor of \(|k c^*D_i|\) is \(kE\). It follows that
\(P_\sigma(\pi^*D_i)\equiv a_*d^*D_{i,Y_i}\) and
\(N_\sigma(\pi^*D_i)=a_*E\). The latter is supported on the finitely
many prime divisors exceptional for the single fixed \(\pi\).
The locus on \(U\) over which \(a\) fails to be an isomorphism has
codimension at least two and its image in the surface \(S\) has
dimension at most one. A general \(h\)-fibre consequently lifts
isomorphically to \(W_i\). Under \(d\) its generic point maps into
the leaf with the same function-field generic point on \(Y_i\);
the restriction onto the closure of this leaf is birational since
the total markings are isomorphisms on dense opens meeting the
general fibres densely. Projection gives its \(d^*D_{i,Y_i}\)-degree
equal to the \(D_{i,Y_i}\)-degree of this leaf. This proves (6).
The fibre degree is constant on a common numerical class of general
fibres. One may choose a very general fibre valid for all \(i\).

For each prime \(T\) on \(U\), choose an ample class \(A\) with
\(A-\pi^*H\) ample. The boundary definition of \(\sigma_T\), its
subadditivity on pseudoeffective classes and its vanishing on nef
classes give
\[
  \sigma_T(L+tA)\le\sigma_T(L+t\pi^*H)\le\sigma_T(L),\qquad
  \lim_{t\downarrow0}\sigma_T(L+tA)=\sigma_T(L).
\]
The inequalities follow by adding \(t(A-\pi^*H)\) and \(t\pi^*H\),
respectively. In particular there is no new nonexceptional support at
the limit, and coefficientwise convergence on the fixed finite
exceptional support yields numerical convergence of the positive parts.
Taking the limit in (6) gives \(P_\sigma(L)|_{F_h}\equiv0\).
[Lehmann, §2.3, especially Definition 2.6](https://sites.bc.edu/lehmann/wp-content/uploads/sites/36/2019/12/trivmorph.pdf)

## 6. The descended class on a surface is big and gives actual effectivity

The published Theorem 5.3 of Lehmann supplies a smooth birational
model \(\phi:\widetilde U\to U\), a morphism \(g:\widetilde U\to S'\)
to a smooth birational model of the base, and a real divisor \(D\) on
\(S'\) with
\[
                P_\sigma(\phi^*L)\equiv P_\sigma(g^*D).
\]
The published hypothesis uses the restriction of \(P_\sigma(L)\)
itself, precisely the preceding conclusion.
[Lehmann, *Numerical triviality and pullbacks*, Theorem 5.3](https://sites.bc.edu/lehmann/wp-content/uploads/sites/36/2019/12/trivmorph.pdf)

We give a direct bigness argument. The nonzero product
\(\langle u^2\rangle\cdot H=\gamma/3\) implies
\(\langle(\phi^*L)^2\rangle\ne0\) by birational pushforward
compatibility. Positive products are unchanged by passing to
\(P_\sigma\) in each argument. Thus \(\langle(g^*D)^2\rangle\ne0\).
This uses Proposition 4.13 of *Comparing numerical dimensions* and
the birational compatibility in its §4A, away from volume-growth
identifications of numerical dimensions. Choose a smooth general very
ample surface \(T\) in \(\widetilde U\) and an ample integral \(A'\)
there. Then \(g|_T\) is generically finite onto \(S'\), and
\(\langle(g^*D)^2\rangle\cdot T>0\), since a nonzero pseudoeffective
curve class has positive degree with a very ample divisor. For \(t>0\)
the BFJ restricted-volume identity and the injection of the restricted
series into the complete series on \(T\) give
\[
 \langle (g^*D+tA')^2\rangle\cdot T
                  \le \operatorname{vol}_T((g|_T)^*D+t A'|_T).
\]
The inequality for big real classes follows from rational approximation
and continuity on the big cone of the positive product and continuity
of the full surface volume. Passing to the limit gives a positive left
side. Hence \((g|_T)^*D\) is big and \(D\) is big by the degree formula
for volume under generically finite surjective maps. Equivalently,
on smooth surfaces bigness of a pullback descends by pushing forward
an ample-plus-effective decomposition under the generically finite map:
the pushforward of a general very ample divisor is big, since it is
nef with positive square by the projection formula and Hodge index.
[Boucksom–Favre–Jonsson, Theorem B and Definition 2.10](https://arxiv.org/pdf/math/0608260) ·
[Lehmann, §4A and Proposition 4.13](https://msp.org/ant/2013/7-5/ant-v7-n5-p02-s.pdf)

Write \(D=P+N\) for the surface Zariski decomposition. The nef and big
\(P\) has an effective numerical representative by Kodaira's lemma, and
\(N\ge0\). As \(g^*P\) is nef, subadditivity gives
\(N_\sigma(g^*D)\le g^*N\) coefficientwise. Therefore
\[
       P_\sigma(g^*D)\equiv g^*P+(g^*N-N_\sigma(g^*D))
\]
has an effective real representative up to numerical equivalence.
Adding the effective \(N_\sigma(\phi^*L)\) and pushing forward under
\(\pi\phi\) makes \(u\) the numerical class of an effective real divisor
on \(X\). Birational divisor pushforward descends to numerical classes
for smooth projective varieties, as seen by intersecting with pullbacks
of complementary curve classes or by the exceptional-divisor
decomposition of the relative Néron–Severi space. This contradicts
extremality of the irrational pseudoeffective ray: every nonzero prime
summand would itself span that ray, whereas its class is integral.
This proves (1).

## 7. The limiting Chern obstruction and surviving case

For each smooth flop model \(c_2(Y_i)\) is nonnegative on its entire
closed movable cone. Wilson states this in Remark 1.2. The argument
uses his local smooth flop formula and Miyaoka's nef inequality: move
a big movable rational test divisor by directed flops to its nef model.
The evaluated Chern number decreases at each negative flop and is
nonnegative at the nef model. Take limits in the marked numerical
space, first on rational big classes and then on the closure. This
argument requires no simple-connectivity assumption. Hence
\[
    a_i/q_i=c_2(Y_i)\cdot u_{Y_i}+t_i c_2(Y_i)\cdot H_{Y_i}
\]
is a sum of nonnegative terms, giving (2) directly from (1).
Wilson's flop formula further makes the Chern
value on \(u\) nonincreasing along the ordered chambers, so for this
choice of models its infimum over the whole wall tail is also zero.
[Wilson, Remark 1.2](https://arxiv.org/pdf/1706.01268) ·
[Wilson, §2](https://arxiv.org/pdf/alg-geom/9707008) ·
[Miyaoka, Theorem 1.1](https://doi.org/10.2969/aspm/01010449) ·
[Liu, Theorem 1.2](https://arxiv.org/pdf/1809.00481)

There is also a version of the obstruction with smaller absolute
quadratic errors. If \(F'(0+)>0,\ v_i\to\infty\), and
\(\sup_i r_i/r_{i+1}<\infty\) on the full inward sequence, then
\(\liminf_i a_i/v_i=0\). Otherwise a fixed Riemann–Roch excess gives
the same \(b\) and the same unique families using (3). Transfer the
later family backward testing by \(D_i\). On the old side of every
crossed wall \(D_i\) is nonnegative. Negativity now gives
\(p^*D_i^{\rm old}-q^*D_i^{\rm new}\le0\), so downstairs its old
degree is at most its new degree. Since \(u,H\) are pseudoeffective
they are nonnegative against the covering class on \(Y_{i+1}\).
There \(D_i\)-degree is at most \(b\max(1,r_i/r_{i+1})\). This is
uniform, so (4) with \(h^0(D_i)\to\infty\) identifies consecutive
leaf relations. The fixed resolution and surface descent apply.

The conclusions leave open linear-volume irrational ends satisfying
the vanishing Chern estimates above, as well as ends with
\(F(t)=o(t)\). They do not alone
give rationality of the global ray, a fundamental domain, or A13 for
nonbig rational classes. The period boundedness in round 003 is not
needed here, and its simply connected hypothesis is not enlarged.
