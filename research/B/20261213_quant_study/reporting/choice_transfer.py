"""Re-evaluate a locked report-factor score against new source judgments."""
import argparse
import json
import sqlite3
from pathlib import Path

import pandas as pd
from sklearn.metrics import roc_auc_score


HERE = Path(__file__).resolve().parent
DATA = HERE.parents[3] / 'data/current'


def candidate_panel(con):
    predictions = pd.read_csv(HERE / 'initial/predictions.csv')
    target = predictions.loc[predictions.indicator.eq('choice_tradeoff')]
    scores = target.groupby(['doc_id', 'family', 'reported', 'model']).probability.mean().unstack()
    scores = scores.reset_index().sort_values('doc_id')
    old = pd.read_csv(HERE / 'feedback/choice_observations.csv')
    sources = pd.read_sql_query(
        "SELECT source_id AS doc_id, length(text) AS chars FROM source_documents WHERE kind='article'", con
    )
    scores = scores.merge(sources, on='doc_id', validate='1:1')
    # Keep a review budget cap and exclude whole families used to develop the measurement.
    scores = scores.loc[~scores.family.isin(old.family) & scores.chars.le(5000)].copy()
    scores['increment'] = scores.fa3 - scores.metadata
    scores = scores.sort_values(['doc_id'])
    scores = scores.loc[~scores.family.duplicated(keep=False)].copy()
    samples = []
    for reported, block in scores.groupby('reported'):
        # Draw from tails of the change over metadata, while leaving the middle out.
        # The annotation input below is shuffled and carries no old labels or model outputs.
        block = block.sort_values(['increment', 'doc_id'])
        for side, tail in [('decrease', block.head(12)), ('increase', block.tail(12))]:
            draws = tail.sample(n=4, random_state=731 + int(reported))
            samples.append(draws.assign(stratum=side))
    return pd.concat(samples).sort_values('doc_id')


def verify(con, panel, reviews):
    if not reviews.doc_id.is_unique or set(reviews.doc_id) != set(panel.doc_id):
        raise ValueError('Review the frozen document panel exactly once.')
    if not set(reviews.status) <= {'yes', 'no', 'unknown'}:
        raise ValueError('Unrecognized decision report status.')
    sources = pd.read_sql_query(
        'SELECT source_id, thread_id, sha, text FROM source_documents', con
    )
    joined = reviews.merge(sources, on=['source_id', 'sha'], validate='m:1')
    if len(joined) != len(reviews) or not joined.doc_id.eq(joined.thread_id).all():
        raise ValueError('Review source is absent or belongs to a different thread.')
    for row in joined.itertuples(index=False):
        if not row.quote or row.text[row.start:row.end] != row.quote:
            raise ValueError(f'Invalid source span: {row.doc_id}')


def score(panel, reviews):
    result = panel.merge(reviews, on='doc_id', validate='1:1')
    result['narrow'] = result.status.map({'yes': 1, 'no': 0})
    counts = result.groupby(['reported', 'stratum', 'status']).size().rename('n').reset_index()
    known = result.dropna(subset=['narrow'])
    metrics = {}
    ranking = {}
    for scope, labels in [
        ('author', known.narrow),
        ('author_or_commenter', known.narrow.where(known.commenter_only.eq(0), 1)),
    ]:
        metrics[scope] = {}
        ranking[scope] = {}
        for col in ['reported', 'metadata', 'fa1', 'fa2', 'fa3']:
            if labels.nunique() == 2:
                metrics[scope][col] = float(roc_auc_score(labels, known[col]))
            rank = known[col].rank(method='average', ascending=False)
            ranking[scope][col] = [
                {'doc_id': doc, 'rank': float(score)}
                for doc, score in zip(known.loc[labels.eq(1), 'doc_id'], rank.loc[labels.eq(1)])
            ]
    summary = {
        'docs': len(result), 'families': result.family.nunique(),
        'known': len(known), 'positives': int(known.narrow.sum()),
        'cells': counts.to_dict(orient='records'), 'auc_within_deliberate_panel': metrics,
        'positive_midrank': ranking,
    }
    return result, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    parser.add_argument('--reviews', type=Path)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    db = DATA / 'current_fusion.sqlite'
    with sqlite3.connect(db.as_uri() + '?mode=ro&immutable=1', uri=True) as con:
        panel = candidate_panel(con)
        panel[['doc_id']].sample(frac=1, random_state=732).to_csv(
            args.out / 'read_order.csv', index=False
        )
        if args.reviews:
            reviews = pd.read_csv(args.reviews, keep_default_na=False)
            verify(con, panel, reviews)
            result, summary = score(panel, reviews)
            result.to_csv(args.out / 'comparisons.csv', index=False)
            (args.out / 'summary.json').write_text(
                json.dumps(summary, indent=2, ensure_ascii=False) + '\n'
            )


if __name__ == '__main__':
    main()
