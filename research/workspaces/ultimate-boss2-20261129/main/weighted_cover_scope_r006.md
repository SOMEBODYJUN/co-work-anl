# Finite covers cannot simultaneously equalize a rigid divisor and its canonical weights

Main, during genuine round 006. This is a new elementary candidate and a limitation on one proposed route, not a counterexample to the original conjecture. It does not assert that a rigid nef divisor of the stipulated kind exists on a klt Calabi-Yau source. A different-author check is required before reuse as an established result.

## A finite-pullback lemma

Let X be a normal integral projective complex variety and D an effective nonzero rational Cartier divisor with kappa(D)=0. For every finite surjective morphism pi:Z -> X from a normal integral projective variety, kappa(pi*D)=0. In fact every positive divisible multiple of pi*D has exactly its canonical one-dimensional space of sections.

Here is a proof in terms of rational functions, which avoids assuming that a section on Z descends. Clear the index of D. Since kappa(D)=0 and D is effective, H^0(X,O_X(mD)) consists of the constants as a subspace of C(X), for every positive divisible m. Otherwise a nonconstant ratio of two sections would give Iitaka dimension at least one by its powers. Suppose f belongs to H^0(Z,O_Z(m pi*D)). The characteristic polynomial of multiplication by f on C(Z) over C(X) is monic. Its coefficient of degree N-i is a section of O_X(imD). To verify this at a prime of X, take its local Cartier equation h for D. The product h^m f is regular at every prime of the finite normalization above that discrete valuation ring. It is integral over the ring, so its elementary symmetric coefficients are regular there. Normality of X gives the asserted global pole bound on each coefficient. Every coefficient is therefore a complex constant. As C is algebraically closed, f is constant. This proves the statement.

It follows that if E and E' are effective rational divisors on Z, both rationally linearly equivalent to the same positive rational multiple of pi*D, then E=E'. After clearing denominators their defining sections lie in a one-dimensional vector space. The conclusion is equality of divisors, not only numerical equivalence.

## The coefficient obstruction

Assume additionally K_X is rational Cartier and K_X is rationally linearly trivial. Write D=sum a_i D_i with every a_i>0. Suppose a finite surjective normal cover pi:Z -> X has these two properties:

1. pi*D=c E for one positive rational c and a reduced divisor E with support pi^{-1}(Supp D).
2. K_Z is rationally linearly equivalent to lambda E for some rational lambda.

Then all a_i are equal. In particular, a divisor with at least two different coefficients cannot satisfy both conditions on any such cover. Ramification outside Supp D is not an escape from the conclusion.

Indeed, the characteristic-zero codimension-one ramification formula gives

    K_Z ~Q R_pi,

where R_pi is effective and its coefficient along a prime above D_i is e-1, with e its ramification index. This formula follows from the order of the pullback of a top differential at the corresponding discrete valuation rings; residue extensions are separable. The coefficient of pi*D at that prime is a_i e=c.

If lambda is negative, intersection with an ample divisor to the power dim Z-1 contradicts the effectivity of R_pi and the nonzero effectivity of E. If lambda is zero, the effective Q-linearly trivial divisor R_pi is zero, hence all e=1 and all a_i=c. If lambda is positive, both R_pi and lambda E are effective and Q-linearly equivalent to (lambda/c) pi*D. The finite-pullback lemma forces equality of divisors R_pi=lambda E. In particular there is no ramification outside E, and e-1=lambda at every prime over every D_i. Thus all e equal lambda+1 and every a_i equals c/(lambda+1).

This argument does not infer equality of coefficients merely from numerical or linear equivalence. The rigid section space after finite pullback is the essential extra step. Without it, different effective ramification divisors can lie in the same linear system, and that inference would be invalid.

## Relation to the proposed lifting route

The A005 whole-divisor lifting proof assumes an actual reduced Cartier divisor on a Gorenstein source with trivial canonical line, and then uses omega_(jD)=O_(jD)(jD). Its strongest stated application has reduced slc support. The candidate above rules out a simple way to apply that proof to unequal weights: a finite ramified cover cannot both turn the rigid divisor into a common multiple of its reduced support and make the new canonical divisor a rational multiple of that support. The latter requirement is already weaker than keeping the canonical line trivial. It does not rule out a different weighted duality argument, a log or stack construction with a different extension theorem, or a nonfinite birational reduction.

There is an additional existence issue before making a global cyclic cover: an effective Cartier divisor need not represent a divisible class in Pic(X). Multiplying its section and its multiplicities by the same integer does not by itself produce the required root of the original primitive line-bundle class. The coefficient obstruction above is stronger because it assumes that some finite cover has already been constructed.

For the nef numerical-dimension-one setting, the restriction to every normalized component of D is numerically trivial: the nonnegative degrees D.D_i.A^(n-2) have positive weighted sum D^2.A^(n-2)=0, and a nef class of zero ample degree is numerically trivial. This fact alone does not identify K_(D_red) or supply a cohomological lift for a nonreduced divisor. Gongyo's numerical-zero theorem requires an slc log adjoint; Liu-Xu's dimension-free special theorem requires its reduced boundary and isolated component. Their more general support reductions use a stated special-termination conjecture. These hypotheses remain separate from the elementary obstruction above.

References and exact comparison: informed-a/torsion_normal_extension_r005.md, SHA256 5fdc3df225f79b6957c5160ec78da9173e5a52e301fd9c34fac271178a5b4d67; [Gongyo, Theorems 1.2 and 1.5](https://arxiv.org/pdf/1005.2796); [Jihao Liu and Zheng Xu, Theorem 3.1 and Lemmas 4.3, 4.6, 4.7](https://arxiv.org/html/2505.05250v2).

Original A/B/C remain OPEN. This Main calculation adds no worker round.
