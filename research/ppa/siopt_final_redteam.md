# SIAM v2 最终反方审稿结论

## 审计对象和范围

本轮审计针对 research/manuscripts/siopt_distance_profile_v2/main.tex，重点复核了以下内容：

- 摘要和引言是否把单步 profile、上游 coverage 和应用严格比较混为一个普适理论。
- Complete saddle compiler 是否真的给出全域 coverage、完整零集、全部 resolvent roots 和 true residual。
- 残差、角度和 joint skew 三种证书是否在同一 \(F\)、\(\lambda\)、目标和 oracle 下比较。
- 非线性旋转 VI 的径向 resolvent 公式、profile 身份和收缩率。
- 公式量词、边界反例、引用以及 LaTeX 构建。

## 最终裁决

**Major Revision 关闭。当前版本没有剩余的数学阻断。**

上一轮唯一的 B3 阻断是 degree coverage 证明没有把任意输入 \(x\) 平移进度数映射。提交 5a92116 已补上固定 \(x\)、半径 \(R\) 和边界 homotopy。当前证明明确取
\[
 c=\sqrt{(1+\alpha\lambda)^2+\beta^2\lambda^2}-\lambda a>0,
 \qquad cR>\|x\|,
\]
并对 \(G_t-x\) 使用同伦不变性。因此它证明的是
\[
 \deg(G_1-x,B_R,0)\ne0,
\]
从而对每个 \(x\in\mathbb R^{2n}\) 存在 \(y\) 满足 \(G_1(y)=x\)。这已经关闭了“只证明零输入有根”的 coverage 漏洞。

## 已通过的硬门

### 1. 范围和量词

摘要、引言和讨论段都把 sharp profile theorem 限定为一步结论，并明确说明它本身不提供 coverage、orbit theorem、finite-length principle 或 ADMM/DR 结论。编译器单独承担 saddle class 的 coverage 和 residual 结论。标题、贡献列表和结论没有再使用普适非单调 PPA 的表述。

主稿定义了
\[
J_\lambda(x)=\{y:x-y\in\lambda F(y)\},
\]
并说明 complete one-step statement 对输入集合中的每个 \(x\) 和每个 \(y\in J_\lambda(x)\) 成立。set-valued 情形的
\[
r_F(y)=\inf_{v\in F(y)}\|v\|
\]
也和单条 graph edge 的 \(\|v\|\) 分开。sharp theorem 的几何前件限制在有限维闭凸目标集，避免把 nearest-point 结论外推到一般闭集。

### 2. Compiler coverage 和全部 roots

saddle compiler 使用全局
\[
F(w)=(\alpha I+K)w+E(w)
\]
和 \(\|\nabla\phi_i(z)\|\le a\|z\|\)、\(a<D_0\)。对每个完整 resolvent root 都证明
\[
\|F(y)\|\ge(D_0-a)\|y\|,
\qquad
\|x\|\ge
\left(\sqrt{(1+\alpha\lambda)^2+\beta^2\lambda^2}-a\lambda\right)\|y\|.
\]
该下界逐根成立。degree homotopy 在修复后针对任意固定输入 \(x\) 工作，故 coverage 是全域且不是 selected branch。零集由 residual lower bound 确定为 \(\{0\}\)。

若 gradient 额外是 \(a\)-Lipschitz，稿件还给出 fiber singleton。没有把唯一性假设偷偷用于 coverage。

### 3. True residual 和 profile 身份

compiler 的 true residual 是单值类中的
\[
r_F(y)=\|F(y)\|,
\]
并且每个完整 root 都使用同一残差下界。对 \(S=\{0\}\)，非驻定边的精确 profile
\[
H_{w,F(w)}(\tau)
=
\frac{1+2g(w)\tau}{\|F(w)\|^2/\|w\|^2}
\]
明确是 affine。正文区分了 degree coverage 与 profile 的两种职责，没有声称抽象 profile theorem 自动生成 coverage。

### 4. 同 oracle 严格比较

残差-only、angle-only 和 joint skew 三种 certificate 固定同一个 operator class、同一个 \(\lambda\)、完整 graph oracle、目标 ratio 和目标零集。参数
\[
(\alpha,a,\beta,r)=(1,5,7,1/2)
\]
给出
\[
\lambda_{\rm joint}\approx0.859600,\quad
\lambda_{\rm ang}\approx1.174771,\quad
\lambda_{\rm res}\approx1.448528.
\]
独立复算得到相同数值。稿件把这一结果称为相对于两个显示 scalar certificates 的信息比较，并明确不宣称优于所有模型专用谱证明。

非线性旋转 VI 的第二个应用给出
\[
\rho_H=
\frac1{\sqrt{(1+\lambda\mu)^2+(\lambda\gamma)^2}}
<\rho_{\rm sc}=\frac1{1+\lambda\mu},
\]
同样固定 \(F\)、\(\lambda\)、零集、完整 root 和 graph oracle。正文明确把该优势归因于 skew-aware identity，不把它冒称为抽象两支 profile theorem 单独产生的结论。

### 5. 边界反例和范围控制

\[
F(y)=-y/\lambda
\]
被用来说明 profile 不提供 coverage。另一标量例说明距离收敛不推出 finite physical length。两者都被定位为范围边界，没有被写成对已加前件定理的反例。

### 6. LaTeX 和复现检查

使用 Tectonic 构建 v2 main.tex 成功，退出码为 0。未发现 error、undefined reference 或 bibliography failure。数值公式和文中给定参数重新计算一致。

## 残余非阻断问题

1. Tectonic 报告摘要贡献列表第 68 行有约 2.9pt 的 overfull hbox。这是排版问题，不影响数学或构建。
2. 引言中“nearest anchors”的解释比后文的有限维闭凸限定略宽。建议润色时把该句同步限定到有 nearest-point 的情形。
3. sharp two-branch 的 equality construction 仍依赖正文给出的 profile-class 非空和环境维数说明。当前已达到审计要求，投稿前可补一行参数非空条件以改善可读性。
4. 现有严格比较的 baseline 是明确列出的 residual-only、angle-only 和 scalar strong-monotonicity certificate。稿件已经声明不比较所有模型专用矩阵分析，不能在摘要或结论中重新扩大这项优先性。

## 结论

在 5a92116 的 coverage 修复基础上，v2 已满足本轮 Major Revision 关闭标准。剩余事项均属措辞或排版维护，不构成新的数学阻断。

