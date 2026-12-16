"""Freeze a question/work proximity window; retrieval is not semantic coding."""
import csv
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / 'research/next_stage/B03'))
import leads

FIRST = HERE.parent / 'first_gate_window'
WORK = re.compile('论文|项目|建模|大创|课题|课设|比赛|科研|竞赛|算法|模型')
ASK = re.compile('问我|问了我|问了|追问|拷打|问到|让我|要求我|提问|讲解')
PERSON = re.compile('我|本人|负责|分工')
ADMISSION = re.compile('保研|推免|预推|夏令营|优营|直博')


def main():
    prior = set((FIRST / 'prior_ids.txt').read_text().splitlines())
    with (FIRST / 'candidates.csv').open(newline='') as stream:
        prior.update(row['source'] for row in csv.DictReader(stream))
    prior_families = {leads.family(sid) for sid in prior}
    with sqlite3.connect((ROOT / 'data/current/current_fusion.sqlite').as_uri()
                         + '?mode=ro&immutable=1', uri=True) as conn:
        flagged = {leads.family(sid) for sid, in conn.execute(
            'select doc_id from source_quality where exclude_from_strict_view=1')}
    rows = []
    for sid, doc in sorted(leads.docs.items()):
        if doc['kind'] != 'article' or sid in prior:
            continue
        text = doc['text']
        if not ADMISSION.search(doc['title'] + text) or '面试' not in text:
            continue
        hits = []
        for match in ASK.finditer(text):
            start, end = max(0, match.start() - 65), min(len(text), match.end() + 85)
            if WORK.search(text[start:end]):
                hits.append((int(bool(PERSON.search(text[start:end]))), match.start(), start, end))
        if not hits:
            continue
        personal, _, start, end = sorted(hits, key=lambda item: (-item[0], item[1]))[0]
        family = leads.family(sid)
        comments = [d for d in leads.docs.values() if d['kind'] == 'comment' and d['thread_id'] == sid]
        rows.append(dict(source=sid, family=family, sha=doc['sha'], title=doc['title'],
                         body_chars=len(text), comments=len(comments),
                         comment_chars=sum(len(d['text']) for d in comments),
                         hits=len(hits), personal_cue=personal, start=start, end=end,
                         match_json=json.dumps(text[start:end], ensure_ascii=False), prior_family=int(family in prior_families),
                         quality_flag=int(family in flagged),
                         legacy_family=leads.ids[sid]['family_in_prior']))
    writer = csv.DictWriter(sys.stdout, fieldnames=rows[0].keys(), lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)


if __name__ == '__main__':
    main()
