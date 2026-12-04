"""Fig. 5: fixed-budget operating points on the roll and recall on the fresh random sample (Section VI-C).

All positives are human-confirmed. Every method, including single detectors and tail sums, uses the unified
deployment merge: frozen peak thresholds, then pooled 8-px suppression (r = 8) with no refill at a fixed cut
(Table S1a of SUPPLEMENTARY_RESULTS.md).
(a) Calibrated cuts at 32 marks/MP on the 284 read blocks: the nine budget splits of D || LF (dashed, open
star at 16+16) and D+INP || LF (solid, filled star) against single detectors, learned ensembles, the
three-way tail sum D+INP+LF and D+Di || LF. Split end points 0+32 and 32+0 are the single queues (LF, and D or
D+INP), so only the seven inner splits get small dots. INP and E tie at (14, 68) and share one label.
(b) Fresh clear touching defects (of 31) against the distinct marks the same cuts placed on 1,000 random blocks
at 8, 16 and 32 marks/MP; labels sit outside the axes. Source: human-confirmed reading pack via figure_data.json.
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


def mst(k, ms=4.0, mew=0.4):
    c, m, _, filled = ST[k]
    if filled:
        return dict(marker=m, color=c, ms=ms, mec="white", mew=mew, ls="none")
    return dict(marker=m, color=c, ms=ms, mfc="white", mec=c, mew=0.9, ls="none")


def msize(k):
    return {"*": 9.0, "P": 6.0, "h": 6.0, "v": 5.6}.get(ST[k][1], 4.4)


fig, axes = plt.subplots(1, 2, figsize=(7.16, 2.75), gridspec_kw=dict(wspace=0.22, width_ratios=[1.2, 1.0], left=0.065,
                                                                      right=0.885, top=0.91, bottom=0.15))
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
# E drawn as a larger ring under INP: the two detectors tie exactly.
t, w = p["E"]
ax.plot([t], [w], marker="o", ls="none", ms=6.6, mfc="white", mec=ST["E"][0], mew=0.9, zorder=4)
direct = {"LF": ((4, -2.5), "left", "center"), "P": ((4, -2.5), "left", "center"),
          "D": ((-4, -2.5), "right", "center"), "INP": ((5, -6), "left", "center"),
          "Di": ((-4, -2.5), "right", "center"), "D+INP": ((-4, 0), "right", "center")}
dlabel = {"INP": "INP, E (tie)"}
keyed = ["D+INP+LF", "D+Di||LF", "E+Di", "INP+E", "INP+E||P+Di", "P+Di"]
for k in list(direct) + keyed:
    t, w = p[k]
    zo = 7 if k in ("P+Di", "D+Di||LF", "INP+E||P+Di", "D+INP+LF") else 5
    ax.plot([t], [w], zorder=zo, **mst(k, ms=msize(k), mew=0.6 if k == "P+Di" else 0.4))
    if k in direct:
        off, ha, va = direct[k]
        ax.annotate(dlabel.get(k, N(k)), (t, w), xytext=off, textcoords="offset points", fontsize=6.0,
                    color=ST[k][0], ha=ha, va=va, path_effects=halo, zorder=8)
handles = [Line2D([], [], color=ST["D+INP||LF"][0], ls="-", lw=1.0, marker="*", ms=7, mec="white", mew=0.3),
           Line2D([], [], color=ST["D||LF"][0], ls="--", lw=1.0, marker="*", ms=7.5, mfc="white", mec=ST["D||LF"][0], mew=0.8)]
labels = [N("D+INP||LF") + " splits (\u2605 16+16)", N("D||LF") + " splits (\u2606 16+16)"]
for k in keyed:
    handles.append(Line2D([], [], **mst(k, ms=msize(k) * (0.8 if ST[k][1] == "*" else 1.0))))
    labels.append(N(k) + (" (3-way tail sum)" if k == "D+INP+LF" else (" (16+16)" if k == "D+Di||LF" else "")))
ax.legend(handles, labels, loc="lower left", bbox_to_anchor=(0.0, 0.0), frameon=False, fontsize=5.9, handlelength=2.2,
          labelspacing=0.32, borderaxespad=0.3, handletextpad=0.6)
ax.set_xlabel(f"Human-verified touching defects hit (of {d['touch_den']})")
ax.set_ylabel(f"Human-verified wall defects hit (of {d['wall_den']})")
ax.set_xlim(5.5, 28.5)
ax.set_xticks([8, 12, 16, 20, 24, 28])
ax.set_ylim(30, 87)
ax.set_title(f"(a) Calibrated cuts, 32 marks/MP (r = 8), {d['roll_blocks']} blocks", loc="left", pad=3)

# ---------------------------------------------------------------- (b)
ax = axes[1]
for x, b in zip(d["fresh_nominal_marks"], d["fresh_budgets"]):
    ax.axvline(x, color="#cccccc", lw=0.6, ls=":", zorder=0)
    ax.text(x - 4 if b == 32 else x, 30.4, f"{b}/MP", ha="center" if b < 32 else "right", va="top", fontsize=5.6,
            color="#777777")
show = ["D+INP||LF", "D+Di||LF", "D+INP+LF", "INP+E||P+Di", "D||LF", "LF", "E+Di", "P+Di", "Di", "P", "D+INP"]
ff = d["fresh_fixed"]
# Right-hand labels: start at each curve's last y, then spread overlapping neighbours apart symmetrically.
last = sorted(show, key=lambda k: (-ff[k][-1][1], show.index(k)))
GAP = 1.5
ys = [float(ff[k][-1][1]) for k in last]
for _ in range(500):
    for i in range(1, len(ys)):
        short = GAP - (ys[i - 1] - ys[i])
        if short > 1e-6:
            ys[i - 1] += short / 2
            ys[i] -= short / 2
    ys[0] = min(ys[0], 29.6)
lab_y = dict(zip(last, ys))
XL = 522
for k in show:
    c, m, ls, filled = ST[k]
    v = np.array(ff[k])
    dual = "||" in k
    ax.plot(v[:, 0], v[:, 1], ls, color=c, lw=1.1 if dual else 0.85, zorder=4 if dual else 2)
    ms = 6.6 if m == "*" else msize(k) * 0.85
    ax.plot(v[:, 0], v[:, 1], zorder=6 if dual else 3, **mst(k, ms=ms, mew=0.3 if filled else 0.9))
    x1, y1 = v[-1]
    ax.plot([x1 + 9, XL - 4], [y1, lab_y[k]], ":", color="#c4c4c4", lw=0.6, clip_on=False, zorder=1)
    ax.text(XL, lab_y[k], N(k), fontsize=6.0, color=c, va="center", ha="left", clip_on=False)
ax.set_xlabel(f"Distinct marks placed on {d['fresh_blocks_scored']:,} random blocks")
ax.set_ylabel(f"Fresh touching defects hit (of {d['fresh_den']})")
ax.set_xlim(0, 505)
ax.set_ylim(-1, 30.5)
ax.set_title("(b) Fresh random sample, 8/16/32 marks/MP (r = 8)", loc="left", pad=3)
fs.save(fig, "fig5_operating_points")
