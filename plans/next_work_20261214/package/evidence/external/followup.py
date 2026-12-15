"""Post hoc failure diagnosis using exact substring scans. Never changes the original rankings."""
import sys,json
from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import closing
from time import perf_counter
from argparse import Namespace
start=perf_counter()
sys.path.insert(0,str(Path(sys.argv[1]).resolve()/'research/A/20261212_language_study/tools'))
import corpus
out=[]
with TemporaryDirectory(dir=Path.cwd()) as tmp:
    p=Path(tmp)/'cache'
    corpus.build(p)
    with closing(corpus.open_cache(p)) as db:
        for q,t in [('arXiv 面试','XH-7A96BDD136'),('arxiv 面试','XH-7A96BDD136'),('自我介绍 动力系统','ZH-2A2362F913'),('实习 直博 选择','ZH-E815385590'),('候补第一','ZH-4807042AA2'),('候补第一','ZH-E377375A22')]:
            ans=corpus.query(db,Namespace(mask='none',terms=q.split(),seed=None,origin='posthoc',parent=None,
                                  kind='both',scope='both',channel='literal',any=False,distinct_threads=True,
                                  limit=2234,offset=0,db=p))
            rows=[x['thread_id'] for x in ans['hits']]
            out.append([q,t,len(rows),rows.index(t)+1 if t in rows else None])
print(json.dumps(dict(result=out,seconds=perf_counter()-start),ensure_ascii=False,indent=1))
