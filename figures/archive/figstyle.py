"""Archived plots from the earlier review-allocation draft. Figure numbers here are historical.

Run any make_fig*.py from the repository root or from this folder; figures are written to figures/archive/out/.
"""
import json
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "out")
os.makedirs(FIG, exist_ok=True)

COL = {
    "D": "#1f5fa8", "D+I": "#123e73", "LF": "#d9822b", "I": "#3c9a5f",
    "learned": "#7a7a7a", "dq": "#7b3fa0", "sum": "#c44e52",
}

# One visual identity per method across all figures (names match the manuscript).
#   key: (color, marker, linestyle, filled)
STYLE = {
    "D": ("#1f5fa8", "o", "-", True),
    "D+INP": ("#123e73", "^", "-", True),
    "LF": ("#d9822b", "o", "-", True),
    "INP": ("#3c9a5f", "o", "-", True),
    "D||LF": ("#9c6ade", "*", "--", False),
    "D+INP||LF": ("#6a2c91", "*", "-", True),
    "D+INP+LF": ("#c0392b", "v", "-", True),
    "D+Di": ("#7fa6d6", "^", "--", True),
    "D+Di||LF": ("#2a9d8f", "*", "-", True),
    "P": ("#8a8a8a", "o", "-", True),
    "E": ("#8a8a8a", "o", "-", True),
    "Di": ("#8a8a8a", "o", "-", True),
    "INP+E": ("#9a9a9a", "s", "--", True),
    "P+Di": ("#222222", "h", ":", True),
    "E+Di": ("#444444", "s", "-", True),
    "INP+E||P+Di": ("#222222", "P", "-", True),
}
DQ_LIGHT, DQ_DARK = STYLE["D||LF"][0], STYLE["D+INP||LF"][0]
COL.update({"D+INP": STYLE["D+INP"][0], "INP": STYLE["INP"][0], "E+Di": STYLE["E+Di"][0]})

QQ = "\u2016"


def name(k):
    """Display name: '||' becomes the double bar used in the manuscript."""
    return k.replace("||", f" {QQ} ")


def mstyle(k, ms=4.0, mew=0.4):
    """Marker keyword arguments for method k (open markers for unfilled styles)."""
    c, m, _, filled = STYLE[k]
    if filled:
        return dict(marker=m, color=c, ms=ms, mec="white", mew=mew, ls="none")
    return dict(marker=m, color=c, ms=ms, mfc="white", mec=c, mew=0.9, ls="none")


def setup():
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 7, "axes.titlesize": 7.2,
        "axes.labelsize": 7, "xtick.labelsize": 6.4, "ytick.labelsize": 6.4,
        "legend.fontsize": 6.0, "pdf.fonttype": 42, "ps.fonttype": 42,
        "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
        "xtick.major.size": 2.5, "ytick.major.size": 2.5, "savefig.dpi": 300,
        "axes.spines.top": False, "axes.spines.right": False,
    })


def data():
    with open(os.path.join(HERE, "figure_data.json"), encoding="utf-8") as f:
        return json.load(f)


def save(fig, name):
    for ext, kw in (("pdf", {}), ("png", {"dpi": 300})):
        fig.savefig(os.path.join(FIG, f"{name}.{ext}"), bbox_inches="tight", pad_inches=0.02, **kw)
    plt.close(fig)
    print("saved", os.path.join("figures", "archive", "out", f"{name}.pdf"))


def label(ax, s, x=-0.02, y=1.02):
    ax.text(x, y, s, transform=ax.transAxes, fontweight="bold", va="bottom", ha="right", fontsize=7.5)
