"""Find applicant-authored project lists with both entry and stop cues."""
import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'naming_selection'))
from frame import ROOT, read_inputs, checksum, write

CUES = {
    'list': re.compile(r'(?:院校|学校|项目|学院).{0,14}(?:入营|入围|报名|初筛|初审).{0,16}(?:结果|情况|参营|参加|备注|优营)|(?:投递|申请|入营|报名|初审|参营|保研)(?:情况|结果|汇总|名单|列表|记录|一览|清单|总览)'),
    'entry': re.compile(r'没入营|未入营|不入营|入营|入围|进面|初筛|初审|入选'),
    'stop': re.compile(r'没去|未去|未参加|不参加|没参加|放弃|撞期|冲突|未优营|没优营|未通过|未入营|没入营|拒绝'),
    'participation': re.compile(r'线下|线上|面试|笔试|机试|考核|参营'),
}
SALT = 'report-layers-risk-set-v1'
BUDGET = 28


def main(output):
    docs, ids, hashes, prior = read_inputs(ROOT)
    reviewed = [HERE.parent / 'naming_selection/locked/review.csv',
                HERE.parent / 'naming_transfer/locked/review_queue.csv']
    excluded = set()
    for path in reviewed:
        with path.open(encoding='utf-8') as stream:
            excluded.update(row['family'] for row in csv.DictReader(stream))
        hashes[str(path.relative_to(ROOT))] = checksum(path)
    queue = []
    for sid, doc in docs.items():
        if doc['kind'] != 'article' or ids[sid]['family'] in excluded:
            continue
        text = doc['text']
        if not re.search(r'夏令营|推免|保研', doc['title'] + text):
            continue
        matches = {name: list(pattern.finditer(text)) for name, pattern in CUES.items()}
        if not (matches['list'] and len(matches['entry']) >= 3 and len(matches['stop']) >= 2):
            continue
        local = sum(bool(CUES['entry'].search(text[m.end():m.end() + 340]) and
                         CUES['stop'].search(text[m.end():m.end() + 340])) for m in matches['list'])
        snippets = [' '.join(text[max(0, m.start() - 20):m.end() + 150].split())
                    for m in matches['list'][:3]]
        queue.append(dict(source_id=sid, family=ids[sid]['family'], source_sha=doc['sha'],
                          title=doc['title'], prior='|'.join(sorted(prior.get(ids[sid]['family'], []))),
                          local=local, char_count=len(text),
                          draw=hashlib.sha256(f'{SALT}:{sid}'.encode()).hexdigest(),
                          fragments=' || '.join(snippets)))
    families = {}
    for row in sorted(queue, key=lambda row: (-min(row['local'], 2), row['draw'])):
        families.setdefault(row['family'], row)
    shortlist = list(families.values())[:BUDGET]
    output.mkdir(parents=True)
    write(output / 'queue.csv', [dict(order=i, **row) for i, row in enumerate(shortlist, 1)])
    metadata = dict(articles=sum(doc['kind'] == 'article' for doc in docs.values()),
                    comments=sum(doc['kind'] == 'comment' for doc in docs.values()),
                    excluded_families=len(excluded), matched_articles=len(queue),
                    matched_families=len(families), budget=BUDGET, salt=SALT,
                    patterns={name: pattern.pattern for name, pattern in CUES.items()}, hashes=hashes)
    (output / 'frame.json').write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    main(parser.parse_args().output)
