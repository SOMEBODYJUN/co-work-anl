"""Materialize adjudicated work-question records from the two locked reading lanes."""
import argparse
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BATCHES = HERE.parent / 'batch_reports'
FIFTH = BATCHES / 'fifth_semantic_window_20261217/independent/proposed'
A02 = BATCHES / 'a02_neighbors_20261217'
PRIOR = BATCHES / 'independent_windows_3_4/notes.json'


def read(path):
    with path.open(encoding='utf-8', newline='') as stream:
        reader = csv.DictReader(stream, delimiter='|')
        return reader.fieldnames, list(reader)


def write(directory, name, fields, rows):
    with (directory / (name + '.psv')).open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter='|', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def fifth():
    for table in ('observations', 'profiles', 'evidence'):
        fields, rows = read(FIFTH / (table + '.psv'))
        if table == 'observations':
            for row in rows:
                if row['gate'] == 'T5_6B_AGENT':
                    row['outcome'] = '?'
                    row['notes'] += ' 本版个人面试结果列不含机试加面试综合候补。'
        if table == 'evidence':
            for row in rows:
                if row['gate'] == 'T5_6B_AGENT' and row['role'] == 'outcome':
                    row['role'] = 'program_result'
        yield table, fields, rows


def combined(scope):
    third = json.loads(PRIOR.read_text(encoding='utf-8'))['records'][0]
    assert third['source'] == 'ZH-FCE8D4B6AC'
    new_gate = 'G01W3_BNU_BENJI'
    a02_gates = {'AN01', 'AN02'}
    if scope == 'include_bms':
        a02_gates.add('AN03')
    a02_sources = {row['source_id'] for row in read(A02/'primary/observations.psv')[1]
                   if row['gate'] in a02_gates}
    for table, fields, rows in fifth():
        _, secondary = read(A02/'primary'/f'{table}.psv')
        if table == 'observations':
            rows.extend(r for r in secondary if r['gate'] in a02_gates)
            rows.append(dict(
                gate=new_gate, source_id=third['source'], work='本基', round='summer',
                program='北师大数学夏令营', route='panel', route_known='0', link='exact',
                exposure='?', tasks='O', task_complete='0', answer='?', outcome='?',
                notes='明确请介绍本人本基。相邻两种距离可能由项目引出，也可能是接着问的基础概念。'
                      '基线只计明确的 O。自评针对整场；个人优营为营结果。',
            ))
            for row in rows:
                if row['gate'] == 'AN01':
                    row['task_complete'] = '0'
                    row['notes'] += ' 该段问题逐字给出，但是否还有同作问题不能确认。'
                if row['gate'] == 'AN02':
                    row['notes'] += ' 定义题计为作品引出的概念原理 M，不把它当作作品概述。'
        if table == 'profiles':
            rows.extend(r for r in secondary if r['source_id'] in a02_sources)
            rows.append(dict(
                source_id=third['source'], work='本基', carrier='问答中明确称本人本基',
                rank='约25%', cet6='?', paper='?', action='?', as_of='unknown',
                notes='本文称无科研经验。保留本人项目称谓，不替作者补项目全称、个人动作或提交时点。',
            ))
        if table == 'evidence':
            rows.extend(r for r in secondary if r['gate'] in a02_gates)
            keys = {'work': 'work', 'task': 'work', 'overall_answer_self_report': 'self',
                    'program_result': 'passed', 'program': 'camp'}
            rows.extend(dict(gate=new_gate, source_id=third['source'], role=role,
                             quote=third['evidence'][key]['quote']) for role, key in keys.items())
        yield table, fields, rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('output', type=Path)
    parser.add_argument('--scope', choices=('fifth', 'domestic', 'include_bms'), default='domestic')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    tables = fifth() if args.scope == 'fifth' else combined(args.scope)
    for table, fields, rows in tables:
        write(args.output, table, fields, rows)


if __name__ == '__main__':
    main()
