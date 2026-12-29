#!/usr/bin/env python3
"""Check content preservation, original numbering, identity, fonts and build logs."""
from pathlib import Path
import json,re,hashlib
import fitz
BASE=Path(__file__).resolve().parent
lock=json.loads((BASE/'review/content_lock.json').read_text())
patches=json.loads((BASE/'layouts/display_breaks.json').read_text())
canon=(BASE/'content/body.tex').read_text().strip()
assert hashlib.sha256((BASE/'content/body.tex').read_bytes()).hexdigest()==lock['body_sha256']
assert hashlib.sha256((BASE/'content/abstract.tex').read_bytes()).hexdigest()==lock['abstract_sha256']

def math_tokens(s):
    for token in [r'\begin{aligned}',r'\end{aligned}',r'\qquad',r'\quad',r'\,',r'\\','&']:
        s=s.replace(token,'')
    return ''.join(s.split())
for patch in patches:
    assert math_tokens(patch['before'])==math_tokens(patch['after'])

report={'abstract_sha256':lock['abstract_sha256'],'body_sha256':lock['body_sha256'],
        'formula_layouts_with_unchanged_math_tokens':len(patches),'editions':[]}
for venue in ['SIAM','MOR','MP']:
    d=BASE/venue;src=(d/'main.tex').read_text()
    text=r'\section{Introduction}'+src.split(r'\section{Introduction}',1)[1]
    text=text.rsplit(r'\end{document}',1)[0]
    text=text.replace('\\begin{adjustbox}{max width=\\linewidth}\n','').replace('\n\\end{adjustbox}','')
    if venue=='MOR':
        text=text.replace(r'\looseness=1\relax{}','')
        text=text.replace(r'\begin{proof}{Proof.}',r'\begin{proof}')
        text=text.replace(r'\begin{proof}{Proof of Theorem~\ref{thm3.11}.}',r'\begin{proof}[Proof of Theorem~\ref{thm3.11}]')
        text=text.replace(r'\Halmos','')
    if venue=='MP':
        text=text.replace(r'\begin{proof}[of Theorem~\ref{thm3.11}]',r'\begin{proof}[Proof of Theorem~\ref{thm3.11}]')
        text=text.replace(r'\qed\end{proof}',r'\end{proof}')
    for patch in patches:
        assert text.count(patch['after'])==1
        text=text.replace(patch['after'],patch['before'])
    for expr in [r'd_{S,M}(x)^2=\norm{(x-y)+(y-p_x)}_M^2',
                 r'\norm{y-p_x}^2-\lambda\gamma\norm{y-p_x}^2\le\ip{y-p_x+\lambda v}{y-p_x}\le d_S(x)\norm{y-p_x}']:
        text=text.replace('\n\\[\n '+expr+'\n\\]\n',' $'+expr+'$')
    assert text.strip()==canon,venue+': body differs beyond the documented layout operations'
    assert re.findall(r'\\tag\{(\d+)\}',src)==[str(i) for i in range(1,55)]
    assert len(re.findall(r'\\bibitem\{',src))==26
    aux=(d/f'MDPH_{venue}.aux').read_text()
    labels=dict(re.findall(r'^\\newlabel\{([^}]+)\}\{\{([^}]*)\}',aux,re.M))
    differences={key:[value,labels.get(key)] for key,value in lock['labels'].items() if labels.get(key)!=value}
    assert not differences,(venue,differences)
    log=(d/f'MDPH_{venue}.log').read_text(errors='replace')
    errors=[line for line in log.splitlines() if 'undefined' in line.lower() or 'multiply defined' in line.lower() or 'Missing character:' in line or line.startswith('!') or line.startswith('Overfull ') or 'destination with the same identifier' in line]
    assert not errors,(venue,errors)
    for name,sha in lock['figure_sha256'].items():
        assert hashlib.sha256((d/'figures'/name).read_bytes()).hexdigest()==sha
    pdf=BASE/'output'/f'MDPH_{venue}.pdf'
    with fitz.open(pdf) as doc:
        first=''.join(doc[0].get_text().split())
        assert 'YunnanUniversity' in first and 'zhoujiangqijun@gmail.com' in first
        assert doc.metadata['author']=='Jiangqijun Zhou'
        fonts={font[0] for page in doc for font in page.get_fonts(full=True)}
        unembedded=[xref for xref in fonts if not doc.extract_font(xref)[3]]
        assert not unembedded,(venue,unembedded)
        pages=len(doc)
    report['editions'].append({'venue':venue,'pdf':pdf.name,'pages':pages,'sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'body_identical_after_reversing_only_formatting':True,'unchanged_original_reference_numbers':len(lock['labels']),'numbered_equations':54,'bibliography_items':26,'identity_correct':True,'figures_identical':True,'unembedded_fonts':unembedded,'errors':errors})
    print(venue+': preserved content and numbering; '+str(pages)+' pages; author, affiliation, email, figures and fonts checked.')
(BASE/'review/verification.json').write_text(json.dumps(report,indent=2)+'\n')
