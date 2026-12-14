"""Find numeric cohort-funnel passages in the frozen articles and comments."""
import argparse
from csv import DictWriter
from hashlib import sha256
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
UNIT_COUNT = r"(?:\d{1,4}|几[十百]|[一二两三四五六七八九十百]{1,4})(?:\s*[+＋多余来])?\s*(?:个人|人|名|位|个)"
INVITATION = r"(?:报名|投递|入围|入营|进营|获邀|通过初审|进复试|考核名单)"
ATTENDANCE = r"(?:实到|到场|到考|来考|实际|实参|参营|参加|到校|到线下|来了|只来|缺席|弃考|弃权|放弃|没来)"
RESULT = r"(?:优营|录取|拟录取|入选|offer|合格|选拔|结果|名额|进组)"
CONTRACTION = re.compile(r"\d{1,4}\s*(?:\(|（)?\s*(?:进|取|录|选)\s*\d{1,4}")


def near(terms, forward=20, backward=15):
    return re.compile(rf"{terms}[^\d\n。；！？]{{0,{forward}}}{UNIT_COUNT}|"
                      rf"{UNIT_COUNT}[^\d\n。；！？]{{0,{backward}}}{terms}", re.I)


INVITE = near(INVITATION)
ATTEND = near(ATTENDANCE)
OUTCOME = near(RESULT)


def find(text):
    for pattern, mode in ((INVITE, "invite_attendance"),
                          (CONTRACTION, "numeric_contraction"),
                          (ATTEND, "attendance_outcome")):
        for match in pattern.finditer(text):
            start = max(0, match.start() - 125)
            end = min(len(text), match.end() + 165)
            span = text[start:end]
            if mode == "invite_attendance" and not ATTEND.search(span):
                continue
            if mode == "numeric_contraction" and not (ATTEND.search(span) or INVITE.search(span)):
                continue
            if mode == "attendance_outcome" and not OUTCOME.search(span):
                continue
            yield mode, start, end, match.start(), match.end()


def main(output):
    output.mkdir(parents=True, exist_ok=True)
    inputs = {}
    fields = ("source_id", "kind", "source_sha", "rules", "hits", "context_start", "context_end",
              "anchor_start", "anchor_end", "title", "context")
    with (output / "candidates.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for kind in ("articles", "comments"):
            path = ROOT / "data/sources" / (kind + ".jsonl")
            raw = path.read_bytes()
            scanned = selected = 0
            for line in raw.splitlines():
                doc = json.loads(line)
                scanned += 1
                text = doc["text"]
                hits = list(find(text))
                if not hits:
                    continue
                selected += 1
                rules = sorted({h[0] for h in hits})
                _, lhs, rhs, a, b = max(hits, key=lambda h: (
                    sum(bool(p.search(text[h[1]:h[2]])) for p in (INVITE, ATTEND, OUTCOME)),
                    -h[1]))
                writer.writerow(dict(source_id=doc["source_id"], kind=kind, source_sha=doc["sha"],
                                     rules="|".join(rules), hits=len(hits), context_start=lhs,
                                     context_end=rhs, anchor_start=a, anchor_end=b,
                                     title=doc.get("title", ""), context=" ".join(text[lhs:rhs].split())))
            inputs[str(path.relative_to(ROOT))] = dict(sha256=sha256(raw).hexdigest(),
                                                       scanned=scanned, candidates=selected)
    (output / "frame.json").write_text(json.dumps(inputs, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    main(parser.parse_args().output)
