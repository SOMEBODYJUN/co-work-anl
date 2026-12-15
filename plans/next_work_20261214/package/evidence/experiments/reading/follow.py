"""A directed, non-blind evidence lookup. Only old H6, H7 were known; discoveries identified after ranking are reviewed separately."""
from scout import *
import tempfile
sys.path.insert(0,str(A/'tools'))
import corpus
plan=[['就业推荐表'],['保研','报名','工作'],['研0','换导师'],['还没入学','双选'],['就业推荐']]
report={'source_tool':str(Path(corpus.__file__).relative_to(R)),'tool_sha256':sha(Path(corpus.__file__).read_bytes()),'purpose':'以旧H6评论2、29和H7为线索，离线知情回查。原词取同一source的title或text，不查推断，按既有排序，每式保留前五条。','mask':'none','run':[]}
with tempfile.TemporaryDirectory(dir=d) as tdir:
    path=Path(tdir)/'scratch.sqlite'
    t0=time.perf_counter();report['build']=corpus.build(path);report['build_s']=time.perf_counter()-t0
    db=corpus.open_cache(path)
    for terms in plan:
        t0=time.perf_counter()
        hits,info=corpus.literal(db,terms,'both','both',False)
        picked=hits[:5];print(terms,len(hits),[(h['source_id'],h['evidence'][0]['context'])for h in picked])
        report['run'].append({'terms':terms,'info':info,'count':len(hits),'ids':[x['source_id'] for x in hits],'selected':picked,'s':time.perf_counter()-t0})
    report['threads']={}
    for h in ['XH-8240A32266','XH-4C3C501884','XH-FD97358131','ZH-594E47F0E9','XH-805FE088F7']:
        t0=time.perf_counter();r=corpus.thread(db,h)
        assert all(a['text']==b['text']for a,b in zip(r['documents'],[articles[h],*cc[h]],strict=True))
        report['threads'][h]={'chars':size(h),'doc_ids':[x['source_id']for x in r['documents']],'s':time.perf_counter()-t0}
    db.close()
report['elapsed_seconds']=time.perf_counter()-t
report['end']=str(datetime.datetime.now(datetime.timezone.utc))
(d/'logs/query.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(report['elapsed_seconds'],report['end'])
