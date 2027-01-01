# 复习稿提议 · DG 物理第 11–14 页

本稿整理原稿的论证顺序；“订正/补证”明确独立于保真稿。

## 11. 切空间的内蕴定义与参数变换

给定正则参数化 $r:U\to S$，在 $p=r(u,v)$ 的切向量既可作为光滑函数的导子 $X=a\partial_u+b\partial_v$，又可经 $dr$ 识别为 $\mathbf X=a r_u+b r_v$。对于 $\phi:\tilde U\to U$，$\tilde r=r\circ\phi$，微分满足 $d\tilde r=dr\circ d\phi$。若 $\det D\phi\ne0$，$\tilde r_{\tilde u}\times\tilde r_{\tilde v}=(\det D\phi)(r_u\times r_v)\circ\phi$，仍正则。Monge 图需要投影到某坐标平面的雅可比非零，才可用反函数定理局部改写为 $z=h(x,y)$。

**订正原稿 p11 红末式**：$\|r_u\times r_v\|=\sqrt{EG-F^2}$，叉积向量本身不能等于平方根标量。

## 12. 第一基本形式

$dr=r_u\,du+r_v\,dv$，故
\[
I=dr\cdot dr=E\,du^2+2F\,du\,dv+G\,dv^2,\quad
E=r_u\cdot r_u,\ F=r_u\cdot r_v,\ G=r_v\cdot r_v.
\]
长度 $L(\gamma)=\int\sqrt{I(\dot\gamma,\dot\gamma)}\,dt$，角度由 $I(X,Y)/(\|X\|_I\|Y\|_I)$ 得出，坐标线正交当且仅当 $F=0$。若旧坐标 $u=\phi(\tilde u)$、$J=D\phi$，新度量矩阵 $\tilde G=J^T(G\circ\phi)J$；若 $J$ 反向定义则公式须相应反向，p12 红字需连同 p13 的 $J$ 定义读。

## 13. 面积、等距与算例

面积元 $dA=\sqrt{EG-F^2}\,du\,dv=\sqrt{\det G}\,du\,dv$。$G$ 在参数变换下按 $J^TGJ$ 变换，$\sqrt{\det\tilde G}=\sqrt{\det(G\circ\phi)}\,|\det J|$，与积分换元抵消。映射 $\delta:S_1\to S_2$ 为局部等距，当 $g_1=\delta^*g_2$；在坐标中 $G_1=J^T(G_2\circ\delta)J$。内蕴长度、角度、面积由度量测量；嵌入空间里的弯曲形状可改变。

圆锥 $I=(1+k^2)du^2+u^2dv^2$，取 $\rho=\sqrt{1+k^2}u$、$\phi=v/\sqrt{1+k^2}$，可局部化成 $d\rho^2+\rho^2d\phi^2$；绕尖点的全局角范围仍需区别。$du^2+(u+1)^2dv^2$ 经 $\xi=(u+1)/2,\eta=2v$ 成 $4d\xi^2+\xi^2d\eta^2$。去交叉项 $E(u)du^2+2F(u)du\,dv+G(u)dv^2$ 时，若 $\tilde v=v+\phi(u)$，交叉项消失需 $\phi'=F/G$，原稿单写 $\phi'=u$ 仅适用于具体系数关系。

## 14. 保角、等温坐标与面积缩放

保角定义是 $\delta^*g_2=\lambda^2g_1$（$\lambda>0$）；所有切角保持，而长度按 $\lambda$ 缩放，二维面积按 $\lambda^2$ 缩放。**辨析 p14 草算**：若 $G_1=\lambda^{-2}J^T(G_2\circ\delta)J$，则 $\sqrt{\det(J^TG_2J)}=\lambda^2\sqrt{\det G_1}$，不应把二维面积因子写成单个 $\lambda$。面积保持加保角可推出 $\lambda=1$，从而局部等距，前提是方向/定义域一致。

对平面极坐标反演 $\rho'=r^2/\rho$，有 $(d\rho')^2+\rho'^2d\theta^2=(r^4/\rho^4)(d\rho^2+\rho^2d\theta^2)$，因此保角。对旋转曲面 $r(u,v)=(f(v)\cos u,f(v)\sin u,g(v))$，$E=f^2,F=0,G=f'^2+g'^2$；球面坐标的 $I=R^2d\theta^2+R^2\sin^2\theta\,d\phi^2$ 为下一页求保角平面坐标的起点。第 14 页末写 proof 而无后续，须接第 15 页。
