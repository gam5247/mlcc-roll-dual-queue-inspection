"""Draw Fig. 5 from the released strip totals, including the one-mark-per-block check."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from reproduce_block_rank import figure_data


def draw():
    plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":7.1, "axes.titlesize":7.7,
                         "xtick.labelsize":6.8, "ytick.labelsize":7.25, "pdf.fonttype":42,
                         "axes.spines.top":False, "axes.spines.right":False, "axes.linewidth":.55,
                         "xtick.major.width":.6, "ytick.major.width":.6,
                         "xtick.major.size":2.5, "ytick.major.size":0})
    data = figure_data()
    models = list(data)
    blue, rust, green, grey = "#123f73", "#a44116", "#007961", "#465662"
    fig, (left,right) = plt.subplots(1, 2, figsize=(7.30,2.68),
                                     gridspec_kw={"width_ratios":[1.02,1.25]})
    fig.subplots_adjust(left=.143, right=.994, bottom=.18, top=.795, wspace=.13)
    for ax in (left,right):
        ax.set_ylim(3.49,-.51)
        ax.set_yticks(range(len(models)))
        ax.set_axisbelow(True)
        ax.grid(axis="x",color="#dce2e9",lw=.45)
        ax.spines["left"].set_visible(False)
    left.set_yticklabels(models)
    left.set_xticks([0,12.5,30,45,60,75,90],labels=["0","12.5","30","45","60","75","90"])
    left.axvline(12.5,color="#53677c",ls="--",lw=.72)
    left.set_xlim(0,90)
    left.set_title("(a)  Original block ranks first",pad=20,weight="bold")
    left.set_xlabel("First-place rate at 747 marks (%)",labelpad=2)
    right.set_yticklabels([])
    right.set_xlim(-1,68)
    right.set_xticks([0,10,20,30])
    right.spines["bottom"].set_bounds(0,35)
    right.set_title("(b)  Matched minus cross-column",pad=20,weight="bold")
    right.set_xlabel("Difference (pp)",labelpad=2)
    right.xaxis.set_label_coords(.26,-.164)
    right.axvline(0,color=grey,lw=.6)
    right.text(37,3.97,"Estimate [95% CI]",fontsize=6.6,ha="left",color="#222222")
    for i, name in enumerate(models):
        item=data[name]
        m,c,d,lo,hi=item["rank"]
        raw=item["raw"][1]
        left.plot([c,m],[i+.085,i+.085],color="#8995a1",lw=1,zorder=1)
        for j,(x,y,name,color,marker) in enumerate([
                (raw,i-.20,"Raw",grey,"^"),(c,i+.085,"Cross-column",rust,"s"),
                (m,i+.085,"Matched",blue,"o")]):
            left.plot(x,y,marker,ms=4.8,mew=.8,mec="white" if j!=1 else color,
                      mfc="white" if j==1 else color,color=color,label=name if i==0 else None)
            left.text(x+(-2.5 if j==1 else 2.45),y,f"{x:.1f}",fontsize=6.6,color=color,
                      ha="right" if j==1 else "left",va="center")
        for j,(key,name,marker,color) in enumerate([("rank","All marks","o",blue),
                                                    ("distinct","One per block","s",green)]):
            _,_,d,lo,hi=item[key]
            y=i-.153+.306*j
            right.errorbar(d,y,xerr=np.array([[d-lo],[hi-d]]),fmt=marker,color=color,
                           elinewidth=1.05,ms=4.3,mew=.65,mec="white",capsize=0,
                           label=name if i==0 else None)
            right.text(37,y,f"+{d:.1f} [{lo:.1f}, {hi:.1f}]",fontsize=6.65,color=color,
                       va="center",ha="left")
    for ax,n in ((left,3),(right,2)):
        ax.legend(loc="lower center",bbox_to_anchor=(.505,1.001),fontsize=6.55,ncol=n,
                  frameon=False,handlelength=1,handletextpad=.35,columnspacing=.82,borderpad=0)
    return fig


if __name__=="__main__":
    fig=draw()
    dst=Path(sys.argv[1]) if len(sys.argv)>1 else Path("fig5_block_rank.pdf")
    fig.savefig(dst,pad_inches=.03,bbox_inches="tight")
    plt.close(fig)
