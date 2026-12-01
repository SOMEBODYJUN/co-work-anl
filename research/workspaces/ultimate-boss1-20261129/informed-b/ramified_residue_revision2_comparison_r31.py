"""Exact comparison of A29 REV2 with its frozen full bearing review and original source."""

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
RUN = "ultimate-boss1-20261129"
STUDIO = ROOT / "research" / "runs" / RUN / "studio"
WORK = ROOT / "research" / "workspaces" / RUN
IDENT = "MKC-FOURFOLD-RAMIFIED-TWO-SECTION-RESIDUES-AND-LIFTING-V1"
ORIGINAL = "a44fa695e37523151d283c5db3a239186e634ba1ad0379a808f86cb3c9a567b0"
CORRECTED = "f3d9a04d68b0a12a714e8abac94b11a354336566ce5d6b2d96defd1c3014d758"
OLD = ("This candidate identifies the entire original residue direct images and actual T sections "
       "with the simultaneous signed involution spaces, including the ramification different.")
NEW = ("For every k>=1, residue identifies the original O_B-module f_*O_V(kL) with "
       "(g_*omega_D^k)^{theta=(-1)^k}, with the branch lattice computed at each smooth "
       "ramification fibre as specified. On global sections, H0(T,omega_T^k)="
       "H0(D,omega_D^k)^{theta=(-1)^k} intersect H0(D,omega_D^k)^{iota=(-1)^k}.")


def digest(value):
    return hashlib.sha256(value).hexdigest()


def semantic(value):
    return digest(json.dumps(value, sort_keys=True, separators=(",", ":"),
                             ensure_ascii=False).encode())


def read_ref(ref):
    data = (ROOT / ref["path"]).read_bytes()
    assert digest(data) == ref["sha256"], ref["path"]
    return data


def freeze(index, pin):
    path = STUDIO / "freezes" / f"{IDENT}-REV{index}" / f"{pin}.json"
    data = path.read_bytes()
    document = json.loads(data)
    assert semantic(document) == pin
    body = [read_ref(ref) for ref in document["content_refs"]]
    assert document["unpaid_obligation_ids"] == document["application_refs"] == []
    assert document["target_remaining"] == {}
    artifact = json.loads(read_ref(document["artifact_ref"]))
    assert semantic(artifact) == document["artifact_ref"]["revision_pin"]
    assert artifact["publication_refs"] == artifact["applications"] == []
    assert artifact["note_ref"] == document["content_refs"][0]
    return document, artifact, body, digest(data), len(data)


def main():
    before, old, old_body, old_sha, old_size = freeze(1, ORIGINAL)
    after, corrected, body, new_sha, new_size = freeze(2, CORRECTED)
    assert (old_sha, new_sha) == (
        "8381f959db6f66f9046f62a8d1ef2f52f35dedd56d0fcc854c2624790fade505",
        "9e273d31d9ac5d6dbe727c9b355e1187cb0cf2e11075c80a03d93578dbaeecfa")
    assert old["statement"].count(OLD) == 1 and corrected["statement"].count(NEW) == 1
    assert old["statement"].replace(OLD, NEW, 1) == corrected["statement"]
    old_prefix, old_suffix = old["statement"].split(OLD)
    assert corrected["statement"] == old_prefix + NEW + old_suffix
    assert len(old["evidence_refs"]) == 49
    assert corrected["evidence_refs"][:49] == old["evidence_refs"]
    assert after["content_refs"][1:50] == before["content_refs"][1:50]
    assert after["content_refs"][-6:] == before["content_refs"][-6:]
    for name in ("artifact_id", "kind", "state"):
        assert old[name] == corrected[name]
    assert before["spec_pin"] == after["spec_pin"] and before["packet_pins"] == after["packet_pins"]
    assert corrected["authors"] == old["authors"] + ["/root"]
    assert old["line"] == "informed-a" and corrected["line"] == "main"
    wrapper = (WORK / "main" / "ramified_two_section_source_wrapper_revision2_r31.md").read_bytes()
    assert wrapper == body[0]
    assert wrapper.decode().split("## Corrected statement\n\n")[1].split("\n\n")[0] == corrected["statement"]
    source = (WORK / "informed-a" / "fourfold_ramified_two_section_residues_and_lifting_r29.md").read_bytes()
    assert source == old_body[0] == body[50] and len(source) == 42874
    assert digest(source) == "a3978952ac9948e4584da2dfffd1efd156bee9960da8c437ebf1c796d69390d7"
    original_adverse = json.loads(body[54])
    assert body[54] == body[55] and original_adverse["verdict"] == "changes-required"
    assert original_adverse["reviewed_content_refs"] == before["content_refs"]
    assert read_ref(original_adverse["report_ref"]) == body[53]
    assert len(body[53]) == 31969 and digest(body[53]) == "3b7f68641d1b5545b5ada613e06f650363549333a1a3ed90af7bcbd428889142"
    assert read_ref(corrected["evidence_refs"][51]) == (STUDIO/"freezes"/f"{IDENT}-REV1"/f"{ORIGINAL}.json").read_bytes()
    change = (WORK / "records" / "fourfold_ramified_two_section_revision2_exact_change.json").read_bytes()
    assert digest(change) == "61235ec7a0132e6e53dfaa74648f8e1bea3653be321a6656a941fda5eb3b3441"
    change = json.loads(change)
    assert change["statement_replacements"] == [{"old": OLD, "new": NEW, "count": 1}]
    assert json.loads(read_ref(change["old_record"]))["statement"] == old["statement"]
    assert json.loads(read_ref(change["new_record"]))["statement"] == corrected["statement"]
    assert change["new_mathematical_rounds"] == 0
    assert change["full_bearing_adverse_review"]["revision_pin"] == semantic(original_adverse)
    assert read_ref(change["full_bearing_adverse_review"]) == body[55]
    print(json.dumps({
        "old_freeze": {"semantic_pin": ORIGINAL, "bytes": old_size, "sha256": old_sha,
                       "ordered_refs": len(old_body), "referenced_bytes": sum(map(len, old_body))},
        "new_freeze": {"semantic_pin": CORRECTED, "bytes": new_size, "sha256": new_sha,
                       "ordered_refs": len(body), "referenced_bytes": sum(map(len, body)),
                       "ordered_refs_digest": semantic(after["content_refs"])},
        "statement_utf8_bytes": {"identical_prefix": len(old_prefix.encode()),
                                 "removed": len(OLD.encode()), "inserted": len(NEW.encode()),
                                 "identical_suffix": len(old_suffix.encode())},
        "complete_original_source": {"bytes": len(source), "sha256": digest(source)},
        "corrected_wrapper_identical_to_frozen_note": digest(wrapper),
        "old_evidence_prefix_preserved": len(old["evidence_refs"]),
        "extra_history_evidence_objects": len(corrected["evidence_refs"])-len(old["evidence_refs"]),
        "old_changes_required_review_preserved": semantic(original_adverse),
        "original_source_author": old["authors"][0],
        "additional_envelope_corrector": "/root", "new_mathematical_rounds": 0,
    }, indent=2))


if __name__ == "__main__":
    main()
