"""Resume two remaining publications after a rejected overlong review ID.

The first five registrations and the failed sixth attempt remain untouched.
Only the reviewer-authored alternate identifier is substituted. No gate changes.
"""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
WORK = ROOT / 'research/workspaces/ultimate-boss1-20261129'
RUN = 'ultimate-boss1-20261129'
BASE = 'e027e4c8eee96267662f6acb259b2642b10c71f4'
LABELS = ['a29', 'i30', 'a28', 'b28_global', 'b28_quotient', 'b29', 'i31']

def load(p): return json.loads(Path(p).read_text())
def ref(p):
    p = Path(p)
    return {'path': str(p.relative_to(ROOT)), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}
def dump(p, d):
    assert not p.exists(), p
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
def run(args, stem):
    out = WORK / 'records' / (stem + '.json')
    err = WORK / 'records' / (stem + '_stderr.txt')
    assert not out.exists() and not err.exists(), stem
    c = subprocess.run([sys.executable, 'work.py', *args], cwd=ROOT, capture_output=True)
    out.write_bytes(c.stdout); err.write_bytes(c.stderr)
    assert c.returncode == 0, (stem, c.stdout.decode(), c.stderr.decode())
    return json.loads(c.stdout)

def main():
    handoff = WORK / 'records/reviewed_r28_r31_publications_freezes.json'
    assert ref(handoff)['sha256'] == 'e436e33348a6e3914f3ce1124eebea86d11cee1ee0fd57cd693f57f8ed14de37'
    packages = load(handoff)['packages']
    oldp = WORK / 'informed-b/publication_comparison_b29_r32.json'
    newp = WORK / 'informed-b/publication_comparison_b29_r32_short_id.json'
    old, new = load(oldp), load(newp)
    assert ref(newp)['sha256'] == '53b175f5bcbf02335aa108d7532fdea0006816d06a30a436ab319e91be006354'
    oldid, newid = old.pop('review_id'), new.pop('review_id')
    assert old == new and len(oldid) == 99 and newid == 'MKC-R32-B29-COMPLETE-PUBLICATION-EDITOR'
    assert oldp.read_bytes().replace(oldid.encode(), newid.encode(), 1) == newp.read_bytes()
    dump(WORK / 'records/seven_publications_r32_review_id_repair.json', {
        'old_declaration': ref(oldp), 'new_declaration': ref(newp),
        'old_id': oldid, 'new_id': newid, 'only_identifier_changed': True,
        'failed_stdout': ref(WORK / 'records/sixfold_diagonal_quotient_all_bases_domains_targets_publication_v1_r32_review_receipt.json'),
        'failed_stderr': ref(WORK / 'records/sixfold_diagonal_quotient_all_bases_domains_targets_publication_v1_r32_review_receipt_stderr.txt'),
        'reason': 'Normal runtime rejected 99-character filename-bearing review ID; reviewer supplied a separate shorter ID without changing mathematical content or verdict.',
        'rounds_added': 0})
    records = []
    for i, (label, p) in enumerate(zip(LABELS, packages, strict=True)):
        key = p['key']; stem = key + '_publication_v1'
        batch = load(ROOT / p['batch']); obj, = batch['objects']
        if i < 5:
            vals = {name: load(WORK / 'records' / (stem + suffix)) for name, suffix in [
                ('review', '_r32_review_receipt.json'), ('promote', '_promote_receipt.json'),
                ('register', '_register_receipt.json'), ('edge_check', '_edge_check_receipt.json')]}
            assert vals['register']['status'] == 'registered-local-not-pushed'
            for name, suffix in [('review', '_r32_review_receipt'), ('promote', '_promote_receipt'), ('register', '_register_receipt'), ('edge_check', '_edge_check_receipt')]:
                assert (WORK / 'records' / (stem + suffix + '_stderr.txt')).read_bytes() == b''
            records.append({'key': key, 'object_id': obj['object_id'], **vals})
            continue
        dec = newp if label == 'b29' else WORK / 'informed-b' / f'publication_comparison_{label}_r32.json'
        d = load(dec); f = load(ROOT / p['freeze_receipt']['path'])
        assert d['freeze_id'] == f['freeze_id'] and d['freeze_revision_pin'] == p['freeze_receipt']['revision_pin']
        assert d['independent'] and d['verdict'] == 'approve' and d['reviewer_agent_id'] not in f['authors']
        assert d['reviewed_content_refs'] == f['content_refs']
        for r in f['content_refs']: assert ref(ROOT / r['path']) == r
        review = run(['research', 'studio', 'review', RUN, '--record-file', str(dec.relative_to(ROOT))], stem + '_r32_resume_review_receipt')
        plan_id = 'MKC-R32-' + label.upper().replace('_', '-') + '-COMPLETE-PUBLICATION-BACKFLOW'
        plan = {'plan_id': plan_id, 'freeze_id': d['freeze_id'], 'review_id': d['review_id'],
                'claim_scope': 'local-result',
                'scope_argument': obj['model'] + ' ' + obj['quantifiers'] + ' ' + obj['scope'] + ' The complete original source retains its named full bearing and this publication has an exact distinct-editor comparison. All original restrictions and unresolved conditions remain. This context-only result leaves full MKC-ULTIMATE OPEN.',
                'registration_batch_ref': ref(ROOT / p['batch']), 'object_ids': [obj['object_id']],
                'edge_refs': [ref(ROOT / p['edge'])],
                'candidate_registry_path': f'research/workspaces/{RUN}/backflow/{plan_id}/proposed.json'}
        plan_path = WORK / 'records' / (stem + '_backflow.json'); dump(plan_path, plan)
        promoted = run(['research', 'studio', 'promote', RUN, '--record-file', str(plan_path.relative_to(ROOT))], stem + '_promote_receipt')
        registered = run(['research', 'register', '--record-file', promoted['candidate_registry_ref']['path']], stem + '_register_receipt')
        edge = run(['research', 'edge-check', p['edge']], stem + '_edge_check_receipt')
        records.append({'key': key, 'object_id': obj['object_id'], 'review': review, 'promote': promoted, 'register': registered, 'edge_check': edge})
        print(json.dumps({'registered': key, 'review_plan': promoted['path']}), flush=True)
    check = run(['research', 'check'], 'reviewed_r28_r31_seven_publications_check_receipt')
    build = run(['research', 'build'], 'reviewed_r28_r31_seven_publications_build_receipt')
    old_registry = subprocess.check_output(['git', 'show', BASE + ':research/registry.json'], cwd=ROOT)
    result = {'status': 'seven-complete-publications-registered-and-checked-local-not-yet-pushed',
              'registry_before': {'path': 'research/registry.json', 'commit': BASE, 'sha256': hashlib.sha256(old_registry).hexdigest()},
              'registry_after': ref(ROOT / 'research/registry.json'), 'packages': records, 'check': check, 'build': build,
              'resume_record': ref(WORK / 'records/seven_publications_r32_review_id_repair.json'),
              'rounds_added': 0, 'parent_status': 'OPEN'}
    dest = WORK / 'records/reviewed_r28_r31_seven_publications_registration.json'; dump(dest, result)
    ledger = WORK / 'main/execution_ledger.json'; d = load(ledger)
    d['latest_local_publications']['r32_seven_pending_push'] = {
        'registration_receipt': str(dest.relative_to(ROOT)), 'object_ids': [r['object_id'] for r in records],
        'review_plans': [r['promote']['path'] for r in records], 'status': result['status']}
    ledger.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'status': result['status'], 'registry_after': result['registry_after'], 'check': check, 'build': build}, ensure_ascii=False), flush=True)

if __name__ == '__main__': main()
