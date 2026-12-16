"""Release check (added in v1.0.1): every layer the inventory records as kept must exist on disk as its own file.

Plain language: v1.0.0 lost layers because several were saved under the same file name. Rebuilding the
scores could not reveal that, because a rebuild repeats the same steps. This check compares the inventory
with the files actually on disk and stops the release if any kept layer has no file of its own.

Run:  python code/check_harvest.py
"""
import csv
import glob
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import PROC, RAW, load_json  # noqa: E402


def main():
    on_disk = C = {}
    for mp in glob.glob(os.path.join(RAW, "layers", "*", "*.meta.json")):
        u = load_json(mp).get("url")
        C.setdefault(u, []).append(mp)
    shared = {u: m for u, m in C.items() if len(m) > 1}
    with open(os.path.join(PROC, "layer_inventory.csv"), newline="", encoding="utf-8") as f:
        kept = [r for r in csv.DictReader(f) if r["status"] == "kept"]
    missing = [r for r in kept if r["layer_url"] not in on_disk]
    print(f"kept layers in inventory: {len(kept)}  |  files on disk: {sum(len(m) for m in C.values())}  |  "
          f"kept layers without a file: {len(missing)}  |  URLs saved twice: {len(shared)}")
    if missing:
        for r in missing[:20]:
            print("  missing:", r["geoid"], r["layer_name"], r["layer_url"])
        sys.exit("Harvest check failed: some kept layers have no file of their own.")
    print("ALL DONE")


if __name__ == "__main__":
    main()
