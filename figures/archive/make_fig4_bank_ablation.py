"""Fig. 4: reference-bank ablation on the 85 human-confirmed wall defects at 32 marks/MP (Section VI-B, single column).

(a) Gaussian jitter added to the subpixel alignment of the repeat bank; (b) the bank taken from the k-th
nearest other sensor-column group instead of the same columns. D (blue circles), D+INP (navy triangles),
INP alone (green dashed).
"""
import numpy as np

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figstyle as fs  # noqa: E402

fs.setup()
plt = fs.plt
d = fs.data()["fig4_bank_ablation"]
W = d["wall_den"]

fig, axes = plt.subplots(1, 2, figsize=(3.45, 2.1), sharey=True, gridspec_kw=dict(wspace=0.10, left=0.15, right=0.99,
                                                                                   top=0.83, bottom=0.21))
cD, mD, _, _ = fs.STYLE["D"]
cDI, mDI, _, _ = fs.STYLE["D+INP"]
cI = fs.STYLE["INP"][0]

ax = axes[0]
s = np.array(d["jitter_sigma"])
ax.plot(s, d["jitter_DI"], "-", color=cDI, lw=1.0, marker=mDI, ms=3.6, mec="white", mew=0.3, label="D+INP")
ax.plot(s, d["jitter_D"], "-", color=cD, lw=1.0, marker=mD, ms=3.2, mec="white", mew=0.3, label="D")
ax.axhline(d["INP_alone"], color=cI, lw=0.9, ls="--", label="INP alone")
ax.set_xlabel("Reference jitter $\\sigma$ (px)")
ax.set_ylabel(f"Wall defects hit (of {W}), r = 0")
ax.set_ylim(0, 87)
ax.set_yticks([0, 20, 40, 60, 80])
ax.set_xlim(-0.05, 1.05)
ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
ax.set_xticklabels(["0", ".25", ".5", ".75", "1"])
ax.set_title("(a) Alignment jitter", loc="left", pad=2)

ax = axes[1]
k = np.arange(len(d["col_k"]))
ax.plot(k, d["col_DI"], "-", color=cDI, lw=1.0, marker=mDI, ms=3.6, mec="white", mew=0.3)
ax.plot(k, d["col_D"], "-", color=cD, lw=1.0, marker=mD, ms=3.2, mec="white", mew=0.3)
ax.axhline(d["INP_alone"], color=cI, lw=0.9, ls="--")
ax.set_xticks(k)
ax.set_xticklabels(["same", "1", "2", "4", "8", "16"])
ax.set_xlim(-0.35, len(k) - 0.65)
ax.set_xlabel("Reference column rank $k$")
ax.tick_params(axis="y", left=True, labelleft=False)
ax.set_title("(b) Column distance", loc="left", pad=2)

h, l = axes[0].get_legend_handles_labels()
fig.legend(h, l, loc="upper center", bbox_to_anchor=(0.57, 1.0), ncol=3, frameon=False, fontsize=6.2,
           handlelength=2.0, columnspacing=1.2, borderaxespad=0.1)
fs.save(fig, "fig4_bank_ablation")

