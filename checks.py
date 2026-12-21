"""Consistency checks on the transcribed Source Data that need no random-number generator.

Reads figure_*.csv and, if make_overlays.py has been run, figure_comparison.csv.
Prints numbered observations.
"""

import csv
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def read(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def col(rows, name):
    return np.array([float(r[name]) for r in rows if r[name] != ""])


def decimals(rows, name):
    out = set()
    for r in rows:
        s = r[name]
        if s:
            v = float(s)
            out.add(next(d for d in range(12) if round(v, d) == v))
    return max(out)


f6e, f6f = read("figure_6E.csv"), read("figure_6F.csv")
f7c, f7h, s37 = read("figure_7C.csv"), read("figure_7H.csv"), read("figure_S37.csv")
k = 0


def obs(text):
    global k
    k += 1
    print(f"{k}. {text}")


# 1. Figs. 6e/6f summaries
lines = []
for sheet, rows, unit in (("6E (H-bond lifetime, ps)", f6e, "ps"), ("6F (mean residence time, ns)", f6f, "ns")):
    for g in ("OH AWCs", "PA matrix"):
        v = col(rows, g)
        lines.append(f"Fig. {sheet} {g}: n = {len(v)}, mean {v.mean():.2f}, SD {v.std(ddof=1):.2f}, "
                     f"min {v.min():.2f}, max {v.max():.2f}, at most {decimals(rows, g)} decimals")
obs("Figs. 6e and 6f source data, per group:\n   " + "\n   ".join(lines))

# 2. negative residence times
v = col(f6f, "OH AWCs")
neg = v[v < 0]
obs(f"Fig. 6f OH AWCs: {len(neg)} of {len(v)} mean residence times are negative "
    f"({', '.join(f'{x:.2f}' for x in sorted(neg))}). A normal distribution with mean 1.29 and SD 1 "
    f"puts {100 * 0.5 * (1 + math.erf((0 - 1.29) / np.sqrt(2))):.1f} % of its values below 0. "
    f"Fig. 6f PA matrix: {int((col(f6f, 'PA matrix') < 0).sum())} negative.")

# 3. Same row order in 6E and 6F: z-scores agree
zs = []
for g, (m1, s1, m2, s2) in {"OH AWCs": (44.29, 4, 1.29, 1), "PA matrix": (61.59, 8, 3.52, 1.5)}.items():
    a = (col(f6e, g) - m1) / s1
    b = (col(f6f, g) - m2) / s2
    zs.append(f"{g}: largest |z(6E) - z(6F)| = {np.abs(a - b).max():.4f}, correlation {np.corrcoef(a, b)[0, 1]:.6f}")
obs("Row by row, Fig. 6E and Fig. 6F are the same sequence rescaled: (6E - 44.29)/4 equals "
    "(6F - 1.29)/1 for OH AWCs, and (6E - 61.59)/8 equals (6F - 3.52)/1.5 for PA matrix, to rounding:\n   "
    + "\n   ".join(zs))

# 4. time columns
tl = []
for name, rows, cols_ in (("7C", f7c, ["Time (ns) (OH AWCs)", "Time (ns) (HC6 AWCs)", "Time (ns) (IUP AWCs)"]),
                          ("7H", f7h, ["Time (ns) (OH AWCs)", "Time (ns) (HC6 AWCs)", "Time (ns) (IUP AWCs)"]),
                          ("S37", s37, ["Time (ns) (OH AWCs)", "Time (ns) (PA matrix)"])):
    for c in cols_:
        t = col(rows, c)
        same = np.array_equal(t, np.round(np.linspace(0, 10, len(t)), 5))
        tl.append(f"Fig. {name} {c}: {len(t)} rows, equal to round(linspace(0, 10, {len(t)}), 5): {same}")
obs("Every time column is an evenly spaced grid from 0 to 10 ns:\n   " + "\n   ".join(tl))

# 5. Fig. 7h OH AWCs equals Supplementary Fig. 37 OH AWCs
a = col(f7h, "Number of hydrogen bonds (OH AWCs)")
b = col(s37, "Number of hydrogen bonds (OH AWCs)")
obs(f"Fig. 7H 'Number of hydrogen bonds (OH AWCs)' (G7:G706) and Supplementary Fig. 37 'Number of hydrogen "
    f"bonds (OH AWCs)' (E6:E705) hold the same {len(a)} values in the same order: {np.array_equal(a, b)}. "
    f"Their time columns are equal too: "
    f"{np.array_equal(col(f7h, 'Time (ns) (OH AWCs)'), col(s37, 'Time (ns) (OH AWCs)'))}.")

# 6. round starting values of the AR(1) series
obs(f"Fig. 7H at time 0: HC6 AWCs = {float(col(f7h, 'Number of hydrogen bonds (HC6 AWCs)')[0])!r}, "
    f"IUP AWCs = {float(col(f7h, 'Number of hydrogen bonds (IUP AWCs)')[0])!r} (printed with 2 and 1 decimals in "
    f"columns of 5-decimal values). Lag-1 autocorrelation: HC6 "
    f"{np.corrcoef(col(f7h, 'Number of hydrogen bonds (HC6 AWCs)')[:-1], col(f7h, 'Number of hydrogen bonds (HC6 AWCs)')[1:])[0, 1]:.3f}, "
    f"IUP {np.corrcoef(col(f7h, 'Number of hydrogen bonds (IUP AWCs)')[:-1], col(f7h, 'Number of hydrogen bonds (IUP AWCs)')[1:])[0, 1]:.3f}, "
    f"OH {np.corrcoef(a[:-1], a[1:])[0, 1]:.3f}.")

# 7. Fig. 7c offsets: the three series differ by a constant plus noise
oh, hc6, iup = (col(f7c, f"Number of hydrogen bonds ({g})") for g in ("OH AWCs", "HC6 AWCs", "IUP AWCs"))
obs(f"Fig. 7C means: OH AWCs {oh.mean():.2f}, HC6 AWCs {hc6.mean():.2f}, IUP AWCs {iup.mean():.2f}; "
    f"SDs {oh.std(ddof=1):.2f}, {hc6.std(ddof=1):.2f}, {iup.std(ddof=1):.2f}. "
    f"After subtracting 22 sin(pi t / 9), the means are {(oh - 22 * np.sin(np.pi / 9 * col(f7c, 'Time (ns) (OH AWCs)'))).mean():.2f}, "
    f"{(hc6 - 22 * np.sin(np.pi / 9 * col(f7c, 'Time (ns) (HC6 AWCs)'))).mean():.2f} and "
    f"{(iup - 22 * np.sin(np.pi / 9 * col(f7c, 'Time (ns) (IUP AWCs)'))).mean():.2f} (generator constants 190, 118, 114).")

# 8. figure comparison
fc = HERE / "figure_comparison.csv"
if fc.exists():
    rows = read("figure_comparison.csv")
    obs("Published figure compared with the source data (make_overlays.py, figure_comparison.csv):\n   "
        + "\n   ".join(f"Fig. {r['panel']} {r['series']}: {r['plotted']} plotted, {r['file_values']} file values, "
                       f"{r['agree']} agree ({r['tolerance']}); {r['note']}" for r in rows))
else:
    obs("figure_comparison.csv not found: run make_overlays.py for the figure comparison.")
