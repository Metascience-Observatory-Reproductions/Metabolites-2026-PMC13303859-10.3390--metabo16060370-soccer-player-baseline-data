# Reproducing data in "Acute Capillary Plasma Biomarker, Neuromuscular, and Perceptual Responses to Standardised Soccer Match Play in Elite Players: A Descriptive Study of Asynchronous Multi-Domain Recovery" with a random number generator

**Summary**

- All **176 data cells** of supplementary **Table S3, "Physical baseline data of the players"**
  (22 players × 8 columns: age, height, body mass, BMI, body fat, training age, VO2max, HRmax)
  are reproduced exactly by Python's standard `random` module seeded with 42.
- Six columns are `random.gauss(mean, sd)` draws with round constants (for example height
  `gauss(181, 5)`, HRmax `gauss(195, 4)`), taken in one sequence, draws 0–153. Body mass is a target
  BMI drawn as `gauss(23.5, 1.2)` times the squared rounded height, and the printed BMI is
  recomputed from the rounded body mass and height.
- The paper presents these values as the baseline measurements of the "Twenty-two outfield
  players" who took part, and the main-text Table 1 ("Baseline characteristics of the
  participants (n = 22)") reports their means and SDs. All 8 means and 8 SDs in Table 1 equal
  the Table S3 values.
- We found no statement in the article or the supplementary file that these values were
  simulated. The raw biomarker and performance tables (S1, S2) are not reproduced by this or
  any other generator we tried.

**Paper.** Lun Du, Jie Xiao, Chunpeng Li, Shuning Liu, Yaji Jiang, Yue Dou, Haotian Zhao, Wen
Zhong, Kai Zhao, Chang Liu. "Acute Capillary Plasma Biomarker, Neuromuscular, and Perceptual
Responses to Standardised Soccer Match Play in Elite Players: A Descriptive Study of
Asynchronous Multi-Domain Recovery." *Metabolites* 2026; 16(6): 370.
[doi:10.3390/metabo16060370](https://doi.org/10.3390/metabo16060370) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13303859).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download the supplementary file from the article page
   <https://www.mdpi.com/article/10.3390/metabo16060370/s1> (the article DOI is
   <https://doi.org/10.3390/metabo16060370>). It is a PDF, `metabolites-4304101-supplementary.pdf`.
   On page 11, "Appendix 3. Table S3. Physical baseline data of the players" has 22 rows
   (players S01–S22) and the columns `Age_years`, `Height_cm`, `BodyMass_kg`, `BMI_kg_m2`,
   `BodyFat_pct`, `TrainingAge_years`, `VO2max_ml_kg_min` and `HRmax_bpm`. `table_s3.csv` in
   this repository is a transcription of that table (all 22 rows, 8 data columns), so you can
   check it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Metabolites-2026-PMC13303859-10.3390--metabo16060370-soccer-player-baseline-data.git
   cd Metabolites-2026-PMC13303859-10.3390--metabo16060370-soccer-player-baseline-data
   ```
3. **Install.** You need Python 3. `replay.py` uses only Python's standard library: the `random`
   module, whose Mersenne Twister stream and `gauss()` have not changed between Python 3
   versions. `checks.py` also needs NumPy:
   ```
   pip install -r requirements.txt
   ```
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Age_years          22 of 22 reproduced
Height_cm          22 of 22 reproduced
BodyMass_kg        22 of 22 reproduced
BMI_kg_m2          22 of 22 reproduced
BodyFat_pct        22 of 22 reproduced
TrainingAge_years  22 of 22 reproduced
VO2max_ml_kg_min   22 of 22 reproduced
HRmax_bpm          22 of 22 reproduced
largest |published - generated| before rounding: 0.469
176 of 176 Table S3 cells reproduced by Python random.seed(42); random.gauss()
   ```
   Success is the last line `176 of 176 Table S3 cells reproduced ...` with exit status 0. The
   script writes `compare.csv` with the published value, the exact generated value before
   rounding, and their difference, for every cell.
5. **Check it by hand, without this repository's code.** Paste this into a plain Python session:
   ```python
   import random
   random.seed(42)
   height = [round(random.gauss(181, 5), 1) for _ in range(22)]
   bmi_target = [random.gauss(23.5, 1.2) for _ in range(22)]
   age = [round(random.gauss(23.5, 2), 1) for _ in range(22)]
   print("Height_cm S01-S04:", height[:4])
   print("Age_years S01-S04:", age[:4])
   mass = [round(b * (h / 100) ** 2, 1) for b, h in zip(bmi_target, height)]
   print("BodyMass_kg S01-S04:", mass[:4])
   ```
   It prints:
   ```
   Height_cm S01-S04: [180.3, 180.1, 180.4, 184.5]
   Age_years S01-S04: [24.8, 24.2, 24.8, 24.5]
   BodyMass_kg S01-S04: [75.2, 78.1, 79.9, 79.0]
   ```
   These equal Table S3: `Height_cm` of S01–S04 is 180.3, 180.1, 180.4, 184.5; `Age_years` is
   24.8, 24.2, 24.8, 24.5; `BodyMass_kg` is 75.2, 78.1, 79.9, 79 (printed without the trailing
   zero).

## Table S3

The supplementary file lists "Appendix 3. Table S3. Physical baseline data of the players", and
the article's Supplementary Materials section describes it as "Table S3: Physical baseline data
of the players".

- **Methods** (2.1. Study Design and Participants): "Twenty-two outfield players volunteered and
  completed all testing sessions."
- **Results** (3.1. Participants and Baseline Characteristics): "Players were in their early
  twenties, with anthropometric characteristics (height, body mass, and body fat percentage)
  consistent with high-level soccer populations. Training history and maximal oxygen uptake
  values indicated a well-trained cohort (Table 1)."
- **Table 1**: "Baseline characteristics of the participants (n = 22)", with Age 23.8 ± 2.0,
  Height 180.9 ± 3.6, Body mass 76.3 ± 4.1, BMI 23.3 ± 1.1, Body fat 11.1 ± 1.8, Training age
  10.0 ± 1.8, VO2max 59.3 ± 3.4 and HRmax 195.7 ± 4.1.
- **Data Availability Statement**: "The original contributions presented in this study are
  included in the article/Supplementary Materials."
- **Statistical analysis** (2.7): "All statistical analyses were conducted in R (version 4.5.0
  ...)". The supplementary "Methods S2. Full statistical analysis plan and code" is R code that
  reads a file `elitesoccer.csv`; it contains no `seed`, `random`, `simulat` or `synthetic`.
  The only "random" in the article is the mixed models' "random intercept".

## Finding

```python
import random

N_PLAYERS = 22                      # rows S01-S22 of Table S3

random.seed(42)                     # one seed; every column below continues the same stream

# Draws 0-21: Height_cm
height = [round(random.gauss(181, 5), 1) for _ in range(N_PLAYERS)]

# Draws 22-43: a target BMI for each player (not printed itself)
bmi_target = [random.gauss(23.5, 1.2) for _ in range(N_PLAYERS)]

# Draws 44-65: Age_years
age = [round(random.gauss(23.5, 2), 1) for _ in range(N_PLAYERS)]

# Draws 66-87: TrainingAge_years
training_age = [round(random.gauss(10, 2), 1) for _ in range(N_PLAYERS)]

# Draws 88-109: BodyFat_pct
body_fat = [round(random.gauss(10.5, 1.8), 1) for _ in range(N_PLAYERS)]

# Draws 110-131: VO2max_ml_kg_min
vo2max = [round(random.gauss(59, 3.5), 1) for _ in range(N_PLAYERS)]

# Draws 132-153: HRmax_bpm, whole numbers
hrmax = [round(random.gauss(195, 4)) for _ in range(N_PLAYERS)]

# BodyMass_kg: target BMI times the squared (rounded) height in metres
body_mass = []
for i in range(N_PLAYERS):
    height_m = height[i] / 100
    body_mass.append(round(bmi_target[i] * height_m ** 2, 1))

# BMI_kg_m2: recomputed from the rounded body mass and rounded height
bmi = []
for i in range(N_PLAYERS):
    height_m = height[i] / 100
    bmi.append(round(body_mass[i] / height_m ** 2, 1))

# Table S3, in its own column order
print("Subject_ID,Age_years,Height_cm,BodyMass_kg,BMI_kg_m2,BodyFat_pct,"
      "TrainingAge_years,VO2max_ml_kg_min,HRmax_bpm")
for i in range(N_PLAYERS):
    print(f"S{i + 1:02d},{age[i]},{height[i]},{body_mass[i]},{bmi[i]},{body_fat[i]},"
          f"{training_age[i]},{vo2max[i]},{hrmax[i]}")
```

- **Distributions.** Six normal columns with round means and SDs: height 181 ± 5 cm, age
  23.5 ± 2 years, training age 10 ± 2 years, body fat 10.5 ± 1.8 %, VO2max 59 ± 3.5, HRmax
  195 ± 4 bpm; and a target BMI of 23.5 ± 1.2. All are rounded to one decimal, HRmax to a
  whole number.
- **Stream positions.** One seed, 154 consecutive normal draws, in the order height (0–21),
  target BMI (22–43), age (44–65), training age (66–87), body fat (88–109), VO2max (110–131),
  HRmax (132–153). This is not the table's column order.
- **Derived columns.** Body mass uses the unrounded target BMI and the *rounded* height; the
  printed BMI uses the rounded body mass and the rounded height. The other combinations of
  rounded and unrounded inputs reproduce only 8–15 of the 22 body-mass cells (observation 3).
- **What the paper says.** The values are presented as the players' measured baseline
  characteristics. We found no statement in the article, the table title or the supplementary
  file that they were simulated or generated.
- The screen matched six columns (131 of 132 cells). It fitted BMI directly as
  `23.495 + 1.208 z` on draws 22–43 and set one BMI cell aside (block F1B3 in "Generator
  details"). This reproduction replaces that fit with the derived recipe above, which reproduces
  all 22 BMI cells, and adds body mass and HRmax.

"How to reproduce" above shows how to run and check it.

## Published vs generated values

First and last rows; `compare.csv` has all 176 pairs, with the exact generated values.

<table>
<tr><th rowspan="2">Table S3 column</th><th colspan="2">S01</th><th colspan="2">S02</th><th colspan="2">S21</th><th colspan="2">S22</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td><code>Age_years</code></td><td>24.8</td><td>24.8</td><td>24.2</td><td>24.2</td><td>25.4</td><td>25.4</td><td>20.6</td><td>20.6</td></tr>
<tr><td><code>Height_cm</code></td><td>180.3</td><td>180.3</td><td>180.1</td><td>180.1</td><td>183.7</td><td>183.7</td><td>173.7</td><td>173.7</td></tr>
<tr><td><code>BodyMass_kg</code></td><td>75.2</td><td>75.2</td><td>78.1</td><td>78.1</td><td>79.8</td><td>79.8</td><td>73.9</td><td>73.9</td></tr>
<tr><td><code>BMI_kg_m2</code></td><td>23.1</td><td>23.1</td><td>24.1</td><td>24.1</td><td>23.6</td><td>23.6</td><td>24.5</td><td>24.5</td></tr>
<tr><td><code>BodyFat_pct</code></td><td>11</td><td>11.0</td><td>10.8</td><td>10.8</td><td>6.2</td><td>6.2</td><td>11.8</td><td>11.8</td></tr>
<tr><td><code>TrainingAge_years</code></td><td>10.1</td><td>10.1</td><td>10.5</td><td>10.5</td><td>12.4</td><td>12.4</td><td>10</td><td>10.0</td></tr>
<tr><td><code>VO2max_ml_kg_min</code></td><td>60.9</td><td>60.9</td><td>57.1</td><td>57.1</td><td>58.6</td><td>58.6</td><td>60.1</td><td>60.1</td></tr>
<tr><td><code>HRmax_bpm</code></td><td>202</td><td>202</td><td>188</td><td>188</td><td>191</td><td>191</td><td>197</td><td>197</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Table 1 is computed from Table S3.** All 8 means and all 8 SDs in Table 1 equal the
   Table S3 values rounded, for example height 180.914 ± 3.575 (Table 1: 180.9 ± 3.6) and HRmax
   195.682 ± 4.133 (195.7 ± 4.1). The generator's own constants are rounder: height 181 ± 5,
   HRmax 195 ± 4.
2. **BMI is consistent with body mass and height.** `BodyMass_kg / (Height_cm/100)^2` of the
   printed cells, rounded to one decimal, equals `BMI_kg_m2` in 22 of 22 rows.
3. **Only one way of deriving body mass works.** Unrounded target BMI × rounded height²
   reproduces 22 of 22 body-mass cells. With the BMI draw rounded first, 8 of 22; with
   unrounded height, 15 of 22. Taking the BMI draw itself, rounded, as the BMI column gives 20 of
   22.
4. **The stream is Python's, not NumPy's.** `np.random.seed(42)` with the same recipe gives 0 of
   22 height cells.
5. **Tables 2–4 of the article and Tables S1–S2.** Recomputed from Tables S1 and S2, 89 of the
   100 means (20 markers × 5 time points) agree with Tables 2–4 at the printed precision. Most of
   the other 11 differ in the last digit (WBC and sprint time are printed with one more decimal in
   the article than in Tables S1–S2). The T:C ratio is the exception: Table S1 gives T0 and T1
   means of 0.0418 and 0.0368, and Table 3 gives 0.043 and 0.039. Only 42 of the 100 SDs agree.
   For cortisol, MVC, urea, irisin and DOMS the article's SDs are 1.25 to 5.04 times the SDs of
   the supplementary values (cortisol at T1: 47.1 in Table S1, 109.6 in Table 3; DOMS: 0.258 at
   every time point in Table S2, 1.0–1.3 in Table 4).
6. **Values below zero.** Table S1 has an IL-6 of −0.1 pg/mL (S16, T4) and an hsCRP of
   −0.1 mg/L (S21, T1). Table S2 has a DOMS score of −0.1 (S08, T0) on the 0–10 scale.
7. **DOMS follows one pattern for every player.** Each player's DOMS at T1, T2, T3 and T4 equals
   their T0 value plus 1.2, 6.0, 8.0 and 4.0, for all 22 players.
8. **T:C ratio.** The `TC_ratio` column of Table S1 (printed as a percentage) is within 0.014 of
   testosterone / cortisol × 100 in all 110 rows, and equal at the printed two decimals in 56.
9. **Tables S1 and S2 do not match the screened generators.** An `rngdetect` screen of the 100
   per-time-point columns (20 markers × 5 time points, 22 values each) found no match (`screen/`).

## Figures

The Table S3 values appear in no figure; Table 1 summarises them. The supplementary Figures
S1–S7 plot the biomarker and performance data of Tables S1 and S2, which are not reproduced, so
no figure comparison was made.

## Not explained

- **Tables S1 and S2** (biomarkers; CMJ, sprint, MVC and DOMS: 110 rows each, 22 players × 5
  time points) are not reproduced. We tried: correlation scans of every column, whole and split
  by time point, against the first 60,000 `random.gauss` and `random.random` draws of seed 42 at
  strides 1, 2, 5, 16, 17 and 20 (best correlation 0.91, no exact match); and an `rngdetect`
  screen of the 100 per-time-point columns (observation 9, outputs in `screen/`). The DOMS column
  has a structure (observation 7) that a per-player value plus fixed time-point offsets would
  give, but its 22 T0 values are not reproduced either.
- **Why some SDs in Tables 2–4 differ from Tables S1–S2** while every mean agrees
  (observation 5).

## Open checks

- Whether the authors' file `elitesoccer.csv` read by the R code in "Methods S2" matches
  Table S1/S2.
- Whether Tables S1 and S2 follow a recipe with per-player baselines and time-point effects
  drawn from another generator or seed outside the screened index.

## Status

- Found with `rngdetect` version 0.6.1 (Europe PMC table screen, supplementary PDF, 2026-12-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why
  the values entered the paper.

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

- The stream is CPython's `random.Random(42)`: Mersenne Twister MT19937 seeded through
  `init_by_array`, with `gauss()` drawing normals in pairs (Box–Muller on two 53-bit uniforms)
  and caching the second. All 154 draws are consecutive `gauss()` calls with no other use of the
  generator in between. `random.gauss(mu, sigma)` returns `mu + z * sigma`.
- NumPy's `np.random.seed(42)` gives a different normal stream (observation 4), and R's
  `set.seed(42); rnorm()` is in the screen's index and did not match. The paper names R for its
  statistics; no replay in R is included because R's own generators do not produce these values.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | supplementary PDF p. 11, Table S3 | `random.seed(42)`, then 66 × `random.gauss(23.5, 2)` | — | 44–65 | 22 of 22 |
| F1B2 | supplementary PDF p. 11, Table S3 | `random.seed(42)`, then 22 × `random.gauss(181, 5)` | — | 0–21 | 22 of 22 |
| F1B3 | supplementary PDF p. 11, Table S3 | `random.seed(42)`, then 44 × `random.gauss(23.495, 1.208)` | — | 22–43 | 21 of 21 |
| F1B4 | supplementary PDF p. 11, Table S3 | `random.seed(42)`, then 110 × `random.gauss(10.5, 1.8)` | — | 88–109 | 22 of 22 |
| F1B5 | supplementary PDF p. 11, Table S3 | `random.seed(42)`, then 88 × `random.gauss(10, 2)` | — | 66–87 | 22 of 22 |
| F1B6 | supplementary PDF p. 11, Table S3 | `random.seed(42)`, then 132 × `random.gauss(59, 3.5)` | — | 110–131 | 22 of 22 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `table_s3.csv` | Table S3, transcribed (22 players, 8 columns) |
| `table_s1.csv`, `table_s2.csv` | Tables S1 and S2, transcribed (110 rows each), used by `checks.py` |
| `replay.py` | regenerates Table S3 and compares every cell; writes `compare.csv` |
| `compare.csv` | published, generated (exact) and diff for every Table S3 cell |
| `checks.py` | Table 1–4 recomputations and other checks that need no generator |
| `screen/` | the per-time-point Table S1/S2 columns screened with `rngdetect`, and its output |
| `requirements.txt` | `numpy` (for `checks.py`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The authors declare that financial support was received for the research, authorship, and/or publication of this article. This work was supported by the Fundamental Research Funds for the Central Universities under the project titled “Research on the Effects and Mechanisms of Aerobic Exercise Combined with Cistanche deserticola Extract on Improving Obesity-Induced Adipose Tissue Dysfunction through Reprogramming the GSNOR/Beclin-1 Signaling Axis” (Project No. 2026QN023). This work was supported by the Peking University Medical–Qingyan Boshi Joint Laboratory for Skin Nutrition and Anti-Aging (No. L202206) and, in part, by the Peking University Health Science Center through projects including “Research on the Mechanisms of Anti-Aging Nutritional Interventions for Maintaining Athletes’ Health and Functional Capacity” (Nos. YFF25001838, and BSU20250728) and “Research on the Effects of Anti-Aging Nutritional Interventions on Athletes’ Skin Health” (Nos. YFF24000662, and BSU20240500). This study was supported by the Youth Program of the Ministry of Education, Humanities and Social Sciences Fund under the project titled “Research on Precision Exercise and Nutritional Interventions for Obese Older Adults Based on Large Language Models” (Project No. 25YJC890020). This work was supported by the Beijing Higher Education Society’s Sub-Committee on University Student Employment and Entrepreneurship Research under the project titled “Research on the Transformation Path and Mechanism of Innovation and Entrepreneurship Competition Achievements among University Students—Based on the Practice of Sports Universities” (Project No. DXSJCFHMS2025023). This study was supported by the BSU Project (No. BSU20260155) under the project titled “Research on Precision Exercise and Nutritional Interventions for Obese Adolescents Based on Multi-modal Large Language Models and Its Mechanisms.” This work was supported by the National Natural Science Foundation of China (82304718), the Beijing Natural Science Foundation (7232303), and the CACMS Innovation Fund (CI2023E002, CI2024E003). This work was supported by the General Administration of Sport of China, Project on Artistic Performance Training Support for the National Figure Skating Team Preparing for the Milan Winter Olympic Games (No. BSU20240682)."
