# Day-6 per-setting CHSH — pre-registration

**Status: frozen when this file is pushed to GitHub, before any Day-6 job is
submitted.** If the public timestamp is later than the first job, this does not
count as a pre-registration and must be reported as such.

- Scoring script: `analysis/day6-score.py`
- SHA-256 of the script: `2c7458532044d19a1cb396eec184c3e2d89e5d840a2a16f5c432bb789cdf7ad4`

## Question

Total S was stable across five days, but on 2026-12-23 all four settings moved
by 0.026–0.041 and the moves cancelled in S. Do the settings stay put on a new
day? If they move, do they move the way a shifted measurement angle would?

## What was already known (exploratory, not predicted)

The December 23 shift was found after the fact, on 2026-12-26. The reference
below leaves that day out *because* it was found to be an outlier. One shared
shift of the b angle (+2.70 degrees) fits it well: residual chi-square 2.5 on 2
degrees of freedom. That fit is a hypothesis from old data, not evidence for
itself. The physical cause is not established.

## Design

Same circuits, settings, shots, physical qubits and run order as Day 5, on
ibm_kingston. One run, eight jobs:

1. Calibration open |00>, then |11> (8,192 shots each)
2. (0, 45), (0, -45), (90, 45), (90, -45) (16,384 shots each)
3. Calibration close |00>, then |11> (8,192 shots each)

Estimated cost 0.71 RU, against a balance of 0.824743 RU.

Record for every job: job ID and start time. Record for the session: physical
qubits, circuit depth, two-qubit gate count, the backend's calibration time, and
its published error rates for the pair. Enter them in `data/day6-counts.json`.

## Reference

Unweighted mean of 2026-12-17, 12-18, 12-22 and 12-26:

| Setting | Reference E | Band (±0.016) |
|---|---|---|
| (0, 45) | +0.6884 | +0.6724 to +0.7044 |
| (0, -45) | +0.6531 | +0.6371 to +0.6691 |
| (90, 45) | +0.6709 | +0.6549 to +0.6869 |
| (90, -45) | -0.7028 | -0.7188 to -0.6868 |

The script computes the reference from `data/jobs.csv` at full precision; its
result decides any borderline case.

## Predictions

- **P1. Raw S** lands in [2.69, 2.74].
- **P2. Every setting** lands inside its band above. One outside is a miss.
- **P3. No drift.** Chi-square of the four settings against the reference is at
  most 13.28 (1% point, 4 degrees of freedom). Above that, drift is declared.
- **P4. Only if P3 misses:** one shared shift of the b angle, plus one shared
  contrast factor, explains the move, with residual chi-square at most 9.21 (1%
  point, 2 degrees of freedom). If P3 hits, P4 is reported as *not tested*.
  A hit means compatible with an angle shift, not proof of one.
- **P5. Corrected S** lands in [2.79, 2.86], using the Day-5 method: averaged
  opening and closing calibration, full matrix inversion. Values above
  2*sqrt(2) = 2.828 are inside the band because of noise and calibration error;
  they would not be evidence of exceeding the bound.

If the device behaves as it did on the four reference days, simulation gives
these chances of a hit: P1 97%, P2 95%, P3 99%. If December 23's shift recurs in
full, P1 still hits about 95% of the time, while P2 and P3 miss essentially every
time. **P1 alone therefore cannot show that the device was stable.**

## Rules

- Each prediction is scored separately and all are published, hits and misses.
- No setting, job or calibration is dropped because of its value.
- A job that errors or returns too few shots may be resubmitted once, and both
  job IDs are recorded. A job that completed is never rerun.
- If the run cannot be completed, the partial data are published as an
  incomplete run and P1–P5 are not scored.
- If the qubits or circuits differ from Day 5, say so next to the result.
- Any analysis not listed here is labelled exploratory.
- One new day can show whether drift recurs. It cannot establish how often.
