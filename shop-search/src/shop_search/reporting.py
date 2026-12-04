"""Render a short consumer report with evidence references."""

from html import escape
from urllib.parse import quote


DECISIONS = {
    "recommended": "推荐",
    "options": "可考虑的选项",
    "insufficient": "现有证据不足，暂缓推荐",
    "no_match": "已核对的候选均不符合要求",
}
STATUSES = {"eligible": "符合硬性条件", "unverified": "待核实", "excluded": "排除"}
FINDINGS = {"pass": "满足", "fail": "不满足", "unknown": "待核实", "conflict": "证据冲突"}


def _text(value):
    return escape(str(value)).replace("\\", "&#92;").replace("|", "&#124;").replace(
        "[", "&#91;"
    ).replace("]", "&#93;").replace("*", "&#42;").replace("_", "&#95;").replace("`", "&#96;")


def _link(record):
    timestamp = record["observed_at"].split("T", 1)[0]
    address = quote(record["url"], safe=":/?&=%+;#@!$,[]-_.~")
    return f"[{_text(record['publisher'])} · {timestamp}](<{address}>)"


def _sources(ids, evidence, *, show_values=False):
    sources = []
    for evidence_id in ids:
        record = evidence[evidence_id]
        value = f"{_text(record['value'])} · " if show_values else ""
        sources.append(value + _link(record))
    return " · ".join(dict.fromkeys(sources))


def render(report):
    request = report["request"]
    decision = report["decision"]
    lines = ["# Shop Search 采购报告", "", f"**{DECISIONS[decision['status']]}**", "", _text(request["need"]), ""]
    products = {product["id"]: product for product in request["candidates"]}
    evidence = {record["id"]: record for record in request["evidence"]}
    if decision["recommended"]:
        labels = [
            _text(" ".join(products[key][field] for field in ("brand", "model", "variant")))
            for key in decision["recommended"]
        ]
        lines.extend(["、".join(labels), ""])
    for row in decision["candidates"]:
        product = products[row["id"]]
        name = _text(" ".join(product[field] for field in ("brand", "model", "variant")))
        lines.append(f"## {name} · {STATUSES[row['status']]}")
        lines.append("")
        for requirement in request["requirements"]:
            finding = row["requirements"][requirement["id"]]
            summary = f"- {_text(requirement['label'])} · {FINDINGS[finding['status']]}"
            sources = _sources(finding["evidence_ids"], evidence, show_values=requirement["basis"] == "offer")
            lines.append(f"{summary} · {sources}" if sources else summary)
        risk = row["risk"]
        status = {"pass": "已审查", "fail": "有重大风险证据", "conflict": "风险证据冲突", "unknown": "待核实"}[risk["status"]]
        sources = _sources(risk["evidence_ids"], evidence)
        lines.append(f"- 型号风险反查 · {status}" + (f" · {sources}" if sources else ""))
        if risk["brand_evidence_ids"]:
            lines.append(f"- 品牌层面需查阅 · {_sources(risk['brand_evidence_ids'], evidence)}")
        lines.append("")
    if report["unresolved"]:
        lines.extend(["## 待补充", ""])
        lines.extend(f"- {_text(item['message'])}" for item in report["unresolved"])
        lines.append("")
    if request["assumptions"]:
        lines.extend(["## 调查假设", ""])
        lines.extend(f"- {_text(assumption)}" for assumption in request["assumptions"])
        lines.append("")
    lines.append("报价和渠道信息以来源的观测日期为准。")
    lines.append("")
    lines.append(f"运行编号 `{report['run_id']}` · {len(report['queries'])} 次检索 · {len(report['leads'])} 条线索")
    return "\n".join(lines)
