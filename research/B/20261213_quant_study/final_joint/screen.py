"""Find candidate sources without adjudicating applicant actions or their sequence."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import argparse
import json
import re
import sys

HERE = Path(__file__).resolve().parent
B = HERE.parent
ROOT = B.parents[2]
A = ROOT / "research/A/20261212_language_study"
sys.path.insert(0, str(B / "joint_followup/options"))
from retrieve import corpus, write

ADMISSION = re.compile(r"保研|推免|夏令营|入营|预录取|入围")
TERMS = {
    "after_signal": re.compile(
        r"(?:拿到|收到|得知|出了|确认|通过|名单|入[营围]|进[营面]|被拒|落选|没入|未入|通知|确定|没进|入面)"
        r"[^。！？\n]{0,28}(?:(?:才|赶紧|立刻|临时|突击|才有|没有时间|只有|没时间|来不及|没)"
        r"[^。！？\n]{0,12}(?:准备|复习|练习|刷题)|(?:开始|重新|接着)[^。！？\n]{0,8}(?:准备|复习|练习|刷题))"
    ),
    "not_prepared": re.compile(
        r"(?:没入营|没进营|没入围|没进面|没通知|没入面|未入营|没有入营)[^。！？\n]{0,38}"
        r"(?:没准备|没有准备|不准备|不用准备|没复习)|"
        r"(?:没[有怎么]{0,3}准备|没有针对|没[有怎么]{0,3}复习|来不及(?:准备|复习)|没时间(?:准备|复习))"
        r"[^。！？\n]{0,24}(?:没去|不敢去|不去|放弃|不参加|笔试|机试|面试)|"
        r"(?:放弃|没去|不敢去|不参加)[^。！？\n]{0,24}(?:没[有怎么]{0,3}准备|没[有怎么]{0,3}复习)"
    ),
    "prior_prepare": re.compile(
        r"(?:报名前|申请前|出通知前|出名单前|没出名单|提前|大三下|五月份|六月初|六月中旬|5月|6月)"
        r"[^。！？\n]{0,25}(?:复习|练习|刷题|准备)[^。！？\n]{0,25}"
        r"(?:复试|夏令营|专业课|面试|机试|英语|笔试|数据结构|数分|高代|数学分析)"
    ),
    "late_paper": re.compile(
        r"(?:报名|提交|申请|系统|材料|入营)[^。！？\n]{0,28}(?:还没|还未|来不及|没出|未出|等到|后来|拿不到|没法|盖章|公章)"
        r"[^。！？\n]{0,25}(?:成绩|排名|成绩单|六级|论文|证明|证书|章)|"
        r"(?:六级|成绩单|排名|证明|证书|论文)[^。！？\n]{0,16}(?:还没|没来得及|才出|还未|来不及|暂时|一直没)"
        r"[^。！？\n]{0,17}(?:报名|夏令营|提交|发|上传|申请|开|截止|用)"
    ),
    "short_window": re.compile(
        r"(?:收到|通知|名单|得知|入营|入面)[^。！？\n]{0,22}"
        r"(?:前一天|前一晚|只有.{0,6}[天晚周]|只剩.{0,6}[天晚周]|(?:一|两|三|四|\d+)天后)"
        r"[^。！？\n]{0,24}(?:面试|考试|笔试|机试|复习|准备|开营)"
    ),
}

KNOWN_A = {"ZH-4807042AA2", "ZH-9997A81FDE", "ZH-1526FB067A", "ZH-88B64037D1"}


def collect():
    docs, ids, fingerprints, prior = corpus()
    for folder, suffix in [("primary", ".first.json"), ("m2", ".json")]:
        for path in sorted((A / "outputs" / folder).glob(f"*{suffix}")):
            sid = path.name.removesuffix(suffix)
            if sid in ids:
                prior[ids[sid]["family"]].add("recent_A")
    rows = []
    for sid, doc in sorted(docs.items()):
        thread = docs[doc["thread_id"]]
        if not ADMISSION.search(thread["title"] + thread["text"] + doc["text"]):
            continue
        matches = {name: list(pattern.finditer(doc["text"])) for name, pattern in TERMS.items()}
        if not any(matches.values()) and sid not in KNOWN_A:
            continue
        overlap = "|".join(sorted(prior.get(ids[sid]["family"], ())))
        score = sum(min(3, len(matches[k])) * w
                    for k, w in zip(TERMS, (4, 4, 2, 1, 3), strict=True))
        rows.append(dict(source_id=sid, thread=doc["thread_id"], kind=doc["kind"],
                         family=ids[sid]["family"], title=thread["title"].splitlines()[0],
                         sha=doc["sha"], title_year=thread["year"], chars=len(doc["text"]),
                         prior=overlap, from_A=int(sid in KNOWN_A), score=score,
                         **{name: len(hits) for name, hits in matches.items()}))
    return sorted(rows, key=lambda r: (not r["from_A"], -r["score"], r["source_id"])), fingerprints


def run(output):
    rows, fingerprints = collect()
    output.mkdir()
    write(output / "candidates.csv", rows)
    counts = Counter((r["kind"], bool(r["prior"])) for r in rows)
    (output / "frame.json").write_text(json.dumps({
        "scanned_sources": 8488,
        "counts": {f"{kind}_{'prior' if prior else 'new'}": n for (kind, prior), n in counts.items()},
        "candidate_families": len({r["family"] for r in rows}),
        "source_inputs": fingerprints,
        "design_sha256": sha256((HERE / "DESIGN.md").read_bytes()).hexdigest(),
        "screen_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "source_exclusion_note": "Prior includes frozen B and specified early B and recent A inputs, not every prior B topic",
    }, ensure_ascii=False, sort_keys=True, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    run(parser.parse_args().output)
