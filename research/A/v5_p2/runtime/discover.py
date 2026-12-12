#!/usr/bin/env python3
"""Candidate discovery: titles, source-field neighbours, V3 lexical search.
These are candidates, not semantic identities. Do not use author lookup when a
source requests anonymity or when the task is to identify a real person."""
import argparse,json,re
from pathlib import Path
import runner
ROOT=Path(__file__).resolve().parents[1]
def title_candidates(c,groups,exclude=(),limit=8):
    pats=[re.compile('|'.join(map(re.escape,g)),re.I) for g in groups]
    rows=[]
    for r in c.execute("SELECT source_id,thread_id,title,year,length(text) chars FROM source WHERE kind='article'"):
        if r['thread_id'] not in exclude and all(x.search(r['title'] or '') for x in pats):
            rows.append(dict(r))
    return sorted(rows,key=lambda r:(-int(r.get('year') or 0),r['thread_id']))[:limit]
def source_neighbours(c,seed,limit=12):
    row=c.execute("SELECT meta,text FROM source WHERE source_id=? AND kind='article'",(seed,)).fetchone()
    if not row:return {'seed':seed,'status':'unknown_source','candidates':[]}
    # Stop source-key lookup when explicit privacy instruction appears in source.
    if any(w in row['text'] for w in ('请勿根据文中信息推测本人身份','请勿随意开盒','恳请不要随意开盒','去向为避免直接开盒不公布')):
        return {'seed':seed,'status':'privacy_stop','candidates':[]}
    meta=json.loads(row['meta']);key=meta.get('author_key_hash')
    if not key:return {'seed':seed,'status':'no_key','candidates':[]}
    ans=[]
    for r in c.execute("SELECT thread_id,title,year,meta,length(text) chars FROM source WHERE kind='article' AND thread_id!=?",(seed,)):
        m=json.loads(r['meta'])
        if m.get('author_key_hash')==key and m.get('platform')==meta.get('platform'):
            ans.append(dict(thread_id=r['thread_id'],title=r['title'],year=r['year'],chars=r['chars']))
    return {'seed':seed,'status':'candidate_only','match_count':len(ans),'candidates':sorted(ans,key=lambda x:x['thread_id'])[:limit],'note':'Source author metadata may collide or represent multiple people. Compare narrative anchors and explicit continuation before merging research subjects; no real identity identification.'}
def main():
    p=argparse.ArgumentParser();p.add_argument('--db',default=str(ROOT/'state'/'knowledge.sqlite'))
    sp=p.add_subparsers(dest='cmd',required=True)
    x=sp.add_parser('title');x.add_argument('groups')
    x=sp.add_parser('neighbours');x.add_argument('seed')
    a=p.parse_args()
    if not Path(a.db).is_file():p.error('database not found: '+str(a.db))
    c=runner.dbopen(a.db)
    print(json.dumps(title_candidates(c,json.loads(a.groups)) if a.cmd=='title' else source_neighbours(c,a.seed),ensure_ascii=False,indent=2))
if __name__=='__main__':main()
