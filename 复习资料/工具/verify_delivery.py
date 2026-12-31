#!/usr/bin/env python3
"""Verify source preservation, coverage and generated reading artifacts.
Mathematical judgments remain the responsibility of the recorded reviewers.
"""
from pathlib import Path
from collections import Counter
import argparse,json,sys
import fitz
from inventory import analysis,algebra
from validate_reviews import ROOT,load,validate

def main():
 parser=argparse.ArgumentParser()
 parser.add_argument('--uploaded-root',type=Path,required=True)
 parser.add_argument('--build-root',type=Path,required=True)
 args=parser.parse_args()
 source,reviews,parse_errors=load()
 errors=list(parse_errors)
 indexed=[json.loads(l) for l in (ROOT/'研究记录/题目清点.jsonl').read_text().splitlines()]
 regenerated=analysis()+algebra()
 if indexed!=regenerated:errors.append('source inventory differs from fresh enumeration')
 files=0
 supplied=args.uploaded_root/'谢惠民_数学分析_LaTeX'
 retained=ROOT/'原题/数分'
 for target in retained.rglob('*'):
  if not target.is_file():continue
  f=supplied/target.relative_to(retained)
  if not f.exists() or target.read_bytes()!=f.read_bytes():errors.append('original source changed '+str(target.relative_to(ROOT)))
  files+=1
 required=[supplied/f'chapters/ch{ch:02d}.tex' for ch in range(1,27)]
 required += [p for p in (supplied/'figures').rglob('*') if p.is_file()]
 for f in required:
  if not (retained/f.relative_to(supplied)).is_file():errors.append('missing textbook text/figure '+str(f.relative_to(supplied)))
 f=args.uploaded_root/'Markdown_原题标记/高等代数-全题库总版_标记.md'
 if f.read_bytes()!=(ROOT/'原题/高代/完整原题.md').read_bytes():errors.append('algebra original changed')
 files+=1
 original_ids={r['id'] for r in indexed}
 groups={}
 for key,row in source.items():
  groups.setdefault(row['source'],[]).append(row)
  if key not in original_ids:
   text=(ROOT/row['source']).read_text()
   if text[row['start']:row['end']]!=row['text']:errors.append('inline locator mismatch '+key)
 for src,rows in groups.items():
  rows.sort(key=lambda r:r['start'])
  for a,b in zip(rows,rows[1:]):
   if a['end']>b['start']:errors.append('overlapping tasks '+a['id']+' / '+b['id'])
 structural=validate()
 errors+=structural['errors']
 if structural['missing_parents'] or structural['missing_independent_reviews']:errors.append('review coverage incomplete')
 expected={}
 for k,r in reviews.items():
  if source[k]['book']!='MA':continue
  us=r.get('subparts') or r['parts']
  for p in us:
   if p['status'] not in ['keep','uncertain']:continue
   part='sub:'+p['label'] if r.get('subparts') else p['part']
   expected[k+'#'+part]=('保留主练' if p['status']=='keep' else '待核对')+'：'+p['reason']
 pdf=fitz.open(ROOT/'阅读版/数分_全量清洗圈题版.pdf')
 seen={}
 text_outside=0
 for page in pdf:
  for block in page.get_text('blocks'):
   if not fitz.Rect(-2,-2,page.rect.width+2,page.rect.height+2).contains(fitz.Rect(block[:4])):
    text_outside+=1
  for note in page.annots() or []:
   if note.info.get('title')!='逐题清洗':continue
   key,content=note.info['content'].split('\n',1)
   if key in seen:errors.append('duplicate PDF mark '+key)
   seen[key]=content
   if note.opacity!=0 or note.border['width']!=0:errors.append('visible annotation rectangle '+key)
   if not page.rect.contains(note.rect):errors.append('PDF mark outside page '+key)
 if seen!=expected:
  errors.append('PDF mark decisions differ: missing '+str(sorted(set(expected)-set(seen))[:8])+'; extra '+str(sorted(set(seen)-set(expected))[:8]))
  for k in seen.keys()&expected.keys():
   if seen[k]!=expected[k]:errors.append('PDF explanation stale '+k)
 if text_outside:errors.append('PDF text outside page: '+str(text_outside))
 log=(args.build_root/'compile-output.txt').read_text(errors='replace')
 missing_glyphs=log.count('Missing character:')
 if missing_glyphs:errors.append('PDF missing glyph messages: '+str(missing_glyphs))
 html=(ROOT/'阅读版/高代_全量清洗原题.html').read_text()
 for k,row in source.items():
  if row['book']=='LA' and html.count('id="'+k+'"')!=1:errors.append('algebra heading coverage '+k)
 if '<math' not in html:errors.append('no rendered algebra mathematics')
 warning=(ROOT/'研究记录/高代渲染提示.txt').read_text().strip()
 if warning:errors.append('algebra rendering warnings remain')
 report=dict(original_sources_preserved=files,original_indexed_tasks=len(indexed),
  inline_tasks=len(source)-len(indexed),inventory_reenumeration_equal=indexed==regenerated,
  source_and_independent_review_coverage=structural['source_parents']==structural['independently_reviewed_parents'],
  pdf_pages=len(pdf),pdf_marks=len(seen),algebra_tasks=sum(r['book']=='LA' for r in source.values()),
  pdf_text_blocks_outside_page=text_outside,pdf_missing_glyph_messages=missing_glyphs,
  effective_unit_statuses=structural['effective_unit_statuses'],errors=errors,
  verification_scope='检查保留题源的来源字节、26章正文和图示齐全、题目清点、独立复核覆盖、真实保留引用、PDF批注及HTML题面；程序不评判数学取舍正确性。')
 (ROOT/'研究记录/交付验证.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps(report,ensure_ascii=False))
 return 1 if errors else 0
if __name__=='__main__':sys.exit(main())
