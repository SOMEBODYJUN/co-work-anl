"""Apply visual-review corrections without overwriting the author's raw observations."""
import hashlib
import json
from pathlib import Path
import sys

from PIL import Image

project = Path(sys.argv[1])
manifest = json.loads((project / "manifest.json").read_text())
pages = {p["id"]: p for p in manifest["pages"]}
integration = project / "integration"
revised = integration / "pages"
revised.mkdir(parents=True, exist_ok=True)
increments = {}
artifacts = []
recoveries = []


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def update(page_id, label, **values):
    page = increments.setdefault(page_id, json.loads(
        (project / "proposals" / "author" / f"{page_id}.json").read_text()
    ))
    index, unit = next((i, u) for i, u in enumerate(page["units"], 1) if u["label"] == label)
    unit.update(values)
    return f"RA13-P{page_id[1:][-3:]}-U{index:03d}", unit


def recovered(page_id, label, text, crop_name, crop_box, choices, explanation, forward, reverse,
              reviewer="/root/ra13_recovery", open_issue=False):
    status = "unresolved" if open_issue else "readable"
    sid, unit = update(page_id, label, text=text, status=status, crop_id=crop_name)
    path = project / "recovery-crops" / f"{crop_name}-source.png"
    with Image.open(project / pages[page_id]["image"]["path"]) as original:
        original.convert("RGB").crop(crop_box).save(path)
    artifacts.append({
        "id": crop_name, "kind": "evidence", "format": "image",
        "path": path.relative_to(project).as_posix(),
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "source_crop": {"page_id": page_id, "bbox_px": crop_box},
    })
    x0, y0, x1, y1 = unit["bbox"]
    regions = [r["id"] for r in pages[page_id]["regions"]
               if x0 < r["bbox_px"][2] and r["bbox_px"][0] < x1
               and y0 < r["bbox_px"][3] and r["bbox_px"][1] < y1]
    evidence = [f"image:{x}" for x in [page_id] + regions] + [f"artifact:{crop_name}"]
    recoveries.append({
        "id": f"read-{crop_name}", "source_ids": [sid], "problem": label + "局部笔迹有竞争读法",
        "candidates": [{"id": str(i), "text": value, "evidence_ids": evidence} for i, value in enumerate(choices, 1)],
        "selected_candidate_id": "1" if not open_issue else None,
        "status": "unresolved" if open_issue else "resolved",
        "evidence_ids": evidence,
        "forward_validation": {
            "method": "将候选放回原文与后续论证核对正向可读性",
            "inputs": f"{page_id} 的「{label}」及相邻行",
            "result": forward, "status": "pass", "evidence_ids": evidence,
        },
        "backward_validation": {
            "method": "从后续公式或已明意义反推原行所需的用语",
            "inputs": f"{page_id} 的后文或跨页接续",
            "result": reverse, "status": "pending" if open_issue else "pass", "evidence_ids": evidence,
        },
        "return_to_image": {
            "region_ids": regions, "page_ids": [page_id], "evidence_ids": evidence, "observation": explanation,
        },
        "reviewer_id": reviewer, "session_id": reviewer,
    })


update("p0001", "简单函数积分",
       text=r"定义 $\displaystyle\int_E f\,dx=\sum_{j=1}^{\ell}c_jm_i(E_j)$。")
update("p0001", "Hypo 记号", text=r"$\operatorname{Hypo}(f)=\{(x,t);\,t\le f(x)\}$。")
recovered(
    "p0001", "非负简单函数上的泛函", r"Prop. $Z:S^+(E)\to\mathbb R$，满足。",
    "p0001-suffix", [1190, 2520, 1400, 2720], ["满足", "诱导"],
    "800 dpi 上首字水旁后见上横撇与回环，次字作足的草书形；回全页两条编号条件紧随其下。",
    "「满足」之后可直接承接非负线性与正规化两项条件；「诱导」缺少后续宾语。",
    "后文是由两条条件推导唯一表示式的结构，需要引出的是条件列表；与裁图笔画匹配。",
)
recovered(
    "p0003", "Lebegue 行", "Lebegue：$f$ 有界时，3 种等价。〔「时」据笔迹和语境恢复〕",
    "p0003-lebegue", [90, 1650, 1510, 1905], ["时", "的"],
    "800 dpi 可见左边轮廓近连写的日，右边笔画有下钩。1200 dpi 复读仍有草书连带，采用证据更强的「时」。数字 3 和「种等价」清楚。",
    "「有界时」给出等价的适用条件；「有界的 3 种等价」须另补名词才能接续。两种候选有相同数学上下文，语法相容度不同。",
    "由上一行讨论两种定义、此行另记有界条件，往回读作时间／条件连词较顺；本页没有足够信息推断指哪三种。",
)
recovered(
    "p0006", "非负半轴的 Lebesgue 测度",
    r"$(0,\infty)$ 上 b〔原稿缩记形似 b，按公式指 Lebesgue 测度〕测度记为 $\lambda$。",
    "p0006-measure", [907, 340, 1672, 478], ["b 形测度缩记，语境所指为 Lebesgue 测度", "数字 6"],
    "750 与 1200 dpi 裁图显示一个长上伸、下部连成环的单一字形，忠实录 b 形而不补写未见的其他字母。紧随「测度记为 λ」。",
    "取非负常值 c，阈值曲线积分是 c·m(E)，非负半轴上长度测度给出相同面积。",
    "取 0<m(E)<∞ 的常值例，从面积公式推出 λ((0,c))=c；为通常 Lebesgue 测度的长度规范，排除把 b 形当数值 6。",
)
recovered(
    "p0007", "有限测度旁注", "倒过来测度有限才对。",
    "p0007-reverse", [260, 1180, 1000, 1365], ["倒过来", "仍过来"],
    "800 dpi 三字和其后「测度有限才对」连续可见；回全页，上方是单调且依测度收敛的 Cor.，下方另起 Riesz 旁注。",
    "将 a.e. 收敛推出依测度收敛的方向与上文互换，有限测度足以控制误差尾并集。",
    "无限测度上递增的区间示性函数可逐点趋于 1 而不依测度趋于 1，证实原旁注是在限制反向。",
)
update("p0008", "可测性与加权测度旁注", label_override="可测性与抽象测度旁注",
       text=r"且易验证 $E_{n,i}$ 可测，（这个定理对抽象测度也成立）。")
update("p0009", "第二次测度夹逼", text=r"$m(G_{i,j})\subset m(E_{n_{k_j},i})\subset m(E_i)$。")
recovered(
    "p0012", "未设有界或有限收敛的原因",
    "但为什么我看〔据语境恢复，原字见裁图〕都没有有界和收敛呢？",
    "p0012-margin", [115, 300, 1685, 565], ["看", "系", "这", "总"],
    "800/1200 dpi 局部同时留有上部连写折笔与下部带内笔的轮廓，容许「看」的手目连写。未将缺少清晰横画的低置信近读说成唯一字形。",
    "「我看都没有」是可承接老师前页定理的课堂口语。「我系都没有」将主语改成院系，附近没有相关语境；「我这都没有」在笔形上缺辶长捺。",
    "前页的非负级数确实没有另列统一有界或收敛到有限值的条件；反读能确定疑问全义与问号边界，不能单靠数学排除所有口语候选。",
    reviewer="/root/ra13_second",
)

update("p0003", "零扩张的简单函数",
       text=r"$S_{f\chi_A}(A)=\{\varphi\in S^+(E):\psi\le f\chi_A$（原行无右大括号）。")
update("p0010", "组合有限个水平层",
       text=r"令 $\displaystyle F_n=\bigcup_{i=1}^{\ell}E_{n,i}\subset\bigcup_{i=1}^{\ell}E_i=E$。")
update("p0010", "用阈值集估计积分",
       text=r"$\displaystyle\int_E f_n\,dx\ge\int_{F_n}f_n\,dx=\sum_i\int_{E_{n,i}}f\,dx\ge\sum_{i=1}^{\ell}\int_{E_{n,i}}\alpha c_i\,dx$。")
update("p0010", "单调非负序列",
       text=r"$f_n$ 对 $n$ 递增，非负可测，就有积分极限。")

update("p0005", "零测集旁注", text="在零测集上可以谈任意。")
update("p0011", "再次写逐点等式",
       text=r"$\displaystyle\lim_{n\to\infty}\varphi_n(x)=f(x)$，且 $\lim\psi(x)=g$。")

update("p0008", "数列收敛的子列刻画",
       text=r"$a_n\to a\iff a_n$ 的任意子列 $a_{n_k}$ 有 $a_{n_{k_j}}\to g$。")
update("p0009", "点态收敛导出最终的严格下界",
       text=r"由 (△) 可知，$\exists j(x)$ s.t. $f_{n_k}(x)>\alpha c_i\quad\forall j\ge j(x)$。")
update("p0009", "再夹住单个阈值集",
       text=r"且 $G_{i,j}\subset E_{n_{k_j}}\subset E_i$。")

for page_id, page in increments.items():
    write(revised / f"{page_id}.json", page)
write(integration / "audit-evidence.json", {"artifacts": artifacts, "recoveries": recoveries})
