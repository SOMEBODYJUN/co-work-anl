"""Screen held-out bodies for long verbatim overlaps missed by exact family construction."""
import collections
import json
from pathlib import Path
import re

STUDY = Path(__file__).resolve().parents[2]
ROOT = STUDY.parents[2]
WINDOW = 24
ID = re.compile(r"(?:ZH|XH|TI)-[A-F0-9]{10}")
SPACE = re.compile(r"\s+")


def windows(body):
    return {body[i:i + WINDOW] for i in range(len(body) - WINDOW + 1)}


def report():
    design = json.loads((STUDY / "protocol/materials.json").read_text())
    holdout = {row["source_id"] for row in design["materials"] if row["phase"] == "holdout"}
    development = {row["source_id"] for row in design["materials"]} - holdout
    historic = set()
    for base in ("research/A", "research/knowledge_transfer", "research/synthesis", "prompts/history", "verification"):
        for path in (ROOT / base).rglob("*"):
            if STUDY not in path.parents and path.suffix in {".md", ".json", ".jsonl", ".csv"}:
                historic.update(ID.findall(path.read_text(encoding="utf-8", errors="replace")))

    index = collections.defaultdict(set)
    sizes = {}
    for sid in sorted(holdout):
        source = json.loads((STUDY / f"inputs/{sid}.json").read_text())
        keys = windows(SPACE.sub("", source["article"]["text"]))
        sizes[sid] = len(keys)
        for key in keys:
            index[key].add(sid)

    hits = []
    corpus_size = 0
    with (ROOT / "data/sources/articles.jsonl").open(encoding="utf-8") as articles:
        for line in articles:
            article = json.loads(line)
            corpus_size += 1
            other = article["source_id"]
            keys = windows(SPACE.sub("", article["text"]))
            counts = collections.Counter(sid for key in keys for sid in index.get(key, ()) if sid != other)
            for sid, count in counts.items():
                # Five hits can be one contiguous 28-character span. Keep this
                # broad screen separate from a judgment of material exposure.
                if count < 5:
                    continue
                hits.append({"holdout": sid, "source": other, "title": article["title"],
                             "shared_24_char_windows": count,
                             "holdout_fraction": round(count / sizes[sid], 4),
                             "other_fraction": round(count / len(keys), 4),
                             "development_input": other in development,
                             "historic_reference": other in historic,
                             "other_holdout_input": other in holdout})
    hits.sort(key=lambda hit: (-hit["holdout_fraction"], -hit["shared_24_char_windows"], hit["holdout"], hit["source"]))
    return {"holdout_inputs": len(holdout), "articles_screened": corpus_size,
            "scope": "Whitespace-stripped article body only; distinct shared 24-character windows, minimum five. This does not detect paraphrases, comments, unseen sources, or whether a historic reference was actually read.",
            "hits": hits}


if __name__ == "__main__":
    print(json.dumps(report(), ensure_ascii=False, indent=2))
