"""Replay studio-v1 boundary failures on disposable data, never on the live queue.

A matching baseline means the *old failures* were reproduced. It says nothing
about fitness of a future runtime. This script has no model or network client.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
from tempfile import NamedTemporaryFile, TemporaryDirectory
import time
from unittest.mock import patch

SYSTEM = Path(__file__).resolve().parents[1]
ROOT = SYSTEM.parents[1]
TOOLS = ROOT / "minecraft/tools"
PRIVATE = ROOT / ".state/agent-system-reassessment/desk-probes"
BASELINE = SYSTEM / "evidence/legacy-faults.json"

sys.dont_write_bytecode = True
sys.path.insert(0, str(TOOLS))
import studio
import studio_sources


def checksum(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def task(name, **extra):
    return dict(id=name, title=name, lane="fixture", **extra)


def card(name, **extra):
    return dict(id=name, title=name, summary=name, **extra)


def source(name, **extra):
    return card(name, kind="text", locator="fixture.txt", structure={"unit_count": 1}, **extra)


def rejection(call):
    """Only a legacy validation error counts. Disk/SQLite errors fail the run."""
    try:
        call()
    except ValueError as exc:
        return str(exc)
    return None


class Desk:
    """All operations use the CLI parser and open a fresh database connection."""

    def __init__(self, directory, name):
        self.directory = directory
        self.path = directory / f"{name}.sqlite3"

    def op(self, *args):
        return studio.run(["--db", str(self.path), *map(str, args)])

    def payload(self, obj):
        path = self.directory / "input.json"
        path.write_text(json.dumps(obj), encoding="utf-8")
        return path

    def load(self, **batch):
        return self.op("load", self.payload(batch))

    def take(self, key, worker="fixture", ttl=1800):
        return self.op("claim", "--worker", worker, "--id", key, "--ttl", ttl)

    def finish(self, claim, summary="ack", **extra):
        return self.op("finish", claim["task"]["id"], "--worker", claim["worker"],
                       "--lease", claim["lease"], "--result", self.payload(dict(summary=summary, **extra)))

    def show(self, key):
        return self.op("show", key)["job"]

    def state(self, key):
        return self.show(key)["stage"]


def replicas(directory, results):
    original = Desk(directory, "original")
    original.load(tasks=[task("T")])
    seed = directory / "seed.json"
    original.op("snapshot", seed)
    left, right = Desk(directory, "left"), Desk(directory, "right")
    left.op("restore", seed)
    right.op("restore", seed)
    x, y = left.take("T", "b"), right.take("T", "c")
    one, two = left.finish(x, "left"), right.finish(y, "right")
    other = directory / "right.json"
    right.op("snapshot", other)
    results["A1"] = dict(states=[left.state("T"), right.state("T")],
                         different_results=one["result_sha256"] != two["result_sha256"],
                         reconcile=rejection(lambda: left.op("restore", other)))

    # Model two writers with ordinary file access. The legacy desk only owns its DB.
    shared = directory / "shared.txt"
    old = original.take("T", "old", 1)
    time.sleep(1.15)
    new = original.take("T", "new")
    shared.write_bytes(b"new")
    original.finish(new, artifact_sha256=checksum(shared))
    shared.write_bytes(b"old")
    refusal = rejection(lambda: original.finish(old, artifact_sha256=checksum(shared)))
    accepted = original.show("T")["receipt"]["notes"]["artifact_sha256"]
    results["A2"] = dict(stale=refusal, final_stage=original.state("T"),
                         last_writer=shared.read_text("ascii"), receipt_matches_bytes=checksum(shared) == accepted)


def unsound_completion(directory, results):
    desk = Desk(directory, "proof")
    desk.load(tasks=[task("produce", output="must-exist.jar", acceptance="client proved"),
                     task("down", depends_on=["produce"])])
    receipt = desk.finish(desk.take("produce"))
    results["A3"] = dict(file=(directory / "must-exist.jar").exists(),
                         outputs=receipt["outputs"], states=[desk.state("produce"), desk.state("down")])

    desk.load(sources=[source("v1")],
              tasks=[task("source", refs=["v1"]), task("after", depends_on=["source"])])
    current = desk.take("source")
    desk.load(sources=[source("v2", supersedes="v1"), source("v3", supersedes="v2")])
    hint = desk.op("context", "source")["superseded_inputs"]
    desk.finish(current, designs=[card("D1", refs=["v1"])])
    results["A4"] = dict(hint=hint, actual=desk.op("show", "v3")["card"]["id"],
                         states=[desk.state("source"), desk.state("after")],
                         old_still_returned=any(r["id"] == "v1" for r in desk.op("search", "v1")),
                         downstream_refs=desk.op("context", "after")["cards"][0]["refs"])

    desk.load(tasks=[task("plan", refs=["v3"])])
    desk.finish(desk.take("plan"), implementation="tested", model="fixture-no-model", cost=0)
    results["A13"] = dict(stage=desk.state("plan"), record=desk.show("plan")["receipt"]["notes"])


def queue(directory, results):
    for case, target, replacement in [("A5", "old-target", card("revision", supersedes="feature", needs=[])),
                                      ("A12", "rule", card("rule"))]:
        desk = Desk(directory, case)
        desk.load(designs=[card("feature", needs=[task(target)])])
        desk.op("scan-gaps", "--enqueue")
        desk.load(designs=[replacement])
        key = "gap-" + target
        results[case] = dict(missing=desk.op("scan-gaps")["missing"], pending=desk.state(key),
                             obsolete_leased=bool(desk.take(key)["lease"]))

    desk = Desk(directory, "budget")
    # These two metadata keys have no enforcement semantics in the old CLI.
    desk.load(tasks=[task("root", budget=0, max_children=2)])
    desk.finish(desk.take("root"), gaps=[task(f"T{i}") for i in range(64)])
    for i in range(5):
        desk.take(f"T{i}", f"worker-{i}")
    results["A6"] = dict(stated_budget=0, stated_max_children=2,
                         stages=desk.op("status")["states"])

    desk = Desk(directory, "size")
    cards = [card(f"x{n}", signal="z" * 32768 if n < 20 else "MUST_SEE") for n in range(21)]
    desk.load(designs=cards, tasks=[task("XX", refs=[r["id"] for r in cards])])
    packet = desk.take("XX")["context"]
    text = studio.canonical(packet)
    results["A7"] = dict(full_cards=len(packet["cards"]), additional=packet["additional_ids"],
                         chars=len(text), required_visible="MUST_SEE" in text,
                         fixed_domain="古墓" in packet["project"])


def reading(directory, results):
    desk = Desk(directory, "reading")
    sample = directory / "fixture.txt"
    sample.write_bytes(b"chapter\nsecond\n")
    book = source("book", sha256=checksum(sample))
    catalog = directory / "synthetic.json"
    catalog.write_text(json.dumps([book]), encoding="utf-8")

    def window(name, loc):
        return task(name, reads=[dict(source="book", locator=loc)])

    # Even the source reader gets a private catalog with only the synthetic file.
    with patch.object(studio_sources, "CATALOG", catalog):
        def read(loc):
            return studio_sources.inspect_book(sample, source="book", locator=loc)

        valid = "u1:p1-2"
        desk.load(sources=[book], tasks=[window("read", valid)])
        desk.finish(desk.take("read"))
        results["A8"] = dict(window=desk.op("progress", "book")["windows"][0],
                             rescue=rejection(lambda: desk.load(tasks=[window("replacement", valid)])))
        results["A9"] = {}
        for loc in ("u1:p3", "u1:p4-5"):
            added = desk.load(tasks=[window(loc, loc)])["added"]["tasks"]
            results["A9"][loc] = dict(reserved=bool(added), fetch=rejection(lambda: read(loc)))
        resolved = read(valid)
        sample.write_bytes(b"changed\nsecond\n")
        results["C1"] = dict(read=resolved["locator"], paragraphs=len(resolved["paragraphs"]),
                             changed_source=rejection(lambda: read(valid)))


def recovery(directory, results):
    desk = Desk(directory, "files")
    desk.load(tasks=[task("p", target_design="t")])
    packet = desk.take("p", "arbitrary-string")
    artifact = directory / "ephemeral.patch"
    artifact.write_bytes(b"file")
    desk.finish(packet, designs=[card("t")], artifact=artifact.name, sha=checksum(artifact),
                note="PRIVATE_CANARY")
    artifact.unlink()
    snapshot = directory / "durable.json"
    desk.op("snapshot", snapshot)
    resumed = Desk(directory, "resume")
    resumed.op("restore", snapshot)
    results["A10"] = dict(recovered=resumed.state("p"), file=artifact.exists(),
                          note_in_checkpoint="PRIVATE_CANARY" in snapshot.read_text("utf-8"),
                          worker=resumed.show("p")["receipt"]["worker"])

    orphan = Desk(directory, "orphan")
    orphan.load(tasks=[task("package")])
    orphan.take("package", "first", 1)
    artifact.write_bytes(b"staged-but-uncommitted")
    time.sleep(1.15)
    orphan.take("package", "second")
    job = orphan.show("package")
    results["A11"] = dict(artifact_orphan=artifact.exists(), worker=job["worker"],
                          previous_receipt=job["receipt"])


def controls(directory, results):
    desk = Desk(directory, "controls")
    desk.load(tasks=[task("work")])
    claim = desk.take("work")
    refusal = rejection(lambda: desk.take("work", "other"))
    saved = directory / "running.json"
    desk.op("snapshot", saved)
    copy = Desk(directory, "interrupted")
    copy.op("restore", saved)
    results["C2"] = dict(double_claim=refusal, restored=copy.state("work"),
                         lease_exported=claim["lease"] in saved.read_text("utf-8"))
    # Model a lost response by resubmitting the exact payload on a new connection.
    first = desk.finish(claim, gaps=[task("next")])
    second = desk.finish(claim, gaps=[task("next")])
    events = desk.op("show", "work")["events"]
    results["C3"] = dict(same_receipt=first == second, tasks=desk.op("status")["counts"]["tasks"],
                         finishes=sum(event["action"] == "finish" for event in events),
                         conflict=rejection(lambda: desk.finish(claim, "changed")))


def run():
    if PRIVATE.resolve() != PRIVATE:
        raise RuntimeError("expected an isolated local .state directory")
    PRIVATE.mkdir(parents=True, exist_ok=True)
    tests = {}
    with TemporaryDirectory(dir=PRIVATE) as tmp:
        for probe in (replicas, unsound_completion, queue, reading, recovery, controls):
            probe(Path(tmp), tests)
    return {"scope": "studio-v1 synthetic observations only", "method": "executable_probe",
            "sha256": {path.name: checksum(path) for path in (Path(__file__).resolve(),
                       TOOLS / "studio.py", TOOLS / "studio_sources.py")}, "cases": tests}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare observations with tracked legacy evidence")
    args = parser.parse_args()
    evidence = run()
    output = PRIVATE / "results.json"
    with NamedTemporaryFile(dir=PRIVATE, mode="w", encoding="utf-8", delete=False) as handle:
        json.dump(evidence, handle, indent=2, sort_keys=True, ensure_ascii=False)
        handle.write("\n")
    os.replace(handle.name, output)
    print(output.relative_to(ROOT))
    if args.check:
        if json.loads(BASELINE.read_text("utf-8")) != evidence:
            raise SystemExit("Legacy behavior or file digests changed. Inspect the local report before updating evidence.")
        print("Reproduced studio-v1 limitations and controls. No agent/v1 acceptance implied.")


if __name__ == "__main__":
    main()
