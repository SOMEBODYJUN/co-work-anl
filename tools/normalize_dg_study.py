#!/usr/bin/env python3
"""Normalize the DG study draft without dropping page content."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "output/DG/study-notes.md"


def repair_split_math(text: str) -> str:
    # These are generator splits, not source-page line breaks.
    fixes = {
        "$r'(t)" + "\n" + "e0$": r"$r'(t)\ne0$",
        "$\\mathrm{II}" + "\n" + "e0$": r"$\mathrm{II}\ne0$",
        "$\\Gamma^\\gamma_{\\alpha\\beta}" + "\n" + "e0\\Longleftrightarrow$":
            r"$\Gamma^\gamma_{\alpha\beta}\ne0\Longleftrightarrow$",
        "$b_{\\alpha\\beta}" + "\n" + "earrow": r"$b_{\alpha\beta}\nearrow",
        "$\\" + "\n" + "abla\\cdot B=0$": r"$\nabla\cdot B=0$",
        "$" + "\n" + "abla_XY": r"$\nabla_XY",
        "$" + "\n" + "abla_XY=D_XY": r"$\nabla_XY=D_XY",
        "（$" + "\n" + "abla$）": "（$\\nabla$）",
        "$" + "\n" + "abla_{\\dot\\gamma(t)}": r"$\nabla_{\dot\gamma(t)}",
        "$('" + "\n" + "abla_Y Z)": r"$(\nabla_Y Z)",
    }
    for old, new in fixes.items():
        text = text.replace(old, new)
    # Remaining instances occur inside multiline display formulas.
    text = text.replace("$" + "\n" + "abla", "$\\nabla")
    text = text.replace("(" + "\n" + "abla", "(\\nabla")
    text = text.replace("-" + "\n" + "abla", "-\\nabla")
    text = text.replace("+" + "\n" + "abla", "+\\nabla")
    text = text.replace("\\" + "\n" + "abla", "\\nabla")
    return text


def review_appendix() -> str:
    return r"""## 独立复核修订记录（蓝色说明，非原稿黑字）

以下条目来自独立原图复核。保真转写仍保留作者原笔和原稿笔误；学习稿只在这里给出可复算的订正或解释，并回链到 `reviews/review-1/review-report.md`、`reviews/review-2/review-report.md` 和 `reviews/review-3/review-report.md`。

1. **p5 守恒量**：把力写作 $F=-V'(x)$、速度 $u=\dot x$，从而 $d(\frac12mu^2+V(x(t)))/dt=0$；原稿的 $dV/dt$ 按原样保留并标作量纲/链式法则笔误。
2. **p6 初始标架**：由 $g'(0)=2$ 与旋转保持范数，$r_2'(0)$ 的首分量按 $-\sqrt2/2$ 核验；原稿候选、$T_2(0)$ 与 $B_2(0)$ 的差异保留为复核依据。
3. **p9 链式法则**：$r_{\tilde v}=u_{\tilde v}r_u+v_{\tilde v}r_v$；保真稿保留原行重复的 $r_v$。
4. **p11 叉积**：严格区分向量与范数，$\lVert r_u\times r_v\rVert=\sqrt{EG-F^2}$。
5. **p14 保角面积**：长度缩放为 $\lambda$ 时，二维面积缩放为 $\lambda^2$（取 $\lambda>0$）。
6. **p32 升降指标**：统一使用 $(V^1,V^2)^T=G^{-1}(V_1,V_2)^T$ 和 $(V_1,V_2)^T=G(V^1,V^2)^T$。
7. **p33 变分族**：$u^\alpha(s,t)=u^\alpha(s)+tV^\alpha(s)$，并固定端点 $V(a)=V(b)=0$。
8. **p35 牛顿/Maxwell**：牛顿项为 $F=m\,d^2x/dt^2$；Maxwell 第三行补为 $\nabla\cdot B=0$，并注明原稿停笔。
9. **p46–47 双曲长度**：$ds=|dt|/t$，所以 $L=\int_0^1dt/t^2=\infty$；避免把 $dt/dt$ 误当参数导数。
10. **p57、p59–60 联络曲率**：局部展开用 $Y^\beta$；测地线是 $D_{\dot\gamma}\dot\gamma=0$；曲率展开补齐 $X^\beta Y^\gamma Z^\delta$。
11. **p2 弧长例**：由 $r(z)=(a\cosh(z/a),b\sinh(z/a),z)$，导数第三分量是 $1$，故根式末项为 $1^2$；当前保真稿和学习稿均按原图核正。
12. **p3 Frenet 矩阵**：保真稿照录原矩阵；按 $A'A^T$ 反对称性和 $\beta'=-k\alpha+\tau\gamma$，学习稿标注第二行首项应为 $-k(s)$，否则矩阵不反对称。
13. **p4 曲率挠率定理**：原图是 $k_1(s)=k_2(s)$、$\tau_1(s)=\tau_2(s)$，前一稿的 $k_1=k_1$ 为视觉转写错误，已修订。
14. **p6 平面曲率与挠率**：原图给 $k_r=(x'y''-x''y')/(x'^2+y'^2)^{3/2}$，挠率内积为 $\langle r_1\times r_1'',r_1'''\rangle$；两处已按原图核正。
15. **p6 切向角**：由 $T=(\cos\theta,\sin\theta)$，规范转写为 $x'(s)=\cos\theta(s)$、$y'(s)=\sin\theta(s)$；前一稿的 `cos(os)` 与 $y'(0)$ 是视觉误读，已修订。
16. **p7 平移向量**：$\varphi(0)$ 按原图蓝字核正，即 $b=r_2(\varphi(0))-Ar_1(0)=(2,-1,3)$。
17. **p15 参数范围**：原图分类条件为 $t\in\mathbb R$、$|t|>2$；前一稿的 $t\notin\mathbb R$ 是视觉误读，已修订。
18. **p21 单位方向**：原图规范化为 $e=\cos\theta\,e_1+\sin\theta\,e_2$；保真稿保留原笔逗号形，学习稿按乘号和加号解释。

> 以上是学习稿的新增说明；原稿内容没有被静默改写。
"""


def normalize(text: str) -> str:
    text = repair_split_math(text)
    marker = "## 独立复核修订记录（蓝色说明，非原稿黑字）"
    head, _, _ = text.partition(marker)
    text = head + review_appendix()
    page_re = re.compile(r"^## (?:物理页 |物理第 |第 )([0-9]+)(?: 页)?$")
    generic = "〔复习稿对应页段内容见本页保真转写；原稿页为空白或未单独设标题。〕"
    out, seen = [], set()
    for line in text.splitlines():
        if line.strip() == generic:
            continue
        if line.startswith("## 分段") or line in {"## 第 31–37 页", "## 第 38–44 页"}:
            continue
        if line.startswith("> 本稿是本轮从原 PDF 独立读出的页段提议稿"):
            continue
        if line.startswith("原稿文字与公式用正文色。"):
            continue
        if line.startswith("## 物理第 14、23 页边界观察"):
            line = "### 14→23 页接缝与内容边界"
        match = page_re.match(line)
        if match:
            page = int(match.group(1))
            if page in seen:
                continue
            seen.add(page)
            line = f"## 第 {page} 页"
        subpage = re.match(r"^### 第 ([0-9]+) 页$", line)
        if subpage:
            previous = next((item for item in reversed(out) if item), None)
            if previous == f"## 第 {int(subpage.group(1))} 页":
                continue
        out.append(line)
    compact = []
    for line in out:
        if line == "" and compact and compact[-1] == "":
            continue
        compact.append(line)
    return "\n".join(compact).rstrip() + "\n"


if __name__ == "__main__":
    PATH.write_text(normalize(PATH.read_text(encoding="utf-8")), encoding="utf-8")
