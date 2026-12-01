"""Preserve exact V2/REV1 and prepare its one-byte preface format correction.

No retained mathematical source changes. The canonical path and bound edge are
mutable publication surfaces; their complete previous frozen versions, and all
old frozen inputs, remain recoverable in the exact archive. A fresh different
author must review REV2 before the version-two object is registered or pushed.
"""

import copy
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tarfile


ROOT = Path(__file__).resolve().parents[4]
BASE = Path('research/workspaces/ultimate-boss1-20261129')
REC = BASE / 'records'
STEM = 'fivefold_slot_multiplicity_fourfold_signed_axes_publication_v2'


def read(path):
    return json.loads((ROOT/path).read_text())


def ref(path):
    p = (ROOT/path).resolve()
    return {'path': p.relative_to(ROOT).as_posix(),
            'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}


def put(path, data):
    p = ROOT/path
    assert not p.exists(), str(path)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n')


def unique(refs):
    result = {}
    for item in refs:
        assert ref(item['path']) == item, item
        result[item['path']] = item
    return list(result.values())


def main():
    old_freeze_receipt = read(REC/(STEM+'_freeze.json'))
    old_freeze = read(old_freeze_receipt['path'])
    assert old_freeze_receipt['revision_pin'] == '5c4a3458e7e9a0d4270c02cc67276eb6179ad3a3d1d8f5d549e4e5ea678230f9'
    old_review_receipt = read(REC/'review_fivefold_slot_multiplicity_fourfold_axes_publication_v2_r25_receipt.json')
    old_review = read(old_review_receipt['path'])
    old_plan_receipt = read(REC/(STEM+'_promote_receipt.json'))
    old_artifact = read(REC/('artifact_'+STEM+'.json'))
    old_batch = read(REC/(STEM+'_registration.json'))
    old_copy = read(REC/(STEM+'_copy_manifest.json'))
    canonical = Path(old_copy['canonical_ref']['path'])
    old_bytes = (ROOT/canonical).read_bytes()
    assert len(old_bytes) == 52726
    assert hashlib.sha256(old_bytes).hexdigest() == '293c73ef03b70ce2c0f73ff549405c6b4c15181dbb23bc705e14e7e03fb40646'
    lines = old_bytes.splitlines(keepends=True)
    bad = [i for i, line in enumerate(lines) if line.rstrip(b'\r\n').endswith(b' ')]
    assert bad == [13] and lines[13].endswith(b'. \n')

    # Archive old paths before changing either current publication surface.
    old_refs = list(old_freeze['content_refs'])
    extra = [old_freeze_receipt['path'], old_review_receipt['path'],
             old_review['report_ref']['path'], old_plan_receipt['path'],
             REC/('artifact_'+STEM+'.json'), REC/(STEM+'_copy_manifest.json'),
             REC/(STEM+'_registration.json'), REC/(STEM+'_backflow.json'),
             REC/(STEM+'_promote_receipt.json'),
             REC/'review_fivefold_slot_multiplicity_fourfold_axes_publication_v2_r25.json',
             REC/'review_fivefold_slot_multiplicity_fourfold_axes_publication_v2_r25_root_verification.json']
    old_refs = unique(old_refs+[ref(p) for p in extra])
    archive = REC/'fivefold_publication_v2_rev1_exact_snapshot.tar.gz'
    assert not (ROOT/archive).exists()
    with tarfile.open(ROOT/archive, 'w:gz', format=tarfile.PAX_FORMAT) as tar:
        for item in old_refs:
            data = (ROOT/item['path']).read_bytes()
            info = tarfile.TarInfo(item['path'])
            info.size = len(data)
            info.mode = 0o644
            info.mtime = 0
            tar.addfile(info, io.BytesIO(data))
    with tarfile.open(ROOT/archive, 'r:gz') as tar:
        for item in old_refs:
            assert hashlib.sha256(tar.extractfile(item['path']).read()).hexdigest() == item['sha256']

    # The sole canonical change is outside the retained source, in its preface.
    lines[13] = lines[13][:-2]+b'\n'
    new_bytes = b''.join(lines)
    assert len(new_bytes) == len(old_bytes)-1
    prefix_length = old_copy['prefix_bytes']
    assert new_bytes[prefix_length-1:] == old_bytes[prefix_length:]
    (ROOT/canonical).write_bytes(new_bytes)

    format_record = REC/'fivefold_publication_v2_format_revision_2.json'
    format_data = {
        'kind': 'one-byte-publication-preface-format-revision',
        'cause': 'Normal whitespace preflight rejected one ASCII space before LF on canonical line14; no checkpoint or push was made.',
        'old_freeze_ref': ref(old_freeze_receipt['path']),
        'old_freeze_revision_pin': old_freeze_receipt['revision_pin'],
        'old_publication_review_ref': ref(old_review_receipt['path']),
        'old_publication_review_revision_pin': old_review_receipt['revision_pin'],
        'old_canonical_ref': old_copy['canonical_ref'],
        'new_canonical_ref': ref(canonical),
        'old_canonical_bytes': len(old_bytes), 'new_canonical_bytes': len(new_bytes),
        'change': {'line': 14, 'deleted_bytes_hex': '20',
                   'old_line_sha256': hashlib.sha256(old_bytes.splitlines(keepends=True)[13]).hexdigest(),
                   'new_line_sha256': hashlib.sha256(lines[13]).hexdigest()},
        'retained_source_bytes_unchanged': True,
        'retained_source_sha256': old_copy['retained_source_sha256'],
        'source_ref': old_copy['source_ref'],
        'archive_ref': ref(archive), 'archived_refs': old_refs,
        'historical_routing': 'Resolve every old REV1 frozen path from this archive when current publication bytes differ. Do not extract over the live repository. Immutable freeze/artifact/review objects are unchanged.',
        'mathematical_change': False,
        'new_independent_publication_comparison_required': True,
        'added_research_rounds': 0,
    }
    put(format_record, format_data)

    copy_record = REC/(STEM+'_format2_copy_manifest.json')
    new_copy = copy.deepcopy(old_copy)
    new_copy.update(canonical_ref=ref(canonical), prefix_bytes=prefix_length-1,
                    prefix_sha256=hashlib.sha256(new_bytes[:prefix_length-1]).hexdigest(),
                    publication_format_revision_ref=ref(format_record))
    put(copy_record, new_copy)
    history = [ref(archive), ref(format_record), ref(old_freeze_receipt['path']),
               ref(old_review_receipt['path']), ref(old_review['report_ref']['path'])]

    def update_refs(refs):
        result = []
        for item in refs:
            if item['path'] == canonical.as_posix():
                item = ref(canonical)
            elif item['path'] == (REC/(STEM+'_copy_manifest.json')).as_posix():
                item = ref(copy_record)
            result.append(item)
        return unique(result+history)

    batch = copy.deepcopy(old_batch)
    assert len(batch['objects']) == 1 and batch['objects'][0]['version'] == 1
    obj = batch['objects'][0]
    obj['version'] = 2
    obj['body'] = ref(canonical)
    obj['evidence'] = update_refs(obj['evidence'])
    for item in batch['materials']:
        if item['path'] == canonical.as_posix():
            item.update(ref(canonical))
        elif item['path'] == (REC/(STEM+'_copy_manifest.json')).as_posix():
            item.update(ref(copy_record))
    for item in [ref(archive), ref(format_record)]:
        batch['materials'].append({**item, 'disposition': 'objects',
                                   'object_ids': [obj['object_id']],
                                   'reason': 'Exact preservation and reversible one-byte format history for publication REV1.'})
    batch_path = REC/(STEM+'_format2_registration.json')
    put(batch_path, batch)

    # The registered edge path is retained. Its complete prior bytes are archived.
    edge_path = Path(old_artifact['publication_refs'][1]['path'])
    edge = read(edge_path)
    edge['evidence'] = [ref(canonical) if r['path'] == canonical.as_posix() else r for r in edge['evidence']]
    (ROOT/edge_path).write_text(json.dumps(edge, ensure_ascii=False, indent=2)+'\n')
    command = ['python','work.py','research','edge-bind',str(edge_path),'--write','--batch-file',str(batch_path)]
    completed = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    put(REC/(STEM+'_format2_edge_bind.json'), {'command': command, 'returncode': completed.returncode,
                                             'stdout': completed.stdout, 'stderr': completed.stderr})
    assert completed.returncode == 0, completed.stderr

    note_path = BASE/'main'/(STEM+'_format2.md')
    old_note = (ROOT/old_artifact['note_ref']['path']).read_text()
    assert not (ROOT/note_path).exists()
    (ROOT/note_path).write_text(old_note+'\n## Format revision 2\n\n'
        'The canonical preface loses exactly one ASCII space before the line14 newline. '
        'The complete retained mathematical source, all model assumptions, quantifiers, '
        'bounds and unpaid conditions are unchanged. Registry object version2 records '
        'the new body bytes. Every old REV1 frozen byte and its full approved comparison '
        'is recoverable from `'+archive.as_posix()+'`, SHA256 `'+ref(archive)['sha256']+'`. '
        'The precise one-byte transformation is `'+format_record.as_posix()+'`. '
        'Old historical hashes must be checked in that archive when a current publication '
        'path differs. A fresh different-author comparison of this exact REV2 is required '
        'before registration and checkpoint; the old approval is not transferred automatically.\n')
    artifact = copy.deepcopy(old_artifact)
    artifact['note_ref'] = ref(note_path)
    artifact['evidence_refs'] = update_refs(artifact['evidence_refs'])
    artifact['publication_refs'] = [ref(batch_path), ref(edge_path)]
    artifact_path = REC/('artifact_'+STEM+'_format2.json')
    put(artifact_path, artifact)
    prepared = {'artifact_id': artifact['artifact_id'], 'artifact_record': str(artifact_path),
                'freeze_id': artifact['artifact_id']+'-REV2', 'batch': str(batch_path),
                'edge': str(edge_path), 'copy_manifest': str(copy_record),
                'canonical_ref': ref(canonical), 'note_ref': ref(note_path),
                'format_record_ref': ref(format_record), 'archive_ref': ref(archive),
                'old_frozen_refs_archived': len(old_refs), 'new_object_version': 2}
    put(REC/'fivefold_publication_v2_format2_preparation.json', prepared)
    print(json.dumps(prepared, indent=2))


if __name__ == '__main__':
    main()
