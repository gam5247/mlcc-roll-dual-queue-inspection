"""Recover Fig. 4, Table V(b) and the follow-up in Table VI from aggregates.

The bootstrap needs NumPy. No site identifiers or image coordinates are used.
"""
import csv
from collections import defaultdict
from math import comb
from pathlib import Path
import numpy as np

DATA = Path(__file__).resolve().parents[1] / "figures"
ARMS = ("raw", "global", "cross", "matched")


def reader_tables(path=DATA / "table_v_curves.csv"):
    groups = defaultdict(dict)
    with path.open(encoding="utf-8", newline="") as f:
        for line in csv.DictReader(f):
            group = line.pop("detector"), line.pop("sites"), int(line.pop('fit'))
            k = int(line.pop("K"))
            if k in groups[group]:
                raise ValueError("Duplicate list length")
            groups[group][k] = {key:int(val) for key,val in line.items()}
    if len(groups) != 24:
        raise ValueError("Expected three fits and two site sets for each detector")
    for (name,kind,fit), curve in groups.items():
        if sorted(curve) != list(range(121,487)):
            raise ValueError("An incomplete list-length range")
        n = {"clear":31,"wall28":28}[kind]
        for length, r in curve.items():
            if r["n"] != n or any(not 0 <= r[k] <= n for k in ARMS):
                raise ValueError("Inconsistent counts")
            for k in ARMS[:-1]:
                common = r["both_"+k]
                if not max(0,r[k]+r["matched"]-n) <= common <= min(r[k],r["matched"]):
                    raise ValueError("Invalid number of shared sites")
            if length>121 and any(r[k] < curve[length-1][k] for k in ARMS):
                raise ValueError("Recovery declined as a list grew")
        hits = [curve[243][k] for k in ARMS]
        means = [100*sum(r[k] for r in curve.values())/(n*len(curve)) for k in ARMS]
        shared = curve[243]["both_raw"]
        yield name,kind,fit,hits,means,means[3]-means[2],hits[3]-shared,hits[0]-shared


def three_fit_means(path=DATA / "table_v_curves.csv"):
    rows = defaultdict(dict)
    for name,kind,fit,hits,means,gain,added,lost in reader_tables(path):
        rows[name,kind][fit]=(hits,means,gain,added,lost)
    for (name,kind),values in rows.items():
        if set(values)!={1,2,3}:
            raise ValueError("Missing fit")
        h,m,g,a,l=zip(*(values[i] for i in (1,2,3)))
        yield name,kind,[sum(v)/3 for v in zip(*h)],[sum(v)/3 for v in zip(*m)],sum(g)/3,a,l


def paired_intervals(path=DATA / "table_v_block_histogram.csv"):
    """Bootstrap a ratio by drawing blocks, preserving all within-block pairs.

    Each bin contains the site count and the sum of matched-minus-comparator
    hits over 3 fits, 366 budgets and all sites on one block. The histogram
    gives the multiplicity of this pair in the empirical block distribution.
    There is no cross-method mapping of blocks. See Supplement S4c.
    """
    groups = defaultdict(dict)
    dimensions = {"clear":(25,31),"wall28":(26,28),"broad":(63,92)}
    with path.open(encoding="utf8",newline="") as f:
        for row in csv.DictReader(f):
            group = row["detector"],row["sites"],row["vs"]
            n,gain,freq = (int(row[k]) for k in ("n_sites","net_site_lengths","frequency"))
            if n<1 or freq<1 or abs(gain)>n*3*366 or (n,gain) in groups[group]:
                raise ValueError("Invalid paired block histogram")
            groups[group][n,gain] = freq
    if len(groups)!=36:
        raise ValueError("Expected four detectors, three site sets and three contrasts")
    for (model,scope,ref),bins in groups.items():
        block = np.asarray([k for k in sorted(bins) for _ in range(bins[k])],dtype=np.int64)
        n = len(block)
        if (n,block[:,0].sum())!=dimensions[scope] or ref not in ARMS[:-1]:
            raise ValueError("Unexpected block totals or comparator")
        draw = np.random.default_rng(20261212).multinomial(n,np.full(n,1/n),20000)
        denom,numer = (draw@block).T
        lo,hi = np.percentile(100*numer/(3*366*denom),[2.5,97.5])
        delta = 100*block[:,1].sum()/(3*366*block[:,0].sum())
        yield model,scope,ref,delta,lo,hi


def figure_four(radius=6, path=DATA / "figure_4_counts.csv"):
    counts = defaultdict(dict)
    with path.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if int(r["tolerance_px"]) != radius:
                continue
            key = r["model"], int(r["marks_per_mp"])
            counts[key][r["arm"]] = tuple(map(int, (r["marks"],r["same"],r["other"])))
    if len(counts)!=16:
        raise ValueError("Expected four models and four review densities")
    for (name,rate), arms in counts.items():
        n,s0,d0 = arms["A2"]
        n1,s1,d1 = arms["A4"]
        if n!=n1 or n!=rate*15214*1536//1000000:
            raise ValueError("Mismatched review budgets")
        yield name,rate,100*(s1-s0)/n,100*(d0-d1)/n,100*((s1-d1)-(s0-d0))/n


def count_limits(N, n, x):
    """Equal-tail 97.5% confidence set for a fixed number of positive marks.

    Sample n marks uniformly without replacement from a list of size N.
    Retain population counts for which each inclusive tail at x has
    probability at least 1/80. Two such intervals give joint coverage
    of at least 95% by the union bound.
    """
    if not 0 <= x <= n <= N or n == 0:
        raise ValueError("Inconsistent finite population or count")
    total = comb(N, n)
    plausible = []
    for k in range(x, N - n + x + 1):
        weights = [comb(k, j)*comb(N-k, n-j) for j in range(n+1)]
        if 80*min(sum(weights[:x+1]), sum(weights[x:])) >= total:
            plausible.append(k)
    return min(plausible), max(plausible)


def followup(path=DATA / "changed_marks.csv"):
    """Summarize the shuffled reading, separately from the earlier annotations."""
    cells = {}
    with path.open(encoding="utf8", newline="") as f:
        for line in csv.DictReader(f):
            key = line.pop("set"), int(line.pop("prior_link"))
            if key in cells:
                raise ValueError("Duplicate group")
            cells[key] = {k:int(v) for k,v in line.items()}
    sides = ("entering","leaving")
    if set(cells) != {(s,l) for s in sides for l in (0,1)}:
        raise ValueError("Expected two lists split by prior grade availability")
    outcomes = ("clear","ambiguous","metal_only","absent")
    for row in cells.values():
        if (min(row.values())<0 or sum(row[k] for k in outcomes)!=row["sampled"]
                or sum(row[f"clear_in_blocks_of_{k}"] for k in range(1,5))!=row["clear"]
                or not 0 < row["blocks"] <= row["sampled"] <= row["population"]):
            raise ValueError("Inconsistent follow-up counts")
    for scope,links in (("No prior grade",(0,)), ("All sampled marks",(0,1))):
        rates, bounds = [], []
        for side in sides:
            data = {k:sum(cells[side,l][k] for l in links) for k in cells[side,0]}
            N,n,x = data["population"], data["sampled"], data["clear"]
            lo,hi = count_limits(N,n,x)
            bounds.append((lo/N,hi/N))
            rates.append(x/n)
            print(scope,side,"sample/population",n,N,
                  ", ".join(f"{k} {data[k]} ({100*data[k]/n:.1f}%)" for k in outcomes))
            if links == (0,):
                # Each selected block contributes its own fraction of clear contacts.
                mean = sum(data[f"clear_in_blocks_of_{k}"]/k for k in range(1,5))/data["blocks"]
                print(f'  Equal weight for each of {data["blocks"]} sampled blocks: {100*mean:.1f}%')
        diff = rates[0]-rates[1]
        low,high = bounds[0][0]-bounds[1][1], bounds[0][1]-bounds[1][0]
        print(f"  Entering minus leaving (pp) {100*diff:+.1f} [{100*low:.1f}, {100*high:.1f}]")


if __name__ == "__main__":
    print("Table VI and S4g | Pre-correction PatchCore marks, one team reader, list membership hidden")
    followup()
    print("Table V(b) and S4c |  Raw, global, cross-column, column-matched")
    intervals = {(m,s,r):(d,a,b) for m,s,r,d,a,b in paired_intervals()}
    for name,kind,hits,means,delta,added,lost in three_fit_means():
        for i,ref in enumerate(ARMS[:-1]):
            np.testing.assert_allclose(means[3]-means[i],intervals[name,kind,ref][0],atol=1e-10)
        _,lo,hi = intervals[name,kind,"cross"]
        print(f"{name:14} {kind:6}  hits " + " ".join(f"{v:.1f}" for v in hits) + "  mean (%) " +
              " ".join(f"{v:.1f}" for v in means) +
              f"  gain vs cross {delta:+.1f} pp [{lo:.1f}, {hi:.1f}]  added {added}  lost {lost}")
    print("Fig. 4  |  marks/MP, same-block change, different-block reduction, net gain (pp)")
    for name,density,same,fewer,gain in figure_four():
        print(f"{name:14} {density:3}  {same:+.1f}  {fewer:+.1f}  {gain:+.1f}")
