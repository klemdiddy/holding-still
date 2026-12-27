import numpy as np

order = [(0,45),(0,-45),(90,45),(90,-45)]
signs = [1,1,1,-1]
chsh = [[7192,1260,1296,6636],[6983,1388,1417,6596],[7094,1346,1317,6627],[1396,6915,7003,1070]]
cal_open_00  = [8131,58,3,0];    cal_open_11  = [6,166,156,7864]
cal_close_00 = [8164,25,3,0];    cal_close_11 = [1,145,164,7882]

def E_of(c): return (c[0]-c[1]-c[2]+c[3])/sum(c)
def S_of(cs): return sum(s*E_of(c) for s, c in zip(signs, cs))
def eps_from(c00, c11):
    n = sum(c00)
    return ((c00[2]+c00[3])/n, (c11[0]+c11[1])/n, (c00[1]+c00[3])/n, (c11[0]+c11[2])/n)
def assignment(e0a,e1a,e0b,e1b):
    Ma = np.array([[1-e0a, e1a],[e0a, 1-e1a]]); Mb = np.array([[1-e0b, e1b],[e0b, 1-e1b]])
    return np.kron(Ma, Mb)
def correct(cs, eps):
    A = assignment(*eps); Es = []
    for c in cs:
        p = np.array(c, float); p /= p.sum()
        pt = np.linalg.solve(A, p)
        Es.append(pt[0]-pt[1]-pt[2]+pt[3])
    return Es, sum(s*e for s, e in zip(signs, Es))

eo = eps_from(cal_open_00, cal_open_11)
ec = eps_from(cal_close_00, cal_close_11)
ea = tuple((a+b)/2 for a, b in zip(eo, ec))
print("eps OPEN :", [round(x,6) for x in eo])
print("eps CLOSE:", [round(x,6) for x in ec])
print("drift |open-close|:", [round(abs(a-b),6) for a, b in zip(eo, ec)], " (prediction: all <= 0.005)")
print("eps AVG  :", [round(x,6) for x in ea])
print("raw E:", [round(E_of(c),4) for c in chsh], " raw S =", round(S_of(chsh),4), " (prediction: [2.69, 2.73])")
for tag, eps in [("OPEN cal", eo), ("CLOSE cal", ec), ("AVG cal (headline)", ea)]:
    Es, S = correct(chsh, eps)
    print(f"{tag}: E_corr {[round(e,4) for e in Es]}  S_corr = {S:.4f}")
_, s_open = correct(chsh, eo); _, s_close = correct(chsh, ec)
print("open-vs-close corrected S difference:", round(abs(s_open-s_close),4), " (prediction: <= 0.007)")
