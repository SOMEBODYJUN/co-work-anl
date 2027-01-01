"""跨篇研究台。宿主提供独立会话，工具管理材料、版本、实验和接续。"""
from __future__ import annotations

import argparse
import hashlib
from contextlib import contextmanager
import json
from pathlib import Path
import re
import sqlite3
import uuid

if __package__:
    from .catalog import Catalog, ROOT, one, readonly, require, split_version
    from . import experiments, profiles
else:
    from catalog import Catalog, ROOT, one, readonly, require, split_version
    import experiments
    import profiles


SCHEMA = """
CREATE TABLE IF NOT EXISTS task(
 id INTEGER PRIMARY KEY, topic TEXT NOT NULL, state TEXT NOT NULL DEFAULT 'author_pool',
 owner TEXT UNIQUE, model TEXT, slot INTEGER UNIQUE, revision INTEGER NOT NULL DEFAULT 1,
 kind TEXT NOT NULL DEFAULT 'research'
);
CREATE TABLE IF NOT EXISTS inputs(
 task INTEGER NOT NULL REFERENCES task, ref TEXT NOT NULL, primary_batch INTEGER NOT NULL,
 PRIMARY KEY(task,ref)
);
CREATE UNIQUE INDEX IF NOT EXISTS coverage ON inputs(ref) WHERE primary_batch=1;
CREATE TABLE IF NOT EXISTS event(
 id INTEGER PRIMARY KEY, task INTEGER NOT NULL REFERENCES task,
 kind TEXT NOT NULL, session TEXT NOT NULL, payload TEXT NOT NULL,
 created TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS task_history ON event(task,id);
CREATE TABLE IF NOT EXISTS publication(
 kind TEXT NOT NULL, name TEXT NOT NULL, version INTEGER NOT NULL, parent TEXT,
 task INTEGER NOT NULL REFERENCES task, content TEXT NOT NULL,
 PRIMARY KEY(kind,name,version), UNIQUE(kind,parent)
);
CREATE TABLE IF NOT EXISTS message(
 id TEXT PRIMARY KEY, session TEXT NOT NULL, topic TEXT NOT NULL,
 reply_to TEXT, body TEXT NOT NULL,
 created TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
"""
SEATS = {"author": ("author_first", "author"),
         "reviewer": ("reviewer_first", "reviewer_compare", "reviewer")}
PROMPTS = Path(__file__).resolve().parent / "prompts"
CITATION = re.compile(r"\[(src|report|claim|semantic|observation|trial):([^\[\]\n]*)\]")


def encode(x):
    return json.dumps(x, ensure_ascii=False, allow_nan=False)


def nonblank(value, label):
    require(isinstance(value, str) and value.strip(), f"缺少 {label}")
    return value


def note(db, task, kind, session, payload):
    nonblank(session, "会话 ID")
    return db.execute("INSERT INTO event(task,kind,session,payload) VALUES (?,?,?,?)",
                      (task, kind, session, encode(payload))).lastrowid


def events(db, task):
    return [dict(row, payload=json.loads(row["payload"])) for row in
            db.execute("SELECT * FROM event WHERE task=? ORDER BY id", (task,))]


def refs(db, task):
    return [r[0] for r in db.execute("SELECT ref FROM inputs WHERE task=? ORDER BY ref", (task,))]


@contextmanager
def state(root, write=False, create=False):
    profile = profiles.load(root)
    require(not write or not profile or profile["kind"] != "rolling", "滚雪球队只读研究台成果；研究写入从研究者入口进行")
    if create:
        profiles.prepare_state(root)
    path = profiles.state_path(root)
    if create:
        path.parent.mkdir(parents=True, exist_ok=True)
    require(create or path.is_file(), "研究台尚未建队列，请先 sync")
    db = sqlite3.connect(path, timeout=30, isolation_level=None) if write else readonly(path)
    try:
        db.row_factory = sqlite3.Row
        if write:
            db.execute("PRAGMA foreign_keys=ON")
            if create:
                db.executescript("BEGIN IMMEDIATE;\n" + SCHEMA + experiments.SCHEMA)
            else:
                db.execute("BEGIN IMMEDIATE")
                db.execute("CREATE TABLE IF NOT EXISTS message(id TEXT PRIMARY KEY,session TEXT NOT NULL,topic TEXT NOT NULL,reply_to TEXT,body TEXT NOT NULL,created TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')))")
            if "kind" not in {r[1] for r in db.execute("PRAGMA table_info(task)")}:
                db.execute("ALTER TABLE task ADD COLUMN kind TEXT NOT NULL DEFAULT 'research'")
                db.execute("UPDATE task SET kind='intake' WHERE state='author_pool' AND NOT EXISTS (SELECT 1 FROM event WHERE event.task=task.id) AND EXISTS (SELECT 1 FROM inputs WHERE inputs.task=task.id AND primary_batch=1)")
        yield db
        if write:
            db.commit()
    finally:
        db.close()


def status(cat, db):
    available = set(cat.semantic_keys())
    by_origin = {name: {"available": 0, "queued": 0, "published": 0} for name in cat.dbs}
    for ref in available:
        by_origin[ref.partition(":")[0]]["available"] += 1
    queued, published, closed, counts = set(), set(), set(), {}
    extra = dict(available=len(cat.additional), queued=0, published=0, closed=0)
    if db is not None:
        for ref, stage in db.execute("SELECT i.ref,t.state FROM inputs i JOIN task t "
                                     "ON i.task=t.id WHERE primary_batch=1"):
            if ref.startswith("extra:"):
                require(ref in cat.additional, f"补充入口已丢失 {ref}")
                extra["queued"] += 1
                extra["published"] += int(stage == "published")
                extra["closed"] += int(stage == "closed")
                continue
            queued.add(ref)
            origin = ref.partition(":")[0]
            require(ref in available, f"已分派的来源丢失，请恢复相应库 {ref}")
            by_origin[origin]["queued"] += 1
            if stage == "published":
                published.add(ref)
                by_origin[origin]["published"] += 1
            if stage == "closed":
                closed.add(ref)
                by_origin[origin]["closed"] = by_origin[origin].get("closed", 0) + 1
        counts = dict(db.execute("SELECT state,count(*) FROM task GROUP BY state"))
    extra["pending_sync"] = extra["available"] - extra["queued"]
    return dict(additional=extra, available_semantics=len(available), queued_semantics=len(queued),
                published_semantics=len(published), closed_semantics=len(closed), pending_sync=len(available - queued),
                tasks=counts, researchers=None,
                participation="open" if cat.partition else "local", by_origin=by_origin, tips=cat.tips,
                done=bool(available or extra["available"]) and published | closed == available
                and extra["published"] + extra["closed"] == extra["available"] and set(counts) <= {"published", "closed"})


def new_task(db, topic, keys, primary=False):
    nonblank(topic, "研究问题")
    require(keys and len(keys) == len(set(keys)), "请提供不重复的语义入口")
    partition = db.execute("SELECT 1 FROM sqlite_master WHERE name='project_partition'").fetchone()
    if partition:
        task = uuid.uuid4().int & ((1 << 53) - 1)
        while not task or db.execute("SELECT 1 FROM task WHERE id=?", (task,)).fetchone():
            task = uuid.uuid4().int & ((1 << 53) - 1)
        db.execute("INSERT INTO task(id,topic,kind) VALUES (?,?,?)", (task, topic, "intake" if primary else "research"))
    else:
        task = db.execute("INSERT INTO task(topic,kind) VALUES (?,?)", (topic, "intake" if primary else "research")).lastrowid
    db.executemany("INSERT INTO inputs VALUES (?,?,?)", [(task, k, int(primary)) for k in keys])
    return task


def sync(cat, db, batch):
    require(batch > 0, "每组条数必须为正")
    profile = profiles.partition(cat.root)
    if profile:
        stream = f"researcher-{profile['number']}" if profile["kind"] == "researcher" else "coordinator"
        (cat.root / "research/workspaces" / stream).mkdir(parents=True, exist_ok=True)
        return dict(status(cat, db), created_tasks=[])
    (cat.root / "research/workspaces").mkdir(parents=True, exist_ok=True)
    old = {r[0] for r in db.execute("SELECT ref FROM inputs WHERE primary_batch=1")}
    groups = {}
    for key in cat.semantic_keys():
        if key not in old:
            row = cat.semantic(key)
            categories = row["links"].get("category")
            groups.setdefault(categories[0] if categories else "", []).append(row)
    created = []
    for category, group in groups.items():
        group.sort(key=lambda r: (r["threads"][:1], r["ref"]))
        # Spread records from a long thread across groups, leaving room for other cases.
        n = (len(group) + batch - 1) // batch
        for i in range(n):
            group_rows = group[i::n]
            topic = (category or "开放材料") + " · " + "、".join(dict.fromkeys(
                row["kind"] for row in group_rows))[:120]
            created.append(new_task(db, topic, [row["ref"] for row in group_rows], True))
    supplements = {}
    for key, item in cat.additional.items():
        if key not in old:
            label = item["reports"][0].rsplit("@", 1)[0] if item["reports"] else item["kind"]
            supplements.setdefault(label, []).append(key)
    for label, keys in supplements.items():
        for start in range(0, len(keys), batch):
            created.append(new_task(db, "原推断 · " + label, keys[start:start + batch], True))
    return dict(status(cat, db), created_tasks=created)


def open_intake(cat, db, batch=8):
    """Choose a small starting set; every researcher can use the complete pool."""
    own = {row[0] for row in db.execute("SELECT ref FROM inputs")}
    shared = set(cat.semantic_keys()) | set(cat.additional)
    remaining = shared - own
    if not remaining:
        return
    discussed = set()
    for origin, peer in cat.research_stores.items():
        if origin in ("research", "research/" + profiles.state_path(cat.root).parent.name):
            continue
        discussed.update(row[0] for row in peer.execute(
            "SELECT DISTINCT i.ref FROM inputs i JOIN event e ON e.task=i.task WHERE e.kind='take'"))
    actor = profiles.load(cat.root)["role"]
    groups = {}
    grouped = set()
    baseline = cat.research_stores.get("research")
    if baseline is not None:
        for task, topic, ref in baseline.execute("SELECT t.id,t.topic,i.ref FROM task t JOIN inputs i ON i.task=t.id WHERE i.primary_batch=1 ORDER BY t.id,i.ref"):
            if ref in remaining:
                groups.setdefault("seed:" + str(task), (topic, []))[1].append(ref)
                grouped.add(ref)
    for ref in sorted(remaining - grouped):
        material = cat.material(ref)
        category = material.get("links", {}).get("category", [])
        label = category[0] if category else "新增开放材料"
        groups.setdefault("new:" + label, (label, []))[1].append(ref)
    label, (topic, keys) = min(groups.items(), key=lambda item: (
        len(set(item[1][1]) & discussed) / len(item[1][1]),
        hashlib.sha256((actor + "\n" + item[0]).encode()).digest()))
    new_task(db, topic, keys[:batch], True)


def public_board(cat, limit, offset):
    require(limit > 0 and offset >= 0, "请检查分页")
    streams, messages = [], []
    for origin, peer in cat.research_stores.items():
        if origin == "research":
            continue
        streams.append(dict(stream=origin, **board(peer, limit, offset)))
        if peer.execute("SELECT 1 FROM sqlite_master WHERE name='message'").fetchone():
            messages.extend(dict(row, stream=origin) for row in peer.execute(
                "SELECT * FROM message ORDER BY created DESC,id LIMIT ? OFFSET ?", (limit + offset, 0)))
    messages.sort(key=lambda row: (row["created"], row["id"]), reverse=True)
    return dict(streams=streams, messages=messages[offset:offset+limit], tips=cat.tips,
                material_pool=dict(semantics=len(list(cat.semantic_keys())), additional=len(cat.additional)),
                exchange="Git推送并同步后可见；材料可复用，用公屏协调研究问题")


def board(db, limit, offset):
    require(limit > 0 and offset >= 0, "请检查分页")
    rows = db.execute("""SELECT t.*, count(i.ref) AS records FROM task t JOIN inputs i ON t.id=i.task
                         GROUP BY t.id ORDER BY t.state IN ('published','closed'), t.id LIMIT ? OFFSET ?""",
                      (limit, offset))
    return {"tasks": [dict(r) for r in rows],
            "posts": [dict(r, payload=json.loads(r["payload"])) for r in db.execute(
                "SELECT * FROM event WHERE kind IN ('post','propose','publish','return','release','reassign','focus','close') "
                "ORDER BY id DESC LIMIT ? OFFSET ?", (limit, offset))]}


def current(db, task, session=None, stages=None):
    row = one(db, "SELECT * FROM task WHERE id=?", (task,))
    if session is not None:
        require(row["owner"] == nonblank(session, "会话 ID"), "请核对当前认领人和任务号")
    if stages is not None:
        require(row["state"] in stages, f"此步骤不适用于 {row['state']}")
    return row


def take(cat, db, a):
    session = nonblank(a.session, "会话 ID")
    model = nonblank(a.model, "实际模型")
    role = a.role
    profile = profiles.partition(cat.root)
    if profile and profile["kind"] == "researcher" and role == "author":
        require(a.slot in (None, profile["number"]), "独立研究会话使用本人研究位")
        a.slot = profile["number"]
    held = db.execute("SELECT * FROM task WHERE owner=?", (session,)).fetchone()
    if held is not None:
        require((a.task is None or a.task == held["id"]) and held["model"] == model
                and held["state"] in SEATS[role] and (a.slot is None or held["slot"] == a.slot),
                f"此会话已认领任务 {held['id']}")
        return dict(task=held["id"], stage=held["state"], slot=held["slot"])
    # Discover newly committed material without a coordinator remembering to sync.
    sync(cat, db, 8)
    if profile and role == "author" and a.task is None and not db.execute(
            "SELECT 1 FROM task WHERE state='author_pool'").fetchone():
        open_intake(cat, db)
    pool = role + "_pool"
    rows = db.execute("SELECT id FROM task WHERE state=? AND (? IS NULL OR id=?) ORDER BY id",
                      (pool, a.task, a.task))
    for row in rows:
        task = row[0]
        prior = [e for e in events(db, task) if e["session"] == session]
        if any(e["kind"] == "take" and e["payload"]["role"] != role for e in prior):
            continue
        if role == "reviewer" and prior:
            continue
        break
    else:
        raise ValueError(f"没有适合该会话的待领 {role} 任务，请查看 board")
    slot = None
    if role == "author":
        slots = {r[0] for r in db.execute("SELECT slot FROM task WHERE slot IS NOT NULL")}
        slot = profile["number"] if profile and profile["kind"] == "researcher" else a.slot
        if slot is None:
            slot = 1
            while slot in slots:
                slot += 1
        require(slot > 0, "研究者使用正整数编号")
        require(slot not in slots, "本人研究位已有未交班的作者")
        (cat.root / f"research/workspaces/researcher-{slot}").mkdir(parents=True, exist_ok=True)
    else:
        require(a.slot is None, "复核另派独立席，不占作者席位")
    stage = role + "_first"
    if role == "author" and any(e["kind"] == "first" for e in prior):
        stage = "author"
    db.execute("UPDATE task SET owner=?,model=?,slot=?,state=? WHERE id=?",
               (session, model, slot, stage, task))
    note(db, task, "take", session, dict(role=role, model=model, slot=slot, tips=cat.tips))
    return dict(task=task, stage=stage, slot=slot)


def methods(cat, role):
    root = cat.root / cat.cfg["method_root"] / "research"
    files = [root / "knowledge_transfer" / "06_现实推断操作.md",
             root / "knowledge_transfer" / "07_Claim判断传承.md",
             root / "A_rolling" / "context" / "RESEARCH_GUIDE.md",
             PROMPTS / ("researcher.md" if role == "author" else "reviewer.md")]
    guide = {p.name: p.read_text(encoding="utf-8") for p in files[:-1]}
    common = (root / "A_rolling/prompts/common.md").read_text(encoding="utf-8")
    # Include substantive shared methods by heading; omit only the local file/commit protocol.
    parts = re.split(r"(?m)(?=^## )", common)
    guide["共同研究方法（原文选段）"] = "\n\n".join(
        part.strip() for part in parts if not part.startswith("## 写作与引用"))
    # The classification section has local file routing details; preserve its substantive paragraphs.
    guide["共同研究方法（原文选段）"] = "\n\n".join(
        paragraph for paragraph in guide["共同研究方法（原文选段）"].split("\n\n")
        if not paragraph.startswith(("读取词典时，", "Research 在研究成果中说明")))
    guide[files[-1].name] = files[-1].read_text(encoding="utf-8")
    return guide


def packet(cat, db, task, session, resume=False):
    row = current(db, task, session)
    stage = row["state"]
    role = "author" if stage in SEATS["author"] else "reviewer"
    records = [cat.material(k) for k in refs(db, task)]
    threads = sorted({t for r in records for t in r["threads"]})
    raw = [dict(thread=t, command=f"python3 research/catalog.py show thread {t}",
                **one(cat.dbs["base"], """SELECT count(*) AS parts,sum(length(raw)) AS chars
                                          FROM sources WHERE thread=?""", (t,))) for t in threads]
    result = dict(task=task, role=role, stage=stage, originals=raw,
                  find="python3 run.py catalog search source 关键词")
    if stage.endswith("_first") or resume:
        result["method"] = methods(cat, role)
    history = events(db, task)
    if stage.endswith("_first"):
        if role == "reviewer":
            result["topic"] = row["topic"]
        if resume:
            result["own_notes"] = [e for e in history if e["session"] == session and e["kind"] in ("checkpoint", "first")]
        return result
    if resume:
        result["own_notes"] = [e for e in history if e["session"] == session and e["kind"] in ("checkpoint", "first", "compare")]
    result.update(topic=row["topic"], revision=row["revision"], semantics=[r for r in records if "record_id" in r],
                  additional=[r for r in records if "record_id" not in r],
                  tips=cat.tips, lookup="python3 research/catalog.py show round 来源:轮号",
                  task_kind=row["kind"] if "kind" in row else "research", common_knowledge=cat.index(limit=60))
    for entry in result["additional"]:
        entry["claim_text"] = [cat.show("claim", key) for key in entry["claims"]]
        entry["observation_text"] = [cat.show("observation", key) for key in entry["observations"]]
    if stage != "reviewer_compare":
        if resume:
            result["history"] = history
        else:
            # Each continuation needs the latest relevant document, not the entire event log.
            kinds = ("draft", "review", "return", "release", "reassign", "checkpoint")
            latest = {e["kind"]: e for e in history if e["kind"] in kinds and (e["kind"] != "checkpoint" or e["session"] != session)}
            result["history"] = sorted(latest.values(), key=lambda e: e["id"])
        result["experiments"] = experiments.index(db, task)
    return result


def publications(db, term, limit, offset):
    require(limit > 0 and offset >= 0, "请检查分页")
    rows = db.execute("""SELECT * FROM publication WHERE instr(content,?) OR instr(name,?)
                         ORDER BY rowid DESC LIMIT ? OFFSET ?""", (term, term, limit, offset))
    return [dict(ref=f"research:{r['name']}@{r['version']}", kind=r["kind"], task=r["task"],
                 title=json.loads(r["content"])["title"], parent=r["parent"]) for r in rows]


def document(cat, db, kind, key):
    return cat.show(kind, key)


def check_citations(cat, db, text):
    matches = list(CITATION.finditer(text))
    require(not re.search(r"\[(src|report|claim|semantic|observation|trial)\s*[:：]", CITATION.sub("", text)),
            "引文格式不完整")
    for match in matches:
        kind, ref = match.groups()
        if kind == "src":
            block = cat.source(ref)
            quote = re.match(r"「([^」]+)」", text[match.end():])
            if quote:
                require(quote[1] in block["text"], f"直接引文与原件不符 {ref}")
        elif kind == "semantic":
            cat.semantic(ref)
        elif kind == "observation":
            cat.show("observation",ref)
        elif kind == "trial":
            if ref.isdigit():
                experiments.verified(db, int(ref))
            else:
                require(cat.show("trial", ref)["status"] == "measured", f"实验 {ref} 没有可引用的实测结果")
        else:
            document(cat, db, kind, ref)
    return {m[1] for m in matches}


def next_version(cat, db, kind, parent, default):
    if parent is None:
        return default, 1
    nonblank(parent, "父版本")
    document(cat, db, kind, parent)
    require(not db.execute("SELECT 1 FROM publication WHERE kind=? AND parent=?",
                           (kind, parent)).fetchone(), f"{parent} 已有修订，请接续已发布的新版")
    if parent.startswith("research:"):
        name, version = split_version(parent.removeprefix("research:"))
        local = db.execute("SELECT 1 FROM publication WHERE kind=? AND name=? AND version=?", (kind, name, version)).fetchone()
        # Independent writers develop separate branches from a peer's published version.
        return (name, version + 1) if local else (default, 1)
    origin, local, lane = cat.locate(parent)
    obj, ver = split_version(local)
    tip = lane.execute(f"SELECT max(version) FROM {kind}s WHERE id=?", (obj,)).fetchone()[0]
    require(tip == ver, f"{parent} 已有更新，请核对 {origin}:{obj}@{tip}")
    return default, 1


def products(cat, db, task, draft, publish=False):
    require(isinstance(draft, dict), "稿件须为 JSON 对象")
    question = nonblank(draft.get("question") or draft.get("hypothesis"), "研究问题或当前假设")
    hypothesis = draft.get("hypothesis") or ""
    if hypothesis:
        nonblank(hypothesis, "当前假设")
    report, claims = draft.get("report"), draft.get("claims", [])
    require(isinstance(report, dict) and isinstance(claims, list), "缺少 report 或 claims 格式错误")
    body = nonblank(report.get("body"), "报告正文")
    require("src" in check_citations(cat, db, body), "请在正文标出原件 [src:块ID]")
    check_citations(cat, db, question)
    if hypothesis:
        check_citations(cat, db, hypothesis)
    keys = {"claims": []}
    for i, obj in enumerate([report] + claims):
        kind = "claim" if i else "report"
        require(isinstance(obj, dict), f"{kind} 格式错误")
        check_citations(cat, db, nonblank(obj.get("title"), f"{kind} 标题"))
        parent = obj.get("parent")
        default = f"C{task}-{i}" if i else f"R{task}"
        profile = profiles.partition(cat.root)
        if profile:
            stream = f"researcher-{profile['number']}" if profile["kind"] == "researcher" else "coordinator"
            default = stream + "-" + default
        name, version = next_version(cat, db, kind, parent, default)
        ref = f"research:{name}@{version}"
        if i:
            require(ref not in keys["claims"], "一条观点只能在同次定稿中修订一次")
            check_citations(cat, db, nonblank(obj.get("summary"), "观点摘要"))
            keys["claims"].append(ref)
            content = dict(title=obj["title"], summary=obj["summary"], report=keys["report"])
        else:
            keys["report"] = ref
            inputs=refs(db,task)
            matched=matched_inputs(cat,inputs,body)
            content = dict(title=obj["title"], body=body, question=question, hypothesis=hypothesis,
                           inputs=inputs, semantics=[k for k in matched if not k.startswith("extra:")],
                           additional=[k for k in matched if k.startswith("extra:")])
        if publish:
            profile = profiles.partition(cat.root)
            if profile:
                stream = f"researcher-{profile['number']}" if profile["kind"] == "researcher" else "coordinator"
                content = {key: re.sub(r"\[trial:(\d+)\]", lambda m: f"[trial:{stream}:{m[1]}]", value)
                           if isinstance(value, str) else value for key, value in content.items()}
            db.execute("INSERT INTO publication VALUES(?,?,?,?,?,?)",
                       (kind, name, version, parent, task, encode(content)))
    return keys


def requeue(db, task, keys):
    keys = list(dict.fromkeys(keys))
    if not keys:
        return []
    db.executemany("UPDATE inputs SET primary_batch=0 WHERE task=? AND ref=?", [(task, k) for k in keys])
    return [new_task(db, "待继续研究的材料", keys[i:i+8], True) for i in range(0, len(keys), 8)]


def focus(cat, db, a):
    current(db, a.task, a.session, ("author",))
    nonblank(a.topic, "研究问题")
    require(a.refs and len(set(a.refs)) == len(a.refs), "请提供不重复的材料入口")
    for key in a.refs:
        cat.material(key)
    primary = {r[0] for r in db.execute("SELECT ref FROM inputs WHERE task=? AND primary_batch=1", (a.task,))}
    dropped = sorted(primary - set(a.refs))
    returned = requeue(db, a.task, dropped)
    old = refs(db, a.task)
    db.executemany("DELETE FROM inputs WHERE task=? AND ref=?", [(a.task,k) for k in old if k not in a.refs])
    db.executemany("INSERT OR IGNORE INTO inputs VALUES (?,?,0)", [(a.task,k) for k in a.refs])
    db.execute("UPDATE task SET topic=?,kind='research' WHERE id=?", (a.topic,a.task))
    note(db,a.task,"focus",a.session,dict(topic=a.topic, previous=old, refs=a.refs, returned=returned))
    return dict(task=a.task, topic=a.topic, returned_tasks=returned)


def matched_inputs(cat, keys, body):
    """Find concrete linked materials, not merely articles sharing a category or thread."""
    cited = {m[2] for m in CITATION.finditer(body) if m[1] in ("semantic", "claim", "report", "observation")}
    blocks = {m[2] for m in CITATION.finditer(body) if m[1] == "src"}
    matched=[]
    for key in keys:
        row=cat.material(key)
        links=set(row.get("reports",[])) | set(row.get("claims",[])) | set(row.get("observations",[]))
        links.update(row.get("links",{}).get("claim",[]))
        links.update(row.get("links",{}).get("report",[]))
        anchors=set(row.get("links",{}).get("source",[]))
        if key.startswith("extra:"):
            for obs in row.get("observations",[]):anchors.update(cat.show("observation",obs)["blocks"])
            for report in row.get("reports",[]):anchors.update(cat.show("report",report)["blocks"])
        if key in cited or links.intersection(cited) or anchors.intersection(blocks):
            matched.append(key)
    return matched


def return_unaddressed(cat, db, task, final):
    """Coverage is separate from publication eligibility and is not proof of inference."""
    primary=[r[0] for r in db.execute("SELECT ref FROM inputs WHERE task=? AND primary_batch=1",(task,))]
    matched=set(matched_inputs(cat,primary,final["report"]["body"]))
    return requeue(db,task,[k for k in primary if k not in matched])


def transition(db, task, new, release=False, revise=False):
    clear = ", owner=NULL,model=NULL,slot=NULL" if release else ""
    db.execute(f"UPDATE task SET state=?, revision=revision+? {clear} WHERE id=?",
               (new, int(revise), task))
    return dict(task=task, stage=new)


def deliver(cat, db, a):
    task, op, session = a.task, a.op, a.session
    text = nonblank(a.file.read_text(encoding="utf-8"), "实际内容")
    if op == "close":
        row = current(db, task, stages=("author", "author_pool"))
        require(row["kind"] == "intake", "专题研究须继续复核或退回，不能按材料入口关闭")
        require(not any(e["kind"] == "take" and e["session"] == session for e in events(db,task)), "协调席需独立")
        require(any(e["kind"] == "first" for e in events(db, task)), "关闭前需要实际首读研究")
        require("src" in check_citations(cat, db, text), "以原件及已有认识说明为何无需另立论文")
        returned=return_unaddressed(cat,db,task,{"report":{"body":text}})
        note(db, task, op, session, dict(reason=text,returned_tasks=returned))
        return dict(transition(db, task, "closed", release=True),returned_tasks=returned)
    if op in ("publish", "return"):
        current(db, task, stages=("approved",))
        history = events(db, task)
        require(not any(e["kind"] == "take" and e["session"] == session for e in history),
                "协调席需独立于作者与复核")
        if op == "return":
            note(db, task, op, session, text)
            return transition(db, task, "author_pool", release=True, revise=True)
        final = next(e["payload"]["final"] for e in reversed(history) if e["kind"] == "review")
        keys = products(cat, db, task, final, publish=True)
        returned = return_unaddressed(cat, db, task, final)
        note(db, task, op, session, dict(reason=text, returned_tasks=returned, **keys))
        return dict(transition(db, task, "published"), returned_tasks=returned, **keys)
    if op == "reassign":
        row = current(db, task, a.owner, SEATS["author"] + SEATS["reviewer"])
        require(a.owner != session, "本人交班请用 release")
        note(db, task, op, session, dict(previous=a.owner, reason=text))
        return transition(db, task, row["state"].partition("_")[0] + "_pool", release=True)
    row = current(db, task, None if op == "post" else session)
    stage = row["state"]
    if op in ("checkpoint", "post", "release"):
        if op != "post":
            require(stage in SEATS["author"] + SEATS["reviewer"], "仅认领中的任务可保存或交班")
        note(db, task, op, session, text)
        if op == "release":
            return transition(db, task, stage.partition("_")[0] + "_pool", release=True)
        return dict(task=task, stage=stage)
    if op == "first":
        require(stage.endswith("_first"), "该席首读已保存")
        require(check_citations(cat, db, text) == {"src"}, "首读请以 [src:块ID] 定位原文")
        actual = {cat.source(m[2])["thread"] for m in CITATION.finditer(text)}
        originals={t for k in refs(db,task) for t in cat.material(k)["threads"]}
        require(bool(actual) and (not originals or bool(actual.intersection(originals))),
                "首读至少应有本组的一项原件；没有库内原串时以实际搜证定位")
        note(db, task, op, session, text)
        return transition(db, task, "author" if stage == "author_first" else "reviewer_compare")
    if op == "compare":
        require(stage == "reviewer_compare", "请先形成独立首读，知识对照仅提交一次")
        check_citations(cat, db, text)
        note(db, task, op, session, text)
        return transition(db, task, "reviewer")
    data = json.loads(text)
    require(isinstance(data, dict), "请提交 JSON 对象")
    if op == "draft":
        require(stage == "author", "请先完成作者首读")
        products(cat, db, task, data)
        db.execute("UPDATE task SET kind='research' WHERE id=?", (task,))
        note(db, task, op, session, data)
        return transition(db, task, "reviewer_pool", release=True)
    require(op == "review" and stage == "reviewer", "请先完成独立复核和知识对照")
    check_citations(cat, db, nonblank(data.get("feedback"), "复核意见"))
    require(data.get("verdict") in ("revise", "accept"), "复核请选 revise 或 accept")
    revise = data["verdict"] == "revise"
    if not revise:
        products(cat, db, task, data.get("final"))
    note(db, task, op, session, data)
    return transition(db, task, "author_pool" if revise else "approved", release=True, revise=revise)


DELIVER = ("first", "compare", "draft", "review", "publish", "return", "checkpoint", "release", "post", "reassign", "close")


def parser():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=ROOT)
    sub = p.add_subparsers(dest="op", required=True)
    sub.add_parser("status").add_argument("--slot", type=int)
    sub.add_parser("sync").add_argument("--batch", type=int, default=8)
    sub.add_parser("backup").add_argument("--out", type=Path, required=True)
    for name in ("board", "published"):
        cmd = sub.add_parser(name)
        cmd.add_argument("--limit", type=int, default=20)
        cmd.add_argument("--offset", type=int, default=0)
        if name == "published":
            cmd.add_argument("term", nargs="?", default="")
    cmd = sub.add_parser("say", help="向所有研究位可读的公屏发言")
    cmd.add_argument("--session", required=True)
    cmd.add_argument("--topic", required=True)
    cmd.add_argument("--reply-to")
    cmd.add_argument("--file", type=Path, required=True)
    cmd = sub.add_parser("show")
    cmd.add_argument("kind", choices=("claim", "report"))
    cmd.add_argument("key")
    cmd = sub.add_parser("propose")
    cmd.add_argument("--session", required=True)
    cmd.add_argument("--topic", required=True)
    cmd.add_argument("--refs", nargs="+", required=True)
    cmd = sub.add_parser("focus")
    cmd.add_argument("task", type=int)
    cmd.add_argument("--session", required=True)
    cmd.add_argument("--topic", required=True)
    cmd.add_argument("--refs", nargs="+", required=True)
    cmd = sub.add_parser("take")
    cmd.add_argument("--role", choices=tuple(SEATS), required=True)
    cmd.add_argument("--task", type=int)
    cmd.add_argument("--slot", type=int)
    cmd.add_argument("--session", required=True)
    cmd.add_argument("--model", required=True)
    for name in ("packet", "dossier", *DELIVER):
        cmd = sub.add_parser(name)
        cmd.add_argument("task", type=int)
        cmd.add_argument("--session", required=True)
        if name == "packet":
            cmd.add_argument("--markdown", action="store_true")
            cmd.add_argument("--resume", action="store_true")
        if name == "reassign":
            cmd.add_argument("--owner", required=True)
        if name in DELIVER:
            cmd.add_argument("--file", type=Path, required=True)
    experiments.commands(sub)
    return p


def execute(cat, db, a):
    op = a.op
    if op == "status":
        result = status(cat, db)
        if a.slot is not None:
            require(a.slot > 0, "请使用正整数研究者编号")
            row = db.execute("SELECT id task,state stage,owner,model,revision FROM task WHERE slot=?",
                             (a.slot,)).fetchone() if db is not None else None
            result.update(slot=a.slot, active=dict(row) if row else None)
        return result
    if op == "sync":
        return sync(cat, db, a.batch)
    if op == "say":
        session = nonblank(a.session, "会话 ID")
        topic = nonblank(a.topic, "交流主题")
        body = nonblank(a.file.read_text(encoding="utf-8"), "公屏内容")
        key = uuid.uuid4().hex
        db.execute("INSERT INTO message(id,session,topic,reply_to,body) VALUES (?,?,?,?,?)",
                   (key, session, topic, a.reply_to, body))
        return dict(message=key, topic=topic, reply_to=a.reply_to,
                    save_paths=profiles.save_paths(cat.root))
    if op == "board":
        return board(db, a.limit, a.offset)
    if op == "published":
        return publications(db, a.term, a.limit, a.offset)
    if op == "show":
        return document(cat, db, a.kind, a.key)
    if op == "propose":
        for key in a.refs:
            cat.material(key)
        task = new_task(db, a.topic, a.refs)
        note(db, task, op, a.session, a.topic)
        return {"task": task}
    if op == "focus":
        return focus(cat, db, a)
    if op == "take":
        return take(cat, db, a)
    if op == "packet":
        return packet(cat, db, a.task, a.session, a.resume)
    if op == "dossier":
        row = current(db, a.task, stages=("approved", "published", "closed"))
        return dict(task=row, records=refs(db, a.task), history=events(db, a.task),
                    experiments=experiments.index(db, a.task))
    if op in DELIVER:
        return deliver(cat, db, a)
    if op == "trial":
        return experiments.export(db, a.id, a.out) if a.out else experiments.view(db, a.id)
    current(db, a.task, a.session, ("author", "reviewer"))
    return experiments.record(db, a)


def run(a):
    profile = profiles.partition(a.root)
    if profile and (a.op in ("board", "published") or profile["kind"] == "coordinator" and a.op == "status"):
        from contextlib import closing
        with Catalog(a.root) as cat:
            if a.op == "published":
                return publications(cat.research, a.term, a.limit, a.offset)
            if a.op == "board":
                return dict(role=profile["role"], **public_board(cat, a.limit, a.offset))
            streams = []
            for origin, path in profiles.snapshots(a.root):
                with closing(readonly(path)) as db:
                    view = dict(tasks=dict(db.execute("SELECT state,count(*) FROM task GROUP BY state")))
                    streams.append(dict(stream=origin, baseline=origin == "research", **view))
            return dict(role=profile["role"], streams=streams, tips=cat.tips)
    if a.op == "backup":
        from contextlib import closing
        import os, tempfile
        path=a.out.resolve()
        require(not path.exists(), "备份目标已存在")
        path.parent.mkdir(parents=True,exist_ok=True)
        fd,tmp=tempfile.mkstemp(dir=path.parent);os.close(fd)
        try:
            with closing(sqlite3.connect(profiles.state_path(a.root).resolve().as_uri()+"?mode=ro",uri=True)) as src, closing(sqlite3.connect(tmp)) as dst:
                src.backup(dst)
                require(dst.execute("PRAGMA quick_check").fetchone()[0]=="ok", "研究台备份校验失败")
            require(not path.exists(), "备份目标已存在")
            os.replace(tmp,path)
        finally:
            Path(tmp).unlink(missing_ok=True)
        return {"backup":str(path)}
    if a.op == "experiment":
        return experiments.run(a, state, current)
    write = a.op in ("sync", "propose", "take", "focus", "say", *DELIVER, "feedback")
    # Open the catalog after taking the writer lock. Two sync calls must not
    # accidentally compare a newer queue to the other caller's older snapshot.
    if a.op == "status" and not profiles.state_path(a.root).exists():
        with Catalog(a.root) as cat:
            return execute(cat, None, a)
    with state(a.root, write=write, create=a.op == "sync") as db, Catalog(a.root) as cat:
        return execute(cat, db, a)


def main(argv=None):
    p = parser()
    try:
        a = p.parse_args(argv)
        result = run(a)
        if a.op == "packet" and a.markdown:
            print("\n\n".join(result.pop("method", {}).values()))
            print("\n## 本阶段材料\n")
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError, sqlite3.Error) as err:
        p.error(str(err))


if __name__ == "__main__":
    main()
