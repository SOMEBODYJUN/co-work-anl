from pathlib import Path

p=Path('output/DG/study-notes.md')
t=p.read_text()
# Remove internal handoff comments and the old runtime note between pages 7 and 8.
lines=t.splitlines()
out=[]
skip_runtime=False
for line in lines:
    if line == '---' and len(out) >= 2 and out[-1].startswith('〔承接第 6 页页末'):
        skip_runtime=True
        continue
    if skip_runtime:
        if line == '## 第 8 页':
            skip_runtime=False
            out.append(line)
        continue
    if line.startswith('<!-- DG-'):
        continue
    out.append(line)
t='\n'.join(out)+'\n'

def replace_once(old,new):
    global t
    if old not in t:
        raise SystemExit('pattern not found: '+old[:80])
    t=t.replace(old,new,1)

replace_once(
'''$$\nL=\\int_0^1\\frac{\\sqrt{\\left(\\frac{dt}{dt}\\right)^2}\\,dt}{t^2}=\\infty.\n$$\n\n接近实轴，$L$ 越大。''',
'''$$\nL=\\int_0^1\\frac{\\sqrt{\\left(\\frac{dt}{dt}\\right)^2}\\,dt}{t^2}=\\infty.\n$$\n\n接近实轴，$L$ 越大。\n\n<span style="color:#1565c0">蓝色订正：</span>在竖直线 $z=x_0+it$ 上，$ds=|dt|/t$，所以从高度 $1$ 到高度 $\\varepsilon$ 的真实弧长是 $\\int_{\\varepsilon}^{1}dt/t=-\\log\\varepsilon\\to\\infty$。原稿的 $dt/dt$ 只保留为原笔；不能把它当成双曲弧长的速度。''')
replace_once('''$$\nds=\\frac{4(dx^2+dy^2)}{(1-(x^2+y^2))^2}=\\frac{4|dw|^2}{(1-|w|^2)^2}.\n$$\n\n仍是等温坐标。''',
'''$$\nds^2=\\frac{4(dx^2+dy^2)}{(1-(x^2+y^2))^2}=\\frac{4|dw|^2}{(1-|w|^2)^2}.\n$$\n\n因此弧长元为 $ds=2|dw|/(1-|w|^2)$，仍是等温坐标；原稿的 $ds$ 写法保留在保真转写中。''')
replace_once('''\\Gamma^\\gamma_{\\alpha\\beta}\nne0\\) 的几何解释是曲面的平行移动与欧氏平行移动差多少。''',
'''$\\Gamma^\\gamma_{\\alpha\\beta}\\ne0$ 的几何解释是曲面的平行移动与欧氏平行移动差多少。''')
replace_once('''$$\n\\frac{du^\\alpha}{ds}+\\left(\\sum_{\\beta,\\gamma}\\Gamma^\\alpha_{\\beta\\gamma}X^\\beta\\frac{du^\\gamma}{ds}\\right)\n\\quad\\text{（原稿未写完）}.''',
'''$$\n\\frac{du^\\alpha}{ds}+\\left(\\sum_{\\beta,\\gamma}\\Gamma^\\alpha_{\\beta\\gamma}X^\\beta\\frac{du^\\gamma}{ds}\\right)\n\\quad\\text{（原稿未写完）}.\n$$\n\n<span style="color:#1565c0">蓝色订正：</span>测地线取 $X=\\dot\\gamma$，所以完整方程应为\n$$\n\\frac{d^2u^\\alpha}{ds^2}+\\sum_{\\beta,\\gamma}\\Gamma^\\alpha_{\\beta\\gamma}\\frac{du^\\beta}{ds}\\frac{du^\\gamma}{ds}=0.\n$$\n原稿的括号项仍照录，但不能把一般的 $X^\\beta$ 当成第二个速度因子。''')
replace_once('''（1）$D_{f\\cdot X}=fD_XY$。（原式左边未写 $Y$。）''',
'''（1）$D_{f\\cdot X}=fD_XY$。（原式左边未写 $Y$。）\n\n<span style="color:#1565c0">蓝色订正：</span>完整写法是 $D_{fX}Y=fD_XY$，或把它理解为算子恒等式 $D_{fX}=fD_X$。''')
replace_once('''则 \\$\\nabla_v X=\\lim_{t\\to0}\\frac{\\widetilde X(t)-X(p)}{t}.''',
'''则 \\$\\nabla_v X=\\lim_{t\\to0}\\frac{\\widetilde X(t)-X(p)}{t}.''') if False else None
# Repair the page 56 split and state the transport equation in a complete form.
t=t.replace('''$$\n\\nabla_v X=\\lim_{t\\to0}\\frac{\\widetilde X(t)-X(p)}{t}.''','''$$\n\\nabla_v X=\\lim_{t\\to0}\\frac{\\widetilde X(t)-X(p)}{t}.''')
replace_once('''$$\n\\nabla_v X=\\lim_{t\\to0}\\frac{\\widetilde X(t)-X(p)}{t}.''',
'''$$\n\\nabla_v X=\\lim_{t\\to0}\\frac{\\widetilde X(t)-X(p)}{t}.\n$$\n\n这里 $\\widetilde X(t)=\\Pi_{\\gamma(t)\\leftarrow p}X(p)$，先把向量沿平行移动送回 $T_pM$ 再取差商；缺少这一步就不能相减。''')
replace_once('''$$\n=X^\\alpha\\left(\\frac{\\partial Y^\\beta}{\\partial u^\\alpha}\\frac{\\partial}{\\partial u^\\beta}+Y^\\beta D_{\\frac{\\partial}{\\partial u^\\alpha}}\\frac{\\partial}{\\partial u^\\beta}\\right).\n$$''',
'''$$\n=X^\\alpha\\left(\\frac{\\partial Y^\\beta}{\\partial u^\\alpha}\\frac{\\partial}{\\partial u^\\beta}+Y^\\beta D_{\\frac{\\partial}{\\partial u^\\alpha}}\\frac{\\partial}{\\partial u^\\beta}\\right).\n$$\n\n<span style="color:#1565c0">蓝色核正：</span>上一行应写 $Y|_U=\\sum Y^\\beta\\partial_{u^\\beta}$，不能把 $Y$ 的系数抄成 $X^\\beta$。因此\n$$\n(D_XY)^\\gamma=X^\\alpha\\frac{\\partial Y^\\gamma}{\\partial u^\\alpha}+\\Gamma^\\gamma_{\\beta\\alpha}X^\\alpha Y^\\beta.\n$$''')
replace_once('''$D_{\\dot\\gamma(t)}(X)=0$，测地线。''',
'''$D_{\\dot\\gamma(t)}(X)=0$，测地线。\n\n<span style="color:#1565c0">蓝色核正：</span>测地线的向量应取自身速度，完整写作 $D_{\\dot\\gamma}\\dot\\gamma=0$；任意平行向量场 $X$ 不自动是一条测地线。''')
replace_once('''$$\nR(X,Y)Z=\\nabla_X\\nabla_Y Z-\\nabla_Y\\nabla_X Z-\\nabla_{[X,Y]}Z.\n$$''',
'''$$\nR(X,Y)Z=\\nabla_X(\\nabla_Y Z)-\\nabla_Y(\\nabla_X Z)-\\nabla_{[X,Y]}Z.\n$$''')
replace_once('''$$\n\\nabla_X(\\nabla_Y Z)-\\nabla_Y\\nabla_X Z.\n$$''',
'''$$\n\\nabla_X(\\nabla_Y Z)-\\nabla_Y(\\nabla_X Z).\n$$\n\n在坐标基 $[\\partial_\\beta,\\partial_\\gamma]=0$ 下，曲率的分量展开包含 $X^\\beta Y^\\gamma Z^\\delta$，即\n$$\nR(X,Y)Z=X^\\beta Y^\\gamma Z^\\delta R^\\alpha{}_{\\delta\\beta\\gamma}\\,\\partial_\\alpha.\n$$''')
replace_once('''$$\n\\begin{aligned}\n&2\\pi-\\alpha_1+\\alpha_2+\\alpha_3\\\\\n&=(\\theta_1+\\theta_2+\\theta_3-\\pi).\n\\end{aligned}\n$$''',
'''$$\n\\begin{aligned}\n\\iint_D K\\,d\\sigma&=2\\pi-\\sum_i\\alpha_i,\\\\\n&=(\\theta_1+\\theta_2+\\theta_3-\\pi)\\quad\\text{（三角形的内角和减去 $\\pi$）}.\n\\end{aligned}\n$$''')
replace_once('''$$\n\\chi=v-e+f=2.\n$$''',
'''$$\n\\chi=v-e+f=2.\n$$\n\n<span style="color:#1565c0">蓝色说明：</span>上式是球面三角剖分的特例；闭合可定向曲面一般满足 $\\chi=2-2g$。''')
replace_once('''$$\n\\iint_S K\\,d\\sigma=2\\pi\\chi=4\\pi(1-0).\n$$''',
'''$$\n\\iint_S K\\,d\\sigma=2\\pi\\chi=4\\pi(1-g).\n$$\n\n原稿此处把球面特例写成 $4\\pi(1-0)$；学习稿改成一般闭曲面公式，取 $g=0$ 才得到球面的 $4\\pi$。''')
replace_once('''$$\n\\begin{aligned}\n&=\\iint K\\,d\\sigma=2\\pi-\\oint_C k_g\\,ds\\\\\n&\\qquad +\\\\\n&\\phantom{=}\\iint K\\,d\\sigma=2\\pi-\\int_{-C} k_g\\,ds\n\\end{aligned}\n$$''',
'''闭曲面可由两个带相反边界方向的片拼成。两片分别满足圆盘公式，边界项相消，因而\n$$\n\\iint_S K\\,d\\sigma=2\\pi\\chi(S)=4\\pi(1-g).\n$$\n这一步保留原稿的两片拼接图，同时把原稿未写完的等号链补成可核对的结论。''')
replace_once('''则可得，球面上无处处为负的度量。若不然\n\n$$\n\\iint -k(s)\\,d\\sigma=4\\pi.\n$$''',
'''则可得，球面上不能存在处处为负的高斯曲率。若不然令 $K=-k(s)<0$，则\n\n$$\n\\iint_S K\\,d\\sigma=-\\iint_S k(s)\\,d\\sigma<0,\n$$\n但球面 $g=0$ 的 Gauss–Bonnet 总曲率应为 $4\\pi$，矛盾。原稿的负号积分式保留为来源提示。''')
p.write_text(t.rstrip()+'\n')
