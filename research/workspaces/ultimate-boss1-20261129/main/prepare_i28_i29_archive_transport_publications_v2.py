"""Prepare new immutable transport editions; do not modify any old frozen file.

The complete canonical mathematical bodies and all mathematical object fields
are unchanged. Direct Git evidence is the exact lossless archive rather than
an intentionally untracked materialized member. Ordinary exact-version review,
registration and checkpoint gates still apply.
"""
from pathlib import Path
import copy
import hashlib
import json
import tarfile

ROOT=Path(__file__).resolve().parents[4]
BASE=Path("research/workspaces/ultimate-boss1-20261129")
REC=BASE/"records"
RAW=BASE/"independent/round028.md"
RAW_SHA="5b15cbfe3078c5caa352fd85cacc353391e4422ea49fdeb6eeeacbd3364bc11d"


def ref(path):
    return {"path":str(path),"sha256":hashlib.sha256((ROOT/path).read_bytes()).hexdigest()}


def read(path):
    return json.loads((ROOT/path).read_text())


def put(path,data):
    data=data if isinstance(data,bytes) else data.encode()
    if (ROOT/path).exists():
        assert (ROOT/path).read_bytes()==data,("Refuse to change prepared bytes",path)
    else:
        (ROOT/path).parent.mkdir(parents=True,exist_ok=True)
        (ROOT/path).write_bytes(data)


def put_json(path,data):
    put(path,json.dumps(data,indent=2)+"\n")


def unique(refs):
    out=[]
    for r in refs:
        if r not in out:out.append(r)
    return out


def main():
    archive=REC/"round028_frozen_trailing_newline_exact_sources.tar.gz"
    inventory=REC/"round028_frozen_trailing_newline_transport.json"
    restorer=BASE/"main/materialize_round028_exact_sources.py"
    transport=read(inventory)
    assert ref(archive)=={k:transport["archive"][k] for k in ("path","sha256")}
    with tarfile.open(ROOT/archive,"r:gz") as stream:
        members={m.name:stream.extractfile(m).read() for m in stream.getmembers()}
    assert len(members)==3
    assert all(hashlib.sha256(b).hexdigest()==RAW_SHA and len(b)==35477 for b in members.values())
    assert members[str(RAW)]==(ROOT/RAW).read_bytes()
    archive_refs=[ref(p) for p in (archive,inventory,restorer)]
    registry=read("research/registry.json")
    existing={m["path"]:m for m in registry["materials"]}
    objects={o["object_id"]:o for o in registry["objects"]}
    packages=read(REC/"reviewed_r25_r29_publications_freezes.json")
    selected=[p for p in packages if p["key"] in (
        "k3_singular_hyperplane_coupled_lattices","k3_swapped_normal_global_presentation")]
    out=[]
    for package in selected:
        key=package["key"]
        oldbatch=read(package["batch"])
        oldobj,=oldbatch["objects"]
        oid=oldobj["object_id"]
        assert objects[oid]==oldobj and oldobj["version"]==1
        oldartifact=read(package["artifact_receipt"]["path"])
        oldedge=read(package["edge"])
        oldreview=read(REC/(key+"_publication_v1_review_receipt.json"))
        assert oldobj["body"]==package["canonical_ref"]
        newedge=Path(package["edge"]).with_name(Path(package["edge"]).stem+"_archive_v2.json")
        manifestpath=REC/(key+"_publication_archive_v2_transport_manifest.json")
        manifest={
            "purpose":"Exact complete-proof archive transport correction; no mathematical claim changes.",
            "object_id":oid,"old_object_version":1,"new_object_version":2,
            "old_registration_ref":ref(Path(package["batch"])),
            "unchanged_canonical_body_ref":oldobj["body"],
            "old_publication_freeze_ref":package["freeze_receipt"],
            "old_publication_review_ref":oldreview,
            "old_materialized_source_ref":{"path":str(RAW),"sha256":RAW_SHA},
            "archive_ref":ref(archive),"inventory_ref":ref(inventory),"restorer_ref":ref(restorer),
            "archived_source_bytes":35477,
            "all_three_exact_members":[{"path":p,"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()}
                                       for p,b in members.items()],
            "object_change_allowlist":["version","evidence"],
            "evidence_change":"Replace the direct materialized raw-source path with the committed exact archive, its inventory and missing-only restorer; add this transport manifest. Preserve every other reference and existing material owner.",
            "active_edge_replacement":{"old_ref":ref(Path(package["edge"])),
                                       "new_path":str(newedge),
                                       "reason":"Object version/evidence pins change; preserve the old immutable edge file, replace only its active registry listing by the new context-only edge."},
            "historical_record_policy":"All source, artifact, freeze, review, old batch and old edge files stay immutable and recoverable. The old failed publication attempt remains recorded.",
            "scope":"No new proof, no changed model/quantifiers/body, no parent discharge, no whitespace or approval gate modification."
        }
        put_json(manifestpath,manifest)
        obj=copy.deepcopy(oldobj)
        obj["version"]=2
        obj["evidence"]=unique([r for r in obj["evidence"] if r["path"]!=str(RAW)]
                               +archive_refs+[ref(manifestpath)])
        assert {k:v for k,v in obj.items() if k not in ("version","evidence")}=={
            k:v for k,v in oldobj.items() if k not in ("version","evidence")}
        materials=copy.deepcopy(oldbatch["materials"])
        paths={m["path"]:m for m in materials}
        for reference in archive_refs+[ref(manifestpath)]:
            if reference["path"] in paths:
                assert paths[reference["path"]]["sha256"]==reference["sha256"]
                paths[reference["path"]]["object_ids"]=list(dict.fromkeys(
                    paths[reference["path"]]["object_ids"]+[oid]))
            else:
                prior=existing.get(reference["path"])
                if prior:
                    assert prior["sha256"]==reference["sha256"]
                    material=copy.deepcopy(prior)
                    material["object_ids"]=list(dict.fromkeys(material["object_ids"]+[oid]))
                else:
                    material={**reference,"disposition":"attachment","object_ids":[oid],
                              "reason":"Exact archived original proof and immutable transport provenance for this scoped publication."}
                materials.append(material);paths[reference["path"]]=material
        batch={**oldbatch,"objects":[obj],"materials":materials}
        batchpath=REC/(key+"_publication_archive_v2_registration.json")
        put_json(batchpath,batch)
        edge=copy.deepcopy(oldedge)
        edge["edge_id"]+="-archive-v2"
        edge["review_note"]+=" Archive transport edition: mathematical body and scope unchanged; the old immutable context edge remains historical."
        for k in ("endpoint_pins","evidence_pins","review_digest"):edge.pop(k,None)
        put_json(newedge,edge)
        notepath=BASE/"main"/(key+"_publication_archive_v2.md")
        note=(
            "# Exact archive transport edition of "+oldobj["title"]+"\n\n"
            "The complete canonical proof, model, assumptions, statement, quantifiers, remaining conditions and source-bearing reviews are unchanged. "
            "The original publication comparison remains a valid mathematical and byte-copy history, but its direct raw-source Git reference blocked the normal final-commit gate. "
            "This new edition uses the already committed lossless archive as the direct evidence for the exact 35,477-byte original I28 proof. "
            "The archive also preserves the two historical immutable source copies, all with SHA256 "+RAW_SHA+".\n\n"
            "The object has version two solely because its evidence references change. All other object fields, including its complete canonical body hash, are identical. "
            "The transport manifest specifies the exact old and new evidence and active context-edge replacement. All old files remain unchanged. "
            "A new different-author exact-version comparison is mandatory before registration. "
            "Main will use the ordinary promote/register/edge-check/check/build/checkpoint gates, preserving every material owner and all unrelated objects. "
            "The parent MKC-ULTIMATE remains OPEN.\n\n"
            "Canonical proof: "+oldobj["body"]["path"]+"\n\n"
            "Transport manifest: "+str(manifestpath)+"\n\n"
            "The complete original text is recoverable from the archive without normalizing any byte. "
            "For I28 it is also wholly retained, with only recorded reversible local-link relocation, inside the unchanged canonical proof before its footer. "
            "For I29 the complete unchanged I29 proof retains I28 as a historical input; the same exact archive pays that input. "
            "This edition adds no mathematical round.\n")
        put(notepath,note)
        art=copy.deepcopy(oldartifact)
        for k in ("artifact_ref","line_event_id"):art.pop(k,None)
        art["note_ref"]=ref(notepath)
        art["kind"]="Exact complete mathematical publication with immutable archive transport, edition two"
        art["evidence_refs"]=unique(
            [r for r in art["evidence_refs"] if r["path"]!=str(RAW)]
            +archive_refs+[ref(manifestpath),ref(Path(package["artifact_receipt"]["path"])),
                           ref(Path(package["freeze_receipt"]["path"])),
                           ref(Path(oldreview["path"])),oldartifact["note_ref"],
                           ref(Path(package["batch"])),ref(Path(package["edge"]))])
        art["publication_refs"]=[ref(batchpath),ref(newedge)]
        artpath=REC/("artifact_"+key+"_publication_archive_v2.json")
        put_json(artpath,art)
        out.append({"key":key,"artifact_id":art["artifact_id"],"artifact_record":str(artpath),
                    "freeze_id":art["artifact_id"]+"-REV2","batch":str(batchpath),
                    "edge":str(newedge),"old_edge":package["edge"],"transport_manifest":str(manifestpath),
                    "canonical_ref":obj["body"],"old_package":package,
                    "new_object_version":2})
    put_json(REC/"i28_i29_archive_transport_v2_preparation.json",out)
    print(json.dumps([{"key":p["key"],"artifact":p["artifact_record"],"version":2} for p in out],indent=2))


if __name__=="__main__":main()
