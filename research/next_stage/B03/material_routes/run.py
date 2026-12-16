"""Measure how document routes, work identity and credentials limit gate comparisons."""
import argparse
from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path
import re
from statistics import mean
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'asof_evidence'))
from run import ARTICLES, COMMENTS, load_jsonl, locate, read, save


ROUTE_QUERY = re.compile(r'简历.{0,24}(?:链接|主页|仓库|没写|没放)|(?:github|主页|链接).{0,24}(?:简历|项目)', re.I)
QUESTION_ROUTE = re.compile(r'(?:问了|拷打|追问|提问|老师看).{0,24}(?:github|主页|链接|仓库|简历)|(?:github|主页|链接|仓库).{0,24}(?:问了|拷打|追问|提问|老师看)', re.I)
SAME_WORK = re.compile(r'(?:介绍|自己|主要内容).{0,8}(?:论文|项目)|(?:论文|项目).{0,8}(?:介绍|主要内容)')
RANK = re.compile(r'\brank\s*1\b|排名[^。\n]{0,35}(?:\d+[/／]\d+|\d+%)', re.I)
ENGLISH = re.compile(r'(?:CET[-\s]?6|六级)[^。\n]{0,14}[4-6]\d{2}', re.I)
MAIN_TOPICS = set('OMVICL')


def lower_upper(row, second_item):
    """Difference in observed topics covered by O+M versus O+second_item."""
    topics = set(row['question'].split('+')) & MAIN_TOPICS
    return int('M' in topics) - 1, 1 - int(second_item in topics)


def run(output):
    documents = {doc['source_id']: doc for doc in load_jsonl(ARTICLES)}
    comments = Counter(c['thread_id'] for c in load_jsonl(COMMENTS))
    rows = read('../material_routes/gates.psv')
    ids = {r['id']: r for r in rows}
    assert len(ids) == len({(r['source'], r['gate']) for r in rows}) == len(rows)
    anchors = []
    for item in read('../material_routes/anchors.psv'):
        source_ids = {ids[key]['source'] for key in item['ids'].split()}
        assert len(source_ids) == 1, item
        source = source_ids.pop()
        anchors.append(dict(ids=item['ids'], role=item['role'],
                            **locate(documents[source], item['quote'])))
    assert {key for a in anchors for key in a['ids'].split()} == set(ids)

    source_ids = {r['source'] for r in rows}
    author_ids = {json.loads(documents[s]['meta'])['author_key_hash'] for s in source_ids}
    assert len(author_ids) == len(source_ids)
    retrieval = []
    for source, doc in sorted(documents.items()):
        body = doc['text']
        has_route = bool(ROUTE_QUERY.search(body) and QUESTION_ROUTE.search(body))
        has_profile = bool(RANK.search(body) and ENGLISH.search(body))
        repeats = len(SAME_WORK.findall(body))
        if has_route or (has_profile and repeats >= 2) or source in source_ids:
            retrieval.append(dict(source=source, document_route=int(has_route),
                                  cycle_profile_and_repeated_work=int(has_profile and repeats >= 2),
                                  work_phrase_hits=repeats, reviewed=int(source in source_ids),
                                  title=doc['title'], body_chars=len(body),
                                  comments=comments[doc['thread_id']]))
    matrix = []
    for row in rows:
        topic = set(row['question'].split('+')) & MAIN_TOPICS
        character = dict(row, identified_work=int(row['identity'] in {'exact', 'supported'}),
                         observed_topics=''.join(sorted(topic)),
                         exact_gate_outcome=int(row['outcome_scope'] == 'gate'),
                         can_confirm_precise_english_pre_gate=int(row['english_ref'] == 'dated'),
                         reported_action=int(row['action'] == 'reported_own_work'))
        matrix.append(character)

    pairs = []
    for left, right in combinations(matrix, 2):
        if left['source'] != right['source'] or left['role'] != 'admission' or right['role'] != 'admission':
            continue
        if not left['observed_topics'] or not right['observed_topics']:
            continue
        identity = 'unresolved'
        supported = {left['identity'], right['identity']} <= {'exact', 'supported'}
        if left['work'] and left['work'] == right['work'] and supported:
            identity = 'supported'
        observed_difference = int(left['observed_topics'] != right['observed_topics'])
        pairs.append(dict(source=left['source'], left=left['id'], right=right['id'],
                          identity=identity, observed_difference=observed_difference,
                          both_outcomes_exact_gate=int(left['exact_gate_outcome'] and right['exact_gate_outcome'])))
    scoring = []
    for row in matrix:
        if row['role'] != 'admission' or not row['identified_work'] or not row['observed_topics']:
            continue
        topics = set(row['observed_topics'])
        diff = int('M' in topics) - int('C' in topics)
        low, high = lower_upper(row, 'C')
        scoring.append(dict(id=row['id'], source=row['source'], route=row['routine'],
                            observed_D=diff, full_topic_D_low=low, full_topic_D_high=high))
    comparisons = []
    samples = {
        'identified_work': scoring,
        'explicit_work_only': [score for score in scoring if ids[score['id']]['identity'] == 'exact'],
        'exclude_direct_link': [score for score in scoring if score['route'] != 'link'],
    }
    for scope, scores in samples.items():
        by_author = defaultdict(list)
        for score in scores:
            by_author[score['source']].append(score)
        measures = ('observed_D', 'full_topic_D_low', 'full_topic_D_high')
        comparisons.append(dict(scope=scope, gates=len(scores), authors=len(by_author), **{
            column: round(mean(mean(s[column] for s in author) for author in by_author.values()), 6)
            for column in measures
        }))

    admissions = [r for r in matrix if r['role'] == 'admission']
    explicit = [r for r in admissions if r['identified_work'] and r['observed_topics']]
    summaries = []
    measures = {
        'measured_including_boundary': matrix,
        'formal_interviews': admissions,
        'identified_work_and_topics': explicit,
        'above_and_current_rank_phase_evidence': [r for r in explicit if r['rank_ref'] == 'phase'],
        'above_and_dated_english': [r for r in explicit if r['can_confirm_precise_english_pre_gate']],
        'identified_work_and_gate_endpoint': [r for r in explicit if r['exact_gate_outcome']],
        'explicit_text_route': [r for r in explicit if r['routine'] == 'own_text'],
        'direct_link_outside_written_list': [r for r in explicit if r['routine'] == 'link'],
    }
    for name, records in measures.items():
        summaries.append(dict(measure=name, observations=len(records),
                              authors=len({r['source'] for r in records}),
                              ids=' '.join(r['id'] for r in records)))

    output.mkdir()
    save(output, 'anchors.csv', anchors)
    save(output, 'matrix.csv', matrix)
    save(output, 'retrieval.csv', retrieval)
    save(output, 'pairs.csv', pairs)
    save(output, 'scoring.csv', scoring)
    save(output, 'comparisons.csv', comparisons)
    save(output, 'coverage.csv', summaries)
    manifest = dict(corpus_articles=len(documents), corpus_comments=sum(comments.values()),
                    read_articles=len(source_ids), read_characters=sum(len(documents[s]['text']) for s in source_ids),
                    read_comments=sum(comments[documents[s]['thread_id']] for s in source_ids),
                    article_ids=sorted(source_ids), work_unit='source author × explicitly located gate',
                    sources={s: documents[s]['sha'] for s in sorted(source_ids)})
    (output / 'inputs.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    run(parser.parse_args().output)
