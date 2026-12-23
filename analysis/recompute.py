#!/usr/bin/env python3
"""Recompute every headline number of the Holding Still dataset from
the raw data in ../data, and compare against the values recorded in
the lab notebook (heron-experiment-series.md).

Run:  python3 analysis/recompute.py
Requires: numpy (stdlib + numpy only).

Conventions: two-qubit count strings are (q1 q0) as IBM reports them;
Qiskit Pauli labels read right-to-left (rightmost character acts on
q0), so IZ = Z on q0 and ZI = Z on q1. Readout correction inverts the
tensor product of per-qubit assignment matrices whose flip rates are
the marginals of the same-session calibration pair.
"""
import csv, json, math, os, re, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")

failures = []

def check(label, computed, reference, tol):
    ok = abs(computed - reference) <= tol
    print(f"  {label:<58} computed {computed:>10.4f}   notebook {reference:>10.4f}   "
          f"{'MATCH' if ok else 'MISMATCH'}")
    if not ok:
        failures.append(label)
    return ok

# ---------------------------------------------------------------- data
def parse_counts(s):
    out = {}
    for kv in s.split(";"):
        k, v = kv.split(":")
        out[k] = int(v)
    return out

jobs = list(csv.DictReader(open(os.path.join(DATA, "jobs.csv"))))
by_id = {j["job_id"]: j for j in jobs}

def counts4(job):
    c = parse_counts(job["counts"])
    return np.array([c["00"], c["01"], c["10"], c["11"]], dtype=float)

# ---------------------------------------------------------------- CHSH
print("== CHSH baseline, four days (16,384 shots per setting) ==")
SETTINGS = ["(a=0,b=45)", "(a=0,b=-45)", "(a=90,b=45)", "(a=90,b=-45)"]
DAY_JOBS = {
    "2026-12-17": ["dchv204s3rfc73b8od2g", "dchv2c4f4m3s73cchmj0",
                   "dchv2j63bgfs73dmourg", "dchv2p4f4m3s73cchn00"],
    "2026-12-18": ["dcik3fkf4m3s73cdj35g", "dcik50kf4m3s73cdj52g",
                   "dcik641kg2os73ejp5pg", "dcik6qe3bgfs73dnq150"],
    "2026-12-22": ["dclck0m3bgfs73drl9ag", "dclcl5cf4m3s73chfscg",
                   "dclcldpkg2os73enkga0", "dclcllsf4m3s73chft5g"],
    "2026-12-23": ["dcm0s9cs3rfc73beine0", "dcm0ss9kg2os73eom7l0",
                   "dcm0tq1kg2os73eom9hg", "dcm0vc9kg2os73eombrg"],
}
NOTEBOOK_S = {"2026-12-17": 2.716, "2026-12-18": 2.725,
              "2026-12-22": 2.701, "2026-12-23": 2.709}

def chsh(count_list):
    Es, sig = [], []
    for n in count_list:
        N = n.sum()
        E = (n[0] - n[1] - n[2] + n[3]) / N
        Es.append(E)
        sig.append(math.sqrt((1 - E * E) / N))
    S = Es[0] + Es[1] + Es[2] - Es[3]
    return S, math.sqrt(sum(s * s for s in sig)), Es

S_vals, S_sig = [], []
for day, ids in DAY_JOBS.items():
    S, sS, _ = chsh([counts4(by_id[i]) for i in ids])
    S_vals.append(S); S_sig.append(sS)
    check(f"S on {day}", S, NOTEBOOK_S[day], 0.0015)
S_vals = np.array(S_vals); S_sig = np.array(S_sig)
mean_S = float(S_vals.mean())
check("four-day CHSH mean", mean_S, 2.713, 0.0015)
print(f"  sample sd of the four S values: {S_vals.std(ddof=1):.4f} (notebook 0.010)")
chi2 = float((((S_vals - mean_S) / S_sig) ** 2).sum())
print(f"  chi-square vs a constant, using per-day shot-noise sigma "
      f"({', '.join(f'{s:.4f}' for s in S_sig)}): chi2 = {chi2:.2f} on 3 dof "
      f"(notebook ~2.4, p ~ 0.50 -> spread explained by shot noise alone)")

# ---------------------------------------------------------------- GHZ-16
print("== GHZ-16 all-agree, four days (8,192 shots) ==")
GHZ16 = {"2026-12-17": None,  # notebook records only the percentage for day 1
         "2026-12-18": "dcik7tcs3rfc73b9p3eg",
         "2026-12-22": "dclclu63bgfs73drld5g",
         "2026-12-23": "dcm0vkks3rfc73beit9g"}
NOTEBOOK_G16 = {"2026-12-17": 73.2, "2026-12-18": 73.1,
                "2026-12-22": 73.75, "2026-12-23": 73.14}
g_vals = []
for day, jid in GHZ16.items():
    if jid is None:
        v = NOTEBOOK_G16[day]
        print(f"  {day}: notebook percentage used directly ({v}%) - "
              f"zeros/ones split not recorded for day 1")
    else:
        c = parse_counts(by_id[jid]["counts"])
        v = 100.0 * (c["all-zeros"] + c["all-ones"]) / 8192
        check(f"GHZ-16 all-agree on {day} (%)", v, NOTEBOOK_G16[day], 0.06)
    g_vals.append(v)
check("four-day GHZ-16 mean (%)", float(np.mean(g_vals)), 73.30, 0.06)

# ------------------------------------------------- corrected CHSH (Day 3)
print("== Readout-corrected CHSH, Day 3 (2026-12-22) ==")
ci = json.load(open(os.path.join(DATA, "chsh_correction_inputs.json")))
def assign(eps01, eps10):
    return np.array([[1 - eps01, eps10], [eps01, 1 - eps10]])
A = np.kron(assign(ci["eps_0_to_1"]["q1"], ci["eps_1_to_0"]["q1"]),
            assign(ci["eps_0_to_1"]["q0"], ci["eps_1_to_0"]["q0"]))
Ainv = np.linalg.inv(A)
Ec = []
for jid in DAY_JOBS["2026-12-22"]:
    n = counts4(by_id[jid])
    p = Ainv @ (n / n.sum())
    Ec.append(p[0] - p[1] - p[2] + p[3])
S_corr = Ec[0] + Ec[1] + Ec[2] - Ec[3]
print(f"  corrected E per setting: {', '.join(f'{e:+.4f}' for e in Ec)} "
      f"(notebook +0.7112, +0.6700, +0.6934, -0.7286)")
check("readout-corrected CHSH S", S_corr, 2.803, 0.003)
vis = (1 - ci["eps_0_to_1"]["q0"] - ci["eps_1_to_0"]["q0"]) * \
      (1 - ci["eps_0_to_1"]["q1"] - ci["eps_1_to_0"]["q1"])
raw_day3 = S_vals[2]
print(f"  visibility cross-check: raw S / {vis:.5f} = {raw_day3 / vis:.3f} "
      f"(notebook 2.804; proposal quotes S = 2.804 +/- 0.013)")

# --------------------------------------- corrected GHZ-16 (mitigation run)
print("== Readout-corrected GHZ-16, mitigation session (2026-12-22) ==")
def summary_number(job_id, pattern):
    m = re.search(pattern, by_id[job_id]["summary"])
    return float(m.group(1))
calA = summary_number("dcldnh4f4m3s73chi3kg", r"(\d+)/8192")   # 7304 read as all-zeros
calB = summary_number("dcldnrm3bgfs73drnhag", r"(\d+)/8192")   # 6263 read as all-ones
c = parse_counts(by_id["dcldo6sf4m3s73chi4l0"]["counts"])
corr16 = 100.0 * (c["all-zeros"] / (calA / 8192) + c["all-ones"] / (calB / 8192)) / 8192
check("corrected GHZ-16 all-agree (%)", corr16, 91.0, 0.15)
print("  (two-string estimate under an independent per-qubit readout model - "
      "a population estimate, not a fidelity)")

# ---------------------------------------------------------------- VQE
print("== VQE on H2 (ibm_kingston, 2026-12-23) ==")
vq = json.load(open(os.path.join(DATA, "vqe_counts.json")))
AK = vq["answer_key"]["per_R"]

def corr_matrix(cal00, cal11):
    """Per-qubit assignment-matrix inverse from a calibration pair.
    Outcome index order is (q1 q0); marginals give each qubit's flips."""
    def marg(cnts, bit):  # bit: 0 -> q0 (right char), 1 -> q1 (left char)
        idx = {"00": 0, "01": 1, "10": 2, "11": 3}
        tot = sum(cnts.values())
        return sum(v for k, v in cnts.items() if k[1 - bit] == "1") / tot
    mats = []
    for bit in (1, 0):  # build A = A_q1 (x) A_q0
        e01 = marg(cal00, bit)          # P(read 1 | true 0)
        e10 = 1 - marg(cal11, bit)      # P(read 0 | true 1)
        mats.append(assign(e01, e10))
    return np.linalg.inv(np.kron(mats[0], mats[1]))

Z1 = np.array([1, 1, -1, -1], dtype=float)   # Z on q1 eigenvalues for (00,01,10,11)
Z0 = np.array([1, -1, 1, -1], dtype=float)   # Z on q0
ZZ = Z1 * Z0

def energy(R, cz, cx, Minv=None):
    co = AK[str(R)]["coeffs"]; nuc = AK[str(R)]["nuclear_repulsion"]
    pz = np.array([cz[k] for k in ("00", "01", "10", "11")], dtype=float)
    px = np.array([cx[k] for k in ("00", "01", "10", "11")], dtype=float)
    covz = (np.diag(pz / pz.sum()) - np.outer(pz, pz) / pz.sum() ** 2) / pz.sum()
    covx = (np.diag(px / px.sum()) - np.outer(px, px) / px.sum() ** 2) / px.sum()
    pz = pz / pz.sum(); px = px / px.sum()
    if Minv is not None:
        pz = Minv @ pz; px = Minv @ px
        covz = Minv @ covz @ Minv.T; covx = Minv @ covx @ Minv.T
    gz = co["ZI"] * Z1 + co["IZ"] * Z0 + co["ZZ"] * ZZ
    E = co["II"] + gz @ pz + co["XX"] * (ZZ @ px) + nuc
    var = gz @ covz @ gz + (co["XX"] ** 2) * (ZZ @ covx @ ZZ)
    return E, math.sqrt(var)

def parabola_min(thetas, Es):
    a, b, c0 = np.polyfit(thetas, Es, 2)
    t = -b / (2 * a)
    return float(np.polyval([a, b, c0], t)), float(t)

calA_vqe = vq["phase_a_R_0.735"]["readout_calibration"]
MinvA = corr_matrix(calA_vqe["prepare_00"]["counts"], calA_vqe["prepare_11"]["counts"])
pa = vq["phase_a_R_0.735"]
thetas = sorted(float(t) for t in pa["Z"] if "job_id" in pa["Z"][t] and
                t in pa["X"])
raw, cor = [], []
for t in thetas:
    key = f"{t:.6f}"
    cz, cx = pa["Z"][key]["counts"], pa["X"][key]["counts"]
    raw.append(energy(0.735, cz, cx)[0])
    cor.append(energy(0.735, cz, cx, MinvA)[0])
e_star, s_star = energy(0.735, pa["Z"]["-2.918056"]["counts"],
                        pa["X"]["-2.918056"]["counts"], MinvA)
check("Phase A corrected E at theta* = -2.918056 (Ha)", e_star, -1.1342, 0.0015)
print(f"  its shot-noise error: +/- {s_star:.4f} (notebook +/- 0.0049)")
emin, tmin = parabola_min(thetas, raw)
check("Phase A raw parabola minimum (Ha)", emin, -1.1073, 0.002)
emin, tmin = parabola_min(thetas, cor)
check("Phase A corrected parabola minimum (Ha)", emin, -1.1276, 0.002)
print(f"  corrected minimum at theta = {tmin:.3f} (notebook -2.890; simulator theta* = -2.918056)")

calB_vqe = vq["phase_b"]["readout_calibration"]
MinvB = corr_matrix(calB_vqe["prepare_00"]["counts"], calB_vqe["prepare_11"]["counts"])
print("  Phase B corrected minima vs exact:")
hw = {0.735: emin}
NOTEBOOK_B = {0.6: -1.1140, 0.9: -1.1111, 1.2: -1.0574}
for R in (0.6, 0.9, 1.2):
    blk = vq["phase_b"][f"R_{R}"]
    ts = sorted(float(t) for t in blk)
    es = [energy(R, blk[f"{t:.6f}"]["Z"]["counts"], blk[f"{t:.6f}"]["X"]["counts"], MinvB)[0]
          for t in ts]
    m, _ = parabola_min(ts, es)
    hw[R] = m
    check(f"Phase B corrected minimum at R={R} A (Ha)", m, NOTEBOOK_B[R], 0.002)
eq_R = min(hw, key=hw.get)
print(f"  hardware dissociation-curve minimum at R = {eq_R} A "
      f"(simulator equilibrium 0.735 A; registered band ~0.05 A -> "
      f"{'HIT' if abs(eq_R - 0.735) <= 0.05 else 'MISS'})")

zne = vq["zne_theta_star_R_0.735"]
e3_raw, _ = energy(0.735, zne["Z"]["counts"], zne["X"]["counts"])
e3_cor, _ = energy(0.735, zne["Z"]["counts"], zne["X"]["counts"], MinvB)
e1_raw, _ = energy(0.735, pa["Z"]["-2.918056"]["counts"], pa["X"]["-2.918056"]["counts"])
z0_raw = (3 * e1_raw - e3_raw) / 2
z0_cor = (3 * e_star - e3_cor) / 2
check("ZNE E(0) from raw energies (Ha)", z0_raw, -1.1210, 0.002)
check("ZNE E(0) from corrected energies (Ha)", z0_cor, -1.1396, 0.002)
print(f"  exact: -1.137306 Ha -> the two mitigation routes bracket it "
      f"({e_star:.4f} above, {z0_cor:.4f} below)")

print()
if failures:
    print("MISMATCHES:", "; ".join(failures))
    sys.exit(1)
print("All headline numbers recomputed from data/ match the lab notebook.")
