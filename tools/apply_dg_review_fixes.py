from pathlib import Path
import re

p = Path('output/DG/study-notes.md')
t = p.read_text()

# Collapse repeated escaped newline prefixes created by an earlier repair pass.
t = re.sub(r'(?:\\n){2,}abla', r'\\nabla', t)

# Restore a few split \ne fragments that are not caught by a line based rule.
t = t.replace(' \\tilde r_{\\tilde u}\\times\\tilde r_{\\tilde v}\ne0', r' \\tilde r_{\\tilde u}\\times\\tilde r_{\\tilde v}\\ne0')
t = t.replace(' \\tilde r_{\\tilde u}\\times\\tilde r_{\\tilde v}\ne0.', r' \\tilde r_{\\tilde u}\\times\\tilde r_{\\tilde v}\\ne0.')
t = t.replace('|dF|\ne0', r'|dF|\ne0')
t = t.replace('J(x(u,v),y(u,v))\ne0', r'J(x(u,v),y(u,v))\ne0')
t = t.replace(r'\tilde r_{\tilde u}\times\tilde r_{\tilde v}' + '\n' + 'e0', r'\tilde r_{\tilde u}\times\tilde r_{\tilde v}\ne0')
t = t.replace(r'\tilde r_{\tilde u}\times\tilde r_{\tilde v}' + '\n' + r'e0.', r'\tilde r_{\tilde u}\times\tilde r_{\tilde v}\ne0.')

# Correct the study-guide formulas identified by the 23–44 page review. The
# source transcript remains the verbatim evidence file.
repls = {
    r'dr\cdot(n_u\,du+n_v\,dv+c\,r_u\,du+r_v\,dv)': r'dr\cdot\bigl((n_u+c\,r_u)\,du+(n_v+c\,r_v)\,dv\bigr)',
    r'dn\cdot\bigl(\underbrace{(n_u+c\,r_u)}_{a}\,du+\underbrace{(n_v+r_v)}_{b}\,dv\bigr)': r'dr\cdot\bigl(\underbrace{(n_u+c\,r_u)}_{a}\,du+\underbrace{(n_v+c\,r_v)}_{b}\,dv\bigr)',
    r'$D^\gamma_\beta=-b^\gamma_\beta=\mathrm{II}^{-1}$。': r'$D^\gamma_\beta=-b^\gamma_\beta$；若写成矩阵，则 $D=-G^{-1}B$。',
    r'\sum\lambda_i x_i x_j f(v_i,v_j)': r'\sum_{i,j}\lambda_i x_i x_j f(v_i,v_j)',
    r'类似 $M=b_{21}-b_{12}$，$b_{22}=N$。': r'类似 $M=b_{21}=b_{12}$，$b_{22}=N$；横线是等号而非减号。',
    r'$w_i=\sum_{i=1}^2 g_{ij}v^j$。': r'$w_i=\sum_{j=1}^2 g_{ij}v^j$。',
    r'eg 1　$S=\mathbb R^2/0$。': r'eg 1　$S=\mathbb R^2\setminus\{0\}$。',
    r'\binom{n_1r_1}{n_2r_2}=\mathrm I\cdot\binom{D^1_1}{D^2_1}=-\binom{b_{11}}{b_{12}}.': r'\binom{n_\beta\cdot r_1}{n_\beta\cdot r_2}=\mathrm I\binom{D^1_\beta}{D^2_\beta}=-\binom{b_{\beta1}}{b_{\beta2}}.',
    r'\binom{D^1_1}{D^1_2}=-\mathrm I^{-1}\binom{b_{11}}{b_{12}}.': r'\binom{D^1_\beta}{D^2_\beta}=-\mathrm I^{-1}\binom{b_{\beta1}}{b_{\beta2}}.',
    r'$n_\beta\cdot r_\xi=\sum_{\gamma=1}^2D^\gamma_\beta\cdot r_\gamma\cdot r_\xi$，$\beta$ 固定，': r'$n_\beta\cdot r_\xi=\sum_{\gamma=1}^2D^\gamma_\beta(r_\gamma\cdot r_\xi)$，$\beta$ 固定，',
    r'$y(x_1)=y_2(x_2)=0$，端点固定，': r'$y(x_1)=y(x_2)=0$，端点固定，',
    r'\frac d{dx}\left(\frac{\partial L}{\partial y}\right)': r'\frac d{dx}\left(\frac{\partial L}{\partial y\prime}\right)',
    r'不妨取 $\displaystyle\eta(x)=\frac{\partial}{\partial y}-\frac d{dx}\left(\frac{\partial L}{\partial y\prime}\right)$，': r'对任意满足端点为零的扰动 $\eta$ 使用基本引理（不把 $\eta$ 取成 Euler 算子本身），',
    r'$\binom{V_1}{V_2}=G\binom{V^1}{V_2}$。': r'$\binom{V_1}{V_2}=G\binom{V^1}{V^2}$。',
    r'$\binom{V^1}{V_2}=G^{-1}\binom{V_1}{V_2}$。': r'$\binom{V^1}{V^2}=G^{-1}\binom{V_1}{V_2}$。',
    r'$V_\alpha=\sum_{\eta=1}^2g^{\alpha\eta}V_\eta$。': r'$V^\alpha=\sum_{\eta=1}^2g^{\alpha\eta}V_\eta$。',
    r'$\displaystyle\sum_{\eta=1}^2 V_{\alpha\eta}g^{\eta1}=b_\alpha{}^1$。': r'$\displaystyle\sum_{\eta=1}^2 b_{\alpha\eta}g^{\eta1}=b_\alpha{}^1$。',
    r'$u^\alpha(s,t)=u^\alpha(s)+V^\alpha(s)$。': r'$u^\alpha(s,t)=u^\alpha(s)+tV^\alpha(s)$。',
    r'$mx\'\'=-\nabla V=F\quad\text{（保守力）}.$': r'$mx\'\'=-\nabla V=F\quad\text{（保守力）}$；即 $F=m\,d^2x/dt^2$。',
    r'\frac{\partial F^1_{1\beta}}{\partial u^\gamma}-\frac{\partial\Gamma^1_{2\gamma}}{\partial u^\beta}': r'\frac{\partial\Gamma^1_{1\beta}}{\partial u^\gamma}-\frac{\partial\Gamma^1_{2\gamma}}{\partial u^\beta}',
    r'\frac{\partial F^1_{2\gamma}}{\partial u^\beta}': r'\frac{\partial\Gamma^1_{2\gamma}}{\partial u^\beta}',
    r'$\Gamma^\gamma_{\alpha\beta}\ne0\Longleftrightarrow$ 是外力。': r'$\Gamma^\gamma_{\alpha\beta}\ne0$ 只表示坐标表达中的等效惯性项可能出现；它不等价于存在真实外力（例如平面极坐标中 $\Gamma\ne0$ 仍可无外力）。',
    r'2\Gamma^1_{12}(u^1)\x27(u^2)\x27+\Gamma^2_{22}': r'2\Gamma^2_{12}(u^1)\x27(u^2)\x27+\Gamma^2_{22}',
    r'\Gamma^2_{11}=g^{2\eta}=\frac1{c^2}\cdot(-v)=-\frac v{c^2}.': r'\Gamma^2_{11}=g^{2\eta}\Gamma_{\eta11}=g^{22}\Gamma_{211}=\frac1{c^2}(-v)=-\frac v{c^2}.',
}
for old, new in repls.items():
    if old in t:
        t = t.replace(old, new)

# A few source lines are not wrapped in dollar delimiters, so normalize them
# explicitly as well.
t = t.replace("F(t,x,x')=m\\frac{dx^2}{dt^2}.", "F(t,x,x')=m\\frac{d^2x}{dt^2}.")
t = t.replace(r'\frac{\partial F^1_{1\beta}}', r'\frac{\partial\Gamma^1_{1\beta}}')
t = t.replace(r'\frac{\partial F^1_{2\gamma}}', r'\frac{\partial\Gamma^1_{2\gamma}}')
t = t.replace(r'\binom{V_1}{V_2}=G\binom{V^1}{V_2}', r'\binom{V_1}{V_2}=G\binom{V^1}{V^2}')
t = t.replace(r'\binom{V^1}{V_2}=G^{-1}\binom{V_1}{V_2}', r'\binom{V^1}{V^2}=G^{-1}\binom{V_1}{V_2}')
t = t.replace(r'V_\alpha=\sum_{\eta=1}^2g^{\alpha\eta}V_\eta', r'V^\alpha=\sum_{\eta=1}^2g^{\alpha\eta}V_\eta')
t = t.replace(r'\sum_{\eta=1}^2 V_{\alpha\eta}g^{\eta1}=b_\alpha{}^1', r'\sum_{\eta=1}^2 b_{\alpha\eta}g^{\eta1}=b_\alpha{}^1')
t = t.replace(r'u^\alpha(s,t)=u^\alpha(s)+V^\alpha(s)', r'u^\alpha(s,t)=u^\alpha(s)+tV^\alpha(s)')
t = t.replace(r'2\Gamma^1_{12}(u^1)\x27(u^2)\x27+\Gamma^2_{22}', r'2\Gamma^2_{12}(u^1)\x27(u^2)\x27+\Gamma^2_{22}')
t = t.replace(r'\Gamma^2_{11}=g^{2\eta}=\frac1{c^2}\cdot(-v)=-\frac v{c^2}.', r'\Gamma^2_{11}=g^{2\eta}\Gamma_{\eta11}=g^{22}\Gamma_{211}=\frac1{c^2}(-v)=-\frac v{c^2}.')

# Keep multiline curvature formulas on one TeX line.
t = t.replace(r'\nabla_X\n' + r'\nabla_Y', r'\nabla_X\nabla_Y')
t = t.replace(r'\nabla_Y\n' + r'\nabla_X', r'\nabla_Y\nabla_X')
t = re.sub(r'(\\nabla_[XY])\s*\n\s*(\\nabla_[XY])', r'\1\2', t)
t = re.sub(r'(\\nabla_Y)\s*\n\s*(\\nabla_X)', r'\1\2', t)
t = t.replace(r'=dn\cdot\big(\underbrace{(n_u+c\,r_u)}_{a}\,du+\underbrace{(n_v+r_v)}_{b}\,dv\big)',
              r'=dr\cdot\bigl(\underbrace{(n_u+c\,r_u)}_{a}\,du+\underbrace{(n_v+c\,r_v)}_{b}\,dv\bigr)')
t = t.replace(r'\partial L}{\partial y\prime', r'\partial L}{\partial y\prime')
t = t.replace("\\frac d{dx}\\left(\\frac{\\partial L}{\\partial y\\prime}\\right)", "\\frac d{dx}\\left(\\frac{\\partial L}{\\partial y'}\\right)")
t = t.replace("不妨取 $\\displaystyle\\eta(x)=\\frac{\\partial}{\\partial y}-\\frac d{dx}\\left(\\frac{\\partial L}{\\partial y'}\\right)$，", "对任意满足端点为零的扰动 $\\eta$ 使用基本引理（不把 $\\eta$ 取成 Euler 算子本身），")
t = t.replace(r'F^1_{1\beta}', r'\Gamma^1_{1\beta}')
t = t.replace(r'F^1_{2\gamma}', r'\Gamma^1_{2\gamma}')
t = t.replace(r'2\Gamma^1_{12}(u^1)\x27(u^2)\x27', r'2\Gamma^2_{12}(u^1)\x27(u^2)\x27')
t = t.replace(r"(u^2)''+\Gamma^2_{11}((u^1)')^2+2\Gamma^1_{12}", r"(u^2)''+\Gamma^2_{11}((u^1)')^2+2\Gamma^2_{12}")
t = t.replace(r'\frac{\partial F^1_{1\beta}}', r'\frac{\partial\Gamma^1_{1\beta}')
t = t.replace(r'\frac{\partial F^1_{2\gamma}}', r'\frac{\partial\Gamma^1_{2\gamma}')
t = t.replace(r'不是 \(\Gamma^1_{1\beta}\) 或 \(\Gamma^1_{2\gamma}\)', r'不是 \(F^1_{1\beta}\) 或 \(F^1_{2\gamma}\)')
t = t.replace(r'Y|_U=\sum X^\beta', r'Y|_U=\sum Y^\beta')
t = t.replace(r'Y|_U=\sum X^\beta', r'Y|_U=\sum Y^\beta')
t = t.replace(r'\(D_{f\cdot X}=fD_XY\)', r'\(D_{fX}Y=fD_XY\)')
t = re.sub(r'(\\nabla\\cdot B)\s*\n\s*\$\$', r'\1=0\\quad\\text{（原稿此处停笔，按 Maxwell 标准式补全）}\n$$', t)

# Maxwell's third equation is visibly unfinished in the source; the study guide
# labels the standard completion instead of leaving a broken command.
t = t.replace(r'\nabla\cdot B\n$$', r'\nabla\cdot B=0\quad\text{（原稿此处停笔，按 Maxwell 标准式补全）}\n$$')

def add_page_note(page: int, note: str) -> None:
    global t
    marker = f'**复核补充（第 {page} 页）**'
    if marker in t:
        return
    nxt = t.find(f'\n## 第 {page+1} 页') if page < 67 else t.find('\n## 独立复核修订记录')
    if nxt < 0:
        raise RuntimeError(f'missing page boundary {page}')
    t = t[:nxt] + f'\n{marker}\n\n{note.strip()}\n' + t[nxt:]

add_page_note(23, r'''**本页复核订正。** 由 \(\mathrm{II}=c\mathrm I\) 得
\[
dr\cdot\bigl((n_u+c r_u)du+(n_v+c r_v)dv\bigr)=0,
\]
两组系数分别为 \(a,b\)；这里第二项含 \(c r_v\)，且外积对象是 \(dr\)，不是 \(dn\)。''')
add_page_note(24, r'''**本页复核订正。** 法向导数系数满足 \(D^\gamma_\beta=-b^\gamma_\beta\)，矩阵记号下为 \(D=-G^{-1}B\)；不能把它直接写成 \(\mathrm{II}^{-1}\)。''')
add_page_note(25, r'''**本页复核订正。** Rayleigh 商的二次项必须对两个指标求和：\(\sum_{i,j}\lambda_i x_i x_j f(v_i,v_j)\)，在正交特征基下才化为 \(\sum_i\lambda_i x_i^2\)。''')
add_page_note(27, r'''**本页复核订正。** 混合偏导相等给出 \(M=b_{21}=b_{12}\)；原黑线容易被读成减号，但不能由此推出一般曲面的 \(M=0\)。''')
add_page_note(28, r'''**本页复核订正。** 降指标时 \(w_i=\sum_jg_{ij}v^j\)，固定的是自由指标 \(i\)，求和指标应为 \(j\)。''')
add_page_note(29, r'''**本页复核订正。** 测地线判别中的文字应为“主法向量与曲面法向量处处平行，或为直线”；穿孔平面例为 \(\mathbb R^2\setminus\{0\}\)。''')
add_page_note(30, r'''**本页复核订正。** 对固定 \(\beta\)，矩阵式统一写成
\(\binom{n_\beta\cdot r_1}{n_\beta\cdot r_2}=I\binom{D^1_\beta}{D^2_\beta}=-\binom{b_{\beta1}}{b_{\beta2}}\)，再由 \(D^\gamma_\beta(r_\gamma\cdot r_\xi)\) 求分量。''')
add_page_note(32, r'''**本页复核订正。** 端点条件是 \(y(x_1)=y(x_2)=0\)，分部积分后的 Euler 项含 \(\partial L/\partial y'\)；应对任意端点为零的扰动使用基本引理。''')
add_page_note(33, r'''**本页复核订正。** 变分族为 \(u^\alpha(s,t)=u^\alpha(s)+tV^\alpha(s)\)，而升指标的矩阵关系应保持 \((V^1,V^2)^T=G^{-1}(V_1,V_2)^T\)。''')
add_page_note(35, r'''**本页复核订正。** 牛顿项是 \(F=m\,d^2x/dt^2\)。Maxwell 的第三式原板书停在 \(\nabla\cdot B\)，学习稿注明按标准式补为 \(\nabla\cdot B=0\)。''')
add_page_note(36, r'''**本页复核订正。** 曲率矩阵偏导中的字形是 Christoffel 符号：\(\partial\Gamma^1_{1\beta}/\partial u^\gamma\) 与 \(\partial\Gamma^1_{2\gamma}/\partial u^\beta\)，不是 \(F^1_{1\beta}\) 或 \(F^1_{2\gamma}\)。''')
add_page_note(37, r'''**本页复核订正。** \(\Gamma\ne0\) 是坐标表达中的等效惯性项提示，不是“存在真实外力”的充要条件；真实受力还要结合运动方程和坐标选择判断。''')
add_page_note(41, r'''**本页复核订正。** 计算应保留被求和的分量：\(\Gamma^2_{11}=g^{2\eta}\Gamma_{\eta11}=g^{22}\Gamma_{211}=-v/c^2\)。''')
add_page_note(43, r'''**本页复核订正。** 第二条测地线分量方程的混合项是 \(2\Gamma^2_{12}(u^1)'(u^2)'\)，上标必须与该方程的左端一致。''')

p.write_text(t.rstrip() + '\n')
proj = Path('work/notes-86e9d9c07ea94a6f/notes/DG/project/study-notes.md')
proj.write_text(p.read_text())
print('applied review fixes')
