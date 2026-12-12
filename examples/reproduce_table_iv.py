"""Recompute the paired comparisons in Table IV using only public strip totals.

The resampling unit is the strip. In each draw add the counts of the sampled
strips, then divide by that arm's own first-pass count. Computing a mean of
strip percentages would change the estimand. The lists stay fixed.
"""
from pathlib import Path
import csv
import numpy as np

DATA = Path(__file__).resolve().parents[1] / "figures" / "table_iv_counts.csv"
ARMS = ("A0", "A1", "A2", "A4", "Pool")


def read_counts(path=DATA):
    result = {}
    with path.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            arm = row["arm"]
            group = int(row["cluster"]) - 1
            matrix = result.setdefault(row["model"], {}).setdefault(arm, np.full((21, 3), -1))
            if not 0 <= group < 21 or matrix[group, 0] != -1:
                raise ValueError("Invalid or duplicate cluster")
            matrix[group] = [int(row[k]) for k in ("marks", "same", "other")]
    for arms in result.values():
        for arm in ARMS:
            c = arms[arm]
            if (c < 0).any() or (c[:, 1:] > c[:, :1]).any() or c[:, 0].sum() != 747:
                raise ValueError("Incomplete or inconsistent first-pass counts")
    return result


def rates(counts):
    n, same, other = counts.T
    return np.column_stack([same, other, same - other]) * (100.0 / n[:, None])


def resamples():
    rng = np.random.default_rng(20261212)
    # The original analysis sampled column groups first, then strips on the
    # same random stream. Advance that stream to reproduce the strip draws.
    rng.multinomial(192, np.full(192, 1 / 192), size=10000)
    return rng.multinomial(21, np.full(21, 1 / 21), size=10000)


def compare(counts, baseline="A2"):
    draws = resamples()
    for name, arms in counts.items():
        point = {arm: rates(arms[arm].sum(0, keepdims=True))[0] for arm in ARMS}
        samples = {arm: rates(draws @ arms[arm]) for arm in (baseline, "A4")}
        change = samples["A4"] - samples[baseline]
        yield name, point, point["A4"] - point[baseline], np.percentile(change, [2.5, 97.5], axis=0)


def simultaneous():
    """Supplement S2b. Near and distant references vs reassignment for all four models."""
    data = read_counts(DATA.with_name("reference_totals.csv"))
    w = resamples()
    keys, estimates, samples = [], [], []
    for model, arms in data.items():
        for arm in ("A4", "A5"):
            keys.append((model,arm))
            estimates.append(rates(arms[arm].sum(0,keepdims=True))[0,2] -
                             rates(arms["A2"].sum(0,keepdims=True))[0,2])
            samples.append(rates(w @ arms[arm])[:,2] - rates(w @ arms["A2"])[:,2])
    centered = np.column_stack(samples) - estimates
    sd = centered.std(axis=0,ddof=1)
    critical = np.percentile(np.max(np.abs(centered/sd),axis=1),95)
    print(f"Simultaneous sensitivity, eight contrasts, multiplier {critical:.3f}")
    for (model,arm),v,s in zip(keys,estimates,sd):
        print(f"{model} {arm} - A2, net pp: {v:.2f} [{v-s*critical:.2f}, {v+s*critical:.2f}]")


if __name__ == "__main__":
    print("Same (%), other (%), net (pp). Paired changes in pp [95% strip interval].")
    counts = read_counts()
    for name, point, change, interval in compare(counts):
        print(name)
        for arm in ARMS:
            print(f"  {arm}      " + "  ".join(f"{x:5.1f}" for x in point[arm]))
        print("  A4 - A2 " + "  ".join(
            f"{x:+.1f} [{lo:.1f}, {hi:.1f}]" for x, lo, hi in zip(change, *interval)))
    print("Additional comparisons: original-block and net change, in percentage points")
    for ref in ("A0", "A1", "Pool"):
        for name, _, change, interval in compare(counts,ref):
            print(name, ref, " ".join(f"{change[j]:+.1f} [{interval[0,j]:.1f}, {interval[1,j]:.1f}]" for j in (0,2)))
    simultaneous()
