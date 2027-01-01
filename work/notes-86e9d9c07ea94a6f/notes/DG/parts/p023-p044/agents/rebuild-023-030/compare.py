"""Bind the author's itemized comparison to draft and source ranges, without changing the shared proposal."""
import json,re
from pathlib import Path
d=Path(__file__).resolve().parent
a=json.loads((d/'source-target.json').read_text())
u=a['sources']
proposal=(d/'../../source-transcript.md').read_text().splitlines()
out=['# DG-B 第 23 至 30 页提议稿对照与修订','',
'任务 DG-B-REBUILD-023-030，note_id=DG，首读作者 /root/dg_b_23_30。previous_notes_status=not_provided。对照对象是同页段先前未合资格的提议稿。独立观察、两稿与定位的初版快照对应 blind-before.sha256。比较版本见 proposal-before.sha256。','',
'**本分配范围全量复核且有新发现。** 这是首读后的作者比对。无未读页区，未计入独立二读或终审。三份提议稿的行数依次是 source-transcript.md、study-notes.md、source-map.md。原提议编号均以 DG-B-p0 开头。新编号与行号在本目录 source-map.md 逐条展开。','',
'原复习稿第 3 行仍写只覆盖 23–25 页，目录第 7–13 行只列前七节。合并时须按真实覆盖范围更新，纳入测地曲率、测地线方程和 Gram 反解。来源稿第 3 行保留先前稿作者身份，新增本轮首读参与记录。第 22 页仅用作接题。第 31 页起交还后段作者。原复习稿第 156 行回指测地线方程，订正第 30 页开头的方法后仍可保留第 33 页另用变分法的交叉引用。','']
allk=[]
prev=0
for line in (d/'proposal-items.txt').read_text().strip().splitlines():
    num,t,s,m,span,kind,old,edit=line.split('§')
    p,j=map(int,num.split('.'))
    pid=f'DG-B-p{p:03}-{j:02}'
    assert pid in proposal[int(t.split('–')[0])-1],(pid,t)
    if p!=prev:
        out.extend(['## 第 %d 页'%p,''])
        prev=p
    q=list(map(int,span.split('-')))
    keys=[f'DG-P{p:03}-U{i:03}' for i in range(q[0],q[-1]+1)]
    allk+=keys
    rids=sorted(set(rid for k in keys for rid in u[k]['regions']))
    start,end=u[keys[0]]['transcript_lines'][0],u[keys[-1]]['transcript_lines'][1]
    extra=[e['id'] for e in a['supplements'] if set(keys)&set(e['targets'])]
    ls=sorted(set(n for k in keys for n in range(u[k]['study_lines'][0],u[k]['study_lines'][1]+1)))
    intervals=[]
    for n in ls:
        if intervals and intervals[-1][1]==n-1:
            intervals[-1][1]=n
        else: intervals.append([n,n])
    refs='、'.join(str(x) if x==y else f'{x}–{y}' for x,y in intervals)
    dest=keys[0] if len(keys)==1 else keys[0]+' 至 '+keys[-1]
    out.extend([f'### {pid}　{kind}','',f'原图 {", ".join(rids)}。提议稿行号为转写 {t}、复习 {s}、来源 {m}。新稿 {dest}，转写行 {start}–{end}，复习行 {refs}。'+('关联补充 '+', '.join(extra)+'。' if extra else ''),'',f'{old}{edit}',''])
assert len(allk)==len(set(allk))==len(u) and set(allk)==set(u)
out.extend(['## 比较范围与余项','','按原提议 36 个编号逐项归并至 269 个新单元，含相符项、图、小注、反复展开、原停笔和订正。没有另用提议稿重写文字作为旧稿材料。保留一项会影响专名的中性编号 DG-028-L。其余回图依据见 recoveries.md，常负曲率的名称候选和数学排查另见 unresolved.md。',''])
(d/'proposal-diff.md').write_text('\n'.join(out))
print('Compared 36 proposal IDs with',len(allk),'new units')
