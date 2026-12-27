#!/usr/bin/env python3
"""Two checks added in the 2026-12-26 review, read directly from data/jobs.csv.

1. Total uncertainty on the Day-5 corrected CHSH, against 2*sqrt(2).
2. All GHZ-16 runs, including the second 2026-12-22 run that is not in
   the four-day baseline mean.

Run:  python3 analysis/review-checks-2026-12-26.py   (needs numpy)
"""
import csv, math, os

import numpy as np

JOBS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "jobs.csv")
rows = list(csv.DictReader(open(JOBS)))
KEYS = ("00", "01", "10", "11")

def counts(row):
    return {k: int(v) for k, v in (kv.split(":") for kv in row["counts"].split(";"))}

def pick(text):
    hit = [r for r in rows if r["date"] == "2026-12-26" and text in r["experiment"]]
    assert len(hit) == 1, (text, len(hit))
    c = counts(hit[0])
    return np.array([c[k] for k in KEYS])

print("== 1. Day-5 corrected CHSH: total uncertainty ==")
settings = [(+1, pick("(a=0,b=45)")), (+1, pick("(a=0,b=-45)")),
            (+1, pick("(a=90,b=45)")), (-1, pick("(a=90,b=-45)"))]
cals = [(pick("open |00>"), pick("open |11>")), (pick("close |00>"), pick("close |11>"))]

def corrected_S(sets, pairs):
    """Averaged-epsilon tensor-product inversion; arrays are (..., 4)."""
    eps = 0
    for c0, c1 in pairs:
        c0 = c0 / c0.sum(-1, keepdims=True); c1 = c1 / c1.sum(-1, keepdims=True)
        eps = eps + np.array([c0[..., 2] + c0[..., 3], c1[..., 0] + c1[..., 1],
                              c0[..., 1] + c0[..., 3], c1[..., 0] + c1[..., 2]])
    a0, a1, b0, b1 = eps / len(pairs)
    S = 0
    for sign, c in sets:
        p = c / c.sum(-1, keepdims=True)
        zz = p[..., 0] - p[..., 1] - p[..., 2] + p[..., 3]
        za = p[..., 0] + p[..., 1] - p[..., 2] - p[..., 3]
        zb = p[..., 0] - p[..., 1] + p[..., 2] - p[..., 3]
        da, db = a1 - a0, b1 - b0
        S = S + sign * (zz - da * zb - db * za + da * db) / ((1 - a0 - a1) * (1 - b0 - b1))
    return S

rng = np.random.default_rng(1)
draw = lambda c: rng.multinomial(c.sum(), c / c.sum(), 40000)
S = float(corrected_S(settings, cals))
stat = float(corrected_S([(s, draw(c)) for s, c in settings],
                         [(draw(a), draw(b)) for a, b in cals]).std())
syst = abs(float(corrected_S(settings, cals[:1])) - float(corrected_S(settings, cals[1:]))) / 2
total = math.hypot(stat, syst)
bound = 2 * math.sqrt(2)
print(f"  S = {S:.4f}; shot noise (settings + calibration) {stat:.4f}; "
      f"calibration half-spread {syst:.4f}; total {total:.4f}")
print(f"  2*sqrt(2) = {bound:.4f}; excess {S - bound:+.4f} = {(S - bound) / total:.2f} sigma")

print("== 2. All GHZ-16 all-agree runs (8,192 shots) ==")
runs = [("2026-12-17 baseline (percentage only)", 0.732)]
for r in rows:
    if r["experiment"].startswith("GHZ-16") and "parity" not in r["experiment"]:
        c = counts(r)
        runs.append((r["date"] + " " + r["experiment"], (c["all-zeros"] + c["all-ones"]) / 8192))
assert len(runs) == 5
def chi2(p):
    p = np.array(p); s2 = p * (1 - p) / 8192
    return float(((p - p.mean()) ** 2 / s2).sum())
for name, p in runs:
    print(f"  {100 * p:.2f}% +/- {100 * math.sqrt(p * (1 - p) / 8192):.2f}  {name}")
base = [p for n, p in runs if "fresh" not in n]
fresh = [p for n, p in runs if "fresh" in n][0]
var = lambda p: p * (1 - p) / 8192
m = float(np.mean(base))
z = (fresh - m) / math.sqrt(var(fresh) + sum(map(var, base)) / 16)
print(f"  baseline mean (4 runs) {100 * m:.2f}%, chi2 = {chi2(base):.2f} on 3 dof")
print(f"  all five runs mean {100 * np.mean([p for _, p in runs]):.2f}%, "
      f"chi2 = {chi2([p for _, p in runs]):.2f} on 4 dof")
print(f"  second 2026-12-22 run vs baseline mean: {100 * (fresh - m):+.2f} points = {z:.1f} sigma")

print("== 3. Stability of the individual CHSH settings (raw) ==")
# The 2026-12-23 circuits used the opposite sign convention for the angles.
# IBM's job records show rx(3*pi/4) on q1 for the job labelled (a=0,b=45) that
# day, against rx(pi/4) on 2026-12-22 and 2026-12-26; the (a=0,b=-45) and
# (a=90,b=45) jobs are flipped to match. Flipping both angles leaves every
# ideal correlator unchanged, so S is unaffected, but settings must be compared
# by circuit, not by label. Circuits inspected: all 2026-12-23 and 2026-12-26
# settings except (a=90,b=-45), and (a=0,b=45) on 2026-12-22. The rest,
# including 2026-12-17 and 12-18, are inferred from the labels and values.
FLIPPED_DAY = "2026-12-23"
ORDER = ["(a=0,b=45)", "(a=0,b=-45)", "(a=90,b=45)", "(a=90,b=-45)"]
SIGN = [1, 1, 1, -1]
days = {}
for r in rows:
    if "CHSH" in r["experiment"]:
        for i, tag in enumerate(ORDER):
            if tag in r["experiment"]:
                c = np.array([counts(r)[k] for k in KEYS])
                e = SIGN[i] * float(c @ [1, -1, -1, 1]) / c.sum()
                days.setdefault(r["date"], {})[i] = (e, (1 - e * e) / c.sum())
dates = sorted(days)
assert len(dates) == 5 and all(len(days[d]) == 4 for d in dates)
by_circuit = {d: ({0: v[1], 1: v[0], 2: v[3], 3: v[2]} if d == FLIPPED_DAY else v)
              for d, v in days.items()}

def chi2_terms(table, use):
    total = 0.0
    for i in range(4):
        e = np.array([table[d][i][0] for d in use]); v = np.array([table[d][i][1] for d in use])
        w = (e / v).sum() / (1 / v).sum()
        total += float(((e - w) ** 2 / v).sum())
    return total, 4 * (len(use) - 1)

for label, table in [("matched by circuit (correct)", by_circuit), ("matched by label (misleading)", days)]:
    print(f"  {label}: four-day chi2 = %.1f on %d dof; five-day chi2 = %.1f on %d dof"
          % (chi2_terms(table, dates[:4]) + chi2_terms(table, dates)))
for i, tag in enumerate(ORDER):
    print(f"    |E| {tag:<13} " + " ".join(f"{by_circuit[d][i][0]:.4f}" for d in dates))
