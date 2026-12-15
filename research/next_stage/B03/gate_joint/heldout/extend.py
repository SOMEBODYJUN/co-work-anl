"""After first full read, add at most three unseen families ranked only by personal question vocabulary."""
from lock import D, Path, checksum, docs, family, json, re, sys, write, read


def supplement(out):
    old = {r['family'] for r in read(D/'locked/members.csv')}
    candidates = []
    for r in read(D/'locked/frame.csv'):
        if r['family'] in old or r['stratum'] not in ('primary','prior_snippet'):
            continue
        text=docs[r['source_id']]['text']
        count=len(re.findall('问了|问我|他问|她问|他接着|追问|拷打|我被问|老师问|我回答|回答了|项目.{0,8}问|问.{0,8}项目|针对.{0,8}科研|要求我',text))
        candidates.append(dict(**r,question_hits=count))
    roots = {}
    for stratum, limit in [('primary',2),('prior_snippet',1)]:
        for r in sorted(candidates,key=lambda k:(-k['question_hits'],k['source_id'])):
            if r['stratum']==stratum and r['family'] not in roots and limit and r['question_hits']>=2:
                roots[r['family']] = r['source_id']
                limit-=1
                r['selected']=1
    members = [dict(root=roots[family(s)],source_id=s,family=family(s),kind=d['kind'],thread=d['thread_id'],
                    chars=len(d['text']),source_sha=d['sha']) for s,d in sorted(docs.items()) if family(s) in roots]
    out.mkdir(parents=True,exist_ok=False)
    write(out/'frame.csv', candidates)
    write(out/'members.csv',members)
    p = [D/'extend.py', D/'locked/lock.json', D/'locked/members.csv', D/'locked/frame.csv']
    meta = dict(inputs={str(f.relative_to(D)):checksum(f) for f in p},
                sha256={f.name:checksum(f) for f in out.glob('*.csv')})
    (out/'lock.json').write_text(json.dumps(meta,indent=2,sort_keys=True)+'\n')
    print(len(candidates),roots,len(members))


if __name__=='__main__':
    supplement(Path(sys.argv[1]))
