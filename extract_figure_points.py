"""Read the plotted points of Figs. 6e, 6f, 7c and 7h from the article PDF (vector graphics).

Reads sources/10.1038--s41467-026-78721-4.pdf (not committed; the article PDF from the PMC Open
Access dataset) and writes figure_points.csv.

* Axis calibration: the tick marks are read from the PDF (short black strokes on the plot frame).
  The tick labels in this PDF are drawn as outlines, not text, so their values are written below
  in TICKS, in the order the ticks appear from top to bottom (y) or left to right (x), as printed
  on the figure. Each axis is the straight line through its (tick position, label) pairs. Nothing
  is fitted to the data.
* Figs. 6e and 6f: every data circle (a closed 4-curve path about 4.4 pt wide in the panel's
  stroke colour) inside the plot frame, minus the legend symbol, de-duplicated (most circles are
  drawn twice, as fill and as outline). Its centre gives the value. Circles left of the frame's
  middle belong to "OH AWCs", right of it to "PA matrix".
* Figs. 7c and 7h: the vertices of each coloured polyline, in drawing order. A series drawn as
  several consecutive paths is joined (shared end points counted once); `path` numbers the paths.
  Only straight segments are read: where the PDF replaces a run of vertices by one curve segment,
  only the curve's end point is kept.
"""

import csv
from pathlib import Path

import numpy as np
import pymupdf

HERE = Path(__file__).resolve().parent
PDF = HERE / "sources" / "10.1038--s41467-026-78721-4.pdf"

# panel: page index, plot frame (x0, y0, x1, y1) in PDF points
PANELS = {
    "6e": dict(page=7, frame=(260.44, 197.09, 376.21, 307.86), kind="dots",
               colour=(0.0, 0.0706, 0.5176), legend=(300, 195, 345, 222)),
    "6f": dict(page=7, frame=(422.95, 197.13, 539.42, 308.38), kind="dots",
               colour=(0.5059, 0.4039, 0.4039), legend=(460, 210, 472, 224)),
    "7c": dict(page=8, frame=(427.09, 68.34, 538.99, 174.06), kind="lines",
               series={"OH AWCs": (0.239, 0.341, 1.0), "HC6 AWCs": (0.706, 0.408, 0.11),
                       "IUP AWCs": (0.541, 0.431, 0.431)}),
    "7h": dict(page=8, frame=(252.79, 361.92, 366.91, 465.0), kind="lines",
               series={"OH AWCs": (0.239, 0.341, 1.0), "HC6 AWCs": (0.706, 0.408, 0.11),
                       "IUP AWCs": (0.541, 0.431, 0.431)}),
}

# tick labels as printed on the figure: y from top to bottom, x from left to right
TICKS = {
    "6e": dict(y=[90, 80, 70, 60, 50, 40, 30], x=None),
    "6f": dict(y=[10, 8, 6, 4, 2, 0, -2], x=None),
    "7c": dict(y=[300, 250, 200, 150, 100, 50], x=[0, 2, 4, 6, 8]),
    "7h": dict(y=[22, 18, 14, 10, 6, 2], x=[0, 2, 4, 6, 8, 10]),
}


def near(c1, c2, tol=0.01):
    return c1 is not None and all(abs(a - b) < tol for a, b in zip(c1, c2))


def ticks(page, frame):
    """Positions of the short black tick strokes on the left and bottom edges of the frame."""
    x0, y0, x1, y1 = frame
    left, bottom = set(), set()
    for g in page.get_drawings():
        if g["type"] != "s" or not g.get("color") or max(g["color"]) > 0.01:
            continue
        for it in g["items"]:
            if it[0] != "l":
                continue
            a, b = it[1], it[2]
            if abs(a.y - b.y) < 0.01 and abs(a.x - b.x) < 4 and min(abs(a.x - x0), abs(b.x - x0)) < 0.3 \
                    and y0 - 1 < a.y < y1 + 1:
                left.add(round(a.y, 2))
            if abs(a.x - b.x) < 0.01 and abs(a.y - b.y) < 4 and min(abs(a.y - y1), abs(b.y - y1)) < 0.5 \
                    and x0 - 1 < a.x < x1 + 1:
                bottom.add(round(a.x, 2))
    return sorted(left), sorted(bottom)


def axis(positions, labels):
    if labels is None:
        return None
    assert len(positions) == len(labels), (positions, labels)
    slope, icept = np.polyfit(positions, labels, 1)
    resid = np.abs(np.polyval([slope, icept], positions) - labels).max()
    return slope, icept, resid


def main():
    doc = pymupdf.open(PDF)
    rows = []
    calib = []
    for name, p in PANELS.items():
        page = doc[p["page"]]
        x0, y0, x1, y1 = p["frame"]
        ly, bx = ticks(page, p["frame"])
        ya = axis(ly, TICKS[name]["y"])
        xa = axis(bx, TICKS[name]["x"])
        calib.append((name, ly, ya, bx, xa))
        if p["kind"] == "dots":
            centres = []
            lx0, ly0, lx1, ly1 = p["legend"]
            for g in page.get_drawings():
                r = g["rect"]
                if not (abs(r.width - 4.4) < 0.3 and abs(r.height - 4.4) < 0.3):
                    continue
                if [it[0] for it in g["items"]] != ["c", "c", "c", "c"] or not near(g.get("color"), p["colour"]):
                    continue
                cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
                if not (x0 < cx < x1 and y0 < cy < y1) or (lx0 < cx < lx1 and ly0 < cy < ly1):
                    continue
                if any(abs(cx - a) < 0.05 and abs(cy - b) < 0.05 for a, b in centres):
                    continue
                centres.append((cx, cy))
            mid = (x0 + x1) / 2
            for cx, cy in sorted(centres, key=lambda c: (c[0] > mid, c[1])):
                series = "OH AWCs" if cx < mid else "PA matrix"
                rows.append([name, series, "", "", round(cx, 3), round(cy, 3), "",
                             round(ya[0] * cy + ya[1], 4)])
        else:
            for series, colour in p["series"].items():
                pts = []
                path_of = []
                for g in page.get_drawings():
                    if g["type"] != "s" or not near(g.get("color"), colour, 0.002) or len(g["items"]) < 50:
                        continue
                    r = g["rect"]
                    if not (x0 - 1 < r.x0 and r.x1 < x1 + 1 and y0 - 1 < r.y0 and r.y1 < y1 + 1):
                        continue
                    seg = [(it[1].x, it[1].y) for it in g["items"] if it[0] == "l"]
                    seg.append((g["items"][-1][2].x, g["items"][-1][2].y))
                    if pts and abs(pts[-1][0] - seg[0][0]) < 1e-3 and abs(pts[-1][1] - seg[0][1]) < 1e-3:
                        seg = seg[1:]
                    path_of.extend([len(set(path_of)) + 1] * len(seg))
                    pts.extend(seg)
                for i, (px, py) in enumerate(pts):
                    rows.append([name, series, path_of[i], i, round(px, 3), round(py, 3),
                                 round(xa[0] * px + xa[1], 5), round(ya[0] * py + ya[1], 4)])
    with open(HERE / "figure_points.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["panel", "series", "path", "vertex", "x_pt", "y_pt", "x_value", "y_value"])
        w.writerows(rows)
    for name, ly, ya, bx, xa in calib:
        print(f"Fig. {name}: y ticks at {ly} pt = {TICKS[name]['y']}; "
              f"{ya[0]:.5f} per pt, largest tick misfit {ya[2]:.4f}")
        if xa:
            print(f"          x ticks at {bx} pt = {TICKS[name]['x']}; "
                  f"{xa[0]:.6f} per pt, largest tick misfit {xa[2]:.5f}")
    counts = {}
    for r in rows:
        counts[(r[0], r[1])] = counts.get((r[0], r[1]), 0) + 1
    for (panel, series), n in counts.items():
        print(f"Fig. {panel} {series}: {n} plotted points")


if __name__ == "__main__":
    main()
