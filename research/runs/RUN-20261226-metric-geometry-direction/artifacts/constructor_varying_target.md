# CT-V v1 · 相同坐标下允许目标随步长改变

**candidate，尚未交叉复核，不在 C530–C532 内。** 沿用 [A2](../reports/adversary.md) 的平面场及符号。精确候选为存在 \(\epsilon>0,\eta>0,\kappa>0\) 与一个全局双 Lipschitz 光滑微分同胚 \(h\)，使对所有 \(4\le a\le4+\eta\) 和所有 \(t>0\)，
\[
 G_{a,t}=\frac{h\circ(I+tF_a)\circ h^{-1}-I}{t}
\]
均为 \(\kappa\)-强单调的极大单调算子，零点皆为原点。若成立，这些预解映射共用距离，但目标算子可以随步长改变。A1 的否定需要同一目标。

**推导。** 令 \(s=\log r\)，\(u(s)=e^{-s^2}-1\)，\(h(x)=Q(\epsilon u(\log\|x\|))x\)，\(h(0)=0\)。角修正的非常数部分在原点比任意幂次更快趋零，任意有限阶导数亦然，故整体光滑。剪切量 \(\epsilon u'\) 有界，正逆全局 Lipschitz。写 \(\rho_t^2=(1+t)^2+t^2\omega^2\)、\(\ell=\log\rho_t\)、\(\Delta=u(s+\ell)-u(s)\)。在复坐标中 \(G_{a,t}\) 乘以
\[
 c+i d=\frac{(1+t+it\omega)\exp(i\epsilon\Delta)-1}{t}.
\]
其对称导数的最小特征值为 \(L=c+c_s/2-\sqrt{c_s^2+d_s^2}/2\)。当 \(\epsilon=0,\ a=4\)，有 \(L=1-\operatorname{sech}^2s\)，仅 \(s=0\) 取零。此点 \(\omega=\omega_s=2\)，故
\[
 \left.\partial_\epsilon L\right|_{\epsilon=0,a=4,s=0}
 =-3\Delta-\left(\tfrac32+\tfrac1{2t}\right)\Delta_s.
\]
这里 \(\Delta=e^{-\ell^2}-1<0\)，\(\Delta_s=-2\ell e^{-\ell^2}(1+\ell_s)<0\)，因为 \(\ell_s=t^2\omega\omega_s/\rho_t^2\ge0\)。导数在 \(t\downarrow0\) 的极限为 1，在 \(t\to\infty\) 的极限为 3。对有界 \(s\) 邻域和 \(a\) 接近 4，\(t\downarrow0\) 时 \(\ell=t+O(t^2),\ \ell_s=O(t^2)\)，故 \(\Delta/t,\Delta_s/t\) 连续延拓。\(t\to\infty\) 时 \(u(s+\ell)\to-1,\ u'(s+\ell)\to0\)，亦连续延拓。用 \(t/(1+t)\in[0,1]\) 紧化，与 \(\epsilon=0,s=0\) 附近根号内有正下界，得到常数 \(\sigma,c_0,\epsilon_0>0\)，使 \(a=4,|s|\le\sigma,0\le\epsilon\le\epsilon_0\) 时 \(\partial_\epsilon L\ge c_0\)。

在所有 \(s\) 上，\(\omega,\omega_s\) 一致有界，\(u,u',u''\) 有界，故 \(t\le1\) 时 \(|\Delta|+|\Delta_s|\le Ct\)，大步长时两者有界。由复乘子及其导数得 \(|L(\epsilon)-L(0)|\le C'\epsilon\)，在 \(|s|\ge\sigma\) 用 \(L(0)\ge\tanh^2\sigma>0\)（\(a=4\)）取充分小固定 \(\epsilon>0\) 保证一致正性。将 \(a\) 从 4 向右小幅放宽，内段由上述紧化连续性保持正性，外段用 \(L(0)=1-(a/4)\operatorname{sech}^2s\) 与同一扰动上界。原点的导数为 \(I\)，全域沿直线积分给强单调。满射来自原 \(I+tF_a\) 满射，故极大。固定 \(a>4\) 时，A1 自动排除把所有这些目标替换为同一个极大单调关系。

**复核重点。** 确认两个端点的统一性、复乘子对 \(s\) 的导数、特征值公式、参数压缩次序，尤其 \(s\) 与 \(-\log t\) 同时趋于负无穷时外段估计不能使用局部紧化。
