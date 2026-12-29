#!/usr/bin/env python3
"""Create three self-contained journal inputs from the same frozen text."""
from pathlib import Path
import re,json
BASE=Path(__file__).resolve().parent
meta=json.loads((BASE/'content/metadata.json').read_text())
abstract=(BASE/'content/abstract.tex').read_text().strip()
body=(BASE/'content/body.tex').read_text()
common=(BASE/'layouts/common.tex').read_text()

def format_body(text,venue):
    for patch in json.loads((BASE/'layouts/display_breaks.json').read_text()):
        assert text.count(patch['before'])==1
        text=text.replace(patch['before'],patch['after'])
    # Move the two widest inline identities to display math without changing tokens.
    for expr in [r'd_{S,M}(x)^2=\norm{(x-y)+(y-p_x)}_M^2',
                 r'\norm{y-p_x}^2-\lambda\gamma\norm{y-p_x}^2\le\ip{y-p_x+\lambda v}{y-p_x}\le d_S(x)\norm{y-p_x}']:
        assert text.count('$'+expr+'$')==1
        text=text.replace('$'+expr+'$', '\n\\[\n '+expr+'\n\\]\n')
    # Limit only oversized tables; no data, text, formulas or labels are removed.
    text=re.sub(r'(\\begin\{tabular\}.*?\\end\{tabular\})',
                lambda m:'\\begin{adjustbox}{max width=\\linewidth}\n'+m[0]+'\n\\end{adjustbox}',text,flags=re.S)
    if venue=='MOR':
        text=text.replace('Finally, we clarify the precise boundary',r'\looseness=1\relax{}Finally, we clarify the precise boundary')
        text=re.sub(r'\\begin\{proof\}\[([^\n]*?)\]',r'\\begin{proof}{\1.}',text)
        text=text.replace(r'\begin{proof}'+'\n',r'\begin{proof}{Proof.}'+'\n')
        text=text.replace(r'\end{proof}',r'\Halmos\end{proof}')
    if venue=='MP':
        text=text.replace(r'\begin{proof}[Proof of Theorem~\ref{thm3.11}]',r'\begin{proof}[of Theorem~\ref{thm3.11}]')
        text=text.replace(r'\end{proof}',r'\qed\end{proof}')
    return text

for venue in ['SIAM','MOR','MP']:
    preamble=(BASE/'layouts'/f'{venue.lower()}.tex').read_text()+common
    keywords=meta['keywords'].rstrip('.')
    msc=meta['msc'].rstrip('.')
    if venue=='MOR':
        front='\\ABSTRACT{'+abstract+'}\n\\KEYWORDS{'+keywords+'}\n\\MSCCLASS{'+msc+'}\n\\maketitle\n'
    elif venue=='SIAM':
        front='\\maketitle\n\\begin{abstract}\n'+abstract+'\n\\end{abstract}\n\\begin{keywords}'+keywords+'\\end{keywords}\n\\begin{MSCcodes}'+msc+'\\end{MSCcodes}\n'
    else:
        front='\\maketitle\n\\begin{abstract}\n'+abstract+'\n\\keywords{'+keywords.replace(', ',r' \and ')+'}\n\\subclass{'+msc.replace(', ',r' \and ')+'}\n\\end{abstract}\n'
    output='% Author-approved journal-format comparison edition.\n'+preamble+'\n\\begin{document}\n'+front+format_body(body,venue)+'\n\\end{document}\n'
    (BASE/venue/'main.tex').write_text('\n'.join(line.rstrip() for line in output.rstrip().splitlines())+'\n')
    print(venue+'/main.tex')
