"""Score the locked ranking on independent readings, preserving unresolved labels."""
import argparse
import csv
import json
from pathlib import Path
import sqlite3
from collections import Counter

HERE = Path(__file__).resolve().parent
DB = HERE.parents[4] / 'data/current/current_fusion.sqlite'
LOCKED = HERE / 'locked'


def read(path, delim=','):
    with path.open(encoding='utf8', newline='') as handle:
        return list(csv.DictReader(handle, delimiter=delim))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--reviews', type=Path, default=HERE/'review.psv')
    args = parser.parse_args()
    ranks = read(LOCKED/'ranks.csv')
    reviews = read(args.reviews, '|')
    expected = {r['doc_id'] for r in ranks}
    assert len(reviews) == len(expected) and {r['doc_id'] for r in reviews} == expected
    evidence = []
    label = {}
    with sqlite3.connect(DB.as_uri()+'?mode=ro&immutable=1', uri=True) as conn:
        for row in reviews:
            source = row['doc_id']
            val = row['label']
            assert val in ('yes','no','unknown'), row
            label[source] = val
            text, digest = conn.execute(
                "SELECT text,sha FROM source_documents WHERE source_id=? AND kind='article'",
                (source,)).fetchone()
            assert val != 'yes' or row['anchors'] != '?', row
            for quote in row['anchors'].split('~'):
                if quote == '?':
                    continue
                assert text.count(quote) == 1, (source, quote)
                at = text.index(quote)
                evidence.append(dict(doc_id=source, sha=digest, start=at, end=at+len(quote), quote=quote))
    args.output.mkdir(parents=True, exist_ok=True)
    for row in ranks:
        row['label'] = label[row['doc_id']]
    results = {}
    baseline = {r['doc_id'] for r in ranks if r['model'] == 'metadata'}
    for model in ('metadata','fa1','fa2','fa3'):
        items = {r['doc_id'] for r in ranks if r['model'] == model}
        counts = Counter(label[s] for s in items)
        gained = Counter(label[s] for s in items-baseline)
        lost = Counter(label[s] for s in baseline-items)
        results[model] = dict(total=len(items), yes=counts['yes'], no=counts['no'],
                              unknown=counts['unknown'], overlap_with_metadata=len(items&baseline),
                              net_yes_low=gained['yes']-lost['yes']-lost['unknown'],
                              net_yes_high=gained['yes']+gained['unknown']-lost['yes'],
                              added_yes_ids=sorted(s for s in items-baseline if label[s]=='yes'),
                              lost_yes_ids=sorted(s for s in baseline-items if label[s]=='yes'))
    (args.output/'metrics.json').write_text(json.dumps(results, indent=2)+'\n')
    for name, data in (('per_rank', ranks),('evidence', evidence)):
        with (args.output/(name+'.csv')).open('w', encoding='utf8', newline='') as handle:
            writer = csv.DictWriter(handle, data[0].keys(), lineterminator='\n')
            writer.writeheader()
            writer.writerows(data)


if __name__ == '__main__':
    main()
