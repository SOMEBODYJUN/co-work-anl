"""Compare the single corrected A30 sentence to the full adverse REV1 decision."""
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
W = Path("research/workspaces/ultimate-boss1-20261129")
H = W/"records/fourfold_positive_genus_two_section_revision2_exact_change.json"


def digest(raw):
    return sha256(raw).hexdigest()


def pin(data):
    return digest(json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",",":")).encode())


def check(ref):
    data=(ROOT/ref["path"]).read_bytes()
    assert digest(data)==ref["sha256"],ref["path"]
    if "revision_pin" in ref: assert pin(json.loads(data))==ref["revision_pin"]
    return data


def run():
    h=(ROOT/H).read_bytes()
    assert digest(h)=="12b6e1c1aba2b463fb5c6fe2d8e24864974cf173aa5ba56e2f6e919feba96f9a"
    m=json.loads(h)
    old,new=(json.loads(check(m[k])) for k in ("old_record","new_record"))
    f2=json.loads(check(m["revision_freeze"]))
    adverse=json.loads(check(m["full_bearing_adverse_review"]))
    run=Path("research/runs/ultimate-boss1-20261129/studio/freezes")
    f1=json.loads((ROOT/run/adverse["freeze_id"]/(adverse["freeze_revision_pin"]+".json")).read_bytes())
    assert pin(f1)==adverse["freeze_revision_pin"] and adverse["reviewed_content_refs"]==f1["content_refs"]
    assert adverse["verdict"]=="changes-required" and adverse["reviewer_agent_id"]=="/root/mkc_two_generator_gluing_and_positive_genus_audit_r32"
    full=check(adverse["report_ref"]).decode()
    quotes=[l[2:] for l in full.splitlines() if l.startswith("> ")]
    assert len(quotes)==2
    before,after=quotes
    assert old["statement"].count(before)==1 and old["statement"].replace(before,after)==new["statement"]
    assert new["statement"].count(after)==1
    assert check(m["original_full_source"])==check(old["note_ref"])==check(f1["content_refs"][0])
    assert len(check(m["original_full_source"]))==35901
    assert new["authors"]==old["authors"]+["/root"]==f2["authors"]
    assert new["evidence_refs"][:59]==old["evidence_refs"] and len(old["evidence_refs"])==59
    assert set(k for k in old if old[k]!=new[k])=={"authors","statement","evidence_refs","note_ref","line"}
    art=json.loads(check(f2["artifact_ref"]))
    assert all(art[k]==v for k,v in new.items() if k!="note_ref")
    wrap=check(m["wrapper_ref"])
    assert check(art["note_ref"])==wrap==check(f2["content_refs"][0])
    assert wrap.decode().count(new["statement"])==1 and m["original_full_source"] in f2["content_refs"]
    assert adverse["report_ref"] in f2["content_refs"] and m["full_bearing_adverse_review"]["path"] in [r["path"] for r in f2["content_refs"]]
    assert not (f2["application_refs"] or f2["unpaid_obligation_ids"] or f2["target_remaining"])
    counts=[sum(len(check(r)) for r in f["content_refs"]) for f in (f1,f2)]
    p,s=old["statement"].split(before)
    return dict(revision1_refs=len(f1["content_refs"]),revision2_refs=len(f2["content_refs"]),ordered_ref_bytes=counts,
                original_math_source_bytes=len(check(m["original_full_source"])),unchanged_original_evidence_prefix=59,
                replacement_utf8_bytes=[len(before.encode()),len(after.encode())],identical_statement_before_after_bytes=[len(p.encode()),len(s.encode())],
                exact_report_recommendation=True,retained_adverse_sha256=m["full_bearing_adverse_review"]["sha256"],
                revision2_semantic=m["revision_freeze"]["revision_pin"],revision2_raw_sha256=m["revision_freeze"]["sha256"])


if __name__=="__main__":
    print(json.dumps(run(), indent=2))
