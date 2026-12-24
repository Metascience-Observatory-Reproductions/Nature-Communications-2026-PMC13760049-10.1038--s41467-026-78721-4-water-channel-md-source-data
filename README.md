# Reproducing data in "Hydroxy artificial water channels enable ultraselective reverse osmosis membranes for N-nitrosamine removal in water reuse" with a random number generator

**Summary**

- 6,844 Source Data cells equal NumPy legacy generator output to every printed digit: all 400 per-sample values of Figs. 6e/6f, all 1,950 hydrogen-bond counts of Fig. 7c, all 2,400 HC6/IUP counts of Fig. 7h, and 697 of 700 OH AWCs counts of Fig. 7h, repeated in Supplementary Fig. 37 beside its 700 PA matrix counts.
- Figs. 6e/6f are `np.random.seed(42)` normal draws with two-decimal means and round SDs (44.29 + 4z, 61.59 + 8z ps; 1.29 + 1z, 3.52 + 1.5z ns). The time series are a sine wave plus scaled normal draws from seeds 21 and 10; the Fig. 7h HC6 and IUP series are two sine terms plus AR(1) noise built from seed-123 normal draws.
- The paper presents these values as molecular dynamics (MD) results: "The lifetime of H-bonds formed during water molecule transport in OH AWCs and the PA matrix (the sample size for the data is n = 100)" (Fig. 6 caption). It says nothing about random numbers.
- The published panels plot these values: all 400 Fig. 6e/6f circles, and 5,044 of 5,050 Fig. 7c/7h line vertices.
- The Results interpret a property of the draws: "the mean residence time of water molecules in OH AWCs exhibited negative values"; 11 of the 100 N(1.29, 1) draws in Fig. 6f are negative.

## Paper

Zhiwei Qiu, Jiansuxuan Chen, Chuyang Y. Tang, Ruobin Dai, Zhiwei Wang. "Hydroxy artificial water channels enable ultraselective reverse osmosis membranes for N-nitrosamine removal in water reuse". *Nature Communications* 17, 11670 (2026). DOI: [10.1038/s41467-026-78721-4](https://doi.org/10.1038/s41467-026-78721-4). Europe PMC: [PMC13760049](https://europepmc.org/article/PMC/PMC13760049).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** They are in the article's Source Data file, `41467_2026_78721_MOESM9_ESM.xlsx` ([PMC Open Access copy](https://pmc-oa-opendata.s3.amazonaws.com/PMC13760049.1/41467_2026_78721_MOESM9_ESM.xlsx); also linked as "Source Data" from the article at https://doi.org/10.1038/s41467-026-78721-4). The cells:
   - sheet `Figure 6E`, columns `OH AWCs` and `PA matrix`, cells D6:E105;
   - sheet `Figure 6F`, columns `OH AWCs` and `PA matrix`, cells D7:E106;
   - sheet `Figure 7C`, columns `Number of hydrogen bonds (OH AWCs)`, `(HC6 AWCs)`, `(IUP AWCs)`, cells G7:G656, I7:I656, K7:K656;
   - sheet `Figure 7H`, the same three column names, cells G7:G706, I7:I1206, K7:K1206;
   - sheet `Figure 37` (Supplementary Fig. 37), columns `Number of hydrogen bonds (OH AWCs)` and `(PA matrix)`, cells E6:E705 and G6:G705.

   `figure_6E.csv`, `figure_6F.csv`, `figure_7C.csv`, `figure_7H.csv` and `figure_S37.csv` in this repository are transcriptions of those sheets (every data row, with the time columns), with the workbook row in `sheet_row`.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Nature-Communications-2026-PMC13760049-10.1038--s41467-026-78721-4-water-channel-md-source-data.git
   cd Nature-Communications-2026-PMC13760049-10.1038--s41467-026-78721-4-water-channel-md-source-data
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay needs only NumPy. It uses NumPy's legacy `RandomState` (`np.random.seed`, `np.random.normal`), whose stream has not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Figure 6E  OH AWCs                                 100 of  100  seed 42, draws 0-99, 44.29 + 4 z
   Figure 6E  PA matrix                               100 of  100  seed 42, draws 100-199, 61.59 + 8 z
   Figure 6F  OH AWCs                                 100 of  100  seed 42, draws 0-99, 1.29 + 1 z
   Figure 6F  PA matrix                               100 of  100  seed 42, draws 100-199, 3.52 + 1.5 z
   Figure 7C  Number of hydrogen bonds (OH AWCs)      650 of  650  seed 21, draws 1901-2550, 190 + 22 sin(pi t/9) + 18 z
   Figure 7C  Number of hydrogen bonds (IUP AWCs)     650 of  650  seed 21, draws 7056-7705, 114 + 22 sin(pi t/9) + 18 z
   Figure 7C  Number of hydrogen bonds (HC6 AWCs)     650 of  650  seed 21, draws 12215-12864, 118 + 22 sin(pi t/9) + 18 z
   Figure 7H  Number of hydrogen bonds (IUP AWCs)    1200 of 1200  seed 123, draws 1-1199, 11.1 + 0.0792 sin + 0.0396 sin 2 + AR(1) 0.68, 1.14 z
   Figure 7H  Number of hydrogen bonds (HC6 AWCs)    1200 of 1200  seed 123, draws 1201-2399, 10.32 + 0.072 sin + 0.036 sin 2 + AR(1) 0.66, 1.08 z
   Figure 37  Number of hydrogen bonds (OH AWCs)      697 of  697  seed 10 (odd), draws 5611-6307, 16 + 2 sin(pi (t+3dt)/9) + 1.6 z
   Figure 37  Number of hydrogen bonds (PA matrix)    700 of  700  seed 10 (odd), draws 6311-7010, 7.2 + 1.25 sin(pi t/9) + 1.0 z
   Figure 7H  Number of hydrogen bonds (OH AWCs)      697 of  697  seed 10 (odd), draws 5611-6307, same values as Suppl. Fig. 37
   not claimed: Figure 37 E703 published 15.82345 formula gives 15.48212
   not claimed: Figure 37 E704 published 18.93402 formula gives 18.41006
   not claimed: Figure 37 E705 published 18.19766 formula gives 10.86180
   not claimed: Figure 7H G704 published 15.82345 formula gives 15.48212
   not claimed: Figure 7H G705 published 18.93402 formula gives 18.41006
   not claimed: Figure 7H G706 published 18.19766 formula gives 10.86180
   6844 of 6844 claimed cells reproduced exactly at the printed precision (6 further cells not reproduced and not claimed)
   ```
   Success is the last line `6844 of 6844 ...` and exit status 0. The script writes `compare.csv` with the published value, the exact generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** Paste into a plain Python session:
   ```python
   import numpy as np
   np.random.seed(42)
   lifetime_oh = np.random.normal(44.29, 4, 100)
   print(np.round(lifetime_oh[:4], 2))
   np.random.seed(21)
   z = np.random.normal(0, 1, 2551)
   t = np.linspace(0, 10, 650)
   print(np.round(190 + 22 * np.sin(np.pi / 9 * t[:3]) + 18 * z[1901:1904], 5))
   ```
   It prints `[46.28 43.74 46.88 50.38]` and `[194.77922 220.28878 185.78608]`. In the Source Data file:

   | printed | cell |
   |---|---|
   | 46.28, 43.74, 46.88, 50.38 | sheet `Figure 6E`, D6, D7, D8, D9 (OH AWCs H-bond lifetimes) |
   | 194.77922, 220.28878, 185.78608 | sheet `Figure 7C`, G7, G8, G9 (number of hydrogen bonds, OH AWCs, at 0, 0.01541 and 0.03082 ns) |

## Dataset

The workbook has one sheet per panel. The reproduced sheets are MD results:

- Fig. 6 caption: "e The lifetime of H-bonds formed during water molecule transport in OH AWCs and the PA matrix (the sample size for the data is n = 100). f The mean residence time of water molecules during transport in OH AWCs and the PA matrix (the sample size for the data is n = 100)."
- Fig. 7 caption: "c–f Comparison of the number of hydrogen bonds (H-bonds) formed during water transport in OH AWCs, HC6 AWCs, and IUP AWCs" and "h–k Comparison of the number of H-bonds formed during NDMA transport in OH AWCs, HC6 AWCs, and IUP AWCs".
- Supplementary Information: "Supplementary Fig. 37. Number of hydrogen bonds formed during N-nitrosodimethylamine (NDMA) transport in hydroxy artificial water channels (OH AWCs) and the polyamide (PA) matrix."
- Methods, "MD simulations": "their diffusion behaviors in OH AWCs, HC6 AWCs, IUP AWCs, the PA matrix, and the AWCM (OH AWCs-PA hybrid system) were studied via MD simulations, and a detailed description of the MD simulation procedure was provided in Supplementary Method 8." Supplementary Method 8 describes LAMMPS runs with "a time step of 1 fs and a total simulation time of 100 ns" and states: "The number of H-bonds was calculated as a function of time to evaluate the dynamic H-bonds network during water permeation."
- Results: "Notably, the mean residence time of water molecules in OH AWCs exhibited negative values, which, according to Markov chain theory" (refs. 44, 45) "indicates the non-locality and collective behavior of water molecule transport."

Nothing in the article or Supplementary Method 8 says any value was drawn from a random-number generator.

## Finding

The complete program below generates every reproduced cell. It is NumPy (the stream is NumPy's legacy `RandomState`); `t` is the sheet's time column.

```python
import numpy as np

# ---- Figs. 6e and 6f: per-sample values, n = 100 per group ----
np.random.seed(42)
lifetime_oh = np.round(np.random.normal(44.29, 4, 100), 2)    # 'Figure 6E' D6:D105, OH AWCs (ps)
lifetime_pa = np.round(np.random.normal(61.59, 8, 100), 2)    # 'Figure 6E' E6:E105, PA matrix (ps)
np.random.seed(42)                                            # the same seed again
residence_oh = np.round(np.random.normal(1.29, 1, 100), 2)    # 'Figure 6F' D7:D106, OH AWCs (ns)
residence_pa = np.round(np.random.normal(3.52, 1.5, 100), 2)  # 'Figure 6F' E7:E106, PA matrix (ns)

# ---- Fig. 7c: number of H-bonds during water transport, 650 times from 0 to 10 ns ----
t = np.linspace(0, 10, 650)
wave = 22 * np.sin(np.pi / 9 * t)
np.random.seed(21)
z = np.random.normal(0, 1, 12865)
water_oh = np.round(190 + wave + 18 * z[1901:2551], 5)        # 'Figure 7C' G7:G656
water_iup = np.round(114 + wave + 18 * z[7056:7706], 5)       # 'Figure 7C' K7:K656
water_hc6 = np.round(118 + wave + 18 * z[12215:12865], 5)     # 'Figure 7C' I7:I656

# ---- Fig. 7h, HC6 and IUP AWCs: number of H-bonds during NDMA transport, 1200 times ----
t = np.linspace(0, 10, 1200)
theta = np.pi / 9 * t
np.random.seed(123)
z_iup = np.random.normal(0, 1, 1200)
z_hc6 = np.random.normal(0, 1, 1200)
noise_iup = np.zeros(1200)
noise_hc6 = np.zeros(1200)
for i in range(1, 1200):                                      # AR(1) noise, starting from 0
    noise_iup[i] = 0.68 * noise_iup[i - 1] + 1.14 * z_iup[i]
    noise_hc6[i] = 0.66 * noise_hc6[i - 1] + 1.08 * z_hc6[i]
ndma_iup = np.round(11.1 + 0.0792 * np.sin(theta) + 0.0396 * np.sin(2 * theta) + noise_iup, 5)  # 'Figure 7H' K7:K1206
ndma_hc6 = np.round(10.32 + 0.072 * np.sin(theta) + 0.036 * np.sin(2 * theta) + noise_hc6, 5)   # 'Figure 7H' I7:I1206

# ---- Supplementary Fig. 37 (OH AWCs also in Fig. 7h): NDMA H-bonds, 700 times ----
t = np.linspace(0, 10, 700)
dt = 10 / 699
np.random.seed(10)
np.random.random_sample(1)                                    # one uniform draw first
z = np.random.normal(0, 1, 7011)
ndma_oh = np.round(16 + 2 * np.sin(np.pi / 9 * (t + 3 * dt)) + 1.6 * z[5611:6311], 5)
# ndma_oh[0:697]: 'Figure 37' E6:E702 and 'Figure 7H' G7:G703 (the last 3 rows differ)
ndma_pa = np.round(7.2 + 1.25 * np.sin(np.pi / 9 * t) + 1.0 * z[6311:7011], 5)  # 'Figure 37' G6:G705
```

- **Figs. 6e, 6f:** normal draws, 2 decimals. Fig. 6f restarts seed 42, so it is Fig. 6e rescaled (observation 3).
- **Fig. 7c:** constant + 22 sin(πt/9) (period 18 ns) + 18z, 5 decimals; seed 21 draws 1901–2550, 7056–7705, 12215–12864.
- **Fig. 7h HC6/IUP:** constant + two small sine terms + AR(1) noise on seed-123 draws, starting at 0, so the first rows are exactly 10.32 and 11.1 (observation 6).
- **Suppl. Fig. 37 / Fig. 7h OH:** seed 10; the OH baseline is shifted three time steps; PA uses the next 700 draws. Fig. 7h's OH column is Suppl. Fig. 37's (observation 5).
- Time columns are `round(linspace(0, 10, n), 5)` (observation 4). No derived columns.
- The paper does not say these values were simulated.

Run and check it as described under "How to reproduce".

## Published vs generated values

First and last claimed cell of each block (all cells in `compare.csv`; tables from `python make_tables.py`):

| sheet | column | cell | published | generated (rounded as printed) |
|---|---|---|---|---|
| Figure 6E | OH AWCs | D6 | 46.28 | 46.28 |
| Figure 6E | OH AWCs | D105 | 43.35 | 43.35 |
| Figure 6E | PA matrix | E6 | 50.27 | 50.27 |
| Figure 6E | PA matrix | E105 | 52.45 | 52.45 |
| Figure 6F | OH AWCs | D7 | 1.79 | 1.79 |
| Figure 6F | OH AWCs | D106 | 1.06 | 1.06 |
| Figure 6F | PA matrix | E7 | 1.40 | 1.40 |
| Figure 6F | PA matrix | E106 | 1.81 | 1.81 |
| Figure 7C | Number of hydrogen bonds (OH AWCs) | G7 | 194.77922 | 194.77922 |
| Figure 7C | Number of hydrogen bonds (OH AWCs) | G656 | 156.43413 | 156.43413 |
| Figure 7C | Number of hydrogen bonds (IUP AWCs) | K7 | 127.16453 | 127.16453 |
| Figure 7C | Number of hydrogen bonds (IUP AWCs) | K656 | 118.81795 | 118.81795 |
| Figure 7C | Number of hydrogen bonds (HC6 AWCs) | I7 | 123.55191 | 123.55191 |
| Figure 7C | Number of hydrogen bonds (HC6 AWCs) | I656 | 127.68467 | 127.68467 |
| Figure 7H | Number of hydrogen bonds (IUP AWCs) | K7 | 11.10000 | 11.10000 |
| Figure 7H | Number of hydrogen bonds (IUP AWCs) | K1206 | 9.33405 | 9.33405 |
| Figure 7H | Number of hydrogen bonds (HC6 AWCs) | I7 | 10.32000 | 10.32000 |
| Figure 7H | Number of hydrogen bonds (HC6 AWCs) | I1206 | 11.46866 | 11.46866 |
| Figure 37 | Number of hydrogen bonds (OH AWCs) | E6 | 14.25467 | 14.25467 |
| Figure 37 | Number of hydrogen bonds (OH AWCs) | E702 | 14.55813 | 14.55813 |
| Figure 37 | Number of hydrogen bonds (PA matrix) | G6 | 7.48788 | 7.48788 |
| Figure 37 | Number of hydrogen bonds (PA matrix) | G705 | 5.51157 | 5.51157 |
| Figure 7H | Number of hydrogen bonds (OH AWCs) | G7 | 14.25467 | 14.25467 |
| Figure 7H | Number of hydrogen bonds (OH AWCs) | G703 | 14.55813 | 14.55813 |

## Figures 6e, 6f, 7c and 7h compared with the source data

`extract_figure_points.py` reads the plotted marks of Figs. 6e, 6f, 7c and 7h from the article PDF, where they are vector graphics, and calibrates each axis on the figure's own tick marks. `make_overlays.py` pairs them with the Source Data values (`figure_points.csv`, `figure_comparison.csv`).

| panel | series | plotted | file values | agree | tolerance |
|---|---|---|---|---|---|
| Fig. 6e | OH AWCs | 100 | 100 | 100 | same 1 ps bin |
| Fig. 6e | PA matrix | 100 | 100 | 100 | same 1 ps bin |
| Fig. 6f | OH AWCs | 100 | 100 | 100 | same 0.2 ns bin |
| Fig. 6f | PA matrix | 100 | 100 | 100 | same 0.2 ns bin |
| Fig. 7c | OH AWCs | 650 | 650 | 650 | ±0.3 H-bonds, vertex within 0.25 ns |
| Fig. 7c | HC6 AWCs | 650 | 650 | 650 | ±0.3 H-bonds, vertex within 0.25 ns |
| Fig. 7c | IUP AWCs | 650 | 650 | 650 | ±0.3 H-bonds, vertex within 0.25 ns |
| Fig. 7h | OH AWCs | 700 | 700 | 700 | ±0.05 H-bonds, vertex within 0.25 ns |
| Fig. 7h | HC6 AWCs | 1201 | 1200 | 1200 | ±0.05 H-bonds, vertex within 0.25 ns |
| Fig. 7h | IUP AWCs | 1195 | 1200 | 1194 | ±0.05 H-bonds, vertex within 0.25 ns |

- **Figs. 6e, 6f plot the file's values.** The "Data" circles are a binned dot plot (circles at the centres of 1 ps or 0.2 ns bins); every bin holds as many circles as the file has values in it. Plotted means 43.90, 61.77, 1.19, 3.55; file means 43.87, 61.77, 1.19, 3.55. The Min~Max bars run past the file's range in every group (6e OH: 31.37–54.41 ps against 33.81–51.70).
- **Fig. 7c plots the file's values, horizontally compressed.** Vertex *i* has the height of row *i* within 0.2 H-bonds (0.08 pt). The last vertex (10 ns) sits at the frame's right edge, labelled 10 but at 9.78 ns on the scale of the 0–8 ns ticks; the offset grows linearly to −0.218 ns.
- **Fig. 7h plots the file's values.** OH and HC6 match row for row (heights within 0.013 H-bonds, median time offset ≤ 0.002 ns). The IUP line's second path (rows 699–1199, 5.83–10 ns) has the file's heights but sits 0.084 ns left of the file's times; six IUP rows (3.887–3.928 ns) fall in a curve segment of the PDF path. The three non-reproduced OH rows are plotted too.

### Figure replots

The licence (CC BY-NC-ND 4.0) does not allow sharing adapted material, so overlays on the published panels stay in the local `sources/` folder. These replots show the Source Data values (red: reproduced by the generator) with the marks measured from the published panels (grey or black); they contain no part of the published figure.

![Figs. 6e and 6f: Source Data values and the measured published circles](overlays/figure_6ef_replot.png)

![Fig. 7c: Source Data series and the measured published lines](overlays/figure_7c_replot.png)

![Fig. 7h: Source Data series and the measured published lines](overlays/figure_7h_replot.png)

## Blocks by seed

The values come from NumPy's legacy normal generator with four seeds.

| seed | generator | blocks | cells | draws used | where |
|---|---|---|---|---|---|
| 42 | numpy RandomState normal | 4 | 400 | 0-99, 100-199 | Figure 6E OH AWCs D6:D105; Figure 6E PA matrix E6:E105; Figure 6F OH AWCs D7:D106; Figure 6F PA matrix E7:E106 |
| 21 | numpy RandomState normal | 3 | 1,950 | 1901-2550, 7056-7705, 12215-12864 | Figure 7C (OH AWCs) G7:G656; Figure 7C (IUP AWCs) K7:K656; Figure 7C (HC6 AWCs) I7:I656 |
| 123 | numpy RandomState normal | 2 | 2,400 | 0-1199 (0 unused), 1200-2399 (1200 unused) | Figure 7H (IUP AWCs) K7:K1206; Figure 7H (HC6 AWCs) I7:I1206 |
| 10 | numpy RandomState normal (after one uniform) | 3 | 2,094 | 5611-6307, 6311-7010 | Figure 37 (OH AWCs) E6:E702; Figure 37 (PA matrix) G6:G705; Figure 7H (OH AWCs) G7:G703 |
| total | | 12 | 6,844 | | |

Seed 42 is restarted between Figs. 6e and 6f, so those two sheets share draws 0–199. The seed-10 block is the same 697 values in two sheets (6,147 distinct reproduced cells). Draws 0–1900, 2551–7055 and 7706–12214 of seed 21, and normal draws 0–5610 of seed 10, are in no column of the workbook.

## Supporting observations (`python checks.py`)

1. Figs. 6e/6f: n = 100 per group, as captioned; means 43.87, 61.77, 1.19, 3.55; SDs 3.63, 7.63, 0.91, 1.43; at most 2 decimals.
2. 11 of 100 Fig. 6f OH AWCs residence times are negative (−1.33 to −0.04); N(1.29, 1) puts 9.9 % below 0. No PA value is negative.
3. Figs. 6E and 6F are one sequence rescaled: standardised values agree within 0.005.
4. Every time column equals `round(linspace(0, 10, n), 5)`.
5. Fig. 7H's and Suppl. Fig. 37's OH AWCs columns hold the same 700 values in order.
6. Fig. 7H HC6 and IUP start at exactly 10.32 and 11.1; lag-1 autocorrelations 0.643 and 0.687 (OH 0.203).
7. Fig. 7C means after removing 22 sin(πt/9): 191.59, 117.64, 113.70 (constants 190, 118, 114).
8. The figure comparison above.

## Not explained

- **Three OH AWCs rows** (Suppl. Fig. 37 E703:E705, Fig. 7h G704:G706): 15.82345, 18.93402, 18.19766; the recipe gives 15.48212, 18.41006, 10.86180. No three consecutive seed-10 draws (first 200,000, both alignments) fit (`screen/tail_search_out.txt`).
- **The OH baseline's three-step phase** (sine at t + 3 × 10/699 ns).
- **Unused draws:** seed 21 draws 0–1900, 2551–7055, 7706–12214; seed 10's uniform and normal draws 0–5610. A first-difference correlation scan of every long workbook column against NumPy legacy normal and uniform streams, seeds 0–5000, found no further column (`screen/scan_np_fast_seeds0-5000.txt`), nor did an AR(1)-prewhitened scan, seeds 0–500 (`screen/scan_prewhite_seeds0-500.txt`). Other MD sheets (Figs. 6a, 6d, 6g, Suppl. Figs. 4–6, 22, 23) are not reproduced.
- **Fig. 7c's compression, the IUP path shift in Fig. 7h, and the Min~Max bars** of Figs. 6e/6f.

## Open checks

- Supplementary Data 1–5 ("The atomic coordinates of the configurations and the MD simulation trajectories used in this study", Data availability) were not downloaded or compared with the Source Data.
- Supplementary Fig. 37 is a raster image in the Supplementary Information PDF and was not compared point by point; its OH AWCs values are those plotted in Fig. 7h.
- The Transparent Peer Review file shows Fig. 7 and Supplementary Figs. 37–40 in the authors' responses to the reviewers; whether earlier versions of Figs. 6e/6f differ was not checked.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- Legacy `np.random.normal(loc, scale, n)` returns `loc + scale × z`, `z` from the polar method (uniforms in pairs). The seed-10 block follows one `random_sample(1)`, which shifts the pairing (rngdetect's `numpy_legacy:normal:odd`).
- A cell is reproduced when `round(generated, d)` equals it (d = 2 for Figs. 6e/6f, 5 for the series).
- The PDF's tick labels are glyph outlines, so their values are typed in `extract_figure_points.py`.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2026_78721_MOESM9_ESM.xlsx  | `np.random.seed(10)`, then `np.random.random_sample()`, then `np.random.normal(17.99931216028405, 1.599961772947782, 5931)` | — | 5915–5930 | 0 of 16 |
| F1B2 | 41467_2026_78721_MOESM9_ESM.xlsx  | `np.random.seed(10)`, then `np.random.random_sample()`, then `np.random.normal(8.449566163497588, 0.9999417069857319, 6634)` | — | 6618–6633 | 0 of 15 |
| F2B1 | 41467_2026_78721_MOESM9_ESM.xlsx  | `np.random.seed(42)`, then `np.random.normal(44.29, 4, 100)` | — | 0–99 | 100 of 100 |
| F2B2 | 41467_2026_78721_MOESM9_ESM.xlsx  | `np.random.seed(42)`, then `np.random.normal(61.59, 8, 200)` | — | 100–199 | 100 of 100 |
| F3B1 | 41467_2026_78721_MOESM9_ESM.xlsx  | `np.random.seed(42)`, then `np.random.normal(1.29, 1, 100)` | — | 0–99 | 100 of 100 |
| F3B2 | 41467_2026_78721_MOESM9_ESM.xlsx  | `np.random.seed(42)`, then `np.random.normal(3.52, 1.5, 200)` | — | 100–199 | 100 of 100 |
| F4B1 | 41467_2026_78721_MOESM9_ESM.xlsx  | `np.random.seed(21)`, then `np.random.normal(211.98939776195954, 18.000394245475697, 2202)` | — | 2185–2201 | 0 of 15 |
| F4B2 | 41467_2026_78721_MOESM9_ESM.xlsx  | `np.random.seed(21)`, then `np.random.normal(139.9923242405825, 18.00039161016978, 12515)` | — | 12500–12514 | 0 of 14 |
| F4B3 | 41467_2026_78721_MOESM9_ESM.xlsx  | `np.random.seed(21)`, then `np.random.normal(135.9926430207448, 18.001763215533657, 7356)` | — | 7341–7355 | 0 of 14 |
| F5B1 | 41467_2026_78721_MOESM9_ESM.xlsx  | `np.random.seed(10)`, then `np.random.random_sample()`, then `np.random.normal(17.99931216028405, 1.599961772947782, 5931)` | — | 5915–5930 | 0 of 16 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

The kit's blocks F1B1, F1B2, F4B1–F4B3 and F5B1 show 0 reproduced values because the screen fitted a constant mean to 14–16-row windows of the Fig. 7c, 7h and Supplementary Fig. 37 series, where the baseline is a sine wave. With the sine baseline, the same draws reproduce every cell of those columns (`replay.py`, sections Fig. 7c and Supplementary Fig. 37); their stream positions agree with the kit's (for example F4B1, positions 2185–2201, is cells G291:G307 of the Fig. 7c OH AWCs block that starts at draw 1901 in cell G7).

## Files

| file | contents |
|---|---|
| `figure_6E.csv`, `figure_6F.csv`, `figure_7C.csv`, `figure_7H.csv`, `figure_S37.csv` | the Source Data sheets, transcribed |
| `transcribe.py` | writes those CSVs from the workbook in `sources/` |
| `replay.py` | regenerates the values with NumPy and compares every cell; writes `compare.csv` and `blocks.csv` |
| `compare.csv` | sheet, cell, column, claimed, published, generated, diff |
| `blocks.csv` | one row per reproduced block: seed, cells, draws, recipe |
| `checks.py` | generator-free observations |
| `extract_figure_points.py` | reads the plotted marks of Figs. 6e, 6f, 7c, 7h from the article PDF; writes `figure_points.csv` |
| `make_overlays.py` | compares them with the file; writes `figure_comparison.csv` and `overlays/*_replot.png` |
| `make_tables.py` | prints the README tables from `compare.csv`, `blocks.csv`, `figure_comparison.csv` |
| `screen/` | column scans and the tail search, with their output |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This work was supported by the National Natural Science Foundation of China awarded to R.B.D. (52522006 & 52470091), Z.W.W. (52430001) and Z.W.Q. (52600121). C.Y.T. is supported by a grant from the Research Grants Council of the Hong Kong Special Administration Region, China (SRFS2021-7S04). Z.W.Q. is supported by the Postdoctoral Fellowship Program and China Postdoctoral Science Foundation under grant number BX2026322."
