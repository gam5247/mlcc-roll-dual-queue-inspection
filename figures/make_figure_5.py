"""Render Fig. 5 from anonymous strip sums, without inspecting any roll image."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from reproduce_block_rank import figure_data


def draw():
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":7,"axes.titlesize":7.25,
                         "xtick.labelsize":6.5,"ytick.labelsize":7,"pdf.fonttype":42,
                         "axes.spines.top":False,"axes.spines.right":False,"axes.linewidth":.55,
                         "xtick.major.width":.6,"ytick.major.width":.6,"xtick.major.size":2.5,
                         "ytick.major.size":0})
    data = figure_data()
    fn = list(data)
    blue, red, gray = "#133e70", "#b14615", "#4e5966"
    fig, (left, right) = plt.subplots(1,2,figsize=(7.13,2.52),
                                     gridspec_kw=dict(width_ratios=[1.22,1]))
    fig.subplots_adjust(left=.152, right=.994, bottom=.19, top=.80, wspace=.16)
    for ax in (left, right):
        ax.set_ylim(3.51, -.51)
        ax.set_yticks(range(4))
        ax.set_axisbelow(True)
        ax.grid(axis="x", color="#dee3e7", lw=.45)
        ax.spines["left"].set_visible(False)
    left.set_yticklabels(fn)
    left.set_xticks([0, 12.5, 30, 45, 60, 75, 90],labels=["0","12.5","30","45","60","75","90"])
    left.axvline(12.5, color="#758591", ls="--",lw=.7)
    left.set_xlim(0,90)
    left.set_xlabel("Original block ranks first (%)", labelpad=2.7)
    left.set_title("(a)  Second-pass scores at 747 marks", pad=20, weight="bold")
    right.set_title("(b)  Change from cross-column", pad=20, weight="bold")
    right.set_yticklabels([])
    right.set_xlim(-1,63)
    right.set_xticks(range(0,41,10))
    right.spines["bottom"].set_bounds(0,40)
    right.set_xlabel("Change (percentage points)", labelpad=2.7)
    right.xaxis.set_label_coords(.337,-.165)
    right.axvline(0,color=gray,lw=.65)
    right.text(.52,1.062,"Matched minus cross-column, 95% CI",ha="center",
               transform=right.transAxes,fontsize=6.5)
    for j,label in enumerate(fn):
        vals = data[label]
        a,b,d,lo,hi = vals["rank"]
        base = vals["raw"][1]
        left.plot(base,j-.21,"^",color=gray,ms=4.2,mew=.55,mec="white",
                  label="Raw" if label == fn[0] else None)
        left.text(base+2.45,j-.21,f"{base:.1f}",color=gray,ha="left",va="center",fontsize=6.4)
        j += .145
        left.plot([b,a],[j,j],lw=1.1,color="#8996a3",zorder=1)
        left.plot(b,j,"s",color=red,mfc="white",ms=4.4,mew=1.05,
                  label="Cross-column" if label == fn[0] else None)
        left.plot(a,j,"o",color=blue,ms=4.9,mew=.6,mec="white",
                  label="Matched" if label == fn[0] else None)
        for xpos, shift, align, color in ((a,2.45,"left",blue),(b,-2.45,"right",red)):
            left.text(xpos+shift,j,f"{xpos:.1f}",color=color,ha=align,va="center",fontsize=6.55)
        j -= .145
        right.errorbar(d,j, xerr=[[d-lo],[hi-d]],color=blue,fmt="D",lw=1.1,ms=4.25,
                       capsize=2,mec="white",mew=.55)
        right.text(36,j,f"+{d:.1f} [{lo:.1f}, {hi:.1f}]",fontsize=6.5,ha="left",va="center")
    left.legend(loc="lower center",bbox_to_anchor=(.5,1.001),fontsize=6.25,ncol=3,frameon=False,
                handlelength=1,handletextpad=.4,columnspacing=.85,borderpad=0)
    return fig


if __name__=="__main__":
    fig = draw()
    dst=Path(sys.argv[1]) if len(sys.argv)>1 else Path("fig5_block_rank.pdf")
    fig.savefig(dst,pad_inches=.03,bbox_inches="tight")
    plt.close(fig)
