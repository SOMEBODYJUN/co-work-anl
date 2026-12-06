"""Audit every native LangExtract input chunk against one unchanged source unit."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

from .common import UPSTREAM, pinned_commit, write_json


def audit(doc, max_char_buffer):
    sys.path.insert(0, str(UPSTREAM / "langextract"))
    from langextract import chunking
    from langextract.core import data, tokenizer
    text = doc["text"]
    source = data.Document(text=text, document_id=doc["document_id"])
    chunks = chunking.ChunkIterator(text=text, document=source, max_char_buffer=max_char_buffer,
                                    tokenizer_impl=tokenizer.UnicodeTokenizer())
    intervals = []
    end = 0
    whitespace = 0
    for chunk in chunks:
        start, stop = chunk.char_interval.start_pos, chunk.char_interval.end_pos
        gap = text[end:start]
        if start < end or gap.strip() or chunk.chunk_text != text[start:stop]:
            raise ValueError(f"unfaithful chunk boundary at {start}")
        whitespace += len(gap)
        intervals.append({"start": start, "end": stop, "sha256": hashlib.sha256(chunk.chunk_text.encode()).hexdigest()})
        end = stop
    if text[end:].strip():
        raise ValueError("source tail lost")
    return {"document_id": doc["document_id"], "input_chars": len(text), "max_char_buffer": max_char_buffer,
            "upstream_commit": pinned_commit("langextract"), "native_entrypoint": "langextract.chunking.ChunkIterator",
            "text_sha256": hashlib.sha256(text.encode()).hexdigest(), "chunks": intervals,
            "inter_chunk_or_edge_whitespace": whitespace + len(text) - end}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", type=Path, required=True)
    p.add_argument("--unit", required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--max-char-buffer", type=int, default=3500)
    args = p.parse_args()
    with args.input.open(encoding="utf-8") as f:
        docs = [d for d in map(json.loads, f) if d["document_id"] == args.unit]
    if len(docs) != 1 or args.max_char_buffer <= 0:
        p.error("choose exactly one source unit and a positive chunk size")
    report = audit(docs[0], args.max_char_buffer)
    write_json(args.output, report)
    print(f"{report['document_id']}: {report['input_chars']} characters in {len(report['chunks'])} chunks")


if __name__ == "__main__":
    main()
