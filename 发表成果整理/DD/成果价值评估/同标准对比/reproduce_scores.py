#!/usr/bin/env python3
"""Reproduce score arithmetic from preserved reader judgments; no AI evaluation."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('calculator', ROOT / 'calculate_score.py')
calculator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(calculator)

def read(name, key):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))[key]

readers = {
    'rigor': read('reviewer_rigor.json', 'papers'),
    'originality': read('reviewer_originality.json', 'ratings'),
    'value': read('reviewer_value_reconciled.json', 'scores'),
}
expected = json.loads((ROOT / 'aggregate_scores.json').read_text(encoding='utf-8'))
output = {}
for paper in 'ABC':
    ratings = {dimension: sum(reader[paper][dimension] for reader in readers.values()) / len(readers)
               for dimension in calculator.WEIGHTS}
    result = calculator.calculate(ratings)
    assert abs(result['total'] - expected['final'][paper]['total']) < 1e-8
    for name, reader in readers.items():
        score = calculator.calculate(reader[paper])
        assert abs(score['total'] - expected['final'][paper]['reader_scores'][name]['total']) < 1e-8
    output[paper] = result
print(json.dumps(output, ensure_ascii=False, indent=2))
