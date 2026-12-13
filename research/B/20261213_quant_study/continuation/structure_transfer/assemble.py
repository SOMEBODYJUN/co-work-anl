"""Rebuild person-stage reports from the locked background profiles and lists."""
import json
import re
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
B = HERE.parents[1]
ROOT = B.parents[2]
J = B / 'joint_followup/structure'
P = B / 'portfolios'
sys.path[:0] = [str(J), str(P / 'v2')]
import measure
import readlists

SOFT = 'ZH-6B914725D8'
CAR = 'ZH-8B75F9CD9C'
COUNT = 'ZH-729109FDD8'
FOUR = 'XH-A240D3AB0A'
ACM = 'ZH-230F05FA6A'
PHASE = ['summer', 'pre']
LOCKS = {
    'DESIGN.md': '5f9404281979c0a3edc7e1b5f55fafd743bd47b560e16c3ee7a469e73a58b82c',
    'extensions.psv': 'b348cb75e7cbe4ecdddbbcf01331490653879c86ff90140fdae397d2efdd0ad0',
    'revisions.psv': 'd63120b294068de7d20ac9517d8ea1ef2546dd6f1ba098a50a1786faa919755b',
}


def save(df, out, name):
    df.to_csv(out / f'{name}.csv', index=False, float_format='%.12g')


def check_sources(docs, info, out):
    for path, locked in LOCKS.items():
        assert measure.sha(HERE / path) == locked
    tables = [pd.read_csv(HERE / f'{f}.psv', sep='|', dtype=str, keep_default_na=False)
              for f in ('extensions', 'revisions', 'stress')]
    references = []
    for src, tbl in zip(('extensions', 'revisions', 'stress'), tables):
        for i, row in enumerate(tbl.to_dict('records'), 2):
            sid = row['sid']
            doc = docs[sid]
            for anchor in (row.get('anchor') or row['evidence']).split('~'):
                # A repeated phrase records the first matching location only.
                start = doc['text'].index(anchor)
                references.append((src, i, sid, info[sid]['family'], doc['sha'], start, start + len(anchor),
                                   doc['text'].count(anchor), anchor))
    save(pd.DataFrame(references, columns='file line sid family db_sha start end matches text'.split()), out, 'anchors')
    return tables


def frame(docs, info, ledger, ext, out):
    # Reconstruct the two lexical searches for supplemental cases. Matches without
    # review are candidates only and cannot be interpreted as negative outcomes.
    prior = {f for ids in ledger.family_ids for f in json.loads(ids)}
    prior |= {info[s]['family'] for s in ext.sid}
    rows = []
    for sid in sorted(docs):
        doc, family = docs[sid], info[sid]['family']
        if doc['kind'] != 'article' or family in prior:
            continue
        t = doc['text']
        def joint(s):
            return bool(re.search('六级|cet[- ]?6|四六', s, re.I) and re.search('排名|rank|rk|绩点', s, re.I))
        first = ('预推' in t or '预报名' in t) and joint(t[:1800])
        rx = r'(?:六级|cet[- ]?6|四六).{0,8}[456][0-9]{2}'
        more = not info[sid]['family_in_prior'] and joint(t) and any(
            re.search(rx, s, re.I) for s in (t, doc['title'] or ''))
        if first or more:
            rows.append([sid, family, doc['sha'], int(first), int(more), info[sid]['wide'], info[sid]['b9'],
                         info[sid]['in_v1'], int(sid in {FOUR, ACM, 'ZH-943259A188', 'ZH-D93DEAB113'})])
    candidates = pd.DataFrame(rows, columns='sid family db_sha pre_clause broad_clause wide b9 v1 selected'.split())
    assert candidates.selected.sum() == 4
    save(candidates, out, 'candidates')


def background(ledger, ext, stress):
    profiles = {}
    def add(sid, phase, rank, cet, origin):
        key = (sid, phase)
        assert key not in profiles or profiles[key][:2] == (rank, cet)
        profiles[key] = (rank, cet, origin)
    for r in ledger[ledger.used].itertuples():
        add(r.doc, r.stage, r.rank, r.cet, 'locked')
    for r in ext.itertuples():
        add(r.sid, r.phase, r.rank, r.cet, 'extensions')
    for r in stress.itertuples():
        add(r.sid, r.phase, r.rank, r.cet, 'stress')
    return profiles


def build(out):
    docs, info, hashes = readlists.inputs(ROOT)
    ext, rev, stress = check_sources(docs, info, out)
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        tmp = Path(tmp)
        ledger = measure.load_matrix(tmp, J / 'transfer/transfer.psv')
        for name in ('anchors.csv', 'ledger.csv', 'coverage.csv', 'profile_values.csv'):
            assert measure.sha(tmp / name) == measure.sha(J / 'transfer/results' / name), name
        hashes.update(json.loads((tmp / 'inputs.json').read_text()))
    frame(docs, info, ledger, ext, out)
    profiles = background(ledger, ext, stress)
    wide = pd.read_csv(ROOT / 'data/current/application_analysis_wide.csv', low_memory=False)
    wide['phase'] = wide.phase.fillna('').str.split('_').str[0]
    lookup = wide.set_index('application_id')
    source = ledger[ledger.used][['person_id', 'validation_group', 'doc', 'partition']].drop_duplicates()
    assert source.person_id.is_unique
    source = source.set_index('person_id')
    family_group = {}
    for r in ledger.itertuples():
        for f in json.loads(r.family_ids):
            assert family_group.setdefault(f, r.validation_group) == r.validation_group
    def assoc(sid):
        return family_group.get(info[sid]['family'], info[sid]['family'])

    records = []
    def record(layer, sid, phase, key, entry, name, section=None, evidence=None, p=None):
        person = p or sid
        group = assoc(sid)
        if p:
            assert group == source.loc[person, 'validation_group']
        records.append([layer, sid, info[sid]['family'], group, person, phase, key, str(entry), name, section, evidence])

    # Stage on the original admission and broader activity rules. Carry the
    # applicant key, not the article's profile, to multi-document reports.
    active = wide[wide.include_activity_entry.eq(1) & wide.phase.isin(PHASE) & wide.person_id.isin(source.index)]
    for w in active.itertuples():
        z = source.loc[w.person_id]
        assert (z.doc, w.phase) in profiles
        for doc in json.loads(w.source_docs):
            assert info[doc]['family'] in family_group and assoc(doc) == z.validation_group
        record('wide', z.doc, w.phase, w.application_id, int(w.activity_entry_value), w.school,
               evidence=w.evidence_level, p=w.person_id)
        if w.include:
            record('admission', z.doc, w.phase, w.application_id, int(w.activity_entry_value), w.school,
                   evidence=w.evidence_level, p=w.person_id)
    # Keep side-by-side alternatives separate; the original rows are never overwritten.
    for r in rev.itertuples():
        if r.sid == SOFT:
            key = f'{SOFT}:AP{r.key}'
            w = lookup.loc[key]
            assert w.phase == r.stage and w.submitted_value == 1
            assert pd.isna(w.activity_entry_value) or int(w.activity_entry_value) == int(r.entry)
            record('reread', r.sid, r.stage, key, r.entry, r.anchor,
                   evidence='added_entry' if pd.isna(w.activity_entry_value) else 'recovered_scope' if not w.include else 'retained',
                   p=w.person_id)
        elif r.sid == CAR:
            record('vehicle', r.sid, r.stage, r.key, r.entry, r.anchor, evidence='revision')
        else:
            assert r.sid == COUNT and r.key == 'total'

    listed = ext[ext.origin.eq('list')]
    v2_paths = [P / 'v2/lists/events.csv', P / 'v2/selection/extra_rows.csv']
    v2 = pd.concat([pd.read_csv(f, dtype=str) for f in v2_paths])
    for r in v2[v2.source_id.isin(listed.sid)].itertuples():
        assert r.family == info[r.source_id]['family']
        record('v2', r.source_id, r.phase, r.event, r.entry, r.anchor, r.subsection, r.tag)
    v3_path = P / 'v3/results/events.csv'
    for r in pd.read_csv(v3_path, dtype=str).itertuples():
        assert r.family == info[r.source_id]['family']
        e = r.entry_if_submitted if r.submitted in ('1', '+') else ('?' if r.submitted == '?' else '.')
        record('v3', r.source_id, r.phase, r.event, e, r.target, r.section, 'submit_' + r.submitted)
    v1_path = P / 'v1/named.csv'
    for r in pd.read_csv(v1_path, dtype=str).query("source_id == @ACM").itertuples():
        record('probe', r.source_id, r.phase, r.event, r.entry, r.name, evidence='v1')
    for r in stress.itertuples():
        if r.sid == FOUR:
            key = f'A3:{FOUR}:{r.source}'
            assert r.target in json.loads(lookup.at[key, 'application_names']) and not lookup.at[key, 'include']
            record('probe', r.sid, r.phase, key, r.entry, r.target, evidence='school_empty')
        if r.source == 'read':
            record('probe', r.sid, r.phase, r.sid + '_1', r.entry, r.target, evidence='single_reference')

    ev = pd.DataFrame(records, columns='layer sid family group person phase key entry name section source'.split())
    assert not ev.duplicated(['layer', 'key']).any()
    assert set(ev.key[ev.layer == 'admission']) == set(ledger.application_id[ledger.used])
    assert set(ev.sid[ev.layer.isin(['v2','v3'])]) == set(listed.sid)
    ev['y'] = ev.entry.map({'1': 1, '+': 1, '0': 0, '-': 0})
    assert ev.loc[ev.y.isna(), 'entry'].isin(['.', '?']).all()
    ev['part'] = ev.layer
    m = ev.person.isin(source.index)
    ev.loc[m, 'part'] = ev.loc[m, 'person'].map(source.partition)
    ev.loc[ev.layer.eq('vehicle'), 'part'] = 'v3'
    assert (ev.groupby('group').part.nunique() == 1).all()
    assert (ev.groupby('family').part.nunique() == 1).all()
    save(ev, out, 'events')

    rows = []
    for key, t in ev.groupby(['layer', 'part', 'sid', 'group', 'person', 'phase']):
        layer, part, sid, group, person, phase = key
        r, c, basis = profiles[sid, phase]
        top = measure.cut(r, 5, True)
        approx = int(float(r[1:]) <= 5) if r.startswith('~') else top
        cet = measure.cut(c, 500)
        n = t.y.notna().sum()
        assert n > 0
        sections = t.loc[t.section.eq('1'), 'y'].dropna()
        rows.append([*key, r, c, basis, top, cet, approx, int(t.y.sum()), n, (t.entry == '?').sum(),
                     (t.entry == '.').sum(), len(sections), int(sections.sum()), t.section.notna().any()])
    subjects = pd.DataFrame(rows, columns=('layer part sid group person phase rank cet profile top5 cet500 top5_approx '
                                            'k n uncertain excluded section_n section_k sections_available').split())
    subjects['joint'] = subjects.top5.notna() & subjects.cet500.notna()
    subjects['rate'] = subjects.k / subjects.n
    save(subjects, out, 'units')
    c = []
    for (layer, part), t in subjects[subjects.phase.isin(PHASE)].groupby(['layer', 'part']):
        for key, mt in [('all', t), ('joint', t[t.joint])]:
            c.append([layer, part, key, mt.n.sum(), mt.k.sum(), len(mt), mt.person.nunique(), mt.group.nunique(),
                      len(set(mt.group) - set(subjects.group[subjects.layer == 'admission']))])
    save(pd.DataFrame(c, columns='layer part subset n k person_stages people groups outside_admission'.split()), out, 'coverage')
    for f in [*v2_paths, v3_path, v1_path, P / 'v2/readlists.py', J / 'measure.py', J / 'upstream.json',
              *[HERE / k for k in LOCKS], HERE / 'stress.psv', HERE / 'assemble.py', HERE / 'replay.py']:
        hashes[str(f.relative_to(ROOT))] = measure.sha(f)
    (out / 'inputs.json').write_text(json.dumps(hashes, sort_keys=True, indent=2) + '\n')
    return subjects[subjects.phase.isin(PHASE)].copy()
