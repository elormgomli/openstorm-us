"""Step 7 (added for v1.0.1): sensitivity checks a reviewer is likely to ask for.

Plain language: re-measures two things for the 50 scored publishers without changing the scores:
  1. connectivity with other snapping distances (0.5, 1, 2 and 5 m instead of 1 m), and
  2. the share of pipes whose material is a named material, not counting OTHER.
The weight checks (other ways of combining the four parts) need no data and are done in step 8.

Output  data/processed/sensitivity_v1.csv
Run:    python code/07_sensitivity.py [--budget SECONDS] [--shard i/n]   (resumable per publisher)
"""
import argparse
import collections
import csv
import glob
import hashlib
import importlib.util
import os
import sys
import time

ROOTDIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOTDIR)
sys.path.insert(0, os.path.join(ROOTDIR, "code"))
from common import PROC, RAW, drop_excluded, is_open_conveyance, layer_file, load_json, load_layer, save_json, used_layers  # noqa: E402
from openstorm_qa.crosswalk import effective_rows, harmonize, read_crosswalk  # noqa: E402
from openstorm_qa.geom import GridIndex, LocalProjector, line_parts, median, representative_point  # noqa: E402
from openstorm_qa.schema import load_schema  # noqa: E402

TOLS = (0.5, 1.0, 2.0, 5.0)
NODES = ("inlet", "manhole", "outfall")


def connectivity(layers, tol):
    pipes = layers.get("pipe") or []
    pts = [representative_point(r["geometry"]) for lt in layers for r in layers[lt] if r.get("geometry")]
    pts = [p for p in pts if p and not (abs(p[0]) < 1 and abs(p[1]) < 1)]
    if not pipes or not pts:
        return None
    proj = LocalProjector(median([p[0] for p in pts]), median([p[1] for p in pts]))
    idx = GridIndex(max(tol * 4, 1.0))
    for lt in NODES:
        for i, r in enumerate(layers.get(lt) or []):
            g = r.get("geometry")
            if g and g.get("type") == "Point":
                p = representative_point(g)
                if p:
                    idx.add(*proj(*p[:2]), ("node", lt, i))
    ends = []
    for i, r in enumerate(pipes):
        for part in line_parts(r.get("geometry")):
            if len(part) >= 2:
                for e in (part[0], part[-1]):
                    xy = proj(e[0], e[1])
                    ends.append((xy, i))
                    idx.add(*xy, ("end", "pipe", i))
    hit = 0
    for xy, i in ends:
        for k, pl in enumerate(idx.near(xy[0], xy[1], tol)):
            if pl[0] == "end" and pl[2] == i:
                continue
            hit += 1
            break
    return hit / len(ends) if ends else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=float, default=0)
    ap.add_argument("--shard", default="")
    a = ap.parse_args()
    t_end = time.time() + a.budget if a.budget else None
    schema = load_schema()
    used = used_layers()
    sel = [r["geoid"] for r in csv.DictReader(open(os.path.join(PROC, "v1_selection.csv"), encoding="utf-8")) if r["in_v1"] == "yes"]
    cache = os.path.join(RAW, "_state", "sensitivity")
    os.makedirs(cache, exist_ok=True)
    left = 0
    for g in sel:
        if a.shard:
            si, sn = map(int, a.shard.split("/"))
            if int(hashlib.md5(g.encode()).hexdigest(), 16) % sn != si:
                continue
        cp = os.path.join(cache, f"{g}.json")
        if os.path.exists(cp):
            continue
        if t_end and time.time() > t_end:
            left += 1
            continue
        rows = effective_rows(read_crosswalk(os.path.join(PROC, "crosswalk", f"{g}.csv")), require_review=True)
        layers = collections.defaultdict(list)
        for mp in sorted(glob.glob(os.path.join(RAW, "layers", g, "*.meta.json"))):
            lid = os.path.relpath(layer_file(mp), RAW)
            if lid not in used:
                continue
            meta = load_json(mp)
            hr = harmonize(drop_excluded(load_layer(mp), used.get(lid)), [r for r in rows if r["source_layer_id"] == lid], meta["layer_type"], schema)
            if is_open_conveyance(meta):
                for rec in hr:
                    rec["status"]["diameter_in"] = "not_applicable"
            layers[meta["layer_type"]] += hr
        pipes = layers.get("pipe") or []
        valid = [r for r in pipes if r["status"].get("material") == "valid"]
        named = [r for r in valid if str(r["props"].get("material") or "").upper() != "OTHER"]
        res = {"geoid": g, "n_pipes": len(pipes),
               "pipe_material_any": round(len(valid) / len(pipes), 4) if pipes else "",
               "pipe_material_named": round(len(named) / len(pipes), 4) if pipes else "",
               **{f"connectivity_{str(t).replace('.', '_')}m": (round(c, 4) if (c := connectivity(dict(layers), t)) is not None else "") for t in TOLS}}
        save_json(res, cp)
    if left:
        print(f"{left} publishers left. MORE TO DO (run again)")
        return
    if a.shard:
        print("Shard finished.")
        return
    out = [load_json(os.path.join(cache, f"{g}.json")) for g in sel]
    with open(os.path.join(PROC, "sensitivity_v1.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    print(f"sensitivity_v1.csv written for {len(out)} publishers. ALL DONE")


if __name__ == "__main__":
    main()
