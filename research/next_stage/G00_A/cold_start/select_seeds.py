import hashlib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

commit = 'f19309f27a10958ccba782f31b2e78de561419ee'
pattern = r'(ZH|XH|TI)-[0-9A-F]{10}'
documents = [':(glob)research/**/*.md', ':(glob)verification/**/*.md', ':(glob)plans/**/teaching/**']
mentions = subprocess.check_output(['git', 'grep', '-I', '-o', '-h', '-E', pattern, commit, '--', *documents]).decode()
names = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', commit, '--', 'research', 'verification', 'plans']).decode()
known = set(re.findall(r'(?:ZH|XH|TI)-[0-9A-F]{10}', mentions + names))
articles = [json.loads(x) for x in Path('data/sources/articles.jsonl').open()]
comments = [json.loads(x) for x in Path('data/sources/comments.jsonl').open()]
counts = Counter(x['thread_id'] for x in comments)
sizes = Counter()
for comment in comments:
    sizes[comment['thread_id']] += len(comment['text'])
for article in articles:
    article['meta'] = json.loads(article['meta'])
    article['normalized'] = re.sub(r'\s+', '', article['text'])
    article['author_key'] = (article['meta']['platform'], article['meta'].get('author_key_hash'))
    article['rank_hash'] = hashlib.sha256(('G00_A-20261215-v1:' + article['source_id']).encode()).hexdigest()
keys = Counter(article['author_key'] for article in articles)
texts = Counter(article['normalized'] for article in articles)
selected = []
for article in sorted(articles, key=lambda row: row['rank_hash']):
    sid, title, body = (article[key] for key in ('source_id', 'title', 'text'))
    n = len(title) + len(body) + sizes[sid]
    if sid in known or not article['author_key'][1] or keys[article['author_key']] != 1:
        continue
    if texts[article['normalized']] != 1 or not 900 <= n <= 2500:
        continue
    if not any(word in title for word in ('面试', '保研', '预推免')):
        continue
    if not any(word in body for word in ('名额', '候补')):
        continue
    selected.append({'source_id': sid, 'title': title, 'sha256': article['sha'], 'comments': counts[sid],
                     'chars': n, 'digest': article['rank_hash']})
    if len(selected) == 2:
        break
print(json.dumps({'input_version': commit, 'tracked_exposure_ids': len(known), 'selection': selected}, ensure_ascii=False, indent=2))
