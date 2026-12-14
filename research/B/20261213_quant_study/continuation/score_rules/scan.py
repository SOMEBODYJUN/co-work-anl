"""Find source passages for human interpretation of scoring rules."""
import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path
import re
import unicodedata

PATTERNS = {
    "gate": r"(?:单科|单项|机试|机考|笔试|面试|考核|编程|数学|英语|专业课)[^，。；！\n]{0,16}(?:及格|合格线|一票否决|淘汰|分数线|不计入|不参与)|(?:低于|不低于|至少|不满|不及|未满|不足|满)\s*\d{1,3}\s*分[^，。；！\n]{0,14}(?:面试|淘汰|不合格|优营|不予|不录取|不通过)|一票否决|不计入总成绩|不进面试|不进面|必须及格",
    "weights": r"(?:占比|占总分|权重|加权|综合成绩|最终成绩|总成绩|总评|总分|面试占|笔试占|机试占|机考占|折算|核算|计入总分)[^，。；！\n]{0,22}(?:\d+(?:\.\d+)?\s*[%％]|\d{2,3}\s*分|[×＋+*]|\d\s*[:：]\s*\d)",
    "scores": r"(?:机试|机考|笔试|面试)[^，。；！\n]{0,18}\d{1,3}\s*[/／]\s*\d{2,3}",
    "sum": r"(?:机试|机考|笔试|面试|上机|初审|英语)[^，。；！\n]{0,12}(?:\d{2,3}\s*分|\d+[%％])[^。；！\n]{0,25}(?:机试|机考|笔试|面试|上机|英语)[^，。；！\n]{0,10}(?:\d{2,3}\s*分|\d+[%％])",
    "rank_gate": r"(?:笔试|机试|机考|上机)[^。；！\n]{0,22}(?:前\s*\d+[^，。；！\n]{0,8}(?:进面|面试)|(?:前\s*\d+%|排名)[^，。；！\n]{0,9}(?:录取|淘汰|筛掉))",
}


def corpus(root):
    for filename in ("articles.jsonl", "comments.jsonl"):
        with (root / "data" / "sources" / filename).open(encoding="utf-8") as stream:
            yield from map(json.loads, stream)


def find(root):
    rows = []
    for source in corpus(root):
        body = unicodedata.normalize("NFKC", source["text"])
        snippets = defaultdict(list)
        for name, pattern in PATTERNS.items():
            for match in re.finditer(pattern, body):
                snippets[name].append(body[max(0, match.start()-58):match.end()+75].replace("\n", " "))
        if snippets:
            rows.append({
                "source_id": source["source_id"],
                "thread_id": source["thread_id"],
                "kind": source["kind"],
                "title": source["title"],
                "patterns": ",".join(snippets),
                "pattern_count": len(snippets),
                "hits": sum(min(len(v), 5) for v in snippets.values()),
                "contexts": json.dumps(snippets, ensure_ascii=False),
            })
    return sorted(rows, key=lambda r: (-r["pattern_count"], -r["hits"], r["source_id"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    rows = find(args.root)
    with args.out.open("w", encoding="utf-8", newline="") as stream:
        columns = ("source_id", "thread_id", "kind", "title", "patterns", "pattern_count", "hits", "contexts")
        writer = csv.DictWriter(stream, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
