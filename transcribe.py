"""Transcribe the Source Data sheets with reproduced values into CSV files.

Reads sources/41467_2026_78721_MOESM9_ESM.xlsx (the article's Source Data file, not committed) and
writes one CSV per sheet, keeping every data row and the sheet's own column headers:

    figure_6E.csv   sheet 'Figure 6E', D6:E105
    figure_6F.csv   sheet 'Figure 6F', D7:E106
    figure_7C.csv   sheet 'Figure 7C', F7:K656
    figure_7H.csv   sheet 'Figure 7H', F7:K1206
    figure_S37.csv  sheet 'Figure 37' (Supplementary Fig. 37), D6:G705

Each CSV starts with `sheet_row`, the workbook row of the values. Repeated headers ("Time (ns)")
get the name of the series that follows them. Values are written as Python repr of the stored
number, so the CSVs hold exactly what the workbook holds.
"""

import csv
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
XLSX = HERE / "sources" / "41467_2026_78721_MOESM9_ESM.xlsx"

SHEETS = {
    # out file: (sheet, header row, first data row, column letters)
    "figure_6E.csv": ("Figure 6E", 5, 6, "DE"),
    "figure_6F.csv": ("Figure 6F", 6, 7, "DE"),
    "figure_7C.csv": ("Figure 7C", 6, 7, "FGHIJK"),
    "figure_7H.csv": ("Figure 7H", 6, 7, "FGHIJK"),
    "figure_S37.csv": ("Figure 37", 5, 6, "DEFG"),
}


def main():
    wb = openpyxl.load_workbook(XLSX, data_only=True)
    for out, (sheet, hrow, r0, letters) in SHEETS.items():
        ws = wb[sheet]
        heads = [str(ws[f"{c}{hrow}"].value).strip() for c in letters]
        # "Time (ns)" columns take the name of the series to their right
        for i, h in enumerate(heads):
            if h == "Time (ns)":
                series = heads[i + 1]
                heads[i] = "Time (ns) " + series[series.find("("):]
        rows = []
        r = r0
        while any(ws[f"{c}{r}"].value is not None for c in letters):
            vals = [ws[f"{c}{r}"].value for c in letters]
            rows.append([r] + ["" if v is None else repr(float(v)) if isinstance(v, float) else str(v)
                               for v in vals])
            r += 1
        with open(HERE / out, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["sheet_row"] + heads)
            w.writerows(rows)
        print(f"{out}: sheet '{sheet}', rows {r0}-{r - 1} ({len(rows)} rows), columns {heads}")


if __name__ == "__main__":
    main()
