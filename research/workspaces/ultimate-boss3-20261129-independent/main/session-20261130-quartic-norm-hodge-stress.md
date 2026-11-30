# A rational quartic-field stress test for the cubic prime argument

**Root algebraic candidate, 2026-11-30. No geometric realization is claimed.** This calculation explains why the prime-sign proof in A25 cannot simply be repeated in dimension four from its Hodge-index and pair-intersection inputs. It does not contradict any cone conjecture. The prospective geometric source is still the original projective complex Q-factorial klt numerical log Calabi–Yau setup, and none is constructed here.

Let \(K=\mathbb Q(\sqrt2,\sqrt3)\), a genuine totally real field of degree four, and use its rational basis \((1,\sqrt2,\sqrt3,\sqrt6)\). Set \(h=1\) and let the formal top intersection be the field norm
\[
 P(a,b,c,d)=(a^2+2b^2-3c^2-6d^2)^2-8(ab-3cd)^2.
\]
Thus \(P(h)=1\). Denote its symmetric four-linear polarization by \(T\), with \(T(v,v,v,v)=P(v)\). Take the **rational field element**
\[
 e=\frac14+\frac1{10}\sqrt2+\frac1{12}\sqrt3-\frac1{16}\sqrt6.
\]
It is not merely an arbitrary real embedding vector. A positive multiple belongs to any full Cartier lattice in this rational field space; this asserts only a numerical vector, not its effectivity on a variety.

## 1. Mixed signs and positive low intersection degrees

Label embeddings by the independent signs of \(\sqrt2,\sqrt3\). Three embeddings of \(e\) are positive and the fourth, with both signs negative, is negative. This follows already from the rational intervals
\[
7/5<\sqrt2<3/2,\quad17/10<\sqrt3<9/5,\quad12/5<\sqrt6<5/2.
\]
For instance the three positive lower bounds are obtained by using the lower endpoints on positive terms and upper endpoints on negative terms; each exceeds \(3/8\). The fourth embedding is less than \(1/4-7/50-17/120-3/20<0\).

The exact polarizations give
\[
 T(e,h,h,h)=\frac14>0,\qquad
 T(e,e,h,h)=\frac{1183}{28800}>0,\qquad
 P(e)=-\frac{1082111}{92160000}<0.                         \tag{1}
\]
In particular the positive ample degree and positive self-intersection against \(h^2\) coexist with a negative norm and a one-negative/three-positive embedding pattern.

## 2. The necessary prime Hodge form is Lorentzian

If a hypothetical effective prime divisor on a fourfold had numerical class \(e\), restricting divisors to a resolution of that prime and then to a general ample surface section gives the necessary Hodge-index condition: the form \(T(e,h,u,v)\) has at most one positive eigenvalue. Its value at \((h,h)\) is positive. A nondegenerate such form must therefore have signature \((1,3)\).

For this exact rational element the matrix of \(T(e,h,-,-)\) in the rational basis above is
\[
G=\begin{pmatrix}
1/4&-1/15&-1/12&1/8\\
-1/15&-1/6&-1/8&1/6\\
-1/12&-1/8&-1/4&1/5\\
1/8&1/6&1/5&-1/2
\end{pmatrix}.
\]
One can derive it by taking the Hessian of \(d_eP\) at \(h\) and dividing by \(24\). Its successive leading minors are
\[
\frac14,\quad-\frac{83}{1800},\quad\frac{1277}{172800},
\quad-\frac{465311}{207360000}.
\]
The resulting exact LDL pivots are
\[
\frac14,\quad-\frac{83}{450},\quad-\frac{1277}{7968},
\quad-\frac{465311}{1532400}.
\]
All are nonzero, with one positive and three negative. Thus this necessary Hodge-index test passes, with strict margins, despite the mixed signs in (1). It does not force the cubic alternatives “all positive” or “one large positive and two negative,” nor force a positive norm in the quartic case.

## 3. Pairwise intersection positivity cannot supply finiteness here

For two distinct hypothetical effective primes on a fourfold, proper intersection with \(h^2\) gives another necessary inequality \(T(e,f,h,h)\ge0\). Equation (1) is strictly positive at \(f=e\). By continuity there is a small open neighborhood \(U\) of \(e\) in the rational affine slice \(T(v,h,h,h)=1/4\) such that:

- Every \(v\in U\) has the same three-positive/one-negative embedding pattern and \(P(v)<0\).
- Every form \(T(v,h,-,-)\) is nondegenerate of signature \((1,3)\).
- \(T(v,w,h,h)>0\) for every \(v,w\in U\).

These properties are strict and therefore persist for ample markers in a sufficiently small neighborhood of \(h\) as well. The rational points of this affine slice are dense and infinite, so one obtains infinitely many distinct rational rays satisfying all these numerical necessary conditions simultaneously. Multiplying individually to lie in a chosen full lattice changes none of the signs. No such vector has been shown to be the class of an effective prime, and the chosen small cone of possible ample markers has not been realized as an ample cone.

Consequently neither a prime-sign dichotomy nor a bound on the number of mixed primes in degree four can follow **from these two necessary numerical tests alone**. A generalization needs additional geometry: actual effectivity, adjunction, higher cohomology or a further intersection/cycle constraint. The all-dimensional compact-big criterion is a different sufficient route, whose strong premise is not supplied by this calculation. The actual-unit recognition branch in A25 already gives an abelian quotient when the regular numerical group is infinite; this stress test is relevant to what remains without that group hypothesis.

## 4. Reproduction and next question

The [exact bounded symbolic program](session-20261130-quartic-norm-hodge-check.py) derives the norm polynomial and matrix from the field formula and computes all minors and degrees over the rationals. Its [deterministic certificate](session-20261130-quartic-norm-hodge-certificate.json) is 1015 bytes, SHA256 `cf8213e2d6ba6e83b1749c3c600437664c745c867eb33e3e477ed3cc784db5ed`. The checker is 1162 bytes, SHA256 `e5c83f2e049191e179cc015d82e076bcf34a583be0b655315714dbee1e1c257a`. These exact calculations establish the algebraic example only.

The useful next task is to decide what actual geometry does to this open numerical sector in the degree-four norm class. Either prove an additional geometric restriction that rules it out or controls its effective/movable contribution, or construct a genuine projective example retaining the exact rational field-norm intersection and klt log Calabi–Yau hypotheses. An abstract cone, formal intersection table, local germ, or unsuccessful proof method does not realize the missing geometry and does not refute Morrison–Kawamata.
