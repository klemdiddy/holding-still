import numpy as np

def assignment(e0_a, e1_a, e0_b, e1_b):
    # per-qubit matrices: rows = observed bit, cols = true bit
    Ma = np.array([[1-e0_a, e1_a],[e0_a, 1-e1_a]])
    Mb = np.array([[1-e0_b, e1_b],[e0_b, 1-e1_b]])
    return np.kron(Ma, Mb)  # basis order (00,01,10,11), first index = qubit A

def correct(counts, A):
    p_obs = np.array(counts, dtype=float); p_obs /= p_obs.sum()
    p_true = np.linalg.solve(A, p_obs)
    E = p_true[0] - p_true[1] - p_true[2] + p_true[3]
    return p_true, E

def run(name, counts_by_setting, eps, signs=(1,1,1,-1)):
    e0a,e1a,e0b,e1b = eps
    A = assignment(e0a,e1a,e0b,e1b)
    Es, mins = [], []
    for c in counts_by_setting:
        pt, E = correct(c, A)
        Es.append(E); mins.append(pt.min())
    S = sum(s*e for s,e in zip(signs, Es))
    vis = (1-e0a-e1a)*(1-e0b-e1b)
    return Es, S, min(mins), vis

# ---------- VALIDATION: Day 3 (2026-12-22), notebook result S_corr = 2.803,
# E corrected: S1 0.7112, S2 0.6700, S3 0.6934, S4 -0.7286
day3 = [ [7181,1308,1268,6627], [6828,1394,1511,6651], [7080,1378,1339,6587], [1409,6885,7052,1038] ]
# json inputs: q0: e0=64/8192, e1=129/8192 ; q1: e0=8/8192, e1=104/8192
# Convention test 1: first bit of string = q0
epsA = (64/8192, 129/8192, 8/8192, 104/8192)
# Convention test 2: first bit = q1 (Qiskit display order)
epsB = (8/8192, 104/8192, 64/8192, 129/8192)
for label, eps in [("first bit = q0", epsA), ("first bit = q1", epsB)]:
    Es, S, mn, vis = run("day3", day3, eps)
    print(f"Day3 validation [{label}]: E = {[round(e,4) for e in Es]}, S = {S:.4f}, min p = {mn:.4f}, vis prod = {vis:.5f}")

# ---------- Day 4 (2026-12-23) CHSH counts (notebook)
day4 = [ [6943,1377,1391,6673], [7099,1356,1225,6704], [7032,1291,1166,6895], [1462,6971,6646,1305] ]
raw_E = [ (c[0]-c[1]-c[2]+c[3])/sum(c) for c in day4 ]
print("Day4 raw E:", [round(e,4) for e in raw_E], "S raw =", round(raw_E[0]+raw_E[1]+raw_E[2]-raw_E[3],4))

# Phase B same-session calibration (afternoon bundle): |00> (8094,93,5,0); |11> (2,126,112,7952) of 8192
# first bit = A, second bit = B (labels arbitrary; S/E invariant under relabel check below)
def eps_from_cal(c00, c11):
    n = sum(c00)
    e0_first  = (c00[2]+c00[3])/n   # first bit 0->1
    e0_second = (c00[1]+c00[3])/n   # second bit 0->1
    e1_first  = (c11[0]+c11[1])/n   # first bit 1->0
    e1_second = (c11[0]+c11[2])/n   # second bit 1->0
    return (e0_first, e1_first, e0_second, e1_second)

epsPB = eps_from_cal([8094,93,5,0],[2,126,112,7952])
epsPA = eps_from_cal([8092,94,6,0],[3,84,113,7992])
print("Phase B eps (e0_f, e1_f, e0_s, e1_s):", [round(x,5) for x in epsPB])
print("Phase A eps:", [round(x,5) for x in epsPA])

for label, eps in [("Phase B cal", epsPB), ("Phase A cal (sensitivity)", epsPA)]:
    Es, S, mn, vis = run("day4", day4, eps)
    Svis = (raw_E[0]+raw_E[1]+raw_E[2]-raw_E[3]) / vis
    print(f"Day4 [{label}]: E_corr = {[round(e,4) for e in Es]}, S_corr = {S:.4f}, min p = {mn:.4f}, visibility check S = {Svis:.4f}")

# The cancellation question, corrected basis: Day3 corr E(0,-45)=0.6700, E(90,-45)=-0.7286
Es4, S4, _, _ = run("day4", day4, epsPB)
d_pos = Es4[1] - 0.6700      # E(0,-45) enters S with +
d_neg = Es4[3] - (-0.7286)   # E(90,-45) enters S with -
print(f"Corrected day-to-day moves: E(0,-45): {d_pos:+.4f}; E(90,-45): {d_neg:+.4f}; net contribution to S: {d_pos - d_neg:+.4f}")
print(f"Raw day-to-day moves were: E(0,-45): {0.6849-0.6454:+.4f}; E(90,-45): {-0.6622-(-0.7013):+.4f}; net: {(0.6849-0.6454)-(-0.6622-(-0.7013)):+.4f}")
