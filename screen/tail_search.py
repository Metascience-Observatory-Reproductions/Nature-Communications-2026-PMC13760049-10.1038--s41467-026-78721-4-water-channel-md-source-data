"""Search for the last three OH AWCs values of Suppl. Fig. 37 / Fig. 7h (rows 703-705 / 704-706).

Their formula values (16 + 2 sin(pi (t + 3 dt)/9) + 1.6 z, z = normal draws 6308-6310 of seed 10)
do not match. This looks for any three consecutive draws of NumPy seed 10 (odd and even alignment,
first 200,000 normals) that give the three published values with the same baseline and scale,
to within 2e-4 in z (3.2e-4 in the value).
Usage: python screen/tail_search.py
"""
import csv
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parents[1]
rows = list(csv.DictReader(open(HERE / "figure_S37.csv")))
E = np.array([float(r["Number of hydrogen bonds (OH AWCs)"]) for r in rows])
t = np.linspace(0, 10, 700)
base = 16 + 2 * np.sin(np.pi / 9 * (t + 3 * 10 / 699))
zz = (E[697:] - base[697:]) / 1.6
print("published:", E[697:], "-> z needed:", np.round(zz, 5))
rs = np.random.RandomState(10); rs.random_sample(1); odd = rs.standard_normal(200000)
even = np.random.RandomState(10).standard_normal(200000)
for name, z in (("odd", odd), ("even", even)):
    m = (np.abs(z[:-2] - zz[0]) < 2e-4) & (np.abs(z[1:-1] - zz[1]) < 2e-4) & (np.abs(z[2:] - zz[2]) < 2e-4)
    print(f"seed 10 {name}: positions where three consecutive draws fit: {list(np.where(m)[0])}")
    for i, target in enumerate(zz):
        j = int(np.argmin(np.abs(z - target)))
        print(f"   value {E[697 + i]}: nearest single draw {j} gives {base[697 + i] + 1.6 * z[j]:.5f}")
