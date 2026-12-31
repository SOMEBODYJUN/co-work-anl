"""Graph the exact bootstrap distribution using matplotlib. Writes only to an explicit new file."""
from collections import Counter
from itertools import product
from pathlib import Path
from statistics import fmean
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

observations = (2, 3, 6, 9)
counts = Counter(fmean(row) for row in product(observations, repeat=len(observations)))
n = sum(counts.values())
values = sorted(counts)
fig, ax = plt.subplots(figsize=(7.6, 3.9), layout='constrained')
ax.set_axisbelow(True)
ax.grid(axis='y', color='#dbe5e9', lw=.7)
ax.bar(values, [counts[v] / n for v in values], width=.19, color='#237575')
ax.axvline(fmean(observations), color='#b85425', ls='--', label='Observed mean = 5')
ax.set(xlabel='Resampled mean', ylabel='Probability', xticks=range(2, 10))
ax.set_title('Exact bootstrap distribution', loc='left', weight='bold', fontsize=14, pad=14)
ax.text(.99, 1.04, f'{n} ordered resamples', transform=ax.transAxes, ha='right', color='#335564')
ax.spines[['top', 'right']].set_visible(False)
ax.legend(frameon=False)
with Path(sys.argv[1]).open('xb') as stream:
    fig.savefig(stream, dpi=180, format='png')
