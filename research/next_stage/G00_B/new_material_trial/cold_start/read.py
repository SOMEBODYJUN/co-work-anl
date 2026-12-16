"""Display raw candidate excerpts or a complete thread, without scoring labels."""
from retrieve import docs, ids, ASK, WORDS
import re, sys
from pathlib import Path
rank = Path(__file__).with_name('rank.txt').read_text().splitlines()[1:]
for n in map(int, sys.argv[2:]):
    s = rank[n - 1].split()[4]
    d = docs[s]
    t = d['text']
    print(n, s, d['title'], 'family', ids[s]['family'], d['year'], d['sha'])
    if sys.argv[1] == 'full':
        for row in docs.values():
            if row['thread_id'] == s:
                print(row['source_id'], len(row['text']), row['text'])
        print('Family articles', [(k,r['title']) for k,r in docs.items() if ids[k]['family']==ids[s]['family'] and r['kind']=='article'])
    elif sys.argv[1] == 'short':
        pos = [m.start() for m in re.finditer('|'.join(WORDS), t, re.I)]
        last = 0
        for k in re.finditer(ASK, t):
            i = k.start()
            if any(abs(i-j)<70 for j in pos) and i+71>last:
                print(i, t[max(last,i-70):i+71].replace('\n',' '))
                last=i+71
