"""Recreate this author's p023–030 draft and local correspondence from recorded observations and study outline."""
from pathlib import Path
import json, hashlib, itertools, re
from collections import Counter
from PIL import Image
D = Path(__file__).resolve().parent
def h(text):
    return hashlib.sha256(text.encode()).hexdigest()
def write(name,text):
    (D/name).write_text(text,encoding='utf-8')
class Doc:
    def __init__(self,title):
        self.l=[title,'']
    def para(self,text):
        self.l.extend(text.split('\n')+[''])
    def value(self):
        return '\n'.join(self.l).rstrip()+'\n'
raw=json.loads((D/'source-units.json').read_text())
rules=(D/'study-outline.txt').read_text().strip().splitlines()
units,lookup={},{}
meta={'note_id':'DG','task_id':'DG-B-REBUILD-023-030','batch_id':6,'role':'REBUILD','round_id':'B-first','run_id':'notes-86e9d9c07ea94a6f','agent':'/root/dg_b_23_30','previous_notes_status':'not_provided','source_pdf_sha256':'a71faab951af74e549f1fbed9b83312ff4c8b8dcd5171b1d0d7ecb16f47fc9e1'}
files={Path(f[66:]).parts[-2]+'/'+Path(f[66:]).name:f[:64] for f in (D/'images-before.sha256').read_text().splitlines()[1:]}
crops=[]
for line in (D/'crops.tsv').read_text().splitlines():
    file,p,b,dpi=line.split('\t')
    crops.append({'page':int(p),'bbox':list(map(int,b.split(','))),'dpi':int(dpi),'file':'crops/'+file,'sha256':hashlib.sha256((D/'crops'/file).read_bytes()).hexdigest()})
def area(a,b):
    return max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))
boxes={'r'+str(i+1)+str(j+1):[x0*1488,y0*2105,x1*1488,y1*2105] for i,(y0,y1) in enumerate([(0,.39),(.30,.70),(.61,1)]) for j,(x0,x1) in enumerate([(0,.57),(.43,1)])}
trans=Doc('# 微分几何 · 第 23 至 30 页保真转写')
legend='黑字保留原文、原注和图示关系。红字标记原稿明确留待完成的位置。中性编号指向辨读记录。'
trans.para(legend)
for page,rs in raw.items():
    p=int(page)
    assert Image.open(D/f'../../images/p{p:03}/full.jpg').size==(1488,2105)
    trans.para(f'## 第 {page} 页')
    i=0
    for row in rs:
        if 'heading' in row:
            head=row['heading']
            trans.para('### '+head)
            continue
        i+=1
        key=f'DG-P{p:03}-U{i:03}'
        b=row['bbox']
        assert 0<=b[0]<b[2]<=1488 and 0<=b[1]<b[3]<=2105,b
        loc=[rid for rid,box in boxes.items() if area(b,box)>0]
        assert loc
        start=len(trans.l)+1
        trans.para(row['body'])
        lookup[(p,i)]=key
        units[key]={'id':key,'page':p,'number':i,'heading':head,'tag':row['tag'],'body':row['body'],'bbox':b,'regions':loc,'images':[f'p{p:03}/{s}.jpg' for s in ['full']+loc],
                    'crops':[c['file'] for c in crops if c['page']==p and area(b,c['bbox'])>0],'transcript_lines':[start,len(trans.l)-1],'sha256':h(row['body'])}
study=Doc('# 微分几何 · 曲面与测地线')
study.para(legend+'蓝色信息框给出补证、订正或新增解释。')
study.para('## 目录')
toc=[x[1:] for x in rules if x.startswith('#')]
study.para('\n'.join(f'- [[#{name}]]' for name in toc))
seen=Counter()
blue=[]
def span(spec):
    p,a,b=re.fullmatch(r'(\d+)\.(\d+)(?:-(\d+))?',spec).groups()
    return [lookup[int(p),i] for i in range(int(a),int(b or a)+1)]
def merge(a,b):
    if not a:
        return b,''
    delim='\n' if a.endswith('$$') or b.startswith('$$') else (' ' if a[-1] not in '，、（「' else '')
    return a+delim+b,delim
for line in rules:
    if not line.strip():continue
    if line.startswith('#'):
        title=line[1:]
        study.para('## '+title)
    elif line.startswith('!'):
        source,heading,body=line[1:].split('§',2)
        text='> [!info] '+heading+'\n'+'\n'.join(('> '+s if s else '>') for s in body.split('¶'))
        start=len(study.l)+1
        study.para(text)
        blue.append({'id':'DG-B23-A%03d'%(len(blue)+1),'section':title,'heading':heading,'targets':[key for spec in source.split() for key in span(spec)],'study_lines':[start,len(study.l)-1],'sha256':h(text)})
    else:
        text=''
        start=len(study.l)+1
        for spec in line.split():
            for key in span(spec):
                seen[key]+=1
                obj=units[key]
                before=text
                text,delim=merge(before,obj['body'])
                obj.update(study_lines=[start+(before+delim).count('\n'),start+text.count('\n')],study_section=title)
        study.para(text)
assert set(seen)==set(units),set(units)-set(seen)
assert max(seen.values())==1,seen.most_common(6)
def subset(doc,pair):
    a,b=pair
    return '\n'.join(doc.l[a-1:b])
for k,row in units.items():
    assert subset(trans,row['transcript_lines'])==row['body']
    assert row['body'] in subset(study,row['study_lines']),k
for name,doc in [('source-transcript.md',trans),('study-notes.md',study)]:
    for i,l in enumerate(doc.l):
        t=l.removeprefix('> ')
        assert '$$' not in t or t=='$$',(i,l)
        assert t.count('$')%2==0,(i,l)
    assert sum(l.removeprefix('> ')=='$$' for l in doc.l)%2==0
    write(name,doc.value())
def lines(pair):
    return '–'.join(map(str,pair)) if pair[0]!=pair[1] else str(pair[0])
mark=Doc('# DG 第 23 至 30 页来源与去向')
mark.para('任务 DG-B-REBUILD-023-030，首读页段提议。原件为 input/pdf/微分几何.pdf，SHA-256 为 '+meta['source_pdf_sha256']+'。previous_notes_status=not_provided。')
mark.para('全页与分区位于 ../../images/pNNN/，坐标为 1488 × 2105 整页左上角起算的约略像素框，记为 x₀,y₀,x₁,y₁。两列横向分别覆盖 0–57%、43–100%，三行纵向覆盖 0–39%、30–70%、61–100%。按框交叠列所有相关区域，重叠不重复计数。实际逐区观察见 observations.md，局部图坐标及分辨率见 crops.tsv。')
mark.para('两份正文分别按 source-transcript.md 和 study-notes.md 计行，未合并前有效。source-target.json 收录两方向定位、每条原文与 SHA-256、附图及补充来源。分段工作数据供协调合并，不代替整稿审计台账。')
for page in range(23,31):
    mark.para(f'## 第 {page} 页')
    mark.para('| 编号 | 单元 | 整图框 | 分区 | 转写行 | 复习行 |\n|---|---|---|---|---|---|\n'+'\n'.join('| '+' | '.join([k,x['tag'],','.join(map(str,x['bbox'])),','.join(x['regions']),lines(x['transcript_lines']),lines(x['study_lines'])])+' |' for k,x in units.items() if x['page']==page))
mark.para('## 补证、订正与解释反查')
def compact(keys):
    out=[]
    for _,g in itertools.groupby(keys,key=lambda x:units[x]['page']):
        group=list(g)
        out.append(group[0]+(' 至 '+group[-1] if len(group)>1 else ''))
    return '，'.join(out)
mark.para('| 编号 | 类别与标题 | 依据单元 | 复习行 |\n|---|---|---|---|\n'+'\n'.join('| '+' | '.join([x['id'],x['heading'],compact(x['targets']),lines(x['study_lines'])])+' |' for x in blue))
write('source-map.md',mark.value())
write('source-target.json',json.dumps({'meta':meta,'full_size':[1488,2105],'regions':boxes,'image_hashes':files,'crop_manifest':crops,'sources':units,'study_to_sources':sorted(units,key=lambda k:units[k]['study_lines']),'supplements':blue,'source_transcript_sha256':h(trans.value()),'study_notes_sha256':h(study.value())},ensure_ascii=False,indent=2)+'\n')
print(len(units),'units',len(toc),'sections',len(blue),'blue supplements',len(crops),'crops',len(files),'full and tile images')
print('source',len(trans.l)-1,'lines','study',len(study.l)-1,'lines')
