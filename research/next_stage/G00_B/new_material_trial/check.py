"""Verify the independent hand calculation and replay in temporary subdirectories."""
import csv
from fractions import Fraction as F
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SCORER = ROOT/'research/next_stage/B03/gate_joint/run.py'
# Rowwise hand checks: covered, covers all, low and high difference relative to O+C.
EXPECTED = {
    'NT03': {'C':(1,0,0,0), 'M':(2,1,0,1), 'I':(1,0,-1,1)},
    'NT04': {'C':(2,1,0,0), 'M':(1,0,-1,-1), 'I':(1,0,-1,-1)},
    'NT06': {'C':(0,0,0,0), 'M':(0,0,-1,1), 'I':(0,0,-1,1)},
    'RT01': {'C':(1,1,0,0), 'M':(1,1,0,0), 'I':(1,1,0,0)},
}
CASES = {
    'first_outputs': (['NT03','NT04','NT06'],7,5,1),
    'scopes/without_named': (['NT04','NT06'],6,4,1),
    'scopes/narrow': (['NT06'],2,1,0),
    'retest': (['RT01'],2,1,0),
}


def heldout(folder, name):
    with (folder/(name+'.csv')).open(encoding='utf-8', newline='') as stream:
        return [r for r in csv.DictReader(stream) if r['cohort']=='heldout']


def inspect(folder, case):
    gates, raw, linked, pairs = CASES[case]
    scores=heldout(folder,'scores')
    assert len(scores)==len(gates)*8
    for r in scores:
        assert r['gate'] in gates
        plan={'base':'C','method':'M'}.get(r['policy'], 'I' if r['linkage']=='exact' else 'M')
        assert r['item']==plan and r['route_supported']=='0'
        values=tuple(int(r[k]) for k in ('observed','covered_all_reported','difference_min','difference_max'))
        assert values==EXPECTED[r['gate']][plan]
        assert int(r['difference'])==values[0]-EXPECTED[r['gate']]['C'][0]
    columns=('observed','covered_all_reported','difference_min','difference_max')
    comparisons=heldout(folder,'comparison')
    assert len(comparisons)==8
    for r in comparisons:
        plan={'base':'C','method':'M'}.get(r['policy'], 'I' if r['linkage']=='exact' else 'M')
        assert int(r['groups'])==int(r['gates'])==len(gates)
        for j, k in enumerate(columns):
            assert F(r[k])==F(sum(EXPECTED[g][plan][j] for g in gates), len(gates))
        assert F(r['difference'])==F(r['observed'])-F(sum(EXPECTED[g]['C'][0] for g in gates), len(gates))
    matches=heldout(folder,'pairs')
    assert len(matches)==pairs
    if pairs:
        pair=matches[0]
        assert tuple(pair[k] for k in ('gate_a','gate_b','both_typed','shared_recall',
                                        'observed_difference','min_difference','max_difference'))==(
            'NT01','NT02','0','1','','0','6')
    coverage=heldout(folder,'coverage')
    assert len(coverage)==2
    for row in coverage:
        assert int(row['observed_rows'])==raw
        assert int(row['linked_sessions'])==int(row['linked_gates'])==linked
        assert int(row['typed_sessions'])==int(row['typed_gates'])==len(gates)
        assert int(row['typed_with_outcome'])==0


def run(inputs, out):
    subprocess.run([sys.executable,'-B',str(SCORER),str(out),'--heldout',str(inputs)], cwd=ROOT, check=True)


def test_sensitivity(work, label, which, gate, **change):
    target=work/label
    shutil.copytree(HERE/which/'input',target/'input')
    path=target/'input/observations.psv'
    with path.open(encoding='utf-8',newline='') as fh:
        rows=list(csv.DictReader(fh,delimiter='|'))
    edited,=[r for r in rows if r['gate']==gate]
    edited.update(**change)
    with path.open('w',encoding='utf-8',newline='') as fh:
        wr=csv.DictWriter(fh,fieldnames=list(rows[0]),delimiter='|',lineterminator='\n')
        wr.writeheader()
        wr.writerows(rows)
    run(target/'input',target/'run')
    print(label, json.dumps({(r['linkage']+'_'+r['policy']):[
        r[k] for k in ('gates','observed','difference','difference_min','difference_max')]
        for r in heldout(target/'run','comparison') if r['policy'] in ('method','global')},sort_keys=True))


def main():
    for lock in ('first.sha256','retest/first.sha256'):
        subprocess.run(['sha256sum','--quiet','-c',str(HERE/lock)],cwd=ROOT,check=True)
    for program, result in [('cold_start/retrieve.py','cold_start/rank.txt'),('retest/leads_new.py','retest/retrieval.txt')]:
        assert subprocess.check_output([sys.executable,'-B',str(HERE/program)],cwd=ROOT)==(HERE/result).read_bytes()
    with tempfile.TemporaryDirectory(dir=HERE) as name:
        temp=Path(name)
        for case in CASES:
            source=HERE/case
            run(source/'input',temp/case)
            inspect(temp/case,case)
            assert {p.name:p.read_bytes() for p in (temp/case).iterdir()}=={
                p.name:p.read_bytes() for p in (source/'run').iterdir()}
            print(case, 'hand checks and replay passed')
        test_sensitivity(temp,'project_implementation','scopes/narrow','NT06',tasks='I')
        test_sensitivity(temp,'partial_modelling','scopes/without_named','NT04',task_complete='0')
        test_sensitivity(temp,'reading_partial','retest','RT01',task_complete='0')
        test_sensitivity(temp,'reading_out_of_scope','retest','RT01',link='unclear')


if __name__=='__main__':
    main()
