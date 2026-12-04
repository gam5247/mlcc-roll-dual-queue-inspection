"""Fig. 7: controlled contrast ladder of transplanted wall-defect signals (P1, single column).

170 placements (Ladder-170: 85 human-confirmed Wall-85 donors, two placements each) at 32 calibration marks/MP for
seven pixel-scale methods and two split review queues with pooled 8-px suppression (r = 8, deployment), with the
matched sham transplant (ctrl). Six methods end within 5 placements of each other at kappa = 1 (D+INP 164, E+Di 164,
INP+E 163, D+Di 161, INP+E || P+Di 161, D+INP || LF 159); their markers, and the near ties at kappa = 1/2 (E+Di 53
vs D+INP || LF 52, P+Di 19 vs INP 18), are nudged horizontally (display only). The ctrl markers are spread so every
method stays visible. Half-contrast hits are identical at r = 0; Table S4a lists both radii and kappa_50.
"""
import numpy as np

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figstyle as fs  # noqa: E402

fs.setup()
plt = fs.plt
d = fs.data()["fig7_ladder"]
x = np.array([0.0, 0.25, 0.5, 1.0])
order = ["D+Di", "D+INP", "D", "E+Di", "INP+E", "P+Di", "INP", "D+INP||LF", "INP+E||P+Di"]
nudge1 = {"D+INP": -0.075, "E+Di": -0.045, "INP+E": -0.015, "D+Di": 0.015, "INP+E||P+Di": 0.045, "D+INP||LF": 0.075}
nudge05 = {"E+Di": -0.022, "D+INP||LF": 0.022, "INP": -0.02, "P+Di": 0.02}
CTRL = 1.28

fig, ax = plt.subplots(figsize=(3.45, 2.45))
jit = np.linspace(-0.11, 0.11, len(order))
for j, k in enumerate(order):
    c, m, ls, filled = fs.STYLE[k]
    xs = x.copy()
    xs[2] += nudge05.get(k, 0.0)
    xs[3] += nudge1.get(k, 0.0)
    dual = "||" in k
    ms = 6.0 if m == "*" else (4.6 if m == "P" else (3.6 if m in ("h", "^") else 3.0))
    kw = dict(marker=m, ms=ms, mec="white", mew=0.3)
    ax.plot(xs, d["hits"][k], ls, color=c, lw=1.15 if dual else 0.95, label=fs.name(k), zorder=4 if dual else 3, **kw)
    ax.plot([CTRL + jit[j]], [d["sham"][k]], ls="none", color=c, zorder=4, **kw)
ax.axvline(1.13, color="#bbbbbb", lw=0.6)
ax.set_xticks(list(x) + [CTRL])
ax.set_xticklabels(d["levels"] + ["ctrl"])
ax.set_xlim(-0.06, 1.43)
ax.set_xlabel("Transplanted contrast $\\kappa$")
ax.set_ylabel(f"Confirmed wall targets hit (of {d['den']})")
ax.set_ylim(0, 178)
ax.set_yticks([0, 40, 80, 120, 170])
ax.legend(frameon=False, fontsize=5.7, loc="upper left", ncol=2, handlelength=2.0, columnspacing=0.8, labelspacing=0.25,
          handletextpad=0.5, borderaxespad=0.2)
fs.save(fig, "fig7_contrast_ladder")
