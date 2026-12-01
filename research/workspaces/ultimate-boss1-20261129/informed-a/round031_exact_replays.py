"""Reproduce both author certificates and compare all seven independently generated lists."""
from hashlib import sha256
from pathlib import Path
import json
import subprocess
import sys


ROOT=Path(__file__).resolve().parents[4]
WORK=Path('research/workspaces/ultimate-boss1-20261129')
A=WORK/'informed-a'
B=WORK/'informed-b'


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(value):
    return digest(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode())


def checked_ref(ref):
    raw=(ROOT/ref['path']).read_bytes()
    assert digest(raw)==ref['sha256']
    return {**ref,'bytes':len(raw)}


def freeze(record,expected,source):
    receipt=json.loads((ROOT/WORK/'records'/record).read_bytes())
    raw=(ROOT/receipt['path']).read_bytes()
    model=json.loads(raw)
    assert digest(raw)==receipt['sha256'] and canonical(model)==receipt['revision_pin']==expected
    assert (ROOT/source).read_bytes()==(ROOT/model['content_refs'][0]['path']).read_bytes()
    wrapper=checked_ref(model['artifact_ref'])
    envelope=json.loads((ROOT/wrapper['path']).read_bytes())
    assert canonical(envelope)==wrapper['revision_pin']
    refs=[checked_ref(ref) for ref in model['content_refs']]
    return {'id':model['freeze_id'],'authors':model['authors'],'path':receipt['path'],'pin':expected,
            'bytes':len(raw),'sha256':digest(raw),'wrapper':wrapper,'ordered':refs,
            'ref_count':len(refs),'ref_bytes':sum(ref['bytes'] for ref in refs)}


def run(script,*extra):
    return subprocess.run([sys.executable,'-B',str(script),*extra],cwd=ROOT,check=True,
                          capture_output=True).stdout


def replay(script):
    stdout=run(script)
    assert stdout==(ROOT/script.with_suffix('.json')).read_bytes()
    source=(ROOT/script).read_bytes()
    return {'script':str(script),'bytes':len(source),'sha256':digest(source),
            'result_bytes':len(stdout),'result_sha256':digest(stdout)}


if __name__=='__main__':
    before=freeze('fourfold_positive_genus_two_section_cartier_lifts_v1_freeze_receipt.json',
                  'd4c9fe2fa4c4ba57a53a4b7cd22ece424e3bc36313c11b704e77fc7cce22d11b',
                  A/'fourfold_positive_genus_two_section_cartier_lifts_r30.md')
    full=freeze('elliptic_cube_ternary_domains_all_power_targets_v1_freeze_receipt.json',
                'd4699485a5a4a75a5db87defc2d08639a3515ec95b31ec8e14fa15ec7895ab05',
                B/'elliptic_cube_ordinary_domains_and_targets_r30.md')
    assert full['sha256']=='07d9eb497c507501f524f70a45e5b15b6ad47506f5fdd9acd9985ab19bf0c878'
    assert (full['ref_count'],full['ref_bytes'])==(53,693373)
    tests=[replay(script) for script in (A/'positive_genus_two_section_checks_r30.py',
           A/'cartier_half_fibre_and_marked_checks_r31.py',A/'ternary_tetrahedron_audit_r31.py',
           B/'ternary_domain_certificate_r30.py',B/'sevenfold_boundary_and_flag_checks_r30.py')]
    author=json.loads(run(B/'ternary_domain_certificate_r30.py','--pieces'))
    independent=json.loads((ROOT/A/'ternary_tetrahedron_audit_r31.json').read_bytes())
    matched=[]
    for left,right in zip(author['seven_cosets'],independent['costs_and_unbounded_exclusions'],strict=True):
        tuples=sorted(row['six_costs'] for row in left['candidates'])
        assert left['first_row_mod_two']==right['row']
        assert canonical(tuples)==right['cost_sha256'] and len(tuples)==right['costs']
        matched.append({'row':right['row'],'costs':len(tuples),'sha256':canonical(tuples)})
    print(json.dumps({'preceding_A30':before,'reviewed_B30':full,'replays':tests,
                      'all_independent_costs_equal':matched},indent=2,ensure_ascii=False))
