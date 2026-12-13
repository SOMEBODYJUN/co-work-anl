"""After the independent lock, compare published branches and vary three decisions."""
import csv
import json
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from collections import defaultdict
import sys

from enumerate_independent import HERE, INPUT, bounds, aggregate, ODDS, write, count_completions, score

FRESH = INPUT.parents[1]
GATES = HERE.parent / "gate_contrast_next"
ROOT = HERE.parents[4]


def read(path, sep=","):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter=sep))


def verify(scopes):
    saved = read(HERE / "locked/independent.csv")
    cases = {row["ABC"]: row for row in saved if row["unit"] == "panel" and row["odds"] == "2.0"}
    diffs = []
    for branch in read(FRESH / "feedback/branch_scores.csv"):
        key = "".join(branch[x + "_started"] for x in ("pku", "auto", "zju"))
        before = cases[key]
        for new, old in [("min", "low"), ("max", "high")]:
            assert before["slope_" + new] == branch["slope_" + old]
            diffs.append(abs(float(before["gain_" + new]) - float(branch["odds_2_" + old])))
    assert len(diffs) == 16 and max(diffs) < 1e-14
    print("8 completions at odds 2, max absolute error", max(diffs))
    panel = [r for r in read(FRESH / "results/gains.csv") if r["panel"] == "new_sources"]
    for r in panel:
        odds = F(r["odds"])
        # Evaluate the fitted odds at full printed precision, without refitting the training sample.
        calc = defaultdict(list)
        for (family, scope), rows in scopes.items():
            scores = [score(*s, odds)[2] for s in count_completions(rows, {})]
            calc[family].append((min(scores), max(scores)))
        for i, field in enumerate(("gain_low", "gain_high")):
            estimate = sum(sum(pair[i] for pair in li) / len(li) for li in calc.values()) / len(calc)
            diffs.append(abs(estimate - float(r[field])))
    assert len(panel) == 8 and max(diffs) < 1e-14
    print("8 profile weights + 8 completions, max absolute error", max(diffs))


def modify(cross, heading):
    scopes = defaultdict(list)
    for row in read(INPUT):
        if cross and (row["scope"], row["target"]) == ("AI26S", "国科大叉院"):
            row["strict_a"] = "?"
        if heading and row["scope"] == "AI26P" and row["target"] in ("南大智科", "南大AI院"):
            row["expanded"] = "0"
        scopes[row["family"], row["scope"]].append(row)
    return scopes


def results():
    output = []
    for cross, heading, condition, weighting in (
        (False, False, {}, "table"),
        (True, False, {}, "table"),
        (False, True, {}, "table"),
        (True, True, {}, "table"),
        (False, False, {"B": 0}, "table"),
        (False, False, {}, "entry"),
    ):
        scopes = modify(cross, heading)
        estimates = bounds(scopes, condition)
        for odds in ODDS:
            if weighting == "entry":
                # The only informative family has 9 summer + 4 pre entries with fixed denominators.
                assert all(not any(estimate[odds]) for (family, _), estimate in estimates.items()
                           if family != "ZH-1526FB067A")
                sizes = {s: {state[0] for state in count_completions(rows, condition)}
                         for (f, s), rows in scopes.items() if f == "ZH-1526FB067A"}
                assert sizes == {"AI26S": {9}, "AI26P": {4}}
                summer, pre = [estimates["ZH-1526FB067A", s][odds] for s in ("AI26S", "AI26P")]
                values = tuple((9 * a + 4 * b) / (13 * 4) for a, b in zip(summer, pre))
            else:
                values = aggregate(estimates, odds)
            output.append([int(cross), int(heading), int(bool(condition)), weighting, float(odds), *values])
    return output


def gate_decisions():
    # Same five targets and shared unknowns, compare both to P-only directly.
    rows = [r for r in read(GATES / "paths.psv", "|") if r["id"] in ("C2", "D2", "E1", "F1", "G1")]
    assert len(rows) == 5
    assert [r["W"] for r in rows] == ["?", "0", "0", "?", "?"]
    assert [r["P"] for r in rows] == ["?", "1", "?", "1", "1"]
    out = []
    for w_miss in (1, 2):
        for u in range(4):
            for v in range(3):
                costs = {"old": 5 - u + 3 + v, "both": 5 - u + 2 - v,
                         "project": w_miss * u + 2 - v, "neither": w_miss * u + 3 + v}
                out.append([w_miss, u, v, *costs.values(), F(costs["both"] - costs["project"], 5),
                            F(costs["project"] - min(costs.values()), 5),
                            F(costs["both"] - min(costs.values()), 5)])
    return out


def spans():
    anchors = {
        "ZH-1526FB067A": [
            "参加了笔试，通过后没去雁栖湖",
            "因为当时在浙大线下实习，且与pku大数据冲突，故鸽",
            "中午约了北大人工智能研究院的老师面试沟通",
            "由于北京实在去太多次了，故释放",
            "在预推免面试前把浙大给释放了",
            "1. 南大lamda、AI院、智科",
            "确实如他所说帮我捞入营了，但是和学校评资格冲突了无奈释放",
            "两轮面完不久就收到了lamda考核通过的邮件",
            "自己连AI院都没入",
        ],
        "ZH-B8404EDAE7": [
            "中科院自所（8.12-8.13）",
            "本人是第一批。自所入营以及考核均为强com。考核仅有面试",
            "考核：无需ppt，中文口述自我介绍3mins，然后老师提问12mins",
            "初筛之后，会有邮件让你做一个项目（大概一周）",
        ],
        "ZH-1494BB8D37": [
            "自所：8.12-8.13主包报名的是第一批预推免",
            "主包报名的小组是 NLPR 组",
            "全部面试结束的第二天下午就发了优营结果",
        ],
        "ZH-3E45A83C04": [
            "中科院自动化所仅面试",
            "南大 LAMDA学硕✅✅Offer，但被学院初筛掉",
            "我选的是 rl 组内的一位导师。拿到 offer 后非常不幸被学院筛掉",
        ],
        "ZH-8C7F8560E9": ["中科院计算所VIPL未入营但霸面超超弱com，没入营也可以来面试未优营"],
        "ZH-5BF16C9066": ["自动化所 NLPR我走的中关村联培"],
    }
    matches = []
    with (ROOT / "data/sources/articles.jsonl").open(encoding="utf-8") as f:
        for article in map(json.loads, f):
            name, text = article["source_id"], article["text"]
            for anchor in anchors.pop(name, []):
                assert text.count(anchor) == 1, (name, anchor)
                pos = text.index(anchor)
                matches.append([name, article["sha"], pos, pos + len(anchor), anchor])
    assert not anchors
    return matches


def main(output):
    output.mkdir(exist_ok=True, parents=True)
    verify(modify(False, False))
    write(output, "evidence", "source_id sha start stop quote", spans())
    write(output, "sensitivity",
          "cross_unknown single_heading auto_assumed_no within_family odds slope_min slope_max log_min log_max gain_min gain_max",
          results())
    write(output, "gate_costs",
          "miss_W count_W_positive count_extra_P loss_old loss_both loss_project loss_neither gain_project_over_both_per_target regret_project regret_both",
          gate_decisions())
    files = [INPUT, HERE/"locked/independent.csv", FRESH/"results/gains.csv", FRESH/"feedback/branch_scores.csv",
             GATES/"paths.psv", HERE/"source_first.md", HERE/"enumerate_independent.py", HERE/"locked/margins.csv"]
    write(output, "fingerprints", "file sha256",
          [[str(p.relative_to(ROOT)), sha256(p.read_bytes()).hexdigest()] for p in files])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
