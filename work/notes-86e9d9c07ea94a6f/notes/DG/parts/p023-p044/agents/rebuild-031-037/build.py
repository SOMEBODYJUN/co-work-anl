"""由独立逐页录入的框和原文排版，并反查两稿行号。"""
from pathlib import Path
import csv,re,hashlib
D={}
for p in range(31,38):
    i=0
    for lineno,s in enumerate(Path(f'p{p:03}.txt').read_text().splitlines(),1):
        xy,label,value=s.split('|',2)
        if xy=='+':
            D[p,i]['notes'].append((label,value))
            continue
        i+=1
        D[p,i]=dict(box=list(map(int,xy.split(','))),label=label,raw=value,notes=[],line=lineno)
assert len(D)==196
left=[8,14,13,15,16,14,16]
def types(k,r):
    p,i=k
    if k==(34,8): return '明确待补'
    if k in {(31,1),(31,2),(34,2),(35,5),(36,2),(37,23)}:return '图形'
    if k in {(31,13),(31,22),(32,10),(34,13),(34,17),(34,18),(35,7),(36,8),(37,4)}:return '箭头或强调'
    if k in {(35,15),(36,24),(37,10),(37,17),(37,26)}:return '未完或跨页'
    if (31,17)<=k<=(31,22):return '证明'
    if '$' in r['raw']:return '公式与条件'
    if '**' in r['raw']:return '标题'
    return '说明或旁注'
def status(k):
    if k==(37,16):return '无法唯一恢复 DG37a'
    if k in {(32,5),(32,12),(32,13),(32,16),(32,17),(32,18),(32,23),(32,24),(32,26),(32,28),(33,6),(33,27),(34,9),(34,22),(34,24),(35,2),(35,23),(35,29),(36,9),(36,12),(36,14),(36,17),(36,19),(36,24),(37,5),(37,6)}:return '原稿错误或条件不足'
    if k in {(31,2),(31,7),(31,13),(31,16),(31,22),(32,8),(33,9),(33,12),(33,13),(34,11),(34,14),(34,15),(34,19),(35,3),(35,31),(36,4),(36,10),(36,13),(36,28),(37,1),(37,2),(37,10),(37,13),(37,14),(37,26)}:return '上下文恢复'
    return '直接可读'
def zones(box):
    x,y,X,Y=box
    return ' '.join(f'r{i}{j}' for i,(v,V) in enumerate(((0,821),(631,1474),(1284,2105)),1) for j,(u,U) in enumerate(((0,849),(639,1488)),1) if x<U and X>u and y<V and Y>v)
def paragraph(s):
    a=s.split('$$')
    assert len(a) in (1,3),s
    if len(a)==1:return [s]
    return ([a[0].strip(),''] if a[0].strip() else [])+['$$',a[1],'$$']+(['',a[2].strip()] if a[2].strip() else [])
def idof(k):return 'DG-P%03d-U%03d'%k
def writeunit(out,k,key):
    r=D[k]
    assert key not in r,k
    start=len(out)+1
    out+=paragraph(r['raw'])
    orig=len(out)
    out+=['']
    if key=='study':
        for title,body in r['notes']:
            out+=['> [!info] '+title,'> '+body,'']
    r[key]=f'{start}–{orig}'
    if key=='study':r['plus']=f'{orig+2}–{len(out)-1}' if r['notes'] else '—'
black='原稿文字与公式用正文色。〔〕标示图形、可见改写和接缝。红色标出原稿明确要求补写的位置。'
source=['# 微分几何原序转写 · 第 31–37 页','',black+' 原有误写与重复照录，疑项及恢复依据见对照表。','']
for k in D:
    p,i=k
    if i==1:source+=['## 第 %d 页'%p,'','### 左栏','']
    if i==1+left[p-31]:source+=['### 右栏','']
    writeunit(source,k,'source')
def chunk(p,a,b):return [(p,i) for i in range(a,b+1)]
sections=[
('测地线可以有多少条',chunk(31,1,2)),
('方向导数与第一变分的准备',chunk(31,3,8)+[(32,1),(33,12),(33,13)]),
('固定端点与欧拉–拉格朗日方程',chunk(32,2,14)),
('如何从内积求基底的变化',chunk(31,9,24)+chunk(32,15,18)),
('长度驻定与测地线方程',chunk(33,1,11)),
('从面积变分到平均曲率',chunk(34,1,10)),
('共形度量与常高斯曲率',chunk(34,11,15)),
('牛顿方程与作用量',chunk(35,1,8)),
('电磁场的四个方程',chunk(35,9,16)),
('测地运动与坐标加速度',chunk(36,1,14)+chunk(37,1,7)),
('闵可夫斯基空间与零间隔',chunk(37,8,9)+chunk(37,11,16)),
('向量的升标和降标',chunk(32,19,28)),
('矩阵的行指标和列指标',chunk(33,14,28)+chunk(34,16,28)),
('活动标架的相容条件',chunk(35,17,19)+chunk(35,27,29)+chunk(35,20,26)+chunk(35,30,32)),
('逐项展开曲率矩阵',chunk(36,15,24)+[(37,10)]+chunk(36,25,28)+chunk(37,17,18)),
('沿两族坐标线求解',chunk(37,19,28))]
study=['# 测地线、变分法与曲率矩阵','',black+' 蓝色说明框给出订正、推导或必要条件。每一条原式与补证可由来源表反查。','','## 目录','']
for n,(title,ks) in enumerate(sections,1):study+=[f'{n}. [[#{title}|{title}]]']
for title,ks in sections:
    study+=['','## '+title,'']
    for k in ks:
        writeunit(study,k,'study')
def save(path,out): Path(path).write_text('\n'.join(out).rstrip()+'\n')
save('source-transcript.md',source)
save('study-notes.md',study)
mapping=['# 第 31–37 页逐项来源','',
'本表只覆盖 DG-B-REBUILD-031-037 首读分段。页码均指原 PDF 物理页。坐标为相对左上角的全页像素外框，次序为左、上、右、下。全图 1488 × 2105，区域列按重叠框约计，包含穿过外框的邻区。每区实际所见另见 blind-reading.md。原文在逐页 pNNN.txt 的该行第三栏与转写对应行，蓝补紧跟所指式，正文行号含标题和空行，从 1 算起。没有旧稿可映射。','',
'原 PDF 及所有图像版本见 blind-reading.md、source-images.sha256、crops.tsv。全图与各区在 ../../images/pNNN/ 下，补裁在 crops/ 下。上下文择读与未决记录见 recovery.md。','']
with open('units.tsv','w') as f:
    writer=csv.writer(f,delimiter='\t',lineterminator='\n')
    writer.writerow(['id','physical_page','bbox','regions','type','label','transcription','status','source_lines','study_lines','blue_lines','raw_path'])
    for k,r in D.items():
        p,i=k
        if i==1:mapping+=['## 第 %d 页'%p,'','| 单元 | 框 | 区 | 对象 | 状态 | 转写 | 复习 | 蓝补 | 底稿行 |','|---|---|---|---|---|---|---|---|---|']
        box=','.join(map(str,r['box']))
        row=[idof(k),box,zones(r['box']),r['label'],status(k),r['source'],r['study'],r['plus'],str(r['line'])]
        mapping+=['| '+' | '.join(row)+' |']
        writer.writerow([row[0],p,*row[1:3],types(k,r),r['label'],r['raw'],*row[4:8],f'p{p:03}.txt:{r["line"]}'])
        if (p,i+1) not in D:mapping+=['']
save('source-map.md',mapping)
for out,key in [(source,'source'),(study,'study')]:
    for k,r in D.items():
        i,j=map(int,r[key].split('–'))
        assert out[i-1:j]==paragraph(r['raw'])
    assert sum(line=='$$' for line in out)%2==0
    assert sum('color:#c62828' in line for line in out)==1
    assert all(line.count('$')%2==0 for line in out)
    assert all(line.replace(r'\{','').count('{')==line.replace(r'\}','').count('}') for line in out)
    print(key,'units',len(D),'red',1,'blue',sum(line.startswith('> [!info]') for line in out),'display',sum(line=='$$' for line in out)//2)
