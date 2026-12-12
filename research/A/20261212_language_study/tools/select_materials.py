"""Freeze purpose-stratified sources and conservative source-family splits."""
import collections,hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
STUDY=Path(__file__).resolve().parents[1]
def jl(p):
    with p.open(encoding='utf-8') as f:return [json.loads(s) for s in f if s.strip()]
def sha(x):return hashlib.sha256(x.encode()).hexdigest()
def main():
    arts=jl(ROOT/'data/sources/articles.jsonl');comments=jl(ROOT/'data/sources/comments.jsonl')
    by=collections.defaultdict(list)
    for c in comments:by[c['thread_id']].append(c)
    parent={a['source_id']:a['source_id'] for a in arts}
    def find(x):
        while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
        return x
    def union(a,b):parent[find(a)]=find(b)
    keys={}
    for a in arts:
        sid=a['source_id'];m=json.loads(a['meta']) if isinstance(a.get('meta'),str) else a.get('meta',{})
        kk=[('text',sha(re.sub(r'\s+','',a['text'])))] if a['text'].strip() else []
        if m.get('author_key_hash'):kk.append(('author',str(m.get('platform')),m['author_key_hash']))
        for k in kk:
            if k in keys:union(sid,keys[k])
            else:keys[k]=sid
    known=set()
    for base in ['research/A','research/knowledge_transfer','research/synthesis','prompts/history','verification']:
        for p in (ROOT/base).rglob('*'):
            if p.suffix in ['.md','.json','.jsonl','.csv'] and STUDY not in p.parents:
                known.update(re.findall(r'(?:ZH|XH|TI)-[A-F0-9]{10}',p.read_text(errors='replace')))
    exposed={find(s) for s in known if s in parent}
    pool=[a for a in arts if find(a['source_id']) not in exposed and len(a['text'])>=35]
    pool.sort(key=lambda a:sha('A-20261212-v1:'+a['source_id']))
    categories={
        'long':lambda a:len(a['text'])>=3000,
        'short_comment_rich':lambda a:len(a['text'])<=1200 and len(by[a['thread_id']])>=4,
        'multi_voice_candidate':lambda a:any(x in a['text'] for x in ['同学','朋友','老师说','评论','有人','他说']),
        'temporal_candidate':lambda a:any(x in a['text'] for x in ['夏令营','去年','本科','预推免','后来','毕业']) and any(x in a['text'] for x in ['后来','之前','之后','去年','今年','变化']),
        'other_genre_candidate':lambda a:any(x in (a['title']+a['text'][:400]) for x in ['就业','工作','课程','招生','培养','建议','分享','问题','什么','如何','考研','实习']),
        'broad_remainder':lambda a:True,
    }
    chosen=[];used=set()
    # Allocate all three phases in each stratum; family grouping is exclusion, not a same-person verdict.
    for category,predicate in categories.items():
        for phase,n in [('dev1',4),('dev2',4),('holdout',4)]:
            take=[]
            for a in pool:
                family=find(a['source_id'])
                if family not in used and predicate(a):take.append(a);used.add(family)
                if len(take)==n:break
            if len(take)!=n:raise RuntimeError((category,phase,len(take)))
            for a in take:
                chosen.append({'source_id':a['source_id'],'phase':phase,'selection_stratum':category,'family':find(a['source_id']),'title':a['title'],'article_chars':len(a['text']),'comments':len(by[a['thread_id']]),'comment_chars':sum(len(c['text']) for c in by[a['thread_id']]),'article_sha256':sha(json.dumps(a,ensure_ascii=False,sort_keys=True))})
    inputs=STUDY/'inputs';inputs.mkdir(exist_ok=True)
    index={a['source_id']:a for a in arts}
    for phase in ['dev1','dev2','holdout']:
        phase_rows=[x for x in chosen if x['phase']==phase]
        # Interleave strata in batches so each task covers different language structures.
        phase_rows.sort(key=lambda x:sha('batch:'+x['source_id']))
        for i,row in enumerate(phase_rows):
            row['batch']=phase+f'-{i//8+1:02d}'
            p=inputs/(row['source_id']+'.json')
            if p.exists():raise RuntimeError('refuse overwrite '+str(p))
            p.write_text(json.dumps({'article':index[row['source_id']],'comments':by[row['source_id']]},ensure_ascii=False,indent=2)+'\n')
    manifest={'version':1,'seed':'A-20261212-v1','selection':'Purpose-stratified lexical candidates; not random applicant sample; source-family disjoint across all phases','historically_referenced_ids':len(known),'excluded_exposed_families':len(exposed),'article_count':len(arts),'comment_count':len(comments),'counts':dict(collections.Counter(x['phase'] for x in chosen)),'materials':chosen,'limitations':['Author keys only conservative isolation, not verified identities','Exact normalized duplicate texts grouped; unrecognized near-duplicates require review and exclusion before heldout evaluation','Stratum names are selection heuristics, not semantic ground truth','Historical source exposure checked via existing textual research artifacts; cannot prove no historic model ever read a source']}
    (STUDY/'protocol/materials.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'counts':manifest['counts'],'article_chars':sum(x['article_chars'] for x in chosen),'comment_chars':sum(x['comment_chars'] for x in chosen),'comments':sum(x['comments'] for x in chosen),'batches':{b:[x['source_id'] for x in chosen if x['batch']==b] for b in sorted({x['batch'] for x in chosen})}},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
