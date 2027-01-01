#!/usr/bin/env python3
"""Apply reviewed choices to original tasks; retain every source task."""
from pathlib import Path
import argparse
import html
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(Path(__file__).resolve().parent))
from validate_reviews import load


def choices(row, review):
    if not review:
        return {p['id']:dict(status='uncertain',reason='尚未完成逐题复核') for p in row['parts']}
    return {p['part']:p for p in review['parts']}


def sub_key(task, label):
    return task+'-sub-'+hashlib.sha1(label.encode()).hexdigest()[:12]


def tex_label(value):
    # Human labels are prose, not arbitrary executable TeX.
    substitutions={'\\':r'\textbackslash{}','{':r'\{','}':r'\}',
        '#':r'\#','$':r'\$','%':r'\%','&':r'\&','_':r'\_',
        '^':r'\textasciicircum{}','~':r'\textasciitilde{}',
        'α':r'\ensuremath{\alpha}'}
    return ''.join(substitutions.get(c,c) for c in value)


def subpanel(row, review):
    subs=review.get('subparts',[]) if review else []
    if not subs:return ''
    selected=[p for p in subs if p['status'] in ['keep','uncertain']]
    if not selected:return r'\par\noindent{\small 本题各问免重复训练，原题保留。}\par'+ '\n'
    labels=[mark(sub_key(row['id'],p['label']),p['status'])+tex_label(p['label']) for p in selected]
    return r'\par\noindent{\small\textbf{本题具体练习：} '+r'\quad '.join(labels)+r'}\par'+ '\n'


def analysis_sources(build,rows,reviews,chapters):
    src=ROOT/'原题/数分'
    shutil.copytree(src,build,dirs_exist_ok=True)
    for chapter in chapters:
        file=src/f'chapters/ch{chapter:02d}.tex'
        text=file.read_text()
        rs=sorted([r for r in rows if r['chapter']==chapter],key=lambda r:r['start'])
        for r in reversed(rs):
            body=r['text']
            review=reviews.get(r['id'])
            ps=choices(r,review)
            if review and review.get('subparts'):
                body=subpanel(r,review)+body
            elif [x['id'] for x in r['parts']]==['whole']:
                p=ps['whole']
                body=mark(r['id']+'-whole',p['status'])+body
            else:
                for part in reversed(r['parts']):
                    p=ps[part['id']]
                    m=re.match(r'\\item(?:\[[^\]]*\])?',body[part['start']:])
                    if not m:raise ValueError((r['id'],part['id'],'item locator mismatch'))
                    pos=part['start']+m.end()
                    body=body[:pos]+mark(r['id']+'-'+part['id'],p['status'])+body[pos:]
            prefix=text[r['start']:r['body_start']]
            tail='' if r['kind']=='inline_task' else r'\end{'+r['kind']+'}'
            text=text[:r['start']]+prefix+body+tail+text[r['end']:]
        (build/f'chapters/ch{chapter:02d}.tex').write_text(text)
    main=(src/'marked-reader.tex').read_text()
    macro=r'''
\newcommand{\ReviewMark}[2]{\leavevmode\hypertarget{task-#1}{}\ifnum#2=1\textcolor{red!85!black}{\textcircled{\scriptsize\sffamily R}}\hspace{.3em}\else\ifnum#2=2\textcolor{orange!85!black}{\textcircled{\scriptsize ?}}\hspace{.3em}\fi\fi}
'''
    main=main.replace(r'\begin{document}',macro+'\n'+r'\begin{document}')
    main=re.sub(r'\\noindent\\TrainingMark\{A\}.*?\\tableofcontents',
        lambda m:r'\noindent 红圈R：保留主练；橙色问号：待核对。部分保留的题在原题前列出具体小问；点击圈记可查看取舍理由。无标记题不列入本轮主练，原题全部保留。圈记由本次清洗生成。'+ '\n'+r'\tableofcontents',main,flags=re.S)
    for n in range(1,27):
        if n not in chapters:main=main.replace(r'\input{chapters/ch'+f'{n:02d}'+'}', '')
    main=main.replace('个人精选标记版','逐题方法清洗版')
    entry=build/'reader.tex'
    entry.write_text(main)
    return entry


def analysis(build,rows,reviews,chapters):
    analysis_sources(build,rows,reviews,chapters)
    engine=shutil.which('tectonic')
    env=dict(os.environ)
    env['XDG_CACHE_HOME']=str(build.parent/'tex-cache')
    command=[engine,'--untrusted','--keep-logs','reader.tex'] if engine else ['xelatex','-interaction=nonstopmode','-halt-on-error','reader.tex']
    for _ in range(1 if engine else 2):
        result=subprocess.run(command,cwd=build,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (build/'compile-output.txt').write_bytes(result.stdout)
        if result.returncode:
            print(result.stdout.decode(errors='replace')[-4500:]);raise RuntimeError('TeX compilation failed')
    return build/'reader.pdf'


def mark(key,status):
    code=1 if status=='keep' else 2 if status=='uncertain' else 0
    return r'\ReviewMark{'+key+'}{'+str(code)+'} '


def annotate_pdf(path,rows,reviews):
    import fitz
    document=fitz.open(path)
    names=document.resolve_names()
    added=0
    for row in rows:
        review=reviews.get(row['id'])
        selected=[(row['id']+'-'+part,p,part) for part,p in choices(row,review).items()]
        if review and review.get('subparts'):
            selected=[(sub_key(row['id'],p['label']),p,'sub:'+p['label']) for p in review['subparts']]
        for key,p,part in selected:
            if p['status'] not in ['keep','uncertain']:continue
            destination=names.get('task-'+key)
            if not destination:raise ValueError(('missing PDF destination',row['id'],part))
            page=document[destination['page']]
            x,y=destination['to']
            y=page.rect.height-y
            rectangle=fitz.Rect(x,y-10,x+14,y+4)
            annotation=page.add_rect_annot(rectangle)
            annotation.set_border(width=0)
            annotation.set_opacity(0)
            annotation.set_info(title='逐题清洗',content=row['id']+'#'+part+'\n'+('保留主练' if p['status']=='keep' else '待核对')+'：'+p['reason'])
            annotation.update()
            added+=1
    temporary=path.with_name(path.stem+'-annotated.pdf')
    document.save(temporary,garbage=4,deflate=True)
    document.close()
    temporary.replace(path)
    print('PDF_notes',added)


def algebra(rows,reviews):
    output=['# 高等代数｜全量逐题清洗版','',
        '🔴 保留主练；🟠 题面或解法待核对；无标记题不列入本轮主练。原题全部保留。取舍说明可展开，解法纲要另行展开。','']
    for row in rows:
        review=reviews.get(row['id'])
        p=choices(row,review)['whole']
        subs=review.get('subparts',[]) if review else []
        icon='🔴 ' if p['status']=='keep' and not subs else '🟠 ' if p['status']=='uncertain' else ''
        title=re.sub(r'🔴 A |🔵 D |🟠 B |🟣 M ','',row['label'])
        output+=['## '+icon+title+' {#'+row['id']+'}', '']
        if subs:
            names=['🔴 '+x['label'] for x in subs if x['status']=='keep']
            unsure=['🟠 '+x['label'] for x in subs if x['status']=='uncertain']
            output+=['本题具体选择：'+'；'.join(names+unsure)+('。' if names or unsure else '本题各问均不列入主练。'),'']
        body=re.sub(r'(\\begin\{array\})\{([lcr|\s]+)\}',
            lambda m:m[1]+'{'+re.sub(r'\s+','',m[2])+'}',row['text'].strip())
        if row['id']=='LA-01-007':
            # All entries are supplied; repair only OCR grouping and the
            # malformed outer one-cell array in the reading copy.
            formula=r'''$$ \left|\begin{matrix}
a_{11}&a_{12}&\cdots&a_{1n}&x_1\\
a_{21}&a_{22}&\cdots&a_{2n}&x_2\\
\vdots&\vdots&&\vdots&\vdots\\
a_{n1}&a_{n2}&\cdots&a_{nn}&x_n\\
y_1&y_2&\cdots&y_n&z
\end{matrix}\right|=z|A|-\sum_{i=1}^n\sum_{j=1}^n A_{ij}x_i y_j. $$'''
            body=re.sub(r'\$\$.*?\$\$',lambda m:formula,body,count=1,flags=re.S)
        elif row['id'] in ['LA-01-081','LA-01-090']:
            # Missing entries cannot be repaired by a renderer.
            body=re.sub(r'\$\$(.*?)\$\$',lambda m:'原矩阵录入残缺，以下保留原始公式：\n\n```tex\n'+m[1].strip()+'\n```',body,flags=re.S)
        output += [body,'']
        if review:
            reason='；'.join(x.get('label','')+'：'+x['reason'] for x in subs) if subs else p['reason']
            output+=['<details><summary>查看取舍说明</summary>','',
                '<pre class="review-prose">'+html.escape(reason)+'</pre>','','</details>','',
                '<details><summary>需要时查看解法纲要</summary>','',
                '<pre class="review-prose">'+html.escape(review['solution_outline'])+'</pre>','','</details>','']
        else:output+=['尚未完成逐题复核。','']
    md='\n'.join(line.rstrip() for line in '\n'.join(output).splitlines())+'\n'
    f=ROOT/'阅读版/高代_全量清洗原题.md'
    f.write_text(md)
    css='''body{max-width:980px;margin:3rem auto;padding:0 1.3rem;font:17px/1.8 system-ui,serif;color:#243b47;background:#fffdf7}h1,h2{line-height:1.4}h2{margin-top:3rem;border-top:1px solid #d6d9d4;padding-top:1rem}details{margin:.7rem 0;padding:.45rem .8rem;background:#f0f3ef;border-radius:5px}summary{cursor:pointer;color:#45675e}math[display=block]{overflow:auto;padding:.7rem}a{color:#396d7a}'''
    css+='pre.review-prose{white-space:pre-wrap;font:inherit;overflow-wrap:anywhere;margin:.5rem 0}'
    temp=f.parent/'reader-style.html'
    temp.write_text('<style>'+css+'</style>')
    out=f.with_suffix('.html')
    result=subprocess.run(['pandoc',str(f),'-f','markdown+tex_math_dollars+raw_html','-t','html5','--mathml','--standalone','--metadata','title=高等代数全量清洗','--include-in-header',str(temp),'-o',str(out)],capture_output=True,text=True)
    temp.unlink()
    if result.returncode:raise RuntimeError(result.stderr)
    (ROOT/'研究记录/高代渲染提示.txt').write_text('\n'.join(line.rstrip() for line in result.stderr.splitlines())+'\n')
    return f,out


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--sample-chapter',type=int)
    parser.add_argument('--sources-only',action='store_true',help='Write the marked TeX project without compiling or replacing readers.')
    parser.add_argument('--build',type=Path,required=True)
    args=parser.parse_args()
    source,reviews,errors=load()
    if errors:raise ValueError(errors)
    ma=[r for r in source.values() if r['book']=='MA']
    chapters=[args.sample_chapter] if args.sample_chapter else list(range(1,27))
    if args.sources_only:
        print(analysis_sources(args.build,ma,reviews,chapters));return
    pdf=analysis(args.build,ma,reviews,chapters)
    if args.sample_chapter:
        print('sample',pdf);return
    dest=ROOT/'阅读版/数分_全量清洗圈题版.pdf'
    shutil.copy2(pdf,dest)
    annotate_pdf(dest,ma,reviews)
    print(dest)
    print(algebra([r for r in source.values() if r['book']=='LA'],reviews))


if __name__=='__main__':main()
