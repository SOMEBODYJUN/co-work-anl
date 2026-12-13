"""Audit hand-coded observations against frozen texts. Run with Python 3.10+."""
import csv
import hashlib
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
STUDY = HERE.parent.parent
ROOT = STUDY.parents[2]
DB = ROOT / 'data/current/current_fusion.sqlite'


def read(path, delim='|'):
    with path.open(encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter=delim))


def write(path, data):
    with path.open('w', encoding='utf8', newline='') as f:
        out = csv.DictWriter(f, list(data[0]), delimiter='\t', lineterminator='\n')
        out.writeheader()
        out.writerows(data)


def evidence(obs, docs):
    result = []
    for row in obs:
        src = docs[row['source_id']]
        for field, values in row.items():
            if not field.endswith('_spans') or values == '?':
                continue
            for span in values.split('~'):
                text = src['text']
                assert text.count(span) == 1, (row['unit'], field, span, text.count(span))
                start = text.index(span)
                result.append(dict(unit=row['unit'], source_id=src['source_id'],
                    role=field[:-6], start=start, end=start+len(span), quote=span,
                    source_sha=src['sha'], text_sha256=hashlib.sha256(text.encode()).hexdigest()))
    return result


def main():
    assert hashlib.sha256(DB.read_bytes()).hexdigest() == '0b3ead20613cc42e033e792a9e94895492c8c1429d7352b86af691fd9b1c3f50'
    with sqlite3.connect(DB.as_uri()+'?mode=ro&immutable=1', uri=True) as db:
        db.row_factory = sqlite3.Row
        docs = {row['source_id']: row for row in db.execute('SELECT * FROM source_documents')}
    obs = read(HERE/'observations.psv')
    spans = evidence(obs, docs)
    print(len(obs), 'paths,',len(spans),'anchored spans')
    write(HERE/'evidence.tsv', spans)


if __name__ == '__main__':
    main()
