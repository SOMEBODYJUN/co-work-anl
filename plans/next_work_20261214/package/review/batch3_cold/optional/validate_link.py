import json,re
from pathlib import Path
import hashlib
def read(p):return json.loads(Path(p).read_text())
first=read('log/ZH-01FABC8710.out')['documents'][0]
second=read('optional/linked.out')['documents'][0]
wanted={a['source_id'] for a in (first,second)}
with open('run/input/repository/data/sources/articles.jsonl',encoding='utf8',newline='\n') as f:
 source={r['source_id']:(i,r) for i,s in enumerate(f,1) if (r:=json.loads(s))['source_id'] in wanted}
def span(doc):
 t=doc['text'];a=t.index('天津大学：5');b=t.index('中科院：中科院老师多')
 assert source[doc['source_id']][1]['text']==t
 return {'id':doc['source_id'],'line':source[doc['source_id']][0],'start':a,'end':b,'normalized_length':len(re.sub(r'\s+','',t[a:b])),'normalized_text_sha256':hashlib.sha256(re.sub(r'\s+','',t[a:b]).encode()).hexdigest()}
s=[span(first),span(second)]
assert s[0]['normalized_text_sha256']==s[1]['normalized_text_sha256']
t=second['text']
a=t.index('如果你实力强');b=t.index('注意，联系到老师',a)
print(json.dumps({'spans':s,'additional_advice':{'source':second['source_id'],'start':a,'end':b,'text':t[a:b]}},ensure_ascii=False,indent=2))
