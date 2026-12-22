"""Plot the numerical reconstruction arrays and independent view errors."""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from matplotlib.font_manager import fontManager

ROOT = Path(__file__).resolve().parent
available = {f.name for f in fontManager.ttflist}
cjk = next((f for f in ("Noto Sans CJK SC","Noto Sans CJK JP","Microsoft YaHei","PingFang SC")
            if f in available), "sans-serif")
plt.rcParams.update({"font.family": cjk, "axes.unicode_minus": False})


def figure(cases, output, directory):
    paper,ink,accent="#fbfaf6","#142e40","#007d76"
    muted="#496477"
    fig=plt.figure(figsize=(14.6,2.28*len(cases)+2.6),facecolor=paper)
    h=fig.get_figheight()
    fig.text(.045,1-.48/h,"90° 扇束 CT  ·  三件打孔圆盘的实测对照",
             fontsize=22,weight="bold",color=ink)
    fig.text(.045,1-.80/h,"31 个输入角度  /  冻结灰度 DRUNet  /  每种方法调用 8 次  /  右图用未输入的 13 个角度检验投影误差",
             fontsize=12,color=muted)
    labels={"initial":"圆盘初值","drs1.8":"固定 1.8","cap2":"自适应上限 2",
            "adaptive":"自适应上限 2.8","reference":"全角度 FBP 参考"}
    colors={"drs1.8":"#c76832","cap2":"#536b94","adaptive":accent}
    gs=fig.add_gridspec(len(cases),6,left=.046,right=.976,top=1-1.36/h,bottom=.94/h,
                        wspace=.10,hspace=.31,width_ratios=[1,1,1,1,1,1.8])
    for i,case in enumerate(cases):
        with open(directory/f"{case}.csv") as f:
            data=list(csv.DictReader(f))
        with np.load(directory/f"{case}.npz") as image:
            for col,(key,title) in enumerate(labels.items()):
                ax=fig.add_subplot(gs[i,col])
                ax.imshow(image[key],vmin=0,vmax=1,cmap="gray",interpolation="nearest")
                ax.set_xticks([])
                ax.set_yticks([])
                for spine in ax.spines.values():
                    spine.set_visible(False)
                if col==0:
                    ax.set_ylabel(case.upper(),color=ink,rotation=0,labelpad=16,
                                  weight="bold",fontsize=11)
                if i==0:
                    ax.set_title(title,color=colors.get(key,ink),fontsize=12,weight="bold",pad=9)
                if key!="reference":
                    db = -10*np.log10(np.mean((image[key].clip(0,1)-image["reference"])**2))
                    ax.set_xlabel(f"{db:.2f} dB",color=colors.get(key,ink),fontsize=11)
            ax=fig.add_subplot(gs[i,-1])
            box=ax.get_position()
            ax.set_position((box.x0+.049,box.y0,box.width-.052,box.height))
            ax.set_facecolor(paper)
            for method,c in colors.items():
                vals=[float(r["held_rel"]) for r in data if r["method"]==method]
                ax.plot(np.arange(1,9),vals,color=c,lw=1.8,marker="o",markersize=3.3,
                        linestyle="--" if method=="cap2" else "-")
            if i==0:
                ax.set_title("保留角度相对误差 ↓",color=ink,fontsize=12,weight="bold",pad=9)
            ax.set_xticks([1,2,3,4,5,6,7,8])
            ax.grid(axis="y",color="#dde5e3")
            ax.tick_params(colors=muted,labelsize=9,length=0,pad=6)
            for spine in ax.spines.values():
                spine.set_visible(False)
            ax.yaxis.set_major_formatter(PercentFormatter(xmax=1,decimals=1))
            ax.set_xlabel("网络调用次数",color=muted,fontsize=10)
    fig.text(.046,.36/h,"图下注明相对于全角度 FBP 的峰值信噪比。全角度重建也含误差。  ·  Meaney 等，HTC 2022，10.5281/zenodo.8037380，CC BY 4.0，已降采样并重建。",fontsize=10,color=muted)
    fig.savefig(output,dpi=160)
    plt.close(fig)


if __name__=="__main__":
    figure(["01a","01b","01c"],ROOT/"comparison.png",ROOT/"results")
