# Fixed twists, local jets and the metric on a nef rational klt adjoint

An absolute complex projective proof for the informed-B R008 return. The construction is due to Cao–Păun. The version checked here has the normalized jet orders \(\delta_m\) in Theorem 4.1. The argument below supplies a separate positive-angular-measure proof of the jet step and a direct current-limit proof of the exceptional splitting. Its proof uses the ordinary smooth Hörmander–Demailly estimate on Stein domains, not a pluricanonical extension or abundance assertion from the 2026 manuscripts. Provenance, byte checks, the discrepant web image and precise primary inputs are recorded separately. [Source audit](cao_paun_source_provenance_r008.md) · [Cao–Păun v1](https://arxiv.org/pdf/2611.03225v1)

## Local statement

Let \(\pi:V\to Y\) be a projective resolution of a normal projective variety, \(F=\pi^*L\) for a rational Cartier divisor \(L\), \(E\ge0\) rational and exceptional, and \(B\ge0\) a rational divisor with \((V,B)\) klt. Suppose \(F\) is pseudoeffective and the rational line \(T=K_V+B-F-E\) is numerically trivial. Let \(A=\pi^*A_Y\) where \(A_Y\) is ample, and choose a smooth semipositive metric with weight \(\varphi_A\) on this pullback. Fix a metric with minimal singularities of nonnegative curvature on \(F\), with psh local weights \(\varphi\). For all sufficiently divisible \(m\) write \(V_m=H^0(V,mF+A)\), and put \(p_m=\min_{0\ne s\in V_m}\operatorname{ord}_x(s)\), with \(p_m=\infty\) for the zero space. At every \(x\in V\),
\[
 \nu(\varphi,x)\le\liminf_{m}\frac{p_m}{m}.
 \tag{1}
\]
We use the Lelong normalization in which \(\log|f|^2\) has number \(\operatorname{ord}_x f\). Zero is independent of normalization.

For a zero-dimensional integral variety the result is immediate. In positive dimension take all indices in a fixed divisible sequence clearing the rational bundles, in particular the Cartier index of the downstairs divisor \(L\). A suitable integral multiple of \(T\) has zero real first Chern class, so admits a unitary flat metric by the \(\partial\bar\partial\)-lemma. Use its rational weight in every bundle identity. The character can have infinite order. Local calculations may use a parallel frame and primitive powers, while their modulus expressions are global. This distinction is unnecessary in the klt adjoint application where the discrepancy identity gives \(T=0\).

### An extremal section, its limit and a small sublevel mass

Assume (1) fails. Along a subsequence of finite \(p_m\) choose numbers \(M,\eta>0\) and \(a<\nu(\varphi,x)\) such that \(d_m=p_m/m\le M\) and \(a-d_m\ge\eta\). Fix the canonical weights \(\varphi_E,\varphi_B\) and write \(|s_E|^2=\exp\varphi_E\) in local equations. An integral below uses the canonical volume density in those coordinates, with the indicated flat factor. For \(s\in V_m\) set
\[
 I_m(s)=\int_V |s|^{2/m}|s_E|^2e^{-\varphi_B-\varphi_A/m},
 \qquad \|s\|_m=I_m(s)^{m/2}.
\]
Klt gives \(e^{-\varphi_B}\in L^1_{\mathrm{loc}}\). The continuous positive homogeneous function \(\|\cdot\|_m\) has compact unit sphere: on a fixed Euclidean unit sphere it is finite, continuous by dominated convergence, and strictly positive. In coordinates at \(x\) choose an \(I_m=1\) section \(s_m\) maximizing the largest absolute coefficient of its homogeneous Taylor term in degree \(p_m\). The maximum is positive by minimality of \(p_m\). This enforces \(\operatorname{ord}_x s_m=p_m\). Convexity of this length is unnecessary.

Let \(t_m=s_ms_E^m\). Its fractional log weights \(u_m=m^{-1}\log|t_m|^2\) are locally psh. On each relatively compact coordinate patch the integrals of \(e^{u_m}\) are uniformly bounded by the normalization, since \(\varphi_B+\varphi_A/m\) is bounded above there uniformly. Submean for the psh functions \(e^{u_m}\) gives uniform upper bounds on smaller patches. Compactness for locally upper bounded psh functions gives a subsequence converging in local \(L^1\) and almost everywhere, except for the alternative of locally uniform convergence to \(-\infty\). The coordinate transition functions for \(u_m\) converge smoothly, since only the fixed \(A/m\) term varies. Connectedness and a finite cover make the collapsing alternative global. With a partition of unity the densities are dominated by fixed multiples of \(e^{-\varphi_B}\), so collapse contradicts their integral one. The limit \(u_\infty\) is finite almost everywhere and its normalized exponential has integral one.

On each chart,
\[
 u_m-\varphi_E=m^{-1}\log|s_m|^2
 \quad\text{in }L^1_{\mathrm{loc}}.
\]
The left side has an \(L^1_{\mathrm{loc}}\) limit because \(\varphi_E\) is a *fixed* locally integrable divisorial weight. Each right side is psh, so its distributional limit has a psh representative. The limiting transitions give this representative as a metric \(\psi_\infty\) on \(F\). Equivalently the limiting current for \(u_m\) dominates \([E]\) because subtracting \([E]\) at every index leaves a positive current. Thus \(u_\infty=\varphi_E+\psi_\infty\) a.e., with the harmless flat metric understood. No sign inference from upper semicontinuity of Lelong numbers has entered the proof.

Minimality gives \(\psi_\infty\le\varphi+K\) for a fixed \(K>0\). Define
\[
 q_m=m^{-1}\log|s_m|^2,\qquad
 P_m=\varphi+\varphi_A/m,\qquad \Psi_m=P_m-q_m .
\]
The difference is a global a.e. function. It tends almost everywhere to \(\varphi-\psi_\infty\ge-K\). Consequently
\[
 \epsilon_m=\int_{\{\Psi_m<-2K\}}e^{q_m}\,d\mu_m\longrightarrow0,\qquad
 d\mu_m=|s_E|^2e^{-\varphi_B-\varphi_A/m}.
 \tag{2}
\]
Here and below products with \(d\mu_m\) use compatible frames. The dominated convergence in (2) uses the same local \(e^{-\varphi_B}\) majorant as the normalization argument.

### The singular weighted equation, reduced to a smooth estimate

Write \(n=\dim V\) and \(e=\operatorname{ord}_x E\). Fix \(c>0\) with \(c\eta>M+e+n\). Choose a smooth cutoff \(\chi\) equal to one far to the left of \(-2K\), zero from \(-2K\) onwards, taking values in \([0,1]\), with derivative supported in a compact interval \(J\subset(-1-2K,-2K)\). Choose a smooth nondecreasing convex \(\rho\) with slope \(c\) in its far left tail, \(\rho''>0\) on \(J\), bounded derivative \(D=\sup\rho'\), and an affine right tail. For example add to \(ct\) a double primitive of a fixed nonnegative bump positive on \(J\). Then \(\rho(t)\le C+D\max(t,0)\). All these choices precede the choice of \(m>1+D\).

Put \(\mathcal L_m=m(F+E)+A-K_V\) and regard \(t_m\) as a top form with values in \(\mathcal L_m\). The local weight
\[
 \Phi_m=\varphi_B+(m-1)m^{-1}\log|t_m|^2+\varphi_A/m+\rho(\Psi_m)
 \tag{3}
\]
belongs to \(\mathcal L_m\) with the fixed flat correction: \((m-1)(F+E)+B+A-T=\mathcal L_m\). We obtain a solution \(u\) to
\[
 \bar\partial u=\bar\partial(\chi(\Psi_m)t_m),\qquad
 \int_V|u|^2e^{-\Phi_m}\le C\epsilon_m
 \tag{4}
\]
with \(C\) independent of \(m\). The following details justify the global equation with singular weights.

1. For this fixed \(m\), remove the support of an ample divisor containing the zero divisors of \(t_m\), the support of \(B,E\), and the zeroes and poles of rational frames for fixed integral multiples of the bundles involved. Such a divisor is obtained by adding a sufficiently positive effective divisor to this finite divisorial union. On its affine complement \(U\), the relevant rational weights can be written as psh functions in holomorphic frames. Pluriharmonic flat transition terms stay fixed. Exhaust \(U\) by relatively compact smooth strictly pseudoconvex domains \(\Omega_k\) with nested closures. Choose decreasing smooth psh approximants to \(\varphi,\varphi_B\) on \(U\) by Fornæss–Narasimhan, Theorem 5.5. In particular the approximants are smooth up to the closure of each \(\Omega_k\). The function \(\Psi_{m,j}\) obtained by substituting the \(j\)-th approximant for \(\varphi\) is psh there: \(q_m\) is pluriharmonic and the \(A\)-metric is semipositive.
2. Replace both weights in (3) by these approximants. The curvature on \(U\) dominates \(i\rho''(\Psi_{m,j})\partial\Psi_{m,j}\wedge\bar\partial\Psi_{m,j}\). Terms from \(\log|t_m|^2\) are pluriharmonic there, the \(B,A\) terms are semipositive, and \(\rho'\ge0\). The smooth RHS \(v_j=\bar\partial(\chi(\Psi_{m,j})t_m)\) is closed and lies in \(L^2\) on \(\Omega_k\) for each fixed \(j,k,m\). For its rank-one direction the inverse curvature quadratic form is bounded by \(|\chi'|^2/\rho''\) times \(|t_m|^2\). Indeed \(A_1\ge b\,ww^*\) implies \(w^*A_1^\dagger w\le b^{-1}\) and \(w\) is in its range. Absorb the bounded \(e^{-\rho}\) on \(J\). Cancellation of \(|t_m|^{2(m-1)/m}\) leaves exactly \(e^{q_m}d\mu_m\), using \(\varphi_{B,j}\ge\varphi_B\). Thus Demailly VIII.6.1 bounds the solution on \(\Omega_k\) by \(C\int_{\Omega_k\cap\{\Psi_{m,j}\in J\}}e^{q_m}d\mu_m\). A complete Kähler metric exists there, although the chosen background metric used in the estimate may be incomplete. The constant depends on the fixed cutoff and \(\rho\) on \(J\), without dependence on \(m,j,k\).
3. For fixed \(m,k\), the approximating main weights decrease to \(\Phi_m\). Uniform local unweighted \(L^2\) bounds therefore give a weakly convergent subsequence of solutions. For each earlier smooth weight weak lower semicontinuity bounds the solution's norm; then increasing convergence of reciprocal weights gives the same bound for the singular weight. Because \(J\) is closed and \(\Psi_{m,j}\to\Psi_m\) almost everywhere, the upper limit of the RHS is bounded by \(C\int_{\Omega_k\cap\{\Psi_m\in J\}}e^{q_m}d\mu_m\) by finite domination. Bounded convergence gives \(\chi(\Psi_{m,j})t_m\to\chi(\Psi_m)t_m\) in local \(L^1\), sufficient to pass the equation distributionally. Exhaustion with another diagonal weak limit produces the solution on \(U\) and (4) there. This only differentiates smooth approximants and distributional cutoffs.
4. On each chart across the removed divisor, (3) is bounded above for fixed \(m\). Indeed (in fixed local frames) \(\rho(\Psi_m)\le C_m+D(-q_m)_+\); all fixed psh and smooth weights are bounded above and the remaining logarithmic coefficients are nonnegative since \(m-1>D\). The positive divisor \(E\) only improves this upper bound. Thus (4) implies local unweighted \(L^2\) for \(u\) even at this divisor. The distributionally holomorphic difference \(\chi(\Psi_m)t_m-u\) is locally \(L^2\) there and extends holomorphically by removability across analytic sets. Use its extension to define \(u\) globally up to null sets. This gives the asserted equation and estimate on \(V\).

The only general analytic solver above is the stated smooth one. In particular the estimate does not posit invertibility of a current-valued curvature operator along its singular set. [Fornæss–Narasimhan, Theorem 5.5](https://gdz.sub.uni-goettingen.de/download/pdf/PPN235181684_0248/PPN235181684_0248.pdf) · [Demailly, VIII.6.1](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf)

### Dividing the holomorphic correction and preserving the jet

The global holomorphic difference is a section of \(m(F+E)+A\). Normality of \(Y\) gives \(\pi_*\mathcal O_V(mE)=\mathcal O_Y\): any rational function with only exceptional poles has no pole at a codimension-one point downstairs. By projection formula for \(mF+A=\pi^*(mL+A_Y)\), multiplication by \(s_E^m\) is an isomorphism on the relevant global section spaces. Therefore there exists \(\sigma_m\in V_m\) with
\[
 \chi(\Psi_m)t_m-u=\sigma_m s_E^m .
\]
In particular \(w_m=\chi(\Psi_m)s_m-\sigma_m\) is globally measurable, \(u=w_m s_E^m\) a.e., and (4) is equivalent to
\[
 \int_V |w_m|^2\exp\big(-(m-1)q_m-\rho(\Psi_m)\big)\,d\mu_m
 \le C\epsilon_m.
 \tag{5}
\]
This use of the divisor is actual holomorphic division; integrability alone would not justify it.

We give an independent proof of the jet consequence of (5). Let \(g=s_m-\sigma_m\), which is holomorphic, and suppose its first nonzero homogeneous term at \(x\) has degree \(l\le p_m\). In the unit sphere choose a relatively open angular patch of positive surface measure whose compact closure avoids the zeros of the leading homogeneous terms of \(g,s_m\) and a local equation of an integral multiple of \(E\). A product of nonzero homogeneous polynomials has a nonzero value in some direction. Taylor expansion, and passing to the appropriate positive root for \(E\), give two-sided bounds by constant multiples of \(r^l,r^{p_m},r^e\) for \(|g|,|s_m|,|s_E|\) on this cone for small \(r=|z|\). These constants and the radius can depend on \(m\). By the characterization of the point Lelong number by radial maxima, \(\varphi(z)\le a\log|z|^2+C_a\) near \(x\) for the fixed \(a<\nu\). Thus
\[
 \Psi_m\le(a-d_m)\log r^2+C_m
\]
on this cone. On a sufficiently short cone \(\chi=1\), \(w_m=g\) a.e., and \(\rho(\Psi_m)=c\Psi_m+C'\). Since \(\varphi_B\) is locally bounded above, the left side of (5) dominates a positive constant times
\[
 \int_0^{R_m} r^{\,2l+2e-2(m-1)d_m-2c(a-d_m)+2n-1}\,dr.
\]
The half-exponent plus the radial dimension is at most \(d_m+e+n-c\eta<0\). The integral diverges. This proves \(\operatorname{ord}_x g>p_m\), including the possibility \(g=0\). In the authors’ generic-line argument the Jacobian on each complex line is \(|t|^{2n-2}\); together with area \(d\lambda(t)\) it gives exactly the same dimensional threshold. The extra boundary order \(-2\operatorname{ord}_xB\) there can only strengthen divergence. The angular proof avoids restricting a measurable representative to a distinguished exceptional line. When \(p_m=0\), \(s_m(x)\ne0\), so the cutoff in fact equals one on a whole ball for that fixed \(m\).

### The two integral inequalities and the constant

Put \(\tau_m=\max(P_m,q_m)\). From \(\rho(\Psi_m)\le C+D(\tau_m-q_m)\) and (5),
\[
 \int|w_m|^2e^{-(m-1-D)q_m-D\tau_m}d\mu_m\le C\epsilon_m.
\]
On \(\{\chi(\Psi_m)\ne0\}\) one has \(\Psi_m<-2K\) and \(\tau_m=q_m\). Replacing \(w_m\) in this last integral by \(\chi(\Psi_m)s_m\) gives at most \(\epsilon_m\) from (2). Squaring the difference bounds the same integral with \(\sigma_m\) by \(C_1\epsilon_m\). Now apply Hölder to global densities with exponents \(m,m/(m-1)\). Set \(\theta=D/(m-1)\in(0,1)\). The result is
\[
 I_m(\sigma_m)^m\le C_1\epsilon_m
 \left(\int(e^{q_m})^{1-\theta}(e^{\tau_m})^\theta\,d\mu_m\right)^{m-1}.
\]
Another Hölder inequality bounds the last factor by
\[
 I_m(s_m)^{(1-\theta)(m-1)}
 \left(\int e^{\tau_m}\,d\mu_m\right)^D
 \le\left(1+\int e^\varphi|s_E|^2e^{-\varphi_B}\right)^D .
\]
The final integral is finite: use fixed upper bounds for \(\varphi\) on finitely many relatively compact charts and klt integrability. The \(A/m\) terms cancel exactly. The power \(D\) is fixed. As \(\epsilon_m\to0\), \(\|\sigma_m\|_m<1\) eventually. It has the same positive maximizing jet, so rescaling to length one contradicts maximality. This proves (1).

## Application on the original singular model

For a normal complex projective rational klt pair \((X,\Delta)\) and nef \(L=K_X+\Delta\), choose a very ample \(H\), an integer \(k>\dim X\), and \(A_X=kH\). For every \(m\ge1\) clearing the Cartier index and \(1\le i\le\dim X\),
\[
 A_X+mL-iH-(K_X+\Delta)=(k-i)H+(m-1)L
\]
is ample. Kawamata–Viehweg vanishing yields \(H^i(X,A_X+mL-iH)=0\). Higher \(i\) vanish by dimension. Castelnuovo–Mumford regularity applied to the pushforward under the very ample embedding gives global generation of \(A_X+mL\) for this fixed \(A_X\). A log resolution has \(K_V+B=\pi^*L+E\) with \(B\ge0\) klt and \(E\ge0\) exceptional, obtained by separating the positive and negative parts of the crepant pullback boundary. For \(F=\pi^*L\) the pulled-back generated system is nonzero at every prescribed upstairs point, including points lying over the singular locus and on intersections with \(E\). Thus \(p_m=0\) there along the complete divisible sequence. By (1) the metric with minimal singularities on \(F\) has zero point Lelong numbers everywhere. Taking a positive Cartier multiple multiplies them by the same positive integer. [Fujino, Theorem 3.1](https://www.math.kyoto-u.ac.jp/~fujino/fundamental6.pdf) · [Castelnuovo–Mumford regularity](https://stacks.math.columbia.edu/tag/08A2)

If additionally \(L\sim_{\mathbb Q}D\ge0\) and \(\nu(L)=1\), this supplies the metric required in the Main R007 threshold criterion. Briefly, if \(\kappa(L)=0\), take the rational positive threshold of \(D\) relative to \((X,\Delta)\) and its crepant dlt blow-up. The full threshold floor lies in the supporting pullback of \(D\). Nefness and \(L^2H^{n-2}=0\) imply numerical triviality on each component there, hence on the whole floor. Slc numerical-zero abundance gives a common nonvanishing section on the whole floor after taking a multiple. On an adapted smooth dlt resolution the semipositive metric has zero point Lelong number on that floor, via a common resolution and the published birational zero-Lelong criterion. Gongyo–Matsumura Corollary 4.2 extends the multiplied section with the positive exceptional term retained. Exceptional division descends the ambient section; on the reduced floor, pullback and multiplication is injective on the generic points. The resulting section downstairs contradicts rigidity of the unique multiple of the effective representative. Thus \(\kappa(L)=\nu(L)=1\) and the nef-and-log-abundant theorem for the klt pair yields semiampleness. Curves follow directly from positive degree. The effectiveness-up-to-\(\mathbb Q\)-linear-equivalence premise is essential to this argument. [Frozen threshold proof](../main/numerical_one_metric_extension_r007.md) · [Exact independent review](../informed-a/review_metric_threshold_extension_r008.md) · [Gongyo–Matsumura, Corollary 4.2 and Lemma 4.5](https://numdam.org/item/10.24033/asens.2325.pdf) · [Gongyo, Theorem 1.5](https://www.ms.u-tokyo.ac.jp/~gongyo/papers/abundance_sub6.pdf) · [Fujino–Gongyo, Theorems 1.4 and 4.2](https://www.ms.u-tokyo.ac.jp/~gongyo/papers/fg-abundance14.pdf)

The real-effective numerical Calabi–Yau application and its independent rational-ray lemma have separate proofs. General nonvanishing, the orbit problem for these fibrations, and the unrestricted absolute and relative A/B/C are still open in this run. [Real coefficients and a common curve](actual_real_numerical_one_fibres_r008.md)

