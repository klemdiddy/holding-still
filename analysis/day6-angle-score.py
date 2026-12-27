#!/usr/bin/env python3
"""Frozen scoring script for the Day-6 repeated-rotation test (qubit 1).

After the run, fill in data/day6-angle-counts.json, then:
    python3 analysis/day6-angle-score.py
Check the rules on simulated data (no quantum time):
    python3 analysis/day6-angle-score.py --selftest
Needs numpy.
"""
import json, math, os, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, "..", "data", "day6-angle-counts.json")
SHOTS = 4096
# gate: (angle per gate in degrees, repeats ending near 90, repeats ending near 270)
GATES = {"rx45": (45, 10, 14), "rx135": (135, 6, 10), "sx": (90, 9, 11)}
ORDER = ["rx45x10", "rx45x14", "rx135x6", "rx135x10", "sxx9", "sxx11"]
# ---- frozen rules (degrees) ----
CONTRAST = 0.98                # assumed; a 2% error here changes a result by 2%
SUM_BAND = (2.20, 3.40)        # P1: rx45 error + rx135 error
CONTROL_LIMIT = 0.30           # P2: |sx error|
SHARE = {"fixed": 0.50, "growing": 0.25}; SHARE_TOL = 0.08   # P3: rx45 share of the sum
NULL_LIMIT = 0.30              # both rx errors this small = no error seen
REPEAT_CHI2 = 11.34            # P4: first half vs second half, 3 dof, 1% point

GRID = np.linspace(-6, 6, 4801)

def error(k90, n90, k270, n270, gate):
    """Angle error per gate, from P(1) after ~90 deg minus P(1) after ~270 deg."""
    _, a, b = GATES[gate]
    p, q = k90 / n90, k270 / n270
    curve = CONTRAST / 2 * (np.sin(np.radians(a * GRID)) + np.sin(np.radians(b * GRID)))
    d = p - q
    if not curve[0] < d < curve[-1]:
        sys.exit(f"{gate}: result outside the +/-6 degree range this test can read")
    x = float(np.interp(d, curve, GRID))
    slope = float(np.interp(x, GRID, np.gradient(curve, GRID)))
    return x, math.sqrt(p * (1 - p) / n90 + q * (1 - q) / n270) / slope

def score(runs, quiet=False):
    """runs: two dicts {circuit: ones}, in run order."""
    say = (lambda *a: None) if quiet else print
    def errs(rs):
        n = SHOTS * len(rs)
        return {g: error(sum(r[f"{g}x{a}"] for r in rs), n, sum(r[f"{g}x{b}"] for r in rs), n, g)
                for g, (_, a, b) in GATES.items()}
    e = errs(runs)
    for g, (x, s) in e.items():
        say(f"   {g:<6} error per gate {x:+.3f} +/- {s:.3f} deg (shot noise only)")
    a, b, c = (e[g][0] for g in GATES)
    total = a + b
    p1 = SUM_BAND[0] <= total <= SUM_BAND[1]
    say(f"P1 sum of rx errors = {total:+.3f} deg, band {SUM_BAND}: {'HIT' if p1 else 'MISS'}")
    p2 = abs(c) <= CONTROL_LIMIT
    say(f"P2 standard sx gate within +/-{CONTROL_LIMIT} deg: {'HIT' if p2 else 'MISS'}")
    if abs(a) <= NULL_LIMIT and abs(b) <= NULL_LIMIT:
        kind = "no error seen"
    elif not p1:
        kind = "not classified (P1 missed)"
    else:
        kind = next((k for k, f in SHARE.items() if abs(a / total - f) <= SHARE_TOL), "neither")
        say(f"   rx45 share of the sum = {a/total:.3f} (fixed 0.50, growing 0.25, tolerance {SHARE_TOL})")
    say(f"P3 type of error: {kind.upper()}")
    h = [errs([r]) for r in runs]
    chi = sum((h[0][g][0] - h[1][g][0]) ** 2 / (h[0][g][1] ** 2 + h[1][g][1] ** 2) for g in GATES)
    p4 = chi <= REPEAT_CHI2
    say(f"P4 two halves agree: chi2 = {chi:.1f} on 3 dof (threshold {REPEAT_CHI2}): {'HIT' if p4 else 'MISS'}")
    return p1, p2, kind, p4

def simulate(rng, d):
    t1, dep = rng.uniform(50, 300), rng.uniform(0, .001)
    tilt, phase = np.radians(rng.normal(0, .5, 2)); e01, e10 = rng.uniform(.0002, .002), rng.uniform(.01, .025)
    g = 1 - math.exp(-.032 / t1); K = [np.diag([1, math.sqrt(1 - g)]), np.array([[0, math.sqrt(g)], [0, 0]])]
    X, Z = np.array([[0, 1], [1, 0]]), np.diag([1, -1]); out = {}
    for gate, (ang, a, b) in GATES.items():
        t = math.radians(ang + d[gate])
        U = np.diag(np.exp([-.5j * phase, .5j * phase])) @ (math.cos(t / 2) * np.eye(2)
            - 1j * math.sin(t / 2) * (math.cos(tilt) * X + math.sin(tilt) * Z))
        for n in (a, b):
            r = np.diag([1, 0]).astype(complex)
            for _ in range(n):
                r = U @ r @ U.conj().T; r = sum(k @ r @ k.T for k in K); r = (1 - dep) * r + dep * np.eye(2) / 2
            q = r[1, 1].real; out[f"{gate}x{n}"] = q * (1 - e10) + (1 - q) * e01
    return [{k: int(rng.binomial(SHOTS, p)) for k, p in out.items()} for _ in range(2)]

if __name__ == "__main__":
    if "--selftest" in sys.argv:
        rng = np.random.default_rng(1); N = 1000
        for name, d in {"fixed": (1.39, 1.39, 0), "growing": (.695, 2.085, 0), "no error": (0, 0, 0)}.items():
            r = [score(simulate(rng, dict(zip(GATES, d))), True) for _ in range(N)]
            kinds = [x[2] for x in r]
            print(f"truth {name:<9} P1 hit {np.mean([x[0] for x in r]):.3f}  P2 hit {np.mean([x[1] for x in r]):.3f}"
                  f"  P4 hit {np.mean([x[3] for x in r]):.3f}  P3:", {k: round(kinds.count(k) / N, 3) for k in sorted(set(kinds))})
        sys.exit()
    data = json.load(open(FILE)); runs = []
    for half in ("first", "second"):
        row = {}
        for c in ORDER:
            z, o = data[half][c]["0"], data[half][c]["1"]
            if z is None or o is None or z + o != SHOTS:
                sys.exit(f"{half}/{c}: counts missing or do not sum to {SHOTS}")
            row[c] = o
        runs.append(row)
    print(f"== Day 6 repeated-rotation test, {data['run_date']} ==")
    score(runs)
