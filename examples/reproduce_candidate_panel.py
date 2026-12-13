"""Read the fit summaries for the fully graded candidate panels (S4g).

Recompute the three-fit means, interval centers, and counts at R using only
the public rows. Exact bootstrap endpoints require the private pairing of
positions within blocks and strips. We show the archived endpoints explicitly.
"""
from pathlib import Path
import csv
from statistics import mean

DATA = Path(__file__).resolve().parents[1]/"figures"
ARMS=("raw","global","cross","matched")


def read(name):
    with (DATA/name).open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def main():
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
                    if weight=="weighted" and (units=="block" or base=="cross"):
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

    print("\nS4g | changes within the first R positions, raw to matched")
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
