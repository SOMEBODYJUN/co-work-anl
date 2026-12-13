"""Rank candidate source threads by their influence on a paired attendance bound."""
import argparse
import json
import sqlite3
from pathlib import Path

import pandas as pd

from compare import DATA, HERE, STATUS, summarize


def select(data, count):
    stages = data.groupby('person_id').stage.nunique()
    paired = data.loc[data.person_id.map(stages).eq(2)].copy()
    sizes = paired.groupby(['person_id', 'stage']).application_id.transform('size')
    paired['weight'] = 1 / (sizes * len(stages[stages.eq(2)]))
    candidates = paired.loc[
        paired.expanded.eq(0) & paired.requiring_negative_evidence.isna()
    ].copy()
    # With one thread the review cost is shared by all of its events.
    # Multi-thread rows remain in the bounds and are not selected this way.
    candidates['thread_id'] = candidates.source_docs.map(json.loads).map(
        lambda docs: docs[0] if len(docs) == 1 else None
    )
    by_source = (
        candidates.dropna(subset=['thread_id'])
        .groupby('thread_id')
        .weight.agg(events='size', max_width_reduction='sum')
        .reset_index()
    )
    ranked = by_source.sort_values(
        ['max_width_reduction', 'thread_id'], ascending=[False, True]
    )
    selected = ranked.head(count).thread_id
    chosen = candidates.loc[candidates.thread_id.isin(selected)]
    widest = by_source.sort_values(['events', 'thread_id'], ascending=[False, True]).head(count)
    design = {
        'paired_labels': int(stages.eq(2).sum()),
        'candidate_rows': len(candidates),
        'single_thread_candidate_rows': int(candidates.thread_id.notna().sum()),
        'selected_threads': selected.tolist(),
        'selected_rows': len(chosen),
        'max_paired_width_reduction': float(chosen.weight.sum()),
        'max_paired_width_reduction_by_row_count': float(widest.max_width_reduction.sum()),
        'row_count_threads': widest.thread_id.tolist(),
    }
    return ranked, chosen, design


def apply_reviews(data, sample, path):
    reviews = pd.read_csv(path, keep_default_na=False)
    if not reviews.application_id.is_unique or set(reviews.application_id) != set(sample.application_id):
        raise ValueError('Each frozen selection row must be reviewed exactly once.')
    if not (set(reviews.status) | set(reviews.adjudicated_status)) <= STATUS.keys():
        raise ValueError('Unsupported review status.')
    with sqlite3.connect((DATA / 'current_fusion.sqlite').as_uri() + '?mode=ro&immutable=1', uri=True) as con:
        sources = pd.read_sql_query('SELECT source_id, thread_id, sha, text FROM source_documents', con)
    joined = reviews.merge(sample[['application_id', 'thread_id']], on='application_id', validate='1:1')
    checked = joined.merge(sources, on=['source_id', 'thread_id', 'sha'], validate='m:1')
    if len(checked) != len(reviews):
        raise ValueError('Missing or mismatched sources for review evidence.')
    for row in checked.itertuples(index=False):
        if not row.quote or row.text[row.start:row.end] != row.quote:
            raise ValueError(f'Invalid source span for {row.application_id}.')
    data = data.merge(reviews, on='application_id', how='left', validate='1:1')
    data['recalibrated'] = data.requiring_negative_evidence.where(
        data.status.isna(), data.status.map(STATUS)
    )
    data['adjudicated_attendance'] = data.requiring_negative_evidence.where(
        data.adjudicated_status.isna(), data.adjudicated_status.map(STATUS)
    )
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--reviews', type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    data = pd.read_csv(HERE / 'followup/matrix.csv')
    ranked, sample, design = select(data, count=6)
    ranked.to_csv(args.output / 'ranked_threads.csv', index=False)
    wide = pd.read_csv(DATA / 'application_analysis_wide.csv', low_memory=False)
    details = ['application_id', 'school', 'department', 'program', 'phase']
    selection = sample.merge(wide[details], on='application_id', validate='1:1')
    cols = ['thread_id', 'application_id', 'person_id', 'stage', 'weight', *details[1:]]
    selection[cols].sort_values(['thread_id', 'application_id']).to_csv(
        args.output / 'selection.csv', index=False
    )
    summary = {
        'design': design,
        'before': summarize(data, 'requiring_negative_evidence'),
    }
    if args.reviews:
        updated = apply_reviews(data, sample, args.reviews)
        summary['after'] = summarize(updated, 'recalibrated')
        updated['direct_review_positives_only'] = updated.recalibrated.mask(
            updated.status.eq('inferred_yes')
        )
        summary['after_with_new_positive_inferences_left_unknown'] = summarize(
            updated, 'direct_review_positives_only'
        )
        summary['after_independent_adjudication'] = summarize(updated, 'adjudicated_attendance')
        summary['reviews'] = updated.status.value_counts().to_dict()
        summary['adjudicated_reviews'] = updated.adjudicated_status.value_counts().to_dict()
        summary['by_stage'] = (
            updated.dropna(subset=['status']).groupby(['stage', 'status']).size().unstack(fill_value=0)
            .to_dict(orient='index')
        )
        m = ['application_id', 'person_id', 'stage', 'requiring_negative_evidence', 'status', 'recalibrated',
             'direct_review_positives_only', 'adjudicated_status', 'adjudicated_attendance']
        updated[m].to_csv(args.output / 'recalibrated.csv', index=False)
    (args.output / 'summary.json').write_text(json.dumps(summary, indent=2, ensure_ascii=False) + '\n')


if __name__ == '__main__':
    main()
