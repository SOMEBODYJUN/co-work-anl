"""From repo root. Check first-run hashes and isolate the three preregistered changes."""
import csv
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
APP = ROOT / 'research/next_stage/B03/gate_joint/run.py'


def rows(file, sep=','):
    with file.open(encoding='utf-8', newline='') as src:
        return list(csv.DictReader(src, delimiter=sep))


def run_trial(folder, name):
    source = HERE/'input'
    if name == 'review':
        source = HERE/'review/input'
    elif name != 'first':
        source = folder / ('input_' + name)
        shutil.copytree(HERE/'input', source)
        path = source / 'observations.psv'
        data = rows(path, '|')
        by_id = {r['gate']: r for r in data}
        if name == 'same_paper':
            # The single shared key is a hypothetical identity only.
            by_id['CR02']['work'] = 'xd_model'
            by_id['CR02']['link'] = 'context'
        elif name == 'related_algorithm':
            by_id['CR05']['link'] = 'context'
        elif name == 'narrow_overview':
            by_id['CR01']['tasks'] = by_id['CR03']['tasks'] = '?'
        else:
            raise ValueError(name)
        with path.open('w', encoding='utf-8', newline='') as out:
            writer = csv.DictWriter(out, fieldnames=data[0], delimiter='|', lineterminator='\n')
            writer.writeheader()
            writer.writerows(data)
    out = folder/name
    subprocess.run([sys.executable, '-B', str(APP), str(out), '--heldout', str(source)], check=True)
    if name in ('first', 'review'):
        manifest = HERE/('first_run.sha256' if name == 'first' else 'review/review.sha256')
        subprocess.run(['sha256sum', '--quiet', '-c', str(manifest)], cwd=out, check=True)
        assert (out/'run.json').read_bytes() == (HERE/name/'run.json').read_bytes()
        for path in (HERE/name).glob('*.csv'):
            original = rows(out/path.name)
            first = [r for r in original if r.get('cohort') == 'heldout' or (
                    path.stem == 'evidence' and r['gate'].startswith('CR'))]
            assert rows(path) == first, path
    def subset(table):
        return [r for r in rows(out/(table+'.csv')) if r['cohort'] == 'heldout'
                and r.get('linkage','supported') == 'supported']
    coverage, = subset('coverage')
    compare = {r['policy']: r for r in subset('comparison')}
    pairs = subset('pairs')
    if name == 'same_paper':
        pair, = pairs
        assert (pair['gate_a'], pair['gate_b'], pair['observed_difference'],
                pair['min_difference'], pair['max_difference']) == ('CR01','CR02','0','0','5')
    else:
        assert not pairs
    if name in ('first','review'):
        count = ('3','2') if name == 'first' else ('0','0')
        assert (coverage['typed_with_outcome'],coverage['typed_outcome_sessions']) == count
    if name == 'review':
        for file in ('comparison.csv','scores.csv','pairs.csv'):
            assert (folder/'first'/file).read_bytes() == (out/file).read_bytes()
    result = [coverage[k] for k in ('typed_gates','typed_sessions','linked_families','pairs')]
    result += [compare['base']['observed']]
    result += [compare['method'][k] for k in ('observed','difference','difference_min','difference_max')]
    assert result == {
        'first': '3 2 1 0 1 1 0 -1 1',
        'review': '3 2 1 0 1 1 0 -1 1',
        'same_paper': '3 2 1 1 1 1 0 -1 1',
        'related_algorithm': '4 3 2 0 1/2 1 1/2 -1/2 1',
        'narrow_overview': '1 1 1 0 1 1 0 -1 1',
    }[name].split(), (name,result)
    print(','.join([name]+result+[coverage['typed_with_outcome'],coverage['typed_outcome_sessions']]))


def main():
    subprocess.run(['sha256sum', '--quiet', '-c', 'pre_run.sha256'], cwd=HERE, check=True)
    subprocess.run(['sha256sum', '--quiet', '-c', str(HERE/'tools.sha256')], cwd=ROOT, check=True)
    source = {d['source_id']: d for name in ('articles','comments')
              for d in map(json.loads, (ROOT/'data/sources'/f'{name}.jsonl').open(encoding='utf-8'))}
    for line in (HERE/'source.txt').read_text().splitlines()[2:]:
        sid, _, _, doc_sha, text_sha = line.split()
        assert source[sid]['sha'] == doc_sha
        assert hashlib.sha256(source[sid]['text'].encode()).hexdigest() == text_sha
    for r in rows(HERE/'first/evidence.csv'):
        doc = source[r['source_id']]
        assert doc['text'][int(r['start']):int(r['end'])] == r['quote']
        assert doc['sha'] == r['source_sha']
    print('case,typed_gates,typed_sessions,linked_families,pairs,base,method,difference,minimum,maximum,typed_with_outcome,typed_outcome_sessions')
    with TemporaryDirectory(dir=HERE) as tmp:
        for name in ('first', 'same_paper', 'related_algorithm', 'narrow_overview', 'review'):
            run_trial(Path(tmp),name)


if __name__ == '__main__':
    main()
