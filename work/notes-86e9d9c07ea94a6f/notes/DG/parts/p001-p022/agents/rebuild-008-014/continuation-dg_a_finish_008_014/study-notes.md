# DG-A 物理页 8–14 复习稿（独立整理）

本稿在保真转写之后整理论证。与原板书不同之处用“订正”标明。页 8–11 虽已有旧提议稿，本稿仍从原图复核后重排。

## 8–10：微分、切空间和对偶基

正则参数化 `r:U⊂R²→R³` 在 `p=r(u,v)` 处给出
\[
dr_q(a\partial_u+b\partial_v)=a r_u+b r_v,
\qquad T_pS=\operatorname{span}\{r_u,r_v\}.
\]
沿曲线 `γ(t)=r(u(t),v(t))`，
\[
\gamma'(t)=r_u u'(t)+r_v v'(t),
\qquad dr=r_u,du+r_v,dv.
\]
`du,dv` 应理解为切空间的对偶基 `r_u^*,r_v^*`，不是另一个外在向量。若 `X=a r_u+b r_v`，则
\[
df_p(X)=\tilde f_u a+\tilde f_v b,
\quad\tilde f=f\circ r.
\]

换坐标 `\tilde r=r\circ\phi` 时，
\[
D\tilde r=Dr\,D\phi,
\qquad
\tilde r_{\tilde u}\times\tilde r_{\tilde v}
=\det(D\phi)(r_u\times r_v)\circ\phi.
\]
因此只要 `det(Dφ)≠0`，正则性保持。p9 黑字 `r_{\bar v}=u_{\bar v}r_v+v_{\bar v}r_v` 是可见的板书重复错误，红色矩阵和链式法则表明第一项应是 `u_{\bar v}r_u`。保真稿保留黑字，复习稿用正确式。

抛物面例 `r(u,v)=(u,v,u²+v²)`、`f=z-x-y` 给出
\[
\tilde f=u^2+v^2-u-v,
\quad \tilde f_u=2u-1,\quad \tilde f_v=2v-1,
\]
临界点 `(1/2,1/2)`。切平面既可用 `(r_u×r_v)·(x-p)=0`，也可用隐式函数 `F=0` 的 `ker dF_p`。

## 11：内蕴切空间和正则参数变换

内蕴切向量是作用于光滑函数的导子 `a∂u+b∂v`，参数化只在需要外在识别时把它送到 `a r_u+b r_v`。度量是每个切空间中的光滑变化内积，坐标基下写 `g=(g_ij)`。

**订正 p11 红末式**
\[
|r_u\times r_v|^2=EG-F^2
\]
所以
\[
\|r_u\times r_v\|=\sqrt{EG-F^2}.
\]
原图将叉积向量直接写成 `√(EG−F²)`，向量/标量不匹配，保真稿不改。

Monge 图只在投影 `(x(u,v),y(u,v))` 的雅可比不为零时可局部写 `u=u(x,y),v=v(x,y)`，这是反函数定理的使用条件。

## 12：第一基本形式和坐标变换

令
\[
G=\begin{pmatrix}E&F\\F&G\end{pmatrix}
=\begin{pmatrix}r_u\cdot r_u&r_u\cdot r_v\\r_u\cdot r_v&r_v\cdot r_v\end{pmatrix}.
\]
对 `X=(du,dv)^T`、`Y=(δu,δv)^T`，
\[
I(X,Y)=X^TGY,
\quad I(X,X)=Edu^2+2Fdu,dv+Gdv^2.
\]
正定性来自正则参数化的线性无关性。坐标线正交当且仅当 `F=0`。

若旧坐标由新坐标给出 `(u,v)=φ(\tilde u,\tilde v)`，取 `J=Dφ`，则
\[
\tilde G=J^T(G\circ φ)J.
\]
若板书的 `J` 定义反向，矩阵乘积次序需同时反向。p12 红笔有“`du dv` 是对偶向量？”的问句，应理解为对偶坐标一形式，而非普通切向量。

## 13：面积、等距和例子

面积元
\[
dA=\sqrt{\det G}\,du,dv=\sqrt{EG-F^2}\,du,dv.
\]
换参后
\[
\sqrt{\det\tilde G}=\sqrt{\det(G\circ φ)}|\det Dφ|,
\]
而积分变量换元的 `|det Dφ|` 正好抵消，因此面积是参数化独立的。

局部等距的坐标条件是
\[
g_1=δ^*g_2,
\quad G_1=J^T(G_2\circ δ)J.
\]
它保留长度、角度、面积等内蕴量，嵌入空间中的弯曲形态可变。

例 1 的圆锥与平面极坐标通过 `ρ=√(1+k²)u`、`φ=v/√(1+k²)` 局部等距。全局上圆锥绕尖点的角域仍需单独检查。

例 2 对 `I=(1+u²)du²+2u,du,dv+dv²`，令 `\tilde v=v+φ(u)`，原图展开为
\[
I=(1+u^2-2uφ'+(φ')^2)du^2+2(u-φ')du,d\tilde v+d\tilde v^2.
\]
取 `φ'=u` 消去交叉项，并得 `I=du²+d\tilde v²`。一般 `E,F,G` 情形消交叉项需满足 `φ'=F/G`，原板书单写 `φ'=u` 是该具体系数下的结果。

例 3 的变换 `ξ=(u+1)/2, η=2v` 把 `du²+(u+1)²dv²` 变成 `4dξ²+ξ²dη²`。

## 14：保角、等温坐标和投影

保角映射满足
\[
δ^*g_2=λ^2g_1,
\quad λ>0.
\]
长度缩放为 `λ`，二维面积缩放为 `λ²`。所以 p14 蓝笔面积行若只出现一个 `λ`，应视为板书记号/推导疑点，不能当作二维面积定理。

平面反演 `ρ↦r²/ρ` 给出
\[
(dρ')²+ρ'^2dθ²=\frac{r^4}{ρ^4}(dρ²+ρ²dθ²),
\]
它是保角的。旋转曲面
\[
r=(f(v)\cos u,f(v)\sin u,g(v))
\]
有 `E=f²,F=0,G=f'²+g'²`。球面度量
\[
R²dθ²+R²\sin²θ,dφ²
\]
是第 15 页继续求平面保角坐标的起点。

## 原稿疑字与处理

- p11 首行 `d\tilde y=(?)d\tilde x` 的系数在原图未写，逆号行按可见笔画转写，不以链式法则补出一个未写的函数。
- p12 左上关于 `g_{αβ}(x)(du^αdu^β)` 的短注字形不稳，保留图像指针。
- p14 左上蓝笔 `W,\bar W,λ` 草算被重笔覆盖，只总结可辨的保角结论，不猜每个中间符号。
- p14 右中矩阵行的 `J/J^T` 方向依赖板书对 `J` 的定义，保真稿保持原乘积，复习稿采用明确约定。
