"""Compare the Source Data values with the published Figs. 6e, 6f, 7c and 7h (vector graphics).

Reads sources/10.1038--s41467-026-78721-4.pdf (not committed), figure_points.csv (written by
extract_figure_points.py from the same PDF), the transcribed figure_*.csv and compare.csv (run
replay.py first). Writes:

* figure_comparison.csv: per panel and series, how many file values agree with the published marks.
  - Figs. 6e, 6f: the "Data" circles are a binned dot plot: every circle of a group sits at the
    centre of a bin (1 ps wide in 6e, 0.2 ns wide in 6f, bins starting at whole multiples of the
    width). A file value agrees when its bin holds as many published circles as file values.
    The plotted mean line and Min~Max bar are compared with the file's mean, minimum and maximum.
  - Figs. 7c, 7h: the line's vertices against the file's rows. A row agrees when a vertex within
    0.25 ns of its time has its height (to 0.3 H-bonds in 7c, 0.05 in 7h, about 0.12 and 0.22 pt)
    and a neighbouring vertex has the neighbouring row's height. The horizontal offset of the
    agreeing vertices is reported per drawn path.
* overlays/figure_6ef_replot.png, figure_7c_replot.png, figure_7h_replot.png (committed): the file
  values replotted with the positions measured from the published panels. They contain no part of
  the published figure (the article's licence, CC BY-NC-ND 4.0, does not allow sharing adapted
  material).
* sources/overlays_local/figure_<N>_overlay.png (not committed): the published panel, and the same
  panel with the file values drawn on top using the tick calibration of extract_figure_points.py.
"""

import csv
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pymupdf

import extract_figure_points as efp

HERE = Path(__file__).resolve().parent
PDF = HERE / "sources" / "10.1038--s41467-026-78721-4.pdf"
LOCAL = HERE / "sources" / "overlays_local"
TOL_7C, TOL_7H, WIN = 0.3, 0.05, 0.25     # H-bonds, H-bonds, ns
BIN = {"6e": 1.0, "6f": 0.2}
FILES = {"6e": "figure_6E.csv", "6f": "figure_6F.csv", "7c": "figure_7C.csv", "7h": "figure_7H.csv"}
GROUPS = ("OH AWCs", "PA matrix")
SERIES = ("OH AWCs", "HC6 AWCs", "IUP AWCs")
COLOURS = {"OH AWCs": "#3d57ff", "HC6 AWCs": "#b4681c", "IUP AWCs": "#8a6e6e"}


def read(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def calibrations(doc):
    cal = {}
    for name, p in efp.PANELS.items():
        ly, bx = efp.ticks(doc[p["page"]], p["frame"])
        cal[name] = (efp.axis(ly, efp.TICKS[name]["y"]), efp.axis(bx, efp.TICKS[name]["x"]))
    return cal


def summary_marks(page, panel):
    """Mean lines (stroke width 1.262) and Min~Max bars of a violin panel, in pt.

    The Min~Max bar is the longest vertical single stroke of the panel colour at the group's x
    (a second, shorter bar starts at the mean line and is not used)."""
    p = efp.PANELS[panel]
    x0, y0, x1, y1 = p["frame"]
    means, bars = [], []
    for g in page.get_drawings():
        if g["type"] != "s" or not efp.near(g.get("color"), p["colour"]) or len(g["items"]) != 1:
            continue
        it = g["items"][0]
        if it[0] != "l" or not (x0 < it[1].x < x1 and y0 < it[1].y < y1):
            continue
        a, b = it[1], it[2]
        if abs(g["width"] - 1.262) < 0.01 and abs(a.y - b.y) < 0.01:
            means.append(((a.x + b.x) / 2, a.y))
        if abs(a.x - b.x) < 0.01 and abs(a.y - b.y) > 10:
            bars.append((a.x, min(a.y, b.y), max(a.y, b.y)))
    longest = {}
    for x, top, bot in bars:
        key = round(x, 1)
        if key not in longest or bot - top > longest[key][2] - longest[key][1]:
            longest[key] = (x, top, bot)
    return sorted(means), sorted(longest.values())


def main():
    doc = pymupdf.open(PDF)
    cal = calibrations(doc)
    pts = read("figure_points.csv")
    comp = {(r["sheet"], r["cell"]): r for r in read("compare.csv")}
    out = []
    LOCAL.mkdir(parents=True, exist_ok=True)
    (HERE / "overlays").mkdir(exist_ok=True)

    # ------------------------------------------------------------------ Figs. 6e and 6f
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.6))
    for ax, panel in zip(axes, ("6e", "6f")):
        rows = read(FILES[panel])
        ya = cal[panel][0]
        means, bars = summary_marks(doc[efp.PANELS[panel]["page"]], panel)
        w = BIN[panel]
        for gi, g in enumerate(GROUPS):
            v = np.array([float(r[g]) for r in rows])
            dots = np.array([float(r["y_value"]) for r in pts if r["panel"] == panel and r["series"] == g])
            fb = Counter(np.floor(v / w + 1e-9).astype(int))
            pb = Counter(np.floor(dots / w).astype(int))
            agree = sum(n for b, n in fb.items() if pb.get(b, 0) == n)
            extra = sorted(set(pb) | set(fb))
            diff_bins = [(round((b + 0.5) * w, 2), pb.get(b, 0), fb.get(b, 0)) for b in extra if pb.get(b, 0) != fb.get(b, 0)]
            mean_pub = ya[0] * means[gi][1] + ya[1]
            lo_pub = ya[0] * bars[gi][2] + ya[1]
            hi_pub = ya[0] * bars[gi][1] + ya[1]
            unit = "ps" if panel == "6e" else "ns"
            note = (f"plotted mean {mean_pub:.2f} vs file mean {v.mean():.2f}; Min~Max {lo_pub:.2f} to {hi_pub:.2f} "
                    f"vs file {v.min():.2f} to {v.max():.2f}")
            if diff_bins:
                note += "; bins (centre, plotted, file) that differ: " + ", ".join(map(str, diff_bins))
            out.append(dict(panel=panel, series=g, plotted=len(dots), file_values=len(v), agree=agree,
                            tolerance=f"same {w:g} {unit} bin", note=note))
            # replot: published circles left of the group centre, file values (binned the same way) right
            xc = gi + 1
            levels = Counter(np.round(dots, 3))
            for lev, n in levels.items():
                ax.scatter(xc - 0.06 - 0.035 * np.arange(n), [lev] * n, s=14, facecolors="none",
                           edgecolors="0.45", linewidths=0.7, label="published circles (measured)" if (gi, lev) == (0, min(levels)) else None)
            for b, n in fb.items():
                ax.scatter(xc + 0.06 + 0.035 * np.arange(n), [(b + 0.5) * w] * n, s=14, color="red",
                           label="source data, binned the same way (reproduced)" if (gi, b) == (0, min(fb)) else None)
            ax.hlines(mean_pub, xc - 0.45, xc - 0.02, color="k", lw=1.5, label="published mean line" if gi == 0 else None)
            ax.hlines(v.mean(), xc + 0.02, xc + 0.45, color="red", lw=1.5, label="source-data mean" if gi == 0 else None)
            ax.vlines(xc - 0.02, lo_pub, hi_pub, color="k", lw=0.8, label="published Min~Max" if gi == 0 else None)
            ax.vlines(xc + 0.02, v.min(), v.max(), color="red", lw=0.8, label="source-data min to max" if gi == 0 else None)
        ax.set_xticks([1, 2], GROUPS)
        ax.set_xlim(0.3, 2.7)
        ax.set_ylim(*((28, 95) if panel == "6e" else (-2.5, 10)))
        ax.set_ylabel("Hydrogen bonds lifetime (ps)" if panel == "6e" else "Mean residence time (ns)")
        n_ok = sum(o["agree"] for o in out if o["panel"] == panel)
        ax.set_title(f"Fig. {panel}: {n_ok} of 200 source-data values fall in bins\n"
                     f"with the same number of published circles", fontsize=9)
        ax.legend(fontsize=6, loc="upper left")
    fig.suptitle("Figs. 6e, 6f replotted from the Source Data (sheets 'Figure 6E', 'Figure 6F'); "
                 "all 400 values reproduced by NumPy seed 42", fontsize=9)
    fig.tight_layout()
    fig.savefig(HERE / "overlays" / "figure_6ef_replot.png", dpi=130)
    plt.close(fig)

    # ------------------------------------------------------------------ Figs. 7c and 7h
    for panel in ("7c", "7h"):
        rows = read(FILES[panel])
        ya, xa = cal[panel]
        sheet = "Figure 7C" if panel == "7c" else "Figure 7H"
        fig, axes = plt.subplots(3, 1, figsize=(9, 8.4), gridspec_kw=dict(height_ratios=[2, 1.1, 1.1]))
        tot_ok = tot_n = 0
        for s in SERIES:
            tcol, vcol = f"Time (ns) ({s})", f"Number of hydrogen bonds ({s})"
            t = np.array([float(r[tcol]) for r in rows if r[tcol] != ""])
            v = np.array([float(r[vcol]) for r in rows if r[vcol] != ""])
            letter = {"OH AWCs": "G", "HC6 AWCs": "I", "IUP AWCs": "K"}[s]
            reproduced = np.array([comp.get((sheet, f"{letter}{r['sheet_row']}"), {}).get("claimed") == "1"
                                   for r in rows if r[vcol] != ""])
            pv = [r for r in pts if r["panel"] == panel and r["series"] == s]
            px = np.array([float(r["x_value"]) for r in pv])
            py = np.array([float(r["y_value"]) for r in pv])
            path = np.array([int(r["path"]) for r in pv])
            tol_y = TOL_7C if panel == "7c" else TOL_7H
            # a row agrees when some vertex k within WIN ns has |y_k - v_i| <= tol and its
            # neighbour also agrees with the neighbouring row (k+1 with i+1, or k-1 with i-1)
            ok = np.zeros(len(v), bool)
            dx_of = {}
            best_k = np.full(len(v), -1)
            for i in range(len(v)):
                cands = []
                for k in np.where(np.abs(px - t[i]) <= WIN)[0]:
                    if abs(py[k] - v[i]) > tol_y:
                        continue
                    err = [abs(py[k + 1] - v[i + 1])] if k + 1 < len(py) and i + 1 < len(v) else []
                    err += [abs(py[k - 1] - v[i - 1])] if k > 0 and i > 0 else []
                    if err and min(err) <= tol_y:
                        cands.append((abs(py[k] - v[i]) + min(err), k))
                if cands:
                    k = min(cands)[1]
                    ok[i] = True
                    best_k[i] = k
                    dx_of.setdefault(path[k], []).append(px[k] - t[i])
            shifts = "; ".join(f"path {p}: {len(d)} rows, plotted time minus file time median {np.median(d):+.3f} ns "
                               f"(range {min(d):+.3f} to {max(d):+.3f})" for p, d in sorted(dx_of.items()))
            dy_ok = np.abs(py[best_k[ok]] - v[ok])
            note = (f"{len(set(path))} path(s); {shifts}; largest |height difference| {dy_ok.max():.3f} H-bonds; "
                    f"{int((~ok).sum())} rows without a matching vertex"
                    + (f" (times {t[~ok].min():.3f}-{t[~ok].max():.3f} ns)" if (~ok).any() else ""))
            tol = f"±{tol_y} H-bonds, vertex within {WIN} ns"
            resid_x = np.arange(len(v))
            resid_y = np.full(len(v), np.nan)
            resid_y[ok] = py[best_k[ok]] - v[ok]
            tot_ok += int(ok.sum())
            tot_n += len(v)
            out.append(dict(panel=panel, series=s, plotted=len(px), file_values=len(v), agree=int(ok.sum()),
                            tolerance=tol, note=note + f"; {int(reproduced.sum())} of the file values reproduced by replay.py"))
            axes[0].plot(px, py, color="0.6", lw=2.2, label=f"published {s} (measured)")
            axes[0].plot(t, v, color=COLOURS[s], lw=0.5,
                         label=f"source data {s} ({int(reproduced.sum())} of {len(v)} reproduced)")
            axes[1].plot(resid_x, resid_y, ".", ms=1.5, color=COLOURS[s], label=s)
            resid_t = np.full(len(v), np.nan)
            resid_t[ok] = px[best_k[ok]] - t[ok]
            axes[2].plot(resid_x, resid_t, ".", ms=1.5, color=COLOURS[s], label=s)
        axes[0].set_xlabel("Time (ns)")
        axes[0].set_ylabel("Number of hydrogen bonds")
        axes[0].set_xlim(0, 10)
        axes[0].legend(fontsize=6, ncol=2, loc="upper right")
        axes[1].set_xlabel("row of the source-data series")
        axes[1].set_ylabel("published - file (H-bonds)")
        axes[1].legend(fontsize=6, markerscale=5)
        axes[2].set_xlabel("row of the source-data series")
        axes[2].set_ylabel("plotted time - file time (ns)")
        axes[2].legend(fontsize=6, markerscale=5)
        what = "water" if panel == "7c" else "NDMA"
        axes[0].set_title(f"Fig. {panel} ({what}): {tot_ok} of {tot_n} source-data values agree with a vertex of "
                          f"the published line ({out[-1]['tolerance']})", fontsize=9)
        fig.tight_layout()
        fig.savefig(HERE / "overlays" / f"figure_{panel}_replot.png", dpi=130)
        plt.close(fig)

    with open(HERE / "figure_comparison.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["panel", "series", "plotted", "file_values", "agree", "tolerance", "note"])
        w.writeheader()
        w.writerows(out)
    for o in out:
        print(f"Fig. {o['panel']} {o['series']}: {o['agree']} of {o['file_values']} agree ({o['tolerance']}); {o['note']}")

    # ------------------------------------------------------------------ local overlays (not committed)
    scale = 6.0
    for name, panels, clip in (("6ef", ("6e", "6f"), pymupdf.Rect(225, 185, 550, 320)),
                               ("7c", ("7c",), pymupdf.Rect(395, 55, 550, 195)),
                               ("7h", ("7h",), pymupdf.Rect(220, 350, 375, 485))):
        page = doc[efp.PANELS[panels[0]]["page"]]
        pix = page.get_pixmap(matrix=pymupdf.Matrix(scale, scale), clip=clip)
        img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3]
        fig, axes = plt.subplots(1, 2, figsize=(14, 14 * pix.height / pix.width / 2 + 0.6))
        for ax in axes:
            ax.imshow(img, extent=(clip.x0, clip.x1, clip.y1, clip.y0))
            ax.axis("off")
        axes[0].set_title("published")
        for panel in panels:
            ya, xa = cal[panel]
            rows = read(FILES[panel])
            to_y = lambda val: (val - ya[1]) / ya[0]
            if panel in ("6e", "6f"):
                x0, _, x1, _ = efp.PANELS[panel]["frame"]
                mid = (x0 + x1) / 2
                for gi, g in enumerate(GROUPS):
                    xs = [r for r in pts if r["panel"] == panel and r["series"] == g]
                    gx = np.median([float(r["x_pt"]) for r in xs])
                    v = np.array([float(r[g]) for r in rows])
                    axes[1].hlines(to_y(v), gx + 6, gx + 12, color="red", lw=0.4)
            else:
                for s in SERIES:
                    t = np.array([float(r[f"Time (ns) ({s})"]) for r in rows if r[f"Time (ns) ({s})"] != ""])
                    v = np.array([float(r[f"Number of hydrogen bonds ({s})"]) for r in rows if r[f"Time (ns) ({s})"] != ""])
                    axes[1].plot((t - xa[1]) / xa[0], to_y(v), color="red", lw=0.3)
        axes[1].set_title("with the source-data values drawn on top (red)")
        fig.tight_layout()
        fig.savefig(LOCAL / f"figure_{name}_overlay.png", dpi=110)
        plt.close(fig)


if __name__ == "__main__":
    main()
