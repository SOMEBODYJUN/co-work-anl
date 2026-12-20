# Finite-sensing velocity alignment as a complete H-profile application

This application uses a finite-range velocity-alignment model. Its certified physical requirement is preservation of a connected communication graph and bounded position drift. The model does not by itself prescribe a rigid shape, so the application is described as connectivity-safe formation motion rather than shape stabilization.

## Model and implicit step

Let (P_0subset(mathbb R^d)^N) be the mean-zero velocity space. For a finite sensing graph, let (L(q)) be the weighted graph Laplacian, with continuous nonnegative edge weights that vanish outside sensing radius (R_s). On (P_0), (L(q)succeq0). Consider

\[
 F(q,p)=(-p,L(q)p).
\]

For an input (x=(a,b)) and step (h>0), a proximal root (y=(q,p)) solves

\[
 x=y+hF(y),
 \qquad
 q=a+hp,
 \qquad
 b=(I+hL(q))p.
\]

The proximal-equation residual is zero for every exact root. The physical velocity residual is (|F(y)|^2=|p|^2+|L(q)p|^2), so the two notions must be kept separate.

## Connected-root theorem

Fix a work ball (B_R(a_0)). Assume the initial communication skeleton remains connected in this ball and

\[
 L(q)|_{P_0}succeq gI\qquad(q\in B_R(a_0)),
 \qquad |b_0|<gR.
\]

Then every proximal input generated from the work-ball root has a root in the ball satisfying

\[
 |p_{k+1}|\le(1+hg)^{-1}|b_k\|,
 \qquad
 |q_{k+1}-a_k|\le \frac{h}{1+hg}|b_k\|,
\]

and the cumulative position drift obeys

\[
 \sum_{j\ge k}|q_{j+1}-q_j\|le \frac{|b_k|}{g}.
\]

The invariant (g|q_k-a_0|+|b_k|le|b_0|) keeps the selected root inside the work ball. A Brouwer argument gives existence. If the Laplacian is Lipschitz on the ball and the corresponding Picard constant is below one, the work-ball root is unique and is computed by

\[
 p^{(r+1)}=(I+hL(a+hp^{(r)}))^{-1}b.
\]

## Disconnected exact roots

Suppose (b) has distinct velocity classes. For a sufficiently large (h), the point

\[
 q_{\rm det}=a+hb,
 \qquad p_{\rm det}=b
\]

places different velocity classes outside the sensing radius. Then (L(q_{\rm det})b=0), so ((q_{\rm det},p_{\rm det})) is another exact root of the same proximal equation. Its proximal solve residual is zero, but (p_k=b) does not decay and the communication graph remains split. The work-ball test rejects this root because (q_{\rm det}
otin B_R(a_0)).

Thus the same implicit equation and the same input can have a connected decaying root and a disconnected nondecaying root. A scalar proximal-equation residual cannot distinguish them.

## Exact H-profile interpretation

Take the zero set (S=P\times\{0\}). For a graph edge (y=(q,p)), (v=F(y)=(-p,L(q)p)), the distance profile is

\[
 q_y(\tau)=
 \frac{\|p+\tau L(q)p\|^2}
      {\|p\|^2+\|L(q)p\|^2},
 \qquad
 H_y(\tau)=q_y(\tau)-\tau^2.
\]

The curvature and surplus are explicit,

\[
 -\frac12H_y''(\tau)=
 \frac{\|p\|^2}{\|p\|^2+\|L(q)p\|^2},
 \qquad
 \|v\|^2D_y=h^2\|p\|^2
 =\|P_Sx-P_Sy\|^2.
\]

The surplus is exactly the squared physical position displacement in one implicit step. The H-profile therefore certifies both normal velocity contraction and tangential position drift. The work-ball uses the resulting tail bound to preserve the connected branch.

## Implementable acceptance rule

At each step, an inner solver returns (p^{(r)}) and (q=a+hp^{(r)}). Accept only if

\[
 q\in B_R(a_0),
 \qquad \operatorname{graph}(q)\text{ is connected},
\]

and

\[
 \|(I+hL(q))p^{(r)}-b\|
 \le \theta hg\|p^{(r)}\|,
 \qquad 0\le\theta<1.
\]

The accepted root has the same estimates with (g) replaced by (g_{\rm eff}=(1-\theta)g). The rule is a branch certificate, not a heuristic preference for a favorable root.

## Deterministic replay

The supplied replay script uses one path, one ring, and two grids. It constructs the same initial state and step size for a connected Picard root and a detached exact root.

| skeleton | (h/h_{\rm coarse}) | detached components | detached proximal residual | accepted residual | first solves | drift/budget |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| path 16 | 5.28 | 16 | (0) | (1.04\times10^{-11}) | 2 | 2.5% |
| ring 32 | 7.38 | 32 | (0) | (8.26\times10^{-13}) | 2 | 0.3% |
| grid 64 | 10.56 | 8 | (0) | (4.97\times10^{-16}) | 2 | 5.2% |
| grid 144 | 15.84 | 12 | (0) | (3.71\times10^{-12}) | 1 | 3.4% |

The replay is a deterministic discrete-model validation. Hardware sensing noise, continuous-time integration error, and communication packet loss require separate experiments.
