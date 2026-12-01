"""Compare five complete R35 publications on the exact preregistration registry, including nested raw transport."""
from pathlib import Path
from hashlib import sha256
import json
import runpy
import subprocess

prior=Path(__file__).with_name("eight_publication_comparison_r34.py")
assert sha256(prior.read_bytes()).hexdigest()=="b266d79a895352b39ddbbdf1e84d9cb504c258148b2d40468c4deb1e29a20f17"
generic=runpy.run_path(str(prior))
ROOT,WORK,TAIL=(generic[s] for s in ("ROOT","WORK","TAIL"))
sha,semantic,raw,check=(generic[s] for s in ("sha","semantic","raw","check"))
archived_sources,approved,archive_hits=(generic[s] for s in ("archived_sources","approved","archive_hits"))
HANDOFF=WORK/"records/reviewed_r32_r36_publications_freezes.json"
REGISTRY_BLOB="79997c7b7d2ecd3d9b06625955eaa9a6ce55adb1"
EDITOR="/root/mkc_doubly_sheared_targets_and_mixed_conductor_audit_r35"
LABELS=("I35","I36","A32","A33","B33")
COUNTS=(75,85,108,129,108)


def review_handoff():
    data=raw(HANDOFF)
    assert len(data)==14240 and sha(data)=="ecdb917ce64d1f7ef867f634231bf62ded2bef8f371370773e42ddcc5a344fc3"
    handoff=json.loads(data)
    registry_bytes=raw("research/registry.json")
    if sha(registry_bytes)!=handoff["registry_sha256"]:
        registry_bytes=subprocess.check_output(["git","cat-file","blob",REGISTRY_BLOB],cwd=ROOT)
    assert sha(registry_bytes)==handoff["registry_sha256"]=="786f8f8a17f35570b3b08763f2785ae00cc6208f9a303580fcadaef4e0c08576"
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
        packet_root=Path("research/runs/ultimate-boss1-20261129")
        state=Path("archives/morrison-kawamata-cone/state")
        auto=[f["artifact_ref"]["path"],str(WORK/"spec.json"),str(packet_root/"packet-full.json"),
              *[str(state/name) for name in ("mission_original.md","definitions.md","formulation_precision.md")],
              str(packet_root/"packet-obstacle.json")]
        explicit=[a["note_ref"]]+a["evidence_refs"]+a["publication_refs"]
        expected_paths=list(dict.fromkeys([u["path"] for u in explicit]+auto))
        assert refs[:len(explicit)]==explicit and paths==expected_paths
        assert f["artifact_ref"]["path"]==p["artifact_receipt"]["path"]
        assert semantic(json.loads(raw(auto[1])))==f["spec_pin"]
        for kind,path in (("full",auto[2]),("obstacle",auto[-1])):
            assert semantic(json.loads(raw(path)))==f["packet_pins"][kind]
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
        assert body==src and body.endswith(b"\n")
        assert all(m[t]["path"]==p[q] and m[t] in refs for t,q in (
            ("full_bearing_review_ref","full_bearing_review"),("effective_review_ref","source_review")))
        bearing,prior,art1=approved(m["full_bearing_review_ref"],paths,archive)
        effective,orig,art2=approved(m["effective_review_ref"],paths,archive)
        assert effective["verdict"]=="approve" and bearing["verdict"]=="approve"
        assert set(orig["authors"]) <= set(f["authors"]) and EDITOR not in orig["authors"]
        assert all(t in orig["content_refs"] and check(t,archive)==src for t in m["exact_source_matches_in_approved_freeze"])
        assert m["exact_source_matches_in_approved_freeze"]
        assert bearing==effective and prior==orig and art1==art2
        statement=art2["statement"]
        assert statement==m["original_approved_statement"]
        assert len(m["administrative_status_edits"])==1 and m["administrative_status_edits"][0]["count"]==1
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
        assert owner not in registry_ids and not batch["edge_files"]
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
                        prefix_bytes=n,retained_bytes=k,suffix_bytes=len(tail),relocation_rules=len(m["changes"]),relocated_occurrences=sum(x["count"] for x in m["changes"]),
                        full_bearing=bearing["verdict"],effective=effective["verdict"],
                        full_bearing_report_sha256=bearing["report_ref"]["sha256"],effective_report_sha256=effective["report_ref"]["sha256"],
                        administrative_edits=m["administrative_status_edits"],materials=len(batch["materials"]),shared_rows=shared,
                        baseline_material_rows=len(retained), full_prior_owners_semantic=semantic(retained),
                        new_material_paths=[row["path"] for row in batch["materials"]], archived_nested_ref_hits=hits))
    totals=[sum(row[key] for row in out) for key in ("count","bytes","source_bytes")]
    assert totals==[505,6624589,220268]
    assert [row["bytes"] for row in out]==[1117199,1232562,1258270,1534888,1481670]
    assert sum(row["relocation_rules"] for row in out)==31 and sum(row["relocated_occurrences"] for row in out)==33
    assert sum(row["materials"] for row in out)==len(materials)-len(baseline_materials)==40
    assert set(baseline_materials)<=set(materials)
    assert all(materials[path]==row for path,row in baseline_materials.items())
    return dict(handoff_sha256=sha(data),registry_baseline_sha256=sha(registry_bytes),registry_baseline_git_blob=REGISTRY_BLOB,
                archived_members=list(archive),ordered_ref_occurrences=totals[0],ordered_bytes=totals[1],recovered_source_bytes=totals[2],
                packages=out)


if __name__=="__main__":
    print(json.dumps(review_handoff(),indent=2))
