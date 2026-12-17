"""Figure 4. Resolve the net change into its two observable components."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":7,"axes.titlesize":7.2,"xtick.labelsize":6.4,"ytick.labelsize":6.4,"pdf.fonttype":42,"axes.spines.top":False,"axes.spines.right":False,"axes.linewidth":.6,"xtick.major.width":.6,"ytick.major.width":.6,"xtick.major.size":2.5,"ytick.major.size":2.5})
    table = Path(__file__).with_name("figure_4_counts.csv")
    counts = {}
    with table.open(encoding="utf-8") as source:
        for row in csv.DictReader(source):
            if row["tolerance_px"] == "6" and row["arm"] in ("A2", "A4"):
                counts[row["model"], row["arm"], int(row["marks_per_mp"])] = (
                    int(row["marks"]), int(row["same"]), int(row["other"]))

    fig, axes = plt.subplots(1, 4, figsize=(7.12, 2.28), sharey=True)
    fig.subplots_adjust(left=.076, bottom=.235, right=.99, top=.78, wspace=.14)
    labels = ("INP-Former", "PatchCore", "EfficientAD-S", "Dinomaly")
    densities = (8, 16, 32, 64)
    for name, ax in zip(labels, axes):
        same, fewer, net = [], [], []
        for density in densities:
            k, s0, d0 = counts[name, "A2", density]
            k1, s1, d1 = counts[name, "A4", density]
            assert k == k1
            same.append(100*(s1-s0)/k)
            fewer.append(100*(d0-d1)/k)
            net.append(100*((s1-d1)-(s0-d0))/k)
        ax.set_axisbelow(True)
        ax.set_ylim(-12,48)
        ax.set_yticks([-10,0,10,20,30,40])
        ax.grid(axis="y", color="#d8dfe5", lw=.45)
        ax.axhline(0, lw=.7, color="#485662")
        ax.set_xticks(range(4), labels=densities)
        ax.set_xlim(-.23, 3.23)
        ax.set_title(name, pad=4, fontweight="bold")
        shared = dict(lw=1.15, ms=4, mew=.8, clip_on=False)
        ax.plot(same, "o--", color="#ad4b19", mfc="white", label="Original-rate change", **shared)
        ax.plot(fewer, "s-.", color="#147767", mfc="white", label="Substitute-rate reduction", **shared)
        ax.plot(net, "D-", color="#173d71", label="Net gain", **shared)
        if name in ("INP-Former","EfficientAD-S"):
            ax.text(2.69, same[-1]+.3, f"{same[-1]:.1f}".replace("-", "\u2212"),
                    ha="right", va="center", color="#903300")
    axes[0].set_ylabel("Change (percentage points)")
    fig.text(.538, .06, "Marks per megapixel on each pass", ha="center", va="center")
    handles, names = axes[0].get_legend_handles_labels()
    fig.legend(handles, names, ncol=3, loc="upper center", bbox_to_anchor=(.536,1.015),
               frameon=False, fontsize=7, handlelength=2.7, columnspacing=2.8)
    out = table.parent / "out"
    out.mkdir(exist_ok=True)
    fig.savefig(out / "fig4_intervention.pdf", bbox_inches="tight", pad_inches=.02)
    plt.close(fig)


if __name__=="__main__":
    main()
