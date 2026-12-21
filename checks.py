"""Consistency checks for Tables S1-S3 of Du et al., Metabolites 2026, 16, 370 that need no
seeded generator (except observation 3, which tries other ways of deriving the two derived
columns, and observation 4, which tries NumPy's generator with the same seed).
Reads table_s1.csv, table_s2.csv, table_s3.csv (transcribed from the supplementary PDF) and
the summary values printed in the article's Tables 1-4 (typed below from the article)."""
import csv
import json
import random
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
s1 = list(csv.DictReader(open(HERE / 'table_s1.csv', encoding='utf-8')))
s2 = list(csv.DictReader(open(HERE / 'table_s2.csv', encoding='utf-8')))
s3 = list(csv.DictReader(open(HERE / 'table_s3.csv', encoding='utf-8')))
num = lambda s: float(s.rstrip('%'))

# Article Table 1, "Baseline characteristics of the participants (n = 22)", mean ± SD
TABLE1 = {'Age_years': (23.8, 2.0), 'Height_cm': (180.9, 3.6), 'BodyMass_kg': (76.3, 4.1),
          'BMI_kg_m2': (23.3, 1.1), 'BodyFat_pct': (11.1, 1.8), 'TrainingAge_years': (10.0, 1.8),
          'VO2max_ml_kg_min': (59.3, 3.4), 'HRmax_bpm': (195.7, 4.1)}
# mean and SD of the normal draws in replay.py (None: derived column)
RECIPE = {'Age_years': (23.5, 2), 'Height_cm': (181, 5), 'BodyMass_kg': None, 'BMI_kg_m2': (23.5, 1.2),
          'BodyFat_pct': (10.5, 1.8), 'TrainingAge_years': (10, 2), 'VO2max_ml_kg_min': (59, 3.5),
          'HRmax_bpm': (195, 4)}
# Article Tables 2-4, mean ± SD at T0, T1, T2, T3, T4
TABLES234 = {
    'CK_U_L': [(268.0, 69.3), (303.2, 86.4), (605.3, 145.6), (791.9, 171.6), (435.3, 108.6)],
    'LDH_U_L': [(228.9, 33.2), (234.2, 35.6), (322.0, 50.2), (375.8, 54.2), (275.6, 44.8)],
    'Myoglobin_ng_mL': [(45.5, 18.7), (59.6, 20.5), (183.0, 54.4), (254.6, 80.1), (111.1, 35.7)],
    'Urea_mmol_L': [(5.9, 1.3), (6.1, 1.2), (7.1, 1.2), (7.6, 1.1), (6.5, 0.9)],
    'Creatinine_umol_L': [(97.3, 11.0), (100.5, 12.7), (105.5, 14.0), (111.0, 15.3), (102.0, 13.8)],
    'Irisin_ng_mL': [(4.3, 1.3), (4.5, 1.4), (11.0, 3.8), (6.8, 2.7), (5.0, 1.8)],
    'IL6_pg_mL': [(1.3, 0.5), (1.7, 0.6), (14.0, 3.9), (7.2, 2.1), (3.1, 1.1)],
    'TNF_alpha_pg_mL': [(1.2, 0.2), (1.2, 0.2), (1.3, 0.3), (1.5, 0.2), (1.3, 0.2)],
    'hsCRP_mg_L': [(0.7, 0.4), (0.8, 0.4), (1.7, 0.6), (4.3, 1.6), (1.2, 0.5)],
    'WBC_10e9_L': [(6.83, 1.51), (6.73, 1.45), (9.12, 1.89), (7.10, 1.25), (6.96, 1.16)],
    'Neutrophil_pct': [(56.5, 5.6), (57.4, 5.0), (62.4, 4.8), (65.4, 4.6), (60.4, 5.4)],
    'Lymphocyte_pct': [(34.2, 4.3), (34.6, 4.0), (32.0, 3.8), (31.4, 3.3), (33.2, 3.5)],
    'Cortisol_nmol_L': [(513.1, 99.0), (516.5, 109.6), (661.8, 118.5), (528.7, 93.8), (511.2, 83.3)],
    'TotalTestosterone_nmol_L': [(21.2, 4.1), (18.9, 3.3), (18.8, 3.0), (21.5, 3.6), (21.5, 4.0)],
    'TC_ratio': [(0.043, 0.010), (0.039, 0.008), (0.029, 0.005), (0.040, 0.008), (0.042, 0.008)],
    'Lactate_mmol_L': [(1.4, 0.7), (1.6, 0.5), (10.9, 1.9), (2.8, 0.6), (1.8, 0.5)],
    'CMJ_cm': [(48.0, 2.1), (47.6, 2.4), (42.1, 2.1), (41.8, 2.1), (47.9, 2.5)],
    'Sprint20m_s': [(2.93, 0.10), (2.94, 0.11), (3.08, 0.10), (3.06, 0.11), (2.94, 0.11)],
    'MVC_N': [(2862.9, 298.2), (2860.4, 288.1), (2848.7, 280.8), (2466.7, 263.0), (2858.8, 282.5)],
    'DOMS': [(0.5, 1.0), (1.7, 1.2), (6.5, 1.1), (8.5, 1.0), (4.5, 1.3)],
}


def dec(x):
    s = repr(x)
    return len(s.split('.')[1]) if '.' in s else 0


def agrees(value, printed):
    """value rounds to the printed number (half a unit of its last digit)"""
    return abs(value - printed) <= 0.5 * 10 ** -dec(printed) + 1e-9


print('1. Article Table 1 recomputed from Table S3 (22 players), mean ± SD (sample SD):')
n_mean = n_sd = 0
for c, (m, s) in TABLE1.items():
    x = np.array([num(r[c]) for r in s3])
    am, asd = agrees(x.mean(), m), agrees(x.std(ddof=1), s)
    n_mean += am
    n_sd += asd
    rec = RECIPE[c]
    rtxt = 'derived' if rec is None else f'{rec[0]} ± {rec[1]}'
    print(f'   {c:18s} Table S3 {x.mean():8.3f} ± {x.std(ddof=1):6.3f}   Table 1 {m} ± {s}   '
          f'agree: mean {am}, SD {asd}   generator mean ± SD: {rtxt}')
print(f'   {n_mean} of 8 means and {n_sd} of 8 SDs in Table 1 equal the Table S3 values rounded.')

print('2. BMI_kg_m2 in Table S3 equals BodyMass_kg / (Height_cm/100)^2 of the printed cells:')
H = np.array([num(r['Height_cm']) for r in s3])
M = np.array([num(r['BodyMass_kg']) for r in s3])
B = np.array([num(r['BMI_kg_m2']) for r in s3])
print(f'   {int(np.sum(np.round(M / (H / 100) ** 2, 1) == B))} of 22 rows (rounded to 1 decimal).')

print('3. Which version of the derived columns reproduces Table S3 (Python random.seed(42)):')
rng = random.Random(42)
z = np.array([rng.gauss(0.0, 1.0) for _ in range(154)])
h_raw = 181 + 5 * z[0:22]
bmi_t = 23.5 + 1.2 * z[22:44]
for hname, h in [('rounded height', np.round(h_raw, 1)), ('unrounded height', h_raw)]:
    for bname, b in [('unrounded BMI draw', bmi_t), ('BMI draw rounded to 1 dp', np.round(bmi_t, 1))]:
        m = np.round(b * (h / 100) ** 2, 1)
        bm = np.round(m / (np.round(h, 1) / 100) ** 2, 1)
        print(f'   mass = {bname} x ({hname}/100)^2: BodyMass_kg {int(np.sum(m == M))} of 22, '
              f'BMI_kg_m2 recomputed from it {int(np.sum(bm == B))} of 22')
print(f'   BMI_kg_m2 taken directly as round(BMI draw, 1): {int(np.sum(np.round(bmi_t, 1) == B))} of 22')

print("4. NumPy's legacy generator with the same seed and the same recipe does not give Table S3:")
np.random.seed(42)
hn = np.round(np.random.normal(181, 5, 22), 1)
print(f'   np.random.seed(42); normal(181, 5, 22): Height_cm {int(np.sum(hn == H))} of 22 cells equal.')
print('   (python replay.py: random.seed(42); random.gauss(181, 5) gives 22 of 22.)')

print('5. Article Tables 2-4 recomputed from Tables S1 and S2 (22 players per time point):')
mean_ok = sd_ok = cells = 0
sd_off = []
mean_off = []
for c, vals in TABLES234.items():
    rows = s1 if c in s1[0] else s2
    scale = 0.01 if c == 'TC_ratio' else 1.0          # Table S1 prints T:C as a percentage
    for t, (m, s) in enumerate(vals):
        x = np.array([num(r[c]) * scale for r in rows if r['Timepoint'] == f'T{t}'])
        cells += 1
        a, b = agrees(x.mean(), m), agrees(x.std(ddof=1), s)
        mean_ok += a
        sd_ok += b
        if not a:
            mean_off.append(f'{c} T{t} {x.mean():.4f} vs {m}')
        if not b:
            sd_off.append((c, t, round(x.std(ddof=1), 3), s))
print(f'   {mean_ok} of {cells} means and {sd_ok} of {cells} SDs agree with the S1/S2 values at the printed precision.')
print('   means that differ: ' + '; '.join(mean_off))
bym = {}
for c, t, got, pub in sd_off:
    bym.setdefault(c, []).append((t, got, pub))
for c, lst in bym.items():
    print(f'   SD differs, {c}: ' + '; '.join(f'T{t} {g} vs {p}' for t, g, p in lst))
for c, vals in [('TC_ratio', TABLES234['TC_ratio'])]:
    x = [round(float(np.mean([num(r[c]) / 100 for r in s1 if r['Timepoint'] == f'T{t}'])), 4) for t in range(5)]
    print(f'   T:C ratio means from Table S1 (T0-T4): {x}; Table 3: {[m for m, _ in vals]}')

print('6. Values below zero in Tables S1 and S2:')
for rows, cols in [(s1, ['IL6_pg_mL', 'hsCRP_mg_L']), (s2, ['DOMS'])]:
    for c in cols:
        neg = [(r[list(r)[0]], r['Timepoint'], r[c]) for r in rows if num(r[c]) < 0]
        zero = sum(num(r[c]) == 0 for r in rows)
        print(f'   {c}: {len(neg)} cell(s) below zero {neg}; {zero} cell(s) equal to 0.0')

print('7. DOMS in Table S2: each player\'s T1-T4 values minus the same player\'s T0 value:')
D = np.array([num(r['DOMS']) for r in s2]).reshape(22, 5)
offs = np.unique(np.round(D - D[:, :1], 2), axis=0)
print(f'   distinct offset patterns across the 22 players: {offs.tolist()}')
print(f'   T0 values range {D[:, 0].min()} to {D[:, 0].max()}; the SD is {D[:, 0].std(ddof=1):.3f} at every time point.')

print('8. T:C ratio column of Table S1 against TotalTestosterone / Cortisol x 100 of the same row:')
d = np.array([num(r['TotalTestosterone_nmol_L']) / num(r['Cortisol_nmol_L']) * 100 - num(r['TC_ratio']) for r in s1])
print(f'   {int(np.sum(np.abs(d) <= 0.005 + 1e-9))} of 110 rows agree at the printed 2 decimals; '
      f'all 110 within {np.abs(d).max():.3f}.')

print('9. rngdetect screen (CPU, main index) of Tables S1 and S2, each marker split by time point:')
res = [json.load(open(f)) for f in sorted((HERE / 'screen').glob('s12_part*.json'))]
cols = sum(len(open(f).readline().strip().split(',')) for f in sorted((HERE / 'screen').glob('s12_part*.csv')))
print(f'   {cols} columns of 22 values in {len(res)} files; sequences tested: {sum(r["n_sequences"] for r in res)}; '
      f'hits: {sum(len(r["hits"]) for r in res)}; errors: {sum(r["error"] is not None for r in res)}.')
