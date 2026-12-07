"""Fig. 6: label-free qualification on the scan's own overlaps (Section VI-D, two panels).

(a) Q1: maximum-cardinality one-to-one re-fire within 6 px on the same block and on a different block of the
same strip and column after one revolution, physically disjoint repeat donors, 707 matched pairs, 32 marks/MP,
matched deployment merge (pooled r = 8 suppression) for every method. Diamonds: Delta R = same - wrong with
95% paired-block intervals (the only intervals available at r = 8). Hollow triangles: wrong-object rate of the
eight learned configurations after subtraction of the six-repeat median and recalibration on 760 guarded Q1 blocks.
(b) Q2: sharp/soft column-quintile mark-density ratios at 32 marks/MP on exact-coordinate lists (r = 0).
Filled circles represent 3,257 pooled keys and open circles represent 1,000 random blocks. The colors follow
Figs. 4-5. Tables S4 and S8 report the counts.
"""
import numpy as np
from matplotlib.lines import Line2D

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figstyle as fs  # noqa: E402

fs.setup()
plt = fs.plt
d = fs.data()["fig6_qualification"]
N = fs.name
ORDER = ["D", "LF", "D||LF", "D+INP", "D+INP||LF", "D+Di||LF", "INP", "P", "E", "Di", "INP+E", "P+Di", "E+Di",
         "INP+E||P+Di"]
NREF = 6

fig, axes = plt.subplots(1, 2, figsize=(7.16, 2.58), gridspec_kw=dict(wspace=0.30, width_ratios=[1.45, 1.0], left=0.065,
                                                                      right=0.99, top=0.74, bottom=0.22))
# ---------------------------------------------------------------- (a)
ax = axes[0]
m = ORDER
xx = np.arange(len(m)) + np.array([0] * NREF + [0.6] * (len(m) - NREF))
same = np.array([d["q1_same"][k][2] for k in m])
wr = np.array([d["q1_wrong"][k][2] for k in m])
dr = np.array([d["q1_corrected"][k] for k in m])
ax.bar(xx - 0.2, same, 0.4, color="#9cbbe0", label="same block")
ax.bar(xx + 0.2, wr, 0.4, color="#c44e52", label="different, standard cut")
guarded = np.array([d["q1_e1_undiff_wrong_pct"][k] for k in m[NREF:]])
ax.plot(xx[NREF:] + 0.2, guarded, marker="_", ls="none", color="black", ms=4.4, mew=0.9,
        zorder=7, label="different, guarded cut")
e1 = np.array([d["q1_e1_diff"][k][3] for k in m[NREF:]])
ax.plot(xx[NREF:] + 0.2, e1, "v", ms=3.2, mfc="white", mec="#8c1c25", mew=0.8, ls="none", zorder=6,
        clip_on=False, label="different, differenced")
ax.errorbar(xx, dr[:, 0], yerr=np.vstack([dr[:, 0] - dr[:, 1], dr[:, 2] - dr[:, 0]]), fmt="D", ms=2.8, color="#111111",
            mec="white", mew=0.3, ecolor="#111111", elinewidth=0.6, capsize=1.3, capthick=0.6, zorder=5,
            label="\u0394R = same \u2212 different (95%)")
ax.set_xticks(xx)
ax.set_xticklabels([N(k) for k in m], rotation=40, ha="right", fontsize=6.0, rotation_mode="anchor")
ax.set_ylabel("Marks re-fired after\none revolution (%)", linespacing=1.1)
ax.set_ylim(0, 102)
ax.set_xlim(xx[0] - 0.55, xx[-1] + 0.55)
lo_ref, hi_ref = wr[:NREF].min(), wr[:NREF].max()
lo_l, hi_l = wr[NREF:].min(), wr[NREF:].max()
lo_e, hi_e = e1.min(), e1.max()
cx_ref, cx_l = xx[:NREF].mean(), xx[NREF:].mean()
ax.text(cx_ref, 97, "same-column queues", ha="center", fontsize=6.2, color="#1f5fa8")
ax.text(cx_ref, 91.5, f"different block {lo_ref:.1f}\u2013{hi_ref:.1f}%", ha="center", fontsize=6.0, color="#8c1c25")
ax.text(cx_l, 97, "learned detectors (bars: standard cut)", ha="center", fontsize=6.2, color="#555555")
ax.text(cx_l, 91.5, f"wrong {lo_l:.1f}\u2013{hi_l:.1f}%, guarded {guarded.min():.1f}\u2013{guarded.max():.1f}%",
        ha="center", fontsize=5.8, color="#8c1c25")
ax.text(cx_l, 86, f"differenced {lo_e:.1f}\u2013{hi_e:.1f}%", ha="center", fontsize=5.8, color="#8c1c25")
ax.axvline(NREF - 0.2, color="#bbbbbb", lw=0.6)
ax.legend(frameon=False, fontsize=6.0, loc="lower right", bbox_to_anchor=(1.0, 1.0), ncol=2, borderaxespad=0.25,
          handlelength=1.2, columnspacing=0.9, handletextpad=0.4)
ax.set_title("(a) Q1 re-fire, disjoint donors, r = 8", loc="left", pad=31)

# ---------------------------------------------------------------- (b)
ax = axes[1]
order = ORDER
yy = np.arange(len(order))[::-1].astype(float)
r = np.array([d["q2_pooled"][k][0] for k in order]); lo = np.array([d["q2_pooled"][k][1] for k in order]); hi = np.array([d["q2_pooled"][k][2] for k in order])
r2 = np.array([d["q2_random_blocks"][k][0] for k in order])


def colour(k):
    if k in ("D", "D+INP", "LF", "D||LF", "D+INP||LF", "D+Di||LF", "INP"):
        return fs.STYLE[k][0]
    return "#7a7a7a"


cols = [colour(k) for k in order]
DY = 0.14
ax.errorbar(r, yy + DY, xerr=np.vstack([r - lo, hi - r]), fmt="none", ecolor="#a8a8a8", elinewidth=0.6, capsize=1.2,
            capthick=0.6, zorder=2)
ax.scatter(r, yy + DY, c=cols, s=15, zorder=3, edgecolors="white", linewidths=0.3)
ax.scatter(r2, yy - DY, facecolors="white", edgecolors=cols, s=15, lw=0.8, zorder=3)
ax.axvline(1.0, color="#333333", lw=0.7, ls="--")
ax.axhline(len(order) - NREF - 0.5, color="#dddddd", lw=0.6)
ax.set_yticks(yy)
ax.set_yticklabels([N(k) for k in order], fontsize=6.0)
for t, c in zip(ax.get_yticklabels(), cols):
    t.set_color(c if c != "#7a7a7a" else "#333333")
ax.set_ylim(-0.6, len(order) - 0.4)
ax.set_xlim(0.4, 4.4)
ax.set_xlabel("Mark density, sharp / soft column quintile")
key = [Line2D([], [], ls="none", marker="o", ms=4, color="#333333", mec="white", mew=0.3),
       Line2D([], [], ls="none", marker="o", ms=4, mfc="white", mec="#333333", mew=0.8)]
ax.legend(key, ["3,257 pooled keys", "1,000 random blocks"], frameon=False, fontsize=6.0, loc="lower right",
          bbox_to_anchor=(1.0, 1.0), ncol=2, borderaxespad=0.25, handletextpad=0.2, columnspacing=0.8)
ax.set_title("(b) Q2 column balance", loc="left", pad=31)
fs.save(fig, "fig6_qualification")

