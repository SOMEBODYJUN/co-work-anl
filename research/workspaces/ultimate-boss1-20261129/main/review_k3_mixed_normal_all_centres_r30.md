# Full nonauthor review of the mixed-normal original K3 presentation

**Verdict: approve the exact scoped candidate.** Reviewer: `/root`, Boss1, RUN `ultimate-boss1-20261129`. The sole mathematical author of the frozen source is `/root/mkc_independent_mixed_normal_r30`. I did not supply this round's proof or calculations. I read the complete 38,811-byte source and its complete 10,484-byte checking program, reconstructed the argument below, and wrote a separate checker from my earlier independently constructed hull basis and formal equation division. The later independent round031 result is not a premise of this review. Its conclusion is not imported into the present source's deliberately limited nonlinear diagnostic.

The exact object is `MKC-K3-MIXED-NORMAL-ALL-CENTRES-EXCLUSION-V1`, freeze `MKC-K3-MIXED-NORMAL-ALL-CENTRES-EXCLUSION-V1-REV1`, revision pin `cd0a12af99e6e9fb81d8d67fcb110b112361a0bcea3333468f0bb2cbffa817d3`. The source [round030.md](../independent/round030.md) has SHA256 `25184a00e83c44e07df528f97ac70f6d972e5621894f31c61c93e171e8ccee3f`. Its [author checker](../independent/round030_mixed.py) has SHA256 `cfc630891c6462e8999e3298313a75074968206206d6479d40377c798be86afe`. All 32 ordered frozen content references, totalling 610,768 bytes with repeated occurrences, match their exact recorded bytes. The [replay record](../records/k3_mixed_normal_r30_root_replay.json) separates this integrity check from the mathematical assessment.

## 1. What this approval proves

The original variety is a smooth simply connected complex projective threefold with numerically trivial canonical class, Cartier Picard number two and the actual nef Cartier class $L$ satisfying $L^3=c_2(X)L=0$, $L^2\ne0$. The source retains the actual connected K3 pencil, primitive square-ten polarization, chosen split smooth quintic del Pezzo hull, primitive base cubic and smooth geometric generic K3. Its unique original volume-zero fibre prime is reduced. Every different original-field vertical divisor above the trace zero must have strictly positive order of the original volume. Both complete extension indices must come from the same integral lift:

\[
\ell_1=7(n-1),\qquad \ell_2=44n-25,\qquad n\in\mathbb Z.
\]

These are the original-model interfaces, with their earlier proofs retained in the frozen independent history. I checked their use against the earlier bearing reviews of the original degree and lattice calculation, the singular-hyperplane calculation and the swapped-normal calculation. They are hypotheses supplied by that precise original branch. They are not properties inferred for arbitrary equations with the same tangent cone.

On $X_0=1$, set $a=X_1,x=X_2,y=X_3$, $f=4ay-3x^2$, $h=3af-2xy$, $s=9xf-8y^2$. The new assertion excludes, for every pair of complex constants $\lambda,\eta$, all 38 permitted coefficients in

\[
Q=s^2+t\ell^2+\sum_{j=1}^3t^jG_j,\qquad
\ell=X_1+\lambda X_2+\eta X_3+tX_0,\qquad
G_j\in H^0(V,2H\otimes\mathfrak m_p^{5-j}).
\]

The complete dimensions are $6,13,19$. The proof covers every possible centre of the required original reduced prime on this equation model. It does not assume that the prime lies at the selected affine point. The separate next normal $X_1+X_2+X_4$ is covered at the exterior centres, but at the exceptional point this frozen source computes only one failed actual equation. Neither the later full nonlinear theorem nor any unrestricted cone conjecture is included in this approval.

## 2. Independent calculation and its limits

The [new Root checker](k3_mixed_normal_root_checks_r30.py), SHA256 `870230a2c8b0d07121ce42b8872140703e2fa85ed27739229d6f1739a9a0139b`, imports only my own previously written `k3_singular_hyperplane_root_checks_r28.py` and `k3_swapped_normal_root_checks_r29.py`. It does not import the author's current or earlier checking code. My quadratic basis differs from the author's displayed kernel basis. This gives a useful independent check on the source's ranks and not merely a replay of its chosen matrices.

The new calculation checks the whole translation functional over $\mathbb Q[\lambda,\eta,\beta,d]$, all 38 columns, membership and constant independence of all 21 proposed global generators, the complete rank-17 cut, the seven-dimensional leading image, all five equations of the global central-plane chart, the residual square-locus identities, and both infinite integer cones in the long-flag comparison. It also evaluates the equation and its three fibre derivatives at the moving point on the entire kernel. In my basis the constant rank-17 minor is $-15479341056$, whereas the author's different basis and rows give $-8707129344$. Both are nonzero constants for every $\lambda,\eta$. The constant 21-generator minor in my calculation is $72699448745670639353856$. The source's equality of the kernel follows without a generic-parameter exception.

I independently reduced the original seven and twenty-two sections for the actual examples with $(\lambda,\eta)=(1,0)$ and ((-2,3)), and for the source's one nonlinear rational-inverse example. All six complete matrices give the stated elementary orders and sums $25,159$. The reduction uses the same full scaled equation for both section systems and all positive $t$-shifts of the columns. It is not a pair of independent estimates from separate jet kernels. The finite cut is sufficient because the displayed full residue basis accounts for every elementary divisor, with maximum order eleven.

The author program was also rerun successfully. Its full output, my independent JSON output and the sizes and hashes of the checking evidence are preserved in the replay record. The independent run completed with exit code zero and no stderr. These exact calculations verify algebraic identities and specific actual equations. The universal geometric and valuation implications are justified in the following sections; no program flag is presented as a substitute for that proof.

## 3. Global central surface and the original differential

The five homogeneous hull equations imply that $s=h=0$ forces $f=y=x=0$. Consequently $h\ne0$ covers all of the central surface $s=0$ outside its singular line $L_s=[X_0:X_1]$, including the part at $X_0=0$. In the frame $h=1$, put $u=f,v=X_1,z=s$. The formulas

\[
x=\frac{2vz+3u^3}{6-uz},\qquad
y=\frac{xz+3u^2}{4},\qquad X_0=3vu-2xy
\]

satisfy all five homogeneous equations. The denominator is the constant six along $z=0$, so this is an actual smooth chart along the whole exterior central plane. It is not a chart excluding some unexamined points at infinity. On that plane the first coefficient is

\[
q_1=(v+\lambda u^3/2+3\eta u^2/4)^2+c_{1,44}u^2+c_{1,45}u+c_{1,55}.
\]

Its second $v$ derivative is two, for all coefficients. Complete the actual normal square, using its unit quadratic coefficient, to write the finite local equation as $n^2=t b(t,v,u)$. The original volume has the form of a unit times $t,dt\wedge dv\wedge du/n$. For a vertical divisorial valuation $\tau$ of the smooth three-dimensional base, let $A_\tau$ be its log discrepancy, $m=\tau(t)>0$, $r=\tau(b)$. At a lift of ramification index $e$, its order is

\[
e\left(A_\tau+\frac{m-r}{2}\right)-1.\tag{R1}
\]

The subtraction of one, and the factor $e$, are necessary here. Pullback of the base top form has order $eA_\tau-1$, and the two additional factors contribute (em-e(m+r)/2). The source uses the original volume, not the canonical generator of a modified equation alone.

For completeness the derivative bound follows from two differential wedges. The unit Jacobian of $(t,u,b_v)$ gives $A_\tau\ge m+\tau(u)+\tau(b_v)$. The Jacobian of ((t,u,b)) is $b_v$, so $A_\tau+\tau(b_v)\ge m+\tau(u)+r$. Combining gives $r\le2(A_\tau-m-\tau(u))$. In (R1) the resulting lower bound is at least $3em/2-1>0$; its actual order is integral. The argument handles arbitrary base multiplicity and ramification on that whole exterior chart.

On $L_s\setminus\{p\}$, the first coefficient is $X_1^2$, a unit in a suitable frame, also at the point $X_0=0$. Solving for $t$ makes the total local model smooth, and the original form is $t$ times its regular generator. Every vertical order is therefore positive. No possible original zero prime was silently discarded at infinity. A putative original prime must now lie above $p$.

## 4. The actual normal at $p$ and both finite offsets

Because the original prime is reduced, $a/t,x/t,y/t$ are finite at its centre. In the $t$-chart take $Z=x/t,Y=y/t,N=\ell/t$. The actual strict equation starts $N^2+64tY^4+O(t^2)$. Its critical graph $N=\phi(t,Z,Y)$ is the unique formal solution of the derivative equation; the derivative of that equation in $N$ is a unit. Completing the square yields $n^2=tb$, with $b_0=-64Y^4$. The coordinate Jacobian and the equation factor have the same $t^3$, so the original residue again has the form used in (R1). All further normal corrections are units or actual terms of this same stationary equation.

Write $P(Z)=b_1(Z,0)$, $C(Z)=[Y]b_1$, $B(Z)=b_2(Z,0)$. The relevant restrictions of the original global columns give $deg P\le4$, $deg C\le3$, and

\[
B(Z)=-729Z^6+Z^2\cdot(\text{polynomial of degree at most three}).
\]

In the initial requested tangential projection $a/t=A$, the same statement has the factor $(1+A)^2$ and fixed sextic $-729(1+A)^6$. Thus the position in one projection is $-1$ and in the other is zero. They describe the same point, not two choices of a presumed origin.

A finite short flag $Z=\zeta+tT, Y=\beta t+t^2W$ has $A_\tau=4$ and can have nonpositive order only when $\tau(b)\ge7$. The coefficients on its translated axes require orders at least six, four and five for $P,C,B+\beta C$, respectively. Degree forces $P=C=0$. The nonzero sextic already has a double root at zero, so a different root cannot have order five. Hence $\zeta=0$. These are complete-polynomial statements, not a finite list of tested positions.

The first restrictions imply $c_{3,11}=c_{3,12}=0$, and all restrictions of the surviving perturbations to $y=0$ contain $x^2$. The exact normal derivative then gives $\phi\in t^2(Y,Z^2)$. On the translated short flag its first possible value is $d t^3$, where $d=2\beta c_{3,04}$. In the original affine coordinates one must therefore evaluate

\[
x=t^2T,quad y=\beta t^2+t^3W,quad
a=-t-\lambda x-\eta y+d t^4+t^5U.\tag{R2}
\]

The critical-order condition requires every coefficient below $t^{11}$ of the original $Q$ to vanish in (R2). The difference from the critical graph has sufficiently high order because the first normal derivative vanishes there; this explains why the trial coordinate really tests the stationary value.

I rebuilt the ten-row functional given in source §3, allowing $d$ to remain an independent indeterminate. It annihilates every one of the 38 perturbation columns over the full polynomial ring, and its value on $s^2+t\ell^2$ is $64\beta^4$. Thus $\beta=0$, and then $d=0$. The two rows depending on $\lambda\beta$ are essential. A certificate copied from the old normal without them would not prove the changed family. Terminal shifts of $T,W$ change their independent residues; they cannot change the vanishing of this functional or create an additional position.

## 5. Exact kernel and the common stationary inverse

At the unique short chart, $x=t^2T,y=t^3W,a=-t-\lambda t^2T-\eta t^3W+t^5U$. Define

\[
F=-4W-3T^2,quad H=-3F-2TW,quad S=9TF-8W^2.
\]

The exact scaled $f,h,s$ in the source keep their $\lambda,\eta,U$ corrections. Direct substitution shows that the following 21 independent global terms have no layer below eleven:

\[
\begin{array}{c|l}
t&fs,h^2,hs,s^2\\
t^2&fh,fs,h^2,hs,s^2,ys\\
t^2\ell&f,h,s\\
t^3&yh,ys,f^2,fh,fs,h^2,hs,s^2.
\end{array}
\]

They lie in the actual three global kernels: in the third row the base-degree-two part is $Mf,Mh,Ms$, of ordinary order at least three, and its degree-three part is $X_0f,X_0h,X_0s$, of order at least two. Independence is visible first in degree three and then in degrees one and two; my constant minor confirms it for all parameters. Conversely the full below-eleven matrix has the constant nonzero 17-minor recorded above. The complete ambient dimension is 38, so these 21 terms are the entire kernel. This also verifies the seventeen displayed equations in the requested ((1,0)) basis when compared with the author's exact row reduction.

Writing the seven surviving leading coefficients as $\alpha,p,q,r,g,j,k$, the initial equation is

\[
U^2+\alpha FU+pFS+qH^2+rFH+gWS+jWH+kF^2.
\]

All seven coefficients vary independently. The leading stationary displacement is $-\alpha F/2$, and the residual is

\[
\Psi=(\alpha^2/4-k)F^2-pFS-qH^2-rFH-gWS-jWH.\tag{R3}
\]

The all-orders graph follows by solving the derivative of the full $t^{-11}Q$, whose linear coefficient in $U$ is two. Its first correction is $(4\lambda\alpha TW-\delta H)/2$, where $\delta$ is the coefficient of $t^2\ell h$. The quotient of the difference by $(U-\nu)^2$ has a unit square root. This is a single stationary inverse for the actual equation and both section systems. The argument does not use an arbitrarily chosen critical normal to improve either length.

## 6. All residual strata, including their original-field meaning

A rational square which is a polynomial over $\mathbb C[T,W]$ is a polynomial square up to a constant, by unique factorization. If $p\ne0$, the restriction of (R3) to $W=0$ has degree five in $T$, with coefficient $-81p$, and cannot be a square. If $p=0,g\ne0$, the degree in $W$ is three, with coefficient $8g$. With both zero, the discriminant in $W$ has a $T^4$ factor and constant coefficient $81j^2$; after $j=0$, its remaining coefficient is $36(r^2+q\alpha^2-4qk)$. Thus the full square-or-zero locus is

\[
p=g=j=0,\qquad r^2=4(k-\alpha^2/4)q.
\]

The converse follows because this is a rank-one binary quadratic form in the independent polynomials $F,H$. The zero locus additionally requires $q=r=0,k=\alpha^2/4$. The necessity still holds if the degree in $W$ drops; the same coefficient identities apply. My checker independently verifies these polynomial identities.

Outside this locus, $r_{\tau}=7,m=1,A_\tau=4$ and the irreducible quadratic residue gives one unramified prime of original volume order zero. A nonzero square gives two such primes. When $\Psi=0$, the next coefficient has $W^4$ coefficient $-64$, which cannot come from any other term: it is the original central fourth power. Therefore $r_{\tau}=8$ exactly, and the lift has ramification index two and volume order zero. The base multiplicity is two. Formula (R1) gives zero in all three cases with their respective ramification, and excludes an attempted replacement of the last case by the required reduced prime.

These are valuations of the original field. The actual projection to the three base coordinates is generically finite. Under the hypothesis of a putative original integral equation, localizing its coordinate algebra over that rational base gives a field. Its map into the finite local normal branch is consequently injective. The exceptional residues $T,W$ are independent, which makes the restricted valuations divisorial. In the split case a rational finite-jet approximation to one square root gives a function whose two values differ, proving that the two restrictions are distinct. In the ramified case a finite approximation to the normal has odd value while $t$ has value two, retaining the whole value group on the original field. No enlargement of the residue constants is needed to manufacture either competitor.

If one chosen diagnostic fails integrality or generic smoothness, that failure already excludes it. The field assertions are invoked for a hypothetical original model, for which integrality is part of the retained assumptions.

## 7. Uniform full section lattices and the stronger moving singular point

For a nonsquare (R3), let $U_*$ denote a root of the initial equation, so $1,U_*$ are independent over $\mathbb C(T,W)$. The source's unimodular changes of the seven columns are

\[
1,\ell,x,y,f+4ty,h+3tf,s-18t(h+3tf).
\]

Their orders, in that order, are $0,5,2,3,4,5,6$, and divided residues are

\[
1,U_*,T,W,-3T^2,-2TW,-8W^2-27T^3.
\]

The extra tangential terms of $a+t=-\lambda x-\eta y+\ell$ have higher order in the corrections used. These residues are independent over the constants, so no series combination has an unexpected cancellation. This proves the full first lattice rather than only seven lower estimates.

For the second lattice the sixteen products without the normal and the six products with one normal listed in source §6 have independent divided residues. The sixteen even polynomials are independent by their $T,W$ monomials at each weight. The six odd ones have independent coefficients of $U_*$. Adjoining the normal square gives 23 hull quadrics: the five hull equations successively eliminate the missing products $24,26,34,23,22$ with nonzero pivots. Because these equations are at most linear in $a$, the coefficient of the normal square in $Q$ is $t$ times a unit. The last even square has unit coefficient, and all other coefficients vanish modulo $t$. The actual equation quotient therefore enlarges the displayed 22-column lattice by exactly one, replacing the last square with its quotient by $t$.

This replacement reduces its order from twelve to eleven and preserves the divided residue. Independence proves all higher corrections are accounted for. The two complete lists are

\[
\begin{aligned}
&0,2,3,4,5,5,6,\\
&0,2,3,4,5,5,6,6,7,7,8,8,8,9,9,9,10,10,10,11,11,11.
\end{aligned}
\]

The sums are $25,159$. The first already cannot equal (7(n-1)); both have nevertheless been computed from the same equation and the same lift. The universal argument, not the three sample matrices alone, pays the full 21-parameter nonsquare statement.

There is also a simpler obstruction on this entire 21-dimensional locus. At the rational moving point $[1:-t:0:\cdots:0]$, all of $\ell,y,f,h,s$ vanish. Every summand in the full kernel and in $s^2+t\ell^2$ is a product of two sections vanishing there. The equation and its full fibre differential vanish. The point lies on the smooth hull, so the geometric generic section is singular. My checker verifies the value and all three affine fibre derivatives identically in $\lambda,\eta$ for every generator. This obstruction includes the square and zero strata, and also applies when a longer original valuation is the proposed prime. It is not a claim derived from singularity of the central model alone.

## 8. All longer flags: why a finite computation suffices here

This is the bearing extension from the short assigned flag to every possible original centre. I checked it independently rather than treating a list of tested flag lengths as exhaustive.

On the first exceptional plane with $Y\ne0$, $b$ is a unit and the generic lift has positive original order. Over the generic line $Y=0$, the nonzero sextic (B(Z)) makes $b_{tt}$ a unit generically. Applying the two-wedge argument with coordinates $Z,Y,b_t$ and $Z,Y,b$ gives

\[
r\le2(A_\tau-\tau(Z)-\tau(Y)).
\]

Here $\tau(Y)\ge1$, so (R1) is strictly positive for all $m>0$. On the order-seven kernel, the polynomial is exactly $B=-81pZ^5-729Z^6$. Any nonzero root is simple. There the term $t^2(Z-\zeta)$ bounds the closed multiplicity by three; if three, its tangent has a $t$ factor, so finite dehomogenization has degree at most two and all later multiplicities are at most two. Summing them gives a strict positive-order bound. The source's preliminary transverse divisors of multiplicities one and two also have the stated positive orders. None is being mistaken for the required original prime.

For a general proposed reduced prime above a closed point, use only $b_0=-64Y^4$, the degree bound on $P$, and the original competitor criterion. Following a divisorial valuation with $w(t)=1$ uses finite $t$-charts on a single vertical component. A point centre adds two to log discrepancy; a curve centre adds one, since the centre ideal has value one. The discrepancy to the fixed valuation decreases, so the process terminates. Later centres dominate earlier ones, giving $k$ point centres followed by $l$ curve centres. Hence

\[
A_w=1+2k+l,\qquad w(b)=4k+2l+1.
\]

Strict multiplicities do not increase under these finite charts: a nonzero tangent polynomial of degree $d$ gives a finite dehomogenization of degree at most $d$. The first multiplicity is at most four. Points alone cannot supply the required sum. At the penultimate, distinct divisor the original positive-order rule forces the last multiplicity to be at least three. Monotonicity then forces exactly $j_0=k+1-l$ initial fours and $2l-1$ threes. A curve of degree at least two cannot appear with multiplicity three in a nonzero polynomial of degree at most four, so the first curve centre is a line. Later finite residue extensions would again multiply degree and cannot appear in the triple chain. Thus the offsets are rational functions of the line parameter.

The case $j_0=0$ is impossible: the final triple has a nonzero pure surface cubic, and equal triple point blowups preserve that cubic through finite translations. Higher terms carry $t$, so propagating backwards would give a nonzero pure cubic in the original central fourth power. Thus $1\le l\le k$.

The source does not assume all those valuations are straight monomial flags. After the last four, propagate the nonzero transverse third derivative backwards through the remaining triples. The zero of the second derivative is a regular formal graph, by its unit third derivative. Twice differentiating the terminal strict equation in the free transverse residue shows that the distance to this graph has the full required terminal order. If $h_0=l-1$, the possible graph monomials below that order have value $j_0+i+h_0a<j_0+2h_0+1$. Constants and linear terms are regular offsets. The only remaining nonlinear possibility is $a=2,i=0$. Consequently the two terminal forms, after the allowed regular offsets, are

\[
z=t^kT,quad y'=t^{k+l}W
\]

or, with $l\ge2,c\ne0$,

\[
z=t^kT,quad y'=c t^{k+l-1}T^2+t^{k+l}W,quad
K'=z^2-c^{-1}t^{j_0}y',quad w(K')=2k+1.\tag{R4}
\]

This graph step is the reason rational curve offsets and a genuinely nonlinear key are covered. A term exactly at terminal weight changes the free residue and has no effect on the valuation.

In (R4), monic division in $z^2$ writes each term uniquely as $t^i(y')^b(K')^m z^\varepsilon$, $\varepsilon=0,1$, and set $a=2m+\varepsilon$. The divided residues $T^{2b+\varepsilon}W^m$ are distinct; no cancellation between distinct terms at the same weight is hidden in the following inequalities. The costs are

\[
i+k(a+b)+lb
\]

in the straight case and

\[
i+k(a+b)+(l-1)b+\lfloor a/2\rfloor
\]

in the keyed case. If the tangent were not $Y=0$, its pure fourth power would have cost at most $4k$, or $4k+2$, below $4k+2l+1$. Hence the permitted regular shifts have $Y=y'+\gamma(t)+h(t)z$, with nonconstant offsets vanishing at zero. On $y'=0$, the coefficient of $t$ is exactly $P(\zeta+z)$. If nonzero, its degree at most four costs at most $4k+1$, or $4k+3$, again too little. Distinct monic residues prevent cancellation of the offending term. Therefore $P=0$ and $b\in(t,y')^2$; every monic term has $i+b\ge2$.

Now consider the short divisor $\tau=(1,1,2)$ on ((t,z,y')). Its cost is $i+a+2b$ in either form, because $j_0\ge1$ makes the initial term of (K') equal to $z^2$. For cost at most six, $i+b\ge2$ implies $a+b\le4$ and $a+2b\le6$. Write $k=l+s$. The straight cost minus $4k+2l$ equals

\[
i+(a+b-4)s+(a+2b-6)l\le i+a+2b-6\le0.
\]

For the keyed case it has the additional $-b+\lfloor a/2\rfloor$, and its maximum occurs at $s=0,l=2$. The remaining bound

\[
i-b+\lfloor a/2\rfloor+2(a+2b-6)\le0
\]

holds on the 32 possible triples $i,a,b\ge0$, $i+a+2b\le6$, $i+b\ge2$; I checked every one independently. The signs on the two unbounded rays establish all $k,l$, without a numerical cutoff. Since the actual (w(b)) is $4k+2l+1$, independence forces $\tau(b)\ge7$.

For $k\ge2$ this is a different divisor, because $\tau(z)=1\ne k=w(z)$. Its finite position and intercept are exactly of the form already treated: higher translations only alter the independent terminal residues. Sections 4–6 therefore force the full kernel and produce a forbidden original-field zero prime, two split primes, or the multiplicity-two zero prime; no higher residual order escapes the fixed $-64W^4$. For $k=l=1$ it is the proposed original prime itself and the complete short calculation excludes it. The global plane, rest of the singular line, generic exceptional centres and these closed flags exhaust all possible original reduced primes. The proof does not purport to classify every divisor of an equation already excluded by generic singularity.

## 9. Smooth controls and the explicitly limited next normal

The source constructs smooth-geometric-generic diagnostic cubics in the larger prescribed family. At $t=1$, vary (J(f,h,s)) in $Q_{\rm sm}=s^2+t\ell^2+t^3(X_1h+J)$. Their base locus on the hull is $L_s$. Off it, at least one of the squared-coordinate coefficient directions has unit derivative on the universal incidence, giving generic smoothness in characteristic zero. On the line the only intersection is $[1:-1:0:\cdots:0]$, where $\partial_y(X_1h)=-12$. Thus a general $J$ is smooth at $t=1$ and on the geometric generic fibre by proper openness. Adjunction and the anticanonical section sequence on the smooth Fano hull give a K3. A square-ten polarization cannot be a nontrivial integral multiple since the K3 intersection form is integral and even. These controls demonstrate that excluding the whole family uses the original conditions, not an assumption that all prescribed cubics are generically singular.

For $M_*=X_1+X_2+X_4$, the term (2(a+x)f) changes the ordinary cubic jet of the first coefficient. Its exact inverse is

\[
a=\frac{-t-x+3x^2+t^5U}{1+4y}.
\]

The denominator is a unit at the point. With $x=t^2T,y=t^3W$, the old linear normal starts $-t^3F+t^4(U+4TW)$, one order earlier and with nonconstant displacement. I expanded that inverse to the actual required finite order and independently divided both original section systems for the source's specific $Q_*$. They give $25,159$, with the same displayed leading nonsquare residual and moving singular point. The exterior global-plane restriction has second $v$ derivative two, so that exterior argument applies to its whole coefficient family. The point calculation in this frozen source is only the particular equation. It does not prove the nonlinear family's complete point classification.

## 10. Remaining obligations and publication decision

The fixed original discriminant constraints remain total contact 252 and central contact $204+\mu_X(0)$, with $0\le\mu_X(0)\le48$. This source excludes the relevant families earlier, and the critical-order kernel has singular geometric generic fibre. It neither claims a compact original realization nor applies an isolated central Milnor formula to the positive-dimensional singular support of an equation model.

The exact frozen statement is consistent with the complete proof. No scope repair is required: the all-centres conclusion is attached to the two-parameter mixed normal, while the new nonlinear normal is explicitly limited. Other presentations, central supports, dimensions, actual-group arithmetic and the unrestricted absolute/relative ordinary effective A/B and unmarked C remain open. This approval can support a later exact canonical publication with its own copy comparison and ordinary repository gates. It is not itself a registration, a parent discharge, or a claim of a successful push.
