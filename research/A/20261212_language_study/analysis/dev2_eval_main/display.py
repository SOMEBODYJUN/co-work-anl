"""Display all substantive fields; later same-route drafts show exact changes.

This is an evaluation viewing aid, not an automatic semantic scorer.
"""
from pathlib import Path
import datetime
import hashlib
import json
import sys

BASE = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def semantic(value):
    out = {k: v for k, v in value.items() if k not in {
        'cost', 'reader', 'source_id', 'source_sha', 'read_sources',
        'previous_sha256', 'input_first_refs', 'arm', 'revision_delta'}}
    return out


def compact(value):
    if isinstance(value, dict):
        return {k: compact(v) for k, v in value.items() if k not in {'source_sha'}}
    if isinstance(value, list):
        return [compact(v) for v in value]
    return value


def display(sid, arms):
    previous = None
    for arm in arms:
        name = sid + ('.first' if arm in {'primary', 'independent'} else '') + '.json'
        path = BASE / 'outputs' / arm / name
        if not path.exists():
            print(sid, arm, 'MISSING')
            continue
        value = semantic(json.loads(path.read_text()))
        if previous and arm in {'m0', 'm0_extra'}:
            shown = {k: v for k, v in value.items() if k != 'claims' and previous.get(k) != v}
            before = {r['id']: r for r in previous.get('claims', [])}
            after = {r['id']: r for r in value.get('claims', [])}
            shown['changed_claims'] = [v for k, v in after.items() if before.get(k) != v]
            shown['deleted_claim_ids'] = [k for k in before if k not in after]
            view = 'exact difference from previous same-route output; no self-reported delta scoring'
        else:
            shown = value
            view = 'all substantive fields with exact evidence'
        text = json.dumps(compact(shown), ensure_ascii=False, separators=(',', ':'))
        print(sid, arm, view, text)
        with (HERE / 'reads.jsonl').open('a') as stream:
            stream.write(json.dumps(dict(
                utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                role='Main arms after locked reference', sid=sid, arm=arm,
                path=str(path), sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                displayed_chars=len(text), scope=view, command=sys.argv), ensure_ascii=False) + '\n')
        if arm in {'primary', 'm0', 'm0_extra'}:
            previous = value


if __name__ == '__main__':
    display(sys.argv[1], sys.argv[2:] or ['primary', 'independent', 'm0', 'm0_extra', 'm2'])
