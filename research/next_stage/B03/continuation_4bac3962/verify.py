"""Check attribution and arithmetic with hand-derived identities, then byte-replay."""
import csv
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
RESULTS=HERE/'results'


def read(file):
    with (RESULTS/file).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))


def files(path):
    return {p.name:p.read_bytes() for p in path.iterdir()}


def main():
    meta=json.loads((RESULTS/'inputs.json').read_text())
    for key,value in meta['files'].items():
        assert hashlib.sha256((ROOT/key).read_bytes()).hexdigest()==value,key
    sources=read('reviewed.csv')
    assert len(sources)==65 and sum(r['kind']=='article' for r in sources)==18
    assert len({r['sid'] for r in sources})==65
    matrix={r['id']:r for r in read('matrix.csv')}
    assert len(matrix)==30 and len({r['session'] for r in matrix.values()}-{'?'})==21
    assert [k for k,r in matrix.items() if r['individual']!='?']==['E2']
    assert matrix['E2']['stratum']=='control' and matrix['E2']['individual']=='pass'
    assert matrix['I1']['session']==matrix['I2']['session']
    assert matrix['I2']['english']=='P' and matrix['I1']['english']=='?'
    assert matrix['J1']['individual']==matrix['H1']['individual']==matrix['G1']['individual']=='?'
    assert [r['id'] for r in read('english_targets.csv')]==['E02','C4','D5','I2']
    # Direct hand check by source: B=-1, C=(0+0-1/2-1)/4, E=G=+1, D=H=I=J=0.
    rows={(r['scope'],r['second']):r for r in read('comparison.csv')}
    assert [k for k,r in matrix.items() if r['program_result']!='?' and r['stratum']=='typed']==['B1','B2','C1','E3']
    assert F(rows['typed_program','M']['difference'])==0
    c=F(-3,8)
    assert F(rows['typed','M']['difference'])==(-1+c+2)/8==F(5,64)
    assert F(rows['named_gate','M']['difference'])==(-1+c+1)/6==F(-1,16)
    assert F(rows['without_XH-6CDAE4E230','M']['difference'])==c/7
    assert F(rows['two_schools_modeling','C']['hit'])==F(3,2)
    assert F(rows['two_schools_modeling','M']['hit'])==F(1,2)
    assert F(rows['typed','M']['lo'])==F(-6,8) and F(rows['typed','M']['hi'])==1-F(1-c,8)
    # Every question category and channel appears at least once. Exclude zero columns by inclusion-exclusion.
    n=7**3-3*(3**3)+3
    assert len(read('channel_scenarios.csv'))==n==265
    with TemporaryDirectory() as td:
        out=Path(td)/'rerun'
        subprocess.run([sys.executable,'-B',str(HERE/'calculate.py'),str(out)], check=True)
        assert files(out)==files(RESULTS)
    print(f"{len(files(RESULTS))} outputs reproduced. Source keys and hand checks passed.")


if __name__=='__main__':
    main()
