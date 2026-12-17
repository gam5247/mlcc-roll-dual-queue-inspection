"""Reconstruct Table V(a) and S4e-S4f from fits and anonymous bootstrap histograms.

The original site-level resampling requires the private grades. Secondary
intervals other than the weighted matched-minus-cross block comparison are
read from the archived summary and marked as such.
"""
from pathlib import Path
import csv
from collections import defaultdict
from statistics import mean
import numpy as np

DATA = Path(__file__).resolve().parents[1]/"figures"
ARMS=("raw","global","cross","matched")


def read(name):
    with (DATA/name).open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def recover_intervals():
    draws = defaultdict(list)
    for row in read("ap_change_histogram.csv"):
        k = row["model"], row["panel"]
        count = int(row["frequency"])
        assert 0 < count <= 10000 and len(draws[k]) + count <= 10000
        draws[k].extend([float(row["change_pp"])] * count)
    assert len(draws) == 8 and all(len(d) == 10000 for d in draws.values())
    return {k: np.percentile(d, [2.5, 97.5]) for k, d in draws.items()}


def check_endpoints(bounds, row):
    archived = np.array([float(row[k]) for k in ("lo", "hi")])
    np.testing.assert_allclose(bounds, archived, rtol=0, atol=0.000501)
    np.testing.assert_array_equal(bounds.round(1), archived.round(1))


def main():
    intervals = recover_intervals()
    rows = read("boundary_metrics.csv")
    ci = {(r["model"],r["units"],r["weight"],r["comparison"]):r
          for r in read("boundary_intervals.csv")}
    for model in dict.fromkeys(r["model"] for r in rows):
        selected = [r for r in rows if r["model"]==model and r["pool"]=="other"]
        r = int(selected[0]["positive"])
        print(f"\n{model} | {r} clear among {selected[0]['n']} candidates")
        for weight in ("weighted","empirical"):
            observed = {}
            for arm in ARMS:
                vals = [x for x in selected if x["arm"]==arm and x["weight"]==weight]
                assert [int(x["fit"]) for x in vals]==[1,2,3]
                observed[arm]=mean(float(x["ap"]) for x in vals)
            print(f"{weight} AP (%) | "+" | ".join(f"{k} {v:.1f}" for k,v in observed.items()))
            for units in ("block","strip"):
                for base in ("raw","global","cross"):
                    rec = ci[model,units,weight,base]
                    d=observed["matched"]-observed[base]
                    assert abs(d-float(rec["delta"]))<1e-7
                    if weight=="weighted" and units=="block" and base=="cross":
                        low, high = intervals[model, "original"]
                        check_endpoints(intervals[model, "original"], rec)
                        print(f"matched minus cross: {d:+.1f} pp, block CI "
                              f"[{low:.1f}, {high:.1f}] from the bootstrap histogram")
                    elif weight=="weighted" and (units=="block" or base=="cross"):
                        print(f"matched minus {base}: {d:+.1f} pp, archived {units} CI "
                              f"[{float(rec['lo']):.1f}, {float(rec['hi']):.1f}]")
        print(f"Clear sites in first R={r} reviews, unweighted (fits 1/2/3)")
        for arm in ARMS:
            n=[float(x["r_precision"])*r/100 for x in selected
               if x["arm"]==arm and x["weight"]=="empirical"]
            print(f"  {arm:<8} "+"/".join(f"{x:g}" for x in n)+f"  mean {mean(n):.1f}")
        values=[float(x["ap"]) for x in selected if x["weight"]=="weighted"
                and x["arm"] in ("votes","all_votes")]
        print(f"Weighted vote AP (%): eligible {values[0]:.1f}, all methods {values[1]:.1f}")

    print("\nS4f | same 93 candidates, 23 clear, across all four selectors")
    for row in read("common_candidates.csv"):
        assert (int(row["n"]),int(row["clear"])) == (93,23)
        cross, matched = (sum(float(row[key+str(i)]) for i in (1,2,3)) / 3
                          for key in ("cross","matched"))
        bounds = intervals[row["model"], "common"]
        check_endpoints(bounds, row)
        print(f"{row['model']} | weighted AP (%) cross {cross:.1f} matched {matched:.1f} "
              f"change {matched-cross:+.1f} pp, block CI "
              f"[{bounds[0]:.1f}, {bounds[1]:.1f}] from the bootstrap histogram")
    print("S4e | changes in the first R places on each original panel")
    for r in read("slot_changes.csv"):
        out, ins = [sum(int(r[p+k]) for k in ("normal","clear","faint","metal")) for p in ("out_","in_")]
        assert out == ins == int(r["changed"])
        if r["vs"]=="raw":
            print(f"{r['model']} fit {r['fit']} | {r['changed']} replaced | "
                  f"normal out {r['out_normal']}, clear out {r['out_clear']}, clear in {r['in_clear']}")
    print("\nS2h | first fit, matched columns, pooled scale vs original scale")
    for m in dict.fromkeys(x["model"] for x in rows):
        vals = {r["scale"]:r for r in read("scale_readers.csv") if r["model"]==m and r["arm"]=="A4"}
        print(m, "boundary / wall in 243, weighted AP (%)")
        for s in ("native","global"):
            v=vals[s]
            print(f"  {s}: {v['boundary']} / {v['wall']}, {float(v['ap']):.1f}")


if __name__=="__main__":
    main()
