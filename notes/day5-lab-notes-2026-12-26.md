# Day 5 — Bracketed-calibration CHSH (2026-12-26 evening, ibm_kingston)

*Lab-notebook entry, 2026-12-26. Pre-registration:
`preregistration/day5-bracketed-chsh-2026-12-26.md`. Analysis code:
`analysis/day5-bracketed-chsh-analysis-2026-12-26.py`.*

Run 17:54–18:39 ET via Composer; all 8 jobs Completed on ibm_kingston, same
physical pair (qubits 0–1). Total cost 0.708288 RU — balance 1.533031 →
0.824743 RU, reconciling exactly.

Job IDs, in run order: Cal-Open |00> `dco4d9cf4m3s73cld0r0`, Cal-Open |11>
`dco4sle3bgfs73dvkn2g`; CHSH `dco4t69kg2os73erhj60` (0°, 45°),
`dco4tmkf4m3s73cldll0` (0°, −45°), `dco4u1ks3rfc73bhedi0` (90°, 45°),
`dco4uce3bgfs73dvkpl0` (90°, −45°); Cal-Close |00> `dco4uoks3rfc73bheejg`,
Cal-Close |11> `dco4v6ks3rfc73bhefj0`. Full counts are in `data/jobs.csv`.

## Results

- Raw E: +0.6880, +0.6576, +0.6749, −0.6990 → **raw S = 2.720**. Prediction 1
  ([2.69, 2.73]): **HIT**. Five-day raw series: 2.716, 2.725, 2.701, 2.709, 2.720.
- **Corrected S (frozen method, averaged bracket epsilons) = 2.844**
  (E_corr +0.7190, +0.6875, +0.7055, −0.7318). Prediction 2 ([2.79, 2.86]):
  **HIT**. Corrected series: 2.803, 2.825, 2.844 — two consecutive rises of
  ~+0.02; individually within noise (~1.5σ each), noted as a watch item, not a
  trend claim.
- Prediction 3: **split — the epsilon clause HIT, the S clause MISSED.** All
  four epsilons agreed open-vs-close within 0.005 (drifts 0.000, 0.0032, 0.0040,
  0.0004), but corrected S from the opening calibration alone is **2.854** vs
  **2.834** from the closing — a 0.020 spread against the registered ≤ 0.007
  bound. The epsilon moves that matter pushed the correction the same direction
  instead of cancelling. Lesson recorded: bounding per-epsilon drift does not
  bound corrected-S sensitivity. Net effect of the bracket design: it did not
  shrink the calibration systematic — it *measured* it within one session.
  Corrected S values from this protocol carry ≈ ±0.010 calibration systematic
  (half-spread), superseding the ±0.007 cross-session estimate from the free
  analysis pass (`analysis/free-analysis-pass-2026-12-26.py`).

## Added in review (2026-12-26): total uncertainty

Combining shot noise in the settings and calibration (±0.013) with the
calibration half-spread (±0.010) gives corrected S = 2.844 ± 0.016. That is
0.9σ above the Tsirelson bound 2√2 ≈ 2.828, so it is consistent with the bound
and not evidence of exceeding it. See `analysis/review-checks-2026-12-26.py`.

## Process caveat (job timing)

Cal-Open actually completed in 7 seconds (17:58:52 ET) but its results page
appeared stuck on "In progress"; jobs 2–8 were submitted ~32 minutes later, so
the bracket spans ~40 minutes and the opening calibration was ~35 minutes old
when the settings ran. The bracket is therefore a ~40-minute bracket, not the
back-to-back bracket designed. Recorded as it happened.
