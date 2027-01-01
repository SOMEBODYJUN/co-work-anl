#!/usr/bin/env python3
"""SQLite knowledge storage, retrieval, round preparation and Markdown export."""
import argparse, hashlib, json, re, sqlite3, sys, tempfile, zipfile, os, datetime
from pathlib import Path
from collections import defaultdict

SCHEMA_VERSION=2

def dump(o):
    return json.dumps(o, ensure_ascii=False, indent=2)
def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))
def save(p,o):
    Path(p).write_text(dump(o)+"\n", encoding="utf-8")
def sha(b):
    return hashlib.sha256(b).hexdigest()
def require(ok, message):
    if not ok: raise ValueError(message)

def records(c,q,a=()):
    return [dict(r) for r in c.execute(q,a)]
def connect(db, write=False):
    p=Path(db).resolve()
    require(p.is_file(), "Database not found; run init first")
    c=sqlite3.connect(p.as_uri()+("?mode=rw" if write else "?mode=ro"),uri=True,timeout=30)
    c.row_factory=sqlite3.Row
    c.execute("PRAGMA foreign_keys=ON")
    if write:
        try:migrate(c)
        except Exception:c.close();raise
    return c
def meta(c,k):
    r=c.execute("SELECT value FROM meta WHERE key=?",(k,)).fetchone()
    return json.loads(r[0]) if r else None

def has_table(c,name):
    return c.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?",(name,)).fetchone() is not None

def migrate(c):
    """Add derived indexes to older databases without rewriting archival JSON."""
    current=c.execute("PRAGMA user_version").fetchone()[0]
    require(current<=SCHEMA_VERSION,"Database schema is newer than this tool")
    if current==SCHEMA_VERSION:return
    with c:
        c.execute("BEGIN IMMEDIATE")
        # Another writer may have completed the migration while this one waited.
        if c.execute("PRAGMA user_version").fetchone()[0]==SCHEMA_VERSION:return
        c.execute("CREATE TABLE IF NOT EXISTS semantic_records(seq INTEGER NOT NULL REFERENCES rounds(seq),record_id TEXT NOT NULL,kind TEXT NOT NULL,text TEXT NOT NULL,data TEXT NOT NULL,PRIMARY KEY(seq,record_id))")
        c.execute("CREATE INDEX IF NOT EXISTS semantic_kind ON semantic_records(kind)")
        c.execute("CREATE TABLE IF NOT EXISTS semantic_links(seq INTEGER NOT NULL,record_id TEXT NOT NULL,kind TEXT NOT NULL,target TEXT NOT NULL,version INTEGER NOT NULL DEFAULT 0,PRIMARY KEY(seq,record_id,kind,target,version),FOREIGN KEY(seq,record_id) REFERENCES semantic_records(seq,record_id))")
        c.execute("CREATE INDEX IF NOT EXISTS semantic_target ON semantic_links(kind,target,version)")
        c.execute("CREATE INDEX IF NOT EXISTS claim_category ON claim_categories(category,id,version)")
        c.execute("CREATE INDEX IF NOT EXISTS observation_category ON observation_categories(category,observation)")
        c.execute("CREATE INDEX IF NOT EXISTS evidence_block ON evidence(block,kind,id,version)")
        for x in records(c,"SELECT * FROM semantic_records ORDER BY seq,record_id"):
            aliases=round_aliases(c,x["seq"])
            links=semantic_references(c,x["seq"],x["text"],json.loads(x["data"]),aliases,strict=False)
            write_semantic_links(c,x["seq"],x["record_id"],links)
        c.execute(f"PRAGMA user_version={SCHEMA_VERSION}")


def chunks(t):
    # Natural paragraphs first; long unbroken scraped paragraphs split at sentence boundaries.
    # Byte-for-byte original string reconstruction, no model-supplied offsets.
    result=[]; start=0
    for m in re.finditer(r"(?:\r?\n[ \t]*){2,}|$",t):
        end=m.end()
        if end==start:continue
        while end-start>900:
            choices=list(re.finditer(r"[。！？!?；;\n]",t[start+300:start+900]))
            cut=start+300+choices[-1].end() if choices else start+900
            result.append((start,cut,t[start:cut]));start=cut
        if end>start:result.append((start,end,t[start:end]));start=end
    return result
def read_inputs(repo,snapshot):
    if repo:
        return (lambda x:(Path(repo)/x).read_bytes()),str(Path(repo).resolve()),None
    z=zipfile.ZipFile(snapshot)
    tail="data/sources/articles.jsonl"
    found=[n for n in z.namelist() if n.endswith(tail)]
    require(len(found)==1,"Cannot identify unique corpus in archive")
    prefix=found[0][:-len(tail)]
    return (lambda x:z.read(prefix+x)),Path(snapshot).name,z
def init(db,repo,snapshot):
    db=Path(db).resolve()
    require(not db.exists(),"Refuse to overwrite existing database")
    db.parent.mkdir(parents=True,exist_ok=True)
    loader,origin,z=read_inputs(repo,snapshot)
    fd,tmp=tempfile.mkstemp(prefix="pilot_init_",dir=db.parent);os.close(fd)
    c=sqlite3.connect(tmp)
    try:
        c.executescript(Path(__file__).with_name("schema.sql").read_text())
        hashes={};missing=[];order=0
        with c:
            for filename,kind in (("articles","article"),("comments","comment")):
                path=f"data/sources/{filename}.jsonl"
                raw=loader(path);hashes[path]=sha(raw)
                for line in raw.splitlines():
                    if not line.strip(): continue
                    s=json.loads(line);order+=1
                    sid=s["source_id"]
                    require(s["kind"]==kind,"Source kind mismatch: "+sid)
                    c.execute("INSERT INTO sources VALUES(?,?,?,?,?)",(sid,s["thread_id"],kind,order,json.dumps(s,ensure_ascii=False)))
                    for field in ("title","text"):
                        t=s[field]
                        require(isinstance(t,str),"Missing text: "+sid)
                        for i,(a,b,v) in enumerate(chunks(t),1):
                            c.execute("INSERT INTO blocks VALUES(?,?,?,?,?,?,?)",(f"{sid}#{field}:{i:04d}",sid,field,i,a,b,v))
            require(not c.execute("SELECT 1 FROM sources s WHERE NOT EXISTS(SELECT 1 FROM sources a WHERE a.id=s.thread AND a.kind='article') LIMIT 1").fetchone(),"Orphan comment/thread")
            for path,label in (("research/next_stage/A01/claims.jsonl","A01"),("research/A/v5_p2/research/mechanism_cards.jsonl","MC")):
                try: raw=loader(path)
                except (KeyError,FileNotFoundError): missing.append(path);continue
                hashes[path]=sha(raw)
                for i,line in enumerate(raw.splitlines(),1):
                    if not line.strip():continue
                    r=json.loads(line)
                    key=r.get("claim_id",r.get("id",i))
                    c.execute("INSERT INTO legacy VALUES(?,?,?)",(f"{label}:{key}:{i}",path,json.dumps(r,ensure_ascii=False)))
            c.executemany("INSERT INTO meta VALUES(?,?)",[(k,json.dumps(v,ensure_ascii=False)) for k,v in {"origin":origin,"input_hashes":hashes,"missing_legacy_files":missing}.items()])
        c.row_factory=sqlite3.Row
        with c: seed_legacy(c)
        c.close()
        os.link(tmp,db)
    finally:
        c.close()
        Path(tmp).unlink(missing_ok=True)
        if z:z.close()
    with connect(db) as c:return status(c)
def get_thread(c,tid):
    rows=records(c,"SELECT * FROM sources WHERE thread=? ORDER BY ordinal",(tid,))
    require(rows,"Unknown thread: "+tid)
    return [{"source":json.loads(r["raw"]),"blocks":records(c,"SELECT * FROM blocks WHERE source=? ORDER BY CASE field WHEN 'title' THEN 0 ELSE 1 END,ordinal",(r["id"],))} for r in rows]
def sample_stats(c):
    # Real source-file sizes and comment counts; no semantic topic assumptions.
    items={}
    for r in records(c,"SELECT thread,kind,raw FROM sources ORDER BY ordinal"):
        s=json.loads(r["raw"])
        v=items.setdefault(r["thread"],{"id":r["thread"],"article_chars":0,"comment_chars":0,"comments":0})
        if r["kind"]=="article":
            v["article_chars"]=len(s["title"])+len(s["text"])
        else:
            v["comments"]+=1;v["comment_chars"]+=len(s["text"])+len(s["title"])
    return items
def pick(items,n):
    platforms=defaultdict(lambda:defaultdict(list))
    for r in items.values():
        size=r["article_chars"]
        group=(0 if size<600 else 1 if size<2500 else 2,0 if not r["comments"] else 1 if r["comments"]<8 else 2)
        platforms[r["id"].split("-")[0]][group].append(r)
    # Sample different platforms and contrasting material shapes, not just the first
    # alphabetically ordered strata. Include long and comment-rich cases early.
    priority=[(2,2),(0,0),(1,1),(2,0),(0,2),(1,0),(2,1),(0,1),(1,2)]
    orders={}
    for platform,groups in platforms.items():
        for g in groups.values():
            g.sort(key=lambda r:(r["article_chars"]+r["comment_chars"],r["id"]))
        order=[]
        cycle=0
        while any(groups.values()):
            for key in priority:
                g=groups.get(key,[])
                if not g:continue
                if cycle==0 and key in ((2,2),(2,0),(0,2)):
                    idx=-1  # stress cases with long material or rich comments
                elif cycle%3==1:
                    idx=0
                else:
                    idx=len(g)//2
                order.append(g.pop(idx)["id"])
            cycle+=1
        orders[platform]=order
    chosen=[]
    while len(chosen)<min(n,len(items)):
        for platform in sorted(orders):
            if orders[platform]:
                chosen.append(orders[platform].pop(0))
            if len(chosen)>=min(n,len(items)):break
    return chosen

SRC=re.compile(r"\[src:([^\]\s]+)\]")
REP=re.compile(r"\[report:([^\]@\s]+)@(\d+)\]")
SRC_TOKEN=re.compile(r"\[src:([^\]]*)\]")
REP_TOKEN=re.compile(r"\[report:([^\]]*)\]")
LOCAL_REF=re.compile(r"@[\w.-]+\Z")
def one(c,q,a=()):
    row=c.execute(q,a).fetchone()
    return dict(row) if row is not None else None
def latest(c):
    return c.execute("SELECT coalesce(max(seq),-1) FROM rounds").fetchone()[0]
def head(c,table,id):
    return one(c,f"SELECT * FROM current_{table} WHERE id=?",(id,))
def workspace_for(path):
    for parent in Path(path).resolve().parents:
        if (parent / "workspace.json").is_file() and (parent / "research/catalog.py").is_file():
            return parent
    return None

def common_catalog(path):
    root=workspace_for(path)
    require(root is not None,"Cross-origin reference requires a prepared formal workspace")
    if str(root) not in sys.path:sys.path.insert(0,str(root))
    from research.catalog import Catalog
    return Catalog(root)

def db_path(c):
    return c.execute("PRAGMA database_list").fetchone()[2]

def qualified_ref(c,table,ref):
    row=version(c,table,ref)
    if ":" in ref:return ref
    assignment=meta(c,"lane_assignment")
    if not assignment:return "base:"+row["id"]+"@"+str(row["version"])
    owner="base" if row["seq"]<=assignment["base_seq"] else assignment["id"]
    return f"{owner}:{row['id']}@{row['version']}"

def external_version(c,table,ref):
    require("@" in ref,"Cross-origin reference needs an exact version: "+ref)
    origin,local=ref.split(":",1)
    assignment=meta(c,"lane_assignment") or {}
    if origin==assignment.get("id"):
        row=version(c,table,local)
        require(row["seq"]>assignment["base_seq"],"Use base: for shared historical versions")
        return dict(row,ref=ref)
    if origin=="base":
        row=version(c,table,local)
        require(not assignment or row["seq"]<=assignment["base_seq"],"Not a baseline version: "+ref)
        return dict(row,ref=ref)
    with common_catalog(db_path(c)) as cat:
        return cat.show(table[:-1],ref)

def version(c,table,ref):
    require(table in ("reports","claims"),"Unsupported versioned table")
    require(isinstance(ref,str) and ref,"Reference must be a non-empty string")
    if ":" in ref:return external_version(c,table,ref)
    if "@" in ref:
        key,v=ref.rsplit("@",1)
        require(key and v.isdigit() and int(v)>0,"Invalid versioned reference: "+ref)
        row=one(c,f"SELECT * FROM {table} WHERE id=? AND version=?",(key,int(v)))
    else: row=head(c,table,ref)
    require(row,"Unknown "+table+" reference: "+ref)
    return row
def evidence(c,kind,id,v,text):
    for block in dict.fromkeys(SRC_TOKEN.findall(text)):
        require(SRC.fullmatch("[src:"+block+"]"),"Invalid source citation: "+block)
        require(one(c,"SELECT id FROM blocks WHERE id=?",(block,)),"Unknown source block: "+block)
        c.execute("INSERT OR IGNORE INTO evidence VALUES(?,?,?,?)",(kind,str(id),v,block))
def dependencies(c,id,v,body):
    for ref in dict.fromkeys(REP_TOKEN.findall(body)):
        require(REP.fullmatch("[report:"+ref+"]"),"Report citation needs an exact ID@version: "+ref)
        dep=version(c,"reports",ref)
        if ":" in ref:
            # Body retains the exact source-qualified link; index it separately from local FK dependencies.
            c.execute("CREATE TABLE IF NOT EXISTS external_dependencies(id TEXT NOT NULL,version INTEGER NOT NULL,kind TEXT NOT NULL,ref TEXT NOT NULL,PRIMARY KEY(id,version,kind,ref),FOREIGN KEY(id,version) REFERENCES reports(id,version))")
            c.execute("INSERT OR IGNORE INTO external_dependencies VALUES(?,?,?,?)",(id,v,"report",ref))
        else:
            c.execute("INSERT OR IGNORE INTO report_dependencies VALUES(?,?,?,?)",(id,v,dep["id"],dep["version"]))
    for kind,ref in re.findall(r"\[(claim|semantic|observation):([^\]\n]+)\]",body):
        if kind=="claim":
            require("@" in ref,"Claim citation needs exact version")
            version(c,"claims",ref)
        else:
            with common_catalog(db_path(c)) as cat:cat.show(kind,ref)
        c.execute("CREATE TABLE IF NOT EXISTS external_dependencies(id TEXT NOT NULL,version INTEGER NOT NULL,kind TEXT NOT NULL,ref TEXT NOT NULL,PRIMARY KEY(id,version,kind,ref),FOREIGN KEY(id,version) REFERENCES reports(id,version))")
        stored_ref=qualified_ref(c,"claims",ref) if kind=="claim" and ":" not in ref else ref
        c.execute("INSERT OR IGNORE INTO external_dependencies VALUES(?,?,?,?)",(id,v,kind,stored_ref))
def resolve_report_citations(text,aliases,report_ids):
    def replace(m):
        ref=m[1]
        if ref.startswith("@"):
            target=resolve(ref,aliases)
            require(target in report_ids,"Unknown local report reference: "+ref)
            return f"[report:{target}@1]"
        require(REP.fullmatch(m[0]),"Report citation needs an exact ID@version: "+ref)
        return m[0]
    return REP_TOKEN.sub(replace,text)
def old_evidence(c,row):
    anchors=list(row.get("evidence",[]) or [])
    for member in row.get("members",[]) or []:anchors.extend(member.get("evidence",[]) or [])
    refs=[];unresolved=[]
    for a in anchors:
        if not isinstance(a,dict):unresolved.append(a);continue
        sid=a.get("source_id");field=a.get("field","text");start=a.get("start");end=a.get("end");quote=a.get("quote")
        src=one(c,"SELECT raw FROM sources WHERE id=?",(sid,))
        if not src or not isinstance(start,int) or not isinstance(end,int) or not (0<=start<end):
            unresolved.append(a);continue
        t=json.loads(src["raw"]).get(field,"")
        if end>len(t) or (quote is not None and t[start:end]!=quote):
            unresolved.append(a);continue
        ids=[x["id"] for x in records(c,"SELECT id FROM blocks WHERE source=? AND field=? AND start<? AND end>? ORDER BY ordinal",(sid,field,end,start))]
        refs.extend(ids)
    return list(dict.fromkeys(refs)),unresolved
def seed_legacy(c):
    # Preserve original identifiers and historical versions.
    # Render inherited research records as readable archival reports.
    for rec in records(c,"SELECT * FROM legacy ORDER BY rowid"):
        x=json.loads(rec["raw"])
        if "claim_id" in x:
            cid=x["claim_id"]
            # Legacy labels include "first" and "reader.2"; keep them inside the original record.
            # Numeric storage order follows the historical file's version chain.
            prev=head(c,"claims",cid);v=prev["version"]+1 if prev else 1
            title=x.get("title",cid);summary=x.get("statement",title)
        elif x.get("id") and x.get("claim"):
            cid="LEGACY-"+x["id"];v=int(x.get("revision",1));title=x.get("title",cid);summary=x["claim"]
        else:continue
        rid="LEG-"+cid
        refs,missing=old_evidence(c,x)
        body=f"# {title}\n\n历史 A 原件的归档呈现（非本轮新论文）。\n\n{summary}\n\n"+ " ".join(f"[src:{a}]" for a in refs)
        body+="\n\n## 原始研究记录\n\n```json\n"+dump(x)+"\n```\n"
        if missing:body+="\n存在未自动匹配的旧锚点；原始记录保留，研究时回原文核对。\n"
        c.execute("INSERT INTO reports VALUES(?,?,?,?,?)",(rid,v,title,body,-1))
        c.execute("INSERT INTO claims VALUES(?,?,?,?,?,?,?)",(cid,v,title,summary,rid,v,-1))
        evidence(c,"report",rid,v, " ".join(f"[src:{a}]" for a in refs))
    c.execute("INSERT INTO meta VALUES(?,?)",("seed_description",json.dumps("Legacy A01 and mechanism cards; original source records retained")))
    mapping=Path(__file__).resolve().parent/"foundation_audit/legacy_claim_categories.json"
    if mapping.is_file():
        c.execute("INSERT OR REPLACE INTO meta VALUES(?,?)",("legacy_claim_category_map",mapping.read_text(encoding="utf-8")))

def apply_legacy_category_map(c):
    """Apply the reviewed legacy Claim→category map after categories exist.

    Legacy records predate the category table, so the mapping is staged in
    meta during init and applied immediately after K0 categories are created.
    It is idempotent and never invents a category or Claim.
    """
    raw=meta(c,"legacy_claim_category_map")
    if not raw:return
    mapping=json.loads(raw) if isinstance(raw,str) else raw
    require(isinstance(mapping,dict),"Legacy Claim category map must be an object")
    known={x["id"] for x in records(c,"SELECT DISTINCT id FROM claims")}
    if not known:
        return
    for cid,cats in mapping.items():
        if cid not in known:
            continue
        require(isinstance(cats,list),"Legacy category map categories must be arrays")
        current=head(c,"claims",cid)
        for cat in cats:
            require(one(c,"SELECT id FROM categories WHERE id=?",(cat,)),"Legacy category map references unknown category: "+cat)
            c.execute("INSERT OR IGNORE INTO claim_categories VALUES(?,?,?)",(cid,current["version"],cat))
def categories(c):
    return [dict(id=x["id"],**json.loads(x["detail"])) for x in records(c,"SELECT * FROM categories ORDER BY id")]
def category_index(c):
    """Return stable routing fields while keeping full category prose on demand."""
    result=[]
    for item in categories(c):
        result.append({k:item.get(k) for k in
                       ("id","name","definition","primary_question","parent","keywords")
                       if item.get(k) is not None})
    return result
def corpus_revisits(c):
    """Keep the original re-reading order, including a priority verification."""
    plan=meta(c,"reading_plan") or {}
    anchor=plan.get("after",0)
    queue=[]
    if "first" in plan:
        queue=records(c,"""SELECT a.seq,a.thread FROM rounds a
            WHERE a.kind='article' AND a.seq BETWEEN ? AND ?
            AND NOT EXISTS(SELECT 1 FROM rounds r WHERE r.kind='revisit'
                AND r.seq>? AND r.thread=a.thread) ORDER BY a.seq""",
            (plan["first"],plan["last"],anchor))
        # An explicitly selected verification article is read once. After that,
        # resume chronological reading, excluding every already completed thread.
        if plan.get("priority") is not None:
            queue.sort(key=lambda x:x["seq"]!=plan["priority"])
    return queue

def lane_remaining(c,lane):
    """A lane consumes a prefix of its frozen work list. Syntheses don't count."""
    items=lane["items"]
    read=records(c,"""SELECT kind,thread FROM rounds
        WHERE seq>? AND kind IN ('article','revisit') ORDER BY seq""",(lane["base_seq"],))
    require(len(read)<=len(items) and all((row["kind"],row["thread"])==(item["kind"],item["thread"])
            for row,item in zip(read,items)),"Committed work does not match the lane assignment")
    return items[len(read):]

def reading_progress(c):
    """Re-read an ordered range without consuming articles or counting the same source twice."""
    lane=meta(c,"lane_assignment")
    if lane is None:
        anchor=(meta(c,"reading_plan") or {}).get("after",0)
        units=one(c,"SELECT count(*) AS n FROM rounds WHERE seq>? AND kind IN ('article','revisit')",(anchor,))["n"]
        queue=corpus_revisits(c)
    else:
        anchor=lane["base_seq"]
        remaining=lane_remaining(c,lane)
        units=len(lane["items"])-len(remaining)
        queue=[{"seq":x["revisit_of"],"thread":x["thread"]} for x in remaining if x["kind"]=="revisit"]
    interval=3 if lane is not None else 10
    return {"after":anchor,"units":units,"next_revisit":queue[0] if queue else None,
            "remaining_revisits":len(queue),"refresh_due":bool(units and units%interval==0),
            "next_refresh_in":interval-units%interval}

def status(c):
    return {"source_counts":records(c,"SELECT kind,count(*) AS n FROM sources GROUP BY kind"),
        "blocks":c.execute("SELECT count(*) FROM blocks").fetchone()[0],
        "legacy_records":c.execute("SELECT count(*) FROM legacy").fetchone()[0],
        "semantic_records":c.execute("SELECT count(*) FROM semantic_records").fetchone()[0] if has_table(c,"semantic_records") else 0,
        "semantic_open":c.execute("SELECT count(*) FROM semantic_records WHERE json_extract(data,'$.status')='open'").fetchone()[0] if has_table(c,"semantic_records") else 0,
        "semantic_after_pilot":c.execute("SELECT count(*) FROM semantic_records WHERE seq>0").fetchone()[0] if has_table(c,"semantic_records") else 0,
        "schema_version":c.execute("PRAGMA user_version").fetchone()[0],
        "categories":c.execute("SELECT count(*) FROM categories").fetchone()[0],
        "current_claims":c.execute("SELECT count(*) FROM current_claims").fetchone()[0],
        "claim_rows":c.execute("SELECT count(*) FROM claims").fetchone()[0],
        "distinct_claims":c.execute("SELECT count(DISTINCT id) FROM claims").fetchone()[0],
        "claim_category_links":c.execute("SELECT count(*) FROM claim_categories").fetchone()[0],
        "report_rows":c.execute("SELECT count(*) FROM reports").fetchone()[0],
        "distinct_reports":c.execute("SELECT count(DISTINCT id) FROM reports").fetchone()[0],
        # Compatibility alias. This is explicitly a row count.
        "report_versions":c.execute("SELECT count(*) FROM reports").fetchone()[0],
        "observations":c.execute("SELECT count(*) FROM observations").fetchone()[0],
        "relations":c.execute("SELECT count(*) FROM relations").fetchone()[0],
        "claim_promotion_seq":meta(c,"claim_promotion_seq"),
        "last_round":latest(c),
        "reading_progress":reading_progress(c),
        "coverage":article_coverage(c),
        **({"corpus_coverage":dict(corpus_coverage(c),scope="corpus")} if meta(c,"lane_assignment") is not None else {}),
        "completed_articles":c.execute("SELECT count(*) FROM rounds WHERE kind='article'").fetchone()[0],
        "origin":meta(c,"origin"),"missing_legacy_files":meta(c,"missing_legacy_files")}
def thread_markdown(tid,parts):
    """Render each original block once, retaining all non-text source metadata."""
    lines=[f"# Thread {tid}\n"]
    for p in parts:
        s=p["source"]
        md={k:v for k,v in s.items() if k not in ("title","text")}
        lines.append("\n## "+s["source_id"]+"\n\nMetadata: "+json.dumps(md,ensure_ascii=False)+"\n")
        for b in p["blocks"]:lines.append(f"\n[{b['id']}]\n{b['text']}\n")
    return "".join(lines)
def write_thread(c,tid,folder):
    parts=get_thread(c,tid)
    folder.mkdir(parents=True,exist_ok=True)
    save(folder/"thread.json",{"thread":tid,"parts":parts})
    (folder/"thread.md").write_text(thread_markdown(tid,parts),encoding="utf-8")
    return {"parts":len(parts),"blocks":sum(len(p["blocks"]) for p in parts)}
def merge_pilot_categories(snapshot,changes):
    """Carry reviewed pilot definitions forward with shallow patches by alias."""
    merged={}
    for entries,label in ((snapshot,"Previous category snapshot"),(changes,"Previous category changes")):
        require(isinstance(entries,list),label+" must be an array")
        seen=set()
        for patch in entries:
            require(isinstance(patch,dict),label+" must contain objects")
            ref=patch.get("ref")
            require(isinstance(ref,str) and LOCAL_REF.fullmatch(ref),"Pilot category needs an @alias ref")
            require(ref not in seen,"Repeated pilot category reference: "+ref);seen.add(ref)
            category=dict(merged.get(ref,{}));category.update(patch)
            require(isinstance(category.get("name"),str) and category["name"].strip(),"New pilot category needs a name: "+ref)
            require(isinstance(category.get("definition"),str) and category["definition"].strip(),"New pilot category needs a definition: "+ref)
            merged[ref]=category
    return list(merged.values())

def pilot_carryover(previous_run,out):
    previous=Path(previous_run).resolve()
    require(previous.is_dir(),"Previous pilot run directory not found")
    decision=load(previous/artifact_name(previous,"decision.json"))
    require(isinstance(decision,dict),"Previous decision.json must contain an object")
    snapshot_path=previous/"input/categories.json"
    snapshot=load(previous/artifact_name(previous,"input/categories.json")) if snapshot_path.is_file() else []
    categories=merge_pilot_categories(snapshot,decision.get("categories",[]))
    files={}
    for name in ("research.md","review.md","decision.json","experience.md"):
        if (previous/name).is_file():
            files[name]=(previous/artifact_name(previous,name)).read_bytes()
    previous_input_path=previous/"input.json"
    previous_input=load(previous/artifact_name(previous,"input.json")) if previous_input_path.is_file() else {}
    require(isinstance(previous_input,dict),"Previous input.json must contain an object")
    thread_ids=[x["id"] for x in previous_input.get("threads",[]) if isinstance(x,dict) and isinstance(x.get("id"),str)]
    task=previous_input.get("task") or previous_input.get("thread") or ", ".join(thread_ids) or previous.name
    control={"kind":"pilot","task":task,"handoff":decision.get("handoff",decision.get("notes","")),
             "previous_run":os.path.relpath(previous,Path(out).resolve()),
             "categories":"input/categories.json",
             "previous":{Path(name).stem:"input/previous/"+name for name in files},
             "semantic_records":{"file":"input/previous/decision.json","field":"semantic_records"}}
    return categories,files,control

def prepare_pilot(c,n,out,includes,prior=None,previous_run=None):
    out=Path(out);require(not out.exists(),"Choose a new output directory")
    require(latest(c)==-1,"Initial dictionary has already been committed")
    require(n>=0,"Sample size must be non-negative")
    stats=sample_stats(c)
    ids=[x["id"] for x in load(prior)["threads"]] if prior else pick(stats,n)
    for t in includes:
        require(t in stats,"Unknown thread "+t)
        if t not in ids:ids.append(t)
    require(ids,"Select at least one thread with --n or --include")
    require(all(t in stats for t in ids),"Prior plan contains an unknown thread")
    ids=list(dict.fromkeys(ids))
    category_snapshot,previous_files,previous_control=pilot_carryover(previous_run,out) if previous_run is not None else ([],{},None)
    (out/"input").mkdir(parents=True)
    manifest={"kind":"pilot","base":-1,"threads":[]}
    for i,t in enumerate(ids,1):
        d=out/"input"/f"{i:03d}"
        counts=write_thread(c,t,d)
        manifest["threads"].append(dict(stats[t],path=str(d.relative_to(out)),**counts))
    save(out/"input.json",manifest)
    save(out/"input"/"manifest.json",manifest)
    save(out/"input"/"categories.json",category_snapshot)
    save(out/"input"/"categories_index.json",[
        {k:item.get(k) for k in ("id","name","definition","primary_question","parent","keywords")
         if item.get(k) is not None} for item in category_snapshot])
    save(out/"input"/"claims.json",records(c,"SELECT id,version,title,summary,report_id,report_version FROM current_claims ORDER BY id"))
    if previous_control is not None:
        (out/"input"/"previous").mkdir()
        for name,body in previous_files.items():(out/"input"/"previous"/name).write_bytes(body)
        save(out/"input"/"pilot_previous.json",previous_control)
    return {"folder":str(out),"threads":len(ids)}
def round_data(c,seq):
    row=one(c,"SELECT * FROM rounds WHERE seq=?",(seq,))
    require(row,"No such round")
    for k in ("input","artifacts","changes","handoff"):row[k]=json.loads(row[k])
    return row
def corpus_articles(c):
    """Count actual source IDs once; do not stop an all-corpus run at 2,000."""
    articles=[x["id"] for x in records(c,"SELECT id FROM sources WHERE kind='article' ORDER BY ordinal,id")]
    source_ids=set(articles)
    pilot_ids=set()
    for row in records(c,"SELECT input FROM rounds WHERE kind='pilot' ORDER BY seq"):
        payload=json.loads(row["input"])
        for sample in payload.get("threads",[]):
            if isinstance(sample,dict) and isinstance(sample.get("id"),str):
                pilot_ids.add(sample["id"])
    completed={x["thread"] for x in records(c,"SELECT thread FROM rounds WHERE kind='article'") if x["thread"]}
    covered=source_ids & (pilot_ids | completed)
    pending=[tid for tid in articles if tid not in covered]
    return pending,{"total_articles":len(articles),"pilot_articles":len(source_ids & pilot_ids),
                    "formal_articles":len(source_ids & completed),"covered_articles":len(covered)}

def pending_work(c):
    """The actual dispatch order, with pre-investigation and completed IDs removed."""
    lane=meta(c,"lane_assignment")
    if lane is not None:return lane_remaining(c,lane)
    articles,_=corpus_articles(c)
    return ([{"kind":"revisit","thread":row["thread"],"revisit_of":row["seq"]} for row in corpus_revisits(c)]
            +[{"kind":"article","thread":tid} for tid in articles])

def coverage_counts(pending,revisits):
    return {"remaining_articles":len(pending),"next_article":pending[0] if pending else None,
            "remaining_revisits":revisits,"done":not pending and not revisits}

def corpus_coverage(c):
    pending,counts=corpus_articles(c)
    return {**counts,**coverage_counts(pending,len(corpus_revisits(c)))}

def article_coverage(c):
    lane=meta(c,"lane_assignment")
    if lane is None:return corpus_coverage(c)
    remaining=lane_remaining(c,lane)
    pending=[x["thread"] for x in remaining if x["kind"]=="article"]
    total=sum(x["kind"]=="article" for x in lane["items"])
    completed=total-len(pending)
    return {"scope":"lane","lane_id":lane["id"],"base_seq":lane["base_seq"],
            "total_units":len(lane["items"]),"completed_units":len(lane["items"])-len(remaining),
            "total_articles":total,"pilot_articles":0,"formal_articles":completed,"covered_articles":completed,
            **coverage_counts(pending,len(remaining)-len(pending))}

def next_article(c):
    # A Python set avoids SQLite's platform-dependent bound-variable limit
    # once more than 999 articles have been completed.
    tid=article_coverage(c)["next_article"]
    return {"id":tid} if tid is not None else None

def write_k0_semantic_snapshot(c,out):
    """Write the reviewed K0 semantic baseline for the first formal packet."""
    rows=[]
    for row in records(c,"SELECT * FROM semantic_records WHERE seq=0 ORDER BY record_id"):
        item=dict(row)
        item["data"]=json.loads(item["data"])
        item["links"]=semantic_links(c,row)
        rows.append(item)
    require(rows,"K0 has no semantic_records; cannot build the formal baseline packet")
    save(Path(out)/"input/k0_semantic_records.json",{
        "seq":0,
        "source":"reviewed K0 semantic baseline",
        "count":len(rows),
        "records":rows,
    })

def write_k0_claim_foundation(c,out):
    """Expose inherited formal claims/reports in the first formal packet."""
    claims=[]; report_map={}
    for row in records(c,"SELECT * FROM current_claims ORDER BY id"):
        item=dict(row)
        item["categories"]=[x["category"] for x in records(c,"SELECT category FROM claim_categories WHERE id=? AND version=? ORDER BY category",(row["id"],row["version"]))]
        item["report_ref"]=f"{row['report_id']}@{row['report_version']}"
        add_reading_question(c,item)
        claims.append(item)
        report=version(c,"reports",item["report_ref"])
        report_map[(report["id"],report["version"])] = report
    if not claims:
        return
    manifest=[]
    for i,report in enumerate(report_map.values(),1):
        manifest.append({"id":report["id"],"version":report["version"],"report_ref":f"{report['id']}@{report['version']}","title":report["title"],"claim_refs":[x["id"] for x in claims if x["report_id"]==report["id"] and x["report_version"]==report["version"]]})
    save(Path(out)/"input/k0_claims.json",{
        "seq":0,
        "source":"current formal claims inherited from legacy A",
        "count":len(claims),
        "claims":claims,
    })
    save(Path(out)/"input/k0_claim_reports_manifest.json",{
        "seq":0,"source":"current report version for each current claim","count":len(manifest),"reports":manifest,
    })
    save(Path(out)/"input/k0_claim_history.json",{
        "seq":0,
        "claims":[dict(x) for x in records(c,"SELECT id,version,title,report_id,report_version,seq FROM claims ORDER BY id,version")],
        "reports":[dict(x) for x in records(c,"SELECT id,version,title,seq FROM reports ORDER BY id,version")],
    })

def write_current_claim_snapshot(c,out):
    """Expose the current Claim/report index to every formal round."""
    out=Path(out)
    claims=[]; report_map={}
    for row in records(c,"SELECT * FROM current_claims ORDER BY id"):
        item=dict(row)
        item["categories"]=[x["category"] for x in records(
            c,"SELECT category FROM claim_categories WHERE id=? AND version=? ORDER BY category",
            (row["id"],row["version"]))]
        item["report_ref"]=f"{row['report_id']}@{row['report_version']}"
        add_reading_question(c,item)
        claims.append(item)
        report=version(c,"reports",item["report_ref"])
        report_map[(report["id"],report["version"])] = report
    history={
        "claims":records(c,"SELECT id,version,report_id,report_version,seq FROM claims ORDER BY id,version"),
        "reports":records(c,"SELECT id,version,title,seq FROM reports ORDER BY id,version"),
    }
    manifest=[]
    for report in report_map.values():
        manifest.append({
            "id":report["id"],"version":report["version"],
            "report_ref":f"{report['id']}@{report['version']}",
            "title":report["title"],
            "claim_refs":[x["id"] for x in claims
                           if x["report_id"]==report["id"] and x["report_version"]==report["version"]],
        })
    save(out/"input/current_claims.json",{"count":len(claims),"claims":claims})
    save(out/"input/claim_history.json",history)
    # Some valid reports have no current Claim, or advance ahead of their Claim.
    # Keep exact Claim bindings and discoverable extra versions separate.
    unbound=[r for r in records(c,"SELECT id,version,title,seq FROM current_reports ORDER BY id")
             if (r["id"],r["version"]) not in report_map]
    save(out/"input/report_manifest.json",{"current":manifest,"unbound":unbound,"history":history["reports"]})
    if has_table(c,"semantic_records"):
        topics=records(c,"""SELECT seq,record_id,kind,json_extract(data,'$.status') AS status
                            FROM semantic_records ORDER BY seq,record_id""")
        links=defaultdict(list)
        if has_table(c,"semantic_links"):
            for row in records(c,"SELECT seq,record_id,target FROM semantic_links WHERE kind='category' ORDER BY target"):
                links[(row["seq"],row["record_id"])].append(row["target"])
        annotated=meta(c,"semantic_annotations") or {}
        for topic in topics:
            key=(topic["seq"],topic["record_id"])
            topic["categories"]=links[key]
            if f"{key[0]}:{key[1]}" in annotated:topic["index_annotation"]=True
        save(out/"input/semantic_index.json",{"count":len(topics),"records":topics})

def require_foundation_gate(c):
    """Block the real production K0 until its two-seat foundation review is accepted."""
    if c.execute("SELECT count(*) FROM sources WHERE kind='article'").fetchone()[0] < 1000:
        return
    gate_path=Path(__file__).resolve().parent/"foundation_audit/foundation_gate.json"
    require(gate_path.is_file(),"K0 foundation review gate is missing; do not start a formal article")
    gate=load(gate_path)
    require(gate.get("status")=="accepted" and gate.get("formal_article_start_allowed") is True,
            "K0 foundation review is blocked; complete Astra/Walker foundation review before the first article")

def require_claim_promotion_gate(c):
    """Do not start a fresh formal queue before Claim promotion is committed."""
    if c.execute("SELECT count(*) FROM sources WHERE kind='article'").fetchone()[0] < 1000:
        return
    key=meta(c,"claim_promotion_seq")
    require(isinstance(key,int) and key>=1,
            "Claim promotion is not committed; run prepare-promotion and complete its two-seat review before formal articles")

def prepare_promotion(c,out,from_seq=1,to_seq=None):
    """Prepare a claim-promotion pass while keeping report bodies on demand."""
    base=latest(c); require(base>=0,"Complete pilot first")
    out=Path(out); require(not out.exists(),"Use a new promotion directory")
    if to_seq is None: to_seq=base
    require(type(from_seq) is int and type(to_seq) is int and 0<=from_seq<=to_seq<=base,
            "Promotion sequence range is invalid")
    rows=records(c,"SELECT * FROM semantic_records WHERE seq BETWEEN ? AND ? ORDER BY seq,record_id",(from_seq,to_seq))
    require(rows,"Promotion scope contains no semantic records")
    for row in rows:
        row["data"]=json.loads(row["data"]); row["links"]=semantic_links(c,row)
    claims=[]
    for row in records(c,"SELECT * FROM current_claims ORDER BY id"):
        row["categories"]=[x["category"] for x in records(c,"SELECT category FROM claim_categories WHERE id=? AND version=? ORDER BY category",(row["id"],row["version"]))]
        row["report_ref"]=f"{row['report_id']}@{row['report_version']}"
        claims.append(row)
    history={"claims":records(c,"SELECT id,version,report_id,report_version,seq FROM claims ORDER BY id,version"),
             "reports":records(c,"SELECT id,version,title,seq FROM reports ORDER BY id,version")}
    out.mkdir(parents=True); (out/"input").mkdir()
    manifest={"kind":"promotion","phase":"claim_promotion","base":base,"seq":base+1,
              "thread":None,"question":"审查开放语义记录，建立可追溯的 Claim 接续",
              "task":"claim-promotion","semantic_from_seq":from_seq,"semantic_to_seq":to_seq,
              "semantic_count":len(rows),"current_claim_count":len(claims)}
    save(out/"input.json",manifest)
    save(out/"input/semantic_records.json",{"from_seq":from_seq,"to_seq":to_seq,"count":len(rows),"records":rows})
    save(out/"input/current_claims.json",{"count":len(claims),"claims":claims})
    save(out/"input/claim_history.json",history)
    save(out/"input/categories.json",categories(c))
    save(out/"input/categories_index.json",category_index(c))
    save(out/"input/report_manifest.json",{"current":records(c,"SELECT id,version,title,seq FROM current_reports ORDER BY id"),"history":history["reports"]})
    save(out/"input/validation_boundary.json",{"production_db":"production","validation_db":"research/A_rolling/validation/knowledge.sqlite","rule":"validation claims require explicit production evidence and are never copied implicitly"})
    return manifest

def prepare_round(c,out,thread=None,question=None,reports=None):
    base=latest(c);require(base>=0,"Complete pilot first")
    progress=reading_progress(c)
    revisit=progress["next_revisit"] if question is None else None
    out=Path(out)
    require(not out.exists(),"Use existing prepared directory to resume, or choose a new one")
    require(not (question is not None and thread is not None),"Choose an article or a synthesis question")
    require(question is not None or not reports,"Report selections require a synthesis question")
    refs=[]
    if question is not None:
        require(isinstance(question,str) and question.strip(),"Synthesis question must not be empty")
        require(reports,"Synthesis needs selected report references")
        refs=[r if ":" in r else f"{x['id']}@{x['version']}" for r,x in ((v,version(c,"reports",v)) for v in reports)]
        kind="synthesis";task=question;thread=None
    else:
        row={"id":revisit["thread"]} if revisit else next_article(c)
        if row is None:return {"done":True,"message":"All queued threads committed"}
        require(thread is None or thread==row["id"],"Use next uncommitted article in queue: "+row["id"])
        thread=row["id"];kind="revisit" if revisit else "article";task=thread
        if base==0:
            require_foundation_gate(c)
            require_claim_promotion_gate(c)
    # Pass references to published objects only. Drafts, decisions and free-form
    # handoffs stay in the historical round and never become a new seat's inputs.
    def published(row):
        changes=json.loads(row.pop("changes"))
        row["changes"]={key:changes[key] for key in ("claims","reports","categories","semantic_records","observations") if key in changes}
        return row
    prior=one(c,"SELECT seq,kind,thread,changes FROM rounds WHERE seq=?",(base,))
    (out/"input").mkdir(parents=True)
    manifest={"kind":kind,"base":base,"seq":base+1,"thread":thread,"question":question,"reports":refs,"task":task,
              "promotion_audit_required":True}
    if revisit:manifest["revisit_of"]=revisit["seq"]
    manifest["reading_progress"]=progress
    save(out/"input.json",manifest)
    if thread:write_thread(c,thread,out/"input")
    else:
        (out/"input"/"reports").mkdir()
        for i,ref in enumerate(refs,1):
            rr=version(c,"reports",ref)
            (out/"input"/"reports"/f"{i:03d}.md").write_text(f"Report {ref}\n\n"+rr["body"],encoding="utf-8")
    save(out/"input"/"categories.json",categories(c))
    save(out/"input"/"categories_index.json",category_index(c))
    # Every formal round needs the current Claim/report index. The old
    # k0-only handoff exposed this context only once, so later seats could not
    # perform the required revise/duplicate check against production Claims.
    write_current_claim_snapshot(c,out)
    last_article=one(c,"SELECT seq,kind,thread,changes FROM rounds WHERE kind IN ('article','revisit') ORDER BY seq DESC LIMIT 1")
    if last_article:save(out/"input/last_article.json",published(last_article))
    save(out/"input/previous.json",published(prior))
    bootstrap_research_checkpoint(out)
    if base==0 and prior["kind"]=="pilot" and c.execute("SELECT count(*) FROM semantic_records WHERE seq=0").fetchone()[0]:
        write_k0_semantic_snapshot(c,out)
        write_k0_claim_foundation(c,out)
    return {"folder":str(out),**manifest}

def bootstrap_research_checkpoint(folder):
    """Create the canonical recoverable checkpoint before a Research seat starts."""
    folder=Path(folder); inp=load(folder/"input.json")
    require(isinstance(inp,dict),"Research bootstrap needs input.json")
    require(inp.get("kind") in ("article","revisit","synthesis","promotion"),"Research bootstrap requires a formal round")
    path=folder/"research.md"
    if path.exists():
        return {"created":False,"file":str(path)}
    seq=inp.get("seq", "?")
    task=inp.get("thread") or inp.get("task") or inp.get("question") or "current round"
    text=(f"# K{int(seq):06d} Research\n\n"
          "## 首读检查点\n\n"
          f"Main 已为本轮建立可恢复检查点。Research seat 仍需立即核对 packet、原文和输入，随后分阶段追加；当前任务：{task}\n\n"
          "<!-- research-in-progress -->\n")
    path.write_text(text,encoding="utf-8")
    # Preserve the controller-created prefix as an append-only recovery
    # boundary.  A seat that replaces research.md instead of appending must
    # be stopped before Review or commit.
    immutable_prefix=text.split("<!-- research-in-progress -->", 1)[0]
    save(folder/"research.checkpoint.json", {
        "schema": 1,
        "path": str(path),
        "prefix_bytes": len(immutable_prefix.encode("utf-8")),
        "prefix_sha256": sha(immutable_prefix.encode("utf-8")),
        "marker_transition": "research-in-progress -> research-complete",
    })
    return {"created":True,"file":str(path)}

def validate_research_checkpoint_prefix(folder):
    """Require the Main-created Research checkpoint to remain the file prefix."""
    folder=Path(folder)
    meta_path=folder/"research.checkpoint.json"
    if not meta_path.is_file():
        return {"checked": False, "reason": "checkpoint metadata missing"}
    meta=load(meta_path)
    path=folder/"research.md"
    require(path.is_file(), "Research checkpoint file is missing")
    raw=path.read_bytes()
    size=int(meta.get("prefix_bytes",0))
    actual=sha(raw[:size])
    require(actual==str(meta.get("prefix_sha256","")),
            "Research checkpoint prefix was overwritten; stop and diagnose before Review/commit")
    return {"checked": True, "prefix_bytes": size, "prefix_sha256": actual}

def validate_research_immutable_after_review(folder):
    """Recheck Review's actual inputs against the standard dispatch manifest."""
    folder=Path(folder).resolve()
    path=folder/"packets/review/manifest.json"
    require(path.is_file(),"Missing Review manifest: packets/review/manifest.json")
    manifest=load(path)
    kind=load(folder/"input.json")["kind"]
    stage="formal" if kind in ("article","revisit") else kind
    require(manifest.get("role")=="review" and manifest.get("stage")==stage,
            "Review manifest does not match the prepared stage")
    expected={"input.json","research.md"}
    if stage=="formal":expected.update(("input/thread.md","input/thread.json"))
    seen=set()
    for key in ("run_files","deferred_research_artifacts"):
        for item in manifest.get(key,[]):
            relative=item.get("run_relative_path") or Path(item["path"]).name
            target=(folder/relative).resolve()
            require(target.is_relative_to(folder) and target.is_file(),
                    "Missing Review input or draft: "+relative)
            require(sha(target.read_bytes())==item["sha256"],
                    "Review input or draft changed after dispatch: "+relative)
            seen.add(relative)
    require(expected<=seen,"Missing Review manifest entries: "+", ".join(sorted(expected-seen)))
    if "research_first_sha256" in manifest:
        first=folder/"research.first.md"
        require(first.is_file() and sha(first.read_bytes())==manifest["research_first_sha256"],
                "Research first read changed after dispatch")
    return {"checked":True,"sha256":sha((folder/"research.md").read_bytes())}

def find(c,query,scope,category=None,limit=20,offset=0,also=()):
    require(scope in ("source","author","legacy","report","observation","semantic","claim"),"Unknown search scope")
    require(not category or scope in ("claim","report","observation","semantic"),"Category filtering is available for claim, report, observation and semantic scopes")
    groups=[[x.strip() for x in group.split("|") if x.strip()] for group in (query,*also)]
    groups=[g for g in groups if g]
    terms=[term for group in groups for term in group]
    params=[];where=[]
    if scope=="source":
        sql="SELECT b.id,s.thread,b.text AS content FROM blocks b JOIN sources s ON s.id=b.source";col="b.text"
    elif scope=="author":
        sql="SELECT s.id,s.thread,s.raw AS content FROM sources s";col="s.raw"
    elif scope=="legacy":
        sql="SELECT id,path,raw AS content FROM legacy";col="raw"
    elif scope=="report":
        sql="SELECT r.id,r.version,r.title,r.title||' '||r.body AS content FROM "+("reports" if category else "current_reports")+" r";col="r.title||' '||r.body"
        if category:
            where.append("EXISTS(SELECT 1 FROM current_claims c WHERE c.report_id=r.id AND c.report_version=r.version AND (EXISTS(SELECT 1 FROM claim_categories k WHERE k.id=c.id AND k.version=c.version AND k.category=?) OR EXISTS(SELECT 1 FROM observation_claims k JOIN observation_categories o ON o.observation=k.observation WHERE k.claim=c.id AND o.category=?)))")
            params.extend([category,category])
    elif scope=="observation":
        sql="SELECT o.id,o.seq,o.text AS content FROM observations o";col="o.text"
        if category:where.append("o.id IN (SELECT observation FROM observation_categories WHERE category=?)");params.append(category)
    elif scope=="semantic":
        # Semantic records retain open-ended discoveries as JSON. Search both
        # the human-readable text and the preserved structured payload.
        if not has_table(c,"semantic_records"):return []
        sql="SELECT record_id,seq,kind,text||' '||data AS content FROM semantic_records s";col="kind||' '||text||' '||data"
        if category:
            if has_table(c,"semantic_links"):
                where.append("EXISTS(SELECT 1 FROM semantic_links l WHERE l.seq=s.seq AND l.record_id=s.record_id AND l.kind='category' AND l.target=?)");params.append(category)
            else:
                # Read-only access to an older database still honors the filter.
                matching=[]
                for row in records(c,"SELECT * FROM semantic_records ORDER BY record_id,seq"):
                    links=semantic_links(c,row)
                    if not any(x["kind"]=="category" and x["target"]==category for x in links):continue
                    content=row["text"]+" "+row["data"]
                    if not all(any(t.lower() in (row["kind"]+" "+content).lower() for t in g) for g in groups):continue
                    matching.append({"record_id":row["record_id"],"seq":row["seq"],"kind":row["kind"],"content":content})
                return excerpts(matching[max(0,offset):max(0,offset)+max(1,min(limit,500))],terms)
    else:
        sql="SELECT c.id,c.version,c.title,c.summary AS content,c.report_id,c.report_version FROM current_claims c";col="c.title||' '||c.summary"
        if category:
            # New observations may associate a previously uncategorized legacy claim.
            where.append("(EXISTS(SELECT 1 FROM claim_categories k WHERE k.id=c.id AND k.version=c.version AND k.category=?) OR EXISTS(SELECT 1 FROM observation_claims oc JOIN observation_categories o ON o.observation=oc.observation WHERE oc.claim=c.id AND o.category=?))")
            params.extend([category,category])
    for group in groups:
        where.append("("+" OR ".join("instr(lower("+col+"),lower(?))>0" for _ in group)+")")
        params.extend(group)
    if where:sql+=" WHERE "+" AND ".join(where)
    sql+=" ORDER BY 1"+(" ,seq" if scope=="semantic" else ",version" if scope in ("claim","report") else "")+" LIMIT ? OFFSET ?";params.extend([max(1,min(limit,500)),max(0,offset)])
    return excerpts(records(c,sql,params),terms)
def excerpts(rows,terms):
    for x in rows:
        t=x.pop("content");hits=[t.lower().find(y.lower()) for y in terms]
        pos=min((i for i in hits if i>=0),default=0);x["excerpt"]=t[max(0,pos-100):pos+700]
    return rows
def add_reading_question(c,item):
    # Editorial prompts are bound to the exact historical version, never evidence.
    key=f"{item['id']}@{item['version']}"
    question=(meta(c,"reading_questions") or {}).get(key)
    if question:item["editorial_question"]=question

def claim_detail(c,ref):
    x=version(c,"claims",ref)
    if ":" in ref:
        with common_catalog(db_path(c)) as cat:return cat.show("claim",ref)
    add_reading_question(c,x)
    x["categories"]=[v["category"] for v in records(c,"SELECT category FROM claim_categories WHERE id=? AND version=?",(x["id"],x["version"]))]
    x["observations"]=records(c,"SELECT o.* FROM observations o JOIN observation_claims k ON k.observation=o.id WHERE k.claim=? ORDER BY o.seq DESC",(x["id"],))
    x["relations"]=records(c,"SELECT * FROM relations WHERE from_claim=? OR to_claim=? ORDER BY seq DESC",(x["id"],x["id"]))
    x["versions"]=records(c,"SELECT version,seq,summary FROM claims WHERE id=? ORDER BY version",(x["id"],))
    return x
def observation_detail(c,id):
    x=one(c,"SELECT * FROM observations WHERE id=?",(id,))
    require(x,"Unknown observation")
    x["categories"]=[r["category"] for r in records(c,"SELECT category FROM observation_categories WHERE observation=?",(id,))]
    x["claims"]=[r["claim"] for r in records(c,"SELECT claim FROM observation_claims WHERE observation=?",(id,))]
    x["evidence"]=[r["block"] for r in records(c,"SELECT block FROM evidence WHERE kind='observation' AND id=? AND version=1",(str(id),))]
    return x
def report_detail(c,ref):
    x=version(c,"reports",ref)
    if ":" in ref:
        with common_catalog(db_path(c)) as cat:
            row=cat.show("report",ref)
        row["dependencies"]=[{"dep_id":r.rsplit("@",1)[0],"dep_version":int(r.rsplit("@",1)[1])} for r in row["dependencies"]]
        row["evidence"]=[{"block":b} for b in row["blocks"]]
        row.setdefault("seq","research")
        row["id"]=ref.rsplit("@",1)[0]
        return row
    x["dependencies"]=records(c,"SELECT dep_id,dep_version FROM report_dependencies WHERE id=? AND version=?",(x["id"],x["version"]))
    x["evidence"]=records(c,"SELECT block FROM evidence WHERE kind='report' AND id=? AND version=?",(x["id"],x["version"]))
    if has_table(c,"external_dependencies"):
        x["external_dependencies"]=records(c,"SELECT kind,ref FROM external_dependencies WHERE id=? AND version=?",(x["id"],x["version"]))
        x["dependencies"].extend({"dep_id":d["ref"].rsplit("@",1)[0],"dep_version":int(d["ref"].rsplit("@",1)[1])} for d in x["external_dependencies"] if d["kind"]=="report")
    return x
def report_markdown(report):
    """Present the complete selected version with its direct reference index."""
    ref=f"{report['id']}@{report['version']}"
    lines=[f"# 报告 {ref}\n\n标题：{report['title']}\n\n知识轮次：{report['seq']}\n"]
    if report["dependencies"]:
        lines.append("\n## 直接依赖报告\n")
        for dep in sorted(report["dependencies"],key=lambda x:(x["dep_id"],x["dep_version"])):
            lines.append(f"\n- [report:{dep['dep_id']}@{dep['dep_version']}]\n")
    if report["evidence"]:
        lines.append("\n## 直接来源块\n")
        for source in sorted(report["evidence"],key=lambda x:x["block"]):
            lines.append(f"\n- [src:{source['block']}]\n")
    lines.append("\n---\n\n"+report["body"])
    if not lines[-1].endswith("\n"):lines.append("\n")
    return "".join(lines)
def resolve(ref,aliases):return aliases.get(ref,ref)
def reference_list(values,label):
    require(isinstance(values,list) and all(isinstance(x,str) and x for x in values),label+" must be an array of references")
    return list(dict.fromkeys(values))

def resolve_version_ref(ref,aliases):
    require(isinstance(ref,str) and ref,"Reference must be a non-empty string")
    if ref in aliases:return aliases[ref]
    if isinstance(ref,str) and "@" in ref:
        key,v=ref.rsplit("@",1)
        if key in aliases:return aliases[key]+"@"+v
    return ref

def round_aliases(c,seq):
    row=one(c,"SELECT changes FROM rounds WHERE seq=?",(seq,))
    return json.loads(row["changes"]).get("aliases",{}) if row else {}

def semantic_references(c,seq,text,payload,aliases,strict=True):
    """Derive optional links; every other payload field remains unconstrained."""
    links=set()
    def add(kind,ref):
        try:
            require(isinstance(ref,str) and ref,"Semantic links must be non-empty strings")
            ref=resolve_version_ref(ref,aliases)
            v=0
            if kind=="source":
                require(one(c,"SELECT id FROM blocks WHERE id=?",(ref,)),"Unknown semantic source block: "+ref)
            elif kind=="category":
                require(one(c,"SELECT id FROM categories WHERE id=?",(ref,)),"Unknown semantic category: "+ref)
            elif kind in ("claim","report") and ":" in ref:
                version(c,kind+"s",ref)
                ref,v=ref.rsplit("@",1);v=int(v)
            elif kind=="claim":
                row=version(c,"claims",ref)
                if "@" in ref:v=row["version"]
                ref=row["id"]
            elif kind=="report":
                if "@" in ref:row=version(c,"reports",ref)
                else:
                    row=one(c,"SELECT id,version FROM reports WHERE id=? AND seq<=? ORDER BY version DESC LIMIT 1",(ref,seq))
                    require(row,"Unknown semantic report: "+ref)
                ref=row["id"];v=row["version"]
            links.add((kind,ref,v))
        except ValueError:
            if strict:raise
    for field,kind in (("source_blocks","source"),("categories","category"),("claims","claim"),("reports","report")):
        values=payload.get(field,[])
        if values is None:continue
        if not isinstance(values,list):
            require(not strict,"Optional semantic field "+field+" must be an array when supplied")
            continue
        for ref in values:add(kind,ref)
    for ref in SRC_TOKEN.findall(text):add("source",ref)
    for ref in REP_TOKEN.findall(text):add("report",ref)
    for ref in re.findall(r"\[claim:([^\]\n]+)\]",text):add("claim",ref)
    return sorted(links)

def write_semantic_links(c,seq,rid,links):
    c.executemany("INSERT OR IGNORE INTO semantic_links VALUES(?,?,?,?,?)",((seq,rid,kind,target,v) for kind,target,v in links))

def semantic_links(c,row):
    if has_table(c,"semantic_links"):
        return records(c,"SELECT kind,target,version FROM semantic_links WHERE seq=? AND record_id=? ORDER BY kind,target,version",(row["seq"],row["record_id"]))
    return [dict(kind=kind,target=target,version=v) for kind,target,v in semantic_references(c,row["seq"],row["text"],json.loads(row["data"]),round_aliases(c,row["seq"]),strict=False)]

def semantic_detail(c,rid,seq=None):
    require(has_table(c,"semantic_records"),"No semantic records have been stored")
    rows=records(c,"SELECT * FROM semantic_records WHERE record_id=?"+(" AND seq=?" if seq is not None else "")+" ORDER BY seq",(rid,seq) if seq is not None else (rid,))
    require(rows,"Unknown semantic record: "+rid)
    require(len(rows)==1,"Semantic record ID appears in several rounds; supply --seq")
    x=rows[0];x["links"]=semantic_links(c,x);x["data"]=json.loads(x["data"])
    note=(meta(c,"semantic_annotations") or {}).get(f"{x['seq']}:{rid}")
    if note:x["index_annotation"]=note
    return x

def allocate(c,items,table,prefix,aliases):
    # Assign persistent identifiers to locally named objects.
    existing={x[0] for x in c.execute(f"SELECT DISTINCT id FROM {table}")}
    i=max((int(x[len(prefix):]) for x in existing if x.startswith(prefix) and x[len(prefix):].isdigit()),default=0)
    seen=set()
    for x in items:
        ref=x["ref"]
        require(isinstance(ref,str) and ref,"Each change needs a non-empty ref")
        require(ref not in seen,"Repeated "+table+" reference "+ref);seen.add(ref)
        if ref.startswith("@"):
            require(LOCAL_REF.fullmatch(ref),"Invalid local reference "+ref)
            require(ref not in aliases,"Repeated local reference "+ref)
            i+=1;aliases[ref]=prefix+f"{i:06d}"
        else:require(ref in existing,"Unknown existing ID "+ref)
def resolve_handoff(value,aliases):
    if isinstance(value,str):
        if not aliases:return value
        pattern=r"(?<![\w@])(?:"+"|".join(re.escape(x) for x in sorted(aliases,key=len,reverse=True))+r")(?![\w-]|\.[\w-])"
        return re.sub(pattern,lambda m:aliases[m[0]],value)
    if isinstance(value,list):return [resolve_handoff(x,aliases) for x in value]
    if isinstance(value,dict):return {k:resolve_handoff(v,aliases) for k,v in value.items()}
    return value
def cat_write(c,items,seq,aliases):
    for x in items:
        cid=resolve(x["ref"],aliases)
        old=one(c,"SELECT * FROM categories WHERE id=?",(cid,))
        d=json.loads(old["detail"]) if old else {}
        d.update({k:v for k,v in x.items() if k not in ("ref","id")})
        if isinstance(d.get("parent"),str):d["parent"]=resolve(d["parent"],aliases)
        name=d["name"];definition=d["definition"]
        require(isinstance(name,str) and name.strip(),"Category name must be a non-empty string")
        require(isinstance(definition,str) and definition.strip(),"Category definition must be a non-empty string")
        if old:
            c.execute("UPDATE categories SET name=?,definition=?,detail=?,seq=? WHERE id=?",(name,definition,json.dumps(d,ensure_ascii=False),seq,cid))
        else:c.execute("INSERT INTO categories VALUES(?,?,?,?,?)",(cid,name,definition,json.dumps(d,ensure_ascii=False),seq))
        c.execute("INSERT INTO category_history VALUES(?,?,?)",(cid,seq,json.dumps(d,ensure_ascii=False)))
    parents={x["id"]:json.loads(x["detail"]).get("parent") for x in records(c,"SELECT id,detail FROM categories")}
    for cid in (resolve(x["ref"],aliases) for x in items):
        seen=set();node=cid
        while node is not None:
            require(node in parents,"Unknown category parent: "+str(node))
            require(node not in seen,"Category parent cycle: "+cid);seen.add(node)
            node=parents[node]
            require(node is None or isinstance(node,str),"Category parent must be an ID or null")

def artifact_name(folder,name,legacy=False):
    require(isinstance(name,str) and name,"Artifact path must be a non-empty string")
    base=folder.resolve();path=Path(name)
    require(legacy or not path.is_absolute(),"Report file must be relative to this round")
    resolved=(path if path.is_absolute() else base/path).resolve()
    require(resolved.is_relative_to(base) and resolved!=base,"Artifact must stay inside this round: "+name)
    return resolved.relative_to(base).as_posix()

def read_artifacts(folder):
    # Packet directories contain read-only dispatch material. A nested
    # deliverable means an agent wrote to packets instead of the round root.
    packet_root=folder/"packets"
    if packet_root.is_dir():
        forbidden={"research.md","review.md","decision.json"}
        misplaced=sorted(p.relative_to(folder).as_posix() for p in packet_root.rglob("*")
                         if p.is_file() and p.name in forbidden)
        require(not misplaced,"Deliverables must be in the round root, not packets/: "+", ".join(misplaced))
    files=["research.md","review.md","decision.json"]
    data={}
    for name in files:
        p=folder/artifact_name(folder,name)
        require(p.is_file(),"Missing deliverable: "+name)
        data[name]=p.read_text(encoding="utf-8")
    # Papers are written as ordinary Markdown documents.
    d=json.loads(data["decision.json"])
    require(isinstance(d,dict),"decision.json must contain an object")
    reports=d.get("reports",[])
    require(isinstance(reports,list) and all(isinstance(x,dict) for x in reports),"reports must be an array of objects")
    for report in reports:
        if "file" in report:
            name=artifact_name(folder,report["file"])
            data[name]=(folder/name).read_text(encoding="utf-8")
    for draft in sorted((folder/"drafts").rglob("*.md")):
        if draft.is_file():
            name=artifact_name(folder,draft.relative_to(folder).as_posix())
            data[name]=(folder/name).read_text(encoding="utf-8")
    for name in ("experience.md","run_log.md"):
        if (folder/name).is_file():
            normalized=artifact_name(folder,name)
            data[normalized]=(folder/normalized).read_text(encoding="utf-8")
    return data

def validate_formal_research_marker(text):
    """Formal rounds must have one terminal marker and no open checkpoint."""
    if "<!-- research-in-progress -->" in text:
        require(bool(re.search(r"(?m)^<!-- research-in-progress -->\s*$", text)),
                "Research in-progress marker must occupy its own line")
        require(False, "Research still contains an in-progress marker")
    require(text.count("<!-- research-complete -->")==1,
            "Research must contain exactly one research-complete marker")
    complete_text = text.rstrip()
    require(bool(re.search(r"(?m)^<!-- research-complete -->\s*$", complete_text)),
            "Research complete marker must occupy its own terminal line")
    require(complete_text.endswith("<!-- research-complete -->"),
            "Research complete marker must be the final line")

def validate_research_delivery(folder,kind,*,commit=False):
    """Check staged files. The checkpoint itself is never a research draft."""
    folder=Path(folder)
    path=folder/"research.md"
    prefix=validate_research_checkpoint_prefix(folder)
    raw=path.read_bytes()
    validate_formal_research_marker(raw.decode("utf-8"))
    size=prefix.get("prefix_bytes",0)
    if kind in ("article","revisit"):
        require(size>0,"Research checkpoint metadata is missing")
    body=raw[size:].decode("utf-8").rstrip().removesuffix("<!-- research-complete -->")
    require(body.strip(),"Research contains no text after the checkpoint prefix")
    if kind in ("article","revisit"):
        for role in (("research","review") if commit else ("research",)):
            first=folder/(role+".first.md")
            require(first.is_file() and first.read_text(encoding="utf-8").strip(),
                    "Missing or empty independent first read: "+first.name)
    if prefix["checked"]:
        return {"path":str(folder/"research.checkpoint.json"),"research_path":str(path),
                "prefix_bytes":size,"prefix_sha256":prefix["prefix_sha256"]}

def validate_formal_dispositions(c,decision):
    """Check output correspondence, never whether an inference is convincing."""
    audit=decision.get("promotion_audit")
    require(isinstance(audit,list),"Every new formal round needs promotion_audit (use [] when no new semantic records)")
    semantic=decision.get("semantic_records",[])
    semantic_ids=[x.get("id") for x in semantic]
    require(all(isinstance(x,str) and x for x in semantic_ids),"Each semantic record needs a non-empty id")
    require(len(semantic_ids)==len(set(semantic_ids)),"Repeated semantic record id")
    required=set(semantic_ids)
    seen=set()
    claim_items=decision.get("claims",[])
    require(all(isinstance(x.get("ref"),str) and x["ref"] for x in claim_items),"Each claim change needs a non-empty ref")
    claims={x["ref"]:x for x in claim_items}
    observations=decision.get("observations",[])
    observation_refs={}
    other_refs={x["ref"] for name in ("categories","reports","claims") for x in decision.get(name,[]) if isinstance(x.get("ref"),str)}
    for index,item in enumerate(observations):
        ref=item.get("ref")
        if ref is not None:
            require(isinstance(ref,str) and LOCAL_REF.fullmatch(ref),"Observation ref must be a local @alias")
            require(ref not in observation_refs and ref not in other_refs,"Repeated observation ref: "+str(ref))
            observation_refs[ref]=index
    for item in audit:
        require(isinstance(item,dict),"promotion_audit entries must be objects")
        ids=item.get("semantic_ids")
        require(isinstance(ids,list) and ids and all(isinstance(x,str) and x for x in ids),"Each promotion audit entry needs semantic_ids")
        require(len(ids)==len(set(ids)) and not seen.intersection(ids),"Each semantic record must have one promotion disposition")
        seen.update(ids)
        disposition=item.get("disposition")
        require(disposition in {"new_claim","revise_claim","observation","keep_semantic","duplicate"},"Unknown promotion disposition")
        require(isinstance(item.get("rationale"),str) and item["rationale"].strip(),"Promotion audit rationale is required")
        evidence_items=item.get("evidence")
        require(isinstance(evidence_items,list) and evidence_items and
                all(isinstance(e,str) and e.strip() for e in evidence_items),
                "Promotion audit evidence must contain nonempty strings")
        for text in evidence_items:
            for ref in SRC_TOKEN.findall(text):
                require(one(c,"SELECT id FROM blocks WHERE id=?",(ref,)),"Unknown audit source block: "+ref)
            for kind,ref in re.findall(r"\[(claim|semantic|observation):([^\]\n]+)\]",text):
                if kind=="claim":version(c,"claims",ref)
                else:
                    with common_catalog(db_path(c)) as cat:cat.show(kind,ref)
            for ref in REP_TOKEN.findall(text):
                if ref.startswith("@"):
                    require(ref in {r.get("ref") for r in decision.get("reports",[])},"Unknown audit report alias: "+ref)
                else:version(c,"reports",ref)
        if disposition in {"new_claim","revise_claim"}:
            refs=reference_list(item.get("claim_refs",[]),"Promotion audit claim_refs")
            require(refs,"Claim disposition needs claim_refs pointing to actual claims in this decision")
            for ref in refs:
                require(ref in claims,"Promotion audit claim_refs must point to this round's claims: "+ref)
                if disposition=="new_claim":
                    require(ref.startswith("@"),"new_claim must point to a new local claim ref")
                else:
                    require(not ref.startswith("@") and head(c,"claims",ref),"revise_claim must point to an existing claim updated in this round")
        elif disposition=="observation":
            require(("observation_refs" in item) != ("observation_indices" in item),
                    "Observation disposition needs exactly one of observation_refs or zero-based observation_indices")
            if "observation_refs" in item:
                refs=reference_list(item["observation_refs"],"Promotion audit observation_refs")
                require(refs and all(ref in observation_refs for ref in refs),"Observation disposition must point to actual observations in this decision")
            else:
                indices=item["observation_indices"]
                require(isinstance(indices,list) and indices and all(type(i) is int and 0<=i<len(observations) for i in indices),
                        "observation_indices must be nonempty zero-based integer positions in this decision")
        elif disposition=="duplicate":
            targets=reference_list(item.get("duplicate_of",[]),"Promotion audit duplicate_of")
            require(targets,"Duplicate disposition needs existing semantic targets in seq:record_id form")
            for target in targets:
                seq,sep,rid=target.partition(":")
                require(sep and seq.isdigit() and len(seq)<=19 and 0<=int(seq)<=latest(c) and rid and
                        one(c,"SELECT 1 FROM semantic_records WHERE seq=? AND record_id=?",(int(seq),rid)),
                        "Unknown duplicate semantic target: "+target)
    require(seen==required,"Promotion audit must cover every new semantic record exactly once; no missing or unknown IDs")

def commit(c,folder,pilot=False):
    folder=Path(folder).resolve();inp=load(folder/"input.json")
    require(isinstance(inp,dict),"input.json must contain an object")
    require(pilot==(inp.get("kind")=="pilot"),"Wrong commit command")
    require(type(inp.get("base")) is int,"Prepared input needs an integer base")
    if pilot:
        require(inp["base"]==-1 and inp.get("thread") is None,"Pilot must initialize K0")
        require(isinstance(inp.get("threads"),list) and inp["threads"],"Pilot needs prepared sample threads")
        seq=0
    else:
        require(inp.get("kind") in ("article","revisit","synthesis","promotion"),"Unknown formal round kind")
        require(type(inp.get("seq")) is int and inp["base"]>=0 and inp["seq"]==inp["base"]+1,"Formal seq must equal base + 1")
        seq=inp["seq"]
    artifacts=read_artifacts(folder)
    decision=json.loads(artifacts["decision.json"])
    require(isinstance(decision,dict),"decision.json must contain an object")
    digest=sha(json.dumps({"input":inp,"artifacts":artifacts},sort_keys=True,ensure_ascii=False).encode())
    # Committed history remains replayable under its original contract. The
    # transaction below repeats this check for racing first-time callers.
    prior=one(c,"SELECT digest,changes FROM rounds WHERE seq=?",(seq,))
    if prior:
        require(prior["digest"]==digest,"This round already exists with different artifacts; retain it")
        receipt=json.loads(prior["changes"])
        save(folder/"receipt.json",receipt)
        return receipt
    if not pilot:
        validate_research_delivery(folder,inp["kind"],commit=True)
        require(artifacts["review.md"].strip(),"Missing or empty review.md")
        validate_research_immutable_after_review(folder)
    # A decision belongs to the prepared round.  Older agents occasionally
    # copied promotion metadata into an article decision, which made the
    # durable artifact look like a different phase even though the DB input
    # was an article.  Reject that cross-round contamination at the boundary.
    declared_kind=decision.get("kind")
    if declared_kind is not None:
        require(declared_kind==inp.get("kind"),
                "decision.json kind must match input.json kind")
    declared_phase=decision.get("phase")
    if declared_phase is not None:
        expected_phase=inp.get("phase") or ("claim_promotion" if inp.get("kind")=="promotion" else
                                           "pilot" if pilot else "formal")
        require(declared_phase==expected_phase,
                "decision.json phase must match the prepared round")
    for field in ("categories","reports","claims","observations","semantic_records","relations"):
        values=decision.get(field,[])
        require(isinstance(values,list) and all(isinstance(x,dict) for x in values),field+" must be an array of objects")
    if not pilot and inp.get("kind") in {"article","revisit","synthesis"}:
        validate_formal_dispositions(c,decision)
    if not pilot and inp.get("kind")=="promotion":
        audit=decision.get("promotion_audit")
        require(isinstance(audit,list),"Every formal round needs promotion_audit, including an explicit empty audit")
        allowed={"new_claim","revise_claim","observation","keep_semantic","duplicate"}
        seen=set()
        for item in audit:
            require(isinstance(item,dict),"promotion_audit entries must be objects")
            ids=item.get("semantic_ids",[])
            require(isinstance(ids,list) and ids and all(isinstance(x,str) and x for x in ids),"Each promotion audit entry needs semantic_ids")
            require(len(ids)==len(set(ids)) and not seen.intersection(ids),"Each semantic record must have one promotion disposition")
            seen.update(ids)
            require(item.get("disposition") in allowed,"Unknown promotion disposition")
            require(isinstance(item.get("rationale"),str) and item["rationale"].strip(),"Promotion audit rationale is required")
            require(isinstance(item.get("evidence",[]),list),"Promotion audit evidence must be an array")
            require(item.get("evidence"),"Promotion audit evidence is required")
        if inp.get("kind")=="promotion":
            scope=load(Path(folder)/"input/semantic_records.json")["records"]
            required={f"{x['seq']}:{x['record_id']}" for x in scope}
            require(seen==required,"Promotion audit must cover every scoped semantic record exactly once")
    aliases={}
    cats=decision.get("categories",[])
    if pilot:
        # Assign keys to the initial dictionary.
        cats=[dict(x,ref=x.get("ref",f"@pilot{i}")) for i,x in enumerate(cats,1)]
        require(cats,"Pilot dictionary is empty")
        require(not any(decision.get(key) for key in ("reports","claims","observations","relations")),"Pilot commits the initial dictionary and handoff; formal knowledge changes belong to article rounds")
    reps=decision.get("reports",[]) if not pilot else []
    claims=decision.get("claims",[]) if not pilot else []
    obs=decision.get("observations",[]) if not pilot else []
    # Pilot may preserve open discoveries too. The initial category dictionary
    # is only one output of pilot, and must not force the other observations
    # into a closed vocabulary.
    semantic=decision.get("semantic_records",[])
    semantic_ids=set()
    for x in semantic:
        require(isinstance(x.get("id"),str) and x["id"],"Each semantic record needs a non-empty id")
        require(x["id"] not in semantic_ids,"Repeated semantic record id: "+x["id"]);semantic_ids.add(x["id"])
        require(isinstance(x.get("kind"),str) and x["kind"],"Each semantic record needs a non-empty kind")
        require(isinstance(x.get("text"),str) and x["text"].strip(),"Each semantic record needs nonempty text")
    changes={"seq":seq,"kind":inp["kind"],"aliases":aliases,"categories":[],"reports":[],"claims":[],"observations":len(obs),"promotion_audit":decision.get("promotion_audit",[])}
    with c:
        c.execute("BEGIN IMMEDIATE")
        # Idempotency belongs inside the same write lock as the base check.
        # A second caller waits, then receives the already committed receipt.
        prior=one(c,"SELECT digest,changes FROM rounds WHERE seq=?",(seq,))
        if prior:
            require(prior["digest"]==digest,"This round already exists with different artifacts; retain it")
            receipt=json.loads(prior["changes"])
        else:
            receipt=commit_new(c,folder,inp,artifacts,decision,seq,pilot,cats,reps,claims,obs,semantic,changes,aliases,digest)
    # If writing this file fails after commit, rerunning reconstructs it from DB.
    save(folder/"receipt.json",receipt)
    return receipt

def commit_new(c,folder,inp,artifacts,decision,seq,pilot,cats,reps,claims,obs,semantic,changes,aliases,digest):
        require(latest(c)==inp["base"],"Knowledge changed since preparation; do not overwrite committed knowledge")
        if pilot:
            for sample in inp["threads"]:
                require(isinstance(sample,dict) and one(c,"SELECT id FROM sources WHERE id=? AND kind='article'",(sample.get("id"),)),"Unknown pilot sample thread")
        elif inp["kind"]=="revisit":
            original=reading_progress(c)["next_revisit"]
            require(original and (inp.get("revisit_of"),inp.get("thread"))==(original["seq"],original["thread"]),
                    "Revisit does not match the original article in the active reading plan")
            changes["revisit_of"]=original["seq"]
        elif inp["kind"]=="article":
            require(reading_progress(c)["next_revisit"] is None,"Finish the active revisit queue before submitting a new article")
            next_row=next_article(c)
            require(next_row is not None,"All queued threads have already been committed")
            require(inp.get("thread")==next_row["id"],"Use next uncommitted article in queue: "+next_row["id"])
            require(inp.get("question") is None and not inp.get("reports"),"Article input cannot contain a synthesis task")
        elif inp["kind"]=="promotion":
            require(inp.get("thread") is None,"Promotion cannot mark an article completed")
            require(inp.get("phase")=="claim_promotion","Promotion phase marker is required")
        else:
            require(inp.get("thread") is None,"Synthesis cannot mark an article completed")
            require(isinstance(inp.get("question"),str) and inp["question"].strip(),"Synthesis needs a question")
            require(isinstance(inp.get("reports"),list) and inp["reports"],"Synthesis needs prepared report references")
            for ref in inp["reports"]:
                require(isinstance(ref,str) and REP.fullmatch("[report:"+ref+"]"),"Prepared synthesis references need exact versions")
                version(c,"reports",ref)
        allocate(c,cats,"categories","CAT-",aliases)
        allocate(c,reps,"reports","R-",aliases)
        allocate(c,claims,"claims","C-",aliases)
        handoff=resolve_handoff(decision.get("handoff",decision.get("notes","")),aliases)
        # Publish one coherent knowledge revision.
        c.execute("INSERT INTO rounds VALUES(?,?,?,?,?,?,?,?,?,?,?)",(seq,inp["kind"],inp.get("thread"),inp.get("task","pilot"),str(folder),json.dumps(inp,ensure_ascii=False),json.dumps(artifacts,ensure_ascii=False),json.dumps(changes,ensure_ascii=False),json.dumps(handoff,ensure_ascii=False),digest,datetime.datetime.now(datetime.timezone.utc).isoformat()))
        cat_write(c,cats,seq,aliases)
        # Apply the reviewed legacy map once K0 categories exist. This makes
        # future fresh imports and the current rolling database use the same
        # explicit Claim-to-category contract.
        apply_legacy_category_map(c)
        changes["categories"]=[resolve(x["ref"],aliases) for x in cats]
        pending=[]
        report_ids={resolve(x["ref"],aliases) for x in reps if x["ref"].startswith("@")}
        for x in reps:
            rid=resolve(x["ref"],aliases);old=head(c,"reports",rid)
            v=old["version"]+1 if old else 1
            title=x.get("title",old["title"] if old else rid);body=artifacts[artifact_name(folder,x["file"])] if "file" in x else x["body"]
            require(isinstance(title,str) and isinstance(body,str),"Report title and body must be strings")
            require(body.strip(),"Report body must be nonempty")
            # Resolve local report references.
            # Resolve [report:@alias] to their version 1; existing report dependencies use exact version.
            body=resolve_report_citations(body,aliases,report_ids)
            c.execute("INSERT INTO reports VALUES(?,?,?,?,?)",(rid,v,title,body,seq))
            pending.append((rid,v,body));changes["reports"].append(f"{rid}@{v}")
        for rid,v,body in pending:
            evidence(c,"report",rid,v,body);dependencies(c,rid,v,body)
        for x in claims:
            cid=resolve(x["ref"],aliases);old=head(c,"claims",cid)
            title=x.get("title",old["title"] if old else cid)
            summary=x.get("summary",old["summary"] if old else "")
            require(isinstance(title,str) and isinstance(summary,str),"Claim title and summary must be strings")
            require(summary.strip(),"Claim needs a non-empty summary: "+cid)
            if "report" in x:
                owned=resolve_version_ref(x["report"],aliases)
                require(":" not in owned,"Claim's own report must be local; cite external reports in its argument")
                rr=version(c,"reports",owned)
            elif old:rr=version(c,"reports",f"{old['report_id']}@{old['report_version']}")
            else:raise ValueError("New claim needs a report: "+cid)
            v=old["version"]+1 if old else 1
            c.execute("INSERT INTO claims VALUES(?,?,?,?,?,?,?)",(cid,v,title,summary,rr["id"],rr["version"],seq))
            cc=x.get("categories")
            if cc is None and old:cc=[y["category"] for y in records(c,"SELECT category FROM claim_categories WHERE id=? AND version=?",(cid,old["version"]))]
            for cat in reference_list(cc if cc is not None else [],"Claim categories"):
                c.execute("INSERT INTO claim_categories VALUES(?,?,?)",(cid,v,resolve(cat,aliases)))
            changes["claims"].append(f"{cid}@{v}")
        changes["observation_ids"]=[]
        changes["observation_refs"]={}
        for x in obs:
            require(isinstance(x.get("text"),str) and x["text"].strip(),"Observation needs nonempty text")
            oid=c.execute("INSERT INTO observations(seq,text) VALUES(?,?)",(seq,x["text"])).lastrowid
            changes["observation_ids"].append(oid)
            if x.get("ref") is not None:changes["observation_refs"][x["ref"]]=oid
            evidence(c,"observation",oid,1,x["text"])
            for cat in reference_list(x.get("categories",[]),"Observation categories"):c.execute("INSERT INTO observation_categories VALUES(?,?)",(oid,resolve(cat,aliases)))
            for ref in reference_list(x.get("claims",[]),"Observation claims"):
                cid=resolve(ref,aliases);require(head(c,"claims",cid),"Unknown claim: "+cid)
                c.execute("INSERT INTO observation_claims VALUES(?,?)",(oid,cid))
        # Open semantic records remain available for new discoveries. The
        # promotion stage separately records an explicit disposition for each
        # scoped record, so an open record cannot silently disappear.
        for x in semantic:
            rid=x["id"]
            payload={k:v for k,v in x.items() if k not in ("id","kind","text")}
            # Only inherit an explicit classification made for this exact record.
            # No inference from keywords, adjacent records or the category dictionary.
            if not payload.get("categories"):
                reviewed=[a["categories"] for a in changes["promotion_audit"]
                          if a.get("semantic_ids")==[rid] and a.get("categories")]
                if len(reviewed)==1:payload["categories"]=reviewed[0]
            links=semantic_references(c,seq,x["text"],payload,aliases)
            if not pilot:
                urls=payload.get("evidence_urls",[])
                require(isinstance(urls,list) and all(isinstance(url,str) and re.fullmatch(r"https?://[^\s]+",url) for url in urls),
                        "Semantic evidence_urls must be an array of HTTP(S) URLs")
                require(any(link[0] in {"source","report","claim"} for link in links) or urls,
                        "New semantic record needs a source/report/claim anchor or explicit evidence_urls")
            c.execute("INSERT INTO semantic_records VALUES(?,?,?,?,?)",
                      (seq,rid,x["kind"],x["text"],json.dumps(payload,ensure_ascii=False)))
            write_semantic_links(c,seq,rid,links)
        changes["semantic_records"]=[x["id"] for x in semantic]
        for x in decision.get("relations",[]) if not pilot else []:
            a=resolve(x["from"],aliases);b=resolve(x["to"],aliases)
            require(head(c,"claims",a) and head(c,"claims",b),"Unknown relation claim")
            c.execute("INSERT INTO relations VALUES(?,?,?,?,?)",(seq,a,b,x["type"],x.get("note","")))
        if inp["kind"]=="promotion":
            c.execute("INSERT OR REPLACE INTO meta VALUES(?,?)",("claim_promotion_seq",json.dumps(seq)))
        c.execute("UPDATE rounds SET changes=? WHERE seq=?",(json.dumps(changes,ensure_ascii=False),seq))
        return changes
def trace(c,ref):
    root=version(c,"reports",ref)
    if workspace_for(db_path(c)):
        with common_catalog(db_path(c)) as cat:
            result=cat.trace(qualified_ref(c,"reports",ref))
        # Return the legacy shape with explicit cross-origin refs as well.
        result["dependencies_including_root"]=[dict(id=r.rsplit("@",1)[0],version=int(r.rsplit("@",1)[1]),ref=r) for r in result["dependencies_including_root"]]
        return result
    q="""WITH RECURSIVE tree(id,v) AS (
       SELECT ?,? UNION
       SELECT d.dep_id,d.dep_version FROM report_dependencies d JOIN tree t ON d.id=t.id AND d.version=t.v
    ) """
    args=(root["id"],root["version"])
    reports=records(c,q+"SELECT id,v AS version FROM tree ORDER BY id,v",args)
    blocks=records(c,q+"SELECT DISTINCT e.block,b.source,s.thread FROM tree t JOIN evidence e ON e.kind='report' AND e.id=t.id AND e.version=t.v JOIN blocks b ON b.id=e.block JOIN sources s ON s.id=b.source ORDER BY e.block",args)
    return {"report":ref,"dependencies_including_root":reports,"original_blocks":blocks,"note":"Unique source blocks, not counts of independent persons or events."}
def safe_name(s):return re.sub(r"[^a-zA-Z0-9_.-]","_",s)[:100]+"_"+sha(s.encode())[:10]
def backup(c,out):
    """Produce a consistent standalone SQLite snapshot, including WAL contents."""
    out=Path(out).resolve()
    require(not c.in_transaction,"Finish the active transaction before making a backup")
    require(not out.exists(),"Refuse to overwrite an existing backup")
    out.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(prefix="knowledge_backup_",dir=out.parent);os.close(fd)
    target=sqlite3.connect(tmp);target.row_factory=sqlite3.Row
    try:
        c.backup(target)
        require(target.execute("PRAGMA integrity_check").fetchone()[0]=="ok","Backup failed integrity check")
        summary=status(target)
        target.close()
        digest=hashlib.sha256()
        with open(tmp,"rb") as f:
            for part in iter(lambda:f.read(1024*1024),b""):digest.update(part)
        os.link(tmp,out)
    finally:
        target.close();Path(tmp).unlink(missing_ok=True)
    return {"backup":str(out),"sha256":digest.hexdigest(),"status":summary}

def export(c,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    (out/"reports").mkdir(exist_ok=True);(out/"sources").mkdir(exist_ok=True);(out/"rounds").mkdir(exist_ok=True)
    written_sources=set()
    def source_url(block):
        b=one(c,"SELECT * FROM blocks WHERE id=?",(block,))
        if not b:return "[unresolved source: "+block+"]"
        name=safe_name(b["source"])+".md";p=out/"sources"/name
        if b["source"] not in written_sources:
            src=one(c,"SELECT * FROM sources WHERE id=?",(b["source"],))
            # Fetch the particular source directly, even on a comment-heavy thread.
            part={"source":json.loads(src["raw"]),"blocks":records(c,"SELECT * FROM blocks WHERE source=? ORDER BY CASE field WHEN 'title' THEN 0 ELSE 1 END,ordinal",(b["source"],))}
            md={k:v for k,v in part["source"].items() if k not in ("title","text")}
            lines=["# "+b["source"]+"\n\n"+dump(md)+"\n"]
            for bl in part["blocks"]:lines.append(f"\n<a id='{safe_name(bl['id'])}'></a>\n\n{bl['text']}\n")
            p.write_text("".join(lines),encoding="utf-8")
            written_sources.add(b["source"])
        return f"[{block}](../sources/{name}#{safe_name(block)})"
    def report_url(m):
        ref=f"{m[1]}@{m[2]}";return f"[{ref}]({safe_name(ref)}.md)"
    for x in records(c,"SELECT * FROM reports ORDER BY id,version"):
        ref=f"{x['id']}@{x['version']}"
        body=SRC.sub(lambda m:source_url(m[1]),x["body"])
        body=REP.sub(report_url,body)
        (out/"reports"/(safe_name(ref)+".md")).write_text(f"# {x['title']}\n\n{ref}\n\n"+body,encoding="utf-8")
    rows=records(c,"SELECT * FROM current_claims ORDER BY id")
    lines=["# 现行观点索引\n"]
    for x in rows:
        add_reading_question(c,x)
        ref=f"{x['report_id']}@{x['report_version']}"
        lines.append(f"\n## {x['id']} · {x['title']}\n\n{x['summary']}\n\n[论证报告 {ref}](reports/{safe_name(ref)}.md)\n")
        if "editorial_question" in x:lines.append(f"\n供回读的鉴别问题（非证据） · {x['editorial_question']}\n")
        # Linked observations include support, counterexamples, and contextual evidence.
        related=records(c,"SELECT o.seq,o.text FROM observations o JOIN observation_claims k ON k.observation=o.id WHERE k.claim=? ORDER BY o.seq",(x["id"],))
        if related:lines.append("\n**关联研究观察（含支持、反例及背景）**\n")
        for o in related:
            text=SRC.sub(lambda m:source_url(m[1]).replace("../sources/","sources/"),o["text"])
            lines.append(f"\n- K{o['seq']}: {text}\n")
    (out/"CLAIMS.md").write_text("".join(lines),encoding="utf-8")
    save(out/"claims.json",rows);save(out/"categories.json",categories(c))
    observations=[observation_detail(c,x["id"]) for x in records(c,"SELECT id FROM observations ORDER BY seq,id")]
    lines=["# 研究观察\n"]
    for x in observations:
        body=SRC.sub(lambda m:source_url(m[1]).replace("../sources/","sources/"),x["text"])
        lines.append(f"\n## O{x['id']} · K{x['seq']}\n\n{body}\n\n类别：{', '.join(x['categories']) or '尚未归类'}\n\n关联观点：{', '.join(x['claims']) or '独立观察'}\n")
    (out/"OBSERVATIONS.md").write_text("".join(lines),encoding="utf-8")
    save(out/"observations.json",observations)
    semantic=[];lines=["# 开放语义记录\n\n额外字段按原样保留；引用索引提供提交后的持久目标。\n"]
    if has_table(c,"semantic_records"):
        for row in records(c,"SELECT * FROM semantic_records ORDER BY seq,record_id"):
            x=semantic_detail(c,row["record_id"],row["seq"]);semantic.append(x)
            body=SRC.sub(lambda m:source_url(m[1]).replace("../sources/","sources/"),x["text"])
            lines.append(f"\n## K{x['seq']} / {x['record_id']} · {x['kind']}\n\n{body}\n\n```json\n{dump(x['data'])}\n```\n")
            if "index_annotation" in x:lines.append(f"\n后续索引校注 · {x['index_annotation']}\n")
            for link in x["links"]:
                target=link["target"]
                if link["kind"]=="source":label=source_url(target).replace("../sources/","sources/")
                elif link["kind"]=="report":
                    ref=f"{target}@{link['version']}";label=f"[{ref}](reports/{safe_name(ref)}.md)"
                else:label=target+(f"@{link['version']}" if link["version"] else "")
                lines.append(f"\n- {link['kind']}: {label}\n")
    (out/"SEMANTIC.md").write_text("".join(lines),encoding="utf-8")
    save(out/"semantic_records.json",semantic)
    for q in records(c,"SELECT seq FROM rounds ORDER BY seq"):
        item=round_data(c,q["seq"]);save(out/"rounds"/f"K{q['seq']:06d}.json",item)
    return {"export":str(out),"claims":len(rows),"reports":c.execute("SELECT count(*) FROM reports").fetchone()[0],"observations":len(observations),"semantic_records":len(semantic)}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--db")
    p.add_argument("--read-log",type=Path,help="Append actual retrievals to this seat's JSONL, without recording source bodies")
    s=p.add_subparsers(dest="cmd",required=True)
    a=s.add_parser("init");g=a.add_mutually_exclusive_group(required=True);g.add_argument("--repo");g.add_argument("--snapshot")
    for name in ("status","categories"):s.add_parser(name)
    a=s.add_parser("prepare-pilot");a.add_argument("--n",type=int,default=24);a.add_argument("--out",required=True);a.add_argument("--include",action="append",default=[]);a.add_argument("--from-plan");a.add_argument("--previous-run",help="Carry the previous reviewed pilot's category changes and artifacts into this input")
    a=s.add_parser("prepare-promotion");a.add_argument("--out",required=True);a.add_argument("--from-seq",type=int,default=1);a.add_argument("--to-seq",type=int)
    a=s.add_parser("prepare-round");a.add_argument("--out",required=True);a.add_argument("--thread");a.add_argument("--question");a.add_argument("--reports",nargs="+")
    for name in ("thread","block","legacy","claim","report","trace","observation"):
        a=s.add_parser(name);a.add_argument("id")
        if name in ("thread","report"):
            a.add_argument("--format",choices=["json","markdown"],default="json",help="Output format; markdown presents full readable text")
    a=s.add_parser("common-search");a.add_argument("query",nargs="?",default="");a.add_argument("--scope",choices=("claim","report","semantic","observation","source","author","round","category"),default="claim");a.add_argument("--limit",type=int,default=20);a.add_argument("--offset",type=int,default=0);a.add_argument("--history",action="store_true")
    a=s.add_parser("common-show");a.add_argument("kind");a.add_argument("id")
    a=s.add_parser("common-index");a.add_argument("--limit",type=int,default=60);a.add_argument("--offset",type=int,default=0)
    a=s.add_parser("round");a.add_argument("seq",type=int)
    a=s.add_parser("semantic");a.add_argument("id");a.add_argument("--seq",type=int)
    a=s.add_parser("search");a.add_argument("query",nargs="?",default="");a.add_argument("--scope",choices=["claim","report","observation","semantic","source","author","legacy"],default="claim");a.add_argument("--category");a.add_argument("--limit",type=int,default=20);a.add_argument("--offset",type=int,default=0)
    a.add_argument("--also",action="append",default=[],help="Require another OR group within the same result. Repeatable.")
    for name in ("pilot-commit","round-commit"):
        a=s.add_parser(name);a.add_argument("--run",required=True)
    a=s.add_parser("bootstrap-research");a.add_argument("--run",required=True)
    a=s.add_parser("export");a.add_argument("--out",required=True)
    a=s.add_parser("backup");a.add_argument("--out",required=True)
    a=s.add_parser("packet");a.add_argument("--repo",required=True);a.add_argument("--run",required=True);a.add_argument("--role",choices=["research","review"],required=True);a.add_argument("--stage",choices=["pilot","formal","synthesis","promotion"],required=True);a.add_argument("--out",required=True)
    a=p.parse_args()
    if a.cmd != "packet" and not a.db:
        p.error("--db is required for this command")
    if a.cmd=="init":return init(a.db,a.repo,a.snapshot)
    if a.cmd=="packet":
        from packet import build
        return build(Path(a.repo).resolve(),Path(a.run).resolve(),a.role,a.stage,Path(a.out).resolve(),db=Path(a.db).resolve() if a.db else None)
    with connect(a.db,a.cmd in ("pilot-commit","round-commit")) as c:
        result=execute(c,a)
        if a.read_log and a.cmd in {"search","thread","block","legacy","claim","observation","semantic","report","trace","round","categories","common-search","common-show","common-index"}:
            record={"utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"base":latest(c),
                    "request":{k:v for k,v in vars(a).items() if k not in {"db","read_log"}}}
            if a.cmd in ("search","common-search"):
                record["matches"]=[{k:v for k,v in x.items() if k in {"id","seq","version","record_id","thread","ref"}} for x in result]
            elif isinstance(result,dict):
                record["resolved"]={k:result[k] for k in ("id","seq","version","record_id","thread","ref") if k in result}
            with a.read_log.open("a",encoding="utf-8") as log:
                log.write(json.dumps(record,ensure_ascii=False)+"\n")
        return result

def execute(c,a):
    if a.cmd in ("common-search","common-show","common-index"):
        with common_catalog(db_path(c)) as cat:
            if a.cmd=="common-search":return cat.search(a.scope,a.query,a.offset,a.limit,history=a.history)
            if a.cmd=="common-show":return cat.show(a.kind,a.id)
            return cat.index(limit=a.limit,offset=a.offset)
    if a.cmd=="status":return status(c)
    if a.cmd=="categories":return categories(c)
    if a.cmd=="prepare-pilot":return prepare_pilot(c,a.n,a.out,a.include,a.from_plan,a.previous_run)
    if a.cmd=="prepare-promotion":return prepare_promotion(c,a.out,a.from_seq,a.to_seq)
    if a.cmd=="prepare-round":return prepare_round(c,a.out,a.thread,a.question,a.reports)
    if a.cmd=="bootstrap-research":return bootstrap_research_checkpoint(a.run)
    if a.cmd=="thread":
        parts=get_thread(c,a.id)
        return thread_markdown(a.id,parts) if a.format=="markdown" else parts
    if a.cmd=="block":
        x=one(c,"SELECT * FROM blocks WHERE id=?",(a.id,));require(x,"Unknown block");return x
    if a.cmd=="legacy":
        x=one(c,"SELECT * FROM legacy WHERE id=?",(a.id,));require(x,"Unknown legacy record");return dict(x,raw=json.loads(x["raw"]))
    if a.cmd=="claim":return claim_detail(c,a.id)
    if a.cmd=="observation":return observation_detail(c,a.id)
    if a.cmd=="semantic":return semantic_detail(c,a.id,a.seq)
    if a.cmd=="report":
        report=report_detail(c,a.id)
        return report_markdown(report) if a.format=="markdown" else report
    if a.cmd=="trace":return trace(c,a.id)
    if a.cmd=="round":return round_data(c,a.seq)
    if a.cmd=="search":return find(c,a.query,a.scope,a.category,a.limit,a.offset,a.also)
    if a.cmd=="pilot-commit":return commit(c,a.run,True)
    if a.cmd=="round-commit":return commit(c,a.run)
    if a.cmd=="export":return export(c,a.out)
    if a.cmd=="backup":return backup(c,a.out)
if __name__=="__main__":
    try:
        result=main()
        if isinstance(result,str):
            sys.stdout.write(result)
            if not result.endswith("\n"):sys.stdout.write("\n")
        else:print(dump(result))
    except (ValueError,KeyError,OSError,sqlite3.Error) as e:
        print("DATA TOOL:",e,file=sys.stderr);sys.exit(2)
