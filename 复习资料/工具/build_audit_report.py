#!/usr/bin/env python3
"""Publish effective reviewed decisions with source locations and visible limitations."""
from pathlib import Path
from collections import Counter
import html,json,sys
from urllib.parse import quote
from validate_reviews import load,validate,ROOT
NAMES={'keep':'保留主练','duplicate':'免重复','isolated':'额外专题','uncertain':'待核对'}
def esc(x):return html.escape(str(x))
def units(r):return r.get('subparts') or r['parts']
def main():
 source,reviews,errors=load()
 if errors:raise ValueError(errors)
 audit={}
 for f in (ROOT/'研究记录/复核').glob('*.jsonl'):
  for line in f.read_text().splitlines():
   r=json.loads(line);audit[r['id']]=r
 entries=[];uncertain=[];cards=[];counts=Counter();parents=Counter()
 for row in sorted(source.values(),key=lambda x:(x['book'],x['chapter'],x['start'])):
  key=row['id'];r=reviews.get(key)
  if not r:continue
  us=units(r);statuses={p['status'] for p in us};counts.update(p['status'] for p in us);parents[row['book']]+=1
  entry=dict(source=row,decision=r,independent_review=audit.get(key))
  entries.append(entry)
  title=key+' · '+(row.get('label') or row['kind'])
  detail=[]
  for p in us:
   label=p.get('label',p.get('part','whole'));status=p['status'];ref=p.get('representative')
   refhtml=''
   if ref:
    target=ref.split('#',1)[0]
    refhtml=' <a href="#'+esc(target)+'">对照 '+esc(ref)+'</a>'
   detail.append('<li><b class="'+status+'">'+esc(NAMES[status])+' · '+esc(label)+'</b>：'+esc(p['reason'])+refhtml+'</li>')
   if status=='uncertain':uncertain.append((key,row.get('label') or row['kind'],label,p['reason']))
  src=row['source'];url='https://github.com/SOMEBODYJUN/co-work-anl/blob/college-analyses/'+quote('复习资料/'+src,safe='/')+'#L'+str(row['line'])
  check=audit.get(key)
  audit_text=('独立复核：'+check['reason']) if check else '尚未完成独立复核。'
  cards.append('<article id="'+key+'" data-book="'+row['book']+'" data-status="'+' '.join(sorted(statuses))+'"><h2>'+esc(title)+'</h2><p class="source"><a href="'+url+'">原题 '+esc(src)+' · '+str(row['line'])+'行</a> · '+esc(row.get('section',''))+'</p><ul>'+''.join(detail)+'</ul><p>'+esc(r['comparison'])+'</p><details><summary>需要时查看方法与解法纲要</summary><h3>'+esc(r['method'])+'</h3><p>'+esc(r['solution_outline'])+'</p></details><details><summary>查看独立复核</summary><p>'+esc(audit_text)+'</p></details></article>')
 (ROOT/'研究记录/最终取舍.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in entries))
 checks=validate()
 complete=(len(entries)==len(source)==len(audit) and not checks['errors'])
 state='已完成全量独立复核并通过结构与引用校验' if complete else '工作中：覆盖、独立复核或引用校验尚待完成'
 summary=dict(state=state,provided_parents=len(source),reviewed_parents=len(entries),independent_parents=len(audit),parents_by_book=dict(parents),effective_units_by_status=dict(counts),uncertain_units=len(uncertain))
 (ROOT/'研究记录/交付统计.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
 head='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>数分高代逐题取舍</title><style>
 body{max-width:1000px;margin:2rem auto;padding:0 1rem;background:#fffdf7;color:#253d48;font:17px/1.8 system-ui}h1,h2,h3{line-height:1.4}h2{font-size:1.13rem}article{border-top:1px solid #d9ded9;padding:1rem 0}a{color:#316478}.source{font-size:.85rem;color:#687c7c}details{background:#edf2ed;border-radius:6px;margin:.5rem 0;padding:.4rem .8rem}summary{cursor:pointer}.keep{color:#b32a31}.duplicate{color:#5e747b}.isolated{color:#7e6594}.uncertain{color:#b66b14}nav{position:sticky;top:0;background:#fffdf7;padding:.7rem 0;border-bottom:1px solid #d9ded9;display:flex;gap:.5rem;flex-wrap:wrap}input,select{font:inherit;padding:.35rem;max-width:100%;border:1px solid #aebfba;border-radius:4px}input{flex:1;min-width:180px}[hidden]{display:none}</style>'''
 intro='<h1>数分、高代逐题取舍</h1><p>'+esc(state)+'。已记录 '+str(len(entries))+' 个父题；独立复核 '+str(len(audit))+' 个。父题、小问和人工拆分片段是不同计数，不能相加当作独立作业数。</p><p>红圈原题版用于做题，本页用于核查理由。只免去方法近乎相同的复练和高度孤立的额外专题。待核对题保留可见标记，不算作已删题。部分小问的取舍以逐问记录为准。</p>'
 nav='<nav><input id="q" aria-label="搜索" placeholder="搜索题号、方法或理由"><select id="book" aria-label="科目"><option value="">全部科目</option><option value="MA">数学分析</option><option value="LA">高等代数</option></select><select id="status" aria-label="取舍"><option value="">全部取舍</option>'+''.join('<option value="'+k+'">'+v+'</option>' for k,v in NAMES.items())+'</select><span id="shown"></span></nav>'
 script='''<script>const cards=[...document.querySelectorAll('article')],q=document.querySelector('#q'),b=document.querySelector('#book'),s=document.querySelector('#status');function filter(){const t=q.value.trim().toLowerCase();let n=0;for(const c of cards){c.hidden=!!((b.value&&c.dataset.book!==b.value)||(s.value&&!c.dataset.status.split(' ').includes(s.value))||(t&&!c.textContent.toLowerCase().includes(t)));if(!c.hidden)n++}document.querySelector('#shown').textContent=n+' 题'}for(const e of[q,b,s])e.addEventListener('input',filter);filter();</script></html>'''
 (ROOT/'阅读版/逐题取舍.html').write_text(head+intro+nav+''.join(cards)+script)
 out=['# 题面与条件待核对','',f'共 {len(uncertain)} 个待核对单元。它们已被阅读和比较；当前材料仍存在缺定义、疑似漏字或尚未证实的步骤，未列为免做。','', '| 题目 ID | 原题号 | 小问/片段 | 具体障碍 |','|---|---|---|---|']
 for row in uncertain:out.append('| '+' | '.join(str(x).replace('|','\\|').replace('\n',' ') for x in row)+' |')
 (ROOT/'阅读版/题面待核对.md').write_text('\n'.join(out)+'\n')
 print(json.dumps(summary,ensure_ascii=False))
if __name__=='__main__':main()
