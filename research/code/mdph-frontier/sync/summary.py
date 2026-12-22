"""Summarize per-family medians and paired comparisons without extrapolating caps."""
import csv
from statistics import median
from collections import defaultdict
from pathlib import Path
import sys

def main(source):
    rows = list(csv.DictReader(source.open()))
    by_problem = defaultdict(dict)
    for r in rows:
        key = r["family"], int(r["n"]), int(r["seed"]), int(r["rep"]), r["tol"], r["cap"]
        assert r["method"] not in by_problem[key], key
        assert (float(r["residual"]) <= float(r["tol"])) == (r["status"] == "ok")
        assert 0 <= int(r["accepted_gt2"]) <= int(r["proposed_gt2"]) <= int(r["steps"]) + 1
        assert int(r["evals"]) == 1 + int(r["steps"]) + int(r["reject"])
        by_problem[key][r["method"]] = r
    groups = defaultdict(list)
    for key, methods in by_problem.items():
        assert len(methods) == 13, key
        good = [float(r["loss"]) for r in methods.values() if r["status"] == "ok"]
        for name, r in methods.items():
            r["gap"] = float(r["loss"]) - min(good) if good else float("nan")
            groups[key[:2] + (name,)].append(r)
    def val(rs, name, scale=1):
        return f"{scale*median(float(r[name]) for r in rs):.7g}" if rs else ""
    fields = ("family,n,method,runs,ok,steps_all,ms_all,us_per_step_all,evals_all,curvs_all,"
              "reject_all,steps_ok,ms_ok,tau_gt2_hits,tau_gt2_proposals,tau_gt2_per_accepted,"
              "residual_all,loss_all,gap_all,rmse_all").split(",")
    out = source.with_name(source.stem+"_summary.csv")
    with out.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(fields)
        for (family,n,method),rs in sorted(groups.items()):
            good = [r for r in rs if r["status"] == "ok"]
            hits = sum(int(r["accepted_gt2"]) for r in rs)
            props = sum(int(r["proposed_gt2"]) for r in rs)
            steps = sum(int(r["steps"]) for r in rs)
            w.writerow([family,n,method,len(rs),len(good),val(rs,"steps"),val(rs,"sec",1000),
                        val(rs,"us_per_step"),val(rs,"evals"),val(rs,"curvs"),val(rs,"reject"),
                        val(good,"steps"),val(good,"sec",1000),hits,props,f"{hits/max(1,steps):.5g}",
                        val(rs,"residual"),val(rs,"loss"),val(rs,"gap"),val(rs,"rmse")])
    print(f"{len(rows)} runs on {len(by_problem)} cases. Medians include caps unless marked ok.")
    for candidate in ("Profile", "ProfileCG"):
        aa = [d[candidate] for d in by_problem.values()]
        print(candidate, sum(r["status"]=="ok" for r in aa), "converged.",
              "tau>2 accepted / proposed / all accepted steps:",
              *(sum(int(r[k]) for r in aa) for k in ("accepted_gt2","proposed_gt2","steps")))
        print("baseline: common successes, candidate faster, median(baseline time / candidate time)")
        for name in sorted(methods):
            if name==candidate:
                continue
            speed = [float(d[name]["sec"])/float(d[candidate]["sec"])
                     for d in by_problem.values() if d[name]["status"]==d[candidate]["status"]=="ok"]
            print(name, len(speed), sum(t>1 for t in speed), f"{median(speed):.3f}" if speed else "-")
    print("Max absolute gap for converged cases",max(abs(r["gap"]) for r in rows if r["status"]=="ok"))
if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv)>1 else "raw.csv"))
