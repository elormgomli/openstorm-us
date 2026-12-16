"""One-time migration for v1.0.1: rename downloaded layers to the collision-free names of
common.layer_base, rewrite every stored layer id, and reopen the services whose layers were
overwritten so that code/02_fetch_layers.py downloads the missing ones.

Plain language: before v1.0.1, a long web address was cut to 90 characters to make a file name, so
several layers of one service could get the same name and only one of them was kept. This script
gives each existing file its proper unique name (the content does not change) and lists the
services that must be downloaded again. Run once:  python code/migrate_layer_names_v101.py
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import PROC, RAW, ROOT, layer_base, layer_file, load_json, save_json, today  # noqa: E402

LOG = os.path.join(ROOT, "docs", "LAYER_ID_RENAMES_v1.0.1.csv")


def main():
    renames = []
    for mp in sorted(glob.glob(os.path.join(RAW, "layers", "*", "*.meta.json"))):
        name = os.path.basename(mp)[: -len(".meta.json")]
        if name.startswith("socrata-"):
            continue
        meta = load_json(mp)
        new = layer_base(meta["url"])
        if new == name:
            continue
        d = os.path.dirname(mp)
        old_store = layer_file(mp)
        ext = old_store[len(os.path.join(d, name)):]
        assert not os.path.exists(os.path.join(d, new + ".meta.json")), mp
        os.rename(old_store, os.path.join(d, new + ext))
        meta["file"] = new + ext
        save_json(meta, os.path.join(d, new + ".meta.json"))
        os.remove(mp)
        renames.append((os.path.relpath(old_store, RAW), os.path.relpath(os.path.join(d, new + ext), RAW), meta["url"]))
    # rewrite stored ids (ids end in .pages / .geojson.gz, so no id is a prefix of another)
    mapping = {a: b for a, b, _ in renames}
    touched = 0
    targets = glob.glob(os.path.join(PROC, "**", "*.csv"), recursive=True) + glob.glob(os.path.join(PROC, "*.json")) + \
        glob.glob(os.path.join(ROOT, "docs", "*.csv")) + glob.glob(os.path.join(RAW, "_state", "values", "*.json"))
    for p in targets:
        t = open(p, encoding="utf-8").read()
        if "layers/" not in t:
            continue
        t2 = t
        for a, b in mapping.items():
            if a in t2:
                t2 = t2.replace(a, b)
        if t2 != t:
            open(p, "w", encoding="utf-8").write(t2)
            touched += 1
    with open(LOG, "w", encoding="utf-8") as f:
        f.write("old_layer_id,new_layer_id,url\n")
        for a, b, u in renames:
            f.write(f"{a},{b},{u}\n")
    with open(os.path.join(RAW, "PROVENANCE.txt"), "a", encoding="utf-8") as f:
        f.write(f"{today()} | v1.0.1 migration: {len(renames)} layer files renamed to collision-free names (content unchanged); see docs/LAYER_ID_RENAMES_v1.0.1.csv\n")
    # reopen services that recorded a kept layer whose file does not exist (the overwritten ones)
    have = {load_json(mp)["url"] for mp in glob.glob(os.path.join(RAW, "layers", "*", "*.meta.json"))}
    reopened = 0
    for dp in glob.glob(os.path.join(RAW, "_state", "done", "*.json")):
        recs = load_json(dp)
        if any(r.get("status") == "kept" and r["catalog"] == "hub" and r["layer_url"] not in have for r in recs):
            os.rename(dp, dp + ".v100")
            reopened += 1
    print(f"renamed {len(renames)} layer files; rewrote ids in {touched} files; reopened {reopened} services. ALL DONE")


if __name__ == "__main__":
    main()
