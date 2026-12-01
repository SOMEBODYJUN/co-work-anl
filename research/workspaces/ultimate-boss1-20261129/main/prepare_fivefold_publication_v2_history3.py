"""Preserve REV2 and retain the old manifest's existing material ownership.

The reviewed mathematical body is unchanged. REV2 failed the normal promote
merge because one historical manifest remained registered but was no longer
listed as evidence of its owner. Keep it as evidence; delete nothing. A new
exact freeze and different-author comparison precede registration.
"""

import copy
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile

ROOT = Path(__file__).resolve().parents[4]
BASE = Path('research/workspaces/ultimate-boss1-20261129')
REC = BASE / 'records'
STEM = 'fivefold_slot_multiplicity_fourfold_signed_axes_publication_v2'


def read(path):
    return json.loads((ROOT / path).read_text())


def ref(path):
    path = Path(path)
    return {'path': path.as_posix(), 'sha256': hashlib.sha256((ROOT / path).read_bytes()).hexdigest()}


def put(path, data):
    assert not (ROOT / path).exists(), path
    (ROOT / path).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def uniq(refs):
    out = {}
    for item in refs:
        assert ref(item['path']) == item
        out[item['path']] = item
    return list(out.values())


def main():
    fr = read(REC / (STEM + '_format2_freeze_receipt.json'))
    freeze = read(fr['path'])
    assert fr['revision_pin'] == '9f50a6d9e229c27aa06dd7d809ebc247014b4833285f6ed874bc3e2afd69cfb4'
    rr = read(REC / 'review_fivefold_common_axes_publication_format2_r27_receipt.json')
    review = read(rr['path'])
    batch = read(REC / (STEM + '_format2_registration.json'))
    artifact = read(REC / ('artifact_' + STEM + '_format2.json'))
    canonical_ref = batch['objects'][0]['body']
    assert canonical_ref['sha256'] == 'c18f6b6bbfa98bf5681683eec5f16899b6a236edb1cb5831de1a4df38f099e3c'
    old_refs = uniq(freeze['content_refs'] + [ref(p) for p in [
        fr['path'], rr['path'], review['report_ref']['path'],
        REC / ('artifact_' + STEM + '_format2.json'),
        REC / (STEM + '_format2_backflow.json'),
        REC / (STEM + '_format2_promote_receipt.json'),
        REC / (STEM + '_format2_promote_stderr.txt'),
        REC / 'review_fivefold_common_axes_publication_format2_r27_root_verification.json',
        BASE / 'informed-a/fivefold_format2_comparison_r27.py']])
    archive = REC / 'fivefold_publication_v2_rev2_exact_snapshot.tar.gz'
    assert not (ROOT / archive).exists()
    with tarfile.open(ROOT / archive, 'w:gz', format=tarfile.PAX_FORMAT) as tar:
        for item in old_refs:
            data = (ROOT / item['path']).read_bytes()
            info = tarfile.TarInfo(item['path'])
            info.size, info.mode, info.mtime = len(data), 0o644, 0
            tar.addfile(info, io.BytesIO(data))
    with tarfile.open(ROOT / archive, 'r:gz') as tar:
        for item in old_refs:
            assert hashlib.sha256(tar.extractfile(item['path']).read()).hexdigest() == item['sha256']

    registry = read('research/registry.json')
    obj = batch['objects'][0]
    owned = [m for m in registry['materials'] if obj['object_id'] in m.get('object_ids', []) and m['disposition'] in {'objects', 'attachment'}]
    present = {r['path'] for r in [obj['body']] + obj['evidence']}
    missing = [m for m in owned if m['path'] not in present]
    assert len(missing) == 1
    assert missing[0]['path'] == str(REC / (STEM + '_copy_manifest.json'))
    restored = [ref(m['path']) for m in missing]
    fixpath = REC / 'fivefold_publication_v2_history_revision_3.json'
    put(fixpath, {
        'kind': 'preserve-existing-historical-material-ownership',
        'cause': 'Normal promote refused the merged registry: the original copy manifest still had this owner but REV2 replaced it in the evidence list.',
        'old_freeze_ref': ref(fr['path']), 'old_freeze_revision_pin': fr['revision_pin'],
        'old_publication_review_ref': ref(rr['path']), 'old_publication_review_revision_pin': rr['revision_pin'],
        'archive_ref': ref(archive), 'archived_refs': old_refs,
        'restored_evidence_refs': restored, 'unchanged_canonical_ref': canonical_ref,
        'historical_routing': 'Read every REV2 frozen input from this exact archive when live edge bytes differ; do not extract over the live repository. Earlier REV1 bytes remain in their separately preserved archive.',
        'mathematical_change': False, 'material_deletions': [], 'added_research_rounds': 0,
        'new_independent_publication_comparison_required': True,
    })
    additions = restored + [ref(archive), ref(fixpath), ref(fr['path']), ref(rr['path']), review['report_ref']]
    obj['evidence'] = uniq(obj['evidence'] + additions)
    assert obj['version'] == 2  # REV2 never registered: live object is still version one.
    for material in missing:
        batch['materials'].append(copy.deepcopy(material))
    for item in [ref(archive), ref(fixpath)]:
        batch['materials'].append({**item, 'disposition': 'objects', 'object_ids': [obj['object_id']],
                                  'reason': 'Exact REV2 history and retained historical manifest ownership; no mathematical change.'})
    batch_path = REC / (STEM + '_history3_registration.json')
    put(batch_path, batch)

    # Validate the actual merged material graph before another immutable freeze.
    merged = copy.deepcopy(registry)
    by_id = {o['object_id']: o for o in merged['objects']}
    by_id.update({o['object_id']: o for o in batch['objects']})
    by_path = {m['path']: m for m in merged['materials']}
    by_path.update({m['path']: m for m in batch['materials']})
    merged['objects'], merged['materials'] = list(by_id.values()), list(by_path.values())
    sys.path.insert(0, str(ROOT / 'tools'))
    import research_runtime
    research_runtime.load(ROOT, provided=merged, verify=True)

    edge_path = Path(artifact['publication_refs'][1]['path'])
    cmd = ['python', 'work.py', 'research', 'edge-bind', str(edge_path), '--write', '--batch-file', str(batch_path)]
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    put(REC / (STEM + '_history3_edge_bind.json'), {'command': cmd, 'returncode': p.returncode, 'stdout': p.stdout, 'stderr': p.stderr})
    assert p.returncode == 0, p.stderr
    note_path = BASE / 'main' / (STEM + '_history3.md')
    assert not (ROOT / note_path).exists()
    note = (ROOT / artifact['note_ref']['path']).read_text()
    (ROOT / note_path).write_text(note + '\n## Historical ownership revision 3\n\n'
        'REV2 did not register: normal promotion found that the original copy manifest still belonged to this object in the existing registry, but was replaced in its evidence list. '
        'The new batch retains that manifest as additional historical evidence and keeps its existing material declaration. '
        'No material is deleted, no mathematical text or premise changes, and the reviewed canonical body remains exactly the same. '
        'The merged registry has been checked with its normal full byte and ownership validator before freezing. '
        'Every REV2 frozen input and its complete approval is recoverable from `' + str(archive) + '`, SHA256 `' + ref(archive)['sha256'] + '`. '
        'Read historical edge bytes there when the live edge changes. A different-author exact comparison of REV3 is required before registration.\n')
    artifact['note_ref'] = ref(note_path)
    artifact['evidence_refs'] = uniq(artifact['evidence_refs'] + additions)
    artifact['publication_refs'] = [ref(batch_path), ref(edge_path)]
    artifact_path = REC / ('artifact_' + STEM + '_history3.json')
    put(artifact_path, artifact)
    prepared = {'artifact_id': artifact['artifact_id'], 'artifact_record': str(artifact_path),
                'freeze_id': artifact['artifact_id'] + '-REV3', 'batch': str(batch_path),
                'edge': str(edge_path), 'canonical_ref': canonical_ref,
                'repair_record_ref': ref(fixpath), 'archive_ref': ref(archive),
                'old_frozen_refs_archived': len(old_refs), 'new_object_version': 2,
                'merged_registry_bytes_and_ownership_checked': True}
    put(REC / 'fivefold_publication_v2_history3_preparation.json', prepared)
    print(json.dumps(prepared, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
