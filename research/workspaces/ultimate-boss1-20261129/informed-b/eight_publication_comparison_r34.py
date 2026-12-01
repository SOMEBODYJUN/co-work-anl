"""Byte reconstruction and ownership/claim comparison of the eight exact R34 handoff packages."""
from collections import Counter
from hashlib import sha256
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parents[4]
WORK = Path("research/workspaces/ultimate-boss1-20261129")
STUDIO = Path("research/runs/ultimate-boss1-20261129/studio")
HANDOFF = WORK/"records/reviewed_r30_r34_publications_freezes.json"
REGISTRY_BLOB = "37f4497bf3b92dbf212eaca9ba9c1cd01080ef6c"
EDITOR = "/root/mkc_joint_theta_descent_and_eight_publications_r34"
LABELS = ("I32","I33","I34","A30","A31","B30","B31","B32")
COUNTS = (53,58,66,91,89,65,76,90)
TAIL = ("\n---\n\nEnd of the complete historical source. The publication introduction and the pinned full "
        "bearing review specify its current assessed scope. The complete parent A/B/C remains OPEN.\n").encode()


def sha(data):
    return sha256(data).hexdigest()


def semantic(data):
    return sha(json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode())


def raw(path):
    return (ROOT/path).read_bytes()


def check(ref, archived=None):
    path = ref["path"]
    data = archived[path] if archived and path in archived else raw(path)
    assert sha(data) == ref["sha256"], path
    if "revision_pin" in ref:
        assert semantic(json.loads(data)) == ref["revision_pin"], path
    return data


def nested(value):
    if isinstance(value, dict):
        if "path" in value and "sha256" in value:
            yield value
        for child in value.values():
            yield from nested(child)
    if isinstance(value, list):
        for child in value:
            yield from nested(child)


def archived_sources():
    inventory_path=WORK/"records/round028_frozen_trailing_newline_transport.json"
    helper=WORK/"main/materialize_round028_exact_sources.py"
    inventory=json.loads(raw(inventory_path))
    asm=inventory["archive"]
    members={}
    with tarfile.open(fileobj=io.BytesIO(check(asm)), mode="r:gz") as stream:
        assert sorted(stream.getnames()) == sorted(x["path"] for x in inventory["members"])
        for ref in inventory["members"]:
            name=ref["path"]
            member=stream.getmember(name)
            assert member.isfile()
            body=stream.extractfile(member).read()
            assert len(body)==ref["bytes"]==35477 and sha(body)==ref["sha256"]=="5b15cbfe3078c5caa352fd85cacc353391e4422ea49fdeb6eeeacbd3364bc11d"
            assert body.endswith(b"\n\n") and not body.endswith(b"\n\n\n")
            members[name]=body
    paths=[asm["path"], str(inventory_path), str(helper)]
    # The original checkout's three historical raw files are never written. Only the disposable root is used.
    with tempfile.TemporaryDirectory(dir=ROOT.parent) as temp:
        root=Path(temp)
        for path in paths:
            dest=root/path
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(raw(path))
        cmd=[sys.executable,"-B",str(root/helper)]
        for expected in (b"restored ",b"verified "):
            run=subprocess.run(cmd,cwd=root,capture_output=True,check=True)
            assert run.stdout.count(expected)==3
        assert all((root/name).read_bytes()==data for name,data in members.items())
        name=next(iter(members))
        (root/name).write_bytes(members[name][:-1])
        run=subprocess.run(cmd,cwd=root,capture_output=True)
        assert run.returncode and (root/name).read_bytes()==members[name][:-1]
    return members, paths


def approved(ref, paths, archived):
    review=json.loads(check(ref))
    path=STUDIO/"freezes"/review["freeze_id"]/(review["freeze_revision_pin"]+".json")
    source=json.loads(raw(path))
    assert semantic(source)==review["freeze_revision_pin"]
    assert review["independent"] and review["reviewer_agent_id"] not in source["authors"]
    assert review["reviewed_content_refs"]==source["content_refs"]
    assert review["report_ref"]["path"] in paths
    assert len(check(review["report_ref"]))>2000
    for item in source["content_refs"]:
        check(item,archived)
    return review,source,json.loads(check(source["artifact_ref"]))


def archive_hits(refs, archive):
    hits=Counter()
    seen=set()
    todo=list(refs)
    while todo:
        ref=todo.pop()
        path=ref["path"]
        if path in seen or not path.endswith(".json"):
            continue
        seen.add(path)
        for child in nested(json.loads(check(ref,archive))):
            name=child["path"]
            if name in archive:
                check(child,archive)
                hits[name]+=1
            elif name.startswith(str(STUDIO)) and name.endswith(".json"):
                todo.append(child)
    return dict(sorted(hits.items()))


def review_handoff():
    data=raw(HANDOFF)
    assert len(data)==22937 and sha(data)=="fbfcdf0f7c1567db9a25ac7b6b8bc725997d5f6b5bc1d95c49d92270b11841c4"
    handoff=json.loads(data)
    registry_bytes=raw("research/registry.json")
    if sha(registry_bytes)!=handoff["registry_sha256"]:
        registry_bytes=subprocess.check_output(["git","cat-file","blob",REGISTRY_BLOB],cwd=ROOT)
    assert sha(registry_bytes)==handoff["registry_sha256"]=="748ad461a3d98aa6891a85f88306108270e6a9ed3283d81affb4ff6c54e63123"
    registry=json.loads(registry_bytes)
    parent=next(obj for obj in registry["objects"] if obj["object_id"]=="MKC-ULTIMATE")
    materials={item["path"]:item for item in registry["materials"]}
    baseline_materials=materials.copy()
    registry_ids={obj["object_id"] for obj in registry["objects"]}
    archive,archive_paths=archived_sources()
    out=[]
    for label,expected,p in zip(LABELS,COUNTS,handoff["packages"],strict=True):
        a=json.loads(check(p["artifact_receipt"]))
        f=json.loads(check(p["freeze_receipt"]))
        record=json.loads(raw(p["artifact_record"]))
        assert all(a[k]==v for k,v in record.items() if k!="note_ref")
        assert check(a["note_ref"])==check(record["note_ref"])
        assert f["authors"]==a["authors"] and EDITOR not in f["authors"]
        assert f["state"]==a["state"]=="established"
        assert not (f["application_refs"] or f["target_remaining"] or f["unpaid_obligation_ids"])
        refs=f["content_refs"]
        paths=[ref["path"] for ref in refs]
        assert len(refs)==len(set(paths))==expected
        assert refs==[a["note_ref"]]+a["evidence_refs"]+a["publication_refs"]+refs[-7:]
        assert paths[-7]==p["artifact_receipt"]["path"] and f["artifact_ref"]["path"]==paths[-7]
        total=sum(len(check(ref,archive)) for ref in refs)
        m=json.loads(raw(p["copy_manifest"]))
        assert p["copy_manifest"] in paths and m["source_retained_complete"] and m["reverse_relocation_recovers_source_byte_for_byte"]
        assert [m["source_ref"],m["canonical_ref"]]==[p["complete_source_ref"],p["canonical_ref"]]
        src,canon=check(m["source_ref"]),check(m["canonical_ref"])
        n,k=m["prefix_bytes"],m["retained_source_bytes"]
        head,body,tail=canon[:n],canon[n:n+k],canon[n+k:]
        assert [sha(v) for v in (head,body,tail)]==[m[x+"_sha256"] for x in ["prefix","retained_source","suffix"]]
        assert tail==TAIL and len(tail)==m["suffix_bytes"] and len(src)==m["source_bytes"]
        for change in reversed(m["changes"]):
            assert change["kind"]=="local-link-relocation"
            check(change["target_ref"],archive)
            for ref,k1 in ((m["source_ref"],"old"),(m["canonical_ref"],"new")):
                assert ((ROOT/ref["path"]).parent/change[k1]).resolve()==(ROOT/change["target_ref"]["path"]).resolve()
            old,new=[b"]("+change[key].encode()+b")" for key in ("old","new")]
            assert body.count(new)==change["count"] and old not in body
            body=body.replace(new,old)
        assert body==src
        assert all(m[t]["path"]==p[q] and m[t] in refs for t,q in (
            ("full_bearing_review_ref","full_bearing_review"),("effective_review_ref","source_review")))
        bearing,prior,art1=approved(m["full_bearing_review_ref"],paths,archive)
        effective,orig,art2=approved(m["effective_review_ref"],paths,archive)
        assert effective["verdict"]=="approve" and (bearing["verdict"]=="changes-required")== (label=="A30")
        assert set(orig["authors"]) <= set(f["authors"]) and EDITOR not in orig["authors"]
        assert all(t in orig["content_refs"] and check(t,archive)==src for t in m["exact_source_matches_in_approved_freeze"])
        assert m["exact_source_matches_in_approved_freeze"]
        if label=="A30":
            rev=json.loads(raw(WORK/"records/fourfold_positive_genus_two_section_revision2_exact_change.json"))
            spec=json.loads(check(rev["change_spec_ref"]))
            item,=spec["statement_replacements"]
            left,old,right=art1["statement"].partition(item["old"])
            assert len(old.encode())==207 and len(item["new"].encode())==574
            assert art2["statement"]==left+item["new"]+right
            assert [sha(t.encode()) for t in (left,right)]==[spec["unchanged_prefix_sha256"],spec["unchanged_suffix_sha256"]]
            assert art1["evidence_refs"]==art2["evidence_refs"][:59] and check(rev["original_full_source"])==body
            assert bearing["reviewer_agent_id"]==effective["reviewer_agent_id"]
        else:
            assert bearing==effective and prior==orig and art1==art2
        statement=art2["statement"]
        assert statement==m["original_approved_statement"]
        for item in m["administrative_status_edits"]:
            assert statement.count(item["old"])==item["count"]
            statement=statement.replace(item["old"],item["new"])
        assert statement==m["new_statement"]
        batch=json.loads(raw(p["batch"]))
        edge=json.loads(raw(p["edge"]))
        obj,=batch["objects"]
        owner=obj["object_id"]
        assert obj["body"]==m["canonical_ref"] and obj["scope"]==m["scope"]
        assert obj["statement"]==a["statement"]==obj["model"]+" "+statement
        assert obj["assumptions"][:2]==[obj["model"],obj["quantifiers"]]
        assert obj["evidence"]==a["evidence_refs"][1:]
        prefix_parts=["# "+obj["title"],"## Exact model",obj["model"],"## Reviewed conclusion",statement,
                      "## Quantifiers and assumptions",obj["quantifiers"],"\n".join("- "+x for x in obj["assumptions"][2:]),
                      "## Scope and unpaid work",obj["scope"],m["remaining_obligations"],"## Full proof and review provenance"]
        start="\n\n".join(prefix_parts)+"\n\n"
        assert head.decode().startswith(start)
        provenance=head.decode()[len(start):]
        assert provenance.startswith("The complete source is ") and provenance.endswith("\n\n---\n\n")
        assert all(x in provenance for x in [m["source_ref"]["path"],m["source_ref"]["sha256"],p["source_review"],
                                            p["full_bearing_review"],bearing["report_ref"]["path"],
                                            effective["reviewer_agent_id"],bearing["reviewer_agent_id"]])
        assert a["publication_refs"]==[next(v for v in refs if v["path"]==p[key]) for key in ["batch","edge"]]
        assert not batch["edge_files"]
        assert edge["source_ids"]==[owner] and edge["target_ids"]==["MKC-ULTIMATE"]
        assert edge["kind"]=="motivates" and edge["relation_mode"]=="context"
        assert edge["endpoint_pins"]=={owner:semantic(obj),"MKC-ULTIMATE":semantic(parent)}
        assert edge["explanation"]==statement and "OPEN" in edge["roles"]["MKC-ULTIMATE"]
        assert edge["review_digest"]==semantic({k:v for k,v in edge.items() if k not in ["endpoint_pins","evidence_pins","review_digest"]})
        assert edge["evidence_pins"]=={ref["path"]:sha(check(ref,archive)) for ref in edge["evidence"]}
        retained={}
        for ref in refs:
            prev=baseline_materials.get(ref["path"])
            if prev:
                assert prev["sha256"]==ref["sha256"] and set(prev["object_ids"])<=registry_ids
                retained[ref["path"]]=prev["object_ids"]
        shared=0
        for row in batch["materials"]:
            path=row["path"]
            check(row,archive)
            prev=materials.get(path)
            old_owners=set(prev["object_ids"]) if prev else set()
            assert set(row["object_ids"])==old_owners|{owner} and "MKC-ULTIMATE" not in row["object_ids"]
            assert row["disposition"]=="objects" and path in paths
            if prev:
                assert prev["sha256"]==row["sha256"]
                shared+=1
            materials[path]=row
        hits={}
        if label.startswith("I"):
            assert set(paths)>=set(archive_paths) and not set(paths)&set(archive)
            hits=archive_hits(refs,archive)
            assert set(hits)==set(archive)
        out.append(dict(label=label,freeze=p["freeze_receipt"]["revision_pin"],raw=p["freeze_receipt"]["sha256"],
                        count=expected,bytes=total,source_bytes=len(body),source_sha256=sha(body),
                        prefix_bytes=n,retained_bytes=k,suffix_bytes=len(tail),relocations=sum(x["count"] for x in m["changes"]),
                        full_bearing=bearing["verdict"],effective=effective["verdict"],
                        full_bearing_report_sha256=bearing["report_ref"]["sha256"],effective_report_sha256=effective["report_ref"]["sha256"],
                        administrative_edits=m["administrative_status_edits"],materials=len(batch["materials"]),shared_rows=shared,
                        baseline_material_rows=len(retained), full_prior_owners_semantic=semantic(retained),
                        new_material_paths=[row["path"] for row in batch["materials"]], archived_nested_ref_hits=hits))
    totals=[sum(row[key] for row in out) for key in ("count","bytes","source_bytes")]
    assert totals==[588,8110557,359674]
    return dict(handoff_sha256=sha(data),registry_baseline_sha256=sha(registry_bytes),registry_baseline_git_blob=REGISTRY_BLOB,
                archived_members=list(archive),ordered_ref_occurrences=totals[0],ordered_bytes=totals[1],recovered_source_bytes=totals[2],
                packages=out)


if __name__=="__main__":
    print(json.dumps(review_handoff(),indent=2))
