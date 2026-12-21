"""Regenerate Table S3 ("Physical baseline data of the players") of Du et al., Metabolites 2026,
16, 370, from Python's standard `random` module seeded with 42, and compare every cell.

Recipe (one generator, seeded once, draws taken in this order):
  draws   0-21   Height_cm          = round(gauss(181, 5), 1)
  draws  22-43   BMI target         = gauss(23.5, 1.2)            (not printed itself)
  draws  44-65   Age_years          = round(gauss(23.5, 2), 1)
  draws  66-87   TrainingAge_years  = round(gauss(10, 2), 1)
  draws  88-109  BodyFat_pct        = round(gauss(10.5, 1.8), 1)
  draws 110-131  VO2max_ml_kg_min   = round(gauss(59, 3.5), 1)
  draws 132-153  HRmax_bpm          = round(gauss(195, 4))
  derived        BodyMass_kg        = round(BMI target * (Height_cm / 100)**2, 1)   rounded height
  derived        BMI_kg_m2          = round(BodyMass_kg / (Height_cm / 100)**2, 1)  rounded mass and height

Writes compare.csv (published, generated = exact value before rounding, diff = published - generated)
and exits non-zero unless every cell equals the published value at its printed precision.
Python standard library only (`random`, `csv`).
"""
import csv
import random
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
N = 22

rng = random.Random(42)                       # same stream as random.seed(42)
height_raw = [rng.gauss(181, 5) for _ in range(N)]
bmi_target = [rng.gauss(23.5, 1.2) for _ in range(N)]
age_raw = [rng.gauss(23.5, 2) for _ in range(N)]
train_raw = [rng.gauss(10, 2) for _ in range(N)]
fat_raw = [rng.gauss(10.5, 1.8) for _ in range(N)]
vo2_raw = [rng.gauss(59, 3.5) for _ in range(N)]
hr_raw = [rng.gauss(195, 4) for _ in range(N)]

height = [round(h, 1) for h in height_raw]
mass_raw = [b * (h / 100) ** 2 for b, h in zip(bmi_target, height)]
mass = [round(m, 1) for m in mass_raw]
bmi_raw = [m / (h / 100) ** 2 for m, h in zip(mass, height)]

# column -> (exact generated values, printed decimals)
GEN = {
    'Age_years': (age_raw, 1),
    'Height_cm': (height_raw, 1),
    'BodyMass_kg': (mass_raw, 1),
    'BMI_kg_m2': (bmi_raw, 1),
    'BodyFat_pct': (fat_raw, 1),
    'TrainingAge_years': (train_raw, 1),
    'VO2max_ml_kg_min': (vo2_raw, 1),
    'HRmax_bpm': (hr_raw, 0),
}

rows = list(csv.DictReader(open(HERE / 'table_s3.csv', encoding='utf-8')))
assert len(rows) == N
out, ok, total, percol = [], 0, 0, {}
for i, r in enumerate(rows):
    rec = {'Subject_ID': r['Subject_ID']}
    for col, (vals, dec) in GEN.items():
        pub = float(r[col])
        gen = float(vals[i])
        printed = round(gen, dec) if dec else float(round(gen))
        hit = printed == pub
        ok += hit
        total += 1
        percol[col] = percol.get(col, 0) + hit
        d = pub - gen
        rec[f'{col}_published'] = r[col]
        rec[f'{col}_generated'] = repr(gen)
        rec[f'{col}_diff'] = '0' if d == 0 else f'{d:.2e}'
    out.append(rec)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0].keys()))
    w.writeheader()
    w.writerows(out)

for col in GEN:
    print(f'{col:18s} {percol[col]:2d} of {N} reproduced')
maxdiff = max(abs(float(rec[f'{c}_published']) - float(rec[f'{c}_generated'])) for rec in out for c in GEN)
print(f'largest |published - generated| before rounding: {maxdiff:.3f}')
print(f'{ok} of {total} Table S3 cells reproduced by Python random.seed(42); random.gauss()')
sys.exit(0 if ok == total else 1)
