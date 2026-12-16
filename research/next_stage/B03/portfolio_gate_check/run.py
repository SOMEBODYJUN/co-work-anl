"""Replay the A lead and diagnose conflating a work with a topic or a path."""
import argparse
import csv
import hashlib
import importlib.util
import json
import re
from itertools import combinations
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ARTICLES = ROOT / 'data/sources/articles.jsonl'
COMMENTS = ROOT / 'data/sources/comments.jsonl'
REPLY = HERE.parents[1] / 'A02/same_work_followup/B03_reply.json'
REFERENCE = HERE.parent / 'final_joint/run.py'
SOURCE_PATTERN = re.compile(r'同(?:一|样)(?:的|个|一项|一篇)?(?:论文|项目|科研|课题|作品|比赛|竞赛)')


def read_jsonl(path):
    with path.open(encoding='utf-8') as stream:
        return [json.loads(line) for line in stream]


def compare_input():
    spec = importlib.util.spec_from_file_location('joint_preparation', REFERENCE)
    reference = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reference)
    return reference.compare


def write(path, rows):
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def main(out):
    articles = {article['source_id']: article for article in read_jsonl(ARTICLES)}
    comments = read_jsonl(COMMENTS)
    assert len(articles) == 2234 and len(comments) == 6254
    with (HERE / 'observations.psv').open(encoding='utf-8') as stream:
        observations = list(csv.DictReader(stream, delimiter='|'))
    source_ids = tuple(dict.fromkeys(item['source_id'] for item in observations))
    reply = json.loads(REPLY.read_text(encoding='utf-8'))
    leads = {item['source_id']: item for item in reply['single_gate_leads']}
    assert 'ZH-5D7508D69D' in leads and list(articles).count('ZH-E815385590') == 1
    search = []
    for sid, article in articles.items():
        if len(re.findall(r'面试|组面', article['text'])) < 4:
            continue
        for match in SOURCE_PATTERN.finditer(article['text']):
            search.append(dict(source_id=sid, start=match.start(), end=match.end(),
                               match=match.group(), source_sha=article['sha']))
    anchor_rows = []
    matrix = []
    for row in observations:
        doc = articles[row['source_id']]
        quotes = row.pop('evidence').split('^')
        for quote in quotes:
            assert doc['text'].count(quote) == 1, (row['id'], quote)
            start = doc['text'].index(quote)
            anchor_rows.append(dict(id=row['id'], source_id=row['source_id'], source_sha=doc['sha'],
                                    start=start, end=start + len(quote), quote=quote))
        matrix.append(row)
    by_id = {row['id']: row for row in matrix}
    strict = compare_input()
    score_rows = []
    summaries = []
    scenarios = ('exact', 'single_research_assumption', 'necessity_as_limitation')
    for scenario in scenarios:
        selected = []
        for row in matrix:
            candidate = row
            if scenario == 'single_research_assumption' and row['id'] == 'P06':
                candidate = dict(row, object_link='context', question='L')
            if scenario == 'necessity_as_limitation' and row['id'] == 'P11':
                candidate = dict(row, question='L')
            score = strict(candidate, context=scenario == 'single_research_assumption')
            if score is not None:
                selected.append(score)
                score_rows.append(dict(scenario=scenario, id=row['id'], **score))
        assert len(selected) <= len(source_ids)
        summaries.append(dict(scenario=scenario, scoreable_sources=len(selected),
                              **{key: mean(score[key] for score in selected)
                                 for key in ('method_difference', 'method_lower', 'method_upper')}))
    pair_rows = []
    comparisons = (
        ('E815 已开始且报告科研问答', ('P02', 'P03', 'P05', 'P06')),
        ('8BC0 将竞赛主题误当同一作品', ('P08', 'P09', 'P10')),
    )
    for scope, ids in comparisons:
        for a, b in combinations(ids, 2):
            assert by_id[a]['source_id'] == by_id[b]['source_id']
            pair_rows.append(dict(scope=scope, source_id=by_id[a]['source_id'], gate_a=a, gate_b=b,
                                  topic_match=1, identified_same_work=0, both_work_questions=0))
    sources = [dict(source_id=sid, title=articles[sid]['title'], sha=articles[sid]['sha'],
                    length=len(articles[sid]['text']),
                    comments=sum(row['thread_id'] == sid for row in comments),
                    acquisition='A02_tail' if sid == 'ZH-E815385590' else
                    'A02_single_gate' if sid in leads else
                    'literal_recall' if sid == 'ZH-8BC0C34C1F' else 'contrast_reader')
               for sid in source_ids]
    out.mkdir(parents=True)
    for name, rows in [('search', search), ('source_review', sources), ('matrix', matrix),
                       ('anchors', anchor_rows), ('scores', score_rows), ('summary', summaries),
                       ('pairs', pair_rows)]:
        write(out / f'{name}.csv', rows)
    inputs = [ARTICLES, COMMENTS, REPLY, REFERENCE, HERE / 'observations.psv', Path(__file__)]
    digest = {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs}
    (out / 'inputs.json').write_text(json.dumps(digest, ensure_ascii=False, indent=2) + '\n',
                                    encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    main(parser.parse_args().out)
