"""Preserve two disjoint, already reviewed registry additions in a normal merge.

This single-use script verifies the three exact commit inputs, rejects any
modified or deleted old row, and preserves every object and material verbatim.
It does not change any approval, evidence, theorem statement or repository gate.
"""
import hashlib
import json
import base64
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[4]
WORK=ROOT/'research/workspaces/ultimate-boss1-20261129'
BASE='50a3cd365e95b76dc5668612f695d2ab10d9c4a8'
OURS='8ead95c1b59998d64ec8236c1a3451be860311dd'
THEIRS='499ae27ef'


def sha(b):return hashlib.sha256(b).hexdigest()
def git(*args,check=True):
    p=subprocess.run(['git',*args],cwd=ROOT,capture_output=True)
    if check:assert p.returncode==0,(args,p.stderr.decode())
    return p
def ref(p):return {'path':str(p.relative_to(ROOT)),'sha256':sha(p.read_bytes())}
def put(p,raw):
    assert not p.exists(),p
    p.write_bytes(raw)
def recorded_tool(args,stem):
    p=subprocess.run([sys.executable,'work.py',*args],cwd=ROOT,capture_output=True)
    out=WORK/'records'/f'{stem}.json';err=WORK/'records'/f'{stem}_stderr.txt'
    put(out,p.stdout);put(err,p.stderr)
    assert p.returncode==0,(args,p.stdout.decode(),p.stderr.decode())
    return {'stdout':ref(out),'stderr':ref(err),'result':json.loads(p.stdout)}


def main():
    assert git('rev-parse','HEAD').stdout.decode().strip()==OURS
    theirs=git('rev-parse',THEIRS).stdout.decode().strip()
    assert git('merge-base',OURS,theirs).stdout.decode().strip()==BASE
    inputs={label:git('show',commit+':research/registry.json').stdout
            for label,commit in [('base',BASE),('ours',OURS),('theirs',theirs)]}
    docs={k:json.loads(v) for k,v in inputs.items()}
    assert set(docs['base'])==set(docs['ours'])==set(docs['theirs'])
    combined=dict(docs['ours']);sections={}
    for key,identity in [('objects','object_id'),('materials','path')]:
        maps={side:{row[identity]:row for row in value[key]} for side,value in docs.items()}
        assert all(len(maps[side])==len(docs[side][key]) for side in maps)
        for side in ['ours','theirs']:
            assert set(maps['base'])<=set(maps[side])
            assert all(maps[side][k]==v for k,v in maps['base'].items())
        a=set(maps['ours'])-set(maps['base']);b=set(maps['theirs'])-set(maps['base'])
        assert not a&b
        combined[key]=docs['ours'][key]+[row for row in docs['theirs'][key] if row[identity] in b]
        final={row[identity]:row for row in combined[key]}
        assert all(final[k]==v for side in maps.values() for k,v in side.items())
        sections[key]={'ours_added':sorted(a),'theirs_added':sorted(b),
                       'all_existing_rows_and_owners_unchanged':True,'merged_count':len(final)}
    key='edge_files'
    assert all(len(docs[side][key])==len(set(docs[side][key])) for side in docs)
    old=set(docs['base'][key]);a=set(docs['ours'][key])-old;b=set(docs['theirs'][key])-old
    assert old<=set(docs['ours'][key]) and old<=set(docs['theirs'][key]) and not a&b
    combined[key]=docs['ours'][key]+[x for x in docs['theirs'][key] if x in b]
    sections[key]={'ours_added':sorted(a),'theirs_added':sorted(b),'merged_count':len(combined[key])}
    for key in set(combined)-{'objects','materials','edge_files'}:
        assert docs['ours'][key]==docs['base'][key]==docs['theirs'][key]
    assert len(sections['objects']['ours_added'])==5 and len(sections['objects']['theirs_added'])==2
    assert len(sections['materials']['ours_added'])==40 and len(sections['materials']['theirs_added'])==6
    merge=git('merge','--no-commit','--no-ff',theirs,check=False)
    put(WORK/'records/round035_105_registry_merge_stdout.txt',merge.stdout)
    put(WORK/'records/round035_105_registry_merge_stderr.txt',merge.stderr)
    conflicts=git('diff','--name-only','--diff-filter=U').stdout.decode().splitlines()
    assert merge.returncode==1 and conflicts==['research/registry.json'],(merge.returncode,conflicts)
    path=ROOT/'research/registry.json'
    path.write_text(json.dumps(combined,ensure_ascii=False,indent=2)+'\n')
    git('add','--','research/registry.json')
    check=recorded_tool(['research','check'],'round035_105_merged_registry_check')
    build=recorded_tool(['research','build'],'round035_105_merged_registry_build')
    result={'base_commit':BASE,'local_substantive_commit':OURS,'incoming_remote_commit':theirs,
            'input_registry_sha256':{k:sha(v) for k,v in inputs.items()},'merged_registry':ref(path),
            'algorithm':'Disjoint additions only; reject modified/deleted base objects/materials, overlapping new IDs/paths/edges or any changed scalar/map metadata. Preserve each original row byte-value and all owner sets.',
            'sections':sections,'check':check,'build':build,'rounds_added':0,
            'parent_status':'OPEN','review_bindings_changed':False}
    receipt=WORK/'records/round035_105_concurrent_registry_merge.json'
    put(receipt,(json.dumps(result,ensure_ascii=False,indent=2)+'\n').encode())
    new_paths=[Path(__file__).relative_to(ROOT),receipt.relative_to(ROOT)]
    new_paths += [p.relative_to(ROOT) for p in (WORK/'records').glob('round035_105_merged_registry_*')]
    new_paths += [p.relative_to(ROOT) for p in (WORK/'records').glob('round035_105_registry_merge_*')]
    # The failed command's exact stderr ends in a space. Keep its original raw
    # file untouched and preserve the bytes as JSON base64, respecting the
    # ordinary whitespace gate instead of normalizing that historical output.
    failure={}
    for name in ['round035_105_completed_checkpoint_receipt.json','round035_105_completed_checkpoint_stderr.txt']:
        raw=(WORK/'records'/name).read_bytes()
        failure[name]={'bytes':len(raw),'sha256':sha(raw),'base64':base64.b64encode(raw).decode()}
    failure_path=WORK/'records/round035_105_checkpoint_failure_exact.json'
    put(failure_path,(json.dumps(failure,ensure_ascii=False,indent=2)+'\n').encode())
    new_paths.append(failure_path.relative_to(ROOT))
    git('add','--',*[str(p) for p in new_paths])
    git('diff','--cached','--check')
    git('commit','-m','Merge disjoint reviewed research registrations without changing theorem bindings')
    print(json.dumps({'merge_commit':git('rev-parse','HEAD').stdout.decode().strip(),
                      'receipt':str(receipt.relative_to(ROOT)),'new_paths':[str(p) for p in new_paths],
                      'merged_registry':result['merged_registry'],'check':check['result']},ensure_ascii=False),flush=True)


if __name__=='__main__':main()
