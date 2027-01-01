"""从独立快照得到对照后的两稿输入。所有原图恢复和新增订正分栏。"""
from pathlib import Path
def update(p,*pairs):
    f=Path(f'p{p:03}.txt')
    s=(Path('independent')/f).read_text()
    for old,new in pairs:
        assert old in s,(p,old)
        s=s.replace(old,new,1)
    f.write_text(s)
update(31,
('线性无关只保证','此处需有对称性 $\\partial_j e_i=\\partial_i e_j$。对 $C^2$ 参数曲面的坐标标架，混合偏导可交换，故满足它。换成任意活动标架就需另行验证。线性无关本身保证'))
update(32,
('〔沿变变量求导〕','〔沿扰动变量求导〕'),
('以下取 $L,y$ 为 $C^2$','以下设 $L$ 在所涉三元组的邻域内为 $C^2$，$y$ 为 $C^2$'),
('由连续性有内部闭区间','由连续性可取内含于 $(x_1,x_2)$ 的闭区间'))
update(33,
('Fréchet 导数〔','Frechet 导数〔'),('Gâteaux 导数〔','Gateaux 导数〔'),
('赋范空间中，Fréchet','这里对应 Fréchet 导数与 Gâteaux 导数。赋范空间中，Fréchet'),
('这里的“弱导数”沿用原旁注。','原旁注中“弱导数”意指逐方向求导，需与偏微分方程里用分部积分定义的弱导数区分。'))
update(34,
('得出方程，为临界〔条件〕','得出方程，为临界的'),
('相乘求迹即 $2H=\\operatorname{div}P$（先把第一矩阵取逆）','用第一矩阵的逆 $I_2-\\nabla u(\\nabla u)^T/W^2$ 左乘第二矩阵，取迹即 $2H=\\operatorname{div}P$'),
('对同边界图形，','对同边界图形，取 $v=u$ 于 $\\partial\\Omega$，由柯西不等式有 '),
('闭曲面上或固定边值时，','对光滑闭曲面，或对有光滑边界的紧曲面并固定边值，'))
update(35,
('这里要**升**第一个指标','这里要**升**第一个指标'),
('令 $F$ 为 $C^2$，','标架三列线性无关，因此 $F$ 可逆。令 $F$ 为 $C^2$，'),
('是个 $2\\times 2$ 的矩阵。','是个 $2\\times 2$ 的矩阵。\n'+r'+|补证 · 其余三个块|左下块给出 $\partial_\gamma q_\beta^T+q_\gamma^TC_\beta=\partial_\beta q_\gamma^T+q_\beta^TC_\gamma$。右上块两边同时去负号得到 $\partial_\gamma P_\beta+C_\gamma P_\beta=\partial_\beta P_\gamma+C_\beta P_\gamma$。这两式分别写出 Codazzi 条件及其升标形式。确实，由 $\partial_\gamma G=C_\gamma^TG+GC_\gamma$ 和 $q_\beta=GP_\beta$，左下块转置并代入后，含 $C_\gamma^TG P_\beta$ 与 $C_\beta^TG P_\gamma$ 的项在两边抵消。右下块要求 $q_\gamma^TP_\beta=q_\beta^TP_\gamma$，由 $G^{-1}$ 对称立得。'))
update(36,
(r'\frac{\partial\Gamma^1_{1\beta}}',r'\frac{\partial F^1_{1\beta}}'),
(r'\frac{\partial\Gamma^1_{1\beta}}',r'\frac{\partial F^1_{1\beta}}'),
(r'\frac{\partial\Gamma^1_{2\gamma}}{\partial u^\beta}+\Gamma',r'\frac{\partial F^1_{2\gamma}}{\partial u^\beta}+\Gamma'),
(r'K=GR^\cdot{}_{\cdot\beta\gamma}',r'K=GR^1{}_{1\beta\gamma}'),
('第一项类 $F$ 的笔形指 $\\Gamma$。','偏导分子中的 $F$ 形笔画对应矩阵里的 $\\Gamma$。'),
('原来的混合分量未必为零。','原来的混合分量未必为零。\n'+r'+|辨析 · 矩阵与高斯曲率的号数|原稿用 $K$ 表示下降后的矩阵，右侧却只写了一个分量。应对固定的 $\beta,\gamma$ 取整个矩阵 $R_{\beta\gamma}=(R^\delta{}_{\alpha\beta\gamma})_{\delta,\alpha}$ 再左乘 $G$。设 $B=(b_{\alpha\beta})$。按本页次序，$R_{1221}=b_{11}b_{22}-b_{12}b_{21}=\det B$，$R_{1212}=-\det B$。形算子矩阵为 $G^{-1}B$，故标量高斯曲率 $K_{\mathrm G}=\det(G^{-1}B)=R_{1221}/\det G=-R_{1212}/\det G$。若交换定义中的最后两个指标，符号同时翻转。'))
update(37,
('这里比较相同位置','内蕴自由运动可以在坐标平面上呈弯曲轨迹，平直情形也可以恰为直线。这里比较相同位置'),
('两步确定一支解。置','两步确定一个候选函数，已知它满足第二个方程。置'),
('才可消去它得到矩阵等式。','才可消去它得到矩阵等式。\n'+r'+|说明 · 矩阵乘在何处|第 35 页的标架方程中 $A_\beta$ 乘在右边。将 $F$ 转置得 $\partial_\beta F^T=A_\beta^TF^T$。对 $F^T$ 的每一列应用本页方法时，取 $t=u^\beta,s=u^\gamma$，$A=A_\beta^T,B=A_\gamma^T$。将本页相容式转置，就回到第 35 页的乘法顺序。'))
