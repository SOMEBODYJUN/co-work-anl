"""Run a locked guided query study against the existing frozen-corpus tool."""
from pathlib import Path
import datetime
import hashlib
import json
import os
import subprocess
import sys

HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[1]
ROOT = STUDY.parents[2]
plan = json.loads((HERE / 'plan.json').read_text())
env = dict(os.environ)
env['A_SEARCH_DB'] = sys.argv[1]
for query in plan['queries']:
    command = [sys.executable, str(STUDY / 'tools/corpus.py'), 'search',
               *query['terms'], '--channel', query['channel'], '--mask', plan['mask'],
               '--origin', 'guided', '--limit', '4', '--distinct-threads']
    start = datetime.datetime.now(datetime.timezone.utc).isoformat()
    result = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, text=True)
    output = HERE / (query['id'] + '.json')
    if result.returncode:
        raise RuntimeError(result.stderr)
    data = json.loads(result.stdout)
    with output.open('x') as stream:
        stream.write(result.stdout)
    with (HERE / 'commands.jsonl').open('a') as stream:
        stream.write(json.dumps(dict(
            started_utc=start, completed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
            command=command, returncode=result.returncode, output=output.name,
            sha256=hashlib.sha256(output.read_bytes()).hexdigest()), ensure_ascii=False) + '\n')
    print(query['id'], data.get('total_sources'), data.get('total_threads'),
          [(r['source_id'], r.get('title')) for r in data['hits']])
