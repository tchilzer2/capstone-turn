"""Round 4 runner: scores A1-A6, B1-B3, C1 of PREDICTIONS_4.md. Writes results_4.json."""
import json, os
from math import gcd
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))

def primes(lo, hi):
    return [p for p in range(max(lo, 2), hi) if all(p % d for d in range(2, int(p ** 0.5) + 1))]
def order(b, p):
    k, x = 1, b % p
    while x != 1: x = x * b % p; k += 1
    return k
def Kp(p, s): return (p * (s // 3)) % 6

out = {}
P2000 = [p for p in primes(7, 2000)]
# A1
v = 0
for p in P2000:
    for r in range(1, p):
        d = 10 * r // p; r2 = 10 * r - p * d
        if (p + r2) % 2 != (1 + d) % 2: v += 1
out["A1_violations"] = v; out["A1"] = v == 0
# A2
v = n = 0
for b in range(2, 31):
    for p in primes(5, 300):
        if b % p == 0: continue
        for r in range(1, p):
            d = b * r // p; r2 = b * r - p * d
            n += 1
            if b > 2 and ((p + r2) - (p + r) + p * d) % (b - 1): v += 1
out["A2_checked"] = n; out["A2_violations"] = v; out["A2"] = v == 0
# A3
good = []
for m in range(2, 31):
    ok = True
    for p in primes(7, 500):
        for r in range(1, p):
            d = 10 * r // p; r2 = 10 * r - p * d
            if ((p + r2) - (p + r) + p * d) % m: ok = False; break
        if not ok: break
    if ok: good.append(m)
out["A3_levels"] = good; out["A3"] = good == [3, 9]
# A4
v = 0
for p in P2000:
    for r in range(1, p):
        s = p + r
        if s % 3: continue
        s2 = 3 * p - s
        if s2 % 3 or Kp(p, s2) != (1 - Kp(p, s)) % 6: v += 1
out["A4_violations"] = v; out["A4"] = v == 0
# A5 (backward Hit runs)
v = 0
for p in P2000:
    for r in range(1, p):
        d = 10 * r // p; r2 = 10 * r - p * d; s, s2 = p + r, p + r2
        if s % 3 == 0 and s2 % 3 == 0:
            j1, j2 = Kp(p, s) % 3, Kp(p, s2) % 3
            if j1 != (j2 + d // 3) % 3: v += 1
out["A5_violations"] = v; out["A5"] = v == 0
# A6
def states(p):
    T = order(10, p); st = []; r = 1
    for _ in range(T):
        s = p + r; st.append(Kp(p, s) if s % 3 == 0 else 6); r = r * 10 % p
    return st
v = 0; P47 = primes(7, 50)
for i, p in enumerate(P47):
    for q in P47[i:]:
        A, B = states(p), states(q); Ta, Tb = len(A), len(B); L = Ta * Tb // gcd(Ta, Tb)
        tot = {}
        for dl in range(Tb):
            for t in range(L):
                k = (A[t % Ta], B[(t + dl) % Tb]); tot[k] = tot.get(k, 0) + 1
        for a in set(A):
            for b in set(B):
                if tot.get((a, b), 0) * Ta != A.count(a) * B.count(b) * L: v += 1
out["A6_violations"] = v; out["A6"] = v == 0
# B1, B3
fr = [p for p in primes(7, 5000) if order(10, p) == p - 1]
zero, rows, Kc = [], [], [0] * 6
for p in fr:
    c = [0, 0, 0]; r = 1
    for t in range(p - 1):
        s = p + r
        if s % 3 == 0:
            Kc[Kp(p, s)] += 1
            if p % 3 == 1: c[t % 3] += 1
        r = r * 10 % p
    if p % 3 == 1:
        N = c[0] ** 2 + c[1] ** 2 + c[2] ** 2 - c[0] * c[1] - c[1] * c[2] - c[0] * c[2]
        rows.append({"p": p, "c": c, "norm": N})
        if N == 0: zero.append(p)
out["B1_rows"] = rows; out["B1_zero"] = zero; out["B1"] = not zero and bool(rows)
sh = [k / sum(Kc) for k in Kc]; out["B3_shares"] = sh; out["B3"] = all(0.15 <= x <= 0.185 for x in sh)
# B2
import sys; sys.path.insert(0, HERE)
from study import Plane, SH, node
from itertools import combinations_with_replacement
pl = {p: [Plane(p, r) for r in range(1, p)] for p in P47}
v = cnt = 0
for p, q in combinations_with_replacement(P47, 2):
    for i, a in enumerate(pl[p]):
        for j, b in enumerate(pl[q]):
            if p == q and j <= i: continue
            if not SH([a, b]): continue
            T, adm, _, _ = node([a, b])
            words = {(Kp(a.p, a.s[t % a.T]), Kp(b.p, b.s[t % b.T])) for t in adm}
            cnt += 1
            if len(words) % 2: v += 1
out["B2_nodes"] = cnt; out["B2_violations"] = v; out["B2"] = v == 0
# C1  (name, n2 = SU(2) doublet, n3 = triality, Y)
SM = [("Q", 1, 1, F(1, 6)), ("u_R", 0, 1, F(2, 3)), ("d_R", 0, 1, F(-1, 3)), ("L", 1, 0, F(-1, 2)),
      ("e_R", 0, 0, F(-1)), ("nu_R", 0, 0, F(0)), ("H", 1, 0, F(1, 2)), ("gluon", 0, 0, F(0)), ("W", 0, 0, F(0)), ("B", 0, 0, F(0))]
def crt(c, j): return next(k for k in range(6) if k % 2 == c % 2 and k % 3 == j % 3)
c1 = [{"field": f, "n2": n2, "n3": n3, "Y": str(Y), "6Y_mod6": int(6 * Y) % 6, "join": crt(n2, n3),
       "match": int(6 * Y) % 6 == crt(n2, n3)} for f, n2, n3, Y in SM]
out["C1_table"] = c1; out["C1"] = all(x["match"] for x in c1)
json.dump(out, open(os.path.join(HERE, "results_4.json"), "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k not in ("B1_rows",)}, indent=1))
print("B1 first rows:", out["B1_rows"][:12])
