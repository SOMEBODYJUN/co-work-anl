"""Only return authors from the same allowed pool as guided.py."""
import sys, subprocess, json
from pathlib import Path
import guided
ref=Path(sys.argv[2]).resolve()
sys.path.insert(0,str(ref/'research/B/20261213_quant_study/portfolios/v2'))
import readlists
docs,ids,hashes=readlists.inputs(ref)
seeds = sys.argv[4:]
excluded={ids[s]['family'] for s in guided.PROTECTED}
for sid in seeds:
    assert ids[sid]['family'] not in excluded
    args=['python3','-B','research/A/20261212_language_study/tools/corpus.py','--db',sys.argv[1],
          'search','--seed',sid,'--mask','none','--distinct-threads','--origin',guided.ORIGIN,'--limit','20']
    raw=subprocess.check_output(args)
    r=json.loads(raw)
    assert all(ids[h['source_id']]['family']==ids[sid]['family'] for h in r['hits'])
    for h in r['hits']:
        h.pop('year')
        h['chars']=len(docs[h['source_id']]['text'])
    with open(sys.argv[3],'a') as fp:
        print(json.dumps(dict(argv=args,output_chars=len(raw.decode()),**r),ensure_ascii=False),file=fp)
    print(sid,r['author_key'],[(h['thread_id'],h['chars'],h['title']) for h in r['hits']])
