import datetime,json,sys
from pathlib import Path
n=int(sys.argv[1])
sid=[m for m in json.loads(Path('protocol/materials.json').read_text())['materials'] if m['phase']=='dev2'][n-1]['source_id']
log=Path('logs/dev2_fusion_resume')/(sid+'.jsonl')
assert log.is_file() and not Path('outputs/m2',sid+'.json').exists()
begin=datetime.datetime.now(datetime.timezone.utc).isoformat()
d=json.loads(Path('inputs',sid+'.json').read_text())
values=[]
for i,c in enumerate(d['comments'],1):
 m=json.loads(c['meta']);sp=m['speaker_metadata']
 values.append((i,m['parent_comment_id'],sp['is_author'],sp['masked_nickname_hash'],sp['sub_comment_count']))
x='index,parent,author,hash,subcount '+str(values)
print(x)
with log.open('a') as f:f.write(json.dumps(dict(utc=begin,cmd='python3 '+' '.join(sys.argv),sha256=json.loads(log.read_text().splitlines()[0])['sha256'],display={'S':len(x)+1},scope='comment metadata only, included in S'))+'\n')
