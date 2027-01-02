from pathlib import Path
import re

path = Path('output/DG/study-notes.md')
text = path.read_text()

# Internal handoff scaffolding is not part of the reader-facing study guide.
text = re.sub(
    r'\n---\n\n- 运行：[^\n]*\n- 读图方式：[^\n]*\n- 原则：[^\n]*\n\n(?=## 第 8 页)',
    '\n', text)
text = re.sub(r'(?m)^<!--[^>]*-->\n?', '', text)

# Repair the common line-wrap damage introduced by the previous merge.
text = re.sub(r'(?<!\\)abla', r'\\nabla', text)
text = text.replace(',qquad', r',\qquad')
text = text.replace('du,dv', r'\,du\,dv')
text = text.replace(r'\cos\theta,e_1+\sin\theta,e_2', r'\cos\theta\,e_1+\sin\theta\,e_2')
text = text.replace(r'dr\cdot dr=(ds)^2', r'dr\cdot dn=(ds)^2')
text = text.replace('dn+c,dr', r'dn+c\,dr')
text = text.replace(r'E(u)du^2+2F(u)du,dv+G(u)dv^2', r'E(u)du^2+2F(u)\,du\,dv+G(u)dv^2')
text = text.replace('|dF|\ne0', r'|dF|\ne0')
text = text.replace('r_{\\tilde u}\\times r_{\\tilde v}\ne0', r'r_{\tilde u}\times r_{\tilde v}\ne0')
text = text.replace('r_{\\tilde u}\\times r_{\\tilde v}\ne0', r'r_{\tilde u}\times r_{\tilde v}\ne0')
text = text.replace('J(x(u,v),y(u,v))\ne0', r'J(x(u,v),y(u,v))\ne0')

# Join standalone fragments such as ``r_u x r_v`` / ``e0`` back into one formula.
text = re.sub(r'(?m)^([^\n]*?(?:r_u|r_v|J\(|\\Gamma|\\tilde r)[^\n]*?)\n\s*e0([.)]|\\\))',
              lambda m: m.group(1) + r'\ne0' + m.group(2), text)

# A few formulas need an explicit repair beyond the generic newline join.
text = text.replace(
    'R(X,Y)Z=\\nabla_X\n\\nabla_Y Z-\\nabla_Y\n\\nabla_X Z-\\nabla_{[X,Y]}Z.',
    r'R(X,Y)Z=\nabla_X(\nabla_Y Z)-\nabla_Y(\nabla_X Z)-\nabla_{[X,Y]}Z.')
text = text.replace(
    '$$\n\nabla_X(\\nabla_Y Z)-\\nabla_Y\n\\nabla_X Z.\n$$',
    '$$\n\\nabla_X(\\nabla_Y Z)-\\nabla_Y(\\nabla_X Z).\n$$')
text = text.replace(
    r'\(\Gamma^\gamma_{\alpha\beta}' + '\n' + r'e0\) 的几何解释',
    r'$\Gamma^\gamma_{\alpha\beta}\ne0$ 的几何解释')

# Keep the original formulas visible, but place a usable correction beside each
# high-risk page so the study guide is mathematically readable without deleting
# the source reading.
def add_page_note(page: int, note: str) -> None:
    global text
    marker = f'**复核补充（第 {page} 页）**'
    if marker in text:
        return
    next_heading = f'\n## 第 {page + 1} 页'
    if page == 67:
        pos = text.find('\n## 独立复核修订记录')
    else:
        pos = text.find(next_heading)
    if pos < 0:
        raise RuntimeError(f'cannot locate end of page {page}')
    block = f'\n{marker}\n\n{note.strip()}\n'
    text = text[:pos] + block + text[pos:]

add_page_note(3, r'''**本页复核订正。** Frenet 矩阵必须与反对称性一致；在
\(\beta'=-k\alpha+\tau\gamma\) 的约定下，第二行首项应为 \(-k(s)\)。保真转写仍保留原板书的 \(+k(s)\)，这里给出可用的订正。''')
add_page_note(4, r'''**本页复核订正。** 范数求导应按 \(\|r'(t)\|'\) 读，乘积求导会产生
\(2\|r'(t)\|\|r'(t)\|'\)；原板书末项和系数均保留在保真转写中。''')
add_page_note(5, r'''**本页复核订正。** 守恒量的可复算写法是 \(F=-V'(x)\)、\(u=\dot x\)，从而
\(\frac d{dt}(\frac12mu^2+V(x(t)))=0\)。原稿把 \(dV/dt\) 与力的记号混在一起，学习时按此标准式使用。''')
add_page_note(6, r'''**本页复核订正。** 由 \(g'(0)=2\) 和旋转保持范数，初始标架的候选数值必须先归一化再使用；\(r_2'(0)\)、\(T_2(0)\) 的原笔候选并列保留，后续计算采用与 \(T_2(0)\) 一致的单位向量。''')
add_page_note(9, r'''**本页复核订正。** 链式法则应写
\(r_{\tilde v}=u_{\tilde v}r_u+v_{\tilde v}r_v\)。原稿重复写了一个 \(r_v\)，学习稿在这里恢复正确的基向量。''')
add_page_note(11, r'''**本页复核订正。** 叉积左侧是向量，面积因子是它的范数：
\(\|r_u\times r_v\|=\sqrt{EG-F^2}\)。原笔把向量直接等同于标量，保真稿照录，学习时使用范数式。''')
add_page_note(13, r'''**本页复核订正。** 第一基本形式的交叉项是
\(E(u)du^2+2F(u)\,du\,dv+G(u)dv^2\)，逗号只是原笔字距，不能当成两个独立变量。''')
add_page_note(14, r'''**本页复核订正。** 二维保角变换若长度缩放为 \(\lambda>0\)，面积缩放为
\(dA_2=\lambda^2dA_1\)。原笔出现单个 \(\lambda\) 的行保留作来源证据。''')
add_page_note(19, r'''**本页复核订正。** 这里的内积对象按原图应为
\(dr\cdot dn=(ds)^2\)，下一行的 \(-dr\cdot dn\) 是未完推导；不要把它改成 \(dr\cdot dr\)。''')
add_page_note(21, r'''**本页复核订正。** 单位方向的展开是
\(e=\cos\theta\,e_1+\sin\theta\,e_2\)，薄空格表示乘法。''')
add_page_note(22, r'''**本页复核订正。** 跨页证明的接缝应读为
\(dn+c\,dr=0\)，第 23 页继续把 \(n+cr\) 视为常向量。右栏的方向导数公式也保留原页未完标记，不把后页证明提前搬回。''')
add_page_note(46, r'''**本页复核订正。** 在竖直线 \(z=x_0+it\) 上，\(ds=|dt|/t\)，所以从高度 \(1\) 到 \(\varepsilon\) 的长度为
\(\int_\varepsilon^1dt/t=-\log\varepsilon\to\infty\)。单位圆盘模型的度量应写
\(ds^2=4(dx^2+dy^2)/(1-|w|^2)^2=4|dw|^2/(1-|w|^2)^2\)，从而 \(ds=2|dw|/(1-|w|^2)\)。''')
add_page_note(51, r'''**本页复核订正。** 测地线的完整分量方程是
\[
\frac{d^2u^\alpha}{ds^2}+\sum_{\beta,\gamma}\Gamma^\alpha_{\beta\gamma}
\frac{du^\beta}{ds}\frac{du^\gamma}{ds}=0.
\]
原稿留下的 \(X^\beta\) 项仅是未完草式；只有取 \(X=\dot\gamma\) 才能得到上式。''')
add_page_note(53, r'''**本页复核订正。** 联络公理应写
\(D_{fX}Y=fD_XY\)，左边不能省掉作用对象 \(Y\)。''')
add_page_note(54, r'''**本页复核订正。** 李导数的缺省等号右端为
\(L_XY=[X,Y]\)，坐标中即为 \(X(Y)-Y(X)\) 的分量表达；原图红色空白仍保留。''')
add_page_note(56, r'''**本页复核订正。** 平行移动回到同一切空间后才可取差商：
\(\widetilde X(t)=\Pi_{p\leftarrow\gamma(t)}X(\gamma(t))\in T_pM\)，并以
\(\nabla_vX=\lim_{t\to0}(\widetilde X(t)-X(p))/t\) 定义方向导数。''')
add_page_note(57, r'''**本页复核订正。** 局部展开应为
\(Y|_U=\sum Y^\beta\partial_{u^\beta}\)，因此
\((D_XY)^\gamma=X^\alpha\partial_\alpha Y^\gamma+\Gamma^\gamma_{\beta\alpha}X^\alpha Y^\beta\)。''')
add_page_note(59, r'''**本页复核订正。** \(D_{\dot\gamma}X=0\) 只表示 \(X\) 沿 \(\gamma\) 平行；测地线条件是
\(D_{\dot\gamma}\dot\gamma=0\)。曲率定义恢复为
\(R(X,Y)Z=\nabla_X(\nabla_YZ)-\nabla_Y(\nabla_XZ)-\nabla_{[X,Y]}Z\)。''')
add_page_note(60, r'''**本页复核订正。** 坐标展开需要输入向量的分量：
\[
R(X,Y)Z=\sum_{\alpha,\beta,\gamma,\delta}R^\alpha{}_{\delta\beta\gamma}
X^\beta Y^\gamma Z^\delta\,\partial_{u^\alpha}.
\]
这与前页的张量定义相容。''')
add_page_note(62, r'''**本页复核订正。** 有向边界的 Gauss–Bonnet 形式为
\(\oint_C k_g\,ds+\iint_DK\,d\sigma=\oint_Cd\theta\)。三角形换成内角时应保留括号：
\(2\pi-(\alpha_1+\alpha_2+\alpha_3)=\theta_1+\theta_2+\theta_3-\pi\)。''')
add_page_note(64, r'''**本页复核订正。** 闭合可定向曲面的一般 Euler 示性数为
\(\chi=2-2g\)；\(\chi=v-e+f=2\) 只是在球面型（\(g=0\)）的特例。''')
add_page_note(65, r'''**本页复核订正。** 闭曲面的总曲率是
\(\iint_SK\,d\sigma=2\pi\chi=4\pi(1-g)\)，球面才取 \(g=0\)。两片拼接时分别写
\(\iint_{S_1}K\,d\sigma=2\pi-\oint_Ck_gds\) 与
\(\iint_{S_2}K\,d\sigma=2\pi-\int_{-C}k_gds\)，边界项因方向相反而抵消。''')
add_page_note(66, r'''**本页复核订正。** 若 \(K=-k<0\)，则 \(\iint_SK\,d\sigma<0\)，而球面型闭曲面的 Gauss–Bonnet 总曲率为 \(4\pi\)，因此产生矛盾。\(g=0\) 与 \(g=1\) 的两行是模型特例；\(g\ge2\) 才进入完备双曲度量的单值化结论。''')

path.write_text(text.rstrip() + '\n')

# Keep the project artifact synchronized with the reader-facing output.
project = Path('work/notes-86e9d9c07ea94a6f/notes/DG/project/study-notes.md')
project.write_text(path.read_text())
print(f'wrote {path} and {project}')
