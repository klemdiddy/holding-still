#!/usr/bin/env python3
"""Exploratory: apparent angle error of the final RX gate on qubit 1, from the
five days of raw CHSH counts. Found after the fact, so a hypothesis, not a result.

|E| for the rx(pi/4) and rx(3*pi/4) circuits is C*sin(45+d1) and C*sin(135+d2).
Their ratio gives (d1+d2)/2 without needing the contrast C.
2026-12-23 used the opposite angle signs, so its labels are swapped to match.
"""
import csv, math, os

JOBS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "jobs.csv")
TAGS = ["(a=0,b=45)", "(a=0,b=-45)", "(a=90,b=45)", "(a=90,b=-45)"]
days = {}
for r in csv.DictReader(open(JOBS)):
    for i, t in enumerate(TAGS):
        if "CHSH" in r["experiment"] and t in r["experiment"]:
            c = [int(x.split(":")[1]) for x in r["counts"].split(";")]
            e = (c[0] - c[1] - c[2] + c[3]) / sum(c)
            days.setdefault(r["date"], [None] * 4)[i] = (abs(e), (1 - e * e) / sum(c))
f = days["2026-12-23"]; days["2026-12-23"] = [f[1], f[0], f[3], f[2]]

def offset(p, q):
    (x, vx), (y, vy) = p, q
    r = (x - y) / (x + y)
    s = 2 * math.sqrt(y * y * vx + x * x * vy) / (x + y) ** 2 / (1 + r * r)
    return math.degrees(math.atan(r)), math.degrees(s)

def combine(v):
    w = [1 / s ** 2 for _, s in v]; m = sum(d * k for (d, _), k in zip(v, w)) / sum(w)
    return m, sum(w) ** -0.5, sum(((d - m) / s) ** 2 for d, s in v)

if __name__ == "__main__":
    a0 = [offset(days[d][0], days[d][1]) for d in sorted(days)]
    a90 = [offset(days[d][3], days[d][2]) for d in sorted(days)]
    for d, p, q in zip(sorted(days), a0, a90):
        print(f"{d}  a=0: {p[0]:+.2f} +/- {p[1]:.2f}   a=90: {q[0]:+.2f} +/- {q[1]:.2f} deg")
    for n, v in (("a=0", a0), ("a=90", a90), ("all", a0 + a90)):
        m, s, c = combine(v); print(f"{n:<5} mean {m:+.2f} +/- {s:.2f} deg, chi2 {c:.1f} on {len(v)-1} dof")
    m, s, _ = combine(a0 + a90); print(f"sum of the 45 and 135 degree errors: {2*m:.2f} +/- {2*s:.2f} deg")
