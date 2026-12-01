"""Check the exact two incoming envelopes and replay every B31 frozen Python evidence pair."""
from hashlib import sha256
from pathlib import Path
import json
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[4]
RUN = Path('research/workspaces/ultimate-boss1-20261129')
A = RUN / 'informed-a'
B = RUN / 'informed-b'


def digest(raw):
    return sha256(raw).hexdigest()


def semantic(value):
    return digest(json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode())


def check(ref):
    raw = (ROOT / ref['path']).read_bytes()
    assert digest(raw) == ref['sha256'], ref['path']
    return {**ref, 'bytes': len(raw)}


def read_freeze(receipt_file, pin, raw_pin, author_path):
    notice = json.loads((ROOT / RUN / 'records' / receipt_file).read_bytes())
    data = (ROOT / notice['path']).read_bytes()
    obj = json.loads(data)
    assert semantic(obj) == notice['revision_pin'] == pin
    assert digest(data) == notice['sha256'] == raw_pin
    envelope = check(obj['artifact_ref'])
    assert semantic(json.loads((ROOT / envelope['path']).read_bytes())) == envelope['revision_pin']
    refs = [check(ref) for ref in obj['content_refs']]
    assert (ROOT / refs[0]['path']).read_bytes() == (ROOT / author_path).read_bytes()
    return {'freeze_id': obj['freeze_id'], 'path': notice['path'], 'semantic': pin,
            'raw_sha256': raw_pin, 'bytes': len(data), 'authors': obj['authors'], 'envelope': envelope,
            'content_count': len(refs), 'content_bytes': sum(ref['bytes'] for ref in refs), 'ordered': refs}


def replay(path):
    output = subprocess.run([sys.executable, '-B', str(path)], cwd=ROOT, check=True, capture_output=True)
    assert not output.stderr, path
    cached = (ROOT / path.with_suffix('.json')).read_bytes()
    same_bytes = output.stdout == cached
    # Some earlier certificates used a formatting-only difference. Compare full parsed values too.
    assert json.loads(output.stdout) == json.loads(cached), path
    return {'path': str(path), 'input_sha256': digest((ROOT / path).read_bytes()),
            'stdout_bytes':len(output.stdout), 'stdout_sha256':digest(output.stdout),
            'saved_bytes_equal': same_bytes, 'full_parsed_equality': True}


if __name__ == '__main__':
    incoming = read_freeze('fourfold_cartier_half_fibres_hodge_signs_v1_freeze_receipt.json',
        '58048ecedc8052a435f84231c9ed1593fac385e1d774d96ea1b148e3f42d23a9',
        'f8f36a308d804de221498172940a2af0827ae76baab1dffe87150d6b72182c2f',
        A / 'fourfold_cartier_half_fibres_and_hodge_signs_r31.md')
    frozen = read_freeze('nonisogenous_diagonal_gluing_all_power_targets_v1_freeze_receipt.json',
        'd82ff45dac15ff69d50bd9600fac856e7eee4362084ae75d8555f207f40ba8c2',
        '9f5cb446033a747e112dddaae80b94cca586a4d9cbd618165557d0f65d816a73',
        B / 'nonisogenous_diagonal_gluing_and_all_power_targets_r31.md')
    assert (frozen['content_count'], frozen['content_bytes']) == (63, 793959)
    checks = [Path(ref['path']) for ref in frozen['ordered'] if ref['path'].endswith('.py')]
    checks += [A / 'cartier_half_fibre_and_marked_checks_r31.py', A / 'nonisogenous_flags_and_domain_audit_r32.py']
    print(json.dumps({'preceding_A31': incoming, 'reviewed_B31': frozen,
                      'checks': [replay(p) for p in checks]},indent=2))
