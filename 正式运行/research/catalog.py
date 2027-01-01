"""Read-only, per-origin snapshots of the rolling knowledge databases."""
from __future__ import annotations

import argparse
from contextlib import ExitStack
from functools import cached_property
import json
from pathlib import Path
import sqlite3
import re

if __package__:
    from . import profiles
else:
    import profiles

ROOT = Path(__file__).resolve().parents[1]
VERSIONED = {"claim": "claims", "report": "reports"}
SCOPES = ("semantic", "claim", "report", "observation", "round", "category", "source", "author")


def require(test, message):
    if not test:
        raise ValueError(message)


def one(db, sql, args):
    row = db.execute(sql, args).fetchone()
    require(row is not None, f"找不到准确记录 {args}")
    return dict(row)


def split_version(key):
    name, sep, version = key.rpartition("@")
    require(sep and name and version.isdigit() and str(int(version)) == version and int(version) > 0,
            f"请指定 ID@数字版本 {key}")
    return name, int(version)


def readonly(path):
    db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True, timeout=30)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA query_only=ON")
    db.execute("BEGIN")
    return db


class Catalog:
    def __init__(self, root=ROOT):
        self.root = Path(root).resolve()
        self.cfg = json.loads((self.root / "workspace.json").read_text(encoding="utf-8"))
        self.cut = self.cfg["base_seq"]
        self.dbs = {}
        self.tips = {}
        self.annotations = {}
        self.stack = ExitStack()
        self.research = None
        self.research_cursors = {"research": 0}
        self.research_positions = {}
        self.research_stores = {}
        self.profile = profiles.load(self.root)
        self.partition = profiles.partition(self.root)
        self.input_owners = profiles.owners(self.root, self.cfg["researchers"]) if self.partition else {}
        self.snapshot_sources = {}

    def __enter__(self):
        with ExitStack() as stack:
            origins = [("base", self.cfg["base_db"])] + [
                (lane["id"], lane["db"]) for lane in self.cfg["lanes"]]
            for origin, path in origins:
                require(origin and ":" not in origin and origin not in self.dbs and origin != "research",
                        f"重复或非法来源 {origin}")
                actual = self.root / path
                if not actual.is_file() and self.profile and origin != "base":
                    require(not (self.profile["kind"] == "rolling" and origin == f"rolling-{self.profile['number']}"),
                            "本人分队尚未初始化")
                    actual = self.root / self.cfg["base_db"]
                    self.snapshot_sources[origin] = "baseline; no published lane snapshot in this checkout"
                else:
                    self.snapshot_sources[origin] = path
                db = readonly(actual)
                stack.callback(db.close)
                tip = db.execute("SELECT max(seq) FROM rounds").fetchone()[0]
                require(tip == self.cut if origin == "base" else tip is not None and tip >= self.cut,
                        f"来源 {origin} 轮次 {tip} 和基线 {self.cut} 不一致")
                self.tips[origin] = tip
                self.dbs[origin] = db
                annotations = db.execute("SELECT value FROM meta WHERE key='semantic_annotations'").fetchone()
                self.annotations[origin] = json.loads(annotations[0]) if annotations else {}
            combined = sqlite3.connect(":memory:")
            combined.row_factory = sqlite3.Row
            stack.callback(combined.close)
            combined.execute("CREATE TABLE publication(kind TEXT,name TEXT,version INTEGER,parent TEXT,task INTEGER,content TEXT,PRIMARY KEY(kind,name,version))")
            found = False
            for origin, path in profiles.snapshots(self.root):
                db = readonly(path)
                stack.callback(db.close)
                if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='publication'").fetchone():
                    continue
                found = True
                self.research_stores[origin] = db
                self.research_cursors[origin] = db.execute("SELECT coalesce(max(rowid),0) FROM publication").fetchone()[0]
                for row in db.execute("SELECT rowid,* FROM publication ORDER BY rowid"):
                    values = tuple(row[key] for key in ("kind", "name", "version", "parent", "task", "content"))
                    old = combined.execute("SELECT * FROM publication WHERE kind=? AND name=? AND version=?", values[:3]).fetchone()
                    if old:
                        require(tuple(old) == values, f"独立研究版本冲突 {values[:3]}")
                        continue
                    combined.execute("INSERT INTO publication VALUES(?,?,?,?,?,?)", values)
                    ref = f"research:{row['name']}@{row['version']}"
                    self.research_positions[(row['kind'], ref)] = (origin, row['rowid'])
            if found:
                combined.commit()
                combined.execute("PRAGMA query_only=ON")
                self.research = combined
            self.stack = stack.pop_all()
        return self

    def __exit__(self, *args):
        self.stack.close()

    def since(self, origin):
        return -2**63 if origin == "base" else self.cut

    def owns(self, key):
        if self.partition is None:
            return True
        return self.partition["kind"] == "researcher" and profiles.owner(
            key, self.cfg["researchers"], self.input_owners) == self.partition["number"]

    def locate(self, key):
        origin, sep, local = key.partition(":")
        require(sep and origin in self.dbs and local, f"请使用确切来源前缀 {key}")
        return origin, local, self.dbs[origin]

    def source(self, key):
        return one(self.dbs["base"], """SELECT b.*,s.thread,s.kind FROM blocks b
                   JOIN sources s ON s.id=b.source WHERE b.id=?""", (key,))

    def thread(self, key):
        db = self.dbs["base"]
        rows = db.execute("""SELECT id, raw FROM sources WHERE thread=?
                             ORDER BY kind!='article', ordinal, id""", (key,))
        result = []
        for row in rows:
            raw = json.loads(row["raw"])
            raw["blocks"] = [dict(b) for b in db.execute(
                "SELECT * FROM blocks WHERE source=? ORDER BY field!='title',ordinal", (row["id"],))]
            result.append(raw)
        require(result, f"原串不存在 {key}")
        return result

    def semantic_keys(self):
        for origin, db in self.dbs.items():
            for seq, rid in db.execute("SELECT seq, record_id FROM semantic_records WHERE seq>? "
                                      "ORDER BY seq, record_id", (self.since(origin),)):
                yield f"{origin}:{seq}:{rid}"

    @cached_property
    def additional(self):
        """Rounds without new semantics can still carry new research and decisions.

        A consolidation round can touch dozens of unrelated reports. Split those
        rounds by evidence family, keeping claim revisions tied to their reports.
        """
        extra = {}
        for origin, db in self.dbs.items():
            rows = db.execute("""SELECT seq,kind,thread,handoff,changes FROM rounds r WHERE seq>? ORDER BY seq""",
                              (self.since(origin),))
            for seq, kind, thread, handoff, changes in rows:
                changes = json.loads(changes)
                mixed = bool(db.execute("SELECT 1 FROM semantic_records WHERE seq=? LIMIT 1", (seq,)).fetchone())
                covered_reports, covered_claims, covered_obs = set(), set(), set()
                if mixed:
                    for k, obj, v in db.execute("SELECT kind,target,version FROM semantic_links WHERE seq=?", (seq,)):
                        if k in VERSIONED:
                            key = self.version_ref(origin, k, obj, v, seq)
                            if k == "report":
                                covered_reports.add(key)
                            else:
                                covered_claims.add(key)
                                covered_reports.add(self.show("claim", key)["report"])
                    aliases = changes.get("aliases", {})
                    obs_ids = changes.get("observation_ids", [])
                    for audit in changes.get("promotion_audit", []):
                        for ref in audit.get("claim_refs", []):
                            obj = aliases.get(ref, ref)
                            found = db.execute("SELECT version FROM claims WHERE id=? AND seq=?", (obj, seq)).fetchone()
                            if found:
                                key = self.version_ref(origin, "claim", obj, found[0])
                                covered_claims.add(key)
                                covered_reports.add(self.show("claim", key)["report"])
                        for ref in audit.get("observation_refs", []):
                            if ref in changes.get("observation_refs", {}):
                                covered_obs.add(changes["observation_refs"][ref])
                        for i in audit.get("observation_indices", []):
                            if isinstance(i, int) and 0 <= i < len(obs_ids):
                                covered_obs.add(obs_ids[i])
                linked = {}
                for obj, ver in db.execute("SELECT id,version FROM reports WHERE seq=?", (seq,)):
                    if self.version_ref(origin, "report", obj, ver) not in covered_reports:
                        linked[(obj, ver)] = []
                changed = set(linked)
                for claim, cv, obj, ver in db.execute(
                        "SELECT id,version,report_id,report_version FROM claims WHERE seq=?", (seq,)):
                    if f"{origin}:{claim}@{cv}" not in covered_claims:
                        linked.setdefault((obj, ver), []).append(f"{origin}:{claim}@{cv}")
                observations = [f"{origin}:{r[0]}" for r in db.execute(
                    "SELECT id FROM observations WHERE seq=? ORDER BY id", (seq,)) if r[0] not in covered_obs]
                if not linked and not observations:
                    continue  # no independent delta in a duplicate-only round
                common = dict(round=f"{origin}:{seq}", kind=kind, handoff=json.loads(handoff))
                if thread:
                    key = f"extra:{origin}:{seq}"
                    reports = [self.version_ref(origin, "report", *pair) for pair in linked]
                    extra[key] = dict(common, ref=key, threads=[thread], reports=reports,
                                      changed_reports=[self.version_ref(origin, "report", *pair)
                                                       for pair in sorted(changed)],
                                      observations=observations,
                                      claims=[c for names in linked.values() for c in names])
                    continue
                for (obj, ver), claims in linked.items():
                    report = self.version_ref(origin, "report", obj, ver)
                    key = f"extra:{origin}:{seq}:{obj}@{ver}"
                    extra[key] = dict(common, ref=key, threads=self.report_threads(report),
                                      changed_reports=[report] if (obj, ver) in changed else [],
                                      reports=[report], claims=claims, observations=[])
                for obs in observations:
                    local = obs.split(":", 1)[1]
                    blocks = db.execute("SELECT block FROM evidence WHERE kind='observation' "
                                        "AND id=?", (local,))
                    threads = sorted({self.source(b[0])["thread"] for b in blocks})
                    key = f"extra:{origin}:{seq}:observation-{local}"
                    extra[key] = dict(common, ref=key, kind="observation", threads=threads,
                                      changed_reports=[], reports=[], claims=[], observations=[obs])
        return extra

    def report_threads(self, key):
        return sorted({b["thread"] for b in self.trace(key)["original_blocks"]})

    def material(self, key):
        if key.startswith("extra:"):
            require(key in self.additional, f"补充入口不存在 {key}")
            return self.additional[key]
        row = self.semantic(key)
        if not row["threads"]:
            reports = list(row["links"].get("report", []))
            reports.extend(self.show("claim", c)["report"] for c in row["links"].get("claim", []))
            row["threads"] = sorted({t for report in reports for t in self.report_threads(report)})
        return row

    def version_ref(self, origin, kind, obj, version, upto=None):
        # A lane's new claim may still point to a base report. Resolve its true owner.
        table = VERSIONED[kind]
        if ":" in obj:
            if "@" in obj:
                self.show(kind, obj)
                return obj
            require(version, f"跨库引用须精确到版本 {obj}")
            key = f"{obj}@{version}"
            self.show(kind, key)
            return key
        db = self.dbs[origin]
        if version:
            row = one(db, f"SELECT version,seq FROM {table} WHERE id=? AND version=?", (obj, version))
        else:
            row = one(db, f"SELECT version,seq FROM {table} WHERE id=? AND seq<=? "
                           "ORDER BY version DESC LIMIT 1", (obj, upto))
        owner = "base" if row["seq"] <= self.cut else origin
        return f"{owner}:{obj}@{row['version']}"

    def category_ref(self, origin, obj):
        row = one(self.dbs[origin], "SELECT seq FROM categories WHERE id=?", (obj,))
        owner = "base" if row["seq"] <= self.cut else origin
        return f"{owner}:{obj}"

    def semantic(self, key):
        origin, local, db = self.locate(key)
        seq, rid = local.split(":", 1)
        row = one(db, "SELECT * FROM semantic_records WHERE seq=? AND record_id=? AND seq>?",
                  (int(seq), rid, self.since(origin)))
        require(f"{origin}:{row['seq']}:{rid}" == key, f"语义编号不规范 {key}")
        row.update(ref=key, data=json.loads(row["data"]), links={}, threads=[])
        if local in self.annotations[origin]:
            row["index_annotation"] = self.annotations[origin][local]
        row["raw_links"] = []
        for k, obj, v in db.execute("SELECT kind,target,version FROM semantic_links "
                                    "WHERE seq=? AND record_id=? ORDER BY kind,target,version", (seq, rid)):
            row["raw_links"].append(dict(kind=k, target=obj, version=v))
            if k == "category":
                obj = self.category_ref(origin, obj)
            if k == "source":
                thread = self.source(obj)["thread"]
                if thread not in row["threads"]:
                    row["threads"].append(thread)
            elif k in VERSIONED:
                obj = self.version_ref(origin, k, obj, v, row["seq"])
            row["links"].setdefault(k, []).append(obj)
        row["round"] = f"{origin}:{seq}"
        return row

    def show(self, kind, key):
        if kind == "trial":
            stream, sep, number = key.rpartition(":")
            require(sep and number.isdigit(), "跨研究位实验使用 researcher-N:编号")
            origin = "research" if stream == "research" else "research/" + stream
            require(origin in self.research_stores, f"尚未取得实验来源 {stream}")
            if __package__:
                from . import experiments
            else:
                import experiments
            return dict(experiments.view(self.research_stores[origin], int(number)), ref=key)
        if kind in ("source", "thread", "semantic"):
            return getattr(self, kind)(key)
        if key.startswith("research:"):
            require(kind in VERSIONED and self.research is not None, f"研究台版本不存在 {key}")
            name, ver = split_version(key.split(":", 1)[1])
            row = one(self.research, "SELECT * FROM publication WHERE kind=? AND name=? AND version=?", (kind, name, ver))
            row.update(json.loads(row.pop("content")))
            row["ref"] = key
            row["id"] = name
            if kind == "report":
                row["blocks"] = list(dict.fromkeys(re.findall(r"\[src:([^\]\n]+)\]", row["body"])))
                row["dependencies"] = list(dict.fromkeys(re.findall(r"\[report:([^\]\n]+)\]", row["body"])))
                if row["parent"] and row["parent"] not in row["dependencies"]:
                    row["dependencies"].append(row["parent"])
            return row
        origin, local, db = self.locate(key)
        cut = self.since(origin)
        if kind in VERSIONED:
            obj, ver = split_version(local)
            table = VERSIONED[kind]
            row = one(db, f"SELECT * FROM {table} WHERE id=? AND version=? AND seq>?", (obj, ver, cut))
            if kind == "claim":
                row["report"] = self.version_ref(origin, "report", row["report_id"], row["report_version"])
                row["categories"] = [self.category_ref(origin, r[0]) for r in db.execute(
                    "SELECT category FROM claim_categories WHERE id=? AND version=?", (obj, ver))]
            else:
                row["dependencies"] = [self.version_ref(origin, "report", *r) for r in db.execute(
                    "SELECT dep_id,dep_version FROM report_dependencies WHERE id=? AND version=?", (obj, ver))]
                row["dependencies"].extend(re.findall(r"\[report:([^\]\n]+:[^\]\n]+)\]", row["body"]))
                row["dependencies"] = list(dict.fromkeys(row["dependencies"]))
                row["blocks"] = [r[0] for r in db.execute(
                    "SELECT block FROM evidence WHERE kind='report' AND id=? AND version=?", (obj, ver))]
        elif kind == "round":
            row = one(db, "SELECT seq,kind,thread,task,handoff,changes,artifacts FROM rounds "
                      "WHERE seq=? AND seq>?", (int(local), cut))
            for field in ("handoff", "changes", "artifacts"):
                row[field] = json.loads(row[field])
        elif kind == "category":
            row = one(db, "SELECT * FROM categories WHERE id=? AND seq>?", (local, cut))
            row["detail"] = json.loads(row["detail"])
        elif kind == "observation":
            row = one(db, "SELECT * FROM observations WHERE id=? AND seq>?", (int(local), cut))
            row["blocks"] = [r[0] for r in db.execute("SELECT block FROM evidence WHERE kind='observation' AND id=?", (local,))]
        else:
            raise ValueError(f"未知类型 {kind}")
        return dict(row, ref=key)

    @cached_property
    def version_graph(self):
        """Exact lineage: sequence numbers are local, not a global ranking."""
        graph = {kind: {} for kind in VERSIONED}
        for kind, table in VERSIONED.items():
            for origin, db in self.dbs.items():
                for obj, ver, seq in db.execute(f"SELECT id,version,seq FROM {table} WHERE seq>? ORDER BY version", (self.since(origin),)):
                    parent = None
                    if ver > 1:
                        prior = db.execute(f"SELECT seq FROM {table} WHERE id=? AND version=?", (obj, ver-1)).fetchone()
                        if prior:
                            owner = "base" if prior[0] <= self.cut else origin
                            parent = f"{owner}:{obj}@{ver-1}"
                    graph[kind][f"{origin}:{obj}@{ver}"] = parent
        if self.research is not None:
            for kind, name, version, parent in self.research.execute("SELECT kind,name,version,parent FROM publication"):
                graph[kind][f"research:{name}@{version}"] = parent
        return graph

    def lineage(self, kind, key):
        self.show(kind, key)
        graph = self.version_graph[kind]
        def root_of(ref):
            seen = set()
            while graph.get(ref) and ref not in seen:
                seen.add(ref)
                ref = graph[ref]
            return ref
        root = root_of(key)
        superseded = set(graph.values())
        return {"root": root, "versions": [{"ref": r, "parent": p, "current": r not in superseded}
                for r, p in graph.items() if root_of(r) == root]}

    def trace(self, key):
        pending, seen, blocks = [("report",key)], set(), set()
        while pending:
            kind, ref = pending.pop()
            if (kind,ref) in seen:
                continue
            seen.add((kind,ref))
            item = self.show(kind, ref)
            if kind == "claim":
                pending.append(("report",item["report"]))
            elif kind == "observation":
                blocks.update(item["blocks"])
            elif kind == "semantic":
                blocks.update(item["links"].get("source", []))
                for k in VERSIONED:
                    pending.extend((k, r) for r in item["links"].get(k, []))
            elif kind == "trial":
                pass
            else:
                blocks.update(item["blocks"])
                pending.extend(("report",r) for r in item["dependencies"])
                for k,r in re.findall(r"\[(claim|semantic|observation|trial):([^\]\n]+)\]",item["body"]):
                    if k == "trial" and r.isdigit():
                        r = "research:" + r
                    if ":" not in r and k == "claim":
                        local, ver = split_version(r)
                        r = self.version_ref(ref.split(":",1)[0], k, local, ver)
                    pending.append((k,r))
        return dict(report=key, dependencies_including_root=sorted(r for k,r in seen if k=="report"),
                    knowledge_refs=[dict(kind=k,ref=r) for k,r in sorted(seen) if k!="report"],
                    original_blocks=[self.source(b) for b in sorted(blocks)])

    def index(self, previous=None, limit=None, offset=0):
        """Compact references; complete texts remain available by exact ID."""
        cursor = dict(self.tips, **self.research_cursors)
        previous = previous or dict.fromkeys(self.tips, self.cut)
        previous = dict(previous)
        previous.setdefault("research", 0)
        updates = []
        for kind in VERSIONED:
            current = set(self.version_graph[kind]) - set(self.version_graph[kind].values())
            for ref in sorted(current):
                origin, local = ref.split(":", 1)
                obj, ver = split_version(local)
                if origin == "research":
                    row = self.research.execute("SELECT rowid,content FROM publication WHERE kind=? AND name=? AND version=?", (kind,obj,ver)).fetchone()
                    pos, content = row[0], json.loads(row[1])
                    title = content["title"]
                    origin, pos = self.research_positions[(kind, ref)]
                else:
                    pos, title = self.dbs[origin].execute(f"SELECT seq,title FROM {VERSIONED[kind]} WHERE id=? AND version=?", (obj,ver)).fetchone()
                if pos > previous.get(origin, 0):
                    updates.append(dict(kind=kind, ref=ref, title=title, position=pos))
        for origin, db in self.dbs.items():
            floor=max(self.since(origin), previous.get(origin,self.cut))
            for seq,rid,text in db.execute("SELECT seq,record_id,text FROM semantic_records WHERE seq>?", (floor,)):
                updates.append(dict(kind="semantic",ref=f"{origin}:{seq}:{rid}",title=text[:100],position=seq))
            for seq,oid,text in db.execute("SELECT seq,id,text FROM observations WHERE seq>?",(floor,)):
                updates.append(dict(kind="observation",ref=f"{origin}:{oid}",title=text[:100],position=seq))
        # Interleave source-local recency queues; no fictitious cross-lane K ordering.
        groups={}
        for item in sorted(updates,key=lambda i:(-i["position"],i["kind"],i["ref"])):
            groups.setdefault(item["ref"].split(":",1)[0],[]).append(item)
        updates=[items[i] for i in range(max(map(len,groups.values()),default=0)) for _,items in sorted(groups.items()) if i<len(items)]
        return dict(cursor=cursor, updates=updates[offset:] if limit is None else updates[offset:offset+limit],
                    total_updates=len(updates), offset=offset, next_offset=offset+limit if limit is not None and offset+limit<len(updates) else None,
                    lookup="catalog index --offset N；catalog search claim/report 关键词；catalog lineage claim/report 精确版本")

    def search(self, scope, term="", offset=0, limit=20, origin=None, history=False):
        require(scope in SCOPES and offset >= 0 and limit > 0, "请检查范围、页首和条数")
        require(origin is None or origin in self.dbs or origin == "research", f"未知来源 {origin}")
        hits = []
        superseded = set(self.version_graph[scope].values()) if scope in VERSIONED and not history else set()
        # Only search columns defined here. User input is bound as a literal substring.
        columns = {
            "semantic": ("semantic_records", "seq||':'||record_id", "kind||' '||text||' '||data"),
            "claim": ("claims", "id||'@'||version", "title||' '||summary"),
            "report": ("reports", "id||'@'||version", "title||' '||body"),
            "observation": ("observations", "id", "text"),
            "category": ("categories", "id", "detail"),
            "round": ("rounds", "seq", "task||' '||handoff"),
        }
        for name, db in self.dbs.items():
            if origin and name != origin:
                continue
            if scope in ("source", "author"):
                if name != "base":
                    continue
                if scope == "source":
                    sql = """SELECT b.id,s.thread,b.text FROM blocks b JOIN sources s ON s.id=b.source
                             WHERE instr(b.text,?) OR instr(b.id,?) ORDER BY s.ordinal,b.id"""
                    rows = db.execute(sql, (term, term))
                else:
                    require(term, "须提供作者标识")
                    rows = db.execute("SELECT id,thread,raw FROM sources WHERE instr(raw,?) "
                                      "ORDER BY ordinal,id", (term,))
            else:
                table, obj, body = columns[scope]
                if scope == "semantic":
                    body += ("||' '||coalesce((SELECT group_concat(target,' ') FROM semantic_links l "
                             "WHERE l.seq=semantic_records.seq AND l.record_id=semantic_records.record_id),'')")
                sql = f"""SELECT {obj},seq,{body} FROM {table}
                          WHERE seq>? AND (instr({obj},?) OR instr({body},?)) ORDER BY seq,1"""
                rows = db.execute(sql, (self.since(name), term, term))
            for key, pos, body in rows:
                if scope == "author":
                    raw = json.loads(body)
                    meta = raw.get("meta") or {}
                    if isinstance(meta, str):
                        meta = json.loads(meta)
                    if not meta or meta.get("author_key_hash") != term:
                        continue
                    body = raw.get("title") or raw.get("text") or ""
                start = max(0, body.find(term) - 60)
                ref = key if scope in ("source", "author") else f"{name}:{key}"
                if ref in superseded:
                    continue
                hits.append({"ref": ref, "thread" if scope in ("source", "author") else "seq": pos,
                             "excerpt": body[start:start + 210]})
        if scope in VERSIONED and self.research is not None and origin in (None,"research"):
            for row in self.research.execute("SELECT rowid,* FROM publication WHERE kind=?", (scope,)):
                ref = f"research:{row['name']}@{row['version']}"
                content = json.loads(row["content"])
                body = content["title"] + " " + content.get("body", content.get("summary", ""))
                if ref not in superseded and (term in ref or term in body):
                    start = max(0, body.find(term)-60)
                    hits.append(dict(ref=ref, publication=row["rowid"], excerpt=body[start:start+210]))
        if scope in VERSIONED:
            # Exact textual matches in the title/ID are useful; do not compare local K numbers across lanes.
            hits.sort(key=lambda x: (term not in x["ref"] and term not in x["excerpt"],
                                    x["ref"].startswith("base:"), x["ref"]))
        return hits[offset:offset+limit]


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--root", type=Path, default=ROOT)
    sub = cli.add_subparsers(dest="op", required=True)
    search = sub.add_parser("search")
    search.add_argument("scope", choices=SCOPES)
    search.add_argument("term", nargs="?", default="")
    search.add_argument("--origin")
    search.add_argument("--history", action="store_true")
    search.add_argument("--offset", type=int, default=0)
    search.add_argument("--limit", type=int, default=20)
    show = sub.add_parser("show")
    show.add_argument("scope", choices=tuple(s for s in SCOPES if s != "author") + ("thread", "trial"))
    show.add_argument("key")
    lineage = sub.add_parser("lineage")
    lineage.add_argument("scope", choices=tuple(VERSIONED))
    lineage.add_argument("key")
    trace = sub.add_parser("trace")
    trace.add_argument("key")
    index = sub.add_parser("index")
    index.add_argument("--limit",type=int,default=60)
    index.add_argument("--offset",type=int,default=0)
    a = cli.parse_args(argv)
    try:
        with Catalog(a.root) as cat:
            if a.op == "search":
                result = cat.search(a.scope, a.term, a.offset, a.limit, a.origin, a.history)
            elif a.op == "lineage":
                result = cat.lineage(a.scope, a.key)
            elif a.op == "trace":
                result = cat.trace(a.key)
            elif a.op == "index":
                result = cat.index(limit=a.limit,offset=a.offset)
            else:
                result = cat.show(a.scope, a.key)
            print(json.dumps(result, ensure_ascii=False, indent=2))
    except (ValueError, OSError, sqlite3.Error) as exc:
        cli.error(str(exc))


if __name__ == "__main__":
    main()
