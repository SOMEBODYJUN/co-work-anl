# Round 001 · Cartier descent and a projective Calabi–Yau example

## Status and inputs

This is the first actual dispatched round of the independent Boss3 line. The only repository mathematics used is the obstacle packet `research/runs/ultimate-boss3-20261129-independent/packet-obstacle.json`, at baseline `0336d7271112e1aceb9b9f4f917f60813a3be047`. The root `AGENTS.md`, role prompt and this line's empty journal supplied the procedure. Public historical sources are identified below. Other research lines were not used. Parent status is **OPEN**. This is an explicit obstruction to the non-ℚ-factorial strict-transform representation, not a counterexample to Li's ℚ-factorial conjecture.

## Proposition 1. An ample Cartier class can leave the Cartier space

There exists a connected normal projective Gorenstein terminal sixfold $X$ over $\mathbb C$ with $K_X\sim 0$, an involution $g\in\operatorname{PsAut}(X)$ and an effective ample Cartier divisor $D$ such that $g_*D$ is not $\mathbb R$-Cartier. On a smooth projective small modification of $X$, the induced strict transform of the numerical class of $D$ is not numerically equivalent to the pullback of **any** real Cartier divisor on $X$.

### The projective building block

Write $Q=\{x_0x_3-x_1x_2=0\}\subset\mathbb P^4_{[x_0:x_1:x_2:x_3:z]}$, let $v=[0:0:0:0:1]$, and set $H=\mathcal O_Q(1)$. Let $T\subset Q\times\mathbb P^1_{[s:t]}$ be defined by $t x_0=s x_2$ and $t x_1=s x_3$. At a point of $Q-\{v\}$ the nonzero columns of the matrix with rows $(x_0,x_1)$ and $(x_2,x_3)$ span a unique line $[s:t]$. Thus the projection $T\to Q$ is an isomorphism off $v$ with exceptional curve $E=\{v\}\times\mathbb P^1$. Over $s\ne0$ the second row is $(t/s)$ times the first and $[x_0:x_1:z]$ are unrestricted projective coordinates. The chart $t\ne0$ has the analogous description. Hence $T$ is a smooth $\mathbb P^2$-bundle over $\mathbb P^1$. In particular the resolution is small and projective. The Cartier divisor of a fiber of the bundle has degree one on $E$.

Take a general section $b\in H^0(Q,6H)$ whose value at $v$ is nonzero. The system is basepoint free and very ample. Bertini on the smooth locus shows that its zero divisor $B$ is smooth, and the value condition ensures that it misses $v$. The divisor is nonempty and reduced. Construct the finite flat double cover

$$h:Y=\operatorname{Spec}_Q\big(\mathcal O_Q\oplus\mathcal O_Q(-3H)\big)\longrightarrow Q,$$

with multiplication determined by $b$. The reduced branch divisor shows the quadratic extension is a field at the generic point, so $Y$ is integral. It is smooth over the smooth locus away from the branch, also smooth along the smooth branch by its local equation $u^2=b$, and étale above $v$. Thus there are precisely two ordinary double points there (analytically each is the quadric cone node) and $Y$ is normal. It is projective as a finite cover of a projective variety. Adjunction on $Q$ gives $K_Q=-3H$. Off these two nodes the ramification divisor has line bundle $h^*\mathcal O_Q(3H)$, from the tautological section $u$, and the canonical bundle formula gives $K_Y\sim h^*(K_Q+3H)\sim0$. The cover is locally a complete intersection over the hypersurface $Q$, hence Gorenstein. Equivalently the canonical formula extends across the nodes by reflexivity.

Set $Z=T\times_Q Y$ and denote the projection by $\pi:Z\to Y$. Over the branch locus the map $T\to Q$ is an isomorphism. Near $E$ the base change is étale over the smooth threefold $T$. These two observations show $Z$ is smooth. It is integral because the open inverse image of $Y-\{v_+,v_-\}$ is dense and integral and the complement has dimension one. The morphism $\pi$ is projective, birational and small, with two exceptional curves $E_+,E_-\simeq\mathbb P^1$. Each projects isomorphically to $E$. Since there are no exceptional divisors, $K_Z=\pi^* K_Y$ for compatible canonical divisors, so $K_Z\sim0$. The map $q:Z\to\mathbb P^1$ induced by the second projection of $T$ maps each $E_\pm$ isomorphically onto $\mathbb P^1$.

For $a\in\mathbb P^1$ put $F=q^*(a)$ as an effective Cartier divisor on $Z$, and put $W=\pi_*F$ as a Weil divisor on $Y$. Then $F\cdot E_\pm=1$. If $W$ were real Cartier, $\pi^*W=F$ as real Weil divisors, because they agree off a codimension-two subset and $\pi$ has no exceptional divisors. Pullbacks of real Cartier divisors have degree zero on contracted proper curves, contrary to $F\cdot E_+=1$. This also proves that $Y$ is not ℚ-factorial.

### A genuine pseudo-automorphism and the numerical test

Let $X=Z\times Y$, take $S=\operatorname{Spec}\mathbb C$ and $\Delta=0$, and write $\nu=\operatorname{id}_Z\times\pi:Z\times Z\to X$. The product is normal projective Gorenstein and its canonical class is trivial. The smooth small projective resolution $\nu$ is crepant. Every divisorial valuation exceptional over $X$ has center of codimension at least two on $Z\times Z$, since $\nu$ contracts no divisor. Its discrepancy equals its discrepancy over the smooth source, which is positive. In particular $X$ is terminal and klt. The point morphism is projective, surjective, with connected fiber.

Write $U=Y-\{v_+,v_-\}$ and use the isomorphism $\pi^{-1}(U)\simeq U$. Interchanging the two factors of $U\times U\subset X$ defines a birational involution $g$ of $X$ whose domain and inverse domain both contain this open set. The complement has codimension at least two. Thus $g$ is an actual pseudo-automorphism. On $Z\times Z$ it lifts to the everywhere regular factor swap $\sigma$, in the sense $g\nu=\nu\sigma$ as rational maps. In particular $g_*(p_1^*F)=p_2^*W$ as Weil divisors, where the product with $Z$ gives the latter Weil pullback. Its strict transform on $Z\times Z$ is the pullback of $F$ from the second factor. On $C=\{z_0\}\times E_+$ for any fixed $z_0\in Z$ this transform has degree one, whereas $\nu$ contracts $C$. Every class in $\nu^*N^1(X)_\mathbb R$ has degree zero on $C$.

For the ample version take an effective very ample divisor $A$ on $Y$. The map $(\pi,q):Z\hookrightarrow Y\times\mathbb P^1$ is a closed immersion by base change of the defining incidence description. Consequently $\pi^*A+F$ is very ample, being the restriction of the exterior tensor product of two very ample bundles. With projections $p_i$ of $X$ set

$$D=p_1^*(\pi^*A+F)+p_2^*A.$$

This is effective and very ample on $X$. The summand $p_1^*\pi^*A+p_2^*A$ is invariant as a strict-transform divisor and Cartier. Hence $g_*D$ is not real Cartier. On the common smooth model the contradiction to numerical descent is

$$\big(\sigma^*\nu^*D\big)\cdot C=1,\qquad (\nu^*L)\cdot C=0\quad\text{for every }L\in N^1(X)_\mathbb R.$$

The first number is the degree of $\pi^*A+F$ on $E_+$, and the second is the projection formula. Since strict transform through a small map is determined in codimension one, numerical replacement of $D$ cannot alter the first number. An operator that agrees with strict transforms on the common small resolution therefore cannot send this class to any Cartier numerical class of $X$. In particular the failure already occurs at an interior ample class of the effective movable cone. The proposition makes no assertion about an abstract action on a *different* numerical space.

### Exact failed inference and corrected scope

An isomorphism in codimension one identifies Weil divisors by strict transform. The inference that this restricts to real Cartier classes fails for the pair just constructed. Passing through a small ℚ-factorialization does not fix it, as $\nu^*N^1(X)_\mathbb R$ is visibly not swap-invariant. Requiring ℚ-factoriality reinstates the standard Cartier strict-transform setting. A different extension can use the subgroup preserving the Cartier space on a designated small model, or a suitable space of Weil classes, but cone domains for those choices are separate statements. The regular automorphism group in Conjecture A has pullback on Cartier classes on any normal $X$. Nothing in Proposition 1 supplies a general affirmative or negative conclusion for A, for B with ℚ-factorial source, or for either finiteness question.

### Primary sources

* Zhan Li, *On the relative Morrison–Kawamata cone conjecture (II)*, arXiv:2309.04673v1, Conjecture 1.1 and §2. The pushforward operator on numerical classes is defined there for ℚ-factorial varieties, and Definition 3.3 distinguishes ordinary and weak domains. https://arxiv.org/html/2309.04673v1
* Daniele Faenzi and Janis Stipins, *A small resolution for triple covers in algebraic geometry*, §2, pp. 2–3. Their projective quadric and incidence resolution are the elementary input above, with the matrix transposed if necessary. The double-cover product and the sixfold Cartier obstruction here are separate deductions. https://dfaenzi.perso.math.cnrs.fr/publis/FS.triple_covers.pdf

## Separate ℚ-factorial construction in this round

`round001-universal-biquadrics.md` computes the actual full faithful group and all relevant cones of the smooth universal $(2,2)$ curve over $\mathbb P^8$. Its rationally enlarged movable cone admits only a weak domain, while its effective movable cone admits the ordinary nef-quadrant domain. The file ends with the next effective-boundary test and relative crepancy checks still owed.
