#!/usr/bin/env python3
"""Check the second route against the frozen corpus and locate comparisons."""
import argparse
from collections import defaultdict
import csv
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]


def rows(path, delimiter=','):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream, delimiter=delimiter))


def json_rows(path):
    with path.open(encoding='utf-8') as stream:
        return [json.loads(line) for line in stream if line.strip()]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_rows(path, data):
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(data[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)


def frozen():
    files = [ROOT / 'data/sources' / name for name in ('articles.jsonl', 'comments.jsonl')]
    candidates = rows(HERE / 'candidates.csv')
    assert len(candidates) == len({row['source'] for row in candidates}) == 54
    keys = {row['source'] for row in candidates}
    threads = defaultdict(dict)
    for path in files:
        for doc in json_rows(path):
            if doc['thread_id'] in keys:
                threads[doc['thread_id']][doc['source_id']] = doc
    for row in candidates:
        sid = row['source']
        parts = threads[sid]
        assert parts[sid]['sha'] == row['sha'], sid
        assert len(parts) == 1 + int(row['comments']), sid
        assert sum(len(d['text']) for key, d in parts.items() if key != sid) == int(row['comment_chars']), sid
    return candidates, threads


def exposure(candidates):
    measured_tables = {
        'B00_gate_matrix': (ROOT / 'research/next_stage/B00/verification/gates/matrix.csv', 'key'),
        'B_backup_transfer': (ROOT / 'research/B/20261213_quant_study/continuation/backup_transfer/results/extra_reviews.csv', 'doc'),
    }
    histories = defaultdict(list)
    for name, (path, id_label) in measured_tables.items():
        for row in rows(path):
            flag = f"{name}:{row['source_id']}:{row[id_label]}"
            histories[row['family']].append(flag)
    frame = {r['source_id']: r for r in rows(ROOT / 'research/next_stage/B03/gate_joint/heldout/locked/frame.csv')}
    seen = {r['sid'] for r in rows(ROOT / 'research/next_stage/B03/verification/seen.csv')}
    result = []
    for i, candidate in enumerate(candidates, 1):
        sid = candidate['source']
        prior = frame.get(sid, {})
        measured = sorted(set(histories[candidate['family']]))
        flags = [key for key in ('prior_family', 'legacy_family', 'quality_flag') if candidate[key] != '0']
        if measured:
            flags.append('old_B_measurement_in_family')
        if sid in seen or prior.get('snippet') == '1':
            flags.append('B03_snippet')
        if prior.get('exclude') in {'joint', 'preparation'}:
            flags.append('B03_excluded_' + prior['exclude'])
        result.append(dict(index=i, source_id=sid, family=candidate['family'],
                           prior_family=candidate['prior_family'], legacy_family=candidate['legacy_family'],
                           quality_flag=candidate['quality_flag'], B03_frame_status=prior.get('stratum', ''),
                           B03_frame_exclusion=prior.get('exclude', ''), old_measured_in_family=';'.join(measured),
                           B03_joint_indexed=prior.get('joint_indexed', ''),
                           exclusion_flags=';'.join(flags), no_flag_in_checked_tables=int(not flags)))
    return result


def locate(sid, anchors, parts, locations, event_id):
    assert anchors, (sid, event_id)
    for anchor in anchors:
        doc = parts[anchor['source_id']]
        quote = anchor['quote']
        assert quote, (sid, event_id, anchor)
        field = 'text' if quote in doc['text'] else 'title'
        haystack = doc[field] or ''
        assert quote in haystack, (sid, event_id, anchor)
        start = haystack.index(quote)
        locations.append(dict(source_id=sid, event_id=event_id, document_id=doc['source_id'],
                              source_sha256=doc['sha'], role=anchor['role'], field=field,
                              start=start, end=start + len(quote), occurrences=haystack.count(quote), quote=quote))


def checked_second(candidates, threads):
    directory = HERE / 'independent'
    index = {}
    digests = {}
    locations = []
    for begin, end in ((1, 18), (19, 36), (37, 54)):
        stem = f'{begin:02}_{end:02}'
        path = directory / (stem + '.jsonl')
        digest = sha(path)
        assert digest == (directory / (stem + '.sha256')).read_text().split()[0], path
        digests[path.name] = digest
        data = json_rows(path)
        assert sorted(x['index'] for x in data) == list(range(begin, end + 1)), path
        for item in data:
            number, sid = item['index'], item['source_id']
            assert sid == candidates[number - 1]['source'], (number, sid)
            parts = threads[sid]
            assert len(item['read_parts']) == len(parts) and set(item['read_parts']) == set(parts), sid
            locate(sid, item['anchors'], parts, locations, '')
            for n, event in enumerate(item['events'], 1):
                locate(sid, event['anchors'], parts, locations, f'I{number:02}-{n}')
            index[sid] = item
    return index, locations, digests


def comparison(candidates, independent):
    primary_rows = {r['source']: r for r in rows(HERE / 'primary/dispositions.csv')}
    primary_events = defaultdict(list)
    for row in rows(HERE / 'primary/input/observations.psv', '|'):
        primary_events[row['source_id']].append(row)
    comparisons = []
    for row in candidates:
        sid = row['source']
        first, second = primary_rows[sid], independent[sid]
        compared = [{k: ev[k] for k in ('gate', 'round', 'program', 'work', 'link', 'tasks', 'outcome')}
                    for ev in primary_events[sid]]
        other = [{k: ev[k] for k in ('session', 'who', 'stage', 'program', 'work', 'link', 'tasks', 'outcome')}
                 for ev in second['events']]
        encode = lambda data: json.dumps(data, ensure_ascii=False, separators=(',', ':'))
        comparisons.append(dict(index=second['index'], source_id=sid, family=row['family'],
                                primary_decision=first['decision'], independent_decision=second['disposition'],
                                primary_reason=first['narrative'], independent_reason=second['reason'],
                                primary_events=encode(compared), independent_events=encode(other)))
    return comparisons


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('new_output', type=Path)
    parser.add_argument('--exposure-only', action='store_true')
    args = parser.parse_args()
    candidates, threads = frozen()
    args.new_output.mkdir(parents=True, exist_ok=False)
    exposure_table = exposure(candidates)
    write_rows(args.new_output / 'source_exposure.csv', exposure_table)
    if args.exposure_only:
        return
    independent, locations, hashes = checked_second(candidates, threads)
    write_rows(args.new_output / 'independent_anchors.csv', locations)
    write_rows(args.new_output / 'source_comparison.csv', comparison(candidates, independent))
    receipt = dict(frozen_threads=len(candidates), second_threads=len(independent),
                   comments=sum(len(x) - 1 for x in threads.values()), anchors=len(locations),
                   repeated_anchor_matches=sum(r['occurrences'] > 1 for r in locations),
                   independent_events=sum(len(r['events']) for r in independent.values()),
                   original_lock_SHA256=sha(HERE / 'primary/first.sha256'), second_SHA256=hashes)
    (args.new_output / 'verification.json').write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
