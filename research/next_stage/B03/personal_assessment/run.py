"""Compare actual evidence and substitutions at the same assessment gate."""
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path
from runpy import run_path

from search import FIELDS, hits

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / 'closure_20261215'
BASE = run_path(str(PREVIOUS / 'run.py'))


def read_cases(path):
    with path.open(encoding='utf-8', newline='') as file:
        return list(csv.DictReader(file, delimiter='|'))


def oral(row):
    return '机试' not in row['gate'] and '机考' not in row['gate']


def emit(out):
    cases = read_cases(HERE / 'cases.psv')
    origins = read_cases(HERE / 'anchors.psv')
    earlier = read_cases(PREVIOUS / 'cases.psv')
    assert [(row['source'], row['gate']) for row in earlier if row['id'] == 'K04'] == [
        ('ZH-4A1F81AA65', '山东大学人工智能九月院面')]
    merged = [row for row in earlier if row['id'] != 'K04'] + cases
    assert len({row['id'] for row in merged}) == len(merged)
    assert all(row[key] in {'0', '1', '?'} for row in merged
               for key in BASE['LADDER']['plus_individual_gate_outcome_and_receipt'])
    documents = {row['source_id']: row for row in BASE['read_jsonl'](BASE['ARTICLES'])}
    answers = list(BASE['evidence'](origins, cases, documents))
    strict = [row for row in cases if row['scope'] == 'admission']
    interviews = [row for row in strict if oral(row)]

    coverage = []
    comparisons = []
    for cohort, data in [('previous', earlier), ('result_first', cases), ('linked', merged),
                         ('result_first_oral', interviews)]:
        coverage.extend({'cohort': cohort, **row} for row in BASE['coverage'](data))
    for panel, data in [('selected_formal', strict), ('selected_formal_oral', interviews),
                        ('oral_without_archival', [row for row in interviews if row['id'] != 'S02'])]:
        scenario_rules = {
            'as_reported': lambda row: row['individual_gate_outcome'] == '1',
            'allow_unspecified_rank': lambda row: row['individual_gate_outcome'] == '1' or row['id'] == 'S12',
            'project_endpoint_substitution': lambda row: row['project_endpoint_known'] == '1',
        }
        known = {row['id'] for row in data if scenario_rules['as_reported'](row)}
        for scenario, eligible in scenario_rules.items():
            counted = [row for row in data if eligible(row)]
            chosen = {row['id'] for row in counted}
            comparisons.append({'panel': panel, 'scenario': scenario,
                                'panel_gates': len(data), 'panel_sources': len({row['source'] for row in data}),
                                'counted_gates': len(chosen), 'counted_sources': len({row['source'] for row in counted}),
                                'added_to_strict': ';'.join(sorted(chosen - known)),
                                'strict_lost': ';'.join(sorted(known - chosen)),
                                'ids': ';'.join(sorted(chosen))})

    out.mkdir(parents=True)
    for name, rows in [('matrix', cases), ('evidence', answers), ('coverage', coverage),
                       ('endpoint_comparison', comparisons)]:
        BASE['write_csv'](out / f'{name}.csv', rows)
    with (out / 'search.csv').open('x', encoding='utf-8', newline='') as file:
        writer = csv.writer(file, lineterminator='\n')
        writer.writerow(FIELDS)
        writer.writerows(hits())
    comments = Counter(row['thread_id'] for row in BASE['read_jsonl'](BASE['COMMENTS']))
    BASE['write_csv'](out / 'sources.csv', [
        {'source': source, 'body_chars': len(documents[source]['text']), 'comments': comments[source]}
        for source in sorted({row['source'] for row in cases})])
    files = [BASE['ARTICLES'], BASE['COMMENTS'], PREVIOUS / 'run.py', PREVIOUS / 'cases.psv',
             HERE / 'cases.psv', HERE / 'anchors.psv', HERE / 'search.py', HERE / 'protocol.md', Path(__file__).resolve()]
    (out / 'inputs.json').write_text(json.dumps({
        'base': 'ceb775bc2c80786c3c185d223c6335543b4714b1', 'same_gate': {'K04': 'S03'},
        'sha256': {str(path.relative_to(BASE['ROOT'])): hashlib.sha256(path.read_bytes()).hexdigest()
                   for path in files}}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    emit(Path(sys.argv[1]))
