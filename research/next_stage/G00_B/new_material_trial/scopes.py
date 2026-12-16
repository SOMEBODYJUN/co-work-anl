"""Re-run frozen consumer with explicit subsets of the locked first inputs."""
import csv
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[3]
sys.path.insert(0, str(BASE/'cold_start'))
from retrieve import ids, docs, family, BASE as HEAD

def read(path):
    with path.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream, delimiter='|'))


def scope(out, keep):
    inputs = BASE/'first_outputs/input'
    new = out/'input'
    new.mkdir(parents=True, exist_ok=False)
    sources = {r['source_id'] for r in read(inputs/'observations.psv') if r['gate'] in keep}
    for original in sorted(inputs.glob('*.psv')):
        rows = read(original)
        with (new/original.name).open('w', encoding='utf-8', newline='') as f:
            wr = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='|', lineterminator='\n')
            wr.writeheader()
            wr.writerows(r for r in rows if (r['gate'] in keep if 'gate' in r else r['source_id'] in sources))
    subprocess.run([sys.executable,'-B',str(ROOT/'research/next_stage/B03/gate_joint/run.py'),
                    str(out/'run'),'--heldout',str(new)], check=True)


def history(out):
    rows = read(BASE/'first_outputs/input/observations.psv')
    results = []
    for s in sorted({r['source_id'] for r in rows}):
        articles = [k for k,r in docs.items() if r['kind']=='article' and family(k)==family(s)]
        paths = ['research/next_stage/B03', 'research/next_stage/G00_B',
                 'research/next_stage/A02/same_work_followup', 'research/B/*.md', 'research/next_stage/B*/*.md']
        def matches(keys):
            result = subprocess.run(['git','grep','-lE','|'.join(keys),HEAD,'--',*paths],
                                    cwd=ROOT,capture_output=True,text=True)
            assert result.returncode in (0,1), result.stderr
            return sorted(l.split(':',1)[1] for l in result.stdout.splitlines())
        direct = matches([s])
        for path in matches(articles):
            results.append({'source_id':s,'family':family(s),'direct':int(path in direct),
                            'family_in_prior':ids[s]['family_in_prior'],'path':path})
    with (out/'history.csv').open('w', encoding='utf-8', newline='') as stream:
        w = csv.DictWriter(stream, fieldnames=list(results[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(results)


if __name__ == '__main__':
    out=Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=False)
    history(out)
    scope(out / 'without_named', {'NT01','NT02','NT04','NT05','NT06','NT07'})
    scope(out / 'narrow', {'NT06','NT07'})
