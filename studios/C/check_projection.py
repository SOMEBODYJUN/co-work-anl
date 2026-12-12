#!/usr/bin/env python3
"""Inspect attendance projection against a local, frozen fusion database."""

import argparse
import json
import sqlite3
from pathlib import Path


ABSENCE_COUNTS = """
WITH absent AS (
    SELECT DISTINCT application_id
    FROM application_state_claims
    WHERE field = 'attendance' AND value = 'none' AND basis = 'direct:none'
)
SELECT COUNT(*) AS direct_absence_applications,
       COUNT(w.application_id) AS in_wide_table,
       COUNT(*) FILTER (WHERE w.application_id IS NOT NULL
                        AND w.attendance_observed IS NULL) AS direct_attendance_missing,
       COUNT(*) FILTER (WHERE w.attendance_value = 0) AS combined_attendance_zero,
       COUNT(*) FILTER (WHERE w.application_id IS NOT NULL
                        AND w.attendance_value IS NULL) AS combined_attendance_missing,
       COUNT(*) FILTER (WHERE w.include = 1 AND w.attendance_value IS NULL)
           AS included_with_combined_attendance_missing
FROM absent AS a
LEFT JOIN application_analysis_wide AS w USING (application_id)
"""

CASE_COUNTS = """
WITH case_rows AS (
    SELECT * FROM application_analysis_wide
    WHERE substr(application_id, 1, length(:prefix)) = :prefix
), declined AS (
    SELECT DISTINCT application_id FROM application_state_claims
    WHERE field = 'choice' AND value = 'declined_assessment'
)
SELECT COUNT(*) AS applications,
       COUNT(*) FILTER (WHERE w.activity_entry_value = 1) AS activity_entries,
       COUNT(*) FILTER (WHERE w.attendance_observed = 1) AS attended,
       COUNT(d.application_id) AS recorded_declines,
       COUNT(*) FILTER (WHERE w.school IS NULL) AS school_missing,
       COUNT(*) FILTER (WHERE w.attendance_value IS NULL) AS combined_attendance_missing,
       COUNT(*) FILTER (WHERE w.include = 1) AS in_admission_risk_set
FROM case_rows AS w
LEFT JOIN declined AS d USING (application_id)
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("--case-prefix", help="Optional application prefix from a controlled case")
    args = parser.parse_args()

    database = args.database.resolve()
    if not database.is_file():
        parser.error("database must be an existing file")

    with sqlite3.connect(database.as_uri() + "?mode=ro&immutable=1", uri=True) as connection:
        connection.row_factory = sqlite3.Row
        result = {"direct_absence_projection": dict(connection.execute(ABSENCE_COUNTS).fetchone())}
        if args.case_prefix:
            case = connection.execute(CASE_COUNTS, {"prefix": args.case_prefix}).fetchone()
            if not case["applications"]:
                parser.error("no applications match the supplied case prefix")
            result["controlled_case"] = dict(case)

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
