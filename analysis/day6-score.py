#!/usr/bin/env python3
"""Frozen scoring script for the Day-6 per-setting CHSH run.

Fill in data/day6-counts.json after the run, then:
    python3 analysis/day6-score.py
To replay the rules on past days (no Day-6 data needed):
    python3 analysis/day6-score.py --selftest
Needs numpy. Reads data/jobs.csv for the reference days.
"""
import csv, json, math, os, sys

import numpy as np

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
SETTINGS = ["(a=0,b=45)", "(a=0,b=-45)", "(a=90,b=45)", "(a=90,b=-45)"]
SIGNS = np.array([1, 1, 1, -1])
REFERENCE_DAYS = ["2026-12-17", "2026-12-18", "2026-12-22", "2026-12-26"]
KEYS = ["00", "01", "10", "11"]
# ---- frozen rules ----
RAW_S_BAND = (2.69, 2.74)
CORRECTED_S_BAND = (2.79, 2.86)
SETTING_HALF_WIDTH = 0.016
DRIFT_CHI2 = 13.28      # 1% point, 4 dof
ANGLE_CHI2 = 9.21       # 1% point, 2 dof

def E(c):
    c = np.asarray(c, float)
    e = (c[0] - c[1] - c[2] + c[3]) / c.sum()
    return e, (1 - e * e) / c.sum()

def past_days():
    out = {}
    for r in csv.DictReader(open(os.path.join(DATA, "jobs.csv"))):
        for i, tag in enumerate(SETTINGS):
            if "CHSH" in r["experiment"] and tag in r["experiment"]:
                c = dict(kv.split(":") for kv in r["counts"].split(";"))
                out.setdefault(r["date"], [None] * 4)[i] = [int(c[k]) for k in KEYS]
    return out

def reference(past, days):
    m, v = [], []
    for i in range(4):
        pairs = [E(past[d][i]) for d in days]
        m.append(np.mean([p[0] for p in pairs]))
        v.append(sum(p[1] for p in pairs) / len(pairs) ** 2)
    return np.array(m), np.array(v)

def angle_fit(e, var, ref):
    """One shared shift of the b angle plus one shared contrast factor."""
    amp = np.abs(ref).mean() * math.sqrt(2)
    b = np.radians([45, -45, 45, -45])
    slope = amp * np.array([-math.sin(b[0]), -math.sin(b[1]), math.cos(b[2]), math.cos(b[3])])
    best = None
    for deg in np.arange(-15, 15.0001, 0.01):
        d = math.radians(deg)
        shape = ref * math.cos(d) + slope * math.sin(d)
        k = (e * shape / var).sum() / (shape ** 2 / var).sum()
        c2 = ((e - k * shape) ** 2 / var).sum()
        if best is None or c2 < best[0]:
            best = (c2, deg, k)
    return best

def corrected(sets, pairs):
    eps = 0
    for c0, c1 in pairs:
        c0 = np.asarray(c0, float) / sum(c0); c1 = np.asarray(c1, float) / sum(c1)
        eps = eps + np.array([c0[2] + c0[3], c1[0] + c1[1], c0[1] + c0[3], c1[0] + c1[2]])
    a0, a1, b0, b1 = eps / len(pairs)
    A = np.kron([[1 - a0, a1], [a0, 1 - a1]], [[1 - b0, b1], [b0, 1 - b1]])
    s = 0
    for sign, c in zip(SIGNS, sets):
        p = np.linalg.solve(A, np.asarray(c, float) / sum(c))
        s += sign * (p[0] - p[1] - p[2] + p[3])
    return s

def score(name, sets, ref, refvar, cals=None):
    hit = lambda ok: "HIT" if ok else "MISS"
    e, v = map(np.array, zip(*[E(c) for c in sets]))
    S = float(SIGNS @ e)
    print(f"== {name} ==")
    print(f"P1 raw S = {S:.4f} +/- {math.sqrt(v.sum()):.4f}   band {RAW_S_BAND}: "
          f"{hit(RAW_S_BAND[0] <= S <= RAW_S_BAND[1])}")
    ok = np.abs(e - ref) <= SETTING_HALF_WIDTH
    for tag, x, r, o in zip(SETTINGS, e, ref, ok):
        print(f"   {tag:<13} E = {x:+.4f}  reference {r:+.4f}  move {x - r:+.4f}  {'in' if o else 'OUT'}")
    print(f"P2 all four settings in band: {hit(ok.all())}")
    var = v + refvar
    chi2 = float(((e - ref) ** 2 / var).sum())
    drift = chi2 > DRIFT_CHI2
    print(f"P3 no drift: chi2 = {chi2:.1f} on 4 dof (threshold {DRIFT_CHI2}): "
          f"{hit(not drift)}{' - DRIFT DETECTED' if drift else ''}")
    if drift:
        c2, deg, k = angle_fit(e, var, ref)
        print(f"P4 angle model: shift {deg:+.2f} deg, contrast x{k:.3f}, residual chi2 = {c2:.1f} "
              f"on 2 dof (threshold {ANGLE_CHI2}): "
              f"{'HIT - compatible' if c2 <= ANGLE_CHI2 else 'MISS - rejected'}")
    else:
        print("P4 angle model: NOT TESTED (applies only if drift is detected)")
    if cals:
        sc = corrected(sets, cals)
        print(f"P5 corrected S = {sc:.4f} (open {corrected(sets, cals[:1]):.4f}, "
              f"close {corrected(sets, cals[1:]):.4f})   band {CORRECTED_S_BAND}: "
              f"{hit(CORRECTED_S_BAND[0] <= sc <= CORRECTED_S_BAND[1])}")
    return chi2

if __name__ == "__main__":
    past = past_days()
    if "--selftest" in sys.argv:
        for d in sorted(past):
            use = [x for x in REFERENCE_DAYS if x != d]
            score(f"replay {d} (reference: {len(use)} other days)", past[d], *reference(past, use))
        sys.exit()
    ref, refvar = reference(past, REFERENCE_DAYS)
    run = json.load(open(os.path.join(DATA, "day6-counts.json")))
    row = lambda name, shots: (lambda c: c if None not in c and sum(c) == shots else
        sys.exit(f"{name}: counts missing or do not sum to {shots}"))([run["counts"][name][k] for k in KEYS])
    sets = [row(t, 16384) for t in SETTINGS]
    cals = [(row(f"cal {w} |00>", 8192), row(f"cal {w} |11>", 8192)) for w in ("open", "close")]
    score(f"Day 6 ({run['run_date']})", sets, ref, refvar, cals)
