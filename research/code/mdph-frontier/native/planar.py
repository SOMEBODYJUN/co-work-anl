"""Apply the same angular suite to the rotational part of public pose graphs."""
from pathlib import Path
import csv
import io
import os
import subprocess
import sys
import tempfile

binary = Path(__file__).resolve().parents[1] / 'sync' / 'sync'
out = None
for label in ['MITb','INTEL']:
    path = Path(os.environ['GRAPH_DATA']) / 'pg' / 'data' / f'input_{label}_g2o.g2o'
    rows = [line.split() for line in path.read_text().splitlines() if line]
    angles = {int(s[1]):float(s[4]) for s in rows if s[0]=='VERTEX_SE2'}
    edges = [(int(s[1]),int(s[2]),float(s[5]),float(s[-1])) for s in rows if s[0]=='EDGE_SE2']
    for weighted in [False,True]:
        with tempfile.NamedTemporaryFile(mode='w') as f:
            print(len(angles),len(edges),file=f)
            for k in range(len(angles)):
                print(angles[k],0,file=f)
            for i,j,theta,w in edges:
                print(i,j,theta,w if weighted else 1.,file=f)
            f.flush()
            case = label + ('_weighted' if weighted else '_uniform')
            result = subprocess.check_output([binary,'--external',f.name,case,'1200','1e-7','3'],text=True)
            for row in csv.DictReader(io.StringIO(result)):
                del row['rmse'],row['init_rmse']
                if out is None:
                    out = csv.DictWriter(sys.stdout,fieldnames=list(row))
                    out.writeheader()
                out.writerow(row)
            sys.stdout.flush()
