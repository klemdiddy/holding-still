# Holding Still

**An open longitudinal characterisation of a NISQ device — a repeatable
pre-registered protocol and reference dataset, with ibm_kingston as
dataset #1.**

By an independent researcher — no university, no lab, no company —
working on a free IBM Quantum Open Plan account.

## Why this exists

Quantum hardware results are usually published as single runs: one
day, one calibration cycle, one best number. Almost nobody publishes
what a device does *repeatedly*, under predictions written down in
advance — which is the question that decides whether a result can be
built on. This repository is one complete, independently produced
repeat series: every job's counts, the predictions registered before
the runs and graded after them (hits *and* a miss), the invalid runs
flagged rather than dropped, and an analysis script that recomputes
every headline number from the raw data.

## Headline results (December 2026, ibm_kingston, Heron r2)

- **Four-day CHSH reproducibility.** S = 2.716, 2.725, 2.701, 2.709
  across four separate days and calibration cycles — mean **2.713**,
  sample sd 0.010. A chi-square test against a constant gives
  χ² ≈ 2.4 on 3 degrees of freedom (p ≈ 0.50): **the day-to-day
  spread in S is consistent with shot noise alone; no detectable drift
  in S** at the ±0.012 level. **The individual settings were stable too, once
  matched by circuit** (all four settings together: χ² ≈ 9 on 12 dof;
  χ² ≈ 11 on 16 dof with Day 5). Matching matters because the
  2026-12-23 circuits used the opposite sign for the measurement
  angles, so that day's ±45 labels correspond to ∓45 on the other
  days; S is unaffected. *Correction, 2026-12-27: this README briefly
  said the settings had drifted on 2026-12-23. That was wrong. It
  compared mismatched circuits.* (Stated honestly: this mean sits ~3σ *below*
  the best published single Kingston run we could find, 2.752 ± 0.006
  — the gap of 0.039 measured against the four-day sample sd of
  0.010 combined with the published ±0.006.
  The claim is stability, not parity with the best run.)
- **GHZ-16 reproducibility.** All-agree populations 73.2%, 73.1%,
  73.75%, 73.14% across the four days — mean **73.30%**. Entanglement
  at n = 16 is certified independently by a parity-oscillation
  fidelity measurement, F = 0.657 > 0.5. **A fifth run is not in that
  mean:** a second GHZ-16 on 2026-12-22, taken in the readout-mitigation
  session, gave 75.57%, which is 2.3 points (≈4.3σ of shot noise) above
  the baseline mean. The four baseline runs agree within shot noise
  (χ² ≈ 1.2 on 3 dof); all five do not (mean 73.76%, χ² ≈ 19 on 4 dof).
  The cause is not established, so the claim is stability across the
  four baseline runs, not across every GHZ-16 run.
- **Readout-corrected CHSH.** With same-session readout calibration,
  **S = 2.803 ± 0.012** by full assignment-matrix inversion (2.804 by
  the visibility-scaling cross-check) — 0.025 ± 0.012 (≈2σ) from the
  Tsirelson bound 2√2. Statistically consistent with the quantum maximum; not
  claimed equal to it. The corrected GHZ-16 all-agree population for
  the mitigation-session run is ≈ 91.0% — a two-string *population
  estimate* under an independent-readout model, **not a fidelity**,
  and labelled as such everywhere. The corrected series has since grown to three days: **2.803** (Dec 22), **2.825** (Dec 23, from a same-session calibration pair originally run for the VQE session), and **2.844** (Dec 26, bracketed calibration — see the Day-5 note below).
- **VQE on H₂, complete.** A simulator answer key first (which caught
  a ground-state sector/labelling error in the naive circuit
  construction *before* any hardware time was spent), then the
  hardware dissociation curve: corrected minima within ~0.01 Ha of
  the exact energy at every swept bond length, and the curve's
  minimum at **R = 0.735 Å — exactly the simulator equilibrium**,
  inside the registered ~0.05 Å band. Two independent mitigation
  routes bracket the exact energy (readout correction −1.1342 Ha;
  zero-noise extrapolation −1.1396 Ha; exact −1.137306 Ha). Caveat:
  the VQE circuits ran on physical qubits 0–1, whose two-qubit error
  rate is ~5× the device's best pair — the reported noise floor is
  that pair's, not Kingston's best.
- **Day 5 — bracketed-calibration CHSH (2026-12-26).** The Day-1
  settings repeated with a readout-calibration pair run immediately
  before and after the block, predictions and correction method frozen
  in writing first. Raw **S = 2.720** (five-day series: 2.716, 2.725,
  2.701, 2.709, 2.720); corrected **S = 2.844** by the frozen
  averaged-bracket method. The registered drift prediction **split**:
  per-epsilon drift stayed inside its 0.005 bound, but corrected S from
  the opening calibration alone (2.854) vs the closing (2.834) spread
  0.020 against a registered ≤ 0.007 bound — a miss on that clause,
  reported as one. What the bracket bought was not a smaller systematic
  but a *measured* one: corrected S from this protocol carries
  ≈ ±0.010 calibration systematic, measured inside a single session.
  Combined with shot noise in the settings and calibration (±0.013), the
  total is **S = 2.844 ± 0.016**. The central value lies 0.015 *above*
  the Tsirelson bound 2√2 ≈ 2.828, by about 0.9σ: consistent with the
  bound, and not evidence of exceeding it. Readout inversion can
  overshoot a physical limit in this way.
- **A registered prediction that missed, reported as a miss.**
  Extrapolating the GHZ ladder, the GHZ-32 all-agree population was
  predicted at 48–56%. Measured: **47.33%** (8,192 shots) — below the
  band. The ladder decays faster between n = 24 and n = 32 than the
  log-linear extrapolation predicted. A pre-registration system that
  only publishes its hits is not a pre-registration system.

## What's in this repository

- `data/jobs.csv` — every job in the series: date, experiment, job
  ID, backend, shots, cost in RU, and counts. `counts_status` is
  honest about granularity: `full` (complete outcome distribution),
  `extremes_only` (all-zeros / all-ones / other, the granularity the
  record keeps for GHZ runs), `partial`, `summary_only` (the notebook
  recorded a summary statistic, not counts), or `not_recorded`. Rows
  are never silently upgraded: where the notebook lacks counts, the
  row carries its recorded summary and says so.
- `data/vqe_counts.json` — the complete VQE record: Phase A and
  Phase B counts per (R, θ, basis), both sessions' readout
  calibration pairs, the zero-noise-extrapolation jobs, and the
  Phase 0 simulator answer key (Hamiltonian coefficients per bond
  length, in both the ansatz labelling and the raw ParityMapper
  labelling).
- `data/chsh_correction_inputs.json` — the per-qubit readout flip
  rates behind the corrected CHSH, with their provenance and their
  one-sided caveat (the 1→0 rates are lower bounds).
- `analysis/recompute.py` — recomputes every headline number above
  from `data/` and prints computed-vs-notebook comparisons.
  `analysis/recompute_output.txt` is the saved output of the
  verification run of 2026-12-23: **all checks MATCH.**
- `analysis/day4-chsh-correction-2026-12-26.py` — the Dec 23 readout
  correction (Phase B pair, with the Phase A sensitivity), validated by
  reproducing the published Dec 22 corrected values exactly.
- `analysis/free-analysis-pass-2026-12-26.py` — drift anatomy of the
  four-day series, the correction-systematic estimate, and the finding
  that Days 1–2 cannot be readout-corrected from the record (no
  calibration pair exists for those days).
- `analysis/day5-bracketed-chsh-analysis-2026-12-26.py` — the Day-5
  bracket analysis: raw and corrected S under opening, closing, and
  averaged calibrations.
- `analysis/review-checks-2026-12-26.py` — post-publication checks: total
  uncertainty on the Day-5 corrected S, all five GHZ-16 runs together,
  and stability of the individual CHSH settings, matched by circuit.
  Saved output:
  `analysis/review_checks_output.txt`.
- `notes/` — lab-notebook entries for the 2026-12-26 additions,
  including the Day-5 process caveat (the opening calibration was
  ~35 minutes old when the settings ran; the timing is recorded as
  it happened).
- `preregistration/` — the pre-registration log (reconstructed from
  the lab notebook on 2026-12-23 and labelled as such — the early
  predictions were written in working documents, not independently
  timestamped) and the project's one forward prediction, frozen and
  hashed before its circuits exist:
  - `predictions-corrected-ghz-ladder.txt`
  - `day5-bracketed-chsh-2026-12-26.md` — the Day-5 predictions and
    frozen analysis method, recorded in the lab notebook before the
    run and extracted for this update. **It was committed here after
    the run, not before** (run ended 18:39 ET, committed 20:15 ET), so
    this repository cannot independently prove the timing.
  - SHA-256 of `predictions-corrected-ghz-ladder.txt`:
    `0830b272b672f555a356030ced247fb0faabf26213167ab2b85411d5cb77893c`
- `submission/` — the distilled grant-application answers this
  dataset supports.

## How to recompute

```bash
python3 analysis/recompute.py   # needs numpy; everything else is stdlib
```

The script reads only `data/`, recomputes the four daily CHSH S
values and their mean, the shot-noise chi-square, the four GHZ-16
values and their mean, the readout-corrected CHSH (full assignment-
matrix inversion), the corrected GHZ-16 population, all VQE energies
(raw and readout-corrected), the parabola minima, the hardware
equilibrium bond length, and the ZNE bracket — and flags any value
that disagrees with the lab notebook.

## Data notes and known gaps

- **Job count.** `jobs.csv` has **119 rows** — every distinct job ID
  named in the lab notebook, and the runtime ledger reconciles
  session-by-session to the final balance. An earlier draft figure
  of "108 jobs" was traced to an account workload-list count and
  matched no count derivable from the notebook; the notebook's one
  ID-shaped string not in this file is a mistranscription the
  notebook itself corrects (see the last bullet). Resolved
  2026-12-23; the proposal text now says 111 throughout. The final eight rows are the Day-5 bracketed-calibration session of 2026-12-26, added the same evening (119 rows total).
- **Invalid runs are included and labelled**: four teleportation jobs
  truncated by the Composer, and a six-job patience test whose delays
  the Composer silently transpiled to zero — marked "do not cite" in
  the record, and still marked here.
- **Costs** are per-job where the notebook records them; several
  early sets were recorded only as set totals, which is what the
  notes column says. Total series spend reconciles to a final
  balance of 1.533031 RU of the 10 RU allowance, including one
  0.301815 RU discrepancy that was traced to a single mis-tallied
  job (noted on its row). Day 5 (2026-12-26) spent a further 0.708288 RU, bringing the balance to 0.824743 RU; its eight jobs are recorded as a session total, not itemised per job.
- One GHZ-16 parity job ID was mistranscribed in an early report;
  the corrected ID (verified against the account job list) is used
  and noted on its row.

## The protocol

The method, in one paragraph: choose workloads that answer a
stability question (CHSH, a GHZ ladder, calibration pairs); write the
predictions down *before* the runs, with bands and a scoring rule;
repeat the identical circuits across days and calibration cycles;
take readout calibration in the same session as the data it corrects;
test the repeat series for drift against shot noise, not against
hope; publish the raw counts, the invalid runs, and the misses. A
full step-by-step protocol document, with a pre-registration
template, is a deliverable of the funded project.

## License

Data (everything under `data/` and `preregistration/`) is licensed
**CC BY 4.0** — see `LICENSE-DATA`. Code (`analysis/`) is licensed
**MIT** — see `LICENSE`.

## Status

Dataset assembled 2026-12-23 from the lab notebook and published the
same day, ahead of Milestone 1 of the project it supports. The Unitary
Foundation microgrant application it supports has since been submitted;
no decision has been received.

Updated 2026-12-26 (evening): Day 5 added — 8 jobs, 119 total — with its
pre-registration, lab notes, and analysis code. Prepared after the Quantum
Agent Bench authors independently recomputed the December 22 and 23 values from the public record and asked for the complete record, fifth day included.
