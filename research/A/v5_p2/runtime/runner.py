#!/usr/bin/env python3
"""One-material research queue, evidence validation, historical lookup and projection.
Standard library only. Semantic reading is performed by the agent, not this runner.
"""
import argparse,csv,hashlib,json,math,re,sqlite3,zipfile
from pathlib import Path
from collections import defaultdict,Counter
ROOT=Path(__file__).resolve().parents[1]
def jd(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def readjl(p):return [json.loads(s) for s in Path(p).read_text(encoding='utf8').split('\n') if s.strip()]
def sha(s):return hashlib.sha256(s.encode('utf8')).hexdigest()
def dbopen(path):
    c=sqlite3.connect(path);c.row_factory=sqlite3.Row
    c.executescript("""
    PRAGMA foreign_keys=ON;
    CREATE TABLE IF NOT EXISTS source(source_id TEXT PRIMARY KEY,thread_id TEXT NOT NULL,kind TEXT NOT NULL,title TEXT,year INTEGER,text TEXT NOT NULL,meta TEXT NOT NULL,sha TEXT NOT NULL);
    CREATE INDEX IF NOT EXISTS source_thread ON source(thread_id);
    CREATE TABLE IF NOT EXISTS queue(thread_id TEXT PRIMARY KEY,status TEXT NOT NULL DEFAULT 'pending',position INTEGER NOT NULL);
    CREATE TABLE IF NOT EXISTS packet(thread_id TEXT NOT NULL,revision INTEGER NOT NULL,hash TEXT NOT NULL,payload TEXT NOT NULL,PRIMARY KEY(thread_id,revision));
    CREATE TABLE IF NOT EXISTS history(collection TEXT NOT NULL,object_id TEXT NOT NULL,thread_id TEXT,version INTEGER,payload TEXT NOT NULL,PRIMARY KEY(collection,object_id));
    CREATE INDEX IF NOT EXISTS history_thread ON history(thread_id);
    CREATE TABLE IF NOT EXISTS knowledge_index(id TEXT PRIMARY KEY,thread_id TEXT NOT NULL,revision INTEGER NOT NULL,kind TEXT NOT NULL,payload TEXT NOT NULL,search_text TEXT NOT NULL);
    CREATE INDEX IF NOT EXISTS knowledge_thread ON knowledge_index(thread_id);
    CREATE VIEW IF NOT EXISTS latest_packet AS SELECT p.* FROM packet p JOIN (SELECT thread_id,MAX(revision) revision FROM packet GROUP BY thread_id) m USING(thread_id,revision);
    """)
    return c
def add_source(c,x):
    sid=x['source_id'];th=x['thread_id'];kind=x.get('type',x.get('kind','article'));title=x.get('title','');text=x['text']
    meta={k:v for k,v in x.items() if k not in ('source_id','thread_id','type','kind','title','year','text')}
    digest=sha(jd([title,text]))
    old=c.execute('SELECT sha FROM source WHERE source_id=?',(sid,)).fetchone()
    if old and old['sha']!=digest:raise ValueError('source version conflict: '+sid)
    c.execute('INSERT OR IGNORE INTO source VALUES(?,?,?,?,?,?,?,?)',(sid,th,kind,title,x.get('year'),text,jd(meta),digest))
    if kind=='article':
        pos=c.execute('SELECT COALESCE(MAX(position),0)+1 FROM queue').fetchone()[0]
        c.execute('INSERT OR IGNORE INTO queue(thread_id,position) VALUES(?,?)',(th,pos))
def import_corpus(c,archive):
    with zipfile.ZipFile(archive) as z:
        def zjl(n):return (json.loads(s) for s in z.read(n).decode('utf-8-sig').split('\n') if s.strip())
        for d in zjl('source/corpus_v3.jsonl'):
            h=sha(str(d.get('author')))[:20] if d.get('author') else None
            add_source(c,dict(source_id=d['doc_id'],thread_id=d['doc_id'],type='article',title=d.get('title',''),year=d.get('year'),text=d.get('body',''),platform=d.get('platform'),author_key_hash=h))
        for x in zjl('corpus/comments.jsonl'):
            meta=x.get('source',{}).get('raw_metadata',{}) or {};nick=meta.get('user_nickname')
            add_source(c,dict(source_id=x['source_id'],thread_id=x['parent_document_id'],type='comment',title='',text=x.get('text',''),parent_comment_id=x.get('parent_comment_id'),speaker_metadata={'masked_nickname_hash':sha(nick)[:16] if nick else None,'is_author':None,'sub_comment_count':meta.get('sub_comment_count')}))
    c.commit()
def import_materials(c,folder):
    for f in sorted(Path(folder).glob('*.jsonl')):
        for s in readjl(f):add_source(c,s)
    c.commit()
def import_history(c,path):
    for x in readjl(path):
        c.execute('INSERT OR REPLACE INTO history VALUES(?,?,?,?,?)',(x['collection'],x['object_id'],x.get('thread_id'),x.get('version'),jd(x['payload'])))
    c.commit()

def import_legacy_db(c,path):
    """Read the old research DB read-only, keep its latest records as candidates.
    Never mutate the previous DB. Old semantic claims are not new raw-source facts."""
    old=sqlite3.connect(Path(path).resolve().as_uri()+'?mode=ro',uri=True)
    sql="""SELECT r.collection,r.object_id,r.thread_id,r.version,r.payload FROM records r
    JOIN (SELECT collection,object_id,MAX(version) AS v FROM records GROUP BY collection,object_id) m
    ON r.collection=m.collection AND r.object_id=m.object_id AND r.version=m.v"""
    with c:
        for r in old.execute(sql):
            c.execute('INSERT OR REPLACE INTO history VALUES(?,?,?,?,?)',r)
    old.close()

def source_dict(row):
    x=dict(row);x.update(json.loads(x.pop('meta')));return x
def prior(c,thread_id,limit=12):
    rows=c.execute('SELECT collection,object_id,version,payload FROM history WHERE thread_id=? ORDER BY collection,object_id LIMIT ?',(thread_id,limit)).fetchall()
    return [dict(collection=r['collection'],object_id=r['object_id'],version=r['version'],payload=json.loads(r['payload'])) for r in rows]
def prepare(c,thread_id=None,include_history=True):
    if thread_id is None:
        row=c.execute("SELECT thread_id FROM queue WHERE status='pending' ORDER BY position LIMIT 1").fetchone()
        if row is None:return {'status':'queue_complete'}
        thread_id=row[0]
    ss=[source_dict(r) for r in c.execute('SELECT * FROM source WHERE thread_id=? ORDER BY CASE kind WHEN "article" THEN 0 ELSE 1 END,source_id',(thread_id,))]
    if not ss:raise ValueError('unknown thread '+thread_id)
    old=c.execute('SELECT revision,hash FROM latest_packet WHERE thread_id=?',(thread_id,)).fetchone()
    return {'schema':'agent-input-3.0','thread_id':thread_id,'goal':'Recover meaningful people, events, actions, constraints, outcomes, inferred information, relationships and variables for the specified research problem.','sources':ss,'prior_revision':dict(old) if old else None,'legacy_candidates':prior(c,thread_id) if include_history else [],'state_summary':{'committed_threads':c.execute('SELECT count(*) FROM latest_packet').fetchone()[0],'pending':c.execute("SELECT count(*) FROM queue WHERE status='pending'").fetchone()[0]},'retrieval_interface':'search(groups, window, year, exclude, limit); lookup(thread_id); open source by prepare(thread_id); candidate evidence is not a confirmed relation'}

def ground_packet(c,p):
    """Normalize exact quotes and paragraph-start anchors into offsets.
    Repeated phrases require explicit occurrence (0-based) or a longer unique quote.
    No approximate/fuzzy evidence matching is permitted."""
    import copy
    p=copy.deepcopy(p)
    cache={}
    def text(sid,field):
        key=(sid,field)
        if key not in cache:
            assert field in ('text','title')
            r=c.execute('SELECT text,title FROM source WHERE source_id=?',(sid,)).fetchone()
            if not r:raise ValueError('unknown source '+sid)
            cache[key]=r[field]
        return cache[key]
    def loc(t,q,occ=None):
        if not q:raise ValueError('empty anchor')
        hits=[m.start() for m in re.finditer(r'(?='+re.escape(q)+')',t)]
        if not hits:raise ValueError('anchor absent: '+q[:120])
        if occ is None and len(hits)!=1:raise ValueError('ambiguous anchor: '+q[:120]+'; provide occurrence or longer quote')
        if occ is not None and not 0<=occ<len(hits):raise ValueError('invalid occurrence')
        return hits[0 if occ is None else occ]
    for r in p['records']:
        for e in r['evidence']:
            if 'start' not in e or 'end' not in e:
                q=e['quote'];t=text(e['source_id'],e.get('field','text'))
                e['field']=e.get('field','text');e['start']=loc(t,q,e.get('occurrence'));e['end']=e['start']+len(q)
    groups=defaultdict(list)
    for seg in p['reading_map']:groups[seg['source_id']].append(seg)
    for sid,segs in groups.items():
        t=text(sid,'text')
        for i,seg in enumerate(segs):
            if 'start' not in seg:
                seg['start']=0 if i==0 and not seg.get('start_quote') else loc(t,seg['start_quote'],seg.get('occurrence'))
        for i,seg in enumerate(segs):
            if 'end' not in seg:seg['end']=segs[i+1]['start'] if i+1<len(segs) else len(t)
    return p

def verify(c,p):
    assert p['schema']=='agent-reading-3.0'
    th=p['thread_id'];ss={r['source_id']:dict(r) for r in c.execute('SELECT * FROM source WHERE thread_id=?',(th,))}
    assert th in ss and ss[th]['kind']=='article'
    es={x['id']:x for x in p['entities']}
    assert len(es)==len(p['entities'])
    assert all(i.startswith(th+':') for i in es)
    rs={r['id']:r for r in p['records']}
    assert len(rs)==len(p['records']) and not set(rs)&set(es)
    for r in rs.values():
        assert r['id'].startswith(th+':') and r['actor'] in es,(r['id'],'actor')
        assert r['object'] is None or r['object'] in es,(r['id'],'object')
        assert r['kind'] in {'observation','event','behavior','assessment','claim','inference'}
        assert r['evidence'],r['id']
        for e in r['evidence']:
            s=ss.get(e['source_id'])
            if s is None:
                q=c.execute('SELECT * FROM source WHERE source_id=?',(e['source_id'],)).fetchone()
                assert q is not None,e['source_id'];s=dict(q)
            field=e['field'];assert field in ('text','title')
            t=s[field];a,b=e['start'],e['end']
            assert isinstance(a,int) and isinstance(b,int) and 0<=a<b<=len(t) and t[a:b]==e['quote'],(r['id'],e)
        if r['kind']=='inference':assert r.get('rule'),r['id']
    cov=defaultdict(list)
    for s in p['reading_map']:
        assert s['source_id'] in ss and s['status']=='read'
        cov[s['source_id']].append((s['start'],s['end']))
    for sid,s in ss.items():
        t=s['text']
        if not t:continue
        pos=0
        for a,b in sorted(cov[sid]):
            assert 0<=a<=pos and pos<=b<=len(t),(sid,a,b,pos)
            pos=b
        assert pos==len(t),(sid,pos,len(t))
    for l in p.get('links',[]):
        for endpoint in ('left','right'):
            k=l[endpoint]
            assert k in es or k==th or c.execute('SELECT 1 FROM source WHERE source_id=?',(k,)).fetchone() or c.execute('SELECT 1 FROM history WHERE object_id=?',(k,)).fetchone() or c.execute('SELECT 1 FROM knowledge_index WHERE id=?',(k,)).fetchone(),(endpoint,k)
    return {'thread_id':th,'entities':len(es),'records':len(rs),'evidence_refs':sum(len(r['evidence']) for r in rs.values()),'source_chars':sum(len(s['text']) for s in ss.values()),'status':'valid_structure_and_offsets'}
def commit(c,p,expected_revision=None):
    p=ground_packet(c,p);report=verify(c,p);th=p['thread_id'];h=sha(jd(p))
    with c:
        old=c.execute('SELECT revision,hash FROM latest_packet WHERE thread_id=?',(th,)).fetchone()
        if old and old['hash']==h:return {**report,'action':'idempotent','revision':old['revision']}
        rev=old['revision'] if old else 0
        if rev and expected_revision!=rev:raise ValueError(f'revision mismatch: expected current {rev}')
        if not rev and expected_revision not in (None,0):raise ValueError('new packet expected revision must be 0')
        c.execute('INSERT INTO packet VALUES(?,?,?,?)',(th,rev+1,h,jd(p)))
        c.execute("UPDATE queue SET status='committed' WHERE thread_id=?",(th,))
        index_packet(c,p,rev+1)
    return {**report,'action':'insert' if rev==0 else 'update','revision':rev+1}
def search(c,groups,window=350,limit=3,year=None,exclude=(),kinds=('article',)):
    assert groups and all(g for g in groups)
    ps=[re.compile('|'.join(re.escape(t) for t in g),re.I) for g in groups]
    hits=[]
    for s in c.execute('SELECT source_id,thread_id,kind,title,year,text FROM source'):
        if s['kind'] not in kinds or s['thread_id'] in exclude or (year is not None and s['year']!=year):continue
        t=s['text'];best=None
        for m in ps[0].finditer(t):
            l=max(0,m.start()-window);r=min(len(t),m.end()+window);f=t[l:r]
            others=[list(k.finditer(f)) for k in ps[1:]]
            if any(not x for x in others):continue
            ns=[min(x,key=lambda z:abs(l+z.start()-m.start())) for x in others]
            pos=[m.start()]+[l+n.start() for n in ns];spread=max(pos)-min(pos)
            if spread>window:continue
            a=max(0,min(pos)-100);b=min(len(t),max(pos)+230)
            h=dict(source_id=s['source_id'],thread_id=s['thread_id'],title=s['title'],year=s['year'],start=a,end=b,quote=t[a:b],score=1/(1+spread/50),spread=spread)
            if best is None or h['score']>best['score']:best=h
        if best:hits.append(best)
    return sorted(hits,key=lambda x:(-x['score'],x['source_id']))[:limit]
def lookup(c,thread_id):
    row=c.execute('SELECT revision,payload FROM latest_packet WHERE thread_id=?',(thread_id,)).fetchone()
    return {'thread_id':thread_id,'current':{'revision':row['revision'],'packet':json.loads(row['payload'])} if row else None,'legacy_candidates':prior(c,thread_id,100)}
def latest(c):return [json.loads(r['payload']) for r in c.execute('SELECT payload FROM latest_packet ORDER BY thread_id')]
def projection(c):
    from application_projection import project_packet
    entity=[];record=[];obs=[];beh=[];exam=[];claims=[];infs=[];links=[];questions=[]
    apdata={k:[] for k in ('applications','application_related_subjects','application_event_ledger','application_projection_review')}
    rev={r['thread_id']:r['revision'] for r in c.execute('SELECT thread_id,revision FROM latest_packet')}
    for p in latest(c):
        th=p['thread_id']
        for e in p['entities']:entity.append(dict(thread_id=th,source_type=p['source_type'],**e))
        for r in p['records']:
            z={'thread_id':th,'source_type':p['source_type'],**r}
            record.append(z)
            {'observation':obs,'behavior':beh,'assessment':exam,'claim':claims,'inference':infs}.get(r['kind'],[]).append(z)
        for k,rows in project_packet(p,rev[th]).items():apdata[k].extend(rows)
        links.extend(dict(thread_id=th,**l) for l in p.get('links',[]))
        questions.extend(dict(thread_id=th,**q) for q in p.get('questions',[]))
    return dict(entities=entity,records=record,**apdata,background_observations=obs,behaviors=beh,assessments=exam,claims=claims,inferences=infs,links=links,open_questions=questions)
def export(c,folder):
    folder=Path(folder);folder.mkdir(parents=True,exist_ok=True)
    from application_projection import EMPTY_TABLE_HEADERS
    data=projection(c)
    for k,rows in data.items():
        # Lists and dictionaries remain structured JSON within cells; null remains blank.
        keys=list(dict.fromkeys(f for r in rows for f in r)) or EMPTY_TABLE_HEADERS.get(k,[])
        with (folder/(k+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
            if not keys:continue
            w=csv.DictWriter(f,fieldnames=keys);w.writeheader()
            for r in rows:w.writerow({k:jd(v) if isinstance(v,(list,dict)) else v for k,v in r.items()})
    return {k:len(v) for k,v in data.items()}

def index_packet(c,p,revision):
    th=p['thread_id']
    c.execute('DELETE FROM knowledge_index WHERE thread_id=?',(th,))
    es={x['id']:x for x in p['entities']}
    for x in p['entities']+p['records']:
        text=jd(x)
        if x.get('actor') in es:text+=' '+jd(es[x['actor']])
        if x.get('object') in es:text+=' '+jd(es[x['object']])
        c.execute('INSERT INTO knowledge_index VALUES(?,?,?,?,?,?)',(x['id'],th,revision,x['kind'],jd(x),text))
def rebuild_index(c):
    with c:
        for r in c.execute('SELECT revision,payload FROM latest_packet').fetchall():
            index_packet(c,json.loads(r['payload']),r['revision'])
def search_knowledge(c,groups,limit=10,exclude=(),kinds=None,include_legacy=True):
    """AND across groups, OR inside each group; deterministic lexical candidate recall."""
    assert groups and all(g for g in groups)
    group_patterns=[re.compile('|'.join(re.escape(t) for t in g),re.I) for g in groups]
    ans=[]
    for r in c.execute('SELECT * FROM knowledge_index'):
        if r['thread_id'] in exclude or (kinds and r['kind'] not in kinds):continue
        n=[len(g.findall(r['search_text'])) for g in group_patterns]
        if not all(n):continue
        ans.append(dict(layer='current',id=r['id'],thread_id=r['thread_id'],revision=r['revision'],kind=r['kind'],payload=json.loads(r['payload']),score=sum(min(v,3) for v in n)))
    if include_legacy:
        for r in c.execute('SELECT * FROM history'):
            if r['thread_id'] in exclude or (kinds and r['collection'] not in kinds):continue
            n=[len(g.findall(r['payload'])) for g in group_patterns]
            if not all(n):continue
            ans.append(dict(layer='legacy_candidate',id=r['object_id'],thread_id=r['thread_id'],revision=r['version'],kind=r['collection'],payload=json.loads(r['payload']),score=sum(min(v,3) for v in n)))
    return sorted(ans,key=lambda h:(h['layer']!='current',-h['score'],str(h['thread_id'] or ''),h['id']))[:limit]

def main():
    p=argparse.ArgumentParser();p.add_argument('--db',default=str(ROOT/'state'/('knowledge.sqlite' if (ROOT/'state'/'knowledge.sqlite').exists() else 'working.sqlite')));sp=p.add_subparsers(dest='cmd',required=True)
    q=sp.add_parser('init');q.add_argument('--corpus');q.add_argument('--materials');q.add_argument('--history');q.add_argument('--legacy-db')
    q=sp.add_parser('next');q.add_argument('--source');q.add_argument('--no-history',action='store_true');q.add_argument('--out')
    q=sp.add_parser('commit');q.add_argument('packet');q.add_argument('--expected-revision',type=int)
    q=sp.add_parser('ground');q.add_argument('packet');q.add_argument('--out',required=True)
    q=sp.add_parser('search');q.add_argument('query_json')
    q=sp.add_parser('lookup');q.add_argument('thread_id')
    q=sp.add_parser('find');q.add_argument('query_json')
    q=sp.add_parser('reindex')
    q=sp.add_parser('export');q.add_argument('folder')
    q=sp.add_parser('status')
    a=p.parse_args()
    if a.cmd!='init' and not Path(a.db).is_file():p.error('database not found: '+str(a.db)+'; initialize explicitly with init')
    c=dbopen(a.db)
    if a.cmd=='init':
        if a.corpus:import_corpus(c,a.corpus)
        if a.materials:import_materials(c,a.materials)
        if a.history:import_history(c,a.history)
        if a.legacy_db:import_legacy_db(c,a.legacy_db)
        ans={'sources':c.execute('SELECT count(*) FROM source').fetchone()[0],'threads':c.execute('SELECT count(*) FROM queue').fetchone()[0]}
    elif a.cmd=='next':
        ans=prepare(c,a.source,not a.no_history)
        if a.out:Path(a.out).write_text(json.dumps(ans,ensure_ascii=False,indent=2),encoding='utf8');ans={'saved':a.out,'thread_id':ans.get('thread_id')}
    elif a.cmd=='commit':ans=commit(c,json.loads(Path(a.packet).read_text(encoding='utf8')),a.expected_revision)
    elif a.cmd=='ground':
        pp=ground_packet(c,json.loads(Path(a.packet).read_text(encoding='utf8')));ans=verify(c,pp);Path(a.out).write_text(json.dumps(pp,ensure_ascii=False,indent=2),encoding='utf8')
    elif a.cmd=='search':ans=search(c,**json.loads(a.query_json))
    elif a.cmd=='lookup':ans=lookup(c,a.thread_id)
    elif a.cmd=='find':ans=search_knowledge(c,**json.loads(a.query_json))
    elif a.cmd=='reindex':rebuild_index(c);ans={'indexed':c.execute('SELECT count(*) FROM knowledge_index').fetchone()[0]}
    elif a.cmd=='export':ans=export(c,a.folder)
    else:ans={r[0]:r[1] for r in c.execute('SELECT status,count(*) FROM queue GROUP BY status')}
    print(json.dumps(ans,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
