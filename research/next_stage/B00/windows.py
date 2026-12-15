"""One deadline, one processing delay and one state of the three slots per scenario."""
import json
from itertools import product
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory

# Hours elapsed since the stated hypothetical trigger. These are not observed timestamps.
AGES = {"one_vacant": [], "all_recent": [(0,0)]*3,
        "earliest_slot_32h_old": [(32,32), (20,20), (10,10)],
        "earliest_notice_10h_old": [(10,10), (8,8), (4,4)],
        "submission_ages_unconfirmed": [(0,48)]*3,
        "one_30h_old": [(30,30), (0,0), (0,0)]}


def interval(ages, early):
    if not ages:
        return 0, 0
    assert len(ages) == 3 and all(0 <= lo <= hi for lo,hi in ages)
    before = min(max(0,48-hi) for lo,hi in ages)
    after = min(max(0,48-lo) for lo,hi in ages)
    if early:
        # E is a potential earlier release. The first usable slot is min(natural, E).
        before = min(before, early[0])
        after = min(after, early[1])
    # Independent check over the complete endpoint product. Feasibility is monotone.
    endpoints = [min([max(0,48-a) for a in x] + ([extra] if extra is not None else []))
                 for x in product(*ages) for extra in (early or [None])]
    assert (before,after) == (min(endpoints), max(endpoints))
    return before, after


def test(scenario, deadline, processing, early=None):
    lo, hi = interval(AGES[scenario], early)
    return dict(scenario=scenario, deadline_h=deadline, processing_h=processing,
                trigger="notice" if "notice" in scenario else "submission" if AGES[scenario] else "vacant",
                ages_h="|".join(f"{a}-{b}" for a,b in AGES[scenario]),
                earlier_release_min_h=early[0] if early else "", earlier_release_max_h=early[1] if early else "",
                earliest_release_h=lo, latest_release_h=hi, possible=int(lo+processing <= deadline),
                guaranteed=int(hi+processing <= deadline))


def run(out, b, here, docs, pin, read, save, change):
    out.mkdir()
    folder = b / "final_decision"
    original = folder / "results"
    other = here.parent / "B01/opportunities/results"
    sys.path.insert(0, str(folder))
    import evaluate
    for p in ("evaluate.py", "filter.py", "follow.py"):
        pin(folder / p)
    pin(other.parent / "compare.py")
    anchors = [r for r in read(original/"anchors.csv") if r["id"] in {"K11","K12"}]
    refs = [dict(source_id=r["source"], kind=r["id"], quote=r["quote"], start=int(r["start"]),
                 end=int(r["stop"]), sha=r["sha"]) for r in anchors]
    refs += [r for r in json.loads(pin(other/"source_spans.json").read_text()) if r["kind"] != "experience"]
    for r in refs:
        doc = docs[r["source_id"]]
        assert doc["sha"] == r["sha"] and doc["text"][r["start"]:r["end"]] == r["quote"]
    save(out/"anchors.csv",refs)
    with TemporaryDirectory(dir=out) as temp:
        shutil.copyfile(original/"anchors.csv", Path(temp)/"anchors.csv")
        evaluate.dates(Path(temp))
        a = read(original/"slot_scenarios.csv")
        assert (Path(temp)/"slot_scenarios.csv").read_bytes() == (original/"slot_scenarios.csv").read_bytes()
    legacy = []
    for r in a:
        d, p = int(r["deadline_h"]), int(r["processing_h"])
        free = int(r["free"]) > 0
        all_new = test("one_vacant" if free else "all_recent",d,p)
        unknown = test("one_vacant" if free else "submission_ages_unconfirmed",d,p)
        elapsed = test("one_vacant" if free else "one_30h_old",d,p)
        assert all_new["guaranteed"] == int(r["no_early_unlock"]) == int(r["possible_low"]) == unknown["guaranteed"]
        assert unknown["possible"] == int(r["possible_high"])
        assert str(min(48,d-p) if d >= p else "-") == r["latest_unlock_h"]
        legacy.append(dict(used=r["used"], deadline_h=d, processing_h=p,
                           old_no_early_unlock=r["no_early_unlock"], vacant_or_all_fresh=all_new["possible"],
                           unknown_age_guaranteed=unknown["guaranteed"], unknown_age_possible=unknown["possible"],
                           vacant_or_single_30h=elapsed["possible"], remaining_h_30h=elapsed["latest_release_h"],
                           old_latest_unlock_h=r["latest_unlock_h"], processing_margin_h=d-p))
    assert len(legacy)==32
    save(out/"slot_scenarios.csv",legacy)
    change("final_decision","feasible",sum(int(r["old_no_early_unlock"]) for r in legacy),
           sum(r["vacant_or_single_30h"] for r in legacy),"32 scenarios; one lock 30 h old vs all fresh when full")
    linked = []
    for r in read(other/"slot_windows.csv"):
        s, d, p = r["scenario"], int(r["deadline_h"]), int(r["processing_h"])
        e = int(r["guaranteed_release_by_h"]) if r["guaranteed_release_by_h"] else None
        fixed = test(s,d,p,(e,e) if e is not None else None)
        revised = test(s,d,p,(0,e) if e is not None else None)
        for name in ("earliest_release_h","latest_release_h","possible","guaranteed"):
            assert fixed[name] == int(r[name])
        linked.append(dict(**revised, old_earliest_h=fixed["earliest_release_h"],
                           old_possible=fixed["possible"], old_guaranteed=fixed["guaranteed"]))
    assert len(linked)==30
    save(out/"slot_windows.csv",linked)
    for old,new in [("old_earliest_h","earliest_release_h"), ("old_possible","possible"), ("old_guaranteed","guaranteed")]:
        change("B01/opportunities","changed_"+new,0,sum(r[old]!=r[new] for r in linked),"30 scenarios; by 4 h vs at 4 h")
    short = [test("all_recent",d,1,e) for d in (0,1,2,4,5) for e in (None,(4,4),(0,4))]
    assert [(r["possible"],r["guaranteed"]) for r in short if r["deadline_h"]==2]==[(0,0),(0,0),(1,0)]
    assert interval([(49,49), (20,20), (2,2)],None) == (0,0)
    save(out/"short_deadlines.csv",short)
