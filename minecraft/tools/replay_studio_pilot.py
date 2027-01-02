"""Replay saved original design packets, not a book reader or an autonomous LLM."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import studio


def replay(output: Path, continuation: bool = False):
    output.mkdir(parents=True, exist_ok=False)
    db = output / "desk.sqlite3"
    pilot = studio.ROOT / "minecraft/design/studio-v1/pilot"
    trace = {"scope": "saved_packets_replay", "steps": [], "checks": {}}

    def call(*args, target=db):
        return studio.run(["--db", str(target), *map(str, args)])

    call("init")
    call("load", pilot.parent / "source-index.json")
    call("load", pilot / "tasks.json")
    trace["initial"] = call("status")
    tasks = [
        ("pilot-a-market", "root-host", pilot / "a-market.json"),
        ("pilot-a-watch", "root-host", pilot / "a-watch.json"),
        ("pilot-a-water", "root-host", pilot / "a-water.json"),
        ("pilot-b-return", "root-host", pilot / "b-return.json"),
        ("pilot-c-return", "root-host", pilot / "c-return.json"),
    ]

    def complete(task_id, worker, packet):
        claim = call("claim", "--id", task_id, "--worker", worker)
        ctx = claim["context"]
        receipt = call("finish", task_id, "--worker", worker, "--lease", claim["lease"],
                       "--result", packet)
        replayed = call("finish", task_id, "--worker", worker, "--lease", claim["lease"],
                        "--result", packet)
        assert replayed == receipt, "finish replay must be identical"
        trace["steps"].append({"task": task_id, "worker": worker,
                               "context_ids": [x["id"] for x in ctx["cards"]],
                               "dependencies": ctx["dependencies"], "receipt": receipt})

    for args in tasks:
        complete(*args)
    assert {"des-rain-market-v1", "des-lamplight-watch-v1", "des-water-court-v1"} <= set(
        trace["steps"][3]["context_ids"])
    trace["checks"]["dependency_outputs_in_next_context"] = True
    trace["checks"]["finish_replay_idempotent"] = True

    duplicate = output / "duplicate.json"
    duplicate.write_text(json.dumps({"tasks": [{"id": "probe-overlap", "title": "重复窗口",
        "lane": "A", "reads": [{"source": "src-beipai", "locator": "u2:p9-14"}]}]}))
    try:
        call("load", duplicate)
    except ValueError as error:
        assert "overlaps" in str(error)
        trace["checks"]["overlapping_read_rejected"] = True
    else:
        raise AssertionError("overlapping read was accepted")
    assert not call("search", "probe-overlap"), "failed insertion must roll back"

    first = call("scan-gaps", "--enqueue")
    second = call("scan-gaps", "--enqueue")
    assert first["enqueued"] == ["gap-des-river-layout-v1"]
    assert second["enqueued"] == []
    trace["checks"]["gap_enqueued_once"] = True
    if continuation:
        call("load", pilot.parent / "tasks.json")
        for name in ("read-closing", "read-watch", "read-wind"):
            complete(name, "studio-lead-gpt-6.3-astra-ultra",
                     pilot.parent / "continuation" / (name + ".json"))
    trace["final"] = call("status")
    trace["progress"] = {s: call("progress", s) for s in ("src-beipai", "src-midao", "src-gaoyan")}
    checkpoint = output / "checkpoint.json"
    call("snapshot", checkpoint)
    restored_db = output / "restored.sqlite3"
    restored = call("restore", checkpoint, target=restored_db)
    assert restored == trace["final"]
    before = call("show", "des-river-return-v2")
    after = call("show", "des-river-return-v2", target=restored_db)
    assert before == after
    assert not restored["states"].get("running", 0)
    trace["checks"]["snapshot_restores_cards_queue_and_receipts"] = True
    trace["checks"]["no_active_lease_in_checkpoint"] = True
    trace["snapshot_sha256"] = studio.read_json(checkpoint)["sha256"]
    path = output / "run.json"
    path.write_text(json.dumps(trace, ensure_ascii=False, indent=2) + "\n")
    return {"checks": trace["checks"], "final": trace["final"],
            "trace": str(path), "snapshot": str(checkpoint)}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--output", type=Path, required=True)
    cli.add_argument("--continuation", action="store_true")
    opts = cli.parse_args()
    print(json.dumps(replay(opts.output, opts.continuation), ensure_ascii=False, indent=2))
