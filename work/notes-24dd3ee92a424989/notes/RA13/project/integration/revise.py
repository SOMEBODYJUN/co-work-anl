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

update("p0001", "泛函唯一性",
       text=r"则 $\displaystyle Z(f)=\sum_{j=0}^{k}c_i m(E_i)$，唯一的形式。")
update("p0002", "逐层分割",
       text=r"找到 $E_i=(A\cap E_i)\mathbin{\dot\cup}(B\cap E_i)$。")
update("p0002", "路线一：公共细分", text="① 细分化单调性。〔末三字按草书近读，另有「简明性」异读〕")
update("p0003", "检验定义", text="请验证定义是良定义。〔前半连笔近读，原行两次写「定义」〕")
update("p0004", "几乎处处相等",
       text=r"(or: $f=g$ a.e. 于 $E$，则 $\displaystyle\int_E f=\int_A g$。)")
update("p0004", "Markov 不等式",
       text=r"$\displaystyle m\bigl(E\mathopen{[}f\ge c\mathclose{)}\bigr)\le\frac1c\int_c f\,dx$。〔阈值条件右括号原形近弧〕")
update("p0005", "有限积分意味着几乎处处有限",
       text=r"(6) 若 $\displaystyle\int_E f\,dx<+\infty$，则 $f<+\infty$ a.e. 于 $E$，有限。")
update("p0006", "阈值分布与下图集的乘积测度",
       text=r"$\displaystyle\int_Ef\,dm=\int_0^\infty m\bigl(E\mathopen{[}f>t\mathclose{)}\,dt\bigr)=m\times\lambda\,(\operatorname{Hypo}(f))$。〔原稿阈值条件右括号为弧形，$dt$ 在 $m$ 的外括号内〕")
update("p0008", "目标下极限",
       text=r"下证 $\displaystyle\int_E f\,dx\le\liminf_{n\to\infty}\int_E f\,dx$。〔右端极限与积分之间另有一笔形似 $f$，末项无 $n$〕")
update("p0009", "点属于阈值集合的下极限",
       text=r"$\displaystyle x\in\bigcup_{j=1}^{\infty}\bigcap_{r\ge j}E_{f_{n_{k_r}},i}$。〔原行阈值集下标写有 $f$〕")
update("p0009", "从逐点结论得到包含",
       text=r"则 $\displaystyle E_i\setminus N\subset\bigcup_{j=1}^{\infty}\bigcap_{r\ge j}E_{n_{k_r},i}$。〔框内取尾交，所用下标连写〕")
update("p0009", "每个阈值集合都留在本层",
       text=r"因为 $E_{knk}\subset E_i$。〔左侧三连笔近似 $knk$，此处未另写 $i$〕")
update("p0009", "第二次测度夹逼",
       text=r"$m(G_{i,j})\subset m(E_{n_{k_j}})\subset m(E_i)$。")

update("p0001", "简单函数积分",
       text=r"定义 $\displaystyle\int_E f\,dx=\sum_{j=1}^{\ell}c_jm_i(E_i)$。〔末个集合的下标为短点笔迹〕")
update("p0008", "固定简单下逼近",
       text=r"$\displaystyle\forall\varphi\in S_f^+(E)$，则 $\displaystyle\varphi=\sum_{j=1}^{\ell}c_i\chi_{E_i}$。〔和式下限近 $j=1$〕")
update("p0008", "除去不收敛的零测集",
       text=r"$\exists$ 零测集 $N$ s.t. $\displaystyle f_{n_{k_j}}\to f\quad\forall x\in E\setminus N=\bigcup_{j=1}^{\ell}(E_i\setminus N)$。〔并号下限近 $j=1$〕")
update("p0010", "用阈值集估计积分",
       text=r"$\displaystyle\int_E f_n\,dx\ge\int_{F_n}f_n\,dx=\sum\int_{E_{n,i}}f\,dx\ge\sum_{j=1}^{\ell}\int_{E_{n,i}}\alpha c_i\,dx$。〔首个和号无下限；末个和号下限近 $j=1$〕")
update("p0010", "把常数积分换成测度",
       text=r"$\displaystyle=\alpha\sum_{j=1}^{\ell}c_i m(E_{n,i})$。〔和式下限近 $j=1$〕")
update("p0010", "得到关于缩放的下界",
       text=r"$\displaystyle\liminf_{n\to\infty}\int_E f_n\,dx\ge\alpha\int_E\varphi\,dx$。〔原稿下极限与右随积分之间另写有 $f$ 形笔迹〕")

issues = [
    {
        "id": "RA13-F02-01", "status": "resolved",
        "description": "原稿第 4 页 a.e. 相等条右侧积分下标 A 曾被正文统一为 E。",
        "related_ids": ["RA13-P004-U013"],
        "evidence_ids": ["image:p0004", "image:p0004-r3c1", "image:p0004-r3c2"],
        "resolution": "两稿的原文行恢复右域 A，学习稿紧随蓝色订正，并以双向应用 a.e. 单调性证明右域应为 E。",
    },
    {
        "id": "RA13-F02-02", "status": "resolved",
        "description": "原稿第 4 页 Markov 估计右端积分下标近 c，正文曾静默统一为 E。",
        "related_ids": ["RA13-P004-U016", "RA13-P005-U001"],
        "evidence_ids": ["image:p0004", "image:p0004-r3c1", "image:p0005", "image:p0005-r1c1"],
        "resolution": "两稿的原文行保留 c 形下标，学习稿由后页示性函数下界推导并订正为全域 E 的积分。",
    },
    {
        "id": "RA13-F02-03", "status": "resolved",
        "description": "层饼证明中的乘积集合含零高度，但章节中 λ 定义在正半轴。",
        "related_ids": ["RA13-P006-U002", "RA13-P006-U003", "RA13-P006-U005"],
        "evidence_ids": ["image:p0006", "image:p0006-r1c1", "image:p0006-r1c2"],
        "resolution": "学习稿将下图的高度统一为 0<t<f(x)，简单函数分解统一为正高度矩形；另给严格和非严格上边界的零测比较。",
    },
    {
        "id": "RA13-F02-04", "status": "resolved",
        "description": "限制积分、零延拓与非负线性等补证的来源映射曾只记录其排版位置。",
        "related_ids": ["RA13-P001-U003", "RA13-P001-U008", "RA13-P003-U009", "RA13-P003-U011",
                        "RA13-P004-U004", "RA13-P004-U005", "RA13-P011-U003", "RA13-P011-U007",
                        "RA13-P011-U008", "RA13-P011-U009", "RA13-P011-U012"],
        "evidence_ids": ["image:p0001", "image:p0003", "image:p0004", "image:p0011"],
        "resolution": "逐条核对蓝色补注关联原件。补注可引用其锚点之外的相关原稿单元，逐项同时生成正文指向与反向索引；线性证明放回本段，级数证明接在部分和之后。",
    },
]

issues.extend([
    {
        "id": "RA13-F03-01",
        "status": "resolved",
        "description": "第 8、10 页和式的 j 与 i 混用在旧两稿中被统一。",
        "related_ids": [
            "RA13-P008-U004",
            "RA13-P008-U012",
            "RA13-P010-U003",
            "RA13-P010-U004"
        ],
        "evidence_ids": [
            "image:p0008",
            "image:p0008-r2c1",
            "image:p0010",
            "image:p0010-r1c2",
            "image:p0010-r2c2"
        ],
        "resolution": "原文保留可辨的 j 与 i 混写并说明近读。学习稿说明统一使用 i 遍历每个简单层。"
    },
    {
        "id": "RA13-F03-02",
        "status": "resolved",
        "description": "第 10 页第一条下极限公式极限号之后有额外的 f 形笔迹。",
        "related_ids": [
            "RA13-P010-U006"
        ],
        "evidence_ids": [
            "image:p0010",
            "image:p0010-r2c1"
        ],
        "resolution": "两稿在原行旁记原稿 f 形笔迹；学习稿蓝色证明明确标准下极限只有后接的被积函数 f_n。"
    },
    {
        "id": "RA13-F03-03",
        "status": "resolved",
        "description": "学习稿将零延拓证明分割到两节，域单调性依赖后文的点态单调性。",
        "related_ids": [
            "RA13-P003-U009",
            "RA13-P003-U011",
            "RA13-P004-U002",
            "RA13-P004-U003",
            "RA13-P004-U006"
        ],
        "evidence_ids": [
            "image:p0003",
            "image:p0004",
            "image:p0004-r1c1",
            "image:p0004-r1c2"
        ],
        "resolution": "将零延拓的命题、构造和推论连在同一节，并以两组下逼近类的包含直接比较上确界。"
    },
    {
        "id": "RA13-F03-04",
        "status": "resolved",
        "description": "正文两处布局说明缺少与已核对的全页及空白区的直接证据引用。",
        "related_ids": [
            "T-p0012-layout",
            "S-p0012-layout",
            "T-p0013-layout",
            "S-p0013-layout"
        ],
        "evidence_ids": [
            "image:p0012",
            "image:p0012-r2c1",
            "image:p0012-r3c2",
            "image:p0013"
        ],
        "resolution": "为第 13 页空白说明加入独立目标 ID，两稿空白说明都绑定整页及空白分区的检查 ID 和图像；保留原有空白观察记录。"
    }
])

update("p0005", "Markov 的示性函数下界",
       text=r"$f\ge\bigl(\chi_{E(f\ge c)}\bigr)$，由单调性。〔首个弧形也可近读作 $c$；若读作 $c$，原行末尾有额外闭弧〕")

issues.extend([
    {
        "id": "RA13-F04-01",
        "status": "resolved",
        "description": "第 5 页 C 形起笔有左括号与系数 c 两读，原稿末有两道闭弧。",
        "related_ids": [
            "RA13-P005-U001",
            "RA13-P004-U016"
        ],
        "evidence_ids": [
            "image:p0005",
            "image:p0005-r1c1",
            "image:p0004"
        ],
        "resolution": "按笔形较强的外括号方案录两道闭弧，同时在原行标明 c 的候选；学习稿就地给出带 c 系数的下界、反例和积分说明。"
    },
    {
        "id": "RA13-F04-02",
        "status": "resolved",
        "description": "第 2 页第一条路线草书「单调性」在旧版采用了较弱的「简明性」读法。",
        "related_ids": [
            "RA13-P002-U005",
            "RA13-P002-U004"
        ],
        "evidence_ids": [
            "image:p0002",
            "image:p0002-r2c1"
        ],
        "resolution": "按高清裁图中的单字点横长竖和调字偏旁采用「单调性」，原稿行注及恢复记录保留异读。"
    },
    {
        "id": "RA13-F04-03",
        "status": "resolved",
        "description": "第 3 页页首在「是良定义」前重复的「定义」一词在两稿漏记。",
        "related_ids": [
            "RA13-P003-U001",
            "RA13-P002-U015"
        ],
        "evidence_ids": [
            "image:p0003",
            "image:p0003-r1c1",
            "image:p0002",
            "image:p0002-r3c1"
        ],
        "resolution": "原句保留页首两次写到的「定义」，连笔标为近读，学习稿原位说明为何单调的简单函数逼近给出良定义。"
    }
])

update("p0005", "零测集上的函数",
       text=r"eg 定义 $f:N\to\mathbb R^+$ 如下。〔$\mathbb R$ 的上标有短横，近 $+$；旧读为 $1$〕")

issues.append({
    "id": "RA13-F05-01",
    "status": "resolved",
    "description": "第 5 页零测集例的值域上标有短横，旧版未标注异读而录为 1。",
    "related_ids": [
        "RA13-P005-U010",
        "RA13-P004-U002"
    ],
    "evidence_ids": [
        "image:p0005",
        "image:p0005-r3c1",
        "image:p0004",
        "image:p0004-r1c1"
    ],
    "resolution": "对照第 4 页 R 的上标与第 5 页下一行明确的 1，原式采用近 + 的读法并注明旧候选，示例的零测集条件和常值解释保持对应。"
})

update("p0010", "夹逼的极限",
       text=r"令 $j\to\infty$，由而〔后一个字有改笔〕 $\displaystyle\lim_{i\to\infty}m(E_{n_{k_j},i})=m(E_i)$。〔极限下标近 $i$，与上行有回弯的 $j$ 不同〕")

issues.append({
    "id": "RA13-F06-01",
    "status": "resolved",
    "description": "第 10 页首式原写的下极限变量近 i，与上行的 j 字形有别。",
    "related_ids": [
        "RA13-P010-U001",
        "RA13-P009-U016"
    ],
    "evidence_ids": [
        "image:p0010",
        "image:p0010-r1c1",
        "image:p0009",
        "image:p0009-r3c1"
    ],
    "resolution": "恢复极限下标 i 形和上行改笔并标注原读；学习稿明确数学上固定阈值层 i，只令子子列下标 j 趋于无穷。"
})

update("p0002", "黎曼积分旁注", text="但黎曼积分并没有这样做。")
update("p0008", "扩展非负数列的子列判别",
       text=r"lemma. $\{a_n\}\subset[0,+\infty)$。〔原行右端近圆括号〕")

issues.extend([
    {
        "id": "RA13-F07-01",
        "status": "resolved",
        "description": "第 2 页黎曼积分旁注末尾写「这样做」，旧稿改为「这样的性质」。",
        "related_ids": [
            "RA13-P002-U011"
        ],
        "evidence_ids": [
            "image:p0002",
            "image:p0002-r3c1",
            "image:p0002-r3c2"
        ],
        "resolution": "两稿恢复「这样做」字样，学习稿原位置仍给完整的有限集示性函数反例。"
    },
    {
        "id": "RA13-F07-02",
        "status": "resolved",
        "description": "第 8 页子列引理的区间右端笔迹近圆括号，旧稿直接作闭方括号。",
        "related_ids": [
            "RA13-P008-U009",
            "RA13-P008-U010",
            "RA13-P007-U010"
        ],
        "evidence_ids": [
            "image:p0008",
            "image:p0008-r3c1",
            "image:p0007",
            "image:p0007-r2c1"
        ],
        "resolution": "两稿记录题头右端的圆弧，学习稿说明应用于测度收敛须包含无穷端点，并保留扩展非负数列引理的证明。"
    }
])

update("p0003", "限制上的简单函数",
       text=r"Pf: $S_{f|_A}(A)=\mathopen{\{}\varphi\in S^+(A),\ \varphi\le f|_A\mathclose{)}$。〔集合末尾为一右弧〕")
update("p0008", "各层的阈值集合测度收敛",
       text=r"断言 $\displaystyle\lim_{n\to\infty}m(E_{n,i})=m(E_i)\quad\forall j\in\bar\ell$。〔末行量词后的下标近 $j$，$\ell$ 上有横线〕")

issues.extend([
    {
        "id": "RA13-F09-01",
        "status": "resolved",
        "description": "第 3 页第一个下逼近类以一右弧结束，旧转写采用标准花括号。",
        "related_ids": [
            "RA13-P003-U010",
            "RA13-P003-U011"
        ],
        "evidence_ids": [
            "image:p0003",
            "image:p0003-r3c1",
            "image:p0003-r3c2"
        ],
        "resolution": "两稿的原文段保留可见右弧；学习稿蓝色补证给出标准集合记号，证明不受原括号笔法影响。"
    },
    {
        "id": "RA13-F09-02",
        "status": "resolved",
        "description": "第 8 页逐层断言的量词后原笔为包含于带顶横的层编号，旧稿写为数值不等号。",
        "related_ids": [
            "RA13-P008-U008",
            "RA13-P008-U004",
            "RA13-P010-U001"
        ],
        "evidence_ids": [
            "image:p0008",
            "image:p0008-r2c1",
            "image:p0008-r2c2",
            "image:p0010"
        ],
        "resolution": "转写保留近 j 的指标、成员符号及顶横；蓝色说明以 i 表示固定层，编号范围为从 1 到 ℓ。"
    }
])

issues.append({
    "id": "RA13-F10-01",
    "status": "resolved",
    "description": "积分两种定义的等价性在学习稿前半直接引用后文才证明的单调收敛定理，且未明确一般积分先采用上确界。",
    "related_ids": [
        "RA13-P002-U010",
        "RA13-P002-U015",
        "RA13-P003-U001",
        "RA13-P003-U003",
        "RA13-P003-U004",
        "RA13-P003-U005",
        "RA13-P010-U009",
        "RA13-P011-U001"
    ],
    "evidence_ids": [
        "image:p0002",
        "image:p0003",
        "image:p0010",
        "image:p0011"
    ],
    "resolution": "第二节明确以上确界定义积分，先证明该定义延续简单积分，再仅用简单积分和测度从下连续性证明等价性。一般函数域连续性的应用移到 Levi 定理之后。"
})

update("p0004", "可比条件的等价",
       text=r"$\varphi\le f|_A\ (\forall x\in A)\iff\widehat g\le f\chi_A\ (\forall x\in E)$。〔等价式右侧的延拓字母近带帽 $g$〕")
update("p0010", "用逐层测度极限作有限求和",
       text=r"$\displaystyle\overset{n\to\infty}{=}\alpha\int_E\varphi\,dx$。")

issues.extend([
    {
        "id": "RA13-F11-01",
        "status": "resolved",
        "description": "第 10 页原笔将 n 趋于无穷写在等号之上，旧稿画成箭头。",
        "related_ids": [
            "RA13-P010-U004",
            "RA13-P010-U005"
        ],
        "evidence_ids": [
            "image:p0010",
            "image:p0010-r2c1"
        ],
        "resolution": "两稿恢复上标等号的画法，蓝色补证以限号和有限层求和写出严谨等式。"
    },
    {
        "id": "RA13-F11-02",
        "status": "resolved",
        "description": "第 4 页零延拓比较式的右端写了近带帽 g 的笔迹，旧稿统一为带波浪的 φ。",
        "related_ids": [
            "RA13-P004-U002",
            "RA13-P004-U003",
            "RA13-P004-U005"
        ],
        "evidence_ids": [
            "image:p0004",
            "image:p0004-r1c1",
            "image:p0004-r1c2"
        ],
        "resolution": "原稿层标明 g 形近读，蓝色证明统一延拓记号，并说明分段定义、两个 g 形标记与同一零延拓的关系。"
    }
])

update("p0004", "性质", text="假〔原稿单写一字，引出下行的函数假设〕。")
update("p0005", "零测集旁注", text="在零测度上可以谈任意。")

issues.extend([
    {
        "id": "RA13-F13-01",
        "status": "resolved",
        "description": "第 5 页页尾手写零测度，旧稿作为零测集转写。",
        "related_ids": [
            "RA13-P005-U009",
            "RA13-P005-U013"
        ],
        "evidence_ids": [
            "image:p0005",
            "image:p0005-r3c1"
        ],
        "resolution": "两稿恢复零测度，保留例题解答，对照同页概率测度的末字，明确数学上指零测集及其上的修改。"
    },
    {
        "id": "RA13-P004-HEADER",
        "status": "resolved",
        "description": "第 4 页函数假设前原有一个假字，旧版将该小标题整理为性质。",
        "related_ids": [
            "RA13-P004-U007",
            "RA13-P004-U008"
        ],
        "evidence_ids": [
            "image:p0004",
            "image:p0004-r1c1",
            "image:p0004-r2c1"
        ],
        "resolution": "两稿记录单写的假及它引出下行的关系；学习稿第三节仍用独立编排的标题介绍积分性质。"
    }
])

for page_id, page in increments.items():
    write(revised / f"{page_id}.json", page)
write(integration / "audit-evidence.json", {"artifacts": artifacts, "recoveries": recoveries, "issues": issues})
