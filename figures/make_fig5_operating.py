"""Fig. 5: fixed-budget operating points on the roll and recall on the fresh random sample (Section VI-C).

(a) Calibrated cuts at 32 marks/MP on the 284 read blocks: the nine budget splits of D || LF (dashed, open
star at 16+16) and D+INP || LF (solid, filled star) against single detectors, learned ensembles and the
three-way tail sum D+INP+LF. Split end points 32+0 and 0+32 are the single queues (D or D+INP, and LF), so
only the seven inner splits get small dots. (b) The 49 fresh block-touching marks against the distinct marks the
same cuts placed on 1,000 random blocks at 8, 16 and 32 marks/MP; labels sit outside the axes.
"""
import numpy as np
from matplotlib import patheffects as pe
from matplotlib.lines import Line2D

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figstyle as fs  # noqa: E402

fs.setup()
plt = fs.plt
d = fs.data()["fig5_operating"]
ST = fs.STYLE
N = fs.name
halo = [pe.withStroke(linewidth=2.0, foreground="white")]

fig, axes = plt.subplots(1, 2, figsize=(7.16, 2.75), gridspec_kw=dict(wspace=0.22, width_ratios=[1.2, 1.0], left=0.065,
                                                                      right=0.905, top=0.91, bottom=0.15))
# ---------------------------------------------------------------- (a)
ax = axes[0]
p = d["b32_fixed"]
for key, k in (("splits_D_LF", "D||LF"), ("splits_DINP_LF", "D+INP||LF")):
    c, _, ls, filled = ST[k]
    sp = np.array(d[key])
    ax.plot(sp[:, 0], sp[:, 1], ls, color=c, lw=1.0, zorder=2)
    ax.plot(sp[1:-1, 0], sp[1:-1, 1], "o", color=c, ms=2.0, zorder=3)
    if filled:
        ax.plot([sp[4, 0]], [sp[4, 1]], "*", color=c, ms=10, mec="white", mew=0.4, zorder=6)
    else:
        ax.plot([sp[4, 0]], [sp[4, 1]], "*", mfc="white", mec=c, ms=10.5, mew=1.0, zorder=5)
direct = {"LF": ((4, -7), "left"), "P": ((4, -2), "left"), "D": ((-1, 4), "right"), "INP": ((4, -7), "left"),
          "E": ((4, -7), "left"), "Di": ((-5, -2.5), "right"), "D+INP": ((-4, 3), "right")}
keyed = ["INP+E", "E+Di", "D+INP+LF", "INP+E||P+Di", "P+Di"]
for k in list(direct) + keyed:
    t, w = p[k]
    ms = 6.0 if ST[k][1] in ("P", "h") else (5.6 if k == "D+INP+LF" else 4.4)
    ax.plot([t], [w], zorder=7 if k == "P+Di" else 4, **fs.mstyle(k, ms=ms, mew=0.6 if k == "P+Di" else 0.4))
    if k in direct:
        off, ha = direct[k]
        ax.annotate(N(k), (t, w), xytext=off, textcoords="offset points", fontsize=6.0, color=ST[k][0], ha=ha,
                    va="center" if off[1] in (-2, -2.5) else "baseline", path_effects=halo, zorder=8)
handles = [Line2D([], [], color=ST["D+INP||LF"][0], ls="-", lw=1.0, marker="*", ms=7, mec="white", mew=0.3),
           Line2D([], [], color=ST["D||LF"][0], ls="--", lw=1.0, marker="*", ms=7.5, mfc="white", mec=ST["D||LF"][0], mew=0.8)]
labels = [N("D+INP||LF") + " splits (\u2605 16+16)", N("D||LF") + " splits (\u2606 16+16)"]
for k in ["D+INP+LF", "E+Di", "INP+E", "INP+E||P+Di", "P+Di"]:
    ms = 6.0 if ST[k][1] in ("P", "h") else (5.6 if k == "D+INP+LF" else 4.4)
    handles.append(Line2D([], [], **fs.mstyle(k, ms=ms)))
    labels.append(N(k) + (" (3-way tail sum)" if k == "D+INP+LF" else ""))
ax.legend(handles, labels, loc="lower left", bbox_to_anchor=(0.10, 0.0), frameon=False, fontsize=5.9, handlelength=2.2,
          labelspacing=0.32, borderaxespad=0.3, handletextpad=0.6)
ax.set_xlabel("Block-touching marks hit (of 376)")
ax.set_ylabel("Wall micro-defects hit (of 94)")
ax.set_xlim(84, 236)
ax.set_ylim(30, 89)
ax.set_title("(a) Calibrated cuts, 32 marks/MP, 284 read blocks", loc="left", pad=3)

# ---------------------------------------------------------------- (b)
ax = axes[1]
nominal = d["fresh_nominal_marks"]
for x, b in zip(nominal, d["fresh_budgets"]):
    ax.axvline(x, color="#cccccc", lw=0.6, ls=":", zorder=0)
    ax.text(x, 34.8, f"{b}/MP", ha="center" if b < 32 else "right", va="bottom", fontsize=5.6, color="#777777")
show = ["D+INP||LF", "D||LF", "LF", "P+Di", "INP+E||P+Di", "E+Di", "P", "Di", "D+INP"]
lab_y = {"LF": 32.0, "P+Di": 27.6, "D+INP||LF": 24.6, "P": 21.6, "INP+E||P+Di": 18.8, "Di": 16.0, "E+Di": 13.0,
         "D+INP": 2.0}
XL = 520
for k in show:
    c, m, ls, filled = ST[k]
    v = np.array(d["fresh_fixed"][k])
    ms = {"*": 7.5, "P": 5.0, "h": 4.6}.get(m, 3.6)
    ax.plot(v[:, 0], v[:, 1], ls, color=c, lw=1.0 if "||" in k else 0.9, zorder=2)
    z = 6 if k == "P" else 3
    ax.plot(v[:, 0], v[:, 1], zorder=z, **fs.mstyle(k, ms=2.8 if k == "P" else ms, mew=0.3 if filled else 0.9))
    if k == "D||LF":
        ax.annotate(N(k), tuple(v[-1]), xytext=(250, 29.6), textcoords="data", fontsize=6.0, color=c, ha="center",
                    path_effects=halo, arrowprops=dict(arrowstyle="-", lw=0.5, color=c, shrinkA=1, shrinkB=4))
        continue
    x1, y1 = v[-1]
    ax.plot([x1 + 8, XL - 4], [y1, lab_y[k]], ":", color="#c4c4c4", lw=0.6, clip_on=False, zorder=1)
    ax.text(XL, lab_y[k], N(k), fontsize=6.0, color=c, va="center", ha="left", clip_on=False)
ax.set_xlabel("Distinct marks placed on 1,000 random blocks")
ax.set_ylabel("Fresh block-touching marks hit (of 49)")
ax.set_xlim(0, 505)
ax.set_ylim(-1, 37)
ax.set_title("(b) Fresh random sample, 8/16/32 marks/MP", loc="left", pad=3)
fs.save(fig, "fig5_operating_points")

