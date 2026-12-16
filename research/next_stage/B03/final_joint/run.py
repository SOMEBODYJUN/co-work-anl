"""Score reported tasks against two-item lists and retain the original gates."""
import argparse
import csv
import hashlib
import itertools
import json
import re
import sqlite3
from collections import defaultdict
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
DB = ROOT / 'data/current/current_fusion.sqlite'
TASKS = frozenset('OCMIVL')
NOTICE = re.compile(
    r'(?:通知|邮件|群里|考核要求|面试要求|考核形式|面试形式|提前告知|提前发(?:给|了)|面试前)'
    r'[^。；！\n]{0,36}(?:准备|讲解|汇报|PPT|论文|项目|科研|报告|文献|选题|介绍)', re.I
)
QUESTION = re.compile(r'(?:老师|考官|面试官|评委|教授)[^；。！\n]{0,36}(?:(?:提|追)?问|质疑|为什么|怎么做)')


def read_table(name):
    with (HERE / name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream, delimiter='|'))


def save(out, name, rows):
    assert rows
    with (out / name).open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compare(row, context):
    task = row['question']
    if task in ('?', 'X') or row['started'] != '1':
        return None
    if row['object_link'] != 'exact' and (not context or row['object_link'] != 'context'):
        return None
    reported = frozenset(task.split('+'))
    assert reported and reported <= TASKS
    second = row['known_topic'] if row['known_topic'] != '?' else 'M'
    notice_list = frozenset(('O', second))
    method_list = frozenset('OM')
    contribution_list = frozenset('OC')
    missing = sorted(TASKS - reported)
    complete_diff = len(notice_list & reported) - len(method_list & reported)
    contribution_diff = len(method_list & reported) - len(contribution_list & reported)
    possible = [
        (len(notice_list & completed) - len(method_list & completed),
         len(method_list & completed) - len(contribution_list & completed))
        for size in range(len(missing) + 1)
        for extra in itertools.combinations(missing, size)
        for completed in [reported | frozenset(extra)]
    ]
    constrained = [(complete_diff, contribution_diff)] if row['complete'] == '1' else possible
    return dict(
        notice_second=second, notice_hit=len(notice_list & reported),
        method_hit=len(method_list & reported), contribution_hit=len(contribution_list & reported),
        method_full=int(reported <= method_list), notice_full=int(reported <= notice_list),
        notice_difference=complete_diff, notice_lower=min(x[0] for x in constrained),
        notice_upper=max(x[0] for x in constrained),
        method_difference=contribution_diff, method_lower=min(x[1] for x in constrained),
        method_upper=max(x[1] for x in constrained),
        open_method_lower=min(x[1] for x in possible), open_method_upper=max(x[1] for x in possible),
    )


def group_score(rows):
    measures = ('notice_hit', 'method_hit', 'contribution_hit', 'notice_full', 'method_full',
                'notice_difference', 'notice_lower', 'notice_upper', 'method_difference',
                'method_lower', 'method_upper', 'open_method_lower', 'open_method_upper')
    gates = defaultdict(list)
    for row in rows:
        gates[row['source_id'], row['gate']].append(row)
    people = defaultdict(list)
    for (source, _), items in gates.items():
        people[source].append({m: mean(r[m] for r in items) for m in measures})
    profiles = {key: {m: mean(r[m] for r in items) for m in measures} for key, items in people.items()}
    return gates, profiles


def run(out):
    sources = {r['source_id']: r for r in read_table('sources.psv')}
    rows = read_table('rows.psv')
    assert len(rows) == len({r['row'] for r in rows})
    row_map = {r['row']: r for r in rows}
    observations = defaultdict(set)
    with sqlite3.connect(DB.as_uri() + '?mode=ro&immutable=1', uri=True) as con:
        con.row_factory = sqlite3.Row
        docs = {r['source_id']: dict(r) for r in con.execute(
            "SELECT source_id, sha, title, text, thread_id FROM source_documents WHERE kind='article'"
        )}
        comments = dict(con.execute("SELECT thread_id, count(*) FROM source_documents "
                                    "WHERE kind='comment' GROUP BY thread_id"))
    assert len(docs) == 2234 and sum(comments.values()) == 6254
    frame = []
    for sid, doc in docs.items():
        notices = list(NOTICE.finditer(doc['text']))
        questions = list(QUESTION.finditer(doc['text']))
        if notices and questions:
            frame.append(dict(source_id=sid, sha=doc['sha'], candidate_notice=len(notices),
                              candidate_questions=len(questions), first_notice_at=notices[0].start(),
                              first_question_at=questions[0].start(), status='read' if sid in sources else 'candidate'))
    frame.sort(key=lambda r: (-r['candidate_notice'], r['source_id']))
    evidence = []
    for anchor in read_table('evidence.psv'):
        sid = row_map[anchor['row']]['source_id']
        doc = docs[sid]
        quote = anchor['quote']
        assert doc['text'].count(quote) == 1, anchor
        start = doc['text'].index(quote)
        evidence.append(dict(**anchor, source_id=sid, source_sha=doc['sha'], start=start, end=start+len(quote)))
        observations[anchor['row']].add(anchor['role'])
    frame_ids = {r['source_id'] for r in frame}
    source_cover = [dict(**r, query_hit=int(sid in frame_ids), length=len(docs[sid]['text']),
                         comments=comments.get(docs[sid]['thread_id'], 0), source_sha=docs[sid]['sha'])
                    for sid, r in sources.items()]
    data = []
    for row in rows:
        sid = row['source_id']
        roles = observations[row['row']]
        assert sid in sources and roles, row
        if row['known_topic'] != '?':
            assert row['known_topic'] in TASKS - {'O'} and 'notice' in roles, row
        if row['question'] != '?':
            assert 'question' in roles, row
        if row['result'] != '?':
            assert 'result' in roles, row
        data.append(dict(**row, old_gate_measurement=sources[sid]['old_gate_measurement'],
                         question_linked=int(row['object_link'] in ('exact', 'context')
                                             and row['question'] not in ('?', 'X')),
                         rank_reported=int(row['rank'] != '?'), cet_reported=int(row['cet'] != '?'),
                         documented_question_target=int(row['notice'] in ('object', 'technical'))))
    scores = []
    checks = []
    for mode in ('exact', 'context'):
        for row in data:
            metrics = compare(row, mode == 'context')
            if metrics is not None:
                scores.append(dict(mode=mode, source_id=row['source_id'], gate=row['gate'], row=row['row'],
                                   old_gate_measurement=row['old_gate_measurement'], **metrics))
        for scope in ('all', 'new_to_gate'):
            selected = [r for r in scores if r['mode'] == mode and
                        (scope == 'all' or r['old_gate_measurement'] == '0')]
            gates, profiles = group_score(selected)
            for drop in ('-', *sorted(profiles)):
                kept = [p for sid, p in profiles.items() if sid != drop]
                checks.append(dict(mode=mode, scope=scope, drop_source=drop, rows=len(selected),
                                   total_gates=len(gates), sources=len(kept),
                                   **{m: mean(p[m] for p in kept) for m in kept[0]}))
    joint = []
    for population in ('all', 'new_to_gate', 'score_exact', 'score_context'):
        selected_ids = {x['row'] for x in scores if x['mode'] == population.removeprefix('score_')}
        subset = [r for r in data if population == 'all' or
                  (population == 'new_to_gate' and r['old_gate_measurement'] == '0') or r['row'] in selected_ids]
        for label, rules in [
            ('any', lambda r: True),
            ('qualified_rank_cet', lambda r: r['rank_reported'] and r['cet_reported']),
            ('dated_cet_or_paper', lambda r: r['profile_time'] == 'asof'),
            ('notice_object_or_technical', lambda r: r['documented_question_target']),
            ('scorable_plus_outcome', lambda r: r['question_linked'] and r['result'] != '?'),
            ('rank_cet_linked_task_result', lambda r: r['rank_reported'] and r['cet_reported']
             and r['question_linked'] and r['result'] != '?'),
            ('rank_cet_task_result_actual_action', lambda r: r['rank_reported'] and r['cet_reported']
             and r['question_linked'] and r['result'] != '?' and r['action'] != '?'),
            ('starts_before_terminal_judgment',
             lambda r: r['started'] == '1' and r['result'] != '?'),
        ]:
            q = [r for r in subset if rules(r)]
            joint.append(dict(population=population, measure=label, rows=len(q),
                              gates=len({(r['source_id'], r['gate']) for r in q}),
                              sources=len({r['source_id'] for r in q})))
    out.mkdir(parents=True, exist_ok=False)
    for name, values in [('frame', frame), ('sources', source_cover), ('matrix', data), ('evidence', evidence),
                         ('row_scores', scores), ('comparisons', checks), ('joint_support', joint)]:
        save(out, name + '.csv', values)
    paths = [DB, HERE / 'sources.psv', HERE / 'rows.psv', HERE / 'evidence.psv', HERE / 'PRIOR.md', Path(__file__)]
    (out / 'inputs.json').write_text(json.dumps({
        'sha256': {p.relative_to(ROOT).as_posix(): sha(p) for p in paths},
        'searched_articles': len(docs), 'candidate_articles': len(frame), 'selected_articles': len(sources),
        'source_comments': sum(comments.get(docs[s]['thread_id'], 0) for s in sources),
        'scored_units': 'work within reported gate, then source equally weighted',
    }, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    run(parser.parse_args().out)
