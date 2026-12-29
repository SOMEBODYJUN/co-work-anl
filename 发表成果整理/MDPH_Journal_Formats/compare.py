#!/usr/bin/env python3
"""Collect each edition's title and the same core lemma into a six-page PDF."""
from pathlib import Path
import re
import fitz
BASE=Path(__file__).resolve().parent
out=fitz.open();toc=[]
for venue in ['MOR','SIAM','MP']:
    aux=(BASE/venue/f'MDPH_{venue}.aux').read_text()
    m=re.search(r'\\newlabel\{thm3\.9\}\{\{[^}]*\}\{(\d+)\}',aux)
    assert m,venue
    with fitz.open(BASE/'output'/f'MDPH_{venue}.pdf') as source:
        first=len(out)+1
        toc.extend([[1,venue+' format',first],[2,'Title and author information',first],[2,'Lemma 3.9',first+1]])
        for page in [0,int(m[1])-1]:out.insert_pdf(source,from_page=page,to_page=page)
out.set_toc(toc)
out.set_metadata({'title':'MDPH Journal Format Comparison: MOR, SIAM, Mathematical Programming','author':'Jiangqijun Zhou','subject':'Title pages and Lemma 3.9; mathematical content unchanged'})
out.save(BASE/'output/MDPH_Format_Comparison.pdf',garbage=4,deflate=True)
print('Six-page format comparison PDF created.')
