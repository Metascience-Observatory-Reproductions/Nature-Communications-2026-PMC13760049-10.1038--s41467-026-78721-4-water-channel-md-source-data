"""Print the README's tables from compare.csv, blocks.csv and figure_comparison.csv (markdown)."""

import csv
from collections import OrderedDict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


comp = read("compare.csv")
blocks = read("blocks.csv")

print("### Published vs generated\n")
print("| sheet | column | cell | published | generated (rounded as printed) |")
print("|---|---|---|---|---|")
groups = OrderedDict()
for r in comp:
    groups.setdefault((r["sheet"], r["column"]), []).append(r)
for (sheet, column), rows in groups.items():
    claimed = [r for r in rows if r["claimed"] == "1"]
    dec = 2 if sheet in ("Figure 6E", "Figure 6F") else 5
    for r in claimed[:1] + claimed[-1:]:
        print(f"| {sheet} | {column} | {r['cell']} | {float(r['published']):.{dec}f} | "
              f"{round(float(r['generated']), dec):.{dec}f} |")

print("\n### Blocks by seed\n")
print("| seed | generator | blocks | cells | draws used | where |")
print("|---|---|---|---|---|---|")
by_seed = OrderedDict()
for b in blocks:
    by_seed.setdefault(b["seed"], []).append(b)
tot_b = tot_c = 0
for seed, bl in by_seed.items():
    n = sum(int(b["n"]) for b in bl)
    draws = sorted(set(b["draws"] for b in bl), key=lambda d: int(d.split("-")[0]))
    where = "; ".join(f"{b['sheet']} {b['column'].replace('Number of hydrogen bonds ', '')} {b['cells']}" for b in bl)
    print(f"| {seed} | {bl[0]['generator']} | {len(bl)} | {n:,} | {', '.join(draws)} | {where} |")
    tot_b += len(bl)
    tot_c += n
print(f"| total | | {tot_b} | {tot_c:,} | | |")

print("\n### Figure comparison\n")
print("| panel | series | plotted | file values | agree | tolerance |")
print("|---|---|---|---|---|---|")
for r in read("figure_comparison.csv"):
    print(f"| Fig. {r['panel']} | {r['series']} | {r['plotted']} | {r['file_values']} | {r['agree']} | {r['tolerance']} |")
