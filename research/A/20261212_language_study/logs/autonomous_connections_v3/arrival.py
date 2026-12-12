"""Independent incremental exercise. See RESULTS.md for ordering of old/new reads."""
import hashlib, json, os, sqlite3, sys, time, subprocess, shlex, platform
from pathlib import Path
from datetime import datetime, timezone
from importlib.metadata import version

L = Path(__file__).resolve().parent
R = L.parents[1]
O = R/'outputs'/L.name
sys.path.insert(0, str(R/'tools'))
import corpus, corpus_extra as extra

ALL = Path(os.environ['A_SEARCH_DB']).resolve()
DELTA = ALL.parent/'delta.sqlite'
questions = json.loads((O/'questions.lock.json').read_text())
split = json.loads((O/'split.lock.json').read_text())
stamp = lambda: datetime.now(timezone.utc).isoformat()
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(O/'questions.lock.json') == split['questions_sha256']


def write(path, x):
    with path.open('x') as f:
        json.dump(x, f, ensure_ascii=False, indent=2)
        f.write('\n')


def new(tid):
    return tid not in split['seeds'] and int(hashlib.sha256(tid.encode()).hexdigest(),16)%3==0


def build(stage):
    # The article-level split, full-cache mask and preserved local row order are independent.
    then = stamp()
    is_new = stage=='update'
    if not is_new:
        DELTA.touch(exist_ok=False)
    db = sqlite3.connect(DELTA)
    db.row_factory = sqlite3.Row
    start = time.perf_counter()
    docs = [d for d in corpus.documents() if new(d['thread_id'])==is_new]
    ids = {d['thread_id'] for d in docs}
    hidden = corpus.masked_threads(db,'future')
    dest = extra.directory(DELTA)
    out = dict(start=then,stage=stage,threads=len(ids),sources=len(docs),
               hidden_threads_in_batch=len(ids&hidden),hidden_sources_in_batch=sum(d['thread_id'] in hidden for d in docs))
    if is_new:
        dest, manifest = extra.manifest(db, DELTA)
        first = manifest['shards'][0]
        digest = sha(dest/first['file'])
        old = {k:{tuple(x) for x in v} for k,v in json.loads((dest/'pairs.json').read_text()).items()}
        last = db.execute('SELECT max(rowid) FROM docs').fetchone()[0]
        assert all(not new(x[0]) for x in db.execute('select distinct thread_id from docs'))
    else:
        dest.mkdir()
        last = 0
    t = time.perf_counter()
    if not is_new:
        corpus.initialize(db)
    with db:
        corpus.append(db,docs)
    t1 = time.perf_counter()
    edges = extra.index(extra.frame(db), ids, old) if is_new else extra.index(extra.frame(db))
    t2 = time.perf_counter()
    part = extra.shard(db,dest,last)
    info = extra.publish(db, dest, edges, [first,part] if is_new else [part])
    t3 = time.perf_counter()
    with db:
        db.execute("INSERT INTO words(words,rank) VALUES('integrity-check',1)")
    if is_new:
        full = json.loads((extra.directory(ALL)/'pairs.json').read_text())
        assert edges == {k:{tuple(x) for x in v} for k,v in full.items()}
        assert sha(dest/first['file'])==digest
        out.update(pairs_equal_full=True,old_matrix_unchanged_sha256=digest,
                   inserted={k:len(edges[k]-old[k]) for k in edges},
                   retired={k:len(old[k]-edges[k]) for k in edges})
    out.update(end=stamp(),seconds=dict(prepare=t-start,sqlite=t1-t,structure=t2-t1,
                                        sparse_publish=t3-t2,total_index=t3-t,verify=time.perf_counter()-t3),
               fts_integrity='ok',counts=corpus.inventory(db),info=info)
    db.close()
    write(L/(stage+'.json'),out)
    print(stage,out['threads'],out['sources'],out['seconds'])


def run(args):
    assert ['--mask','future'] == args[args.index('--mask'):args.index('--mask')+2]
    t0 = stamp()
    t = time.perf_counter()
    done = subprocess.run([sys.executable,*args],check=True,text=True,capture_output=True,cwd=R)
    x = json.loads(done.stdout)
    assert x['mask']=='future'
    return x,dict(start=t0,seconds_process=time.perf_counter()-t,seconds_cli=x.pop('seconds'),
                  command=shlex.join(['$P',*args]).replace("'$P'",'"$P"').replace(str(ALL.parent),'$S'),
                  stdout_chars=len(done.stdout))


def queries(stage, qfile=None):
    db = ALL if stage=='full' else DELTA
    items = {}
    if qfile:
        qs = json.loads((O/qfile).read_text())['queries']
        suffix = '_'+qfile.split('.')[0]
    else:
        qs = {q['id']+str(i):dict(query=spec) for q in questions['questions']
              for i,spec in enumerate(q['initial'],1)}
        suffix = ''
    for name,v in qs.items():
        channel,*terms = v['query']
        if channel=='thread':
            a = ['tools/thread_query.py','--db',str(db),*terms]
            if v.get('cross_only'):
                a.append('--cross-source-only')
        else:
            a = ['tools/corpus.py','--db',str(db),'search','--channel',channel,'--distinct-threads']
            a.extend(['--seed',*terms] if channel=='union' else terms)
            if v.get('scope'):
                a.extend(['--scope',v['scope']])
        a.extend(['--mask','future','--limit',str(questions['budget']['limit_per_query_distinct_threads']),'--origin','reader'])
        if 'parent' in v:
            a.extend(['--parent',v['parent']])
        x,meta = run(a)
        # Keep coordinates, raw source signatures and ranks; avoid reproducing snippets.
        items[name] = dict(meta=meta,result=x)
        if stage!='full':
            print(name,x['total_threads'],'cross-only',x.get('cross_source_only_threads','-'),flush=True)
        for h in x['hits']:
            r = h.get('support',[h])[0]
            if stage!='full':
                print('+' if new(h['thread_id']) else '-',h['thread_id'],r['title'][:36],r.get('channels','') if not r['evidence'] else r['evidence'][0]['context'][:70])
            for src in h.get('support',[h]):
                src.pop('title')
                for span in src['evidence']:
                    span.pop('context')
    if stage=='full':
        inc = json.loads((L/('update'+suffix+'_hits.json')).read_text())
        for name,item in items.items():
            assert inc[name]['result']==item['result'], name
        items={name:dict(meta=x['meta'],equal_update_page_and_counts=True) for name,x in items.items()}
    write(L/(stage+suffix+'_hits.json'),items)


def read(stage,label,*ids):
    results = []
    for tid in ids:
        x,meta = run(['tools/corpus.py','--db',str(DELTA),'thread',tid,'--mask','future'])
        d = x['documents']
        print(tid,d[0]['year'],d[0]['title'],len(d)-1,'comments')
        print(d[0]['text'])
        for c in d[1:]:
            print(c['source_id'].split(':')[-1],c['text'])
        results.append(dict(meta=meta,thread_id=x['thread_id'],arrival=new(tid),article_sha=d[0]['sha'],
                            article_chars=len(d[0]['text']),comment_chars=sum(len(c['text']) for c in d[1:]),
                            comments=len(d)-1,documents=[c['source_id'] for c in d]))
    write(L/(stage+'_read_'+label+'.json'),results)


if __name__=='__main__':
    op,stage,*rest = sys.argv[1:]
    if op=='build':
        build(stage)
    elif op=='query':
        queries(stage,*rest)
    elif op=='read':
        read(stage,*rest)
    elif op=='environment':
        install=json.loads((ALL.parent/'install.json').read_text())
        write(L/'environment.json',dict(recorded=stamp(),python=platform.python_version(),
               sqlite=sqlite3.sqlite_version,versions={p:version(p) for p in ('recordlinkage','jellyfish','pytest','scikit-learn','scipy','numpy','pandas')},
               installed={x['metadata']['name']:x['download_info']['archive_info']['hashes']['sha256'] for x in install['install']},
               source_sha256={p:sha(R/p) for p in ('tools/corpus.py','tools/corpus_extra.py','tools/thread_query.py','protocol/materials.json')},
               driver_sha256=sha(Path(__file__))))
