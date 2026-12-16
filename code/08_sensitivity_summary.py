"""Step 8 (added for v1.0.1): how much the ranking depends on choices a reviewer may question.

Plain language: recombines the four published parts of each score with other weights, without
positional quality, and with connectivity measured at other snapping distances (from step 7), and
reports how similar each alternative ranking is to the published one (Spearman rank correlation),
plus how far each publisher's rank moves under 2,000 random weightings.

Output  data/processed/sensitivity_summary.json and docs/SENSITIVITY.md
Run:    python code/08_sensitivity_summary.py
"""
import csv
import json
import os
import random
import statistics as S
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import PROC, ROOT  # noqa: E402

COMP = ["completeness", "attribute_coverage", "connectivity", "positional"]


def ranks(v):
    order = sorted(range(len(v)), key=lambda i: -v[i])
    r = [0] * len(v)
    for k, i in enumerate(order):
        r[i] = k + 1
    return r


def spearman(a, b):
    ra, rb = ranks(a), ranks(b)
    n = len(a)
    return 1 - 6 * sum((x - y) ** 2 for x, y in zip(ra, rb)) / (n * (n * n - 1))


def combine(rows, w, conn=None):
    out = []
    for r in rows:
        parts = [(w[c], float(conn[r["geoid"]] if (c == "connectivity" and conn) else r[c])) for c in COMP if w.get(c)]
        out.append(sum(a * b for a, b in parts) / sum(a for a, _ in parts))
    return out


def main():
    rows = list(csv.DictReader(open(os.path.join(PROC, "scores_reviewed.csv"), encoding="utf-8")))
    sens = {r["geoid"]: r for r in csv.DictReader(open(os.path.join(PROC, "sensitivity_v1.csv"), encoding="utf-8"))}
    base = [float(r["overall"]) for r in rows]
    eq = {c: 1 for c in COMP}
    schemes = {
        "equal weights (published)": eq,
        "without positional quality": {"completeness": 1, "attribute_coverage": 1, "connectivity": 1},
        "attribute coverage x2": {**eq, "attribute_coverage": 2},
        "completeness x2": {**eq, "completeness": 2},
        "connectivity x2": {**eq, "connectivity": 2},
        "attribute coverage only": {"attribute_coverage": 1},
    }
    res = {"schemes": {}, "connectivity_tolerance": {}, "random_weights": {}, "material": {}}
    for scheme, w in schemes.items():
        alt = combine(rows, w)
        top10 = set(sorted(range(50), key=lambda i: -base[i])[:10]) & set(sorted(range(50), key=lambda i: -alt[i])[:10])
        res["schemes"][scheme] = {"spearman": round(spearman(base, alt), 3), "top10_kept": len(top10), "median_score": round(S.median(alt), 4)}
    for t in ("0_5", "1_0", "2_0", "5_0"):
        conn = {g: sens[g][f"connectivity_{t}m"] for g in sens}
        alt = combine(rows, eq, conn)
        res["connectivity_tolerance"][t.replace("_", ".") + " m"] = {"spearman": round(spearman(base, alt), 3),
            "median_connectivity": round(S.median(float(v) for v in conn.values()), 4)}
    rng = random.Random(20261215)
    rk = {r["geoid"]: [] for r in rows}
    rhos = []
    for _ in range(2000):
        g = [rng.gammavariate(1, 1) for _ in COMP]   # uniform on the simplex (Dirichlet 1,1,1,1)
        alt = combine(rows, dict(zip(COMP, g)))
        rhos.append(spearman(base, alt))
        for r, k in zip(rows, ranks(alt)):
            rk[r["geoid"]].append(k)
    rhos.sort()
    res["random_weights"] = {"draws": 2000, "spearman_median": round(S.median(rhos), 3), "spearman_p05": round(rhos[100], 3),
                             "rank_range_p05_p95": {r["name"] + ", " + r["state"]: [sorted(rk[r["geoid"]])[100], sorted(rk[r["geoid"]])[1900]] for r in rows},
                             "median_rank_span": S.median(sorted(v)[1900] - sorted(v)[100] for v in rk.values())}
    any_ = [float(sens[g]["pipe_material_any"]) for g in sens]
    named = [float(sens[g]["pipe_material_named"]) for g in sens]
    res["material"] = {"median_any": round(S.median(any_), 4), "median_named": round(S.median(named), 4),
                       "n_named_ge_90": sum(v >= 0.9 for v in named), "n_any_ge_90": sum(v >= 0.9 for v in any_)}
    json.dump(res, open(os.path.join(PROC, "sensitivity_summary.json"), "w"), indent=1)
    L = ["# Sensitivity of the v1.0.1 results", "",
         "*Plain language: how much the ranking depends on choices a reviewer may question. Produced by `code/07_sensitivity.py` and `code/08_sensitivity_summary.py`; numbers in `data/sensitivity_summary.json`.*", "",
         "## Other weightings of the four parts", "", "| Weighting | Spearman vs published | Top 10 kept | Median score |", "|---|---|---|---|"]
    L += [f"| {k} | {v['spearman']} | {v['top10_kept']} of 10 | {v['median_score']} |" for k, v in res["schemes"].items()]
    rw = res["random_weights"]
    L += ["", f"Under 2,000 random weightings (uniform over all possible weights), the median Spearman correlation with the published ranking is {rw['spearman_median']} (5th percentile {rw['spearman_p05']}); the median publisher's rank varies over {rw['median_rank_span']} places (5th to 95th percentile).", "",
          "## Connectivity snapping distance", "", "| Distance | Median connectivity | Spearman of overall ranking vs published (1 m) |", "|---|---|---|"]
    L += [f"| {k} | {v['median_connectivity']} | {v['spearman']} |" for k, v in res["connectivity_tolerance"].items()]
    m = res["material"]
    L += ["", "## Named material", "", f"Material coverage counts a material that is not one of the schema's named materials as OTHER. Counting only named materials, the median publisher records a material for {m['median_named']:.1%} of pipes (any material: {m['median_any']:.1%}); {m['n_named_ge_90']} publishers reach 90% (any material: {m['n_any_ge_90']}).", ""]
    open(os.path.join(ROOT, "docs", "SENSITIVITY.md"), "w").write("\n".join(L))
    print(json.dumps({k: v for k, v in res.items() if k != "random_weights"}, indent=1)); print({k: v for k, v in rw.items() if k != "rank_range_p05_p95"})
    print("ALL DONE")


if __name__ == "__main__":
    main()
