"""Readable text views with exact, reversible links to the immutable source.

Only transport artifacts are normalized here.  Relevance, advertisements,
contradictions and uncertain meaning are decided by Work GPT and retained as
annotations, never removed by keyword rules.
"""
from __future__ import annotations

import html
import re

TOKEN = re.compile(r"&(?:#[0-9]+|#x[0-9a-fA-F]+|[A-Za-z][A-Za-z0-9]+);|\r\n|\r|\t|\u200b|\ufeff")


def readable_view(raw: str) -> dict:
    pieces, runs, edits = [], [], []
    cursor = view_cursor = 0

    def add(start, end, text, kind):
        nonlocal view_cursor
        pieces.append(text)
        runs.append({"raw_start": start, "raw_end": end, "view_start": view_cursor,
                     "view_end": view_cursor + len(text), "kind": kind})
        view_cursor += len(text)

    for match in TOKEN.finditer(raw):
        if match.start() > cursor:
            add(cursor, match.start(), raw[cursor:match.start()], "identity")
        token = match.group()
        if token.startswith("&"):
            replacement, reason = html.unescape(token), "decode-html-entity"
        elif token in {"\r", "\r\n"}:
            replacement, reason = "\n", "normalize-line-ending"
        elif token == "\t":
            replacement, reason = " ", "show-tab-as-space"
        else:
            replacement, reason = "", "remove-invisible-transport-character-from-view"
        add(match.start(), match.end(), replacement, reason)
        edits.append({"raw_start": match.start(), "raw_end": match.end(),
                      "original": token, "replacement": replacement, "reason": reason})
        cursor = match.end()
    if cursor < len(raw):
        add(cursor, len(raw), raw[cursor:], "identity")
    return {"text": "".join(pieces), "runs": runs, "edits": edits,
            "policy": "display-only; source bytes and evidence offsets remain unchanged"}


def raw_interval(view: dict, start: int, end: int) -> tuple[int, int]:
    if not (0 <= start < end <= len(view["text"])):
        raise ValueError("invalid view interval")
    active = [r for r in view["runs"] if r["view_start"] < end and start < r["view_end"]]
    first, last = active[0], active[-1]
    raw_start = first["raw_start"] + start - first["view_start"] if first["kind"] == "identity" else first["raw_start"]
    raw_end = last["raw_start"] + end - last["view_start"] if last["kind"] == "identity" else last["raw_end"]
    return raw_start, raw_end
