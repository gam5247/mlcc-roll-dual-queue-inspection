"""Fig. 7: controlled contrast ladder of transplanted wall-defect signals (P1, single column).

188 transplanted targets at 32 calibration marks/MP for the seven displayed pixel-scale methods, with the
neighbor-transplant control (ctrl). At kappa = 1 four methods land within 3 targets of each other
(D+INP 170, E+Di 170, D+Di 167, INP+E 167); their markers are nudged horizontally (display only), and the
ctrl markers are spread so all seven stay visible.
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
order = ["D+Di", "D+INP", "D", "E+Di", "INP+E", "P+Di", "INP"]
nudge = {"D+INP": -0.036, "E+Di": -0.012, "D+Di": 0.012, "INP+E": 0.036}
CTRL = 1.25

fig, ax = plt.subplots(figsize=(3.45, 2.35))
jit = np.linspace(-0.085, 0.085, len(order))
for j, k in enumerate(order):
    c, m, ls, _ = fs.STYLE[k]
    xs = x.copy()
    xs[-1] += nudge.get(k, 0.0)
    ms = 3.6 if m in ("h", "^") else 3.0
    ax.plot(xs, d["hits"][k], ls, color=c, lw=1.0, marker=m, ms=ms, mec="white", mew=0.3, label=fs.name(k))
    ax.plot([CTRL + jit[j]], [d["neighbor_ctrl"][k]], m, color=c, ms=ms, mec="white", mew=0.3)
ax.axvline(1.12, color="#bbbbbb", lw=0.6)
ax.set_xticks(list(x) + [CTRL])
ax.set_xticklabels(d["levels"] + ["ctrl"])
ax.set_xlim(-0.06, 1.38)
ax.set_xlabel("Transplanted contrast $\\kappa$")
ax.set_ylabel("Targets hit at 32 marks/MP (of 188)")
ax.set_ylim(0, 188)
ax.legend(frameon=False, fontsize=6.0, loc="upper left", ncol=2, handlelength=2.2, columnspacing=1.0, labelspacing=0.3)
fs.save(fig, "fig7_contrast_ladder")

