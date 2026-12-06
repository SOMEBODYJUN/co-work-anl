"""Join the pinned article corpus and native comment tables, retaining source occurrences."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile
import re

from integrations.bridge.normalize import _segments


INTEGRATIONS = Path(__file__).resolve().parents[1]
PARENT_FIELDS = {"xhs": "note_id", "zhihu": "content_id", "tieba": "note_id", "weibo": "note_id"}
CORPUS = Path(__file__).resolve().parent
SELECTION = CORPUS / "pilot/selection.json"
HELDOUT = CORPUS / "heldout/selection.json"
REGISTRY = CORPUS / "published_comment_ids.json"


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, rows, *, jsonl=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", delete=False) as stream:
        if jsonl:
            for row in rows:
                stream.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")
        else:
            stream.write(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
        temp_path = Path(stream.name)
    temp_path.replace(path)


def source_locator(path, base):
    return path.resolve().relative_to(base.resolve()).as_posix()


def comment_units(platform, path, parent_field, parents, base, published_ids):
    """CSV record numbers count the header as record 1, independent of multiline fields."""
    source_sha = file_hash(path)
    relative = source_locator(path, base)
    unique = {}
    ordinals = Counter()
    body_matches = []
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        for number, row in enumerate(reader, 2):
            native = row["comment_id"]
            pkey = (platform, row[parent_field])
            if not native or pkey not in parents:
                raise ValueError(f"missing native comment ID or canonical parent at {relative} record {number}")
            if native in unique:
                old, unit = unique[native]
                if row != old:
                    raise ValueError(f"conflicting copies of {platform} comment {native} at record {number}")
                unit["provenance"]["csv_records"].append(number)
                continue
            parent = parents[pkey]
            parent_id = parent["document_id"]
            ordinals[parent_id] += 1
            unit_id = published_ids.get((platform, native), f"{parent_id}:comment-native-{native}")
            if not unit_id.startswith(parent_id + ":comment-"):
                raise ValueError(f"published comment {platform}:{native} has changed parent")
            text = row["content"]
            if text is None:
                raise ValueError(f"CSV missing content field at {relative} record {number}")
            timestamp = row.get("create_time", "")
            year = datetime.fromtimestamp(int(timestamp) / 1000, timezone.utc).year if timestamp else None
            # All four exports know the document parent; none supplies a reply-to comment ID.
            source = {
                "platform": platform, "native_id": native, "parent_native_id": row[parent_field],
                "published_year": year, "title": parent["source"]["title"],
                "url": parent["source"]["url"].split("?xsec_token=", 1)[0],
                "url_target": "parent_article", "raw_metadata": {
                    k: v for k, v in row.items() if k not in ("comment_id", parent_field, "content")
                },
            }
            unit = {
                "source_id": unit_id, "document_id": unit_id, "comment_id": unit_id,
                "record_type": "comment", "parent_document_id": parent_id, "parent_comment_id": None,
                "source": source, "text": text, "segments": _segments(text, unit_id),
                "provenance": {"source_file": relative, "source_sha256": source_sha,
                               "csv_records": [number], "field": "content"},
            }
            if text.strip() and text in parent["text"]:
                body_matches.append(unit_id)
            unique[native] = row, unit
    units = [u for _, u in unique.values()]
    all_rows = sum(len(u["provenance"]["csv_records"]) for u in units)
    report = {
        "csv": relative, "sha256": source_sha, "csv_rows": all_rows, "unique_comment_ids": len(units),
        "exact_duplicate_rows": all_rows - len(units), "empty_comment_bodies": sum(not u["text"].strip() for u in units),
        "parents_with_captured_comments": len(ordinals), "unlinked_rows": 0, "conflicting_native_ids": 0,
        "with_sub_comment_count_above_zero": sum(int(u["source"]["raw_metadata"].get("sub_comment_count") or 0) > 0 for u in units),
        "comment_text_verbatim_in_parent_body": body_matches,
    }
    return units, report


def article_unit(d):
    source = {k: v for k, v in d["source"].items() if k != "manifest_row"}
    source["url"] = source["url"].split("?xsec_token=", 1)[0]
    return {"source_id": d["document_id"], "document_id": d["document_id"], "record_type": "article",
            "parent_document_id": None, "source": source, "text": d["text"], "segments": d["segments"],
            "provenance": {**d["provenance"], "source_file": "source/corpus_v3.jsonl", "field": "body"}}


def contextual_units(selection, doc_by_id, comments):
    selected = json.loads(selection.read_text(encoding="utf-8"))["documents"]
    units = []
    for article_id in selected:
        parent = article_unit(doc_by_id[article_id])
        context = {"document_id": article_id, "title": parent["source"]["title"], "text": parent["text"],
                   "text_sha256": hashlib.sha256(parent["text"].encode("utf-8")).hexdigest()}
        units.append(parent)
        units.extend({**comment, "parent_context": context} for comment in comments.get(article_id, []))
    return units, set(selected)


def comment_reading_packet(units):
    lines = ["# 试点评论逐条阅读卷",
             "每节开头是母文原文。评论保留独立标识、原字、表情和换行。CSV没有回复目标字段，排列顺序不能确认评论之间的回复关系。", ""]
    for parent in (u for u in units if u["record_type"] == "article"):
        comments = [u for u in units if u["parent_document_id"] == parent["document_id"]]
        if not comments:
            continue
        lines.extend(["## " + parent["document_id"] + "　" + parent["source"]["title"], "",
                      "母文正文", "", parent["text"], ""])
        for comment in comments:
            lines.extend(["### " + comment["document_id"], "", comment["text"], ""])
    return "\n".join(lines)


def audit_sources(base, doc_by_id, comments):
    raw_path = base / "source/corpus_v3.jsonl"
    seen = set()
    declared = Counter()
    with raw_path.open(encoding="utf-8-sig", newline="\n") as stream:
        for line_no, line in enumerate(stream, 1):
            row = json.loads(line)
            doc_id = row["doc_id"]
            doc = doc_by_id[doc_id]
            if doc_id in seen or doc["text"] != row["body"] or doc["provenance"]["raw_line"] != line_no:
                raise ValueError(f"canonical differs from physical source record {line_no}: {doc_id}")
            seen.add(doc_id)
            count = int(row["n_comment"] or 0)
            declared["total_reported_count"] += count
            declared["reported_positive_no_csv"] += int(count > 0 and not comments.get(doc_id))
            declared["reported_zero_csv_present"] += int(count == 0 and bool(comments.get(doc_id)))
    if seen != set(doc_by_id):
        raise ValueError("source and canonical article inventories differ")
    xhs = [u for children in comments.values() for u in children if u["source"]["platform"] == "xhs"]
    excerpt_path = base / "source/database/xhs/xhs_high_consensus.md"
    excerpt_text = excerpt_path.read_text(encoding="utf-8")
    pattern = r"^- \*\*[^\n]*?\*\*｜(.*?)(?=\n- \*\*|\n+# |\Z)"
    excerpts = [text.rstrip("\n") for text in re.findall(pattern, excerpt_text, flags=re.S | re.M)]
    refs = []
    unresolved = []
    for i, excerpt in enumerate(excerpts, 1):
        parents = [u["document_id"] for u in xhs if excerpt and u["text"].startswith(excerpt)]
        if len(parents) == 1:
            refs.append(parents[0])
        else:
            unresolved.append({"bullet": i, "empty": not excerpt, "candidates_from_text": parents})
    return {"source": source_locator(raw_path, base), "source_sha256": file_hash(raw_path),
            "exact_source_text_and_physical_record_matches": len(seen),
            "platform_display_counts": dict(declared), "xhs_embedded_excerpts": {
                "source": source_locator(excerpt_path, base), "source_sha256": file_hash(excerpt_path),
                "bullets": len(excerpts), "unambiguous_text_prefix_matches": len(refs),
                "distinct_comment_ids_matched": len(set(refs)), "unresolved": unresolved}}


def build(base, out, selection, heldout=HELDOUT, registry=REGISTRY):
    canonical = base / "normalized/corpus.jsonl"
    with canonical.open(encoding="utf-8") as stream:
        docs = [json.loads(line) for line in stream]
    parents = {(d["source"]["platform"], d["source"]["native_id"]): d for d in docs}
    doc_by_id = {d["document_id"]: d for d in docs}
    if len(parents) != len(docs) or len(doc_by_id) != len(docs):
        raise ValueError("multiple canonical articles share a source identifier")
    populated = [d["document_id"] for d in docs if d.get("comments")]
    if populated:
        raise ValueError(f"embedded structured comments require reconciliation: {populated[:5]}")
    released = json.loads(registry.read_text(encoding="utf-8"))
    published_ids = {(doc_by_id[doc]["source"]["platform"], native): f"{doc}:comment-{i:04d}"
                     for doc, native_ids in released.items() if doc in doc_by_id
                     for i, native in enumerate(native_ids, 1)}
    comments = defaultdict(list)
    platforms = {}
    for platform, field in PARENT_FIELDS.items():
        path = base / f"source/database/{platform}/{platform}_comments.csv"
        units, platforms[platform] = comment_units(platform, path, field, parents, base, published_ids)
        for unit in units:
            comments[unit["parent_document_id"]].append(unit)
    pilot, selected = contextual_units(selection, doc_by_id, comments)
    held, held_ids = contextual_units(heldout, doc_by_id, comments)
    if selected.intersection(held_ids):
        raise ValueError("held-out parents overlap development parents")
    duplicates = defaultdict(list)
    for d in docs:
        if d["text"].strip():
            duplicates[d["text"]].append(d["document_id"])
    report = {
        "canonical_sha256": file_hash(canonical), "article_count": len(docs),
        "article_counts_by_platform": dict(Counter(d["source"]["platform"] for d in docs)),
        "empty_article_ids": [d["document_id"] for d in docs if not d["text"].strip()],
        "exact_nonempty_article_text_groups": [v for v in duplicates.values() if len(v) > 1],
        "canonical_articles_with_embedded_comment_objects": populated, "platforms": platforms,
        "raw_comment_rows": sum(p["csv_rows"] for p in platforms.values()),
        "unique_comments": sum(p["unique_comment_ids"] for p in platforms.values()),
        "nonempty_comments": sum(p["unique_comment_ids"] - p["empty_comment_bodies"] for p in platforms.values()),
        "articles_with_captured_comments": len(comments),
        "articles_without_captured_comments": len(docs) - len(comments),
        "comment_reply_to_ids_available": False, "pilot_articles": len(selected),
        "pilot_comments": len(pilot) - len(selected), "pilot_units": len(pilot),
        "released_comment_ids_sha256": file_hash(registry),
        "heldout_articles": len(held_ids), "heldout_comments": len(held) - len(held_ids),
        "heldout_units": len(held), "heldout_empty_comments": sum(u["record_type"] == "comment" and not u["text"].strip() for u in held),
        "pilot_empty_comments": sum(u["record_type"] == "comment" and not u["text"].strip() for u in pilot),
    }
    report["source_audit"] = audit_sources(base, doc_by_id, comments)
    save(out / "comments.jsonl", (u for d in docs for u in comments.get(d["document_id"], [])), jsonl=True)
    save(out / "pilot/units.jsonl", pilot, jsonl=True)
    (out / "pilot/comment_threads.md").write_text(comment_reading_packet(pilot), encoding="utf-8")
    save(out / "heldout/units.jsonl", held, jsonl=True)
    save(out / "inventory.json", report)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--integrations", type=Path, default=INTEGRATIONS)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--selection", type=Path, default=SELECTION)
    args = parser.parse_args()
    report = build(args.integrations, args.output, args.selection)
    print(f"{report['article_count']} articles; {report['raw_comment_rows']} comment rows; "
          f"{report['unique_comments']} unique comments; {report['pilot_units']} pilot units")


if __name__ == "__main__":
    main()
