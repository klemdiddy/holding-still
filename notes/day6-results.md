# Day 6 results: repeated-rotation test on qubit 1

Run 2026-12-27, 00:34 to 00:41 ET, on `ibm_kingston`. Plan published first, in `preregistration/day6-angle-amplification.md` (commit `4afeb0e`, on GitHub at 00:27 ET). Scored once with the published script, unedited.

**The main prediction missed.** Qubit 1's RX gate does not over-turn when it is tested by itself.

| | Prediction | Result | Verdict |
|---|---|---|---|
| P1 | rx45 and rx135 errors add up to 2.20 to 3.40 degrees | 0.11 degrees | **Miss** |
| P2 | sx error within 0.30 degrees | 0.15 degrees | Hit |
| P3 | type of RX error (no single type was predicted) | "no error seen" | Not a hit or a miss |
| P4 | the two halves of the run agree (chi2 at most 11.34) | 2.4 | Hit |

Errors per gate, shot noise only: rx45 +0.054 +/- 0.038, rx135 +0.054 +/- 0.057, sx +0.145 +/- 0.046 degrees.

## Counts

4,096 shots per job. Full record: `data/day6-angle-counts.json`.

| Circuit | First half (0 / 1) | Second half (0 / 1) |
|---|---|---|
| rx45 x10 | 2056 / 2040 | 1996 / 2100 |
| rx45 x14 | 2077 / 2019 | 2065 / 2031 |
| rx135 x6 | 2078 / 2018 | 2044 / 2052 |
| rx135 x10 | 2070 / 2026 | 2113 / 1983 |
| sx x9 | 2042 / 2054 | 1999 / 2097 |
| sx x11 | 2123 / 1973 | 2121 / 1975 |

## Things to know about the run

- All 12 jobs finished. None was repeated.
- The last job took 4 min 28 s; the others checked took 6 to 7 s. Its cause is unknown.
- IBM's page showed a calibration time of about 23:59 ET when checked before the run, and about 00:26 ET when checked after it. When the change took effect, relative to the 12 jobs, is not known. The rule for this case is to score as written and say so.
- The first job's submitted code showed all 10 gates still separate, so they were not merged.

## What it means

The five earlier CHSH days show a steady offset that looked like about 1.4 degrees of extra turn on qubit 1. This test rules out the simplest explanation, a faulty RX gate, for the gate as it was on this night. It does not explain the offset.

Possibilities still open, none tested:

- the offset comes from the two-qubit part of the CHSH circuit, not the final rotation;
- the gate was off on the earlier days and has since been recalibrated;
- the offset comes from something else that differs between a one-qubit and a two-qubit circuit.

Exploratory, not predicted: the sx value is about 3 standard errors from zero. It is inside the allowed band and rests on one run, so it is not claimed as an effect.
