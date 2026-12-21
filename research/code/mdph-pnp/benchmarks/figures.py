"""Publication figures. Numerical charts use measured trajectories, never interpolated endpoints."""
from pathlib import Path
import argparse
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from .analyze import LABEL, rows, valid

ink='#132f44'
muted='#53697b'
teal='#00796d'
RED='#cb5139'
colors={'mdph':teal,'drs1.6':'#405ca2','drs2.5':RED,'aa5':'#ab6b14',
        'dpir':'#7d5bb5','cap2':'#788692','hybrid':'#ac2473'}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,
                     'axes.edgecolor':'#c8d5dc','axes.labelcolor':muted,'text.color':ink,
                     'xtick.color':muted,'ytick.color':muted,'axes.spines.top':False,
                     'axes.spines.right':False,'savefig.facecolor':'white'})


def save(fig,out,key):
    for ext in ('.pdf','.png'):
        fig.savefig(out/(key+ext),dpi=185,metadata={"CreationDate": None} if ext==".pdf" else None,bbox_inches='tight',pad_inches=.14)
    plt.close(fig)


def panel(src,out,tag,title,k,extra=None):
    paths=[tag]+([extra] if extra else [])
    imgs={}
    for stem in paths:
        with np.load(src/(stem+'.npz'),allow_pickle=False) as npz:
            imgs.update({key:npz[key] for key in npz})
    fig,axes=plt.subplots(2,6,figsize=(13,5.6))
    fig.subplots_adjust(left=.012,right=.99,top=.835,bottom=.08,hspace=.05,wspace=.028)
    fig.text(.014,.95,title,weight='bold',size=16)
    fig.text(.014,.9,f'Index 02    /    {k} evaluations    /    {len(imgs["initial"])} × {len(imgs["initial"])}    /    grayscale [0, 1]',color=muted)
    for j,m in enumerate(['reference','initial','dpir','drs1.6','drs2.5' if 'drs2.5_'+str(k) in imgs else 'aa5','mdph']):
        top,bot=axes[:,j]
        key=m if j<2 else f'{m}_{k}'
        if m=='dpir' and f'dpir@{k}_{k}' in imgs:
            key=f'dpir@{k}_{k}'
        im=np.clip(imgs[key],0,1)
        top.imshow(im,cmap='gray',vmin=0,vmax=1,interpolation='nearest')
        top.set_title(LABEL.get(m,m.title()),color=colors.get(m,ink),weight='bold',size=11)
        for ax in (top,bot):
            ax.set_axis_off()
        if j==0:
            bot.text(.02,.71,'Absolute error',weight='bold',transform=bot.transAxes)
            inset=bot.inset_axes([.03,.47,.86,.13])
            inset.imshow(np.linspace(0,.2,200)[None,:],cmap='magma',aspect='auto',extent=(0,.2,0,1))
            inset.set_yticks([])
            inset.set_xticks([0,.1,.2],['0','.1','≥.2'])
            bot.text(.02,.17,'Same scale in every panel',fontsize=8,color=muted,transform=bot.transAxes)
            continue
        err=np.abs(im-imgs['reference'])
        bot.imshow(err,cmap='magma',vmin=0,vmax=.2,interpolation='nearest')
        bot.text(.5,-.1,f'{-10*np.log10(np.mean(err**2)):.2f} dB',ha='center',
                 weight='bold',color=colors.get(m,muted),transform=bot.transAxes)
    save(fig,out,tag)


def plot_runs(tag,rr):
    rr=[r for r in rr if r['method'] in colors and r['index']==2]
    fig,axs=plt.subplots(1,3,figsize=(13,3.9))
    fig.subplots_adjust(left=.057,right=.978,top=.75,bottom=.16,wspace=.26)
    for ax,label in zip(axs,('Proposal  α','Residual norm  ‖u − w‖','PSNR  /  dB')):
        ax.set_title(label,loc='left',fontsize=11,fontweight='bold')
        ax.set_xlabel('Network evaluations')
        ax.grid(axis='y',color='#e2eaed')
    axs[0].axhline(2,ls=':',color=ink)
    axs[1].set_yscale('log')
    handles=[]
    for r in sorted(rr,key=lambda r: r['method']=='mdph'):
        m=r['method']
        opts=dict(color=colors[m],lw=2.2 if m=='mdph' else 1.35,alpha=.96,
                  linestyle='--' if m in ('cap2','aa5') else '-')
        hist=r['history']
        if m in ('mdph','hybrid','cap2','drs1.6','drs2.5'):
            axs[0].step([s['nfe'] for s in hist],[s['alpha'] for s in hist],where='post',**opts)
        if m!='dpir':
            axs[1].plot([s['nfe'] for s in hist],[s['residual'] for s in hist],**opts)
        line,=axs[2].plot([s['nfe'] for s in valid(r)],[s['psnr'] for s in valid(r)],label=LABEL[m],**opts)
        handles.append(line)
        for s in hist:
            if s['rejected']:
                axs[1].scatter(s['nfe'],s['residual'],s=30,c=colors[m],marker='x',zorder=9)
    fig.text(.055,.927,f'{tag}   /   {rr[0]["prior"]}   /   index 02',weight='bold',size=13)
    fig.legend(handles=handles,loc='upper right',bbox_to_anchor=(.99,.995),frameon=False,ncol=7,fontsize=9,columnspacing=1.2)
    return fig


def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--cache',type=Path,default=Path('.cache'))
    a.add_argument('--root',type=Path,default=Path('results'))
    a.add_argument('--out',type=Path,default=Path('figures'))
    a.add_argument('--charts-only',action='store_true')
    args=a.parse_args()
    out=args.out
    out.mkdir(exist_ok=True,parents=True)
    if not args.charts_only:
        for row in [
          ('brain4','IXI   /   Cartesian MRI, 4×',16,'paired4'),
          ('brain8','IXI   /   Cartesian MRI, 8×',16,'paired8'),
          ('clinical30','LoDoPaB-CT   /   30 simulated projections',16),
          ('photo256','Set12   /   motion deblurring',16),
          ('blur','Set12   /   Gaussian deblurring',50),
          ('sr2','Set12   /   2× super-resolution',50),
          ('natural','Set12   /   DRUNet',16)]:
            panel(args.cache/'gallery',out,*row)
    with PdfPages(out/'trajectories.pdf', metadata={'CreationDate':None}) as pdf:
        for file in sorted((args.root/'runs').glob('*/raw.jsonl')):
            tag=file.parent.name
            if tag in ('paired4','paired8','ab4','ab8'):
                continue
            rr=rows(file)
            if tag in ('brain4','brain8'):
                for suffix in ('paired','ab'):
                    rr+=rows(file.parents[1]/(suffix+tag[-1])/'raw.jsonl')
            fig=plot_runs(tag,rr)
            pdf.savefig(fig,bbox_inches='tight')
            if tag in ('motion10','clinical30','srstress','brain4','brain8','transfer','ddpm','photo256'):
                save(fig,out,tag+'-trace')
            else:
                plt.close(fig)


if __name__=='__main__':
    main()
