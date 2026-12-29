"""Rebuild the three manuscript figures offline. All inputs live beside this file.

Render the original vector geometry without fitting, use the recorded per-evaluation
observations, and transplant the original MRI PDF objects without resampling.
All layout dimensions are in PDF points, 72 to the inch. Origin is bottom left.
"""
import csv
import io
import json
from pathlib import Path

import fitz
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.path import Path as MplPath
from matplotlib.patches import PathPatch
from matplotlib.ticker import LogLocator, StrMethodFormatter
import numpy as np
from pypdf import PdfReader, PdfWriter
from pypdf.generic import DictionaryObject, NameObject

HERE = Path(__file__).resolve().parent
INK = '#162D46'
NAVY = '#194876'
MUTED = '#42596B'
TEAL = '#00695F'
RUST = '#B44019'
GOLD = '#A45A00'
GUIDE = '#8A9EAF'
GRID = '#DCE5EA'
STYLE = {
    'font.family': 'STIXGeneral', 'mathtext.fontset': 'stix',
    'font.size': 8, 'text.color': INK, 'axes.labelcolor': INK,
    'axes.edgecolor': MUTED, 'axes.linewidth': .52,
    'xtick.color': MUTED, 'ytick.color': MUTED,
    'xtick.labelsize': 6.9, 'ytick.labelsize': 6.9,
    'figure.facecolor': 'white', 'savefig.facecolor': 'white',
    'pdf.fonttype': 42, 'path.simplify': False, 'lines.scale_dashes': False,
    'lines.solid_capstyle': 'round', 'lines.dash_capstyle': 'butt',
}


def sheet(i):
    box = PdfReader(HERE / 'original' / f'figure{i}.pdf').pages[0].mediabox
    return plt.figure(figsize=(float(box.width)/72, float(box.height)/72))


def at(fig, x, y, w, h):
    W, H = fig.get_size_inches()*72
    return fig.add_axes([x/W, y/H, w/W, h/H])


def label(fig, x, y, text, size=8, color=INK, **opts):
    W, H = fig.get_size_inches()*72
    return fig.text(x/W, y/H, text, size=size, color=color,
                    ha='center', va='center', **opts)


def rule(fig, x1, y1, x2, y2, color=GRID, width=.5):
    W, H = fig.get_size_inches()*72
    fig.add_artist(Line2D([x1/W, x2/W], [y1/H, y2/H], transform=fig.transFigure,
                          lw=width, color=color))


def annotate(ax, point, text, dx, dy, color=INK, size=8, ha='center'):
    ax.annotate(text, point, xytext=(dx, dy), textcoords='offset points',
                va='center', ha=ha, color=color, fontsize=size, zorder=8)


def clean_axes(ax):
    ax.set_axisbelow(True)
    ax.grid(axis='y', linewidth=.4, color=GRID)
    ax.spines[['top', 'right']].set_visible(False)
    ax.tick_params(length=2.2, width=.48, pad=2)
    ax.tick_params(which='minor', length=1.1, width=.35, color=GUIDE)


def pdf_plot(fig):
    stream = io.BytesIO()
    fig.savefig(stream, format='pdf', metadata={'CreationDate': None})
    plt.close(fig)
    return stream.getvalue()


def output(i, data):
    path = HERE / f'figure{i}.pdf'
    path.write_bytes(data)
    with fitz.open(path) as doc:
        doc[0].get_pixmap(dpi=288, alpha=False).save(path.with_suffix('.png'))


# Figure 1. Reuse the original frame, set boundary, projection and profile paths.
def poly(ax, pts, color, width=.9, **kw):
    ax.plot(*np.array(pts).T, color=color, lw=width, **kw)


def mark(ax, point, color, hollow=False, diamond=False):
    ax.plot(*point, marker='D' if diamond else 'o', ms=4.1 if diamond else 4.3,
            mec=color if hollow else 'white', mew=1.05 if hollow else .44,
            mfc='white' if hollow else color, zorder=6, linestyle='none')


def geometry(fig, i, p, center):
    (left, bottom), (right, top) = p['frame'][0], p['frame'][2]
    height = 92
    width = height*(right-left)/(top-bottom)
    ax = at(fig, center-width/2, 119, width, height)
    ax.set(xlim=(left, right), ylim=(bottom, top), xticks=[], yticks=[])
    for spine in ax.spines.values():
        spine.set_edgecolor('#ADBFCC')
        spine.set_linewidth(.42)
        spine.set_zorder(.1)
    title = [r'(a) Affine subspace $(\kappa=\frac{1}{2})$',
             r'(b) Curved boundary $(\kappa(\tau)>0)$',
             r'(c) Cone switching (root branch)'][i]
    label(fig, center, 220.4, title, 8.4, weight='bold')
    shade = '#EBF2F8' if i == 0 else '#DCEAF4'
    if i == 1:  # Original circle, with all eight cubic Bézier segments.
        path = MplPath(np.r_[p['boundary'][0], np.ravel(p['boundary'][1:])].reshape(-1, 2),
                       [MplPath.MOVETO] + [MplPath.CURVE4]*24)
        ax.add_patch(PathPatch(path, ec=NAVY, fc=shade, lw=1.35))
        poly(ax, p['projection_arc'], TEAL, 1.05)
    else:
        ax.fill(*np.array(p['set']).T, color=shade, lw=0)
        poly(ax, p['boundary'], NAVY, 1.35)
    y, py = p['y_py']
    x, px = p['x_px']
    if i == 2:
        guide = p['switch_guide']
        poly(ax, guide, GOLD, .8, ls=(0, (1, 1.7)))
        switch = (guide[0][0], y[1])
        mark(ax, switch, GOLD, diamond=True)
        annotate(ax, switch, r'$\tau_{\mathrm{sw}}$', 4, 8, GOLD, ha='left')
    for pair in (p['y_py'], p['x_px']):
        poly(ax, pair, TEAL, .84, ls=(0, (3, 1.45)))
    a, b = p['ray'][:2]
    ax.annotate('', b, xytext=a,
                arrowprops=dict(arrowstyle='-|>', shrinkA=0, shrinkB=0,
                                mutation_scale=8, color=RUST, lw=1.1))
    for start, end, color in ((y, x, RUST), (py, px, TEAL)):
        mark(ax, start, color, hollow=True)
        mark(ax, end, color)
    annotate(ax, y, r'$y$', -6, 7, RUST, 9)
    annotate(ax, x, r'$x=y+\lambda v$', [5, -1, 7][i], [-4, 8, 9][i],
             RUST, 7.8, ha=['left', 'center', 'center'][i])
    annotate(ax, py, r'$p_y$', [0, -6, -4][i], -8.5, TEAL, 8.3)
    annotate(ax, px, r'$p_x$' if i < 2 else r'$p_x$ (apex)', [0, -3.5, 5][i],
             [-8.5, -9, -8.5][i], TEAL, 8.1, ha='left' if i == 2 else 'center')
    ax.text([.92, .45, .11][i], [.095, .255, .13][i], r'$S$', transform=ax.transAxes,
            color=NAVY, fontsize=9.5, ha='center', va='center')
    if i == 0:
        start, end = p['projection_arrow']
        ax.annotate('', xy=end[-2:], xytext=start,
                    arrowprops=dict(arrowstyle='->', color=TEAL,
                                    lw=.8, shrinkA=0, shrinkB=0, mutation_scale=7))
        annotate(ax, np.mean([py, px], axis=0), r'$p_x\ne p_y$', 0, 8.6, TEAL, 7.2)


def profile(fig, i, p, center):
    ax = at(fig, center-61.5, 23, 123, 81)
    clean_axes(ax)
    # Original linear ranges and tick placements. Recover path vertices with
    # a single affine coordinate change per axis, including out-of-frame points.
    bounds = [(-.7, 1.4, -.25, .95), (-1., 1.4, -.85, .35), (-.45, 1.45, -.85, .55)]
    xl, xr, yb, yt = bounds[i]
    ax.set(xlim=(xl, xr), ylim=(yb, yt))
    ax.set_xticks([[-.5, 0, .5, 1], [-1, -.5, 0, .5, 1], [0, .5, 1]][i])
    ax.set_yticks(np.arange([ -2, -8, -8 ][i], [9, 3, 5][i], 2)/10)
    ax.xaxis.set_major_formatter(StrMethodFormatter('{x:.1f}'))
    ax.yaxis.set_major_formatter(StrMethodFormatter('{x:.1f}'))
    label(fig, center, 5.6, r'$\tau$', 9.3)
    if i == 0:
        ax.set_ylabel(r'$H_{y,v}(\tau)$', fontsize=9, labelpad=-1.6)
    origin, limit = np.array(p['plot'])[[0, 2]]
    def coord(pts):
        return [xl, yb] + (np.array(pts)-origin)/(limit-origin)*[xr-xl, yt-yb]

    zero, lam = coord(p['marks'])
    for pos in [zero, lam]:
        ax.axvline(pos[0], color=GUIDE, ls=(0, (1.4, 1.7)), lw=.64, zorder=1)
    poly(ax, coord(p['profile']), NAVY, 1.32)
    poly(ax, coord(p['secondary']), GOLD, .86 if i < 2 else 1.32,
         ls=(0, (3.2, 1.55)) if i < 2 else '-')
    mark(ax, zero, RUST, hollow=True)
    mark(ax, lam, RUST)
    annotate(ax, zero, r'$0$', 5.6, -6 if i == 0 else 5, MUTED, 7)
    annotate(ax, lam, r'$\lambda$', 6, -9 if i == 0 else 5.5, MUTED, 8.5)
    if i == 0:
        ax.text(.39, .26, r'constant $\kappa=\frac{1}{2}$', color=NAVY,
                size=7.2, transform=ax.transAxes)
    if i == 1:
        ax.text(.10, .215, r'varying $\kappa(\tau)$', color=NAVY,
                size=7.2, transform=ax.transAxes)
    if i == 2:
        switch = coord(p['switch'])
        ax.axvline(switch[0], color=GOLD, ls=(0, (1, 1.7)), lw=.7, zorder=1)
        mark(ax, switch, GOLD, diamond=True)
        annotate(ax, switch, r'$\tau_{\mathrm{sw}}$', 5, 6, GOLD, 8, ha='left')
        ax.text(.055, .475, r'$\kappa=1$', color=NAVY, size=7.5, transform=ax.transAxes)
        ax.text(.686, .107, r'affine $(\kappa=0)$', color=GOLD, size=6.65, ha='center',
                transform=ax.transAxes)


def figure1():
    fig = sheet(1)
    panels = json.loads((HERE / 'data/geometry.json').read_text())
    for i, p in enumerate(panels):
        center = 88.5 + 152.2*i
        geometry(fig, i, p, center)
        profile(fig, i, p, center)
    output(1, pdf_plot(fig))


# Figure 2. The same method always has the same ink, dash pattern and marker.
# Symbols appear on a sparse, staggered subset of true evaluations only.
LABEL = {'dpir':'HQS', 'drs1.6':'DRS 1.6', 'drs2.5':'DRS 2.5', 'aa5':'AA5',
         'cap2':'Cap 2', 'hybrid':'AA5 + MDPH', 'mdph':'MDPH'}
COLORS = {'dpir':'#7248A0', 'drs1.6':'#245A9E', 'drs2.5':RUST, 'aa5':'#926000',
          'cap2':'#566778', 'hybrid':'#A02C6D', 'mdph':TEAL}
DASH = {'cap2':(0, (4, 1.8)), 'aa5':(0, (2, 1.4)), 'hybrid':(0, (4, 1.15, .8, 1.15))}
MARK = {'dpir':'s', 'drs1.6':'^', 'mdph':'o'}
ALPHA = {'mdph', 'hybrid', 'cap2', 'drs1.6', 'drs2.5'}


def load_runs():
    sets = [{}, {}]
    with (HERE / 'data/trajectories.csv').open() as f:
        for row in csv.DictReader(f):
            j = 0 if row['tag'] == 'motion10' else 1
            record = sets[j].setdefault(row['method'], [])
            record.append([float(row[k]) if row[k] else np.nan
                           for k in ['nfe', 'alpha', 'residual', 'psnr']])
    return [{k: np.array(v).T for k, v in run.items()} for run in sets]


def stroke(m):
    return dict(lw=1.22 if m == 'mdph' else .88, color=COLORS[m],
                ls=DASH.get(m, '-'), marker=MARK.get(m, None),
                ms=2.65 if m == 'mdph' else 2.9, mew=.70,
                mec=COLORS[m], mfc=COLORS[m] if m == 'mdph' else 'white')


def figure2():
    fig = sheet(2)
    runs = load_runs()
    for j, run in enumerate(runs):
        y = [171, 22][j]  # axes bottom
        axes = [at(fig, 18.5+159*i, y, 128.5, 87) for i in range(3)]
        handles = [Line2D([], [], **stroke(m), label=LABEL[m]) for m in LABEL if m in run]
        fig.legend(handles=handles, loc='center', frameon=False, ncol=len(handles),
                   fontsize=7.4, handlelength=2.5, handletextpad=.55, columnspacing=1.95,
                   bbox_to_anchor=(.508, (y+116)/(fig.get_size_inches()[1]*72)))
        rule(fig, 4, y+108, 464, y+108, color='#B6C8D1', width=.5)
        for i, (ax, name) in enumerate(zip(axes, (
                r'Proposal $\alpha$', r'Residual norm $\Vert u-w\Vert$', 'PSNR / dB'))):
            clean_axes(ax)
            ax.set_title(name, loc='left', pad=4, weight='bold', size=8.4)
            ax.set_xlabel('Network evaluations', size=7.5, labelpad=1.6)
            ax.margins(x=.05, y=.05)
            if j == 1:
                ax.set_xticks(np.arange(2.5, 16, 2.5))
                ax.xaxis.set_major_formatter(StrMethodFormatter('{x:.1f}'))
            else:
                ax.set_xticks(np.arange(0, 51, 10))
            if i == 0:
                ax.axhline(2, color=INK, lw=.85, ls=(0, (.7, 1.4)), dash_capstyle='round')
                ax.set_yticks(np.arange(16, 29 if j == 0 else 25, 2)/10)
                ax.yaxis.set_major_formatter(StrMethodFormatter('{x:.1f}'))
            elif i == 1:
                ax.set_yscale('log')
                ax.yaxis.set_major_locator(LogLocator(base=10))
            else:
                if j == 0:
                    ax.set_yticks(np.arange(7.5, 25.1, 2.5))
                    ax.yaxis.set_major_formatter(StrMethodFormatter('{x:.1f}'))
                else:
                    ax.set_yticks(np.arange(24, 30))
            for m in sorted(run, key=lambda k: k == 'mdph'):
                if (i == 0 and m not in ALPHA) or (i == 1 and m == 'dpir'):
                    continue
                ticks, values = run[m][[0, i+1]]
                assert np.all(np.isfinite(values))
                phase = [{'dpir':3, 'drs1.6':6, 'mdph':9},
                         {'dpir':1, 'drs1.6':2, 'mdph':3}][j]
                between = 12 if j == 0 else 5
                ax.plot(ticks, values, drawstyle='steps-post' if i == 0 else 'default',
                        markevery=(phase.get(m, 0), between), **stroke(m))
    output(2, pdf_plot(fig))


# Figure 3. Compose the text layer first. Reuse the original compressed image
# objects and their palettes directly, even for the horizontal scale bar.
def figure3():
    fig = sheet(3)
    W, H = fig.get_size_inches()*72
    gap, margin = 3.1, 1.6
    side = (W-2*margin-5*gap)/6
    bottom = 11.6
    top = bottom+gap+side
    objects = {}
    cols = ['reference', 'initial', 'dpir', 'drs1.6', 'drs2.5', 'mdph']
    scores = ['', '26.09 dB', '29.11 dB', '29.12 dB', '28.63 dB', '29.30 dB']
    for j, method in enumerate(cols):
        x = margin+(side+gap)*j
        center = x+side/2
        ink = COLORS.get(method, INK)
        label(fig, center, H-6.7, LABEL.get(method, method.title()), 8.45, ink,
              weight='bold')
        objects[j+1] = (x, top, side, side)
        if j:
            objects[j+7] = (x, bottom, side, side)
            label(fig, center, 4.7, scores[j], 8.15, ink, weight='bold')
        else:
            label(fig, center, bottom+side*.795, 'Absolute error', 8, weight='bold')
            w = side*.825
            x0, x1 = center-w/2, center+w/2
            bar = bottom+side*.49
            objects[7] = (x0, bar, w, w*50/330)
            for xk, text in zip([x0, center, x1], ['0', '.1', '≥.2']):
                rule(fig, xk, bar-2.2, xk, bar, MUTED)
                label(fig, xk, bar-6.85, text, 7.3)
            label(fig, center, bottom+side*.132, 'Same scale in every panel', 6.55, MUTED)
    original = PdfReader(HERE / 'original/figure3.pdf').pages[0]
    images = original['/Resources']['/XObject']['/Panel0']['/Resources']['/XObject']
    writer = PdfWriter()
    page = writer.add_page(PdfReader(io.BytesIO(pdf_plot(fig))).pages[0])
    res = page['/Resources'].setdefault(NameObject('/XObject'), DictionaryObject()).get_object()
    commands = []
    for idx, (x, y, w, h) in sorted(objects.items()):
        key = NameObject(f'/I{idx}')
        res[key] = images[key].indirect_reference.clone(writer)
        commands.append(f'q {w:.8f} 0 0 {h:.8f} {x:.8f} {y:.8f} cm {key} Do Q\n')
    stream = page.get_contents()
    stream.set_data(stream.get_data()+''.join(commands).encode())
    page.replace_contents(stream)
    page.compress_content_streams()
    result = io.BytesIO()
    writer.write(result)
    output(3, result.getvalue())


if __name__ == '__main__':
    with mpl.rc_context(STYLE):
        figure1()
        figure2()
        figure3()
