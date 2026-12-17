"""Draw Fig. 5 from the released strip totals, for two 747-mark policies and the full cohort."""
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
    fig, (left,right) = plt.subplots(1, 2, figsize=(7.30,3.18),
                                     gridspec_kw={"width_ratios":[1.00,1.36]})
    fig.subplots_adjust(left=.132, right=.994, bottom=.154, top=.788, wspace=.10)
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
    left.set_title("(a)  Original block ranks first",pad=30,weight="bold")
    left.set_xlabel("First-place rate at 747 marks (%)",labelpad=2)
    right.set_yticklabels([])
    right.set_xlim(-3,60)
    right.set_xticks([0,10,20,30])
    right.spines["bottom"].set_bounds(-3,35)
    right.set_title("(b)  Matched minus cross-column",pad=30,weight="bold")
    right.set_xlabel("Difference (pp)",labelpad=2)
    right.xaxis.set_label_coords(.30,-.105)
    right.axvline(0,color=grey,lw=.55,ls="--",zorder=1)
    right.text(48,4.04,"Estimate [95% CI]",fontsize=7.05,ha="center",color="#222222")
    for y in (.5,1.5,2.5):
        for ax in (left,right):
            ax.axhline(y,color="#dce2e9",lw=.45,zorder=0)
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
        series = [("rank","747 marks","o",blue),
                  ("distinct","747 distinct blocks","s",green),
                  ("all_blocks","All 1,536 blocks, one mark each","D","#772b88")]
        for j,(key,label,marker,color) in enumerate(series):
            _,_,d,lo,hi=item[key]
            y=i+.27*(j-1)
            # End caps are independent of the point marker's white border.
            right.hlines(y,lo,hi,color=color,lw=1.05,zorder=2)
            right.vlines([lo,hi],y-.064,y+.064,color=color,lw=.8,zorder=2)
            right.plot(d,y,marker,color=color,ms=4.75,mew=.55,mec="white",
                       label=label if i==0 else None,zorder=3)
            crosses = lo <= 0 <= hi
            if crosses:
                right.text(hi+2.1,y,"CI includes zero",color=color,fontsize=6.8,va="center")
            # Tabular positions keep signed numbers and both limits aligned.
            for x,text in [(42.7,f"{d:+.1f}"),(50.5,f"[{lo:.1f},"),(57.0,f"{hi:.1f}]")]:
                right.text(x,y,text.replace("-","−"),fontsize=7.05,color=color,
                           weight="normal",va="center",ha="right")
    opts = dict(frameon=False,handlelength=1,handletextpad=.4,columnspacing=1.1,
                borderpad=0,fontsize=6.95,loc="lower center")
    left.legend(bbox_to_anchor=(.50,1.032),ncol=3,**opts)
    handles, labels = right.get_legend_handles_labels()
    top = right.legend(handles[:2],labels[:2],bbox_to_anchor=(.5,1.065),ncol=2,**opts)
    right.add_artist(top)
    right.legend(handles[2:],labels[2:],bbox_to_anchor=(.5,.994),**opts)
    return fig


if __name__=="__main__":
    fig=draw()
    dst=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/"out/fig5_block_rank.pdf"
    dst.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(dst,pad_inches=.03,bbox_inches="tight")
    if dst.suffix.lower()==".pdf":
        fig.savefig(dst.with_suffix(".png"),dpi=350,pad_inches=.03,bbox_inches="tight")
    plt.close(fig)
