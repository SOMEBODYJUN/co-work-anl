# The modular parameter of the actual reflected pencil

Independent R018, original-author manuscript. Work over a point, with zero boundary, on the R016 member. Write \(C_0=X^3+Y^3-XYZ\) and \(p(v)=[v^2:v:v^3+1]\). The nine base parameters, in order and grouped by the three conic-plane markings, are
\[
 (-1/4,-2,1/2),\qquad (-4/3,2,-1/2),\qquad (3,-4/5,5/4).
\]
Use the R016 second cubic \(C_1\) whose \(X^3\)-coefficient is zero and whose restriction along \(p(v)\) is the monic polynomial with these nine roots. The old elliptic surface \(Y\) comes from the pencil \(C_0+zC_1\), with zero section above \(p(2)\). The threefold \(R\) is the diagonal small resolution of \(Y\times_{\mathbb P^1}Y\). Its three ordered points on the old cubic satisfy the chord relation of R016. The sum \(P_x\) of its 27 marked prime surfaces is \(3L_x\). Write \(F\) for the original fiber and \(H_x=4L_x-F\). Write \(s=U_0/U_1\) using the ordered primitive quartic coefficient vectors stored in chord_pencil_certificate_016.json. Superscripts indicating small models are suppressed on strict transforms.

Let \(M\) be the mark where the first point \(q_1\) is the old base section above \(p(-4/3)\). This is one of the six unaltered exceptional sections for the first plane marking. On the opposite model \(M\) is a smooth degree-two del Pezzo surface. The actual pencil of \(H_x\) cuts out a smooth generic elliptic curve \(C_H\) on it over \(K=\mathbb C(s)\), by independent R017. Let \(E/\mathbb C(z)\) be the original generic elliptic curve. There is a specified projectivity
\[
 \gamma(s)=\frac{as+b}{cs+d},\qquad
 \begin{pmatrix}a&b\\c&d\end{pmatrix}=
 \begin{pmatrix}
 -1823449249806785822594447313711862520&
 4723721843419234564279513274012214760\\
 -25560470702756073554565535035685148421&
 51102280769932027081529588881505851103
 \end{pmatrix}
\]
such that \(C_H\simeq_K\gamma^*E\), on taking one of the degree-one marked intersection points as origin on \(C_H\). The computed Jacobian isomorphism is already defined over \(\mathbb Q(s)\). The old \(j\)-map has trivial projective deck group by R016, so \(\gamma\) is the unique base projectivity for this \(j\)-comparison. This identifies the actual reflected pencil on one support. The companion constructs a threefold map from the resulting elliptic curve identification.

## Intrinsic quadric coordinates

On the dense open of \(M\) take the chord \([u:v:1]\) and the second root \(r=X(q_2)/Y(q_2)\) as independent parameters. Set \(x=-4/3,\ h=(x^3+1)/x,\ v=-ux-h\). In the chart \(Y=1\), take \(q_2=[r:1:-ur-v]\). Its original base is
\[
 z=-C_0(q_2)/C_1(q_2).
\]
For the binary cubic \((C_0+zC_1)(X,Y,-uX-vY)=a_0X^3+a_1X^2Y+a_2XY^2+a_3Y^3\), the remaining ordered root is \(t=-a_1/a_0-x-r\). Thus \(q_3=[t:1:-ut-v]\). All these operations take place at simple distinct roots in a dense open of the actual marked surface. The rational expression \(U_0/U_1\) is evaluated using the nine R016 numerator sections and both exact quartics. Their common denominator cancels. The old generic curve here is the original cubic, since \(q_2\) ranges over it.

Independent R015, marked_pencil_overlaps_015.md §“The two ruling pencils on one support”, identifies the two ruling coordinates of the supporting quadric \(U\). They are projections from a distinguished marked point in each of the second and third conic planes, read respectively at \(q_2,q_3\). In either plane the nine candidates are its six old basepoints outside its conic triple and its three contracted joining lines. To compute the plane map, let \(\ell_i\) be the joining line of the two triple points other than \(i\) in the cyclic order, taking a cross product of their displayed \([r:1:(r^3+1)/r]\) coordinates. Its plane coordinates are \((\ell_1\ell_2,\ell_2\ell_0,\ell_0\ell_1)\). The plane image of an outside basepoint is computed by this expression. The joining line opposite triple point \(i\) has image the \(i\)-th coordinate vertex. For projection from a center \(m\), take the first nonzero coordinate \(m_h\) and the two linear forms \(m_h w_i-m_iw_h\) for \(i\ne h\), in increasing index order.

Both the old pencil on the first-model mark and the reflected pencil on the opposite mark are given by pairs of \((2,2)\) forms in the correct two rulings. Indeed the two surface models are six-point blowups of \(U\). On the first model the strict old pencil is anticanonical, by blowing down its two disjoint old sections. On the opposite model \(H_x|_M=-K_M\), with restriction rank two. Both anticanonical classes push to \(\mathcal O_U(2,2)\). Neither pencil has a fixed curve on its surface model. Any common curve of the pushed-down pair on the quadric would lift to a fixed curve there, so the general biquadratic is the image of the actual general member. Their rational functions agree on the common marked open with the two functions just evaluated in \((u,r)\). These claims use the actual pencil on the opposite model and do not assume any equality with a pencil transported by an individual quadric automorphism.

Here is a finite exact method to select the two rulings. Enumerate the nine candidates in each plane, first the six outside-triple points in their original order, then the three joining-line vertices in triple order. Use zero-based indices. For a candidate pair \((b_0,c_0)\) form \(U=(U_0',U_1'), V=(V_0',V_1')\) by projection and write
\[
 m_{ij}=(U_0')^i(U_1')^{2-i}(V_0')^j(V_1')^{2-j},\qquad 0\le i,j\le2 .
\]
At a value \([w_0:w_1]\) a pair of biquadratics \(A,B\) with \(w_0/w_1=A/B\) satisfies the homogeneous equation with coefficient row \((w_1 m_{ij},-w_0m_{ij})\), where \(i\) is the outer index. For each candidate use both pencils separately at 42 fixed-seed points over \(\mathbb F_{1009}\). Every candidate other than \((6,3)\) gives full rank 18 for at least one pencil. For \((6,3)\) the two ranks are 17. The roots, base parameters and projected coordinates have rational lifts supplied by the preceding formulas, with all divisions units. The pivot choices for projection agree in characteristic zero and modulo 1009. Finite rows with a zero ruling vector contribute no rank. The genuine pair has rank at most 17 over \(\mathbb Q\) for both pencils by the two surface models, so the full-rank minors exclude all other choices. Thus the selected points are the second-plane vertex opposite the first point of its triple and the third-plane image of \(p(-4/3)\).

## The exact biquadratics and a polynomial identity check

Using the selected rulings, solve for the two pairs over \(\mathbb Q\) on rational points of \(M\). For each pencil a 17-row independent minor modulo 1009 chooses the rows. Integer nullspace computation gives a one-dimensional kernel and its primitive generator. Both full 18-integer coefficient vectors, ordered \(A\) then \(B\), appear in reflected_mark_invariants_018.out. The maximum coefficient lengths are 43 and 166 bits. The \((2,2)\)-system on the respective six-point blowups ensures existence of the correct pair in these kernels.

The replay also verifies directly that both displayed rational functions are identical to the original chord formulas, independently of interpolation on a chosen 17-row minor. The following conservative bidegrees refer to \((u,r)\). Write \(z=Z/D\) with \(Z=-C_0(q_2)\) and \(D=C_1(q_2)\), both of bidegree at most \((3,3)\). After clearing \(D\), every binary cubic coefficient has bidegree at most \((6,3)\). The third root has a presentation with numerator of bidegree at most \((6,4)\) and denominator at most \((6,3)\), so its three projective plane coordinates have bidegree at most \((7,4)\). The two plane Cremona maps and the linear projections give ruling coordinates of bidegrees at most \((2,2)\) and \((14,8)\), respectively. Consequently the pullback of any \((2,2)\) form has bidegree at most \((32,20)\) after these projective clearings.

For the nine linear numerators of R016, the two covariants use only the first root \(x\) and the second root \(r\). After multiplication by \(D\) their coefficients have bidegree at most \((6,5)\). The multiplying vector coefficients have degree at most five in \(u\), since \(v\) is affine in \(u\). The two scalar sextic terms use \(D,Z\). Thus all nine section evaluations after this clearing have bidegree at most \((11,5)\). Their two quartics have bidegree at most \((44,20)\). The cross-multiplied reflected identity has bidegree at most \((76,40)\), and the old one at most \((35,23)\). At each of 77 distinct integer values of \(u\) the replay verifies both equalities at 41 distinct rational \(r\) with valid denominators and nonzero projective inputs. One-variable polynomial uniqueness, first in \(r\) and then in \(u\), proves both identities over \(\mathbb Q\). Rational row normalizations in the code scale the two values by the same nonzero factor. Neither modular coincidence of critical values nor a count of sampled smooth fibers provides the identity.

## An isomorphism of Jacobians with its scale

For either recovered vector \(A,B\), use the generic equation \(A-wB=0\), where \(w=z\) or \(s\). Regard it as quadratic in the second ruling. Writing \(a(U)(V_0')^2+b(U)V_0'V_1'+c(U)(V_1')^2\), projection to the first ruling gives the binary quartic \(b(U)^2-4a(U)c(U)\). Indeed \(2a(U)V_0'/V_1'+b(U)\) is a square root on the generic member. The two \((2,2)\) pairs on the quadric have integral generic elliptic members, birational to the smooth genus-one members on the marked surface models. The quartic invariants are
\[
 I=12ae-3bd+c^2,\qquad J=72ace+9bcd-27ad^2-27b^2e-2c^3,
\]
in descending quartic coefficient order \(a,b,c,d,e\). If \(D_0=4I^3-J^2\), the normalized modular function \(j/1728=4I^3/D_0\). The Jacobian invariants in the same scaling in both cases are \(c_4=16I,\ c_6=32J\). Fisher's formula applies over the perfect characteristic-zero function fields here and to binary quartics with nonzero discriminant. [Fisher, *The invariants of a genus one curve*, author's 9 October 2006 manuscript, Theorem 4.4(iii) and §7.1](https://www.dpmms.cam.ac.uk/~taf1000/papers/g1inv.pdf)

For reproducibility one way to recover \(\gamma\) uses the degree-eight critical polynomial \(2IJ'-3I'J\) with its eight distinct ordinary critical values. In each degree-eight quotient algebra, \(1,j/1728,\ldots,(j/1728)^7\) give the evaluation matrix. Solve on the old side for its old base coordinate in this basis and apply those eight coefficients on the new side. For its value \(w\) in the new algebra take the nullspace on \(s,1,-sw,-w\). The exact rational solution gives the displayed four entries. Its determinant is nonzero. The replay verifies the homogeneous degree-24 cross-product identity of modular maps in \(\mathbb Q[s]\) at every coefficient. The algebraic verification which also determines the twist is
\[
 \begin{split}
 I_H(s)&=\lambda^4(cs+d)^4 I_{\rm old}(\gamma(s)),\\
 J_H(s)&=\lambda^6(cs+d)^6 J_{\rm old}(\gamma(s)),\qquad
 \lambda=\frac{1519}{520}.
 \end{split}
\]
These are identities of entire polynomials over \(\mathbb Q\), verified separately in degrees four and six. On a Weierstrass equation for the old Jacobian after base change, scaling \(X,Y\) by \([\lambda(cs+d)]^2,[\lambda(cs+d)]^3\), respectively, gives the new Jacobian. This proves the asserted isomorphism over \(\mathbb Q(s)\) without resolving a choice of quadratic twist from \(j\) alone. The chosen mark on the geometric generic reflected abelian surface meets other marks with intersection degree one by R015 and R017. A length-one intersection defined over \(K\) supplies a \(K\)-point. Consequently its smooth generic genus-one curve over \(K\) identifies with its Jacobian. The old marked pencil already has its section. This proves the claim over \(K\) for the curves themselves.

The calculation concerns one specified support of one specified R016 marking. Transport of all 27 marked curves, the polarized generic abelian surface, and the marked threefold contractions follow in realized_changed_pencil_018.md by a separate geometric argument.
