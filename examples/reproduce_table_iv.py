"""Recompute the paired comparisons in Table IV using only public strip totals.

The resampling unit is the strip. In each draw add the counts of the sampled
strips, then divide by that arm's own first-pass count. Computing a mean of
strip percentages would change the estimand. The lists stay fixed.
Supplement S2d reports pooled spatial matches per available pair (m/C)
separately from the table's pooled matches per first-pass mark (m/n).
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


def occupancy(counts, path=DATA.with_name("occupancy_by_strip.csv")):
    """Validate both pairings against Table IV, then pool counts across strips.

    C sums the smaller of the two block counts before any spatial matching.
    Each m is a maximum one-to-one match count within 6 px. Per-block
    coordinates and counts are private, so only these strip sums are released.
    """
    fields = ("n_marks", "C_same", "m_same", "C_diff", "m_diff")
    data = {(model, arm): np.full((21, len(fields)), -1, dtype=int)
            for model in counts for arm in ("A0", "A2", "A4")}
    with path.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            key = row["model"], row["arm"]
            i = int(row["cluster"]) - 1
            if key not in data or not 0 <= i < 21 or data[key][i, 0] != -1:
                raise ValueError("Unknown or duplicate occupancy row")
            data[key][i] = [int(row[k]) for k in fields]
    result = {}
    for (model, arm), tab in data.items():
        if (tab < 0).any() or not np.array_equal(tab[:, [0, 2, 4]], counts[model][arm]):
            raise ValueError("Strip counts disagree with Table IV")
        if (tab[:, [2, 4]] > tab[:, [1, 3]]).any() or (tab[:, [1, 3]] > tab[:, :1]).any():
            raise ValueError("Expected matches <= occupancy <= first-pass marks")
        result[model, arm] = tab.sum(axis=0)
    return result


def fraction(m, c):
    return f"{m}/{c} ({m/c:.2%})" if c else "0/0 (undefined)"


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


def sensitivity(path=DATA.with_name("table_iv_sensitivity.csv")):
    """S2a. Resample the reselected lists, pairing strips across both arms."""
    designs = {"exclude_preliminary": (18, 658, 20261214),
               "exclude_overlap": (20, 712, 20261213),
               "exclude_cached_tracks": (21, 693, 20261216),
               "exclude_cached_cycles": (15, 459, 20261216)}
    models = ("INP-Former", "PatchCore", "EfficientAD-S", "Dinomaly")
    tables = {(analysis, model, arm): np.full((size, 3), -1, dtype=int)
              for analysis, (size, _, _) in designs.items()
              for model in models for arm in ("A2", "A4")}
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != ["analysis", "model", "arm", "cluster", "marks", "same", "other"]:
            raise ValueError("Unexpected sensitivity columns")
        for row in reader:
            key = row["analysis"], row["model"], row["arm"]
            i = int(row["cluster"]) - 1
            if None in row or key not in tables or not 0 <= i < len(tables[key]) or tables[key][i, 0] != -1:
                raise ValueError("Unknown or duplicate sensitivity row")
            marks, same, other = (int(row[k]) for k in ("marks", "same", "other"))
            if not (0 <= same <= marks and 0 <= other <= marks):
                raise ValueError("Invalid sensitivity counts")
            tables[key][i] = marks, same, other

    for analysis, (size, budget, seed) in designs.items():
        draws = np.random.default_rng(seed).multinomial(size, np.full(size, 1 / size), 10000)
        print(f"S2a {analysis} | {size} strips | {budget} marks/pass | 10,000 paired draws | seed {seed}")
        print("Detector | A2 original / substitute | A4 original / substitute | A4 - A2, net pp [95% CI]")
        for model in models:
            totals, samples = {}, {}
            for arm in ("A2", "A4"):
                counts = tables[analysis, model, arm]
                if (counts < 0).any() or counts[:, 0].sum() != budget:
                    raise ValueError("Incomplete or inconsistent sensitivity counts")
                totals[arm] = counts.sum(axis=0)
                # Keep the sampled first-pass denominator specific to this arm.
                samples[arm] = rates(draws @ counts)[:, 2]
            _, same2, other2 = totals["A2"]
            _, same4, other4 = totals["A4"]
            gain = 100 * ((same4 - other4) - (same2 - other2)) / budget
            lo, hi = np.percentile(samples["A4"] - samples["A2"], [2.5, 97.5])
            print(f"{model} | {same2} / {other2} | {same4} / {other4} | {gain:+.1f} [{lo:.1f}, {hi:.1f}]")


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
            print(name, ref, " ".join(f"{change[j]:+.1f} [{interval[0,j]:.2f}, {interval[1,j]:.2f}]" for j in (0,2)))
    simultaneous()
    print("Table IV and S2d | occupancy and spatial coincidence | original and substitute m/C")
    for (name, arm), (n, cs, ms, cd, md) in occupancy(counts).items():
        print(f"{name} {arm} | n={n} | original {fraction(ms,cs)} | substitute {fraction(md,cd)}")
    sensitivity()
