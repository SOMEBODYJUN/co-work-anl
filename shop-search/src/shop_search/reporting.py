"""Display the assessment supplied by the calling AI without deriving a verdict."""

from html import escape
import json
from urllib.parse import quote, urlsplit


DECISIONS = {
    "recommended": "推荐",
    "options": "可考虑的选项",
    "insufficient": "现有证据不足，暂缓推荐",
    "no_match": "没有合适的候选",
}


def _text(value):
    text = escape(str(value))
    for character in ("\\", "|", "[", "]", "*", "_", "`", "#"):
        text = text.replace(character, f"&#{ord(character)};")
    return text


def _value(value):
    if isinstance(value, (dict, list)):
        return _text(json.dumps(value, ensure_ascii=False))
    return _text(value)


def _source_link(content):
    url = content.get("url")
    if not isinstance(url, str):
        return None
    try:
        parsed = urlsplit(url)
        if parsed.scheme not in {"https", "http"} or not parsed.hostname or parsed.username:
            return None
    except ValueError:
        return None
    address = quote(url, safe=":/?&=%+;#@!$,-_.~")
    return f"[{_text(content.get('title') or content.get('publisher') or url)}](<{address}>)"


def render(report):
    """Render saved AI text and provenance; no inference or scoring occurs here."""
    lines = ["# Shop Search 采购调查", "", _text(report["request"]["need"]), ""]
    if report.get("legacy_archive"):
        lines.extend(["**旧版记录：程序生成的旧结论仅供存档，需由 AI 重新调查。**", ""])
    decision = report.get("decision")
    entries = {entry["id"]: entry for entry in report.get("entries", [])}
    if decision is None:
        if report.get("assessment_current") is False and any(
            entry["kind"] == "assessment" for entry in entries.values()
        ):
            lines.extend(["**新增记录后，等待 AI 更新结论。**", ""])
        else:
            lines.extend(["**等待 AI 调查和撰写结论。**", ""])
        lines.append(_text(report.get("next_action", "请由调用方 AI 阅读研究流程并继续调查。")))
        lines.append("")
    else:
        content = decision.get("content", decision)
        status = content["status"]
        lines.extend([f"**{DECISIONS.get(status, _text(status))}**", ""])
        lines.extend([_text(content["summary"]), ""])
        author = decision.get("author", "未记录")
        lines.extend([f"结论由 {_text(author)} 提交。", ""])
        for candidate_id in content.get("recommended", []):
            entry = entries.get(candidate_id)
            if entry:
                candidate = entry["content"]
                label = candidate.get("name") or " ".join(str(candidate.get(key, "")) for key in ("brand", "model", "variant")).strip() or candidate_id
                lines.append(f"- {_text(label)}")
        if content.get("recommended"):
            lines.append("")
        for key, value in content.items():
            if key not in {"status", "summary", "recommended", "author", "entry_id", "references"}:
                lines.extend([f"**{_text(key)}**", "", _value(value), ""])
        references = decision.get("references", [])
        if not references and decision.get("entry_id") in entries:
            references = entries[decision["entry_id"]].get("references", [])
        if references:
            lines.extend(["引用记录：" + "、".join(_text(value) for value in references), ""])
    sources = [entry for entry in entries.values() if entry["kind"] == "source"]
    if sources:
        lines.extend(["## 来源记录", ""])
        for entry in sources:
            link = _source_link(entry["content"])
            title = link or _text(entry["content"].get("title", entry["id"]))
            lines.append(f"- {_text(entry['id'])} · {title} · 提交者 {_text(entry['author'])}")
        lines.append("")
    queries = report.get("queries", [])
    if queries:
        lines.extend(["## 搜索 API 调用", ""])
        for event in queries:
            count = event.get("http_requests")
            attempts = str(count) if count is not None else "未知"
            line = (f"- {_text(event['provider'])} · {_text(event['status'])} · "
                    f"HTTP 请求 {attempts} · {_text(event['results'])} 条线索 · {_text(event['query'])}")
            if error := event.get("error"):
                line += f" · {_text(error)}"
            if engines := event.get("unresponsive_engines"):
                line += " · 未响应引擎 " + "、".join(_text(engine) for engine in engines)
            lines.append(line)
            for attempt in event.get("attempts", []):
                lines.append(f"  - {_text(attempt['provider'])} · {_text(attempt['status'])} · "
                             f"{_text(attempt['http_requests'])} 次请求")
        lines.append("")
    lines.append(f"运行编号 `{report['run_id']}` · {len(queries)} 次工具查询 · {len(entries)} 条研究记录")
    return "\n".join(lines)
