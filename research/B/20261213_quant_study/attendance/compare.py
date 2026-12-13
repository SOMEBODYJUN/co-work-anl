"""Attendance bounds among reported named summer/pre admissions-entry invitations."""
import argparse
import json
from pathlib import Path
import sqlite3

import pandas as pd

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
DATA = REPO / 'data/current'
STATUS = {'yes': 1, 'inferred_yes': 1, 'no': 0, 'unknown': None}


def frame():
    wide = pd.read_csv(DATA / 'application_analysis_wide.csv', low_memory=False)
    eligible = wide.include.eq(1) & wide.activity_entry_value.eq(1)
    eligible &= wide.phase.str.startswith(('summer', 'pre'), na=False)
    data = wide.loc[eligible].copy()
    data['stage'] = data.phase.str.extract('^(summer|pre)')
    notes = pd.read_csv(HERE.parent / 'semantic/reading_notes.csv')
    data = data.merge(notes, on='application_id', how='left', validate='1:1')
    data['targeted'] = data.attendance_value.where(data.review.isna(), data.review.map(STATUS))
    return data


def choose(data):
    # First stable event per person and stage. Old targeted cases already have
    # adjudication, so this sample specifically audits the unreviewed negatives.
    unknown_basis = data.loc[data.review.isna() & data.attendance_value.eq(0)]
    first = unknown_basis.sort_values(['stage', 'person_id', 'application_id'])
    first = first.drop_duplicates(['stage', 'person_id'])
    sample = first.groupby('stage').sample(n=9, random_state=1280)
    cols = ['stage', 'application_id', 'person_id', 'source_docs', 'school', 'department', 'program']
    return sample[cols].sort_values(['stage', 'application_id'])


def summarize(data, status):
    by_stage = {}
    people = data.groupby(['person_id', 'stage'])[status].agg(total='size', known='count', yes='sum')
    people['lo'] = people.yes / people.total
    people['hi'] = (people.yes + people.total - people.known) / people.total
    for stage, rows in people.groupby(level='stage'):
        yes, known, total = int(rows.yes.sum()), int(rows.known.sum()), int(rows.total.sum())
        by_stage[stage] = {
            'events': total, 'persons': len(rows), 'yes': yes, 'no': known - yes,
            'unknown': total - known, 'reported_complete_case': yes / known,
            'event_weighted_bounds': [yes / total, (yes + total - known) / total],
            'person_weighted_bounds': [rows.lo.mean(), rows.hi.mean()],
        }
    lower = people.lo.unstack().dropna()
    upper = people.hi.unstack().dropna()
    complete = (people.yes / people.known).unstack().dropna()
    by_stage['common_people_summer_minus_pre'] = {
        'persons': len(lower),
        'all_unresolved_assignments_bounds': [
            (lower.summer - upper.pre).mean(), (upper.summer - lower.pre).mean(),
        ],
        'complete_known_people': len(complete),
        'complete_case_difference': (complete.summer - complete.pre).mean(),
    }
    return by_stage


def apply_source_review(data, sample, reviews_path):
    reviews = pd.read_csv(reviews_path, keep_default_na=False)
    sample_ids = set(sample.application_id)
    if not reviews.application_id.is_unique or set(reviews.application_id) != sample_ids:
        raise ValueError('Source review must cover the frozen sample exactly once.')
    if not set(reviews.status) <= STATUS.keys():
        raise ValueError('Unsupported review status.')
    source_path = DATA / 'current_fusion.sqlite'
    with sqlite3.connect(source_path.as_uri() + '?mode=ro&immutable=1', uri=True) as conn:
        evidence = pd.read_sql_query(
            'SELECT source_id, thread_id, sha, text FROM source_documents', conn
        ).set_index('source_id')
    joined = reviews.merge(sample[['application_id', 'source_docs']], on='application_id', validate='1:1')
    for row in joined.itertuples(index=False):
        source = evidence.loc[row.source_id]
        if source.thread_id not in json.loads(row.source_docs) or source.sha != row.sha:
            raise ValueError(f'Unmatched evidence for {row.application_id}')
        if not row.quote or source.text[row.start:row.end] != row.quote:
            raise ValueError(f'Invalid evidence span for {row.application_id}')
    reviewed = reviews.set_index('application_id').status
    validated = data.application_id.map(reviewed)
    data['new_review'] = validated
    data['expanded'] = data.targeted.where(validated.isna(), validated.map(STATUS))
    has_review = data.review.notna() | validated.notna()
    current_negative = data.attendance_observed.eq(0) | data.attendance_inferred.eq(0)
    inherited_only_negative = data.expanded.eq(0) & ~has_review & ~current_negative
    data['requiring_negative_evidence'] = data.expanded.mask(inherited_only_negative)
    summary = {
        'statuses': reviews.status.value_counts().to_dict(),
        'source_documents': reviews.source_id.nunique(),
        'person_labels': sample.person_id.nunique(),
        'mechanisms_among_supported_negatives': (
            reviews.loc[reviews.status.eq('no'), 'mechanism']
            .replace('', 'not_stated')
            .value_counts()
            .to_dict()
        ),
        'inherited_only_negatives_removed_by_sensitivity': int(inherited_only_negative.sum()),
    }
    return data, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--reviews', type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    data = frame()
    sample = choose(data)
    sample.to_csv(args.output / 'review_selection.csv', index=False)
    results = {
        'inherited_and_current_projected': summarize(data, 'attendance_value'),
        'targeted_review_already_saved': summarize(data, 'targeted'),
    }
    if args.reviews:
        data, review_summary = apply_source_review(data, sample, args.reviews)
        results['expanded_source_review'] = summarize(data, 'expanded')
        results['sensitivity_without_unreviewed_inherited_negatives'] = summarize(
            data, 'requiring_negative_evidence'
        )
        results['new_review'] = review_summary
        cols = ['application_id', 'person_id', 'stage', 'source_docs', 'attendance_value', 'review', 'targeted',
                'new_review', 'expanded', 'requiring_negative_evidence']
        data[cols].to_csv(args.output / 'matrix.csv', index=False)
    print(json.dumps(results, indent=2, ensure_ascii=False))
    (args.output / 'summary.json').write_text(json.dumps(results, indent=2, ensure_ascii=False) + '\n')


if __name__ == '__main__':
    main()
