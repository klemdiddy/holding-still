# Day-5 bracketed-calibration CHSH — pre-registration (2026-12-26)

*Recorded in the project lab notebook (`heron-experiment-series.md`) before any
Day-5 job ran, and extracted verbatim in substance for this repository update on
2026-12-26. Design chosen by the author ("bracket the block").*

## Design

The exact Day-1 CHSH circuits and settings, 16,384 shots each, with a
prepare-and-measure calibration pair (|00> and |11>, 8,192 shots each, same two
physical qubits) run immediately before the first setting and immediately after
the last. Run order: Cal-Open |00>, Cal-Open |11>, (0°, 45°), (0°, −45°),
(90°, 45°), (90°, −45°), Cal-Close |00>, Cal-Close |11>. Estimated cost
≈ 0.71 RU against a balance of 1.533031 RU.

## Registered predictions (written before any job ran)

1. Raw S lands in [2.69, 2.73] (four-day raw range 2.701–2.725).
2. Corrected S lands in [2.79, 2.86] (corrected days so far: 2.803, 2.825).
3. Within-session readout drift is small: each of the four calibration epsilons
   agrees between the opening and closing pairs within 0.005, **and** corrected S
   computed from the opening vs the closing calibration differs by ≤ 0.007
   (half the 0.013 cross-session spread seen on Dec 23).

## Frozen analysis method (decided before the data exists)

Headline corrected S uses the average of the opening and closing epsilons, full
tensor-product assignment-matrix inversion, the pipeline validated on Day 3.
Opening-only and closing-only corrected S are reported as the sensitivity. No
other calibration or method may be substituted after the fact.
