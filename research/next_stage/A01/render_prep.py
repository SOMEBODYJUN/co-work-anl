"""Render and source-check the award/project preparation note from a claim version."""
from argparse import ArgumentParser
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent


def render(claim_path, version):
    data = json.loads(claim_path.read_text())
    claims = {row["id"]: row for row in data["claim_versions"]}
    if version is None:
        current = [row for row in claims.values()
                   if row["status"] == "current" and row["consumer"] == "prep:award_work"]
        if len(current) != 1:
            raise ValueError("expected one effective preparation claim")
        claim = current[0]
    else:
        claim = claims[version]
    refs = {row["key"]: row for row in data["evidence"]}
    with (REPO / "data/sources/articles.jsonl").open() as stream:
        corpus = {row["source_id"]: row for row in map(json.loads, stream)}
    lines = ["# 竞赛作品准备说明", "", f"依据版本 {claim['id']}", "", claim["claim"], "", "## 回原文", ""]
    for key in claim["evidence"]:
        ref = refs[key]
        source = corpus[ref["source_id"]]
        if source["sha"] != ref["sha"] or source[ref["field"]][ref["start"]:ref["end"]] != ref["quote"]:
            raise ValueError(f"unverified evidence {key}")
        lines.append(f"- {ref['source_id']}，{ref['layer']}，原文字符 {ref['start']}–{ref['end']}。")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--claims", type=Path, default=HERE / "award_claims.json")
    parser.add_argument("--version")
    args = parser.parse_args()
    print(render(args.claims, args.version), end="")
