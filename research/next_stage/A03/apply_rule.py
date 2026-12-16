"""Select review cases from the locked first-reading window."""

import csv
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
reader = HERE / "window1_reader"
first = (reader / "first.jsonl").read_bytes()
expected = (reader / "first.sha256").read_text().split()[0]
if hashlib.sha256(first).hexdigest() != expected:
    raise ValueError("first readings differ from the lock")

window = json.loads((HERE / "window1.json").read_text())["window"]
rows = {row["source_id"]: row for row in map(json.loads, first.splitlines())}
if rows.keys() != {row["source_id"] for row in window}:
    raise ValueError("the readings do not cover the frozen window")

triggered = {sid for sid, row in rows.items() if row["material_change"] or row["uncertainty"]}
order = sorted(rows, key=lambda sid: hashlib.sha256(f"A03-20261215-reviewed:{sid}".encode()).hexdigest())
untriggered = [sid for sid in order if sid not in triggered]
sample = {sid: "hash_sample" for sid in untriggered[:8]}
for field in ("zero_increment", "novel_type"):
    for sid in untriggered:
        if rows[sid][field] and sid not in sample:
            sample[sid] = field
            break

out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(["source_id", "chars_with_title", "material_change", "uncertainty", "zero_increment",
              "novel_type", "selected_by"])
for frozen in window:
    sid = frozen["source_id"]
    row = rows[sid]
    route = "triggered" if sid in triggered else sample.get(sid, "not_selected")
    out.writerow([sid, frozen["chars_with_title"], *(row[k] for k in (
        "material_change", "uncertainty", "zero_increment", "novel_type")), route])
