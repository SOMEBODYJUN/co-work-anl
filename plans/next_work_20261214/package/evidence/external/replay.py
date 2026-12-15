"""Informed rank fusion experiment. RRF definition per Cormack, Clarke & Buettcher (2009).
This is a new implementation over the frozen Work A retrieval interface, not a vendor package.
Run python3 -B replay.py PATH/TO/REPOSITORY PATH/TO/NEW_RESULTS [--plan probes.json].
"""
from argparse import ArgumentParser, Namespace
from pathlib import Path
from collections import defaultdict
from itertools import zip_longest
from time import perf_counter
from tempfile import TemporaryDirectory
from contextlib import closing
import hashlib, sys, json, sqlite3, csv, math

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def rrf(lists, k):
    contributions = defaultdict(list)
    for hits in lists:
        assert len(set(hits)) == len(hits)
        for rank, item in enumerate(hits, 1):
            contributions[item].append(1 / (k + rank))
    scores = {i:math.fsum(xs) for i,xs in contributions.items()}
    return sorted(scores, key=lambda i: (-scores[i], i)), scores

def check(lists,k,ranked,scores):
    with closing(sqlite3.connect(':memory:')) as db:
        db.execute("create table t (key text, r integer)")
        db.executemany("insert into t values (?,?)", ((x,p) for line in lists for p,x in enumerate(line,1)))
        verify = db.execute("select key,sum(1.0 / (? + r)) as s from t group by key order by s desc, key",(k,)).fetchall()
        assert [i for i,s in verify] == ranked
        assert all(math.isclose(scores[i],s,rel_tol=1e-13) for i,s in verify)

def weave(lists):
    return list(dict.fromkeys(x for group in zip_longest(*lists) for x in group if x is not None))

def analyze(db, path, corpus, plan, length, v9):
    result=[]; metrics=[]
    for c in plan['cases']:
        case=c["id"]; k=plan['k']; depth=plan['depth']
        require = set(c["targets"]); traps = set(c["traps"])
        assert require.isdisjoint(traps) and require|traps <= length.keys()
        assert not (require | traps).intersection(corpus.masked_threads(db,c["mask"]))
        queries, lists = [], []
        specs = [('literal',q) for q in c["queries"]] + [('near',c['queries'][0])]
        for chan,q in specs:
            args=Namespace(mask=c["mask"],terms=q.split(),seed=None,origin='informed',parent=None,
                         kind='both',scope='both',channel=chan,any=False,distinct_threads=True,
                         limit=depth,offset=0,db=path)
            t=perf_counter()
            rec=corpus.query(db,args)
            elapsed=perf_counter()-t
            hits=rec.pop('hits')
            row=[h['thread_id'] for h in hits]
            if case in ('A','B'):
                old=v9[case+('LEIR1234N'[len(lists)])]['result']
                assert old["terms"]==args.terms
                assert old["total_threads"]==rec["total_threads"]
                assert [x['thread_id'] for x in old['hits']]==row[:5]
                rec['v9_top5_and_total_match']=True
            rec.update(channel=chan,query_seconds=round(elapsed,6),ordered_hits=[
                [h['thread_id'],h['source_id'],[[p['field'],p['start'],p['end']] for p in h['evidence']]] for h in hits])
            lists.append(row)
            queries.append(rec)
        ranked,scores = rrf(lists,k)
        check(lists,k,ranked,scores)
        reduced,_ = rrf(lists[:-1],k)
        strategies = {'first':lists[0],'near':lists[-1], 'round_robin':weave(lists),
                      'rrf':ranked,'rrf_literal':reduced,'rr_literal':weave(lists[:-1])}
        strategies.update({f'other_{i}':line for i,line in enumerate(lists[1:-1],2)})
        for name,line in strategies.items():
            row=dict(case=case,method=name,n_targets=len(require),queue=len(line))
            def add(lab,x):
                row.update({lab+'_n':len(x),lab+'_chars':sum(length[t] for t in x),
                            lab+'_target':len(set(x)&require),lab+'_trap':len(set(x)&traps),
                            lab+'_ids':','.join(t for t in x if t in require)})
            for lim in plan['slots']: add('top'+str(lim),line[:lim])
            add('pool',line)
            for mode in ('stop','skip'):
                budget=plan['chars']; out=[]
                for t in line[:max(plan['slots'])]:
                    if length[t]>budget:
                        if mode=='stop': break
                        continue
                    out.append(t); budget-=length[t]
                add(mode,out)
            metrics.append(row)
        result.append(dict(id=case,requests=queries,rankings=strategies,rrf_scores=scores,
            chars={t:length[t] for t in sorted(set(ranked)|require|traps)}))
    return result,metrics

def main():
    arg=ArgumentParser()
    arg.add_argument('repo',type=Path); arg.add_argument('dest',type=Path)
    arg.add_argument('--plan',type=Path,default=Path(__file__).with_name('probes.json'))
    args=arg.parse_args()
    start=perf_counter()
    work=args.repo.resolve()/'research/A/20261212_language_study'
    sys.path.insert(0,str(work/'tools'))
    import corpus,corpus_extra,numpy,sklearn,scipy
    plan=json.loads(args.plan.read_text())
    args.dest.mkdir(exist_ok=False,parents=True)
    v9=work/'outputs/holdout_connections_v9'
    old={}; hashes={}
    for name in ['initial','A','B']:
        f=v9/(name+'.json'); d=json.loads(f.read_text()); hashes[name]=digest(f)
        old.update(d if name=='initial' else d['iterated'])
    with TemporaryDirectory(dir=args.dest) as tmp:
        path=Path(tmp)/'cache.db'
        t=perf_counter(); build=corpus.build(path); build['seconds']=perf_counter()-t
        with closing(corpus.open_cache(path)) as db:
            t=perf_counter()
            dest=corpus_extra.directory(path); dest.mkdir()
            part=corpus_extra.shard(db,dest)
            # We only need the near() path. Do not construct structural pairs or a fake graph.
            (dest/'manifest.json').write_text(json.dumps(dict(config=corpus_extra.CONFIG,
                signature=corpus_extra.signature(db),shards=[part])))
            part['seconds']=perf_counter()-t
            length=defaultdict(int)
            for root,body in db.execute('SELECT thread_id,text FROM docs'):
                length[root]+=len(body)
            result,metrics=analyze(db,path,corpus,plan,length,old)
    meta=dict(python=sys.version,sqlite=sqlite3.sqlite_version,sklearn=sklearn.__version__,
              scipy=scipy.__version__,numpy=numpy.__version__,build=build,near=part,
              hashes={'plan':digest(args.plan),'script':digest(Path(__file__)),
                      'corpus':digest(Path(corpus.__file__)),'extra':digest(Path(corpus_extra.__file__)),
                      'materials':digest(work/'protocol/materials.json'),'v9':hashes},
              elapsed_to_export=perf_counter()-start)
    for name,data in [('run',meta),('ranks',result)]:
        (args.dest/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=1)+'\n')
    with (args.dest/'metrics.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=metrics[0].keys());w.writeheader();w.writerows(metrics)
    print(json.dumps(meta,ensure_ascii=False))
    for row in metrics:
        if row['method'] in ('first','near','round_robin','rrf','rrf_literal','rr_literal'):
            print(*(row[n] for n in ['case','method','n_targets','top5_target','top8_target','pool_target','top8_chars','stop_target','skip_target','top8_trap']))
if __name__=='__main__':
    main()
