"""Display selected math fragments without the Obsidian callout markers."""
from pathlib import Path
import re,matplotlib.pyplot as plt
s=Path("study-notes.md").read_text()
blocks=[b.replace("> ","").strip().replace("\n"," ") for b in re.findall(r"\$\$(.*?)\$\$",s,re.S)]
fig=plt.figure(figsize=(9,6))
for k,i in enumerate([1,4,8,12,14,21,24]):
 fig.text(.03,.9-k*.137,"$"+blocks[i]+"$",fontsize=18,color='black' if i==1 else '#1758a3')
fig.savefig("math-sample.png",dpi=120)
