import hashlib
import json
from pathlib import Path

project = Path('work/notes-86e9d9c07ea94a6f/notes/DG/project')
ledger_path = project / 'ledger.json'
ledger = json.loads(ledger_path.read_text())

def refresh_artifact_hashes():
    for artifact in ledger['artifacts']:
        path = project / artifact['path']
        if path.is_file():
            artifact['sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()

def refresh_page_units(artifact_id: str, filename: str):
    path = project / filename
    lines = path.read_text().splitlines()
    headings = {}
    for number, line in enumerate(lines, 1):
        match = __import__('re').match(r'^#{2,3} (?:物理)?第 (\d+) 页$', line)
        if match:
            headings[int(match.group(1))] = number
        else:
            match = __import__('re').match(r'^## 物理页 (\d+)$', line)
            if match:
                headings[int(match.group(1))] = number
    assert set(headings) == set(range(1, 68)), sorted(set(range(1, 68)) - set(headings))
    units = [u for u in ledger['target_units'] if u['artifact_id'] == artifact_id]
    assert len(units) == 67
    for unit in units:
        page = int(unit['id'].split('-')[1])
        start = headings[page]
        end = headings[page + 1] - 1 if page < 67 else len(lines)
        unit['start_line'] = start
        unit['end_line'] = end
        unit['text_sha256'] = hashlib.sha256('\n'.join(lines[start - 1:end]).encode()).hexdigest()

refresh_artifact_hashes()
refresh_page_units('transcription', 'source-transcript.md')
refresh_page_units('study', 'study-notes.md')
ledger['final_rounds'] = []
ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + '\n')
print('refreshed artifact hashes and 134 page target units; cleared stale final rounds')
