# Day 6 prediction: is qubit 1's final rotation off by about 1.4 degrees?

**Status: published before running. No job had been submitted when this file was pushed.** The time that counts is GitHub's own push record, not the commit date. Any result belongs in a separate file; this one stays unedited.

## Where the idea came from

This is an exploratory lead, found after looking at the data. Across the five days of raw CHSH counts, qubit 1's final RX gate acts as if it turns too far by an average of **1.39 +/- 0.11 degrees** (chi-square 6.1 on 9 degrees of freedom, so steady from day to day). The figure averages the 45 and 135 degree gates, so the two errors should add up to **2.78 +/- 0.22 degrees**. The CHSH data cannot say how that total is split. Reproduce with `analysis/angle-offset-2026-12-27.py`.

This replaces the withdrawn Day-6 per-setting test. That test rested on a drift claim that was wrong.

## The test

Use qubit 1 alone. Repeat one gate many times so a small error adds up, then measure. Each gate is run at two lengths, chosen so a perfect gate gives 50% ones at both. An angle error pushes the two results in opposite directions; readout error pushes them the same way and largely cancels.

| Gate | Repeats | Circuit files (`circuits/day6-angle/`) |
|---|---|---|
| rx(pi/4), 45 degrees | 10 and 14 | rx45x10, rx45x14 |
| rx(3*pi/4), 135 degrees | 6 and 10 | rx135x6, rx135x10 |
| sx, 90 degrees (control) | 9 and 11 | sxx9, sxx11 |

- Backend `ibm_kingston`, physical qubit 1, submitted through Composer.
- 4,096 shots per job. 12 jobs: the six circuits in the table's order, then the same six in reverse order.
- Expected cost about 0.63 RU of the 0.82 RU left.
- A barrier after every gate, so the compiler should not merge them.

## Predictions

| | Prediction | Hit if |
|---|---|---|
| **P1** (main) | The 45 and 135 degree errors add up to about 2.8 degrees | sum is between 2.20 and 3.40 |
| **P2** (control) | The standard sx gate shows no such error | within +/-0.30 degrees |
| **P3** (type) | No side taken. If P1 hits, the 45 degree gate's share of the sum decides | 0.42 to 0.58: fixed offset. 0.17 to 0.33: grows with angle. Otherwise: neither |
| **P4** (stability) | The first six and last six jobs agree | chi-square at or below 11.34 on 3 degrees of freedom |

For reference, a fixed offset means about 1.4 and 1.4 degrees. An error that grows with angle means about 0.7 and 2.1.

## What each result would mean

- **P1 hits, P2 hits:** the error is real, sits in the direct-angle RX gate, and appears without the second qubit.
- **P1 hits, P2 misses:** the error is not specific to the direct-angle RX gate.
- **Both RX errors within +/-0.30 degrees:** the gate is fine by itself. The CHSH shift then needs another cause, such as something present only after the two-qubit gate. The lead as stated here is wrong.
- **P1 misses any other way:** reported as a miss, with the measured values and no type assigned.
- **P4 misses:** the error moved during the run. Everything is still reported, and P1 to P3 are marked unstable.

One qubit on one chip on one day cannot support a claim about IBM devices in general.

## Rules for the run

1. After job 1, open its job page and count the gates IBM actually received. If there are not 10 separate RX gates, stop, keep the job in the record, and do not score.
2. Record job ID, start time, gates sent and raw counts for every job, plus the backend calibration time.
3. If a job fails with no counts, resubmit it once and note it. A job that returned counts is never repeated.
4. If all 12 jobs do not finish, publish what exists as incomplete and do not score it.
5. If IBM recalibrates partway through, finish, score as written, and state it beside the result.
6. Score once with the frozen script. Publish hits and misses alike. Any further analysis is labelled exploratory.

## Frozen scoring script

`analysis/day6-angle-score.py`, SHA-256:
`eed87d296e0036735296b2e89e947f53189832683664dc0541d8d4216f119184`

Self-test: 1,000 simulated runs each for a fixed offset, an error that grows with angle, and no error, with varied readout error, qubit lifetime, random gate error and small axis errors. All 3,000 were typed correctly. P4 falsely missed about 1% of the time, as designed. Simulations only cover the kinds of noise put into them.

## Known limits

- Composer shows all the gates separately. Offline, IBM's compiler kept every gate at all four optimization levels with the barriers in place, and merged them at levels 1 to 3 without. IBM's published model of the chip does not list RX, so it was added by hand for that check. Rule 1 covers the real thing.
- The script assumes 98% contrast. A 2% error in that changes each measured angle by about 2%.
- IBM may have recalibrated the gate since Day 5. A null could mean the error was fixed, not that it never existed.

Prepared with AI assistance (Claude).
