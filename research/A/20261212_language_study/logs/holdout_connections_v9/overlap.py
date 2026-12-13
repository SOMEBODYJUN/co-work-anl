"""Post-read check for text reuse within the actual full readbacks. No extra retrieval."""
from difflib import SequenceMatcher
import json,os,hashlib,sys
from pathlib import Path
from itertools import combinations
v=Path(os.environ['A_SEARCH_DB']).parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
files=sorted(v.glob('??-*.json'))
docs=[json.loads(p.read_text())['result']['documents'][0] for p in files]
assert len(docs)==16 and len({d['source_id'] for d in docs})==16
pairs=[]
for x,y in combinations(docs,2):
    t,u=x['text'],y['text']
    blocks=SequenceMatcher(None,t,u,autojunk=False).get_matching_blocks()
    spans=[dict(left=[a,a+n],right=[b,b+n],length=n,text=t[a:a+n]) for a,b,n in blocks if n>=14]
    assert all(u[s['right'][0]:s['right'][1]]==s['text'] for s in spans)
    pairs.append(dict(left=x['source_id'],right=y['source_id'],max_chars=max(m.size for m in blocks),spans=spans))
pairs.sort(key=lambda p:-p['max_chars'])
result=dict(python=sys.version,script_sha256=sha(Path(__file__)),method='Post hoc, only the 16 v9 readback articles, exact Python text, no titles or comments. SequenceMatcher(autojunk=False) matching blocks in source ID order, half-open. Store every pair maximum and show blocks >=14 chars for inspection. Descriptive screen only; ordinary phrases, prompts, templates and HTML can match. Does not identify authors, independence, direction or all matching substrings.',sources={d['source_id']:d['sha'] for d in docs},pairs=pairs)
json.dump(result,sys.stdout,ensure_ascii=False,indent=2)
print()
