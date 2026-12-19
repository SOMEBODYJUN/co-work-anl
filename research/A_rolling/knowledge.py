#!/usr/bin/env python3
"""SQLite knowledge storage, retrieval, round preparation and Markdown export."""
import argparse, hashlib, json, re, sqlite3, sys, tempfile, zipfile, os, datetime
from pathlib import Path
from collections import defaultdict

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
    c=sqlite3.connect(p.as_uri()+("?mode=rw" if write else "?mode=ro"),uri=True)
    c.row_factory=sqlite3.Row
    c.execute("PRAGMA foreign_keys=ON")
    return c
def meta(c,k):
    r=c.execute("SELECT value FROM meta WHERE key=?",(k,)).fetchone()
    return json.loads(r[0]) if r else None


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
def one(c,q,a=()):
    row=c.execute(q,a).fetchone()
    return dict(row) if row is not None else None
def latest(c):
    return c.execute("SELECT coalesce(max(seq),-1) FROM rounds").fetchone()[0]
def head(c,table,id):
    return one(c,f"SELECT * FROM current_{table} WHERE id=?",(id,))
def version(c,table,ref):
    if "@" in ref:
        key,v=ref.rsplit("@",1)
        row=one(c,f"SELECT * FROM {table} WHERE id=? AND version=?",(key,int(v)))
    else: row=head(c,table,ref)
    require(row,"Unknown "+table+" reference: "+ref)
    return row
def evidence(c,kind,id,v,text):
    for block in dict.fromkeys(SRC.findall(text)):
        c.execute("INSERT OR IGNORE INTO evidence VALUES(?,?,?,?)",(kind,str(id),v,block))
def dependencies(c,id,v,body):
    for dep,dv in dict.fromkeys(REP.findall(body)):
        c.execute("INSERT OR IGNORE INTO report_dependencies VALUES(?,?,?,?)",(id,v,dep,int(dv)))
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
def categories(c):
    return [dict(id=x["id"],**json.loads(x["detail"])) for x in records(c,"SELECT * FROM categories ORDER BY id")]
def status(c):
    return {"source_counts":records(c,"SELECT kind,count(*) AS n FROM sources GROUP BY kind"),
        "blocks":c.execute("SELECT count(*) FROM blocks").fetchone()[0],
        "legacy_records":c.execute("SELECT count(*) FROM legacy").fetchone()[0],
        "semantic_records":c.execute("SELECT count(*) FROM semantic_records").fetchone()[0],
        "categories":c.execute("SELECT count(*) FROM categories").fetchone()[0],
        "current_claims":c.execute("SELECT count(*) FROM current_claims").fetchone()[0],
        "report_versions":c.execute("SELECT count(*) FROM reports").fetchone()[0],
        "last_round":latest(c),
        "completed_articles":c.execute("SELECT count(*) FROM rounds WHERE kind='article'").fetchone()[0],
        "origin":meta(c,"origin"),"missing_legacy_files":meta(c,"missing_legacy_files")}
def write_thread(c,tid,folder):
    parts=get_thread(c,tid)
    folder.mkdir(parents=True,exist_ok=True)
    save(folder/"thread.json",{"thread":tid,"parts":parts})
    lines=[f"# Thread {tid}\n"]
    for p in parts:
        s=p["source"]
        md={k:v for k,v in s.items() if k not in ("title","text","sha")}
        lines.append("\n## "+s["source_id"]+"\n\nMetadata: "+json.dumps(md,ensure_ascii=False)+"\n")
        for b in p["blocks"]:lines.append(f"\n[{b['id']}]\n{b['text']}\n")
    (folder/"thread.md").write_text("".join(lines),encoding="utf-8")
    return {"parts":len(parts),"blocks":sum(len(p["blocks"]) for p in parts)}
def prepare_pilot(c,n,out,includes,prior=None):
    out=Path(out);require(not out.exists(),"Choose a new output directory")
    require(latest(c)==-1,"Initial dictionary has already been committed")
    require(n>0,"Sample size must be positive")
    stats=sample_stats(c)
    ids=[x["id"] for x in load(prior)["threads"]] if prior else pick(stats,n)
    for t in includes:
        require(t in stats,"Unknown thread "+t)
        if t not in ids:ids.append(t)
    (out/"input").mkdir(parents=True)
    manifest={"kind":"pilot","base":-1,"threads":[]}
    for i,t in enumerate(ids,1):
        d=out/"input"/f"{i:03d}"
        counts=write_thread(c,t,d)
        manifest["threads"].append(dict(stats[t],path=str(d.relative_to(out)),**counts))
    save(out/"input.json",manifest)
    save(out/"input"/"manifest.json",manifest)
    save(out/"input"/"claims.json",records(c,"SELECT id,version,title,summary,report_id,report_version FROM current_claims ORDER BY id"))
    return {"folder":str(out),"threads":len(ids)}
def round_data(c,seq):
    row=one(c,"SELECT * FROM rounds WHERE seq=?",(seq,))
    require(row,"No such round")
    for k in ("input","artifacts","changes","handoff"):row[k]=json.loads(row[k])
    return row
def prepare_round(c,out,thread=None,question=None,reports=None):
    base=latest(c);require(base>=0,"Complete pilot first")
    out=Path(out)
    require(not out.exists(),"Use existing prepared directory to resume, or choose a new one")
    refs=[]
    if question:
        require(reports,"Synthesis needs selected report references")
        refs=[f"{x['id']}@{x['version']}" for x in (version(c,"reports",v) for v in reports)]
        kind="synthesis";task=question;thread=None
    else:
        row=one(c,"SELECT id FROM sources WHERE kind='article' AND id NOT IN (SELECT thread FROM rounds WHERE kind='article') ORDER BY ordinal LIMIT 1")
        if row is None:return {"done":True,"message":"All queued threads committed"}
        require(thread is None or thread==row["id"],"Use next uncommitted article in queue: "+row["id"])
        thread=row["id"];kind="article";task=thread
    (out/"input").mkdir(parents=True)
    prior=round_data(c,base)
    manifest={"kind":kind,"base":base,"seq":base+1,"thread":thread,"question":question,"reports":refs,"task":task}
    save(out/"input.json",manifest)
    if thread:write_thread(c,thread,out/"input")
    else:
        (out/"input"/"reports").mkdir()
        for i,ref in enumerate(refs,1):
            rr=version(c,"reports",ref)
            (out/"input"/"reports"/f"{i:03d}.md").write_text(f"Report {ref}\n\n"+rr["body"],encoding="utf-8")
    save(out/"input"/"categories.json",categories(c))
    last_article=one(c,"SELECT seq,thread,handoff,changes FROM rounds WHERE kind='article' ORDER BY seq DESC LIMIT 1")
    if last_article:
        for key in ("handoff","changes"):last_article[key]=json.loads(last_article[key])
        save(out/"input"/"last_article.json",last_article)
    # Make the preceding research and review directly available.
    save(out/"input"/"previous.json",{"seq":base,"kind":prior["kind"],"task":prior["task"],"handoff":prior["handoff"],"changes":prior["changes"],"artifacts":list(prior["artifacts"])})
    (out/"input"/"previous").mkdir()
    for name,body in prior["artifacts"].items():
        f=out/"input"/"previous"/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(body,encoding="utf-8")
    return {"folder":str(out),**manifest}
def find(c,query,scope,category=None,limit=20,offset=0):
    terms=[x.strip() for x in query.split("|") if x.strip()]
    params=[];where=[]
    if scope=="source":
        sql="SELECT b.id,s.thread,b.text AS content FROM blocks b JOIN sources s ON s.id=b.source";col="b.text"
    elif scope=="author":
        sql="SELECT s.id,s.thread,s.raw AS content FROM sources s";col="s.raw"
    elif scope=="legacy":
        sql="SELECT id,path,raw AS content FROM legacy";col="raw"
    elif scope=="report":
        sql="SELECT id,version,title,title||' '||body AS content FROM current_reports";col="title||' '||body"
        if category:
            where.append("id IN (SELECT c.report_id FROM current_claims c JOIN claim_categories k ON k.id=c.id AND k.version=c.version WHERE k.category=? UNION SELECT c.report_id FROM current_claims c JOIN observation_claims k ON c.id=k.claim JOIN observation_categories o ON o.observation=k.observation WHERE o.category=?)");params.extend([category,category])
    elif scope=="observation":
        sql="SELECT o.id,o.seq,o.text AS content FROM observations o";col="o.text"
        if category:where.append("o.id IN (SELECT observation FROM observation_categories WHERE category=?)");params.append(category)
    elif scope=="semantic":
        # Semantic records retain open-ended discoveries as JSON. Search both
        # the human-readable text and the preserved structured payload.
        sql="SELECT record_id,seq,kind,text||' '||data AS content FROM semantic_records";col="kind||' '||text||' '||data"
    else:
        sql="SELECT c.id,c.version,c.title,c.summary AS content,c.report_id,c.report_version FROM current_claims c";col="c.title||' '||c.summary"
        if category:
            # New observations may associate a previously uncategorized legacy claim.
            where.append("(EXISTS(SELECT 1 FROM claim_categories k WHERE k.id=c.id AND k.version=c.version AND k.category=?) OR EXISTS(SELECT 1 FROM observation_claims oc JOIN observation_categories o ON o.observation=oc.observation WHERE oc.claim=c.id AND o.category=?))")
            params.extend([category,category])
    if terms:
        where.append("("+" OR ".join("instr(lower("+col+"),lower(?))>0" for _ in terms)+")")
        params.extend(terms)
    if where:sql+=" WHERE "+" AND ".join(where)
    sql+=" ORDER BY 1 LIMIT ? OFFSET ?";params.extend([max(1,min(limit,500)),max(0,offset)])
    rows=records(c,sql,params)
    for x in rows:
        t=x.pop("content");hits=[t.lower().find(y.lower()) for y in terms]
        pos=min((i for i in hits if i>=0),default=0);x["excerpt"]=t[max(0,pos-100):pos+700]
    return rows
def claim_detail(c,ref):
    x=version(c,"claims",ref)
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
    x["dependencies"]=records(c,"SELECT dep_id,dep_version FROM report_dependencies WHERE id=? AND version=?",(x["id"],x["version"]))
    x["evidence"]=records(c,"SELECT block FROM evidence WHERE kind='report' AND id=? AND version=?",(x["id"],x["version"]))
    return x
def resolve(ref,aliases):return aliases.get(ref,ref)
def allocate(c,items,table,prefix,aliases):
    # Assign persistent identifiers to locally named objects.
    existing={x[0] for x in c.execute(f"SELECT DISTINCT id FROM {table}")}
    i=max((int(x[len(prefix):]) for x in existing if x.startswith(prefix) and x[len(prefix):].isdigit()),default=0)
    for x in items:
        ref=x["ref"]
        if ref.startswith("@"):
            require(ref not in aliases,"Repeated local reference "+ref)
            i+=1;aliases[ref]=prefix+f"{i:06d}"
        else:require(ref in existing,"Unknown existing ID "+ref)
def resolve_handoff(value,aliases):
    if isinstance(value,str):
        return re.sub(r"@[A-Za-z0-9_.-]+",lambda m:aliases.get(m.group(0),m.group(0)),value)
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
        if old:
            c.execute("UPDATE categories SET name=?,definition=?,detail=?,seq=? WHERE id=?",(name,definition,json.dumps(d,ensure_ascii=False),seq,cid))
        else:c.execute("INSERT INTO categories VALUES(?,?,?,?,?)",(cid,name,definition,json.dumps(d,ensure_ascii=False),seq))
        c.execute("INSERT INTO category_history VALUES(?,?,?)",(cid,seq,json.dumps(d,ensure_ascii=False)))
def read_artifacts(folder):
    files=["research.md","review.md","decision.json"]
    data={}
    for name in files:
        p=folder/name
        require(p.is_file(),"Missing deliverable: "+name)
        data[name]=p.read_text(encoding="utf-8")
    # Papers are written as ordinary Markdown documents.
    d=json.loads(data["decision.json"])
    for report in d.get("reports",[]):
        if "file" in report:
            name=report["file"]
            path=(folder/name).resolve()
            require(path.is_relative_to(folder.resolve()),"Report file must be inside this round")
            data[name]=path.read_text(encoding="utf-8")
    for draft in sorted((folder/"drafts").rglob("*.md")):
        if draft.is_file():
            data[draft.relative_to(folder).as_posix()]=draft.read_text(encoding="utf-8")
    for name in ("experience.md","run_log.md"):
        if (folder/name).is_file():data[name]=(folder/name).read_text(encoding="utf-8")
    return data
def commit(c,folder,pilot=False):
    folder=Path(folder).resolve();inp=load(folder/"input.json")
    artifacts=read_artifacts(folder)
    decision=json.loads(artifacts["decision.json"])
    digest=sha(json.dumps({"input":inp,"artifacts":artifacts},sort_keys=True,ensure_ascii=False).encode())
    seq=0 if pilot else inp["seq"]
    prior=one(c,"SELECT digest,changes FROM rounds WHERE seq=?",(seq,))
    if prior:
        require(prior["digest"]==digest,"This round already exists with different artifacts; retain it")
        receipt=json.loads(prior["changes"]);save(folder/"receipt.json",receipt);return receipt
    aliases={}
    cats=decision.get("categories",[])
    if pilot:
        require(inp["kind"]=="pilot","Use pilot folder")
        # Assign keys to the initial dictionary.
        cats=[dict(x,ref=x.get("ref",f"@pilot{i}")) for i,x in enumerate(cats,1)]
        require(cats,"Pilot dictionary is empty")
    reps=decision.get("reports",[]) if not pilot else []
    claims=decision.get("claims",[]) if not pilot else []
    obs=decision.get("observations",[]) if not pilot else []
    # Pilot may preserve open discoveries too. The initial category dictionary
    # is only one output of pilot, and must not force the other observations
    # into a closed vocabulary.
    semantic=decision.get("semantic_records",[])
    require(isinstance(semantic,list),"semantic_records must be an array")
    for x in semantic:
        require(isinstance(x,dict),"Each semantic record must be an object")
        require(isinstance(x.get("id"),str) and x["id"],"Each semantic record needs a non-empty id")
        require(isinstance(x.get("kind"),str) and x["kind"],"Each semantic record needs a non-empty kind")
        require(isinstance(x.get("text"),str),"Each semantic record needs text")
    changes={"seq":seq,"kind":inp["kind"],"aliases":aliases,"categories":[],"reports":[],"claims":[],"observations":len(obs)}
    with c:
        c.execute("BEGIN IMMEDIATE")
        require(latest(c)==inp["base"],"Knowledge changed since preparation; do not overwrite committed knowledge")
        require(pilot==(inp["kind"]=="pilot"),"Wrong commit command")
        allocate(c,cats,"categories","CAT-",aliases)
        allocate(c,reps,"reports","R-",aliases)
        allocate(c,claims,"claims","C-",aliases)
        handoff=resolve_handoff(decision.get("handoff",decision.get("notes","")),aliases)
        # Publish one coherent knowledge revision.
        c.execute("INSERT INTO rounds VALUES(?,?,?,?,?,?,?,?,?,?,?)",(seq,inp["kind"],inp.get("thread"),inp.get("task","pilot"),str(folder),json.dumps(inp,ensure_ascii=False),json.dumps(artifacts,ensure_ascii=False),json.dumps(changes,ensure_ascii=False),json.dumps(handoff,ensure_ascii=False),digest,datetime.datetime.now(datetime.timezone.utc).isoformat()))
        cat_write(c,cats,seq,aliases)
        changes["categories"]=[resolve(x["ref"],aliases) for x in cats]
        pending=[]
        for x in reps:
            rid=resolve(x["ref"],aliases);old=head(c,"reports",rid)
            v=old["version"]+1 if old else 1
            title=x.get("title",old["title"] if old else rid);body=artifacts[x["file"]] if "file" in x else x["body"]
            # Resolve local report references.
            # Resolve [report:@alias] to their version 1; existing report dependencies use exact version.
            body=re.sub(r"\[report:(@[\w.-]+)\]",lambda m:f"[report:{resolve(m[1],aliases)}@1]",body)
            c.execute("INSERT INTO reports VALUES(?,?,?,?,?)",(rid,v,title,body,seq))
            pending.append((rid,v,body));changes["reports"].append(f"{rid}@{v}")
        for rid,v,body in pending:
            evidence(c,"report",rid,v,body);dependencies(c,rid,v,body)
        for x in claims:
            cid=resolve(x["ref"],aliases);old=head(c,"claims",cid)
            title=x.get("title",old["title"] if old else cid)
            summary=x.get("summary",old["summary"] if old else "")
            if "report" in x:rr=version(c,"reports",resolve(x["report"],aliases))
            elif old:rr=version(c,"reports",f"{old['report_id']}@{old['report_version']}")
            else:raise ValueError("New claim needs a report: "+cid)
            v=old["version"]+1 if old else 1
            c.execute("INSERT INTO claims VALUES(?,?,?,?,?,?,?)",(cid,v,title,summary,rr["id"],rr["version"],seq))
            cc=x.get("categories")
            if cc is None and old:cc=[y["category"] for y in records(c,"SELECT category FROM claim_categories WHERE id=? AND version=?",(cid,old["version"]))]
            for cat in dict.fromkeys(cc or []):
                c.execute("INSERT INTO claim_categories VALUES(?,?,?)",(cid,v,resolve(cat,aliases)))
            changes["claims"].append(f"{cid}@{v}")
        for x in obs:
            oid=c.execute("INSERT INTO observations(seq,text) VALUES(?,?)",(seq,x["text"])).lastrowid
            evidence(c,"observation",oid,1,x["text"])
            for cat in dict.fromkeys(x.get("categories",[])):c.execute("INSERT INTO observation_categories VALUES(?,?)",(oid,resolve(cat,aliases)))
            for ref in dict.fromkeys(x.get("claims",[])):
                cid=resolve(ref,aliases);require(head(c,"claims",cid),"Unknown claim: "+cid)
                c.execute("INSERT INTO observation_claims VALUES(?,?)",(oid,cid))
        # Keep exploratory semantic records in a deliberately open JSON
        # envelope. Stable tables can be populated later after repeated
        # evidence makes a concept worth promoting.
        for x in semantic:
            rid=x["id"]
            payload={k:v for k,v in x.items() if k not in ("id","kind","text")}
            c.execute("INSERT INTO semantic_records VALUES(?,?,?,?,?)",
                      (seq,rid,x["kind"],x["text"],json.dumps(payload,ensure_ascii=False)))
        changes["semantic_records"]=[x["id"] for x in semantic]
        for x in decision.get("relations",[]) if not pilot else []:
            a=resolve(x["from"],aliases);b=resolve(x["to"],aliases)
            require(head(c,"claims",a) and head(c,"claims",b),"Unknown relation claim")
            c.execute("INSERT INTO relations VALUES(?,?,?,?,?)",(seq,a,b,x["type"],x.get("note","")))
        c.execute("UPDATE rounds SET changes=? WHERE seq=?",(json.dumps(changes,ensure_ascii=False),seq))
    save(folder/"receipt.json",changes)
    return changes
def trace(c,ref):
    root=version(c,"reports",ref)
    q="""WITH RECURSIVE tree(id,v) AS (
       SELECT ?,? UNION
       SELECT d.dep_id,d.dep_version FROM report_dependencies d JOIN tree t ON d.id=t.id AND d.version=t.v
    ) """
    args=(root["id"],root["version"])
    reports=records(c,q+"SELECT id,v AS version FROM tree ORDER BY id,v",args)
    blocks=records(c,q+"SELECT DISTINCT e.block,b.source,s.thread FROM tree t JOIN evidence e ON e.kind='report' AND e.id=t.id AND e.version=t.v JOIN blocks b ON b.id=e.block JOIN sources s ON s.id=b.source ORDER BY e.block",args)
    return {"report":ref,"dependencies_including_root":reports,"original_blocks":blocks,"note":"Unique source blocks, not counts of independent persons or events."}
def safe_name(s):return re.sub(r"[^a-zA-Z0-9_.-]","_",s)[:100]+"_"+sha(s.encode())[:10]
def export(c,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    (out/"reports").mkdir(exist_ok=True);(out/"sources").mkdir(exist_ok=True);(out/"rounds").mkdir(exist_ok=True)
    def source_url(block):
        b=one(c,"SELECT * FROM blocks WHERE id=?",(block,))
        if not b:return "[unresolved source: "+block+"]"
        name=safe_name(b["source"])+".md";p=out/"sources"/name
        if not p.exists():
            src=one(c,"SELECT * FROM sources WHERE id=?",(b["source"],))
            # Fetch the particular source directly, even on a comment-heavy thread.
            part={"source":json.loads(src["raw"]),"blocks":records(c,"SELECT * FROM blocks WHERE source=? ORDER BY CASE field WHEN 'title' THEN 0 ELSE 1 END,ordinal",(b["source"],))}
            md={k:v for k,v in part["source"].items() if k not in ("title","text")}
            lines=["# "+b["source"]+"\n\n"+dump(md)+"\n"]
            for bl in part["blocks"]:lines.append(f"\n<a id='{safe_name(bl['id'])}'></a>\n\n{bl['text']}\n")
            p.write_text("".join(lines),encoding="utf-8")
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
        ref=f"{x['report_id']}@{x['report_version']}"
        lines.append(f"\n## {x['id']} · {x['title']}\n\n{x['summary']}\n\n[论证报告 {ref}](reports/{safe_name(ref)}.md)\n")
        # Linked observations include support, counterexamples, and contextual evidence.
        related=records(c,"SELECT o.seq,o.text FROM observations o JOIN observation_claims k ON k.observation=o.id WHERE k.claim=? ORDER BY o.seq",(x["id"],))
        if related:lines.append("\n**关联研究观察（含支持、反例及背景）**\n")
        for o in related:
            text=SRC.sub(lambda m:source_url(m[1]).replace("../sources/","sources/"),o["text"])
            lines.append(f"\n- K{o['seq']}: {text}\n")
    (out/"CLAIMS.md").write_text("".join(lines),encoding="utf-8")
    save(out/"claims.json",rows);save(out/"categories.json",categories(c))
    for q in records(c,"SELECT seq FROM rounds ORDER BY seq"):
        item=round_data(c,q["seq"]);save(out/"rounds"/f"K{q['seq']:06d}.json",item)
    return {"export":str(out),"claims":len(rows),"reports":c.execute("SELECT count(*) FROM reports").fetchone()[0]}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--db")
    s=p.add_subparsers(dest="cmd",required=True)
    a=s.add_parser("init");g=a.add_mutually_exclusive_group(required=True);g.add_argument("--repo");g.add_argument("--snapshot")
    for name in ("status","categories"):s.add_parser(name)
    a=s.add_parser("prepare-pilot");a.add_argument("--n",type=int,default=24);a.add_argument("--out",required=True);a.add_argument("--include",action="append",default=[]);a.add_argument("--from-plan")
    a=s.add_parser("prepare-round");a.add_argument("--out",required=True);a.add_argument("--thread");a.add_argument("--question");a.add_argument("--reports",nargs="+")
    for name in ("thread","block","legacy","claim","report","trace","observation"):
        a=s.add_parser(name);a.add_argument("id")
    a=s.add_parser("round");a.add_argument("seq",type=int)
    a=s.add_parser("search");a.add_argument("query",nargs="?",default="");a.add_argument("--scope",choices=["claim","report","observation","semantic","source","author","legacy"],default="claim");a.add_argument("--category");a.add_argument("--limit",type=int,default=20);a.add_argument("--offset",type=int,default=0)
    for name in ("pilot-commit","round-commit"):
        a=s.add_parser(name);a.add_argument("--run",required=True)
    a=s.add_parser("export");a.add_argument("--out",required=True)
    a=s.add_parser("packet");a.add_argument("--repo",required=True);a.add_argument("--run",required=True);a.add_argument("--role",choices=["research","review"],required=True);a.add_argument("--stage",choices=["pilot","formal","synthesis"],required=True);a.add_argument("--out",required=True)
    a=p.parse_args()
    if a.cmd != "packet" and not a.db:
        p.error("--db is required for this command")
    if a.cmd=="init":return init(a.db,a.repo,a.snapshot)
    if a.cmd=="packet":
        from packet import build
        return build(Path(a.repo).resolve(),Path(a.run).resolve(),a.role,a.stage,Path(a.out).resolve())
    with connect(a.db,a.cmd in ("pilot-commit","round-commit")) as c:
        if a.cmd=="status":return status(c)
        if a.cmd=="categories":return categories(c)
        if a.cmd=="prepare-pilot":return prepare_pilot(c,a.n,a.out,a.include,a.from_plan)
        if a.cmd=="prepare-round":return prepare_round(c,a.out,a.thread,a.question,a.reports)
        if a.cmd=="thread":return get_thread(c,a.id)
        if a.cmd=="block":
            x=one(c,"SELECT * FROM blocks WHERE id=?",(a.id,));require(x,"Unknown block");return x
        if a.cmd=="legacy":
            x=one(c,"SELECT * FROM legacy WHERE id=?",(a.id,));require(x,"Unknown legacy record");return dict(x,raw=json.loads(x["raw"]))
        if a.cmd=="claim":return claim_detail(c,a.id)
        if a.cmd=="observation":return observation_detail(c,a.id)
        if a.cmd=="report":return report_detail(c,a.id)
        if a.cmd=="trace":return trace(c,a.id)
        if a.cmd=="round":return round_data(c,a.seq)
        if a.cmd=="search":return find(c,a.query,a.scope,a.category,a.limit,a.offset)
        if a.cmd=="pilot-commit":return commit(c,a.run,True)
        if a.cmd=="round-commit":return commit(c,a.run)
        if a.cmd=="export":return export(c,a.out)
if __name__=="__main__":
    try:print(dump(main()))
    except (ValueError,KeyError,OSError,sqlite3.Error) as e:
        print("DATA TOOL:",e,file=sys.stderr);sys.exit(2)
