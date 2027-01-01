# 原稿保真转写 · DG 物理第 11–14 页 · Boss-DG-A

依 PDF 左右栏与笔色记述；原稿数学失误不暗改。〔Q〕指向接续表。

## 第 11 页

左上：$d\tilde y=(?)d\tilde x$；$dy(\tilde y)d\tilde y=dy$，$dx(\tilde x)d\tilde x=dx$，$dy=Df\,dx$，$(dy(y))^{-1}dx(\tilde x)d\tilde x=d\tilde y$〔DG-P011-Q01：括号/逆号对象待核〕。“内蕴定义的切空间”：$T_pS$ 是 $\partial/\partial u,\partial/\partial v$ 张成的线性空间，暂不涉及外在描述；$\partial_u(f)=\partial f/\partial u$，写在光滑函数上。内蕴 $a\partial_u+b\partial_v$ 与外在 $r(u,v)$ 对应 $a r_u+b r_v$。图画 $r_u,r_v,r_u\times r_v$。下方“线度量：切空间有不同内积，内积对点变化光滑”，图示多个小方形；在基 $(\partial_u,\partial_v)$ 下矩阵 $(g_{ij})$。

右上：参数变换不改变正则性；$\tilde r(\tilde u,\tilde v)=r(u(\tilde u,\tilde v),v(\tilde u,\tilde v))=r\circ\phi$，$D\tilde r=Dr\circ D\phi$；红笔 $Dr=(r_u,r_v)$、$D\phi=\partial(u,v)/\partial(\tilde u,\tilde v)$。标题“Monge 形式细节”。若 $\tilde r_{\tilde u}\times\tilde r_{\tilde v}\ne0$，$J(x(u,v),y(u,v))\ne0$，则可写 $u=u(x,y),v=v(x,y)$，旁注反函数定理。红笔叉积经参数雅可比缩放的计算；末式 $r_u\times r_v=\sqrt{EG-F^2}$〔DG-P011-Q02：叉积与标量相等缺范数，照图〕。

## 第 12 页

左：$g_{\alpha\beta}(u,v)$ 对 $u,v$ 要求 $C^\infty$；方向量 $\chi=(du_1,du_2)$，$(\chi,\chi)=\sum_{\alpha,\beta=1}^2g_{\alpha\beta}(u)\,du_\alpha du_\beta$，二次型表示。图画曲面上两个小方片；“内积依赖 $(u,v)$ 参数”。“3.1 第一基本形式”：外在内积在切空间上，$I=g_{\alpha\beta}du^\alpha du^\beta$，$(g_{ij})=\begin{pmatrix}r_u^2&r_v\cdot r_u\\r_u\cdot r_v&r_v^2\end{pmatrix}$；另记 $\begin{pmatrix}E&F\\F&G\end{pmatrix}$。① $dr,\delta r$ 对应 $(du,dv),(\delta u,\delta v)$，$dr\cdot\delta r=(du,dv)I(\delta u,\delta v)$；$\|dr\|=\sqrt{I(dr,dr)}$；正交方向 $F=0$。

右：“正度量”；参数变换 $(u,v)\to(\tilde u,\tilde v)$，$d\tilde r$ 由 $(r_u,r_v)$ 与雅可比相乘。红字① “$du\,dv$ 指量”，② “$du\,dv$ 是对偶向量？”〔DG-P012-Q01：字形待核〕；变坐标度量矩阵，红字 $G=J^T\tilde GJ$〔DG-P012-Q02：$J$ 的方向需核〕。两个向量内积、长度与角度。右下交换图：$S_1,g_1\to S_2,g_2$，$(u_1,v_1)\to(u_2,v_2)$，竖箭头 $r_1,r_2$，上方 $r_2\circ\phi\circ r_1^{-1}$。列 1. 取 $S_1$ 上一直线微分至 $S_2$，保证 $D\phi$ 非退化；2. 将 $(u_1,v_1)$ 放成 $(\tilde u,\tilde v)$，两曲面用同参数。末句跨页。

## 第 13 页

左上接第 12 页：② 曲线长度，$r'(t)=r_u u'(t)+r_v v'(t)$；③ 区域面积，蓝笔 $\iint_D\sqrt{EG-F^2}\,du\,dv$。红笔问参数变换下 $EG-F^2$，蓝笔三个参数域/曲面片图及积分换元，面积相等。标题“3.2 正多参数曲面”〔DG-P013-Q01：字形待核〕，红色 Rem：局部坐标、等距结构。下方“3.3 等距对应，保角”，交换图；$g_1=\delta^*g_2$，$g_2=E(u_2,v_2)du_2^2+2Fdu_2dv_2+Gdv_2^2$，拉回后有带波浪号的系数；若 $g_1=\delta^*g_2$，则两曲面局部等距。再写“度量的内蕴几何：在等距下保持不变的性质，在外在变形下不变”，末有橡胶面比喻〔DG-P013-Q02：字形待核〕。

右上：$I_i=\begin{pmatrix}E_i&F_i\\F_i&G_i\end{pmatrix}$，$J=\partial(u_2,v_2)/\partial(u_1,v_1)$，$G_1=J^TG_2J$；面积元。例① 圆柱面 $I=a^2d\theta^2+dz^2$，圆锥 $I=(1+k^2)du^2+u^2dv^2$ 与平面极坐标 $I=d\rho^2+\rho^2d\phi^2$，拟取 $\rho=\sqrt{1+k^2}u,\phi=v/\sqrt{1+k^2}$。例② $E(u)du^2+2F(u)du\,dv+G(u)dv^2$，尝试 $\tilde v=v+\phi(u)$，展开并写 $\phi'(u)=u$〔DG-P013-Q03：此例系数关系待核〕。例③ $A(u)du^2+B(u)dv^2$；$I_1=du^2+(u+1)^2dv^2$，$I_2=4d\xi^2+\xi^2d\eta^2$，拟用 $\xi=(u+1)/2,\eta=2v$。

## 第 14 页

左上“保角对应”：$\exists\delta$ 使 $\delta^*I_2=\lambda^2I_1$；切映射 $T_pS_1\to T_{\delta(p)}S_2$ 保角。蓝笔另算 $W$、$d\tilde z=\lambda W$ 与 $I=(dx^2+dy^2)/\|\lambda\|^2$〔DG-P014-Q01：蓝笔重笔逐式待核〕。“曲面基本定理：等温坐标存在性”〔DG-P014-Q02：标题字形〕。左下“Mercator 投影剖面法”，圆柱包围球的图；反演 $(\rho,\theta)\mapsto(r^2/\rho,\theta)$，$dx^2+dy^2=d\rho^2+\rho^2d\theta^2$，所得 $r^4/\rho^4(d\rho^2+\rho^2d\theta^2)$。

右上红字“参数变换下面积微元”；$r_2(u_2,v_2)$ 与 $r_2\circ\phi(u_1,v_1)$，$G_2$ 的 $E,F,G$ 矩阵，$\tilde E_2=\langle(r_2\circ\phi)_{u_1},(r_2\circ\phi)_{u_1}\rangle$，链式展开；$\sqrt{\det\tilde G_2}=\sqrt{\det(G_2\circ\phi)}|J(\phi)|$。右中“面积投影也是保角的”，蓝笔 proof；$\lambda^2G=J\tilde GJ^T$、$\sqrt{\det G}=\lambda\sqrt{\det\tilde G}|J|$，取 $\lambda^2=1$〔DG-P014-Q03：矩阵乘序与面积缩放幂次照图，复习稿辨析〕。右下旋转曲面 $r(u,v)=(f(v)\cos u,f(v)\sin u,g(v))$，$E=f(v)^2,F=0,G=f'(v)^2+g'(v)^2$；球面 $I=R^2(d\theta)^2+R^2\sin^2\theta(d\phi)^2$；$\delta^*I_{\rm 球}=\lambda^2I_{\rm 平}$，末尾 proof:，续第 15 页。
