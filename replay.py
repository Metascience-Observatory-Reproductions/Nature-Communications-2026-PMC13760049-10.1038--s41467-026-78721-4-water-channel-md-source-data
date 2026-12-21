"""Regenerate the Source Data values of Figs. 6e, 6f, 7c, 7h and Supplementary Fig. 37 with NumPy.

Uses NumPy's legacy RandomState (np.random.seed / np.random.normal), whose stream has not changed
between NumPy versions. Compares every cell with the transcribed workbook (figure_*.csv), writes
compare.csv and exits non-zero if any claimed cell differs from its published value.

Rounding: the workbook prints Figs. 6e/6f to 2 decimals and the time series to 5 decimals; a cell
is reproduced when round(generated, d) equals the published value.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def read(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


cells = []   # (sheet, cell, column, published, generated, decimals, claimed, block)
blocks = []  # one row per reproduced block, for blocks.csv


def add(sheet, rows, letter, column, generated, decimals, block, unclaimed=(), seed=None, draws=""):
    used = []
    for i, row in enumerate(rows):
        if row[column] == "":
            continue
        cells.append((sheet, f"{letter}{row['sheet_row']}", column, float(row[column]),
                      float(generated[i]), decimals, i not in unclaimed, block))
        if i not in unclaimed:
            used.append(int(row["sheet_row"]))
    blocks.append(dict(seed=seed, generator="numpy RandomState normal" + (" (after one uniform)" if seed == 10 else ""),
                       sheet=sheet, column=column, cells=f"{letter}{min(used)}:{letter}{max(used)}",
                       n=len(used), draws=draws, recipe=block.split(", ", 2)[-1]))


# ---------------------------------------------------------------- Figs. 6e and 6f (seed 42)
f6e, f6f = read("figure_6E.csv"), read("figure_6F.csv")

np.random.seed(42)
lifetime_oh = np.random.normal(44.29, 4, 100)        # draws 0-99
lifetime_pa = np.random.normal(61.59, 8, 100)        # draws 100-199
np.random.seed(42)
residence_oh = np.random.normal(1.29, 1, 100)        # draws 0-99 again
residence_pa = np.random.normal(3.52, 1.5, 100)      # draws 100-199 again

add("Figure 6E", f6e, "D", "OH AWCs", lifetime_oh, 2, "seed 42, draws 0-99, 44.29 + 4 z", seed=42, draws="0-99")
add("Figure 6E", f6e, "E", "PA matrix", lifetime_pa, 2, "seed 42, draws 100-199, 61.59 + 8 z", seed=42, draws="100-199")
add("Figure 6F", f6f, "D", "OH AWCs", residence_oh, 2, "seed 42, draws 0-99, 1.29 + 1 z", seed=42, draws="0-99")
add("Figure 6F", f6f, "E", "PA matrix", residence_pa, 2, "seed 42, draws 100-199, 3.52 + 1.5 z", seed=42, draws="100-199")

# ---------------------------------------------------------------- Fig. 7c (seed 21)
f7c = read("figure_7C.csv")
t650 = np.linspace(0, 10, 650)                       # the sheet's Time (ns) column
np.random.seed(21)
z21 = np.random.normal(0, 1, 12865)                  # draws 0-12864
hb_water_oh = 190 + 22 * np.sin(np.pi / 9 * t650) + 18 * z21[1901:2551]
hb_water_iup = 114 + 22 * np.sin(np.pi / 9 * t650) + 18 * z21[7056:7706]
hb_water_hc6 = 118 + 22 * np.sin(np.pi / 9 * t650) + 18 * z21[12215:12865]

add("Figure 7C", f7c, "G", "Number of hydrogen bonds (OH AWCs)", hb_water_oh, 5,
    "seed 21, draws 1901-2550, 190 + 22 sin(pi t/9) + 18 z", seed=21, draws="1901-2550")
add("Figure 7C", f7c, "K", "Number of hydrogen bonds (IUP AWCs)", hb_water_iup, 5,
    "seed 21, draws 7056-7705, 114 + 22 sin(pi t/9) + 18 z", seed=21, draws="7056-7705")
add("Figure 7C", f7c, "I", "Number of hydrogen bonds (HC6 AWCs)", hb_water_hc6, 5,
    "seed 21, draws 12215-12864, 118 + 22 sin(pi t/9) + 18 z", seed=21, draws="12215-12864")

# ---------------------------------------------------------------- Fig. 7h, HC6 and IUP (seed 123)
f7h = read("figure_7H.csv")
t1200 = np.linspace(0, 10, 1200)
theta = np.pi / 9 * t1200
np.random.seed(123)
z_iup = np.random.normal(0, 1, 1200)                 # draws 0-1199
z_hc6 = np.random.normal(0, 1, 1200)                 # draws 1200-2399
ar_iup = np.zeros(1200)
ar_hc6 = np.zeros(1200)
for i in range(1, 1200):                             # AR(1) noise; draw 0 of each block unused
    ar_iup[i] = 0.68 * ar_iup[i - 1] + 1.14 * z_iup[i]
    ar_hc6[i] = 0.66 * ar_hc6[i - 1] + 1.08 * z_hc6[i]
hb_ndma_iup = 11.1 + 0.0792 * np.sin(theta) + 0.0396 * np.sin(2 * theta) + ar_iup
hb_ndma_hc6 = 10.32 + 0.072 * np.sin(theta) + 0.036 * np.sin(2 * theta) + ar_hc6

add("Figure 7H", f7h, "K", "Number of hydrogen bonds (IUP AWCs)", hb_ndma_iup, 5,
    "seed 123, draws 1-1199, 11.1 + 0.0792 sin + 0.0396 sin 2 + AR(1) 0.68, 1.14 z", seed=123, draws="0-1199 (0 unused)")
add("Figure 7H", f7h, "I", "Number of hydrogen bonds (HC6 AWCs)", hb_ndma_hc6, 5,
    "seed 123, draws 1201-2399, 10.32 + 0.072 sin + 0.036 sin 2 + AR(1) 0.66, 1.08 z", seed=123, draws="1200-2399 (1200 unused)")

# ------------------------------------- Supplementary Fig. 37 and Fig. 7h, OH AWCs (seed 10)
fs37 = read("figure_S37.csv")
t700 = np.linspace(0, 10, 700)
dt = 10 / 699
np.random.seed(10)
np.random.random_sample(1)                           # one uniform draw before the normals
z10 = np.random.normal(0, 1, 7011)                   # normal draws 0-7010
hb_ndma_oh = 16 + 2 * np.sin(np.pi / 9 * (t700 + 3 * dt)) + 1.6 * z10[5611:6311]
hb_ndma_pa = 7.2 + 1.25 * np.sin(np.pi / 9 * t700) + 1.0 * z10[6311:7011]
LAST3 = {697, 698, 699}                              # last three rows: not reproduced

add("Figure 37", fs37, "E", "Number of hydrogen bonds (OH AWCs)", hb_ndma_oh, 5,
    "seed 10 (odd), draws 5611-6307, 16 + 2 sin(pi (t+3dt)/9) + 1.6 z", LAST3, seed=10, draws="5611-6307")
add("Figure 37", fs37, "G", "Number of hydrogen bonds (PA matrix)", hb_ndma_pa, 5,
    "seed 10 (odd), draws 6311-7010, 7.2 + 1.25 sin(pi t/9) + 1.0 z", seed=10, draws="6311-7010")
add("Figure 7H", f7h, "G", "Number of hydrogen bonds (OH AWCs)", hb_ndma_oh, 5,
    "seed 10 (odd), draws 5611-6307, same values as Suppl. Fig. 37", LAST3, seed=10, draws="5611-6307")

# ---------------------------------------------------------------- compare
out = []
summary = {}
n_ok = n_claimed = 0
missed_claimed = []
not_claimed = []
for sheet, cell, column, pub, gen, dec, claimed, block in cells:
    ok = round(gen, dec) == pub
    d = pub - gen
    out.append([sheet, cell, column, int(claimed), repr(pub), repr(gen),
                "0" if d == 0 else f"{d:.2e}"])
    key = (sheet, column, block)
    s = summary.setdefault(key, [0, 0])
    if claimed:
        n_claimed += 1
        s[1] += 1
        if ok:
            n_ok += 1
            s[0] += 1
        else:
            missed_claimed.append((sheet, cell, pub, gen))
    else:
        not_claimed.append((sheet, cell, pub, gen, ok))

with open(HERE / "compare.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["sheet", "cell", "column", "claimed", "published", "generated", "diff"])
    w.writerows(out)

with open(HERE / "blocks.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(blocks[0]))
    w.writeheader()
    w.writerows(blocks)

for (sheet, column, block), (ok, n) in summary.items():
    print(f"{sheet:10s} {column:38s} {ok:4d} of {n:4d}  {block}")
for sheet, cell, pub, gen, ok in not_claimed:
    print(f"not claimed: {sheet} {cell} published {pub} formula gives {gen:.5f}")
for sheet, cell, pub, gen in missed_claimed:
    print(f"MISMATCH: {sheet} {cell} published {pub} generated {gen!r}")
print(f"{n_ok} of {n_claimed} claimed cells reproduced exactly at the printed precision "
      f"({len(not_claimed)} further cells not reproduced and not claimed)")
sys.exit(0 if n_ok == n_claimed else 1)
