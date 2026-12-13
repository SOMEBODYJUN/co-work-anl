"""Relate a locked factor diagnostic to a narrower original-source measurement."""
import json
from pathlib import Path
import sqlite3

import pandas as pd
from sklearn.metrics import log_loss

BASE = Path(__file__).resolve().parent
DB = BASE.parents[3] / 'data/current/current_fusion.sqlite'


def evaluate():
    source = pd.read_csv(BASE / 'initial/predictions.csv')
    target = source[(source.model == 'fa3') & (source.indicator == 'choice_tradeoff') & (source.reported == 1)]
    means = target.groupby(['doc_id', 'family'], as_index=False).probability.mean()
    groups = []
    for stratum, ascending in [('low', True), ('high', False)]:
        rows = means.sort_values(['probability', 'doc_id'], ascending=[ascending, True]).drop_duplicates('family').head(8)
        groups.append(rows.assign(stratum=stratum))
    subset = pd.concat(groups).set_index('doc_id')
    panel = json.loads((BASE / 'feedback/choice_reviews.json').read_text())
    with sqlite3.connect(DB.as_uri() + '?mode=ro&immutable=1', uri=True) as db:
        records = []
        for sid, read_scope, kind, observed, eid, field, quote, interpretation in panel['reviews']:
            assert field in {'text','title'}
            row = db.execute(f'SELECT {field},sha,thread_id FROM source_documents WHERE source_id=?', (eid,)).fetchone()
            assert row[2] == sid
            start = row[0].index(quote)
            row = dict(doc_id=sid, evidence_source=eid, sha=row[1], field=field, start=start, end=start+len(quote),
                       quote=quote, interpretation=interpretation, read_scope=read_scope, interpretation_kind=kind,
                       firsthand_action_reported=int(observed) if observed else None,
                       old_choice=1, **subset.loc[sid].to_dict())
            records.append(row)
    revised = pd.DataFrame(records)
    assert set(revised.doc_id) == set(subset.index)
    known = revised[revised.firsthand_action_reported.notna()]
    groups = revised.groupby('stratum').firsthand_action_reported.agg(['size','count','sum']).to_dict('index')
    summary = {**{k:panel[k] for k in ('measurement','diagnostic','reviewer')}, 'group_counts': groups,
               'old_target_on_same_adjudicated_subset_log_loss': log_loss(known.old_choice, known.probability, labels=[0,1]),
               'narrow_target_on_same_adjudicated_subset_log_loss': log_loss(known.firsthand_action_reported, known.probability, labels=[0,1]),
               'known_exact_matches': int(known.firsthand_action_reported.sum()), 'known_repost_as_separate_level': int((known.interpretation_kind == 'repost').sum()),
               'interpretation': 'Same fixed OOF probabilities scored under two substantive definitions, not an attempt to train or validate a new choice predictor. Extreme-score old-positive sample; no accuracy or prevalence generalization.'}
    return revised, summary


if __name__ == '__main__':
    revised, summary = evaluate()
    revised.to_csv(BASE/'feedback/choice_observations.csv', index=False)
    (BASE/'feedback/choice_recalculation.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps(summary, ensure_ascii=False, indent=2))
