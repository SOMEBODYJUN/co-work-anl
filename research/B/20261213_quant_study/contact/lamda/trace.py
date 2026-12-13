"""Run from a repository with data/{sources,current}, or give the repository root."""
import csv, hashlib, json, re, sqlite3, sys
from pathlib import Path
from collections import Counter, defaultdict
base=Path(__file__).resolve().parent
def read(file):
    with (base/file).open(encoding="utf8") as stream:
        return list(csv.DictReader(stream,delimiter="|"))
def write(file, rows):
    with (base/file).open("w",encoding="utf8",newline="") as stream:
        writer=csv.DictWriter(stream,list(rows[0]),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
def snapshot():
    root=Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
    files=[root/'data/sources'/f'{name}.jsonl' for name in ('articles','comments')]
    db=root/'data/current/current_fusion.sqlite'
    assert hashlib.sha256(db.read_bytes()).hexdigest()=='0b3ead20613cc42e033e792a9e94895492c8c1429d7352b86af691fd9b1c3f50'
    with sqlite3.connect(db.as_uri()+'?mode=ro&immutable=1',uri=True) as conn:
        known={k:v for k,v in conn.execute("SELECT application_id,source_docs FROM application_analysis_wide")}
        frozen={v for v, in conn.execute("SELECT source_docs FROM application_analysis_wide WHERE frozen_302_member=1")}
        data={v["source_id"]:v for p in files for v in map(json.loads,p.read_text(encoding="utf8").split('\n')[:-1])}
        assert Counter(r["kind"] for r in data.values())==dict(article=2234,comment=6254)
        assert all(data[k]['text']==t and data[k]['sha']==s for k,t,s in conn.execute('SELECT source_id,text,sha FROM source_documents'))
    return data,known,frozen
def evidence(rows,data,known,frozen):
    result=[]
    authors={}
    for n,row in enumerate(rows,1):
        k=row['source_id']
        doc=data[k]
        app=row.get('application_anchor','?')
        if app!='?':assert k in known[app],(k,app)
        author=json.loads(doc['meta']).get('author_key_hash')
        group=authors.setdefault(author or k,k)
        scope='frozen_doc' if any(k in t for t in frozen) else ('wide_doc' if any(k in t for t in known.values()) else 'outside_wide')
        t=doc['text']
        for a in row['anchors'].split(';'):
            assert a and a in t,(k,a)
            i=t.index(a)
            result.append(dict(row_id=row.get('unit',k),source_id=k,publisher_cluster=group,source_year=doc["year"],
                coverage=scope,src_sha=doc['sha'],text_sha256=hashlib.sha256(t.encode()).hexdigest(),
                start=i,stop=i+len(a),substring=a,occurrences=t.count(a)))
    return result
def main():
    data,known,frozen=snapshot()
    rows=read("lamda.psv")
    found={k for k,v in data.items() if re.search("lamda|lambda|兰姆达",v['text'],re.I)}
    assert {r['source_id'] for r in rows}==found and len(found)==len(rows)
    ev=evidence(rows,data,known,frozen)
    write('lamda_spans.csv',ev)
    subjects=[r for r in rows if r['case']=='self']
    def count(q):
        return dict(Counter((r['lab_clear']+'/'+r['school_entry']) for r in q))
    ordered=[r for r in subjects if r['earlier_or_joint']=='before' and r['lab_clear']=='1']
    print(json.dumps(dict(hits=len(rows), self_reports=len(subjects),publishers=len({e['publisher_cluster'] for e in ev if e['source_id'] in {r['source_id'] for r in subjects}}),all=count(subjects),known_lab_before_school=count(ordered),other_bodies=[r['source_id'] for r in rows if r['case']!='self']),ensure_ascii=False, indent=2))
if __name__=='__main__':main()
