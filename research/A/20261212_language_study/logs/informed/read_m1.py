"""Display substantive first judgments or complete texts, in article/comment order."""
import sys,json,pathlib
mode=sys.argv[1]
for sid in sys.argv[2:]:
    path=pathlib.Path(f"outputs/primary/{sid}.first.json" if mode=="first" else f"inputs/{sid}.json")
    obj=json.loads(path.read_text())
    print(sid)
    if mode=="first":
        for k,v in obj.items():
            if k in ("read_sources","article_sha256","source_sha","input_sha256","cost"):continue
            if k!="claims": print(k,v)
            else:
                for claim in v:
                    print(" ".join(str(value) for key,value in claim.items() if key!="evidence")," | ".join((e["source_id"].split("-")[-1] if ":" in e["source_id"] else "A")+("T" if e.get("field")=="title" else "")+":"+e["quote"] for e in claim["evidence"]))
    else:
        for i,record in enumerate([obj["article"]]+obj["comments"]):
            meta=json.loads(record["meta"])
            if i:
                sm=meta["speaker_metadata"]
                meta=[meta["parent_comment_id"],sm["is_author"],sm["masked_nickname_hash"],sm["sub_comment_count"]]
            print(i,record["year"],meta,record["title"])
            print(record["text"])
