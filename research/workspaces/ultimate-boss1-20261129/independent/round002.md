# Independent round 002 — effective vertical directions and a realized shear

**Run.** Boss1, ultimate-boss1-20261129. One new research dispatch. Mathematical inputs from this project were the original obstacle packet, this line's round 001 and its journal. The fixed test is the strict-transform action on Cartier classes and the actual cone $C_B=\overline{\operatorname{Mov}}(X/S)\cap\operatorname{Eff}(X/S)$, with effective finite combinations. We use ordinary domains in the faithful numerical group. The base and source have separate factoriality conditions.

## 1. An all-dimensional exclusion over a Q-factorial base

**Proposition 2.1.** Let $f:X\to S$ be a projective contraction of normal complex quasi-projective varieties, and suppose $S$ is $\mathbb Q$-factorial. Put
$$
 W=\overline{\operatorname{Mov}}(X/S)\cap
       \bigl(-\overline{\operatorname{Mov}}(X/S)\bigr)
       \subset N^1(X/S)_{\mathbb R}.
$$
If $D$ is an arbitrary vertical real Cartier divisor with $[D]\in W$, then $D=f^*A$ as real Weil divisors for a real Cartier divisor $A$ on $S$. Consequently the space of classes of vertical real Cartier divisors has trivial intersection with $W$, and $W\cap\operatorname{Eff}(X/S)=\{0\}$. For $\mathbb Q$-factorial $X$ this space is precisely the real span of all vertical prime divisors. No assumption on $K_X$ or the dimensions is needed for this proposition.

*Proof.* For a prime divisor $B$ of $S$, let $P_i$ run through the prime divisors of $X$ dominating $B$; these are nonempty and finite. Indeed, near the generic point of $B$ its local equation is a uniformizer; the zero scheme of its pullback is a nonempty effective Cartier divisor over that point by proper surjectivity and the principal ideal theorem. Write $m_i>0$ for the order of the pulled-back uniformizer along $P_i$. Define
$$
 a_B=\min_{P_i\mapsto B} \frac{\operatorname{mult}_{P_i}D}{m_i},
 \qquad A=\sum_B a_B B.
$$
Here components absent from $D$ have coefficient zero. Only finitely many coefficients $a_B$ are nonzero, as follows from the finite support of $D$. Factoriality over $\mathbb Q$ makes $A$ real Cartier. In fact the proof for a specified $D$ only needs this one Weil combination $A$ to be real Cartier, even if $S$ is not globally $\mathbb Q$-factorial.

Let $D'=D-f^*A$. For every prime divisor on $S$, at least one component above it has coefficient zero in $D'$. All coefficients along divisors dominating that base prime are nonnegative, by the minimum definition. Coefficients of divisors over base subsets of codimension at least two may have either sign. Both the positive and negative parts of $D'$ are thus *very exceptional* over $S$: each is vertical, and for each base prime there is some dominating source prime missing from its support. This normalization is made on divisors themselves. It is not a quotient presentation for $N^1(X/S)$.

We need a sign test on curves. For any $[M]\in\overline{\operatorname{Mov}}(X/S)$ and any prime $P$ of $X$, the real Cartier class $M|_P$ is nonnegative on the very general curves of $P/S$ in the sense of Birkar's lemma. Choose a sequence of finite nonnegative real combinations of relatively movable Cartier classes tending to $[M]$. The union of the relative base loci of all the chosen terms intersects $P$ in a countable union of proper closed sets. For any complete integral curve $C\subset P$ contracted by $f$ and not contained in this union, each term has a section over a neighbourhood of $f(C)$ nonzero at some point of $C$ (apply the same argument to a moving multiple if the convention permits multiples). Restriction to $C$ gives nonnegative degree. Take finite combinations and limits. This verifies precisely the very-general-curves hypothesis, without asserting relative nefness.

The classes of both signs of $D'$ lie in the closed movable cone because $[D']=[D]$. Apply Birkar's generalized negativity lemma to $D'$: its negative part is very exceptional and $-D'$ is nef on the very general contracted curves of each component of that negative part. It follows that $D'\ge0$. Apply the same lemma to $-D'$ using the positive part of $D'$ and movability of $D'$ to get $D'\le0$. Hence $D'=0$ as a divisor and the asserted pullback formula follows.

Finally take an effective real Cartier representative $L$ of a class in $W$. When the generic fibre has positive dimension $r$, intersect its restriction to a general fibre with $r-1$ powers of a relatively ample divisor. This is a well-defined linear functional on the relative numerical space: one may use a general complete-intersection curve in a closed general fibre, or specialization of its degree from the generic fibre. It is nonnegative on the closed movable cone and strictly positive on every horizontal prime (equivalently on any effective divisor with a horizontal component). Both signs of $[L]$ are in that cone, so the degree is zero and all components of $L$ are vertical. In relative dimension zero every prime is already vertical. The pullback formula therefore gives $[L]=0$ in either case. This also treats finite real combinations of effective Cartier divisors. ∎

**Source.** C. Birkar, *Existence of log canonical flips and a special LMMP*, Publ. Math. IHÉS 115 (2012), 325–368, Definition 3.1, Lemma 3.3 and the check in the proof of Theorem 3.4, pp. 333–336. Lemma 3.3 is used twice with the stated sign conventions, not with a stronger relative nefness assumption. [Primary paper](https://www.numdam.org/article/PMIHES_2012__115__325_0.pdf).

**Use.** For this class of bases, a putative half-plane obstruction requiring a nonzero *actual effective* ray in the closed movable lineality cannot occur. The conclusion still allows the infinite shears and empty effective boundary of round 001. It does not produce ordinary chambers on arbitrary actual cones.

## 2. A projective klt fourfold with an actual effective vertical shear displacement

**Proposition 2.2.** There is a smooth projective fourfold $X$, a projective contraction $f:X\to Y$ onto a non-$\mathbb Q$-factorial threefold, an effective simple-normal-crossings boundary $\Delta$ of coefficients $1/2$, and a coefficient-preserving automorphism $g$ over $Y$ with the following properties.

1. $K_X+\Delta\sim_{\mathbb Q}f^*(-2H_Y)$. The pair is klt, the source is $\mathbb Q$-factorial, and every fibre is connected.
2. The relative Cartier space is $\operatorname{NS}(R)_{\mathbb R}$ for a rational elliptic surface $R$ with fibre class $F$. If $d(L)=L\cdot F$, then
$$
 \overline{\operatorname{Mov}}(X/Y)=\{d\ge0\},\quad
 W=F^\perp,\quad
 T_{\rm vert}=\mathbb RF,\quad
 C_B=\{d>0\}\cup\mathbb RF .
$$
In particular the nonzero boundary vectors $\pm F$ both have effective movable representatives.
3. There is $u\in W$ with $g(u)-u=2F$ and $g(F)=F$. This is an actual effective vertical displacement. On the positive degree slice, $g$ acts nontrivially modulo $\mathbb RF$. For *every* positive-degree $h$ its displacement has nonzero image in that quotient.
4. The full faithful pseudo-automorphism group of the pair over $Y$ has an ordinary rational polyhedral domain on $C_B$. The displacement in (3) does not contradict the actual effective conjecture.

### The two factors and the canonical class

Use the rank-four projective three-dimensional quadric cone $Y=\{xw-yz=0\}\subset\mathbb P^4$ and its projective small resolution $p:Z\to Y$ from round 001. Write $q:Z\to\mathbb P^1$ for its $\mathbb P^2$-bundle projection. Its exceptional section $E$ maps isomorphically to $\mathbb P^1$. The class $H=p^*H_Y$ restricts to the hyperplane class on every $q$-plane, and denote $q^*\mathcal O_{\mathbb P^1}(1)$ by $F_Z$. For reference, in coordinates the plane over $[u:v]$ maps as
$$
 [a:b:t]\longmapsto [au:av:bu:bv:t],\qquad E=\{a=b=0\}.
$$
Here $a,b$ are the two relative linear forms of class $H-F_Z$ (multiplying by $u$ or $v$ gives hyperplane forms). The divisors $D_a,D_b$ each contain $E$, and their normal equations $a,b$ are independent along $E$ in the chart $t\ne0$. Each is a smooth line subbundle of the $\mathbb P^2$-bundle. They intersect transversely in $E$. In particular $H-F_Z$ has base locus exactly $E$ for this pencil. We already checked $K_Z=-3H$ as a divisor class.

Let $r:R\to\mathbb P^1$ be the surface of a general pencil of plane cubics, obtained by blowing up its nine distinct transverse base points. It is a smooth rational elliptic surface with a section at each exceptional curve. All pencil members are integral: reducible cubics form a closed locus of dimension at most $2+5=7$ in $\mathbb P^9$ (line times conic, including further splitting), avoided by a general line. The nine transverse base points ensure the strict transforms have no exceptional-component multiplicities. General members are smooth, and one may take the pencil's generic $j$ unequal to $0,1728$, for example by choosing two smooth cubics with different $j$. One has $K_R=-F$ and $F=3L-\sum E_i$ by the blowup formula, where $L$ denotes a plane line and $E_i$ the exceptional curves. Here and below $[F]$ is the common linear class of the fibres. The Picard group is free of rank ten and equals the Néron–Severi lattice since $R$ is a blowup of the plane. Take distinct exceptional sections $O,P$; they are disjoint with self-intersections $-1$.

Set
$$
 X=Z\times_{\mathbb P^1}R,\qquad k:X\to Z,\qquad \pi:X\to R,\qquad f=p\circ k.
$$
It is a smooth projective $\mathbb P^2$-bundle over $R$. Over $Y\setminus\{o\}$ the map is the base change of the elliptic surface and all its fibres are integral. Over the vertex the fibre is $E\times_{\mathbb P^1}R\simeq R$, a section of $\pi$ of codimension two in $X$. Thus $f$ is a projective surjective contraction with connected fibres. Use $H$ also for $f^*H_Y$ and $F$ for $\pi^*F=k^*F_Z$ in formulas on $X$. Smooth base change for the relative cotangent bundle of $q$, or the projective bundle canonical formula, gives
$$
 K_X=k^*(K_Z-q^*K_{\mathbb P^1})+\pi^*K_R
     \sim -3H+2F-F=-3H+F.
$$
Put $\Delta=(k^*D_a+k^*D_b)/2$. The two pullbacks are smooth relative hyperplanes of the projective bundle $\pi$ with independent normal equations along the whole section $R$. The pair is therefore simple normal crossings and klt. We have $\Delta\sim_{\mathbb Q} H-F$ and $K_X+\Delta\sim_{\mathbb Q}-2H=f^*(-2H_Y)$. All fibrewise transformations of $R$ used below act identically on $Z$ and fix each boundary component.

### The actual relative numerical space and its cones

The projective bundle Picard formula gives $\operatorname{Pic}(X)=\pi^*\operatorname{Pic}(R)\oplus\mathbb ZH$ since $H$ has degree one on each projective-plane fibre. The relative class of $H$ is zero. Every curve in the section $R=f^{-1}(o)$ is contracted by $f$ and tests the class of $\pi^*L$ by its ordinary intersection with $L$ on $R$. Conversely a class numerically trivial on $R$ pulls back to degree zero on every curve, by the projection formula. Hence, using actual contracted curves, the relative lattice is exactly $\operatorname{NS}(R)=\operatorname{Pic}(R)$, without assuming a general quotient formula. The degree on the generic elliptic fibre is $d(L)=L\cdot F$.

Write $K_0=\mathbb C(\mathbb P^1)$ and $A_0=R_{K_0}$, with zero $O$. Restriction gives
$$
 \ker\bigl(\operatorname{Pic}(R)\to\operatorname{Pic}(A_0)\bigr)=\mathbb ZF .
$$
Indeed a divisor restricting to a principal divisor becomes vertical after subtracting the divisor of the same rational function in $\mathbb C(R)$. All fibres of $r$ are reduced and irreducible and all are linearly equivalent to $F$. Restriction is also onto: represent a line bundle of the smooth curve by a divisor and close its prime components in the smooth surface. This argument concerns actual line bundles. The field $K=\mathbb C(Y)=\mathbb C(Z)=K_0(t_1,t_2)$ is purely transcendental because $q$ is a projective bundle. The restriction of $\operatorname{Pic}(A_0)$ to $\operatorname{Pic}((A_0)_K)$ is injective: a line bundle trivial after extension has degree zero and a nonzero section by flat base change for coherent cohomology, hence was already trivial. Therefore every vertical Cartier divisor on $X$ has class in $\mathbb ZF$ in the above relative lattice. Its line bundle is trivial on the generic curve, as is the pullback of $H_Y$, so the kernel calculation applies to its $\pi^*\operatorname{Pic}(R)$ term. The same statement holds for their real span. Conversely $F$ itself is relatively vertical; for instance a general fibre of $r$ pulls back to a divisor on $X$ mapping onto one of the ruling planes of $Y$. Thus $T_{\rm vert}=\mathbb RF$.

For any integral $L$ with $d(L)>0$, the line bundle $\pi^*L$ is relatively ample on $f^{-1}(Y\setminus\{o\})$ by the fibrewise criterion for relative ampleness: on every one of its complete integral curve fibres it has the same positive degree. Some high multiple is relatively generated there (this open is quasi-compact). The only omitted locus upstairs is the section $R$, of codimension two, so a high multiple is relatively movable over all of $Y$. More explicitly the relative evaluation homomorphism restricts to the evaluation for the open family since direct image commutes with open restriction. To produce global effective Cartier representatives in the fixed convention, twist the high multiple by $f^*(nH_Y)$: its coherent direct image twisted by $nH_Y$ is globally generated for large $n$, and the resulting global system has no fixed prime divisor since it generates off $R$. This leaves the relative class unchanged. Rational points of the open rational half-space $d>0$ generate it as a real cone (each point is inside a small rational simplex in a normalized positive slice). Thus that whole half-space belongs to $C_B$. The class $F$ is effective and basepoint-free. The opposite $-F$ is represented relatively by the effective system spanned by $k^*D_a,k^*D_b$ of class $H-F$, whose base locus has codimension two. Both directions are therefore actually effective and movable.

Effective divisors have $d\ge0$, and any effective real divisor of degree zero is a sum of vertical primes, because every horizontal prime has strictly positive degree on the generic curve. The kernel computation confines these sums to $\mathbb RF$. This proves all four cone and subspace identities in the proposition, including the codimension-eight gap between the actual effective part of $W$ and $W$ itself.

### The complete group and the displacement

The birational group over $Y$ embeds in the group of automorphisms of its smooth projective generic elliptic curve $A=(A_0)_K$: a birational map of curves is an automorphism and the function field determines the total rational map. Because $j\ne0,1728$, this latter group is $A(K)\rtimes\{1,-1\}$. Moreover $A(K)=A_0(K_0)$. Over an arbitrary characteristic-zero field $k$, a $k(t)$-point of an abelian variety comes from a rational map $\mathbb P^1_k\dashrightarrow A$ which extends by properness and is constant geometrically (abelian varieties contain no rational curves); evaluation at a $k$-rational point gives a $k$-point. Apply this twice. Every translation by a point in $A_0(K_0)$ and inversion extends to an automorphism of $R$ over $\mathbb P^1$. For completeness, its induced birational self-map of $R/\mathbb P^1$ is an isomorphism in codimension one by the minimal-model argument (smooth terminal source and $K_R=-F$ nef over the base, as in Li 2023, Lemma 2.6). A pseudo-isomorphism between smooth proper surfaces is an isomorphism, for example by resolution of the graph and contraction of the common exceptional curves. Thus all the generic maps extend on $X$ by acting only on $R$, fixing $Z$, and fixing each boundary component. This proves equality for the full group, not only containment of a subgroup. The faithful numerical identification follows from the lattice action below.

A degree-zero line bundle on $A_0$ is a point of $A_0(K_0)$ using the chosen origin (equivalently a degree-one line bundle has a unique effective degree-one divisor). From restriction it follows that
$$
 \Lambda=(F^\perp\cap\operatorname{Pic}(R))/\mathbb ZF
     \ \cong\ A_0(K_0).
$$
This is a free lattice of rank eight: $F^\perp$ has rank nine, $F$ is primitive since $O\cdot F=1$, and the Picard group has rank ten. Put $u=[P]-[O]\in F^\perp$. If $g$ is translation by $P$, then $g[O]=[P]$. Its action on the degree-zero Picard group of the elliptic curve is the identity. Therefore $g u=u+cF$ for an integer $c$. Intersect on $R$ and use that the automorphism preserves the intersection form:
$$
 u\cdot O=(g u)\cdot(g O)=(u+cF)\cdot(O+u)=u\cdot O+u^2+c .
$$
Because $P,O$ are disjoint exceptional sections, $u^2=-2$, so $g u-u=2F$. Also $gF=F$. The image of $u$ in $\Lambda$ is nonzero, for instance $u^2=-2$ excludes its being a multiple of $F$. The resulting translation is infinite order. The class $u$ has $d=0$ and does not belong to $C_B$, while $2F$ does. This matters when testing ordinary domains.

More precisely a class $L$ of degree $d$ modulo $\mathbb RF$ is described by $d[O]$ plus a vector $v$ in $\Lambda_{\mathbb R}$. Pushing forward by translation by a section corresponding to $\lambda\in\Lambda$ sends $(d,v)$ to $(d,v+d\lambda)$; inversion sends it to $(d,-v)$. First check these identities on line bundles of the generic curve using the group law and then extend linearly to real classes. Thus no nonzero translation has displacement wholly in $\mathbb RF$ at positive degree. The action of the full group on the degree-one quotient slice is the faithful affine action $\Lambda\rtimes\{\pm1\}$ on $\Lambda_{\mathbb R}$. In particular there is no nonidentity numerical element acting trivially modulo $\mathbb RF$ on the entire space.

### Ordinary domain for the full group on the actual cone

Using any integral basis of $\Lambda$, choose on the $d=1$ quotient slice the closed rational box
$$
 B_0=[0,\tfrac12]\times[-\tfrac12,\tfrac12]^7.
$$
The translates of the full cube by $\mathbb Z^8$ tile the slice. Inversion $v\mapsto-v$ splits each cube centered at a lattice point into the two halves, so the translates of $B_0$ cover the slice. Distinct lattice-centered cubes have disjoint interior and their closures avoid the other's interior. For the same cube the two half-cubes have this separation also. No nonidentity map in $\Lambda\rtimes\{\pm1\}$ fixes $B_0$, since within a cube the nonidentity central inversion interchanges its halves. Take the closed cone over $B_0$ in $N^1(X/Y)/\mathbb RF$, including its origin, and take its full inverse image in $N^1(X/Y)$. This is a rational polyhedral cone $\Pi$ (choose rational lifts of all its generator rays and adjoin $\pm F$) contained in $C_B$. All positive degree points are covered by the slice argument, and the entire degree-zero part of $C_B$ is the common kernel $\mathbb RF$, which is contained in $\Pi$. Interiors of these lifted cones are preimages of the interiors downstairs. The full group acts faithfully on the slice, so $\Pi$ has trivial setwise numerical stabilizer and every nonidentity translate avoids its interior. This proves the ordinary-domain assertion.

**Relation to primary literature.** The threefold construction in Kawamata's Example 3.8(5) uses a rational elliptic surface over a blowup of the plane and detects relative divisors on its exceptional surface. Here the base is the non-$\mathbb Q$-factorial projective quadric cone, its selected resolution is small, the exceptional elliptic surface upstairs has codimension two, and the added boundary is calculated to recover relative $K$-triviality. The above comparison and derivation carry no priority claim. [Kawamata, Example 3.8(5), preprint pp. 15–16](https://arxiv.org/pdf/alg-geom/9701006). The explicit small resolution is also in [Faenzi–Stipins, §2, pp. 2–3](https://dfaenzi.perso.math.cnrs.fr/publis/FS.triple_covers.pdf). The minimal-model pseudo-isomorphism lemma is in [Li, arXiv:2309.04673v1, Lemma 2.6](https://arxiv.org/html/2309.04673v1).

## 3. Exact remaining test

Proposition 2.1 excludes an actual movable boundary in the closed lineality whenever the base is $\mathbb Q$-factorial. Proposition 2.2 realizes such a boundary and a nonzero shear displacement over a non-$\mathbb Q$-factorial base; its ordinary domain survives. It follows that the scalar criterion "$g u-u=w\ne0$ with $w$ effective vertical and $g w=w$" alone does not imply failure. To force a new obstruction, it would suffice in the following particular situation to exhibit a nonidentity element of the faithful numerical group acting trivially modulo a rational line $L$ of effective lineality, when $L$ is fixed pointwise by the whole group and $C\cap W=L$. For any covering cone $\Pi$ one must then cover both nonzero signs in $L$; since $W$ is invariant and $C\cap W=L$, this forces $L\subset\Pi$. Then $\Pi$ is saturated by $L$, so an element acting trivially modulo $L$ stabilizes $\Pi$ and excludes an ordinary domain. The smooth fourfold has the stipulated boundary line, but the complete numerical action modulo it is faithful. A real next test is a family with pseudo-automorphisms not regular on the contracted distinguishing surface, and a proof of nontrivial kernel on its effective-boundary quotient, or an applicable invariant pairing proving that kernel trivial. These results neither prove nor disprove the general ordinary conjecture on the actual effective movable cone of a $\mathbb Q$-factorial klt total space, and they do not settle A or C. No external review of these deductions is claimed.
