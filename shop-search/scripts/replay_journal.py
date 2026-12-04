"""Replay saved AI records through CLI processes; does not rerun or grade research."""

import argparse
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("research", type=Path, help="JSON containing request, entries and execution")
    parser.add_argument("--state-dir", required=True, type=Path)
    args = parser.parse_args()
    research = json.loads(args.research.read_text(encoding="utf-8"))

    def call(*parts):
        process = subprocess.run(
            [sys.executable, "-m", "shop_search", "--state-dir", str(args.state_dir.resolve()), *parts],
            capture_output=True, text=True,
        )
        if process.returncode:
            raise RuntimeError(process.stderr.strip())
        return json.loads(process.stdout)

    with TemporaryDirectory(prefix="shop-search-replay-") as directory:
        request = Path(directory) / "request.json"
        request.write_text(json.dumps(research["request"], ensure_ascii=False), encoding="utf-8")
        initial = call("search", "--request", str(request))
        if initial["decision"] is not None or initial["queries"]:
            raise RuntimeError("Creating a record unexpectedly generated research or a decision")
        run_id = initial["run_id"]
        split = max(1, len(research["entries"]) // 2)
        for number, batch in enumerate([research["entries"][:split], research["entries"][split:]], 1):
            entries = Path(directory) / f"round-{number}.json"
            entries.write_text(json.dumps(batch, ensure_ascii=False), encoding="utf-8")
            report = call("resume", run_id, "--entries", str(entries))
        reopened = call("report", run_id, "--format", "json")
        if reopened != report:
            raise RuntimeError("A new CLI process did not reopen the same report")
        restored_entries = [
            {key: entry[key] for key in ("id", "kind", "author", "content", "references")}
            for entry in reopened["entries"]
        ]
        if restored_entries != research["entries"]:
            raise RuntimeError("AI journal changed in transit")
        audit = call("audit", run_id)
        if audit["checks"]["duplicate_ids"] or audit["checks"]["unknown_references"]:
            raise RuntimeError("Structural audit failed")
        print(json.dumps({
            "input": args.research.name, "run_id": run_id, "rounds": 2,
            "entry_count": len(restored_entries), "reopened_equal": True,
            "ai_records_preserved_verbatim": True,
            "assessment_current": reopened["assessment_current"],
            "assessment_author": audit["decision_author"],
            "assessment_status": reopened["decision"]["status"] if reopened["decision"] else None,
            "optional_provider_usage": reopened["budget_used"],
            "external_ai_execution": research.get("execution"),
            "limitation": "Storage and CLI replay only; this neither reruns web searches nor grades the AI conclusion.",
        }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
