from read import *
def rows(name):
    return list(csv.DictReader((D/"v2"/name).open(),delimiter='|'))
def build(out):
    out.mkdir(parents=True,exist_ok=True)
    links={}
    pdata=[]; edata=[]; evidence=[]
    for table,stage in [('profile.psv','P'),('interviews.psv','I')]:
        for k,r in enumerate(rows(table),1):
            key=stage+str(k).zfill(3)
            i=int(r['i']);sid=sources[i];d=docs[sid];t=d['text']
            for q in r.pop('anchors').split('~'):
                a=t.find(q)
                assert a>=0,(key,q)
                hits=[m.start() for m in re.finditer(re.escape(q),t)]
                evidence.append(dict(key=key,sid=sid,start=a,end=a+len(q),quote=q,all_hits=str(hits),source_sha=d['sha'],text_sha256=hashlib.sha256(t.encode()).hexdigest()))
            if stage=='P':
                for ch in r['when']:
                    phase={'s':'summer','p':'pre'}[ch]
                    u,=[x for x in units if x['sid']==sid and x['phase']==phase]
                    assert (sid,phase) not in links
                    links[sid,phase]=dict(profile=key,**u,**r)
                    pdata.append(links[sid,phase])
            else:
                e=dict(cases(i)[int(r["j"])]) if r["j"]!="x" else dict.fromkeys(dict(cases(i)[0]),None)
                p=links[sid,e["phase"]] if e["phase"] else dict(profile=None,person=links[sid,"summer"]["person"],group=links[sid,"summer"]["group"])
                edata.append(dict(key=key,sid=sid,profile=p['profile'],person=p['person'],group=p['group'],**e,**r))
    assert len({(e['application_id'],e['session']) for e in edata})==len(edata)
    save(out,'profiles.csv',pdata);save(out,'cases.csv',edata);save(out,'evidence.csv',evidence)
    print(len(pdata),len(edata),len(evidence))
if __name__=='__main__':build(Path(sys.argv[1]))
