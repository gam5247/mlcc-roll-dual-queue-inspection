"""Reproduce the second-pass and shifted-line comparisons from anonymous totals.

No model weights or production scans required. Resample strips for the block
comparison, or entire trajectories for the path comparison. Do not resample
positions within the same strip or segments within the same trajectory.
"""
import csv
from collections import defaultdict
from pathlib import Path
import numpy as np

DATA = Path(__file__).resolve().parents[1]/"figures"
MODELS = ("INP-Former", "PatchCore", "EfficientAD-S", "Dinomaly")
SEED = 20261213


def read(file):
    with (DATA/file).open(encoding="utf-8") as h:
        return list(csv.DictReader(h))


def bootstrap(n):
    return np.random.default_rng(SEED).multinomial(n, np.full(n, 1/n), 10000)


def strip_rows(filename, keys, fields):
    out = {}
    for row in read(filename):
        k = tuple(row[n] for n in keys)
        part = out.setdefault(k, np.full((21, len(fields)), np.nan))
        j = int(row["cluster"])-1
        assert 0 <= j < 21 and np.isnan(part[j]).all()
        part[j] = [float(row[t]) for t in fields]
    assert all(np.isfinite(v).all() and v[:, 0].sum() > 0 for v in out.values())
    return out


def compare(a, b, weights):
    """Both matrices have rows = clusters, cols = count, sum1, sum2, ..."""
    def rate(x):
        return np.divide(100*x[..., 1:], x[..., :1],
                         out=np.full_like(x[..., 1:], np.nan), where=x[..., :1] > 0)
    x, y = rate(a.sum(0)), rate(b.sum(0))
    draws = rate(weights @ a) - rate(weights @ b)
    return np.column_stack([x, y, x-y, np.nanpercentile(draws, [2.5, 97.5], axis=0).T])


def figure_data():
    weights = bootstrap(21)
    ranks = strip_rows("block_rank.csv", ("model", "arm", "pass"),
                       ("n", "top", "top_ctrl", "pair", "phase"))
    by_k = strip_rows("rank_by_strip.csv", ("model", "arm", "K"), ("n", "top", "pair"))
    distinct = strip_rows("distinct_blocks.csv", ("model", "arm"),
                          ("n", "top", "unrestricted_blocks"))
    out = {}
    for name in MODELS:
        for a in ("A0", "A2", "A4"):
            arr = ranks[name, a, "1"]
            np.testing.assert_allclose(arr[:, [0, 1, 3]], by_k[name, a, "747"], atol=1e-9)
            assert arr[:, 0].sum() == 747
            counts = distinct[name, a]
            assert counts[:, 0].sum() == 747
            assert np.all((counts[:, 1] >= 0) & (counts[:, 1] <= counts[:, 0]))
            assert np.all(counts[:, 2] <= arr[:, 0])
        m, c = (ranks[name, arm, "1"] for arm in ("A4", "A2"))
        result = compare(m, c, weights)
        out[name] = {"rank": result[0], "control": result[1],
                     "distinct": compare(distinct[name,"A4"], distinct[name,"A2"], weights)[0],
                     "coverage": [int(distinct[name,a][:,2].sum()) for a in ("A2","A4")],
                     "pair": result[2], "phase": result[3],
                     "reverse": compare(ranks[name,"A4","2"], ranks[name,"A2","2"], weights)[0],
                     "raw": compare(m, ranks[name,"A0","1"], weights)[0],
                     "budgets": [compare(by_k[name,"A4",k], by_k[name,"A2",k], weights)[0]
                                 for k in ("186", "373", "747", "1495")]}
    return out


def seven_substitutes():
    """Count only first-pass locations without a match on any substitute."""
    data = strip_rows("exclusive_by_strip.csv", ("model","arm"),
                      ("n","same","exclusive","exclusive_raw_second"))
    base = strip_rows("table_iv_counts.csv", ("model","arm"), ("marks","same","other"))
    w = bootstrap(21)
    for name in MODELS:
        for key in ("A0","A1","A2","A4"):
            x = data[name,key]
            assert np.array_equal(x[:,:2], base[name,key][:,:2])
            assert np.all((x[:,2] >= 0) & (x[:,2] <= x[:,1]))
        assert np.array_equal(data[name,"A0"][:,2], data[name,"A0"][:,3])
        for k in (2,3):
            for ref in ("A0","A2"):
                a,b = [data[name,arm][:,[0,k]] for arm in ("A4",ref)]
                change = compare(a,b,w)[0]
                yield name,k,ref,int(b[:,1].sum()),int(a[:,1].sum()),change


def donor_contrasts():
    weights = bootstrap(21)
    original = np.random.default_rng(20261212)
    original.multinomial(192, np.full(192, 1/192), 10000)
    table_draws = original.multinomial(21, np.full(21, 1/21), 10000)
    rows = strip_rows("reference_totals.csv", ("model", "arm"), ("marks", "same", "other"))
    for name in MODELS:
        def arr(arm):
            x = rows[name, arm]
            return np.c_[x, x[:, 1] - x[:, 2]]
        yield name, compare(arr("shared"), arr("disjoint"), weights)[0], compare(arr("A4"), arr("Pool"), table_draws)[2]


def path_contrasts():
    freq = defaultdict(list)
    for row in read("path_histogram.csv"):
        key = (row["model"], row["metric"])
        # Each hit or win is stored in half units. A hit on a parallel
        # contributes -1, a central hit +2. A pair of wins contributes +2.
        freq[key].extend([[int(row["n"])] + [float(row[t])/2 for t in
                         ("raw2","cross2","matched2")]] * int(row["frequency"]))
    totals = {(r["model"],r["metric"],r["arm"]): r for r in read("path_counts.csv")}
    w = bootstrap(321)
    for name in (*MODELS, "Darkness"):
        for metric in ("pair", "16", "8", "32"):
            z = np.asarray(freq[name,metric], dtype=float)
            assert len(z)==321 and z[:,0].sum()==451
            for idx,arm in enumerate(("raw","cross","matched"),1):
                row = totals[name, metric, arm]
                center,left,right = (int(row[t]) for t in ("center_or_wins","left_or_ties","right"))
                net = (center+left/2)/2 if metric=="pair" else center-(left+right)/2
                assert np.isclose(z[:,idx].sum(), net)
                assert np.isclose(100*net/451,float(row["rate"]))
            yield name, metric, 100*z[:,1:].sum(0)/451, compare(z[:,[0,3]],z[:,[0,2]],w)[0]



def scale_comparison():
    counts = strip_rows("scale_strips.csv",("model","scale","arm"),("n","same","other"))
    w = bootstrap(21)
    def gap(a):
        assert a[:,0].sum()==747
        return np.c_[a[:,0],a[:,1]-a[:,2]]
    for model in MODELS:
        for s in ("global","mixed"):
            matched,cross=(gap(counts[model,s,arm]) for arm in ("A4","A2"))
            native=gap(counts[model,"native","A4"])
            global_ref=gap(counts[model,"global","A1"])
            yield (model, s, compare(matched,cross,w)[0], compare(matched,native,w)[0],
                   compare(matched,global_ref,w)[0] if s=="global" else None)


def estimate(row):
    x, y, d, lo, hi = row
    return f"{x:.1f}% / {y:.1f}% | {d:+.1f} pp [{lo:.1f}, {hi:.1f}]"


def main():
    high = strip_rows("workload_rows.csv", ("model","arm","K"), ("n","same","other"))
    w = bootstrap(21)
    print("Original-block matches at 1,495 marks | matched / comparator | difference [95% CI]")
    for name in MODELS:
        for ref in ("A0","A2"):
            print(f"{name} vs {ref} |",estimate(compare(high[name,"A4","1495"], high[name,ref,"1495"], w)[0]))
    print("\nFig. 5 and S2g | matched / cross-column | difference [95% strip CI]")
    labels = {"rank":"original first", "control":"first at spatial controls",
              "pair":"pairwise wins", "phase":"closest phase wins",
              "reverse":"original first with passes reversed"}
    for name, entry in figure_data().items():
        print(name)
        for key, label in labels.items():
            print(f"  {label} | {estimate(entry[key])}")
        print(f"  first, matched / raw | {estimate(entry['raw'])}")
        print("  different blocks represented among 747 marks (cross / matched):", *entry["coverage"])
        print("  original first with one mark per block (matched / cross) |", estimate(entry["distinct"]))
        for k, row in zip((186,373,747,1495),entry["budgets"]):
            print(f"  first at {k} marks | {estimate(row)}")
    print("\nS2j | original matches after excluding marks with a counterpart on any substitute")
    for name, k, ref, before, after, effect in seven_substitutes():
        policy = "same rule" if k == 2 else "raw second pass"
        print(f"{name}, {policy}, {ref} vs A4 | {before} to {after} of 747, "
              f"change {effect[2]:+.1f} pp [{effect[3]:.1f}, {effect[4]:.1f}]")
    print("\nReference overlap (S2g) and pooled template (Table IV)")
    for name, shared, pooled in donor_contrasts():
        print(name,"original, shared / disjoint |",estimate(shared))
        print(name,"net, six / pooled (pp) |",estimate(pooled).replace("%",""))
    print("\nS2h: net repeatability (pp) | scaled matched / scaled cross | change [95% strip CI]")
    for name,scale,cross,base,global_ref in scale_comparison():
        print(name, scale, estimate(cross).replace("%",""), "| vs unscaled matched",
              estimate(base).replace("%",""))
        if global_ref is not None:
            print(name, "global template with pooled scaling", f"{global_ref[1]:.1f} pp")
    print("\nTable VI and S3f | raw / cross / matched | matched minus cross [95% trajectory CI]")
    for name, metric, rates, diff in path_contrasts():
        label="line wins" if metric=="pair" else f"net hits at {metric} marks/MP"
        units="%" if metric=="pair" else " pp"
        columns=" / ".join(f"{x:.1f}{units}" for x in rates)
        print(f"{name} {label} | {columns} | {diff[2]:+.1f} pp [{diff[3]:.1f}, {diff[4]:.1f}]")


if __name__ == "__main__":
    main()
