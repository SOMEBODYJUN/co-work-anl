"""Select unseen admission threads before reading their content."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(HERE.parents[1] / 'reporting'))
from report_structure import load_inputs

LIMITS = dict(body=3500, comment_total=3500, comment_count=12)
TOPIC = re.compile(r'保研|推免|夏令营')
COMMENT_SIGNAL = re.compile(r'入营|入围|录取|优营|候补|六级|四级|排名|面试|笔试|初筛|综测|资格|没过|拒了|放弃')
SALT = 'admission-comment-evidence-20261213-v1'
PER_STRATUM = 12


def is_author(comment):
    metadata = json.loads(comment['meta'])
    return metadata.get('speaker_metadata', {}).get('is_author') is True


def build_frame():
    _, articles, legacy, _ = load_inputs()
    by_doc = articles.set_index('doc_id')
    excluded = set(legacy.family) | set(articles.loc[
        articles.supported_facts.fillna(0).gt(0), 'family'])
    comments = {}
    with (ROOT / 'data/sources/comments.jsonl').open(encoding='utf8') as source:
        for row in map(json.loads, source):
            comments.setdefault(row['thread_id'], []).append(row)
    eligible = []
    with (ROOT / 'data/sources/articles.jsonl').open(encoding='utf8') as source:
        for doc in map(json.loads, source):
            doc_id = doc['source_id']
            family = by_doc.at[doc_id, 'family']
            thread = comments.get(doc_id, [])
            comment_chars = sum(len(row['text']) for row in thread)
            if (family in excluded or not TOPIC.search(doc['title'] or '')
                    or not 1 <= len(thread) <= LIMITS['comment_count']
                    or len(doc['text']) > LIMITS['body']
                    or comment_chars > LIMITS['comment_total']):
                continue
            author_count = sum(map(is_author, thread))
            cue_count = sum(bool(COMMENT_SIGNAL.search(row['text'])) for row in thread)
            eligible.append(dict(doc_id=doc_id, family=family, title=' '.join((doc['title'] or '').split()),
                                 body_chars=len(doc['text']), comment_chars=comment_chars,
                                 comments=len(thread), tagged_author_comments=author_count,
                                 comments_with_cue=cue_count, has_comment_cue=bool(cue_count),
                                 draw=hashlib.sha256(f'{SALT}:{doc_id}'.encode()).hexdigest()))
    all_rows = pd.DataFrame(eligible).sort_values(['draw', 'doc_id'])
    unique_rows = all_rows.sort_values('doc_id').drop_duplicates('family').sort_values('draw')
    sample = unique_rows.groupby('has_comment_cue', sort=True).head(PER_STRATUM).sort_values('doc_id')
    return all_rows, unique_rows, sample


def main(output):
    output.mkdir(parents=True, exist_ok=False)
    frame, unique, sample = build_frame()
    frame.to_csv(output / 'frame.csv', index=False)
    sample[['doc_id', 'family']].to_csv(output / 'review_ids.csv', index=False)
    counts = {}
    for name, rows in [('eligible_articles', frame), ('eligible_families', unique), ('selected', sample)]:
        counts[name] = {str(k).lower(): int(v) for k, v in
                        rows.groupby('has_comment_cue').size().items()}
    (output / 'counts.json').write_text(json.dumps(dict(limits=LIMITS, salt=SALT, comment_cue=COMMENT_SIGNAL.pattern, counts=counts),
                                                  indent=2, ensure_ascii=False) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    main(parser.parse_args().output)
