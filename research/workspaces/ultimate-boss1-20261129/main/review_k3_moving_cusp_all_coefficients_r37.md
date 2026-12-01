# Full different-author bearing of I37: the original moving cusp

**Verdict: approve the exact frozen local statement.** Reviewer `/root` is different from the sole author `/root/mkc_independent_moving_cusp_r37`. This is a mathematical review of the complete original source, not a verdict inferred from successful programs. It adds zero research rounds. The original independent line receives neither this review nor its calculations.

The assessed freeze is `MKC-K3-MOVING-CUSP-ALL-COEFFICIENTS-AND-FIRST-JET-TRIPLE-POINT-V1-REV1`, semantic pin `36406e3dfb6ecf515c37b8a44188a6cc8dd00466c033fe2c113041d7d691fc40`, raw SHA256 `3c3e36446d419320ae2423f8313f587c3572e214d0a4435daf1fa1f23ee76147`. Its 83 ordered references contain 1,129,176 bytes. The [complete source](../independent/round037.md) has 32,947 bytes and SHA256 `5650b311fecf2fc3b4e6f98a97ef0e6a93aab3f1dc329fb5663626dcbbca59b4`. The original statement, model, commissioned task and checker were read in full. All ordered pins are verified in the accompanying replay record before binding this report.

The conclusion is an exclusion of a reduced original zero-volume divisor for one specified family of primitive cubic K3 pencils on the fixed split quintic hull. It covers all 32 higher coefficients and every complex parameter in the displayed translated cusp family. It also proves the exact sharp moving-flag bound eight, the full original-field lifting rule and three actual smooth-generic examples. The last section establishes only the displayed new first-jet member and the specified initial equations. No conclusion of I38 is used here. Compact realization and unrestricted MKC-ULTIMATE A/B/C remain OPEN.

## 1. Original geometry and coefficient space

Use coordinate order `(b,a,x,y,f,h,s)` and the five equations

\[
bf=4ay-3x^2,\quad bh=3af-2xy,\quad bs=9xf-8y^2,
\quad as=3xh-2yf,\quad xs=4yh-3f^2.
\]

The standard independent 23 quadrics omit the five reducible products listed in the source; the additional notation is \(k=33+06/8=9xf/8\). The original order-three and order-two kernels at \(p=[1:0:\cdots:0]\) have dimensions 13 and 19. The proof keeps these global columns. It does not replace their restrictions by freely chosen local jets. Main reconstructed them from the preceding Main hull tools in [a separate checker](k3_moving_cusp_root_checks_r37.py), without importing the I37 or I38 checker.

The conditional threefold interface is important: a simply connected smooth projective rank-two threefold, a nef Cartier class with \(L^3=c_2(X)L=0\) and \(L^2\ne0\), and the connected square-ten K3 pencil with original primitive parameter \(t\). A simple trace zero would need a single original reduced divisor of value one and volume order zero; the two original section lattices and all-competitor conditions would then have to hold there. Their ranks and prescribed lengths are not consequences of the local computation. The source correctly uses the local computation to show that there is no divisor on which those further conditions can even be tested in the family being excluded.

Put \(W=s+h\),

\[
M=b+27x/2-243f/2+729h/8,
\quad Q=W^2+tM^2+t^2H_2+t^3H_3,
\quad H_2=2bM+G_2,\quad H_3=b^2+G_3.
\]

On \(s=1\), take \(z=W,u=f,w=y+9u/4+27/8\). Eliminating the other coordinates gives

\[
h=z-1,\quad x=4hy-3u^2,\quad a=3hx-2uy,
\quad b=9ux-8y^2,\quad M|_{z=0}=-8w^2-27u^3.
\]

The commissioned six conditions are \(H_2=dH_2=0\) at the origin and \(H_3=H_{3,u}=0\) there. Four independent affine conditions are imposed on the 13 coefficients, and two on the 19. The columns contain enough constant and three linear jets: the affine-linear functions from \(s^2,fs,ys,Ws\) already demonstrate this without a numerical rank assertion. Main's reconstruction checks these ranks at the distinguished and degenerate values and another rational value. The proof of the rank for every translated cusp is this explicit basis, not interpolation from those checks.

If \(h_1=H_{3,w}\) and \(g=H_{3,z}\) both vanish, the fixed origin is singular on every fibre. When \((h_1,g)\ne(0,0)\), the original spatial derivative there is \(t^3dH_3\) for every finite nonzero \(t\). Hence no such fibre is the zero section. The central section and cubic top section are nonzero too. This proves primitive original base degree three for every member of this constrained family; it does not prove that every such member is smooth. The source uses separate global certificates for its examples.

## 2. Every possible reduced centre before the cusp chart

On \(W=0,s=0\), the hull equations give \(h=f=y=x=0\), leaving the line in \((b,a)\). Here \(M=b\). A centre where \(b\ne0\) cannot support a reduced prime: after a single-valued normal square, the nonzero leading term \(tM^2\) has odd value one. The remaining point is \(P_\infty=[0:1:0:\cdots:0]\). In its genuine \(a=1\) smooth coordinates \((b,x,h)\), the independent linear parts of the two normals are \(h\) and \(b+27x/2\). Off the cusp in the exterior chart the zero set of \(-8w^2-27u^3\) has nonzero differential. Its normal is therefore independent of \(W\) as well.

For completeness I checked the two-normal estimate, which carries these infinitely near centres. Formal stationary completion in the first normal and then in the second gives, up to units and permissible normal coordinate changes,

\[
N^2+tY^2=k(t,T).
\]

The same trace residue can be expressed as a unit times either

\[
t\,dt\wedge dY\wedge dT/N,
\qquad dt\wedge dN\wedge dT/Y.
\]

For a divisorial valuation let \(e=v(t)>0,r=v(N),j=v(Y)\). A nonzero wedge of logarithmic differentials has at most one simple pole: two factors \(d\pi/\pi\) have zero wedge. The two expressions consequently give the lower bound

\[
\max(2e-1+j-r,e-1+r-j)\ge\lceil3e/2-1\rceil>0.
\]

No monomial or bounded-depth hypothesis occurs. Where the central chart is smooth, the explicit trace factor also gives positive order. Thus the only still relevant reduced centres lie over the cusp itself. This is a statement about reduced primes on the whole model. Higher-ramification centres whose tangential orders are smaller than their \(t\)-value are not thereby placed in a later divided chart, and the source does not claim this.

## 3. True stationary value through weight thirteen

In \(u=tU,w=tV\), write \(m=t^2L+t^3C\), with \(L=-8V^2,C=-27U^3\). The original equation is exactly a degree-at-most-four polynomial in \(z\):

\[
Q=R+Dz+E_0z^2+C_3z^3+C_4z^4,
\]

where the source defines every coefficient using the original \(M,H_2,H_3\) and their spatial derivatives. The important orders are

\[
D=O(t^3),\quad E_0=1+O(t),\quad C_3=O(t^2),\quad C_4=O(t^3).
\]

These last two bounds follow from the actual normal degrees of all 13 and 19 columns. Main checks these degrees independently. In particular the 13-column part has no degree-four normal term.

Set \(z_0=-D/(2E_0)\). The derivative at \(z_0\) starts at order eight and the Hessian is a unit. The true stationary root \(\psi\) differs from \(z_0\) by \(O(t^8)\). Taylor's formula shows that replacing \(\psi\) by \(z_0\) changes the value by \(O(t^{16})\), not by order eight. Meanwhile \(C_4z_0^4=O(t^{15})\). It follows that

\[
Q(\psi)=R-D^2/(4E_0)-C_3D^3/(8E_0^3)+O(t^{14}).
\]

This proves the source's claimed complete algorithm through weight thirteen. The cubic-normal correction can first enter at weight eleven and has the displayed negative sign. Inverting \(E_0\) by its truncated geometric series is exact to any requested order. Factoring the double zero at the stationary graph then gives a unit square root with constant one, producing the henselian normal equation \(N^2=-Q(\psi)\). This is a formal normal coordinate in the original finite local field; it is not a new base parameter.

The five explicit polynomials \(P_0,\ldots,P_4\) in the source follow by expanding the preceding identity. In particular

\[
P_0=a_2U^2+b_2UV+1458V^2+h_1V,
\]

and the corrections in \(P_2,P_3,P_4\) are respectively

\[
-d_3^2/4,\quad -(2d_3d_4-e_1d_3^2)/4,
\quad -(d_4^2+2d_3d_5-2e_1d_3d_4+(e_1^2-e_2)d_3^2)/4.
\]

Each of these occurs at the right original order. The coefficient 1458 is forced by \(2bM\); all 13 restricted \(G_2\) columns have degree at most one in \(w\). This is an identity in the entire original parameter space.

## 4. All moving flags and the sharp order-eight test

Substitute \(U=\lambda+tJ,V=\mu+t\nu+t^2K\). The source includes both roots, or the single repeated root, of \(P_0(\lambda,\mu)=0\). Its operators \(A=J\partial_U+\nu\partial_V\) and \(B=K\partial_V\) commute. Expanding \(e^{tA+t^2B}\) proves the coefficient formula

\[
F_n=\sum_{i+j+2k=n-4}\frac{A^jB^kP_i(\lambda,\mu)}{j!k!}.
\]

In row eight only \(B^2P_0/2\) can contribute a \(K^2\) term, and it contributes exactly \(1458K^2\). No cancellation with a later row or with an independent residue \(J\) is possible. Thus the first nonzero moving coefficient has order at most eight. The proposed twelve/thirteen weights cannot occur on these flags.

I also checked the necessity and sufficiency of the last stratum. If rows through six vanish identically, their linear \(J\), quadratic \(J\) and linear \(K\) terms force \(P_{0,U}=P_{0,V}=a_2=0\). Combining these equations with \(P_0=0\) gives \(\mu=0\) and \(b_2\lambda+h_1=0\). Row seven's \(JK\) term then forces \(b_2=h_1=0\), hence \(g\ne0\). At \(\lambda=0\), row six contains \(1458\nu^2-g^2/4\), and its vanishing forces \(\nu\ne0\); the resulting linear \(K\) term in row seven cannot vanish. Therefore the order-eight stratum has \(\lambda\ne0\).

The axis polynomial \(P_1(U,0)=pU^3+qU^2\) and its derivative vanish at this nonzero \(\lambda\), forcing \(p=q=0\). Completing the remaining transverse square defines

\[
v=-P_{1,V}(U,0)/(2H),\quad
T=P_2(U,0)-Hv^2,\quad
I=P_3(U,0)+vP_{2,V}(U,0)+v^2P_{1,VV}(U,0)/2.
\]

The remaining equations are exactly \(\nu=v(\lambda)\), \(T(\lambda)=T'(\lambda)=I(\lambda)=0\). They respectively account for the transverse term and the value/derivative terms in the last two preceding rows. No local coefficient is declared independent in obtaining this criterion.

## 5. Original lift multiplicities, residue fields and volume orders

The full tangential substitution has Jacobian \(t^5\): \(du\) contributes \(t^2dJ\) and \(dw\) contributes \(t^3dK\) after wedging with \(dt\). The original trace already contributes \(t\), so the normal equation with first value \(t^dF_d\) gives order

\[
6e+e-1-ed/2
\]

at a tame lift with relative index \(e\). If \(d\) is odd then \(e=2\), with unchanged residue field. If \(d\) is even then \(e=1\); a square leading residue gives two distinct original valuations, and a nonsquare gives one with quadratic residue extension. These are precisely the orders \(4,8,3,6,2\) for \(d=4,5,6,7,8\). The first row applies before imposing a weight-four zero velocity; after that condition only the later rows are reached.

For row six, nonzero linear \(K\) slope prevents a square in \(\mathbb C(J,K)\). With that slope zero, the square test reduces to even root multiplicities of the nonzero polynomial in \(J\). For row eight the nonzero constant leading coefficient in \(K\) is a square over \(\mathbb C\); the exact square criterion is vanishing of \(D_1(J)^2-4HD_0(J)\). A rational square polynomial in \(K\) cannot evade this discriminant test by a denominator. Odd rows count one ramified original divisor; an auxiliary algebraic residue extension never turns one original divisor into multiple ones.

The asserted finite local factors are factors of the original field at the selected centre. Because the normal change is invertible, a sufficiently deep rational truncation separates the two square-root choices by an original rational function. Other projected roots outside the finite chart do not identify them. Original geometric generic integrality excludes a global reducible component ambiguity. The source consistently keeps \(t\), rather than a square-root cover, as the original parameter.

The supplied rational coefficient table satisfies all six constraints and \(g=1\). Main independently substitutes every displayed coefficient into the original equation, solves the stationary graph coefficient by coefficient through order thirteen, and obtains exactly

\[
-J^2/4-1614735JK/8+204196545J/128+1458K^2+186381K/2
-41734345685024385/16384
\]

at weight eight, with all preceding values zero. The discriminant is nonzero. Thus the order-eight bound is attained by one nonsplit reduced divisor of volume order two. The author's original linear system has rank sixteen and produces the given coefficients; its complete checker was also read and replayed. No use of a hypothetical zero-volume lattice is made.

## 6. Unlimited deeper offsets: full contact estimate

This is the main quantifier-bearing step. At any reduced centre over the cusp, \(v(t)=1\), and the positive values of \(u,w\) are integers. Therefore \(U=u/t,V=w/t\) are finite. The stationary equation is divisible by \(t^4\), so \(\widetilde N=N/t^2\) is finite as well. The equation and original differential become

\[
\widetilde N^2=D_*=-P_0+O(t),\qquad
\omega=\text{unit}\cdot t\,dt\wedge dU\wedge dV/\widetilde N.
\]

For an arbitrary normalized divisorial restriction to the smooth base field \(\mathbb C(t,U,V)\), put

\[
b=v_0(t)>0,\quad k=\operatorname{ord}_{v_0}(dt\wedge dU\wedge dV),
\quad m=v_0(D_*).
\]

The restriction is divisorial because the extension is finite with algebraic residue extension. Its lifted order is exactly

\[
e(b+k)+e-1-em/2. \tag{R1}
\]

I reconstructed the estimate \(b+\lceil m/2\rceil\le k+1\), rather than treating a finite list of offsets as its proof. Take jets of sufficiently long length \(n\), impose the first \(b\) zero coefficients of \(t\), and impose the first \(m\) zero coefficients of \(D_*\). Only finitely many powers of \(t\) contribute to any such fixed cut. Assign surviving jet variables the weights

\[
\mathrm{wt}(U_i)=Li+1,\quad \mathrm{wt}(V_i)=Li+2,
\quad \mathrm{wt}(t_i)=Li-B.
\]

Choose \(B\) larger than the tangential weighted degrees of all positive-\(t\) coefficients in this finite cut, then \(L>B\). All surviving weights are positive, since \(t_i\) survives only for \(i\ge b\ge1\). In the coefficient of jet degree \(i\), every monomial contributes the same \(Li\) part. The unique largest remaining contribution from the central polynomial is \(-1458V^2\). The initial equations are therefore the coefficients of \(-1458V(s)^2\). Set-theoretically these require exactly \(\operatorname{ord}_s V\ge\lceil m/2\rceil\), independently of the first \(b\) conditions on \(t\).

Weighted homogenization preserves dimension. The full initial ideal may contain additional equations, which only increase codimension; its containing the displayed square-contact equations proves a lower bound \(b+\lceil m/2\rceil\) on the original contact locus. This argument works at every finite cut of the actual formal stationary series; it does not demand a uniform degree bound in all cuts.

For the reverse inequality, resolve the chosen divisor and work at its general smooth point. The jets transverse to that divisor have one source equation for their constant term. The ordinary coordinate Jacobian has Smith orders summing to \(k\), so multiplication by it modulo \(s^n\) has rank \(3n-k\) for \(n>k\). Imposing that one equation loses at most one rank. The image has dimension at least \(3n-k-1\) and lies in the contact locus just considered. Thus its codimension is at most \(k+1\), proving

\[
b+\lceil m/2\rceil\le k+1. \tag{R2}
\]

An infinite value of \(D_*\) is incompatible with (R2) at arbitrarily high cuts. The finite cut

\[
\left\lfloor\frac{2(k+1-b)}{b}\right\rfloor
\]

in powers of \(t\) suffices to find its value and nonzero initial residue, since the remaining polynomial coefficients have nonnegative value on the finite chart. This proves the exact finite lifting procedure for an arbitrary original base DVR, including algebraic velocities, joint offsets and nonmonomial valuations.

If \(m=2h\), (R2) gives \(k\ge b+h-1\) and (R1) is at least \(2b-1\). If \(m=2h+1\), then \(k\ge b+h\) and the ramified order is at least \(4b\). Both are positive. An alternative stationary completion of the unit transverse Hessian gives two central normals and the logarithmic bound \(2v(t)-1\); this is compatible with, but not a replacement for, the exact finite procedure. All divisors in this divided chart are excluded. Combined with Section 2, this covers every reduced original divisor of the commissioned pencil. It makes no unsupported claim that all globally ramified cusp valuations are in this chart.

## 7. All 32 coefficients for every nonzero translated cusp

The larger family is exactly

\[
M_c=b+27x/2+(54-16c)y-36cf+8c^2h,\quad
w=y+9u/4+c,
\]

with \(W,tb,G_1=0\) and both original bases fixed. Symbolic substitution gives

\[
M_c|_D=-8w^2-27u^3,\quad
b|_D=-8c^2+16cw+81u^2/2-8w^2-27u^3.
\]

All 13 restricted columns still have total degree at most three and \(w\)-degree at most one. The forced half second derivative of \(H_2\) is \(128c^2\). The two normals at infinity remain independent because the \(b\)-coefficient remains one. Thus no exterior or infinity centre is lost when \(c\) varies.

Before any of the six constraints, the first stationary values in the finite reduced chart have weights two and three:

\[
H_2(q),\qquad H_{2,u}(q)U+H_{2,w}(q)V+H_3(q).
\]

A nonzero weight-two constant has unit leading normal denominator after division by \(t\), so the trace and the two tangential blowups give positive order. If weight two vanishes and weight three is a nonzero constant, the odd leading order prevents a reduced lift. If weight three is nonconstant, it can be used as one actual smooth tangential coordinate \(Y=Q(\psi)/t^3\), with another coordinate \(T\). The residue

\[
t^3dt\wedge dT\wedge dY/N
\]

becomes a unit times \(dt\wedge dT\wedge dN\) from \(N^2=-t^3Y\). At a reduced centre \(v(N)\ge2\), and the wedge estimate gives strict positivity. This handles all further divisors along that smooth coordinate, rather than just its first exceptional divisor.

If both preceding polynomials vanish identically, the divided equation has central tangential part

\[
a_2U^2+b_2UV+128c^2V^2+H_{3,u}U+H_{3,w}V-H_{2,z}^2/4.
\]

For \(c\ne0\) its unique highest tangential-weight monomial is again a nonzero \(V^2\), so the full proof of (R2) applies unchanged. This covers every coefficient omitted by the six-condition restriction. No genericity of the remaining 32 coefficients is inserted.

## 8. The zero-curvature parameter and the entire degenerate stratum

At \(c=0\), any nonzero quadratic part of the preceding polynomial has a nondegenerate direction over characteristic zero. Together with the original normal this supplies two central normals, with positive residue order at all deeper divisors. A nonzero linear term supplies a smooth coordinate; a nonzero constant makes the normal a unit. Thus only the identically zero polynomial remains. Comparing all coefficients and the two previous rows forces the commissioned six conditions as well as

\[
a_2=b_2=H_{3,u}=H_{3,w}=H_{2,z}=0.
\]

Smooth geometric generic fibre then forces \(g=H_{3,z}\ne0\). This is a genuine use of the hypothesis: otherwise the original fixed point would remain singular on every fibre.

On this stratum the actual divided equation is

\[
\widetilde N^2+tP(U,V)+t^2R(U,V)+O(t^3)=0,
\]

where

\[
P=64V^4+\alpha U^3+\beta U^2V+AU^2+BUV+CV^2,
\quad R(U,0)=dU^3-(g+lU)^2/4. \tag{R3}
\]

Main solved the actual nine affine-linear conditions on the 13+19 columns and extracted these restrictions symbolically. The allowed monomials of \(P\) and the axis identity for \(R\) were obtained before choosing their free coefficients. This independently checks the crucial absence of other cubic/quartic terms. The source's derivation is also sufficient: \(2bM\) has degree at least four, its axis restriction starts at degree five, \(G_2|_D\) has degree at most three with only \(U^3,U^2V\) possible in degree three, and the first normal derivative on the axis is \(g+lU\). Therefore the normal-square correction in (R3) must be included and its nonzero constant cannot be freely removed.

At a smooth point of \(P=0\), its value is a smooth tangential coordinate in an equation \(\widetilde N^2=tY\); the residue reduces to \(dt\wedge dT\wedge d\widetilde N\). At a reduced centre both \(t\) and \(\widetilde N\) vanish, which gives positive order. A critical point with a nonzero Hessian direction is covered by the two-normal estimate. Where \(P\ne0\), the odd leading order prevents a reduced prime. Hence a remaining point must have multiplicity at least three.

For a nonzero such point \((\lambda,\mu)\), restrict \(P\) to \((U,V)=s(\lambda,\mu)\). Its degree is at most four, it has a double zero at zero and a triple zero at one; it is consequently identically zero. The top coefficient is \(64\mu^4\), so \(\mu=0\), \(\lambda\ne0\). The remaining radial coefficients force \(\alpha=A=0\). The equations \(P_V=P_{UV}=0\) at that point force \(\beta=B=0\), and \(P_{VV}=0\) forces \(C=0\). This proves that the only nonzero multiplicity-three locus is the whole axis of the exact fourth power \(64V^4\). The argument remains valid after passing to an algebraic closure of any residue field.

At the origin with multiplicity at least three, a reduced prime has positive integer values on \(U,V\). The term \(tP\) then has value at least four, while \(t^2R\) has exact value two because \(R(0,0)=-g^2/4\ne0\). The split lifts have order \(k\); the three functions \(t,U,V\) vanish, so the wedge estimate gives \(k\ge2\). This closes the origin without examining a succession of arbitrary formal blowups.

## 9. Fourth-power axis: no residual triple root

Every remaining reduced prime on the fourth-power axis has finite \(V_1=V/t\) and \(N_1=\widetilde N/t\). The factors gained in the tangential differential and the denominator cancel. The residue remains

\[
\text{unit}\cdot t\,dt\wedge dU\wedge dV_1/N_1,
\]

and the entire central equation is

\[
N_1^2+dU^3-(g+lU)^2/4=0. \tag{R4}
\]

For \(d=0\), the polynomial has degree at most two and is not zero, because \(g\ne0\). For \(d\ne0\), Main and the author independently compute its discriminant as

\[
-dg^3(27dg+l^3)/16.
\]

At a repeated root necessarily \(l\ne0\) and \(d=-l^3/(27g)\), when the exact factorization is

\[
-(lU+3g)^2(4lU+3g)/(108g).
\]

Its two displayed roots are distinct since \(g\ne0\). Thus no triple root occurs. A simple root or nonzero \(N_1\) gives a smooth central chart. A double root gives a nondegenerate quadratic tangential direction together with \(N_1\); their unit coefficients yield the bound \(2v(t)-1>0\) at every deeper divisor. Nonconstant residues along the axis are included, because the finite coordinates and the central polynomial are valid over their function fields too.

Sections 7–9 establish the full exclusion for every \(c\in\mathbb C\) and every one of the 32 higher coefficients, whenever the original pencil has smooth integral geometric generic surface. The proof retains its exact specified \(G_1=0\), translated \(M_c\) and fixed hull. It is not an exclusion of arbitrary first jets or arbitrary moving hyperplanes.

## 10. Three actual primitive smooth-generic examples

The sharp order-eight coefficient table was checked above. The zero-curvature example is

\[
G_2=-Wf,\qquad G_3=Ws+(a+3x)^2.
\]

The quadratic belongs to the actual kernel because
\((a+3x)^2=a^2+6ax+12ay-3bf\) on the hull. Its divided quartic is exactly \(64V^4\), its axis polynomial is \(-(1-U)^2/4\), and \(g=1\). Main's direct original-equation Hensel calculation at \((\lambda,\mu,\nu)=(1,0,0)\) gives first nonzero original value \(405/2\) at weight seven. It therefore realizes the delicate double residual root but does not supply a reduced zero.

The author checks these two examples and the changed-first-jet example below by geometric smoothness of the entire \(t=1\) projective fibre over \(\mathbb F_{13}\). I read the complete implementation, including its boundary charts and actual differential rather than a sampled rational-point test. On \(b=1\), the hull has polynomial coordinates \(a,x,y\); reversing the seven coordinates supplies the \(s=1\) graph. In each graph a Gröbner basis of the polynomial and all three partial derivatives is the unit ideal. Thus all geometric points in those two open sets are smooth.

On the remaining set \(b=s=0,h\ne0\), put \(h=1,f=I,a=B\). The hull relations give

\[
x=I^3/2,\quad y=3I^2/4,\quad b=3BI-3I^5/4.
\]

Together with \(s\), these are local smooth coordinates, with inverse denominator \(6-Is\). The unit ideal generated by \(b,Q,Q_I,Q_B\) suffices to rule out every singular point on this locus: a singular point would in particular annihilate these two tangential derivatives, irrespective of its third derivative. The only remaining projective point is \(P_\infty\); the checker uses its true \(a=1\) coordinates and tests the value or \(h\)-derivative there. All denominators are units modulo 13.

The proper relative singular locus over the corresponding local integer ring is closed. A geometric singularity on the rational fibre would therefore specialize, after finite base extension if necessary, to one in the residue fibre. The latter is empty by these charts. This proves geometric smoothness in characteristic zero, and then smoothness of the geometric generic pencil by openness. The smooth quadric section is anticanonical in the Fano hull; adjunction and the anticanonical sequence give trivial canonical bundle and \(h^1(\mathcal O)=0\), so the surface is a K3. Its polarization has square ten. A nontrivial integral divisibility would require a square factor in ten, which is impossible. These are certificates of the local model's genuine input. They do not construct the conditional compact rank-two threefold.

## 11. Exact scope of the changed first jet

The source finally changes only \(G_1\) to \(2Ws\), returns to \(c=27/8\), and writes \(Z=z+t\). Main checked the resulting complete equation directly:

\[
Z^2+t\{m+tB-t^2b_z+Z(a_z+tb_z)\}^2
+t^2\{G_2(u,w,Z-t)-1\}+t^3G_3(u,w,Z-t),
\]

where

\[
B=243u+243u^2/2-36uw-8w^2-27u^3.
\]

The weight-two and weight-three rows impose the four stated independent affine equations. After those vanish, the whole weight-four polynomial is

\[
\tfrac12d^2G_2[(U,V,-1),(U,V,-1)]
+dG_3[(U,V,-1)]-G_{2,z}^2/4.
\]

Its \(V^2\) coefficient vanishes. Upon imposing the whole row, the actual next polynomial has fixed highest terms

\[
64V^4-3888UV^2+\alpha U^3+\beta U^2V+\text{terms of degree at most two}.
\]

The fixed mixed cubic comes from the square of \(-8V^2+243U\). The original \(G_2\) term has at most one \(V\) in its cubic part, the \(G_3\) contribution is at most quadratic at this order, and the true normal correction has degree at most two. Thus no unexamined higher coefficient can change \(-3888UV^2\) at this cut. The source does not yet assert that every other displayed coefficient is free; that is explicitly the next problem.

For its example set \(L=x+4ch\), \(A=a-12y-2cf-24cW\),

\[
G_2=s^2+W^2,\qquad G_3=Ws-59049f^2+AL.
\]

The actual kernel membership follows from vanishing of both factors of \(AL\) at the original marked point; the author also supplies its original-column expansion. At the translated cusp, \(A\) has spatial order at least two. Direct substitution gives the residual polynomial \(V^2(64V^2-3888U)\), which has a triple point at the origin.

On the original moving section \(u=w=0,z=-t\), the raw equation is exactly zero and its true original normal derivative is exactly \(-t^3\). Main checks these two identities before stationary completion. Since the quadratic normal coefficient is a unit, the next actual stationary value on that section is \(-t^6/4\). A triple point alone therefore does not give a zero: at a reduced prime through this point, the term from the triple residual has higher order than this nonzero next constant. The source's next-coefficient exclusion is correct for this example. Its derivative also proves primitivity for all finite nonzero fibres; the top and central sections are nonzero, and the complete modulo-13 certificate supplies smooth geometric generic K3.

The classification of all possible triple offsets of this changed system, their next stationary values, competitors and any surviving full original lattices remains unpaid in the exact I37 statement. This review neither uses nor anticipates the continuation's answer.

## 12. Reproducibility and verdict limits

The [author's frozen checker](../independent/round037_cusp.py) has SHA256 `28752cc7581d5e6b0a2a1fc96fceb11b8c46e2d13e3efbf7dfe1d3c954aac952`. The verified root replay gives 455 bytes, SHA256 `504bf6555e1b7d539078c47dc535bca93889b6129814757746716f2977352a3c`, exit zero and empty stderr. It includes exact original-column jets, both incoming velocities, the rank-sixteen sharp equations, stationary value through thirteen and the three projective smooth-fibre certificates.

Main's different implementation has 9,014 bytes and SHA256 `edf7d3b4cdb79c1e8e1f1ce4dc2d4a284c66d87f98665154c6176d3ea3fe6e75`. Its [complete output](../records/k3_moving_cusp_r37_root_complete_output.json) has 1,631 bytes and SHA256 `89ef048577f59dfb83dc71af141cad3691609a34d5a817b5ed1fef152db890d4`, exit zero and empty stderr. It reconstructs the actual 13+19 columns, symbolic translated identities, degenerate linear constraint space and allowed residual monomials, the actual axis normal correction and discriminant, the sharp coefficient table with a fresh coefficient-by-coefficient Hensel solve, the degenerate example, and the changed member through exactly the claimed cut. These computations support the explicit algebra. The contact-dimension proof, all-centre exhaustion, original-field lifting, primitive degree and proper specialization arguments have been supplied separately in this report.

All 83 ordered frozen references are unchanged. Historical raw I28 evidence remains byte-exact through its already specified archive transport; neither its terminal newlines nor the nested old references are edited. This report approves the frozen local candidate for that exact scope. It does not itself publish an altered theorem, establish a compact threefold or fourfold, remove any conditional original interface, prove an ordinary domain for arbitrary faithful real-labelled groups, or settle either unmarked finiteness statement. The full parent remains **OPEN**.
