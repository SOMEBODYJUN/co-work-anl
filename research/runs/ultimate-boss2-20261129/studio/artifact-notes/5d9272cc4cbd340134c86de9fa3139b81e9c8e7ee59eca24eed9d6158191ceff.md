# Both two-shallow, one-triangle vertices have geometric certificates

Independent R009, original-author candidate. On the smooth absolute banana model of independent shallow_classification_009.md, suppose \(x_1,x_2\) are shallow holes and \(\rho_3^2=2/3\). There are two inequivalent configurations. At the six-triple configuration \(\mathcal L_x\) is nonnegative on the entire closed movable cone. At the nine-triple configuration it is nonnegative on the entire pseudoeffective cone. The earlier coefficient-independent Hodge margin equals \(-2/27\) in each case. These conclusions are unconditional on both the very general nodal and explicit symmetric nodal surfaces. They transport to other triangular slots by the actual triangular symmetries and to all lattice label realizations by the constructions below.

Use the nine-coordinate lattice of the companion classification. Coordinates of centers and labels in the finite tables below are in ninths. Write \(F\) for the old fiber on the threefold and \(F_Y\) for the old elliptic fiber on its surface. For every level \(G_{v_i,s}\), the vertex functional takes the value \(q(x_i-s)-\rho_i^2/2\), with \(q(u)=|u|^2/2\), and \(\mathcal L_x(F)=1\). These three families and \(F\) span the full twenty-dimensional space. For a shallow slot write \(L_i=3H_{x_i}\) for its actual plane line class on \(Y\); it contracts the nine sections labelled by \(T_i\). For arbitrary section labels its intersection is \(3[q(t-x_i)-\rho_i^2/2]\). For either configuration the third three labels form a triangle centered at \(x_3\): its radius \(\sqrt{2/3}\) already equals the circumradius of three points at mutual distance \(\sqrt2\). Thus
\[
 M=3H_{x_3}=F_Y+\sum_{c\in T_3}S_c.
\]
This is nef of square three. It is the pullback of the anticanonical class on the surface obtained by contracting these three disjoint sections. The equality follows directly from the section formula \(S_c=O+c+q(c)F_Y\) and the centroid. We use \(L_1,L_2,M\) also for the pullbacks under their respective regular projections when specified.

## Six incidence triples

Take \(9x_1=(-8,1^8)\) and \(9x_2=(-7,-1,-1,-1,2,2,2,2,2)\), the (2,603) representative. For \(t\in T_i\) fix the surface \(G_{v_i,t}\cong Y\). In another slot \(j\in\{1,2\}\), take the class of a general line through the marked plane point \(b\in T_j\), pulled back to this surface. Its strict transform is a free conic pencil \(L_j-S_b\), of old fiber degree two. Let \(\mathcal R\) be intersection with half its curve. Every such functional is nonnegative on the closed movable cone: an actual movable divisor has an effective or zero restriction to this level surface by avoiding it as a fixed component; intersect there with the free pencil and pass to sums and limits.

For the fixed slot let \(y_i=t\); for the second selected slot let \(y_j=(3x_j-b)/2\); complete the three centers by \(y_1+y_2=y_3\). In either free slot the curve is a normalized nef conic with center \(y_m\) (the other free slot is obtained by actual section translation and possible inversion). Since \(\rho(y_j)^2=1\), direct intersection with any \(G_{v_m,s}\) gives \(q(y_m-s)-1\) for \(m=i\), and \(q(y_m-s)-1/2\) in the other two slots. For an independent check of the radius, \((L_j-S_b)/2\) is nef isotropic, of elliptic degree one, has a null section, and its lattice center is \((3x_j-b)/2\); the surface section formula gives the same value and radius. Each \(\mathcal R(F)=1\).

Permute the six positions having residue \(2\bmod9\) in \(9x_2\), and separately the other three. For any such permutation \(\sigma\), in slot \(m\) use the affine isometry \(w\mapsto x_m+\sigma(w-x_m)\). Its shift belongs to \(\Lambda\) for \(m=1,2\) by their displayed residues and for \(m=3\) by addition. This generates actual new labels \(t,b\) and hence actual conic pencils. It requires no automorphism of \(Y\) inducing \(\sigma\). Average a test over these permutations. Its two vector first-moment errors are determined by the block sums \(e_s=\sum_{k\text{ in the six-block}}9(y_s-x_s)_k\), \(s=1,2\), since each orbit average is constant on the blocks and has total coordinate sum zero. Its three constant errors about the specified centers are
\[
 c_m=\tfrac12\bigl(|y_m-x_m|^2+\rho_m^2-(2\,\mathbf 1_{m=i}+\mathbf 1_{m\ne i})\bigr).
\]
For \(u=(-9,0^7,9),\ v=(-9,0,0,9,0^5),\ w=(-15,-6,3^7)\), use the following four tests. The exact replay checks the nearest labels and all entries by integer dot products.

| Fixed \(i\) | Free \(j\) | \(9t\) | \(9b\) | Weight | \((c_1,c_2,c_3)\) | \((e_1,e_2)\) |
|---:|---:|---|---|---:|---|---|
| 1 | 2 | \(u\) | \(u\) | 4/9 | \((-1/9,1/18,0)\) | \((3,3/2)\) |
| 1 | 2 | \(v\) | \(u\) | 1/9 | \((-1/9,1/18,1/3)\) | \((-6,3/2)\) |
| 2 | 1 | \(u\) | \(u\) | 1/3 | \((1/18,-1/9,0)\) | \((-3/2,-3)\) |
| 3 | 2 | \(w\) | \(u\) | 1/9 | \((7/18,1/18,-1/3)\) | \((-3/2,3/2)\) |

The weighted sums of both first moments and all three constant errors vanish. Expanding \(q(y_m-s)\) about \(x_m\) now gives exactly \(\mathcal L_x(G_{v_m,s})\) at every label. The weighted sum on \(F\) is one. Therefore the specified sum of averaged actual moving-on-surface curve functionals is exactly \(\mathcal L_x\) everywhere. This proves the assertion on closed movability.

## Nine incidence triples

Take \(9x_1=(-8,1^8)\), \(9x_2=(-4,-4,-1,-1,-1,2,2,2,5)\), the (2,333) representative. Write \(U_i=\sum_{t\in T_i}G_{v_i,t}\). In this section the symbols \(U_i\) are actual divisors. Consider
\[
 D=U_1+U_2+2U_3=3p_1^*L_1+3p_2^*L_2+2p_3^*M-4F.
\]
For the first two slots the threefold identity comes from \(\sum_{t\in T_i}S_t=3L_i-F_Y\); for the third use the displayed formula for \(M\). On an old section pair with slot labels \(s_1+s_2=s_3\), the three surface degrees are \(d_1=L_1S_{s_1}, d_2=L_2S_{s_2}, d_3=MS_{s_3}\). They are nonnegative integers and \(D\)-degree is \(3d_1+3d_2+2d_3-4\). Negative degree requires two nearest slots. There are exactly 54 such curves:

| \((d_1,d_2,d_3)\) | Count | \(D\)-degree |
|---|---:|---:|
| (0,0,0) | 9 | −4 |
| (0,0,1) | 27 | −2 |
| (1,0,0), (0,1,0) | 9 each | −1 |

These numbers and the following incidences have an exact finite proof. Use `nine_curve` in surface_certificates_009.py: for each pair of nearest slots determine the third label and compute \(d_m=3(|s_m-x_m|^2-\rho_m^2)/2\). For every two different negative section triples the script exhibits a slot of squared label distance two, so the curves are disjoint. Their normals are \(\mathcal O(-1)^2\) in the smooth threefold. For a fixed first or second slot there are five centers contained in that level and two others meeting it transversely once. For a third-slot level nine are contained and all others miss it. Transversality of a noncontained center follows from the surface intersection number one for the two old sections in that slot; the row map is smooth along section pairs in the relative smooth group. These facts, including the locations of the two transverse points, are checked separately for every label in the script.

Blow up all 54 disjoint section curves on the actual smooth projective \(R\), writing \(\pi:V\to R\), \(E_s\) for its exceptional quadrics, and \(e_s<0\) for the old \(D\)-degree. On \(V\) put
\[
                         G=\pi^*D+\sum_s e_s E_s .
\]
This has an effective representative. The old divisor has multiplicities \(4,2,3\) along the three successive rows of the table, namely the sums of its coefficients on supports containing the generic point of each center. Subtraction leaves coefficients \(0,0,2\) on the corresponding exceptionals. On every exceptional quadric \(G\) is pulled back from the other ruling with positive degree \(-e_s\), by \(E_s|_{E_s}=\mathcal O(-1,-1)\) and the old degree \(e_s\). Its square there is zero.

We compute the restrictions to the remaining supports of this representative. On a level \(S\) in the first slot, take the plane class \(L=L_2\) of the varying second slot. Write \(E_b\), \(b\in T_2\), for its nine plane basepoint sections. The translated pullback of \(M\) is \(M'=6L-\sum m_b E_b\), with \(m_b=MS_{a+b}\) for the fixed \(a\in T_1\). The degree six and multiplicities \((3,3,2,2,2,1,1,1,0)\) follow from the displayed label degrees and \(M' F_Y=3\), equivalently \(3(LM')=3+\sum m_b\). Denote the two triple entries by \(A,B'\). The old restriction is \(3L+2M'-4F_Y\). Of the five contained centers, the zero entry is an exceptional of degree \(-4\), and the three single entries are exceptionals of degree \(-2\). The last is the strict line \(AB'\) of degree \(-1\): it is an old section of \(L\)-degree one and \(M'\)-degree \(6-3-3=0\). These are all five by the count. Blowing up a Cartier curve in this support leaves the surface itself unchanged, and the correction \(e_s E_s\) restricts there to \(e_s\) times its old curve. After these five corrections the class is \(2L-E_A-E_{B'}\).

The two transverse centers blow up two further points on this surface. They are respectively on \(E_A,E_{B'}\), by the degree and intersection check of `nine_curve`. They avoid the strict line \(AB'\), since its negative section curve is disjoint from those two centers. Hence the final restriction to the strict transform of \(S\) is the pencil of plane conics through \(A,B'\) satisfying one specified tangent at each point, neither being the joining line. This pencil is free after these four point conditions. Explicitly, the doubled joining line and the union of the two specified tangent lines are conics in the pencil. Their intersections are supported at \(A,B'\), of length two at each. Blowing up the two centers and their specified infinitely-near points eliminates their base intersection; in divisor classes the corrected effective transforms have square zero and share no component. The other seven ordinary blowups are pullbacks of this free pencil. Thus the restriction is nef of square zero. The same proof works on every second-slot level by exchange, or by its separately checked incidence data.

On a third-slot level take \(L=L_1\) and let \(L'\) be the translated second plane line class. It has degree four against \(L\), with multiplicities \((2,2,2,1,1,1,0,0,0)\), using \(d_2\) at the nine first-slot labels and the same elliptic-degree calculation. The uncorrected restriction is \(3L+3L'-4F_Y\). The nine contained centers are the three zero-entry exceptionals of degree \(-4\), the three single-entry exceptionals of degree \(-1\), and the three strict joining lines of pairs of double entries, also of degree \(-1\) since their \(L'\)-degree is \(4-2-2=0\). There are no transverse centers. Subtracting these nine contributions leaves the zero divisor class. This proves all support restrictions nef. A curve outside the chosen effective support has nonnegative degree against it; hence \(G\) is nef on the smooth projective blowup. No existence, projectivity or completeness claim for a simultaneous opposite small resolution is needed.

For every one of the 21 support divisors \(S\), \(G^2\pi^*S=0\) by the restriction calculations on its strict transform and \(G^2E_s=0\). The 21 level vectors span the nineteen-dimensional kernel of \(\mathcal L_x\): the first two simplices alone span the two eight-dimensional label spaces by differences, and one row matrix in each of the three colors completes the count. The old generic matrix of \(D\) is \(\left(\begin{smallmatrix}15&6\\6&15\end{smallmatrix}\right)\). An old fiber meets each center in degree one. Using the ordinary blowup intersection formula gives
\[
          G^2\pi^*F=2(15^2-6^2)-9\cdot16-27\cdot4-18=108.
\]
Since \(\mathcal L_x(F)=1\), this proves for **every** real divisor class \(H\) on \(R\)
\[
                     \mathcal L_x(H)=G^2\pi^*H/108.
\]
A product of a nef class with itself is nonnegative on effective divisors of the smooth projective blowup, also on their limits by continuity. This proves the asserted pseudoeffective inequality at the nine-triple location. It does not depend on a vanishing theorem or on a conjectural generic fibration after further flops.

Together with the positive Hodge margins in shallow_classification_009.md, the old chord for the diagonal, and the extended R008 actual repair for the independent triple of genuine shallow vertices, these results give geometric information at all seven types with two actual shallow slots. For the independent triple the supplied repair covers the specified full-dimensional neighborhoods and sectors; it does not identify every orbit minimum for which that vertex fails. No finite cover of the full movable target or unmarked finiteness follows.
