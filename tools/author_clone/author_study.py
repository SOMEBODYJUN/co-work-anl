"""Source-linked batch learning and cumulative reflection using native genagents."""
from __future__ import annotations

from datetime import date
import re


REFLECTION = re.compile(r"^\[study ([a-z0-9-]+)\]\n")
OBSERVATION = re.compile(
    r"^\[source=(\d{4}) unit=(\d+) date=([^\]\n]+) time=(\d+)"
    r" sha256=([0-9a-f]{64}) chars=(\d+):(\d+) bytes=(\d+):(\d+)\]\n"
)
LENSES = {
    "judgment": "沿文章自己的论证理解作者：他先看什么，怎样解释参与者及其行为，怎样从事实形成判断、取舍或方法。保留具体例子、条件和论证转折。",
    "expression": "观察作者在解释经验、下判断和回应读者时怎样说话。保留有内容的论证例子、说话强度与语气怎样随对象和情境变化。语气示范也要保留原本的意思。",
}
MAX_INSIGHT = 1400


def observation(content):
    match = OBSERVATION.match(content)
    if not match:
        raise ValueError("Observation is missing its original byte range")
    aid, unit, published, clock, sha, first, last, start, end = match.groups()
    return {
        "article_id": aid, "unit_index": int(unit), "date": date.fromisoformat(published[:10]).isoformat(),
        "global_time": int(clock), "article_sha256": sha, "char_start": int(first), "char_end": int(last),
        "byte_start": int(start), "byte_end": int(end), "text": content[match.end():],
    }


def task_tag(content):
    match = REFLECTION.match(content)
    return match.group(1) if match else None


def insight_text(content):
    return REFLECTION.sub("", content, count=1)


def lineage(nodes):
    """Collect exact observation leaves from native pointers in one pass."""
    result = {}
    for node in nodes:
        if node.node_type == "observation":
            result[node.node_id] = frozenset([node.node_id])
        else:
            pointers = node.pointer_id or []
            if isinstance(pointers, int):
                pointers = [pointers]
            result[node.node_id] = frozenset().union(*(result[p] for p in pointers))
    return result


def _reflection_rows(data, records, coverage, leaf_article, limit):
    items = data.get("reflection")
    if not isinstance(items, list) or not 1 <= len(items) <= limit:
        raise ValueError(f"reflection must contain 1–{limit} evidence-linked records")
    output = []
    used = set()
    for item in items:
        if not isinstance(item, dict) or set(item) != {"text", "evidence"}:
            raise ValueError("Each reflection must carry text and evidence")
        body, refs = item["text"], item["evidence"]
        if not isinstance(body, str) or not body.strip() or len(body) > MAX_INSIGHT:
            raise ValueError(f"Every reflection needs substantive text of at most {MAX_INSIGHT} characters")
        if not isinstance(refs, list) or not refs or any(
                type(i) is not int or not 1 <= i <= len(records) for i in refs):
            raise ValueError("Evidence must identify specific numbered input items")
        keys = {records[i - 1].node_id for i in refs}
        used.update(keys)
        output.append((body.strip(), sorted(keys)))
    if coverage - {leaf_article[i] for i in used if i in leaf_article}:
        raise ValueError("The judgment task did not account for every complete article")
    if len({body for body, _ in output}) != len(output):
        raise ValueError("Repeated reflection text")
    return output


def scores_for(prompts, transport):
    from genagents.modules import memory_stream
    count = len(prompts)

    def validate(data):
        indexed = {}
        for key, score in data.items():
            match = re.fullmatch(r"Item\s+(\d+)", key, re.I)
            if count == 1 and key.lower() == "importance":
                index = 1
            elif match:
                index = int(match.group(1))
            else:
                raise ValueError("Unrecognized importance item")
            if index in indexed or type(score) is not int or not 0 <= score <= 100:
                raise ValueError("Importance item repeated or score outside 0–100")
            indexed[index] = score
        if set(indexed) != set(range(1, count + 1)):
            raise ValueError("Importance response does not match input items")
        # Native importance code consumes dictionary values in order.
        return {f"Item {i}": indexed[i] for i in range(1, count + 1)}

    with transport.contract("逐项保留原请求中的编号，返回整数分数。", validate):
        return memory_stream.generate_importance_score(prompts)


def reflect(agent, transport, key, records, anchor, *, coverage=(), limit=6, labels=None):
    """Use native reflection prompts and scoring, retaining item-level evidence."""
    from genagents.modules import memory_stream
    records = tuple(records)
    if not records or len(records) > 120:
        raise ValueError("Reflection must have 1–120 input items")
    stream = agent.memory_stream
    existing = [n for n in stream.seq_nodes if task_tag(n.content) == key]
    allowed = {n.node_id for n in records}
    if not labels:
        labels = {}
    if existing:
        used = {p for n in existing for p in n.pointer_id}
        if not used or not used <= allowed or set(coverage) - {labels.get(p) for p in used}:
            raise ValueError("Checkpoint does not match the exact reflection task")
        return existing, False

    def validate(data):
        _reflection_rows(data, records, set(coverage), labels, limit)
        return data

    # The pinned reflection function builds Item numbers and parses the
    # reflection array. Attach explicit evidence to the same native nodes.
    native_input = [
        f"[涵盖时间 {labels[n.node_id]}]\n{insight_text(n.content)}"
        if n.node_type == "reflection" and n.node_id in labels else n.content
        for n in records
    ]
    instruction = (
        f"保留原版 reflection 字段。每个数组元素为 JSON 对象 "
        f'{{"text":"有原文依据的完整认识","evidence":[1,2]}}。'
        f" evidence 对应这次请求 Item 后的编号，只选实际支撑该认识的条目。"
        f" 生成 1 至 {limit} 条，每条最多 {MAX_INSIGHT} 字符，按材料自然组织，不逐格填写。"
    )
    if coverage:
        instruction += (
            " 合计须覆盖这些文章编号：" + "、".join(sorted(coverage)) +
            "。若一篇只有图像占位或没有可提取的判断，可用一条有出处的说明合并记录；保留能读出的信息。"
        )
    with transport.contract(instruction, validate):
        result = memory_stream.run_gpt_generate_reflection(native_input, anchor, limit)[0]
    rows = _reflection_rows({"reflection": result}, records, set(coverage), labels, limit)
    bodies = [f"[study {key}]\n{body}" for body, _ in rows]
    scores = scores_for(bodies, transport)
    start = len(stream.seq_nodes)
    clock = max(n.created for n in stream.seq_nodes) + 1
    for body, (_, refs), score in zip(bodies, rows, scores, strict=True):
        stream._add_node(clock, "reflection", body, score, refs)
    return stream.seq_nodes[start:], True


def reduction_groups(nodes, size=24):
    """Cover every input item exactly once at each bounded reduction level."""
    return [nodes[i:i + size] for i in range(0, len(nodes), size)]


def synthesize(agent, transport):
    """Reduce chronological batch evidence, preserving every lower-level node."""
    stream = agent.memory_stream
    leaves = lineage(stream.seq_nodes)
    dates = {n.node_id: observation(n.content)["date"] for n in stream.seq_nodes
             if n.node_type == "observation"}
    candidates = [n for n in stream.seq_nodes if task_tag(n.content) in LENSES]
    if not candidates:
        raise ValueError("Cumulative state has no completed batch reflections")
    def label(node):
        times = sorted(dates[i] for i in leaves[node.node_id])
        return times[0] if times[0] == times[-1] else f"{times[0]} 至 {times[-1]}"

    candidates.sort(key=lambda n: (label(n), n.node_id))
    level = 0
    while len(candidates) > 24:
        next_nodes = []
        for index, group in enumerate(reduction_groups(candidates)):
            rows, _ = reflect(
                agent, transport, f"period-{level}-{index}", group,
                "通读这一组跨文章认识。归并反复出现的判断方法，保留取舍、表达和不同适用条件。"
                "同类问题有不同答案时，结合出处时间和条件，保留分歧及改判依据。",
                limit=6, labels={n.node_id: label(n) for n in group})
            for node in rows:
                leaves[node.node_id] = frozenset().union(*(leaves[i] for i in node.pointer_id))
            next_nodes.extend(rows)
        candidates = next_nodes
        level += 1
    result, _ = reflect(
        agent, transport, "profile", candidates,
        "综合以上作者认识，形成之后回答问题时会固定读入的人物背景。"
        "保留作者怎样理解主体、怎样形成判断和改判、有哪些反复采用的方法和表达习惯。"
        "对时间或适用条件有区别的认识分别处理，避免以新观点覆盖旧观点。",
        limit=12, labels={n.node_id: label(n) for n in candidates})
    return result
