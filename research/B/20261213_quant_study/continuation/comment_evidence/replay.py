"""Audit evidence anchors and measure thread- and speaker-level coverage."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

import pandas as pd
from scipy.stats import fisher_exact

from frame import ROOT, HERE

DIMENSIONS = ('timing', 'gate', 'credential', 'options')


def read_rows(path, delimiter=','):
    with path.open(encoding='utf8', newline='') as stream:
        return list(csv.DictReader(stream, delimiter=delimiter))


def load_measurements():
    frame = pd.read_csv(HERE / 'locked/frame.csv').set_index('doc_id')
    sample = frame.loc[[row['doc_id'] for row in read_rows(HERE / 'locked/review_ids.csv')]]
    assert len(sample) == sample.family.nunique() == 24
    with (ROOT / 'data/sources/articles.jsonl').open(encoding='utf8') as articles, \
         (ROOT / 'data/sources/comments.jsonl').open(encoding='utf8') as comments:
        sources = {row['source_id']: row for stream in (articles, comments)
                   for row in map(json.loads, stream) if row['thread_id'] in sample.index}
    evidence = []
    for channel in ('body', 'comments'):
        for row in read_rows(HERE / f'{channel}.psv', delimiter='|'):
            doc = sources[row['source_id']]
            assert row['dimension'] in DIMENSIONS and doc['text'].count(row['anchor']) == 1, row
            assert doc['kind'] == ('article' if channel == 'body' else 'comment')
            if channel == 'body':
                row['quality'] = 'explicit'
            # Untagged comments provide no identity bridge to other comments or body.
            evidence.append(dict(**row, channel=channel, thread_id=doc['thread_id'],
                                 start=doc['text'].index(row['anchor']),
                                 text_sha256=hashlib.sha256(doc['text'].encode()).hexdigest()))
    return sample, pd.DataFrame(evidence)


def compare(frame, evidence):
    rows = []
    for scope in ('explicit', 'context'):
        eligible = evidence if scope == 'context' else evidence[evidence.quality == 'explicit']
        for doc, thread in frame.iterrows():
            related = eligible[eligible.thread_id == doc]
            body = set(related.loc[related.channel == 'body', 'dimension'])
            comments = set(related.loc[related.channel == 'comments', 'dimension'])
            rows.append(dict(
                scope=scope, doc_id=doc, family=thread.family, has_cue=thread.has_comment_cue,
                body_chars=thread.body_chars, comment_chars=thread.comment_chars,
                comments=thread.comments, body_n=len(body), combined_n=len(body | comments),
                added_n=len(comments - body), body_two_or_more=int(len(body) >= 2),
                combined_two_or_more=int(len(body | comments) >= 2),
                speaker_two_or_more=int(related.groupby('source_id').dimension.nunique().ge(2).any()),
                **{f'body_{key}': int(key in body) for key in DIMENSIONS},
                **{f'combined_{key}': int(key in body | comments) for key in DIMENSIONS},
            ))
    return pd.DataFrame(rows)


def main(out):
    frame, evidence = load_measurements()
    panel = compare(frame, evidence)
    cells = []
    for scope, block in panel.groupby('scope'):
        for stratum, rows in [('all', block), ('cue', block[block.has_cue]),
                              ('no_cue', block[~block.has_cue])]:
            cells.append(dict(scope=scope, stratum=stratum, threads=len(rows),
                              threads_added=int(rows.added_n.gt(0).sum()),
                              **rows.drop(columns=['scope', 'doc_id', 'family', 'has_cue'])
                              .sum().astype(int).to_dict()))
    summary = pd.DataFrame(cells)
    tests = []
    for scope, rows in summary.groupby('scope'):
        sub = rows.set_index('stratum').loc[['cue', 'no_cue']]
        hits = sub.threads_added.to_numpy()
        table = [[int(hit), int(total - hit)] for hit, total in zip(hits, sub.threads)]
        tests.append(dict(scope=scope, counts=table,
                          fisher_p_two_sided=float(fisher_exact(table).pvalue)))
    out.mkdir(parents=True, exist_ok=False)
    evidence.to_csv(out / 'evidence.csv', index=False)
    panel.to_csv(out / 'coverage.csv', index=False)
    summary.to_csv(out / 'summary.csv', index=False)
    (out / 'contrast.json').write_text(json.dumps(tests, indent=2) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    main(parser.parse_args().output)
