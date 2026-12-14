"""Boundary cases and checks independent of the prefix counters."""
import unittest

from replay import BUDGETS, load, prefixes, score, seal_check, select


class TestReplay(unittest.TestCase):
    def test_no_skip(self):
        path = prefixes({"a": {"chars": 10}, "b": {"chars": 1}}, ["a", "b"])
        self.assertEqual(select(path, "chars", 9), (0, ()))
        self.assertEqual(select(path, "chars", 10), (10, ("a",)))
        self.assertEqual(select(path, "chars", 11), (11, ("a", "b")))
        self.assertEqual(select(path, "docs", 8), (11, ("a", "b")))

    def test_shared_unknown_and_distinct_family_representatives(self):
        reviews = {d: dict(work=w, firsthand="0", family=f, chars=50000)
                   for d, w, f in [("x", "?", "1"), ("y", "1", "2"), ("z", "0", "2")]}
        result = score(reviews, {"A": ["x", "y"], "B": ["x", "z"]})
        pair = result["pairs"][0]
        self.assertEqual((pair["shared_docs"], pair["shared_families"]), (1, 2))
        self.assertEqual((pair["work_low"], pair["work_high"]), (1, 1))
        self.assertEqual((pair["drop_family_work_low"], pair["drop_family_work_high"]), (0, 1))
        self.assertEqual(result["pairs"][-1]["work_high"], 0)

    def test_sealed_study(self):
        reviews, orders = load(seal_check())
        result = score(reviews, orders)
        self.assertEqual(len(result["cases"]), 4 * len(BUDGETS))
        self.assertEqual(len(result["pairs"]), 6 * len(BUDGETS))
        for r in result["budgets"]:
            order = orders[r["model"]]
            if r["unit"] == "docs":
                docs = order[:r["cap"]]
            else:
                docs = []
                remaining = r["cap"]
                for d in order:
                    remaining -= reviews[d]["chars"]
                    if remaining < 0:
                        break
                    docs.append(d)
            self.assertEqual(docs, r["ids"].split())
            self.assertEqual(r["work_low"], sum(reviews[d]["work"] == "1" for d in docs))
            self.assertEqual(r["work_high"], sum(reviews[d]["work"] != "0" for d in docs))
            self.assertEqual(r["firsthand"], sum(int(reviews[d]["firsthand"]) for d in docs))
        last = -1
        for row in result["frontier"]:
            self.assertEqual(row["from_chars"], last + 1)
            last = row["through_chars"]
            for m in ("factor", "meta", "task"):
                self.assertGreaterEqual(row["direct_work_low"], row[m + "_work_high"])
        self.assertEqual(last, 20000)


if __name__ == "__main__":
    unittest.main()
