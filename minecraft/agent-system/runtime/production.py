"""Host agent interface for production and handoff between independent checkouts."""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import subprocess
import time
import uuid

import player
from ledger import (DATA, PRIVATE, ROOT, SYSTEM, Ledger, digest, encode, git, identifier,
                    load, locked, public, require, revision, write)
from reading import Books, check_copy, registration
from results import (draft, file_digest, input_digest, integrate, integrity, package,
                     substantive)

FOCUS = DATA / "focus.json"
OBJECTIVES = DATA / "objectives"
JOBS = DATA / "jobs"
METHOD = dict(research="READING", read="READING", design="EXPERIENCE", combine="EXPERIENCE",
              deepen="EXPERIENCE", build="PRODUCTION", play="PLAYTEST", review="PLAYTEST")
REVIEW_REQUIRED = {"build", "play", "review"}
LEASE = 7200


def now():
    return int(time.time())


def stamp(data):
    return digest(encode(data))


def intervals(books, refs):
    index = {}
    for ref in refs:
        key, start, end = books.segment(ref)
        index.setdefault(key, []).append((start, end))
    return index


def gap_list(books, job):
    return books.gaps(job["windows"], intervals(books, (o["window"] for o in job["observations"])))


def event(job, kind, actor, **values):
    job["history"].append(dict(at=now(), kind=kind, actor=actor, **values))


def page(items, args):
    start = args.start - 1
    return dict(total=len(items), start=start + 1, items=items[start:start + args.count],
                more=(start + args.count < len(items)))


class Board:
    def __init__(self, worker):
        self.focus = load(FOCUS)
        self.goal = stamp(self.focus)
        self.books = Books()
        self.jobs = {p.stem: load(p) for p in sorted(JOBS.glob("*.json"))}
        identity = PRIVATE / "identity"
        if not identity.exists():
            write(identity, encode(uuid.uuid4().hex))
        self.actor = stamp([load(identity), worker])[:16]
        self.statuses = {}
        self.time = now()

    def job(self, name):
        require(name in self.jobs, "未知工作 " + name)
        return self.jobs[name]

    def status(self, job, visited=()):
        key = job["id"]
        require(key not in visited, "依赖成环 " + key)
        # A replacement can satisfy an old build's own postcondition only
        # within the dependency graph that explicitly includes the update.
        cache_key = (visited[0] if visited else key, key)
        if cache_key not in self.statuses:
            self.statuses[cache_key] = self.evaluate(job, visited + (key,))
        return self.statuses[cache_key]

    def evaluate(self, job, visited):
        if job["state"] == "cancelled":
            return "cancelled", "已撤销"
        if job["goal"] != self.goal:
            return "stale", "目标已变，按现行要求修订或撤单"
        if not self.focus["active"]:
            return "paused", "目标暂停"
        if job.get("adopted"):
            # A historical report is evidence for a new assessment, never
            # a current dependency or a substitute for running the client.
            link = job["adopted"]
            prior = self.jobs.get(link["id"])
            if (not prior or stamp(prior) != link["head"] or
                    integrity(prior["result"])):
                return "stale", "采纳依据已变化或缺件 " + link["id"]
        waiting = []
        for key, version in job["depends"].items():
            dep = self.jobs.get(key)
            if not dep or dep["version"] != version:
                return "stale", "依赖换版或撤回 " + key
            state, reason = self.status(dep, visited)
            if state in ("stale", "cancelled", "broken"):
                return "stale", key + " " + reason
            if state != "recorded":
                waiting.append(key)
            elif job.get("pins") and job["pins"].get(key) != stamp(dep["result"]):
                return "stale", "依赖交付已改变 " + key
        if waiting:
            return "waiting", "前置待交 " + ",".join(waiting)
        for name, expected in job["inputs"].items():
            actual = file_digest(Path(name))
            if actual != expected and not self.superseded(job, visited[0], name, expected, actual):
                return "stale", "参考文件缺失或已换版 " + name
        for name, expected in job["books"].items():
            if stamp(self.books.catalog.get(name)) != expected:
                return "stale", "原件登记已改变 " + name
        if job.get("player"):
            try:
                if job["player"]["build"] != player.snapshot(self, job):
                    return "stale", "盲评交接后构建输入或依赖已改变"
            except (KeyError, ValueError, TypeError, OSError):
                return "broken", "盲评交接缺少必要的锁、工具或已整合成果"
        if job.get("result"):
            for receipt in (job["result"], job.get("review")):
                reason = integrity(receipt) if receipt else None
                if reason:
                    return "broken", reason
            if job["state"] == "recorded" and job["kind"] in REVIEW_REQUIRED:
                decision = job.get("review", {})
                if (decision.get("against") != stamp(job["result"]) or
                        decision.get("actor") == job["result"]["actor"] or
                        decision.get("decision") != "accept"):
                    return "broken", "缺少独立核对记录"
        if job["state"] == "busy" and self.time >= job["lease"]["until"]:
            return "expired", "领取过期，接手前核对断点"
        return job["state"], ""

    def visible(self, job):
        status, reason = self.status(job)
        missing = [book for book in job["books"] if not self.books.path(book)]
        if missing and status in {"ready", "expired"}:
            status, reason = "needs_source", "本机会话须重新绑定 " + ",".join(missing)
        return dict(id=job["id"], version=job["version"], head=stamp(job), kind=job["kind"],
                    question=job["question"], status=status, why=reason, tags=job["tags"],
                    latest=job["history"][-1], yours=job.get("lease", {}).get("actor") == self.actor)

    def context(self, job):
        result = dict(focus=self.focus, current=self.visible(job), job=job,
                      method=str(SYSTEM / "methods" / (METHOD[job["kind"]] + ".md")),
                      prerequisites=[self.visible(self.jobs[k]) | dict(result=self.jobs[k].get("result"))
                                     for k in job["depends"] if k in self.jobs],
                      downstream=[k for k, j in self.jobs.items()
                                  if job["id"] in j["depends"] or j.get("adopted", {}).get("id") == job["id"]])
        if job.get("adopted"):
            prior = self.jobs.get(job["adopted"]["id"])
            if prior and stamp(prior) == job["adopted"]["head"]:
                result["historical_only"] = {k: prior[k] for k in
                    ("question", "kind", "result", "observations", "books", "inputs", "depends")}
        if self.status(job)[0] not in ("stale", "cancelled"):
            result["unread"] = gap_list(self.books, job)
        if result["current"]["yours"]:
            result["draft"] = str(draft(job))
        return result

    def start(self, args):
        rows = [self.visible(j) for j in self.jobs.values()]
        rows.sort(key=lambda row: (row["status"] in {"recorded", "cancelled"},
                                   not row["yours"], row["latest"]["at"], row["id"]))
        if args.status:
            rows = [row for row in rows if row["status"] == args.status]
        docs = ["AGENTS.md", "README.md", "minecraft/HANDOFF.md", "minecraft/README.md",
                *[str(SYSTEM / file) for file in ("START.md", "PROGRAM.md", "methods/README.md",
                                                  "ACCEPTANCE.md", "OPERATING.md", "REQUIREMENT-MAP.md")]]
        docs.extend(str(SYSTEM / "methods" / (m + ".md")) for m in sorted(set(METHOD.values())))
        return {}, dict(actor=self.actor, focus=self.focus, goal=self.goal, head=revision(),
                        missing_context=[p for p in docs if not Path(p).is_file()],
                        context=[dict(path=p, sha256=file_digest(Path(p))) for p in docs],
                        jobs=page(rows, args), books=[dict(id=k, format=b["format"],
                            units=len(b["lengths"]), local_binding=bool(self.books.path(k)))
                            for k, b in self.books.catalog.items()],
                        next="先核当前要求和交接。看 context 后认领。有新问题先 search，再 add。"
                             "缺原件时可用已入库成果做组合、深化或制作。")

    def occupied(self, lens, reserve, skip=None):
        refs = []
        for job in self.jobs.values():
            if job["lens"] != lens or job["id"] == skip:
                continue
            status = self.status(job)[0]
            if status in {"stale", "cancelled", "broken", "paused"}:
                continue
            if reserve and status in {"busy", "ready", "waiting"}:
                refs.extend(job["windows"])
            else:
                refs.extend(o["window"] for o in job["observations"])
        return intervals(self.books, refs)

    def search(self, args):
        term = args.term.casefold()
        hits = []
        for job in self.jobs.values():
            row = self.visible(job)
            if not args.history and row["status"] in {"stale", "cancelled", "broken"}:
                continue
            report = job.get("result", {}).get("report")
            body = Path(report).read_text() if report and Path(report).is_file() else ""
            text = encode(job).decode() + body
            i = text.casefold().find(term)
            if i >= 0:
                hits.append(dict(id=job["id"], status=row["status"], tags=row["tags"],
                                 report=report, match=text[max(i-55, 0):i+95]))
        if args.repo:
            for folder in (Path("minecraft/design"), SYSTEM / "methods", Path("minecraft/docs")):
                for path in sorted(folder.rglob("*")):
                    if path.suffix not in {".md", ".json"} or path.is_symlink():
                        continue
                    for line, text in enumerate(path.read_text().splitlines(), 1):
                        i = text.casefold().find(term)
                        if i >= 0:
                            hits.append(dict(reference_only=str(path), line=line,
                                             match=text[max(i-55, 0):i+95]))
        return {}, dict(mode_of_search="literal", hits=page(hits, args))

    def save(self, job, changes=None):
        self.jobs[job["id"]] = job
        self.statuses.clear()
        changes = {} if changes is None else changes
        changes[JOBS / (job["id"] + ".json")] = encode(job)
        if job.get("player"):
            for path, data in changes.items():
                if path.suffix.lower() in {".json", ".md"}:
                    require(not player.private_state(data), "盲评存档和工作站路径只能留在本机")
        return changes, self.visible(job)

    def plan(self, args, previous=None, adopted=None):
        require(self.focus["active"], "目标已暂停")
        name = identifier(args.id)
        require(previous or name not in self.jobs, "工作号已存在。先 context 核对")
        question = substantive(args.question)
        require(not any(j["id"] != name and j["question"].casefold() == question.casefold()
                        and self.status(j)[0] not in {"stale", "cancelled"} for j in self.jobs.values()),
                "同一问题已存在，先 search 复用")
        depends = {k: self.job(k)["version"] for k in args.depends}
        require(name not in depends and all(name not in self.ancestors(k) for k in depends), "依赖成环")
        inputs = {p: input_digest(p) for p in args.input}
        minimum = dict(combine=2, deepen=1, review=1).get(args.kind, 0)
        require(len(depends) + len(inputs) >= minimum, "须关联已有成果或实际参考文件")
        require(args.kind != "read" or args.window, "读创任务需要 --window")
        require(args.kind != "review" or depends, "正式核验须引用已交付任务")
        job = dict(id=name, version=(previous["version"] + 1 if previous else 1), goal=self.goal,
                   kind=args.kind, question=question, tags=[public(t) for t in args.tag],
                   accept=substantive(args.accept), depends=depends, inputs=inputs, books={},
                   lens=identifier(args.lens), windows=[], observations=[], state="ready", history=[])
        if adopted:
            job["adopted"] = adopted
        if previous:
            job["history"] = previous["history"]
            event(job, "revise", self.actor, from_version=previous["version"], prior=stamp(previous),
                  reason=substantive(args.reason))
        self.books.reserve(job, args.window, self.occupied(job["lens"], True, name))
        event(job, "plan", self.actor, version=job["version"])
        return self.save(job)

    def adopt(self, args):
        prior = self.job(args.source)
        require(stamp(prior) == args.expect, "旧任务已更新，先 context 核对原版本")
        require(prior["goal"] != self.goal and prior["state"] == "recorded"
                and prior["kind"] not in REVIEW_REQUIRED, "只能复核旧目标下已入库的知识与设计")
        require(not integrity(prior["result"]), "原工件缺失或变更，不能采纳")
        previous = load(OBJECTIVES / (prior["goal"] + ".json"))
        require(stamp(previous) == prior["goal"], "旧目标记录缺失，先核对旧要求")
        link = dict(id=prior["id"], version=prior["version"], head=stamp(prior),
                    goal=prior["goal"], previous_focus=previous, report=prior["result"]["report"])
        return self.plan(args, adopted=link)

    def ancestors(self, key, historical=False):
        found, pending = set(), [key]
        while pending:
            parent = pending.pop()
            if parent not in found:
                found.add(parent)
                pending.extend(self.job(parent)["depends"])
                if historical and self.job(parent).get("adopted"):
                    pending.append(self.job(parent)["adopted"]["id"])
        return found

    def installation(self, root, *, integrating=False):
        """Fold build receipts in topological order. Never resolve concurrent writes by name."""
        nodes = self.ancestors(root["id"])
        if not integrating and root["history"][-1]["kind"] != "integrate":
            nodes.remove(root["id"])
        upstream = {key: self.ancestors(key) - {key} for key in nodes if self.job(key)["kind"] == "build"}
        effective, owners, replaced = {}, {}, set()
        # Every strict descendant has more ancestors than its parents, even
        # across intervening non-build nodes or a diamond with shared roots.
        for key in sorted(upstream, key=lambda k: (len(upstream[k]), k)):
            dep = self.job(key)
            require(dep["state"] == "recorded" and dep["result"]["install"], "制作候选尚未核验")
            receipt = dep["result"]
            for name, item in receipt["install"].items():
                if name in owners:
                    prior = owners[name]
                    require(prior in upstream[key], "同一安装路径的不同制作须有明确依赖链 " + name)
                    require(item["previous"] == effective[name], "更新前置字节与已核验版本不连续 " + name)
                    replaced.add((prior, name))
                effective[name] = receipt["files"][item["source"]]
                owners[name] = key
        for key in upstream:
            if not (integrating and key == root["id"]):
                require(self.job(key)["history"][-1]["kind"] == "integrate", "制作版本尚未整合，缺少参考文件确认")
        if not integrating:
            for name, expected in effective.items():
                require(input_digest(name) == expected, "制作候选未整合或版本已变，先核对 " + name)
        return effective, replaced

    def superseded(self, job, root, name, expected, actual):
        # Never waive external inputs, missing bytes, or an older player's
        # observation. Only a reviewed, integrated successor can replace an
        # integrated source file tagged as a former update postcondition.
        last = job["history"][-1]
        if (not actual or job["kind"] != "build" or last["kind"] != "integrate"
                or last.get("postconditions", {}).get(name) != expected):
            return False
        try:
            effective, replaced = self.installation(self.job(root))
        except (KeyError, ValueError, OSError):
            return False
        return (job["id"], name) in replaced and effective.get(name) == actual

    def check_windows(self, job):
        if not job["windows"]:
            return
        occupied = self.occupied(job["lens"], True, job["id"])
        for gap in gap_list(self.books, job):
            key, lo, hi = self.books.segment(gap)
            require(not any(a <= hi and b >= lo for a, b in occupied.get(key, [])),
                    "剩余窗口已由别单接手，按 coverage 修订")

    def claim(self, job, *, blind=False):
        state, why = self.status(job)
        require(state in {"ready", "expired"}, "不能领取 " + state + " " + why)
        for code in job["books"]:
            self.books.verify(code)
        self.check_windows(job)
        if job["kind"] in {"play", "review"}:
            effective, _ = self.installation(job)
            job["inputs"].update(effective)
        attempt = uuid.uuid4().hex
        job["lease"] = dict(attempt=attempt, actor=self.actor, until=self.time + LEASE, base=revision())
        job["pins"] = {key: stamp(self.job(key)["result"]) for key in job["depends"]}
        job["state"] = "busy"
        event(job, "takeover" if state == "expired" else "claim", self.actor,
              attempt=attempt, until=job["lease"]["until"])
        draft(job).mkdir(parents=True)
        changes, _ = self.save(job)
        return changes, {} if blind else self.context(job)

    def first_play(self, args, job):
        require(job["kind"] in {"play", "review"} and not job["windows"],
                "盲评只用于不含阅读窗口的 play 或 review")
        state, _ = self.status(job)
        if args.command == "player-handoff":
            require(state == "ready", "仅可交接前置齐全的待领任务")
            job["player"] = dict(entry=player.entrance(args.entry), world=args.world, mix=args.mix,
                                 effects=args.effects)
            if any(x is not None for x in (args.guide, args.guide_sha256, args.setup)):
                require(args.guide and args.guide_sha256 and args.setup,
                        "交接玩家说明须同时给出 --guide、--guide-sha256 和 --setup")
                job["player"]["guide"] = dict(path=args.guide, sha256=args.guide_sha256, setup=args.setup)
            job["player"]["build"] = player.snapshot(self, job)
            event(job, args.command, self.actor)
            changes, _ = self.save(job)
            return changes, dict(head=stamp(job))
        require(job.get("player") and state in {"ready", "busy"}, "盲评交接不可用")
        changes = {}
        if args.claim:
            require(state == "ready", "当前无法盲领")
            changes, _ = self.claim(job, blind=True)
        if job["state"] == "busy":
            self.active(job)
        require(not args.rejoin or job["state"] == "busy", "重进前须已领取")
        return changes, dict(player=player.packet(job, stamp(job), rejoin=args.rejoin))

    def active(self, job):
        state, why = self.status(job)
        require(state == "busy" and job["lease"]["actor"] == self.actor,
                f"不是当前领取者或工作已失效 {state} {why}")
        require(job["lease"]["until"] > now(), "领取已过期")

    def deliver(self, args, job):
        require(not gap_list(self.books, job), "尚有窗口未确认阅读。用 context 查缺口或 release")
        for code in job["books"]:
            self.books.verify(code)
        changes, result = package(job, args)
        result.update(actor=self.actor, attempt=job["lease"]["attempt"],
                      summary=substantive(args.summary), check=substantive(args.check),
                      next=substantive(args.next))
        if job.get("adopted"):
            require(args.verdict and args.counterexample, "采纳需 --verdict 与 --counterexample")
            old = self.job(job["adopted"]["id"])["result"]
            require(result["files"][result["report"]] != old["files"][old["report"]],
                    "不能原样复制旧报告，须交本轮适用性复核")
            result.update(verdict=args.verdict, counterexample=substantive(args.counterexample))
        check_copy(draft(job), encode(result), text=True)
        self.active(job)
        job["state"] = "proposed" if job["kind"] in REVIEW_REQUIRED else "recorded"
        if result.get("verdict") == "exclude":
            job["state"] = "rejected"
        job["result"] = result
        del job["lease"]
        event(job, job["state"], self.actor, report=result["report"], next=result["next"])
        return self.save(job, changes)

    def assess(self, args, job):
        require(self.status(job)[0] == "proposed", "须核对当前待审候选")
        require(job["result"]["actor"] != self.actor, "作者不得替自己做独立验收")
        work = dict(id=job["id"], history=[], kind="assessment", lease=dict(attempt="review-" + args.expect))
        if args.command == "inspect":
            draft(work).mkdir(parents=True, exist_ok=True)
            return {}, dict(context=self.context(job), review_draft=str(draft(work)))
        require(draft(work).is_dir(), "先 inspect 对照候选版本与现场")
        changes, review = package(work, args, partial=False)
        review.update(actor=self.actor, against=stamp(job["result"]), decision=args.decision,
                      observed=substantive(args.observed))
        job["review"] = review
        job["state"] = "recorded" if args.decision == "accept" else "rejected"
        event(job, args.decision, self.actor, report=review["report"], observed=review["observed"])
        return self.save(job, changes)

    def run(self, args):
        action = args.command
        if action == "start":
            return self.start(args)
        if action == "goal":
            require(args.expect == self.goal, "目标已更新，重新 start 核对")
            focus = dict(revision=self.focus["revision"] + 1, objective=substantive(args.objective),
                         active=not args.pause, reason=substantive(args.reason))
            return {OBJECTIVES / (self.goal + ".json"): encode(self.focus),
                    FOCUS: encode(focus)}, dict(focus=focus, affected=sorted(self.jobs))
        if action == "register":
            return registration([dict(id=args.id, path=args.path, **({"format": args.format} if args.format else {}))])
        if action == "register-set":
            return registration(load(Path(args.manifest)))
        if action == "browse":
            return self.books.browse(args)
        if action == "coverage":
            seen = self.occupied(identifier(args.lens), False)
            reserved = self.occupied(args.lens, True)
            result = self.books.coverage(args.id, seen, args.start, args.count)
            result["available"] = self.books.coverage(args.id, reserved, args.start, args.count)["gaps"]
            return {}, result
        if action == "search":
            return self.search(args)
        if action == "add":
            return self.plan(args)
        if action == "adopt":
            return self.adopt(args)
        if action == "audit":
            problems = [self.visible(j) for j in self.jobs.values()
                        if self.status(j)[0] in {"broken", "stale", "expired", "failed", "rejected"}]
            return {}, dict(attention=problems, checked=len(self.jobs), verifies="依赖、版本与交付文件。游戏质量另验")
        job = self.job(args.id)
        if action == "context":
            return {}, self.context(job)
        if action == "impact":
            return {}, dict(affected=[self.visible(j) for k, j in self.jobs.items()
                                      if args.id in self.ancestors(k, historical=True)])
        if hasattr(args, "expect"):
            require(args.expect == stamp(job), "工作已更新，用 context 核对最新 head")
        if action in {"player-handoff", "player-context"}:
            return self.first_play(args, job)
        if action == "revise":
            return self.plan(args, job)
        if action == "cancel":
            job["state"] = "cancelled"
            job.pop("lease", None)
            event(job, action, self.actor, reason=substantive(args.reason))
            return self.save(job)
        if action == "retry":
            require(self.status(job)[0] == "failed", "仅重试失败单。拒收须 revise")
            self.check_windows(job)
            job["state"] = "ready"
            event(job, action, self.actor, reason=substantive(args.reason))
            return self.save(job)
        if action == "claim":
            return self.claim(job)
        if action in {"inspect", "assess"}:
            return self.assess(args, job)
        if action == "integrate":
            require(self.status(job)[0] == "recorded" and job["kind"] == "build", "仅整合已独立核对的制作候选")
            self.installation(job, integrating=True)
            changes = integrate(job["result"])
            require(changes, "目标已经包含此候选，无需重复整合")
            before = {str(path): job["inputs"][str(path)] for path in changes
                      if str(path) in job["inputs"]}
            after = {str(path): digest(data) for path, data in changes.items()
                     if str(path) in before}
            # The checked old bytes are update preconditions, not continuing
            # postconditions. Bind these paths to the independently reviewed
            # new bytes so a successful update does not invalidate itself.
            job["inputs"].update(after)
            event(job, action, self.actor, files=list(map(str, changes)),
                  preconditions=before, postconditions=after)
            return self.save(job, changes)
        self.active(job)
        changes = {}
        if action == "stage":
            tree = draft(job) / "tree"
            require(not tree.exists(), "草稿已有 tree，不覆盖")
            git("worktree", "add", "--detach", "--quiet", tree, job["lease"]["base"])
            return {}, dict(tree=str(tree), base=job["lease"]["base"])
        if action == "submit":
            return self.deliver(args, job)
        if action in {"read", "observe"}:
            response = self.books.window(job, draft(job), args, gap_list(self.books, job))
            if response:
                return response
            event(job, action, self.actor, window=args.window)
        elif action == "extend":
            self.books.reserve(job, args.window, self.occupied(job["lens"], True))
            event(job, action, self.actor, windows=args.window, reason=substantive(args.reason))
        else:
            note = substantive(args.note)
            check_copy(draft(job), note.encode(), text=True)
            entry = {}
            if args.report:
                changes, entry["progress"] = package(job, args, partial=True)
            else:
                require(not (args.evidence or args.install), "有附件须带 --report")
            event(job, action, self.actor, note=note, **entry)
        if action in {"release", "fail"}:
            job.pop("lease")
            job["state"] = "ready" if action == "release" else "failed"
        else:
            self.active(job)
            job["lease"]["until"] = now() + LEASE
        return self.save(job, changes)


def parser():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--local", action="store_true", help="同一工作区内协作，根代理负责统一提交推送")
    cli.add_argument("--worker", default="main", help="同一工作区不同宿主执行者分用代号，代号留本机")
    commands = cli.add_subparsers(required=True, dest="command")

    def command(name, help, target=False, expected=False, paged=False):
        cmd = commands.add_parser(name, help=help)
        if target:
            cmd.add_argument("id")
        if expected:
            cmd.add_argument("--expect", required=True)
        if paged:
            cmd.add_argument("--start", type=int, default=1)
            cmd.add_argument("--count", type=int, default=30)
        return cmd

    def files(cmd, optional=False, install=True):
        cmd.add_argument("--report" if optional else "report")
        cmd.add_argument("--evidence", action="append", default=[])
        if install:
            cmd.add_argument("--install", action="append", default=[])
        else:
            cmd.set_defaults(install=[])

    command("start", "核对目标、入口和可用工作", paged=True).add_argument("--status")
    command("audit", "检查有效性、异常与待修复项")
    goal = command("goal", "按明确纠正换代或暂停", expected=True)
    goal.add_argument("objective")
    goal.add_argument("--reason", required=True)
    goal.add_argument("--pause", action="store_true")
    search = command("search", "检索问题、分类、知识和现行设计", paged=True)
    search.add_argument("term")
    search.add_argument("--repo", action="store_true")
    search.add_argument("--history", action="store_true")
    register = command("register", "登记或按字节重新绑定原件", True)
    register.add_argument("path")
    register.add_argument("--format", choices=["txt", "epub", "pdf"])
    command("register-set", "按私有清单批量登记").add_argument("manifest")
    browse = command("browse", "私有目录或局部预览，不计阅读", True, paged=True)
    mode = browse.add_mutually_exclusive_group()
    mode.add_argument("--unit", type=int)
    mode.add_argument("--term")
    mode.add_argument("--text")
    command("coverage", "实读覆盖、空洞及可选段", True, paged=True).add_argument("--lens", default="explore")
    adopt = command("adopt", "在新目标下核对一份旧知识或设计，不承袭旧验收", expected=True)
    adopt.add_argument("source")
    adopt.add_argument("id")
    adopt.add_argument("question")
    adopt.add_argument("--accept", required=True)
    adopt.add_argument("--tag", action="append", default=[])
    adopt.add_argument("--input", action="append", default=[])
    adopt.set_defaults(kind="research", depends=[], window=[], lens="explore")
    for action in ("add", "revise"):
        prepare = command(action, "发现问题或按新要求改版", True, action == "revise")
        prepare.add_argument("kind", choices=METHOD)
        prepare.add_argument("question")
        prepare.add_argument("--accept", required=True)
        prepare.add_argument("--lens", default="explore")
        if action == "revise":
            prepare.add_argument("--reason", required=True)
        for name in ("tag", "depends", "input", "window"):
            prepare.add_argument("--" + name, action="append", default=[])
    command("context", "交接、输入、历史、上下游、阅读断点", True)
    handoff = command("player-handoff", "设定无剧透的玩家入口并锁定已整合工程", True, True)
    handoff.add_argument("--entry", required=True)
    handoff.add_argument("--world", required=True, choices=player.WORLDS)
    handoff.add_argument("--mix", action="store_true")
    handoff.add_argument("--effects", action="store_true", help="启动时启用锁定的非音乐基础音效子集")
    handoff.add_argument("--guide", help="协调者已审查的 minecraft/worlds 下公开玩家页")
    handoff.add_argument("--guide-sha256", help="已读且批准的玩家页原始字节摘要")
    handoff.add_argument("--setup", choices=("once", "ready"), help="新图首次安放或已有可玩副本")
    blind = command("player-context", "仅核对玩家入口、依赖与启动条件", True, True)
    phase = blind.add_mutually_exclusive_group()
    phase.add_argument("--claim", action="store_true", help="按预期版本直接领取，不展示普通任务上下文")
    phase.add_argument("--rejoin", action="store_true", help="核对原交接，直接重进已备副本")
    command("impact", "列出受影响的下游", True)
    command("claim", "领取或接管已到期工作", True)
    command("stage", "给制作任务准备独立 Git 工作树", True)
    command("read", "实际打开已认领窗口", True).add_argument("window")
    note = command("observe", "提交读后原创观察", True)
    note.add_argument("window")
    note.add_argument("note")
    note.add_argument("--visual", action="store_true")
    extend = command("extend", "主动跨章或跨来源扩窗", True)
    extend.add_argument("--window", action="append", required=True)
    extend.add_argument("--reason", required=True)
    for action in ("checkpoint", "release", "fail"):
        update = command(action, "续租、交接或记录阻塞，可附真实未完稿", True)
        update.add_argument("note")
        files(update, optional=True)
    for action in ("retry", "cancel"):
        command(action, "调整当前工作", True, True).add_argument("--reason", required=True)
    deliver = command("submit", "交回独立正文与指定附件", True)
    files(deliver)
    deliver.add_argument("--counterexample")
    deliver.add_argument("--verdict", choices=("use", "exclude"))
    for flag in ("summary", "check", "next"):
        deliver.add_argument("--" + flag, required=True)
    command("inspect", "另一位执行者领取核对材料", True, True)
    assess = command("assess", "独立核对候选，附复现实验", True, True)
    assess.add_argument("decision", choices=["accept", "reject"])
    files(assess, install=False)
    assess.add_argument("--observed", required=True)
    command("integrate", "整合已核对的候选，文件变化时拒绝覆盖", True, True)
    return cli


def main():
    cli = parser()
    args = cli.parse_args()
    try:
        require(Path.cwd() == ROOT, "请在仓库根运行")
        if hasattr(args, "start"):
            require(args.start > 0 and args.count > 0, "分页须从 1 开始")
        with locked():
            result = Ledger(args.local).run(args.command, lambda: Board(args.worker).run(args))
            if args.command == "player-context":
                # Validate the persisted version after a claim. Never append
                # visible(), public_files, job titles or receipt paths here.
                if args.claim:
                    args.claim = False
                    args.expect = result["player"]["head"]
                    _, checked = Board(args.worker).run(args)
                    result.update(checked)
                result = {k: result[k] for k in ("mode", "commit", "tip", "player") if k in result}
            elif "status" in result and "id" in result:
                # Changes become visible only after the write or confirmed push.
                board = Board(args.worker)
                result.update(board.visible(board.job(result["id"])))
        print(encode(result).decode(), end="")
    except (ValueError, OSError, KeyError, TypeError, subprocess.TimeoutExpired) as exc:
        if args.command == "player-context":
            cli.error("盲评交接不可用。请协调者复核同步、领取人、版本、依赖和已整合工程，再提供新的交接摘要")
        message = str(exc) if isinstance(exc, ValueError) else type(exc).__name__ + "，请核对本机输入和网络，重新 start"
        cli.error(message)
