# Finite-sensing formation control as a branch-selection application

This chapter instantiates the distance-profile theory in a finite-sensing formation model. The application target is branch certification. The controller must preserve a connected communication skeleton and control the final pose along a nonisolated formation manifold. A proximal residual alone cannot distinguish a connected desired formation from a disconnected zero branch created by finite sensing.

## Model

Let \(q=(q_1,\ldots,q_N)\in(\mathbb R^d)^N\) be agent positions and \(p\in(\mathbb R^d)^N\) velocities. Fix a connected sensing graph \(G_0=(V,E)\) and a sensing radius \(\rho\). To keep a fixed body-frame orientation, use relative-vector potentials
\[
 V_\rho(q)=\sum_{(i,j)\in E}\psi_{ij}(q_i-q_j),
\]
where each \(\psi_{ij}\in C^2\) has a strict local minimum at the desired edge vector \(d_{ij}\), equals zero outside \(\|z\|\ge\rho\), and satisfies \(\nabla\psi_{ij}(d_{ij})=0\). A radial distance potential is also admissible. In that case \(S_{\rm conn}\) is replaced by its local translation-rotation orbit and the proof is read in quotient coordinates.

Let \(A=\Gamma+K\), with \(\Gamma=\Gamma^{\mathsf T}\succeq\gamma I\) and \(K^{\mathsf T}=-K\). Define
\[
 F(q,p)=\bigl(-p,\nabla V_\rho(q)+Ap\bigr).
\]
For a target formation \(q_\star\) satisfying \(q_{\star,i}-q_{\star,j}=d_{ij}\), the desired connected zero manifold is
\[
 S_{\rm conn}=\{(q_\star+\mathbf 1_N\otimes c,0):c\in\mathbb R^d\}.
\]
Its non-isolated direction is global translation.

The finite-sensing model also contains erroneous zero branches. If every edge in \(E\) lies outside the sensing radius and \(p=0\), then \(\nabla V_\rho(q)=0\). Hence
\[
 S_{\rm disc}\subset \operatorname{zer}F,
 \qquad S_{\rm disc}\cap S_{\rm conn}=\varnothing
\]
for separated configurations. These are physically invalid for a connected formation, even though their true operator residual is zero.

## Complete proximal coverage

For \(x=(a,b)\), eliminate \(q_y\) from \(a=q_y-hp_y\). A proximal root is equivalent to a solution of
\[
 \Psi_a(p)=b,
 \qquad
 \Psi_a(p)=(I+hA)p+h\nabla V_\rho(a+hp).
\]
Because the sensing graph is finite and each \(\nabla\psi_{ij}\) has compact support, \(\nabla V_\rho\) is bounded. The matrix \(I+hA\) is invertible because
\[
 z^{\mathsf T}(I+hA)z=\|z\|^2+h z^{\mathsf T}\Gamma z>0
\]
for \(z\ne0\). Therefore \(\Psi_a\) is a bounded perturbation of an invertible linear map and is proper with degree one at infinity. Every input \(x\) has at least one proximal root. This is the full-fiber coverage statement.

On a work tube \(\mathcal W\) around \(S_{\rm conn}\), assume the quotient Hessian satisfies
\[
 \Pi\nabla^2V_\rho(q)\Pi\succeq\mu\Pi,
 \qquad q\in\mathcal W,
\]
where \(\Pi\) removes the translation mode. If the local Lipschitz bound \(L_{\mathcal W}\) obeys
\[
 h^2\|(I+hA)^{-1}\|L_{\mathcal W}<1,
\]
Picard iteration for \(\Psi_a(p)=b\) is a contraction on the work tube. The proximal root in \(\mathcal W\) is then unique. Other roots may exist outside \(\mathcal W\), and the application keeps them in the complete-fiber quantifier.

## Distance profile and physical meaning of the surplus

For a graph edge \(y=(q,p)\), set \(v=F(y)=(-p,g)\), where \(g=\nabla V_\rho(q)+Ap\). Relative to \(S_{\rm conn}\),
\[
 q_y(\tau)=\frac{\operatorname{dist}(y+\tau v,S_{\rm conn})^2}{\|v\|^2},
 \qquad H_y(\tau)=q_y(\tau)-\tau^2.
\]
The exact profile identity gives
\[
 t^2-a^2=s^2+h\|v\|^2H'_{y,-}(h)+\|v\|^2D_y,
\]
with
\[
 D_y=H_y(h)-hH'_{y,-}(h)-H_y(0)\ge0.
\]
Since \(S_{\rm conn}\) is affine, \(P_{S_{\rm conn}}\) is explicit. The projection-drift estimate becomes
\[
 \|P_{S_{\rm conn}}x-P_{S_{\rm conn}}y\|^2
 \le \|v\|^2D_y.
\]
The left side is the squared change of the formation pose anchor. It measures centroid or global-pose drift while the normal distance measures formation-shape and velocity error. Thus \(D_y\) is a physical motion budget.

## Connected-branch certificate

Choose \(R>0\) so every configuration in the work tube satisfies
\[
 \max_{(i,j)\in E}\|q_i-q_j\|\le\rho-\eta
\]
for some \(\eta>0\). For a target with maximum edge length \(\ell_{\max}\), it is enough to choose \(R\) so that \(\ell_{\max}+2R<\rho\). Every root in \(\mathcal W\) retains the original connected sensing graph.

At each step, the solver accepts a root \(y^k\) only when
\[
 \|x^k-y^k-hF(y^k)\|\le\varepsilon_k,
 \qquad y^k\in\mathcal W,
\]
and the profile certificate gives \(\rho_k<1\). The accepted root then satisfies
\[
 d_{S_{\rm conn}}(x^{k+1})
 \le \rho_k d_{S_{\rm conn}}(x^k)+O(\varepsilon_k).
\]
The same profile supplies the pose-drift budget
\[
 \|P_{S_{\rm conn}}x^{k+1}-P_{S_{\rm conn}}x^k\|
 \le \|v^k\|\sqrt{D_{y^k}}+O(\varepsilon_k).
\]
If the cumulative right-hand side is smaller than the work-tube margin, every accepted root remains in the connected branch. A root in \(S_{\rm disc}\) can have zero true residual but fails the work-tube and connected-edge checks, so it is rejected. The certificate separates physical branch correctness from algebraic solvability.

## Explicit four-agent witness

Take \(N=4\), \(d=2\), and the cycle graph with target
\[
 q_\star=((0,0),(1,0),(1,1),(0,1)).
\]
Choose \(\rho=1.5\), and \(C^2\) finite-range relative-vector potentials with strict local minima at the four target edge vectors and zero gradient for \(\|z\|\ge1.5\). The translated square family belongs to \(S_{\rm conn}\). The configuration
\[
 q_{\rm disc}=((0,0),(1,0),(10,0),(11,0)),
 \qquad p=0
\]
has all inter-cluster edges outside the sensing radius. The active within-cluster edges are at their target vectors, so \(\nabla V_\rho(q_{\rm disc})=0\). It is therefore a true zero of \(F\), while it is disconnected and outside any work tube around the target square.

The experiment uses the same implicit equation for both branches. A residual-only solver accepts both with residual zero. The profile/work-tube solver accepts only the connected root and records the cumulative pose-drift budget. The reported quantities are connected-component count, true proximal residual, \(d_{S_{\rm conn}}\), cumulative anchor drift, and the fraction of the work-tube budget consumed.

This is the application-level reason for the theory. The target is a connected physical formation together with a controlled final pose. The distance profile supplies the branch and drift information that a scalar residual does not contain.
