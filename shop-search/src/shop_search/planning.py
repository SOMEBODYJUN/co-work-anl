"""Build discovery and verification queries from explicit research gaps."""

from collections import Counter
from urllib.parse import urlsplit, urlunsplit


def query_matrix(request, decision):
    topic = request["category"]
    terms = request["terminology"]
    cn = request["market"] == "cn"
    channels = (
        ("regulation", "选购标准 抽检 召回", "selection standards recalls"),
        ("market", "淘宝 天猫 京东 型号 价格", "retailers product models price"),
        ("testing", "独立 横向测试 实测 方法", "independent comparative testing methods"),
        ("catalog", "制造商 产品目录 规格型号", "manufacturer product catalogue models"),
        ("reviews", "长期使用 故障 差评", "long-term use failure complaints"),
        ("specialists", "专业论坛 小众品牌 替代方案", "specialist brands alternatives forum"),
    )
    plan = [
        {"lane": lane, "query": f"{topic} {zh if cn else en}", "candidate_id": None}
        for lane, zh, en in channels
    ]
    if request["risk"] == "high":
        plan.insert(0, {"lane": "safety", "query": f"{topic} " + (
            "监管 安全 使用限制 产品实测" if cn else "regulator safety limits product testing"
        ), "candidate_id": None})
    req_by_id = {req["id"]: req for req in request["requirements"]}
    by_id = {row["id"]: row for row in decision["candidates"]}
    for product in request["candidates"]:
        candidate_id = product["id"]
        state = by_id.get(candidate_id)
        if state is None or state["status"] == "excluded":
            continue
        product_name = " ".join(product[key] for key in ("brand", "model", "variant"))
        plan.append({"lane": "counter_evidence", "query": f"{product_name} " + (
            "召回 抽检不合格 事故 投诉" if cn else "recall safety warning failure complaints"
        ), "candidate_id": candidate_id})
        for req_id, finding in state["requirements"].items():
            requirement = req_by_id[req_id]
            if requirement["kind"] != "hard" or finding["status"] not in {"unknown", "conflict"}:
                continue
            query = f"{product_name} {requirement['label']}"
            if requirement["independent"] or requirement["basis"] == "performance":
                query += " 独立检测 原始报告" if cn else "independent test original report"
            plan.append({"lane": "gap", "query": query, "candidate_id": candidate_id})
    plan.extend(
        {"lane": "category_expansion", "query": f"{topic} {term}", "candidate_id": None}
        for term in dict.fromkeys(terms + request["alternatives"] + request["constraints"])
    )
    return list({row["query"]: row for row in plan}.values())


def lead_key(url):
    parsed = urlsplit(url)
    return urlunsplit((parsed.scheme.lower(), parsed.netloc.lower(), parsed.path or "/", parsed.query, ""))


def coverage(tasks, queries):
    attempts = {event["query"]: event for event in queries}
    lanes = {}
    for task in tasks:
        lane = lanes.setdefault(task["lane"], Counter())
        lane["planned"] += 1
        event = attempts.get(task["query"])
        if event is not None:
            lane[event["status"]] += 1
    return {
        lane: {key: count[key] for key in ("planned", "results", "empty", "error")}
        for lane, count in lanes.items()
    }
