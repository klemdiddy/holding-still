# Pre-registration log — Holding Still

**Provenance, stated plainly.** This log was reconstructed on
2026-12-23 from the lab notebook (`heron-experiment-series.md`) and
the VQE plan/answer-key documents. The predictions below were written
down in those working documents before their runs — that is the
record that exists — but they were **not** independently timestamped
or publicly committed at the time they were made. This reconstruction
does not pretend otherwise. From the frozen prediction at the end of
this log onward, predictions in this project are committed to this
repository (and hashed) *before* their circuits exist, which is the
stronger standard this log is the bridge to.

## Reconstructed registrations (from the lab notebook)

### 2026-12-17 — algorithm-day predictions (recorded in the notebook as registered in advance)
- Bernstein–Vazirani: secret string 1001 dominant at 90%+ on hardware.
  **Outcome: HIT** — 1001 at 94.93% (job dci6m2kf4m3s73ccttbg).
- Deutsch–Jozsa constant oracle: correct output at 90%+.
  **Outcome: HIT** — 97.18% (job dci718u3bgfs73dn5hm0).
- Deutsch–Jozsa balanced oracle: output 101 dominant.
  **Outcome: HIT** — 95.78% (job dci71o4f4m3s73ccuc3g).

### 2026-12-18 — GHZ ladder extension (written before the runs)
- Prediction: GHZ-20 all-agree 67–68% and GHZ-24 all-agree 61–63%,
  from the ~2.15%/qubit exponential fit to the Day-1 ladder.
  **Outcome: GHZ-24 HIT** — 62.19%, inside its 61–63% band.
  **GHZ-20 graded as measured** — 68.75% against the registered
  67–68% band is 0.75 points *above* the top of the band, outside
  it; this log originally called it a hit ("top edge of band"),
  which was generous. Corrected 2026-12-23 on deep review: the
  value stands as measured, not rounded into a hit.
  (Jobs dcikq61kg2os73ejpv2g, dcikqe1kg2os73ejpvi0.)

### Registered before Day 3 (by 2026-12-22) — the three-day baseline test
- Prediction: Day-3 CHSH S = 2.72 ± 0.02 (band 2.70–2.74).
  **Outcome: HIT** — S = 2.701, just inside the lower bound
  (jobs dclck0m3bgfs73drl9ag et al.).
- Prediction: Day-3 GHZ-16 all-agree within one percentage point of 73%.
  **Outcome: HIT** — 73.75% (job dclclu63bgfs73drld5g).

### 2026-12-22 — readout-error mitigation (scoring rule set before the runs)
- Prediction: readout correction recovers several GHZ-16 points;
  scoring rule fixed in advance: recovery of ≥ 2 points = the
  relaxation/readout model holds.
  **Outcome: HIT, stronger than predicted** — fresh GHZ-16 raw 75.58%
  corrected to ≈ 91.0%, a recovery of +15.4 points (calibration jobs
  dcldnh4f4m3s73chi3kg, dcldnrm3bgfs73drnhag; GHZ job
  dcldo6sf4m3s73chi4l0).

### 2026-12-22/23 — VQE on H₂ (from the session plan and the Phase 0 answer key)
- Prediction (position): the hardware energy minimum lands within
  ~0.05 Å of the ideal position; simulator equilibrium 0.735 Å.
  **Outcome: HIT, exact on the grid** — the corrected hardware
  dissociation curve (Phases A + B, 2026-12-23) minimises at
  R = 0.735 Å.
- Prediction (energy): raw hardware energy above ≈ −1.137 Ha, with
  readout mitigation closing part of the gap.
  **Outcome: HIT** — corrected minima within 0.0097 Ha of exact at
  every swept bond length; best single point −1.1342 ± 0.0049 Ha at
  the predicted θ*; correction closed roughly two-thirds of the raw
  gap at 0.735 Å.

### 2026-12-23 — GHZ-32 prediction test
- Registered bands: 51–55% (experiment slate) and 48–56% (proposal
  draft), extrapolated log-linearly from the ladder at n ≤ 24.
  **Outcome: MISSED, both bands** — measured all-agree 47.33%
  (job dcm100m3bgfs73dsnqd0, 8,192 shots), 0.7 points below the wider
  band's floor. The ladder decays faster between n = 24 and n = 32
  than the extrapolation predicted. Recorded as a clean miss; the
  prediction stands in this log unedited, next to the result.

## Frozen prediction — committed 2026-12-23

**Readout-corrected GHZ ladder** (n = 3, 5, 8, 12, 16, 20, 24;
same-session calibration at every rung; two-string correction as
specified in the file). Full text, derivation, bands, and scoring
rule: [`predictions-corrected-ghz-ladder.txt`](predictions-corrected-ghz-ladder.txt).

- File: `predictions-corrected-ghz-ladder.txt`
- Frozen: 2026-12-23
- SHA-256 of the prediction file:
  `0830b272b672f555a356030ced247fb0faabf26213167ab2b85411d5cb77893c`
- Verify: `sha256sum predictions-corrected-ghz-ladder.txt` in this
  directory must reproduce the hash above. If it does not, the file
  has changed since freezing and the prediction is void until the
  discrepancy is explained in this log.
- Status at freezing: **not yet run.** This is the one forward
  prediction in the project, and the first to be frozen to this
  standard.

## Protocol deviation — Day 5 (2026-12-26)

The provenance note at the top of this log says that, from the frozen
prediction onward, predictions are committed to this repository and
hashed *before* their circuits run. The Day-5 bracketed-CHSH
pre-registration did not meet that standard. Its predictions were
recorded in the lab notebook before the run, but the file was committed
here at 20:15 ET, after the run ended at 18:39 ET, and no hash was
published beforehand. Its grades should be read at the weaker,
notebook-only standard of the reconstructed entries above.

## Withdrawn before running — Day 6 (2026-12-27)

`day6-per-setting-chsh.md` was published on 2026-12-26 at 23:56 ET and is
withdrawn. **No Day-6 job was submitted.** Its premise, that the individual
settings shifted on 2026-12-23, was wrong: that day's circuits used the opposite
sign for the measurement angles, so settings with the same label were different
circuits. Matched by circuit, the settings agree across all five days. The error
was found while checking the job records before the run. The file and its scoring
script are left unedited as the record of what was withdrawn.

## Frozen before running — Day 6, repeated-rotation test (2026-12-27)

`day6-angle-amplification.md` predicts whether qubit 1's final rotation really
turns about 1.4 degrees too far. It replaces the withdrawn test above.
**Not yet run** when this entry was published.

SHA-256:

- Prediction, `preregistration/day6-angle-amplification.md`:
  `d3745bd2b9d58dbe3540e6f60a86124f65c18a8500e88227a6c64c5415905548`
- Scoring script, `analysis/day6-angle-score.py`:
  `eed87d296e0036735296b2e89e947f53189832683664dc0541d8d4216f119184`
- Circuits, `cat circuits/day6-angle/*.qasm | sha256sum`:
  `25118a2c93a7c7b089fd721a6942be1ac04afb3b9db28d5e127bf950e3757d45`
