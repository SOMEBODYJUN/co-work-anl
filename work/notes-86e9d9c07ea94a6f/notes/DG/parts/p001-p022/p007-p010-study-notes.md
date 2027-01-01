# 微分几何复习稿 · 物理第 7–10 页 · Boss-DG-A

本稿仅对应第 7–10 页首读；原稿式子见 `p007-p010-source-transcript.md`，物理页与区域见定位表。蓝色补证与订正不是原稿。

## 1. 空白续页与曲面论提纲

第 7 页仅在右上收束第 5–6 页的两曲线例，写 $E_2=AE_1$、$A=E_2E_1^{-1}$、$b=\gamma_2(\phi(0))-A\gamma_1(0)=(2,-1,3)$。<span style="color:#2458b5">【核验条件】两组 $E_i$ 必须是同一有向正交标架才能使 $A\in SO(3)$；第 6 页第二组分量尚未复核，故这里先保留为原稿结论，不能把数字当作已验证的刚体运动。</span>

第 8 页另起曲面论，依次列参数化、曲线坐标、正则、重参数、定向和圆周局部图。若 $r:U\subset\mathbb R^2\to\mathbb R^3$，正则条件 $r_u\times r_v\ne0$ 保证切空间为二维；参数域网格映到曲面网格。相交的定向图若过渡 Jacobian 行列式为正，则局部定向相容。圆周不能由开区间 $(0,2\pi)$ 的一张图覆盖整圈；另一张 $(-\pi,\pi)$ 的图补上缝合点。

## 2. 微分与曲面的切空间

原稿把微分解释成切向量之间的映射：$F:M\to N$，取过 $p$ 的曲线 $\gamma(0)=p$、$\gamma'(0)=V$，则 $dF_p(V)=(F\circ\gamma)'(0)$。对 $F:\mathbb R^n\to\mathbb R^m$，在标准基下由 Jacobian 矩阵表示，<span style="color:#2458b5">【补足原稿等号】$dF_p(h)=J_F(p)h$；$m=1$ 时为 $\nabla f(p)\cdot h$。</span>

$r:U\to S\subset\mathbb R^3$ 给出 $r_u=dr_q(\partial_u)$、$r_v=dr_q(\partial_v)$。任意 $X=a\partial_u+b\partial_v$ 映为 $dr_q(X)=ar_u+br_v$，故 $T_pS=\operatorname{span}\{r_u,r_v\}$。若 $\tilde r=r\circ\phi$，链式法则给

$$r_{\tilde u}=u_{\tilde u}r_u+v_{\tilde u}r_v,\qquad r_{\tilde v}=u_{\tilde v}r_u+v_{\tilde v}r_v,$$

及 $r_{\tilde u}\times r_{\tilde v}=\det(D\phi)(r_u\times r_v)$。<span style="color:#2458b5">【条件】过渡映射须局部可逆；行列式为负改变有向法向，正值保持定向。跨页原稿在第 8 页右下写出 Jacobian，第 9 页右上完成叉积结论。</span>

## 3. 坐标微分、对偶基与函数限制

第 9 页左栏将 $dr=r_u du+r_v dv$ 用于曲面切向；$du,dv$ 也可视为对偶基，即 $du(r_u)=1,du(r_v)=0$，$dv(r_u)=0,dv(r_v)=1$。因此任意 $X\in T_pS$ 可写 $X=du(X)r_u+dv(X)r_v$。第 10 页用 $e_i^*(e_j)=\delta_{ij}$ 及 $w=\sum_i e_i^*(w)e_i$ 解释这一点。

若 $f:S\to\mathbb R$ 且 $\tilde f=f\circ r$，则 $df_p(ar_u+br_v)=a\tilde f_u+b\tilde f_v$，作为 1 形式记作 $df=\tilde f_u du+\tilde f_v dv$。<span style="color:#2458b5">【补足原稿】第 10 页右栏只写了第一项；第二项从第 9 页右栏完整公式及链式法则得到，标为补足。</span> 例 $S:z=x^2+y^2$、$f=z-x-y$，限制为 $\tilde f=u^2+v^2-u-v$，临界点 $(u,v)=(1/2,1/2)$，值为 $-1/2$；Hessian $2I$ 正定，故是全局最小值。

## 4. 参数曲面与隐式曲面

参数化 $r(u,v)$ 的切平面法向 $r_u\times r_v$；隐式正则曲面 $F^{-1}(0)$ 的切空间为 $\ker dF_p$，当 $\nabla F(p)\ne0$ 时法向为 $\nabla F(p)$。<span style="color:#2458b5">【条件】原稿写“$F(v)=0$”和“$T_pS=\ker dF_p$”，后一式需 $0$ 是正则值或至少在该点满足适当秩条件；临界点不能直接当作正则曲面切平面。</span>

第 10 页右下用球面 $S^2$ 的两张有理图及变换 $\xi=u/(u^2+v^2),\eta=v/(u^2+v^2)$ 引出下一页 Jacobian。<span style="color:#2458b5">【先行验算】该过渡映射在 $(u,v)\ne(0,0)$ 上有 $\det D(\xi,\eta)=-1/(u^2+v^2)^2<0$，因此两张图若都沿参数顺序取法向，诱导定向相反；原稿两张参数式的极点标号还须放大核对。</span>
