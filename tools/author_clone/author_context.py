"""Render a loadable author context from the exact learned native state."""
from __future__ import annotations

from collections import defaultdict
from functools import lru_cache
import hashlib
from itertools import zip_longest
import json
import os
from pathlib import Path

from author_delivery import portable_snapshot
from author_study import insight_text, task_tag, LENSES

REFERENCE_TOKENS = 300_000
TOKEN_CACHE_NAME = "fb374d419588a4632f3f557e76b4b70aebbca790"
RUNTIME = Path(__file__).resolve().parents[2] / ".runtime"


@lru_cache(maxsize=1)
def reference_encoding():
    import tiktoken

    local_cache = RUNTIME / "tiktoken"
    if (local_cache / TOKEN_CACHE_NAME).is_file():
        os.environ["TIKTOKEN_CACHE_DIR"] = str(local_cache)
    return tiktoken.get_encoding("o200k_base")


def source_entry(unit, filename):
    return {k: v for k, v in unit.items() if k != "text"} | {"file": f"sources/{filename}"}


def source_id(unit):
    return f'A{unit["article_id"]}-{unit["unit_index"]}'


def interleave(groups):
    for row in zip_longest(*groups):
        yield from (value for value in row if value is not None)


def context_products(state, artifact, token_limit=REFERENCE_TOKENS):
    """Keep a synopsis and draw learned passages across the entire source timeline."""
    _, nodes, units, parts = portable_snapshot(state, artifact["articles"])
    names = {a["id"]: a["filename"] for a in artifact["articles"]}
    origins, profile, periods = {}, [], defaultdict(list)
    batch = defaultdict(list)
    for node in nodes:
        node_id = node["node_id"]
        if node_id in units:
            origins[node_id] = frozenset([node_id])
            continue
        origins[node_id] = frozenset().union(*(origins[i] for i in node["pointer_id"]))
        tag = task_tag(node["content"])
        if tag == "profile":
            profile.append(node)
        elif tag in LENSES:
            first = min(origins[node_id])
            batch[(units[first]["date"][:7], tag)].append(node)
        elif tag and tag.startswith("period-"):
            first = min(origins[node_id])
            periods[units[first]["date"][:7]].append(node)

    encode = reference_encoding().encode_ordinary
    blocks = ["# 窥市寻真 · 作者上下文\n\n"]
    used = len(encode(blocks[0]))
    picked, sources, excerpts = [], {}, []

    def append(block, limit):
        nonlocal used
        size = len(encode(block))
        if used + size > limit:
            return False
        used += size
        blocks.append(block)
        return True

    cited = defaultdict(list)
    learned = [(profile, token_limit), (interleave(periods.values()), int(token_limit * .33)),
               (interleave(batch.values()), int(token_limit * .85))]
    for records, limit in learned:
        for node in records:
            node_id = node["node_id"]
            refs = sorted(origins[node_id])
            units_in_scope = [units[i] for i in refs]
            first = min(unit["date"] for unit in units_in_scope)
            last = max(unit["date"] for unit in units_in_scope)
            labels = [source_id(unit) for unit in units_in_scope]
            date_label = first if first == last else f"{first} 至 {last}"
            block = (f'## 认识 {node_id} · {date_label}\n\n{insight_text(node["content"])}\n\n'
                     + "原文段落：" + "、".join(labels[:12])
                     + ("（其余见索引）" if len(labels) > 12 else "") + "\n\n")
            if append(block, limit):
                picked.append({"node_id": node_id, "sources": labels})
                for unit, ref in zip(units_in_scope, labels, strict=True):
                    sources[ref] = source_entry(unit, names[unit["article_id"]])
                    article_refs = cited[unit["article_id"]]
                    if ref not in article_refs:
                        article_refs.append(ref)

    used_units = set()
    by_month = defaultdict(list)
    for aid in sorted(cited):
        by_month[parts[aid][0]["date"][:7]].append((aid, cited[aid]))
    for aid, refs in interleave(by_month.values()):
        for ref in refs:
            index = sources[ref]["unit_index"] - 1
            if (aid, index) in used_units:
                continue
            group = [(i, parts[aid][i]) for i in range(max(0, index - 1), min(index + 2, len(parts[aid])))
                     if (aid, i) not in used_units]
            if not group:
                continue
            ids = [source_id(unit) for _, unit in group]
            block = f'## 原文 {names[aid]} · {"、".join(ids)}\n\n'
            for _, unit in group:
                block += unit["text"]
            if append(block + "\n\n", token_limit):
                for i, unit in group:
                    used_units.add((aid, i))
                    sources[source_id(unit)] = source_entry(unit, names[aid])
                excerpts.append(ids)
        if token_limit - used < 100:
            break
    content = "".join(blocks)
    token_count = len(encode(content))
    while token_count > token_limit and len(blocks) > 1:
        blocks.pop()
        if excerpts:
            excerpts.pop()
        else:
            picked.pop()
        content = "".join(blocks)
        token_count = len(encode(content))
    selected_sources = {ref for row in picked for ref in row["sources"]}
    selected_sources.update(ref for group in excerpts for ref in group)
    sources = {ref: row for ref, row in sources.items() if ref in selected_sources}
    raw = content.encode()
    index = {
        "snapshot_sha256": artifact["snapshot_sha256"], "archive_sha256": artifact["archive_sha256"],
        "article_count": len(artifact["articles"]), "encoding": "o200k_base",
        "reference_token_limit": token_limit, "reference_tokens": token_count,
        "characters": len(content), "bytes": len(raw), "context_sha256": hashlib.sha256(raw).hexdigest(),
        "reflections": picked, "excerpts": excerpts, "sources": sources,
    }
    return {"AUTHOR_CONTEXT.md": raw,
            "AUTHOR_CONTEXT.json": json.dumps(index, ensure_ascii=False, indent=2).encode()}
