import csv, os, re

import numpy as np

JOBS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'jobs.csv')
# This pass analyses the four-day series as it stood before the Day-5 run.
LAST_DAY = '2026-12-23'

# ---- Load CHSH counts straight from jobs.csv (integrity: raw S must match notebook) ----
rows = {}
with open(JOBS) as f:
    for r in csv.DictReader(f):
        if 'CHSH' in r['experiment'] and r['counts_status'] == 'full' and r['date'] <= LAST_DAY:
            m = re.search(r'a=(\d+),b=(-?\d+)', r['experiment'])
            if m is None:   # calibration rows carry no settings
                continue
            a, b = int(m.group(1)), int(m.group(2))
            counts = {}
            for part in r['counts'].split(';'):
                k, v = part.split(':'); counts[k] = int(v)
            rows.setdefault(r['date'], {})[(a, b)] = [counts['00'], counts['01'], counts['10'], counts['11']]

order = [(0,45),(0,-45),(90,45),(90,-45)]
signs = [1,1,1,-1]
def E_of(c): return (c[0]-c[1]-c[2]+c[3])/sum(c)
def S_of(cs): return sum(s*E_of(c) for s, c in zip(signs, cs))

days = sorted(rows)
print("== RAW SERIES (parsed from jobs.csv) ==")
rawE = {}
for d in days:
    cs = [rows[d][k] for k in order]
    rawE[d] = [E_of(c) for c in cs]
    print(d, "E:", [round(e,4) for e in rawE[d]], " S =", round(S_of(cs),4), " (notebook: 2.716/2.725/2.701/2.709)")

print("\n== DRIFT ANATOMY (raw): adjacent-day move per term, and net contribution to dS ==")
labels = ['E(0,45)','E(0,-45)','E(90,45)','E(90,-45)']
for d0, d1 in zip(days, days[1:]):
    moves = [rawE[d1][i]-rawE[d0][i] for i in range(4)]
    contrib = [signs[i]*moves[i] for i in range(4)]
    print(f"{d0} -> {d1}: moves {[round(m,4) for m in moves]} | net to S {[round(c,4) for c in contrib]} | total dS {sum(contrib):+.4f}")
    print(f"   Cyberpunk pair (terms 2,4): net {contrib[1]+contrib[3]:+.4f} of {sum(contrib):+.4f}")

# ---- Correction machinery (validated earlier today against Day 3 published values) ----
def assignment(e0a,e1a,e0b,e1b):
    Ma = np.array([[1-e0a, e1a],[e0a, 1-e1a]]); Mb = np.array([[1-e0b, e1b],[e0b, 1-e1b]])
    return np.kron(Ma, Mb)
def correct_S(cs, eps):
    A = assignment(*eps); Es = []
    for c in cs:
        p = np.array(c, float); p /= p.sum()
        pt = np.linalg.solve(A, p)
        Es.append(pt[0]-pt[1]-pt[2]+pt[3])
    return Es, sum(s*e for s, e in zip(signs, Es))
def vis_S(cs, eps):
    e0a,e1a,e0b,e1b = eps
    return S_of(cs)/((1-e0a-e1a)*(1-e0b-e1b))

eps_day3 = (64/8192, 129/8192, 8/8192, 104/8192)                      # documented, chsh_correction_inputs.json
def eps_from_cal(c00, c11):
    n = sum(c00)
    return ((c00[2]+c00[3])/n, (c11[0]+c11[1])/n, (c00[1]+c00[3])/n, (c11[0]+c11[2])/n)
eps_day4B = eps_from_cal([8094,93,5,0],[2,126,112,7952])              # Phase B, same session
eps_day4A = eps_from_cal([8092,94,6,0],[3,84,113,7992])               # Phase A, same morning

print("\n== CORRECTED VALUES (defensible calibrations only) ==")
for d, eps, tag in [('2026-12-22', eps_day3, 'documented Day-3 cal'), ('2026-12-23', eps_day4B, 'Phase B cal'), ('2026-12-23', eps_day4A, 'Phase A cal')]:
    cs = [rows[d][k] for k in order]
    Es, S = correct_S(cs, eps)
    print(f"{d} [{tag}]: E_corr {[round(e,4) for e in Es]}  S_inv = {S:.4f}  S_vis = {vis_S(cs, eps):.4f}")

print("\n== COUNTERFACTUAL ONLY (borrowed calibrations on Days 1-2; NOT series values) ==")
for d in ['2026-12-17','2026-12-18']:
    cs = [rows[d][k] for k in order]
    _, s3 = correct_S(cs, eps_day3); _, s4 = correct_S(cs, eps_day4B)
    print(f"{d}: raw {S_of(cs):.4f} -> under Dec-22 cal {s3:.4f} | under Dec-23 Phase B cal {s4:.4f}  (correction size {s3-S_of(cs):+.3f} / {s4-S_of(cs):+.3f})")
