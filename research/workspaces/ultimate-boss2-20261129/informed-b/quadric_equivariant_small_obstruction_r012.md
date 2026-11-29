# A normalized quotient weak model with no equivariant projective small factorialization

Author /root/boss2_execution_r012, informed B012. This explicit example accompanies the [all-target transfer](finite_quotient_all_weak_targets_r012.md). The group is a regular involution of an actual projective klt rational-boundary Calabi–Yau pair. The obstruction concerns a possible intermediate equivariant construction. The example satisfies the marked covering hypothesis directly.

## 1. The quadric and the actual quotient

Over \(\mathbb C\), consider the rank-four projective quadric
\[
     Q=\{ad-bc=0\}\subset \mathbb P^4_{a,b,c,d,w},\qquad v=[0:0:0:0:1].
\]
It is the normal projective cone over the Segre surface \(B=\mathbb P^1\times\mathbb P^1\). Matrix transpose \(\iota\) interchanges \(b,c\) and fixes \(a,d,w\). It fixes the vertex, exchanges the two rulings of \(B\), and has order two. Put \(s=b+c\). The degree-one invariant coordinates give a finite quotient
\[
                      \pi:Q\longrightarrow \mathbb P^3_{a,s,d,w}.
\]
Indeed the homogeneous ring is
\(\mathbb C[a,s,d,w][b]/(b^2-sb+ad)\); the nontrivial automorphism sends \(b\) to \(s-b\), so its invariant ring is exactly the indicated polynomial ring. The branch divisor is the irreducible quadric cone \(s^2-4ad=0\) and its generic inertia is two. Away from this divisor there is no divisorial ramification.

Let \(\mu:X=\operatorname{Bl}_v Q\to Q\). It is the smooth projective \(\mathbb P^1\)-bundle over \(B\) obtained by remembering the generator of the cone through a point; write \(p:X\to B\). Its exceptional section is \(E\simeq B\) with normal bundle \(\mathcal O_B(-1,-1)\). These descriptions follow by blowing up the homogeneous vertex: the normal bundle is the inverse of the hyperplane bundle on the projectivized tangent cone. All constructions are equivariant, so \(\iota\) lifts regularly to \(X\). Write \(H=\mu^*\mathcal O_Q(1)\). Adjunction gives \(K_Q=-3\mathcal O_Q(1)\) in divisor-class notation. In the blowup of the four-dimensional smooth affine chart at the vertex the ambient canonical discrepancy is three, and the equation of \(Q\) has multiplicity two. Hence
\[
                             K_X=\mu^*K_Q+E
\]
for compatible canonical divisors.

Choose six distinct general hyperplanes of \(\mathbb P^3\), with the first three through \(\pi(v)\) and the remaining three avoiding it. Let \(D_i\) be their actual pullbacks to \(Q\). A general one through \(v\) is the cone over a smooth \((1,1)\) divisor on \(B\), of vertex multiplicity one. A hyperplane avoiding \(v\) solves for \(w\) and cuts a smooth copy of the Segre surface. All divisors are irreducible and invariant. The strict-transform system through the vertex has no base points on \(X\): on \(B\) the symmetric coordinates \(a,b+c,d\) define \(B\to\operatorname{Sym}^2(\mathbb P^1)=\mathbb P^2\). Its class is \(H-E=p^*\mathcal O_B(1,1)\). The full invariant hyperplane system is also generated, as pullback from the finite quotient followed by \(\mu\). Bertini for these two systems restricted successively to the smooth strata of the preceding members and \(E\) makes the union of strict transforms and \(E\) simple normal crossings for general choices. A stratum mapped to a point by a system is avoided by a general member.

Put
\[
    \Delta_Q=\tfrac12\sum_{i=1}^6 D_i,\qquad
    \Delta_X=\tfrac12\sum_{i=1}^6 D_i'+\tfrac12E.
\]
Since three members pass through \(v\) with multiplicity one,
\(K_X+\Delta_X=\mu^*(K_Q+\Delta_Q)\sim_{\mathbb Q}0\).
Both pairs are klt by the log-smooth calculation on \(X\), and \(\iota\) preserves every listed component with its specified coefficient. Put \(Y=X/\langle\iota\rangle\), \(W=Q/\langle\iota\rangle=\mathbb P^3\), and use the actual finite-pullback boundaries. In particular \(\Delta_W\) consists of the six chosen hyperplanes and the branch quadric, each with coefficient \(1/2\). Then \(K_W+\Delta_W\sim_{\mathbb Q}0\). Take canonical divisors by compatible rational top forms along the birational markings and their finite pullbacks. In the quotient square equality after finite pullback from \(Y\) is the displayed log equality on \(X\). Finite pullback is injective on real Weil divisors, giving
\[
                    K_Y+\Delta_Y=\bar\mu^*(K_W+\Delta_W).
\]
The pairs on both quotient models are klt by finite discrepancy comparison, and \(Y\) is \(\mathbb Q\)-factorial as a finite quotient of smooth \(X\). Thus \(\bar\mu:Y\to W\) is an actual projective birational crepant weak model. Its normalization in \(\mathbb C(X)\) is precisely \(Q\), by the proved finite quotient, birational markings and normality. The group on the normalized weak target is the original ruling-exchanging action.

## 2. The small equivariant obstruction

A plane \(D\subset Q\) obtained by coning over a ruling line is a Weil divisor. Its strict transform meets \(E\) in a divisor of class \((1,0)\), after labelling the two rulings. If \(mD\) were Cartier near \(v\) for some positive \(m\), its pullback there would equal \(mD'+kE\) and would restrict trivially to \(E\), which maps to a point. Restriction gives the class
\[
                                (m-k,-k)
\]
on \(\mathbb P^1\times\mathbb P^1\). Its vanishing forces \(m=0\). Thus \(Q\) is not \(\mathbb Q\)-factorial. Ordinary projective small resolutions do exist. For example, remember a line containing the image of the \(2\times2\) matrix. The resulting incidence scheme is a smooth \(\mathbb P^2\)-bundle over \(\mathbb P^1\), recording the two columns in that line and the free coordinate \(w\). Its projection to \(Q\) has one \(\mathbb P^1\) over \(v\) and is an isomorphism elsewhere. The analogous kernel/row construction gives the opposite ruling; transpose interchanges them.

In fact **no** projective small \(\mathbb Q\)-factorialization \(h:Q'\to Q\) admits a regular lift of \(\iota\) compatible with \(h\). Suppose such a lift exists. Take an \(h\)-ample Cartier divisor and sum its two actual translates, giving a relatively ample invariant Cartier divisor \(L\). Its Weil pushforward \(D=h_*L\) is invariant. Since the quotient \(\mathbb P^3\) is factorial, \(\pi_*D\) is Cartier, and finite cycle pullback satisfies
\[
                       \pi^*\pi_*D=D+\iota_*D=2D.
\]
This identity includes components of nontrivial inertia, so \(D\) is \(\mathbb Q\)-Cartier. Since \(h\) is small, \(h^*D=L\) as rational divisors: they agree at every prime and there is no exceptional prime. A pullback has degree zero on every \(h\)-contracted curve, whereas \(L\) is relatively ample. Some such curve must exist, because otherwise the proper birational map would be finite and hence an isomorphism to normal \(Q\), contradicting the local factoriality calculation. This obstruction applies to all projective small rational factorializations, independently of any classification of resolutions. It places no restriction on an equivariant divisorial extraction such as \(\mu\).

## 3. The covering hypothesis and a nonfactorial target downstairs

The example has the covering required by the transfer theorem. In the projective-bundle description the Picard space of \(X\) has basis \(H,B_1,B_2\), where \(B_i\) pull back \(\mathcal O(1)\) from the two rulings. The coefficient of \(H\) in a moving divisor is nonnegative by testing a general fibre of \(p\), where \(H\) has degree one. For a line with no fixed prime choose a member avoiding \(E\). Its restriction to \(E\) is effective (or zero). Since \(H|_E\) is trivial, degrees on the two moving rulings of \(E\) show both remaining coefficients are nonnegative. Sums and limits preserve the inequalities. Conversely all three basis classes are globally generated. Thus
\[
          \overline{\operatorname{Mov}}(X)=\operatorname{Nef}(X)
              =\mathbb R_{\ge0}H+\mathbb R_{\ge0}B_1+\mathbb R_{\ge0}B_2.
\]
One cone on one marked model suffices, including its faces.

There is also an absolute example with a non-\(\mathbb Q\)-factorial weak target **downstairs** and a contraction out of it onto another such variety. Take a second copy \((X_2,\Delta_{X_2})\to(Q_2,\Delta_{Q_2})\) of the crepant blowdown above. Use the product source \(X\times X_2\), the sum of the pullbacks of the boundaries and the group acting by the same involution on the first factor and trivially on the second. The pair is smooth log-smooth klt with trivial rational adjoint. The quotient weak morphism and its connected contraction are
\[
  Y\times X_2\ \longrightarrow\ W\times Q_2\
               \longrightarrow\ Q_2 .
\]
The first arrow is projective birational and log crepant by the two factor equalities; the second is projection with connected fibres. The middle variety is non-\(\mathbb Q\)-factorial. For instance \(W\) times a ruling plane in \(Q_2\) has exactly the same restriction obstruction \((m-k,-k)\) on \(\{w_0\}\times E_2\) after \(W\times X_2\to W\times Q_2\). The terminal target \(Q_2\) is also non-\(\mathbb Q\)-factorial by §2. The normalization of the middle weak model in the upstairs field is \(Q\times Q_2\), which is normal and finite of degree two over \(W\times Q_2\).

The product covering hypothesis can again be checked directly. Successive projective-bundle formulas over \(B\times B\) give six independent pullback Picard generators. The ruling fibres and the curves sweeping \(E\times X_2\) or \(X\times E_2\) give the six nonnegative coefficient inequalities for moving divisors exactly as before (restrict a member avoiding the indicated prime, then take a general curve of the covering family). All six generators are globally generated, so the product movable and nef cones coincide with the rational orthant. Thus neither the weak model nor a contraction target in the transfer theorem can silently be required to be \(\mathbb Q\)-factorial.

Finally, product with a smooth projective complex base \(S\) and projection to this original \(S\) gives relative examples under the same actual action and markings. The base contributes a pullback canonical class of relative numerical degree zero. The identities for the boundary and the obstruction hold fibrewise; equivalently the invariant relatively ample contradiction holds over the generic fibre. These examples concern the geometry of passing between models and give no counterexample to any of the original cone conjectures.
