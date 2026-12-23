"""Round 5 runner: scores L1, S1-S3 of PREDICTIONS_5.md. Writes results_5.json."""
import json, os, sys
from math import gcd
from itertools import combinations_with_replacement
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from study import Plane, SH, node, primes
def order(b, p):
    k, x = 1, b % p
    while x != 1: x = x * b % p; k += 1
    return k
out = {}
# ---- L1
N = 2_000_000; n = np.arange(1, N + 1); psi = np.array([0, 1, -1])
rows, ok = [], True
for p in [p for p in primes(7, 400) if order(10, p) == p - 1]:
    ind = np.zeros(p, dtype=int); r = 1
    for t in range(p - 1): ind[r] = t; r = r * 10 % p
    for k in (2, 3, 4, 6):
        if (p - 1) % k: continue
        z = np.exp(2j * np.pi / k); chi = np.zeros(p, dtype=complex); chi[1:] = z ** (ind[1:] % k)
        Z = sum(chi[r] for r in range(1, p) if (p + r) % 3 == 0)
        even = abs(chi[p - 1] - 1) < 1e-9
        if even:
            tau = sum(chi[a] * np.exp(2j * np.pi * a / p) for a in range(1, p))
            cs = np.cumsum(np.conj(chi[n % p]) * psi[n % 3] / n); L = cs[-N // 2:].mean()
            pred = -np.sqrt(3) / np.pi * chi[3] * tau * L
            err = abs(Z - pred) / max(1.0, abs(Z)); good = err < 1e-3
        else:
            pred, err = 0, abs(Z); good = err < 1e-9
        ok &= bool(good)
        rows.append({"p": p, "k": k, "even": bool(even), "Z": [round(Z.real, 6), round(Z.imag, 6)], "err": float(err), "ok": bool(good)})
out["L1_rows"] = rows; out["L1"] = bool(ok)
out["L1_summary"] = {"cases": len(rows), "even": sum(r["even"] for r in rows), "odd": sum(not r["even"] for r in rows),
                     "max_err_even": max(r["err"] for r in rows if r["even"]), "max_abs_odd": max((r["err"] for r in rows if not r["even"]), default=0)}
# ---- S1-S3
def Kp(p, s): return (p * (s // 3)) % 6
P = primes(7, 50); pl = {p: [Plane(p, r) for r in range(1, p)] for p in P}
RULES2 = [(1, 0), (0, 1), (1, 1)]; RULES3 = [(1, 0), (0, 1), (1, 1), (1, 2)]
st = dict(nodes4=0, coprime4=0, s1_viol=0, s2_viol=0, sh4=0, sh4_rule=0, any_rule=0, mod2=0, mod3=0)
examples = []
for p, q in combinations_with_replacement(P, 2):
    for i, a in enumerate(pl[p]):
        for j, b in enumerate(pl[q]):
            if p == q and j <= i: continue
            T, adm, _, _ = node([a, b])
            W = {(Kp(a.p, a.s[t % a.T]), Kp(b.p, b.s[t % b.T])) for t in adm}
            if len(W) < 4: continue
            st["nodes4"] += 1
            found = []
            for m, R in ((2, RULES2), (3, RULES3)):
                for (x, y) in R:
                    vals = {(x * k1 + y * k2) % m for k1, k2 in W}
                    if len(vals) == 1: found.append((m, x, y, vals.pop()))
            has2 = any(f[0] == 2 for f in found); has3 = any(f[0] == 3 for f in found)
            if gcd(a.T, b.T) == 1:
                st["coprime4"] += 1
                A = {k1 for k1, _ in W}; B = {k2 for _, k2 in W}
                if found or len(W) != len(A) * len(B): st["s1_viol"] += 1
            if (has2 and not (a.T % 2 == 0 and b.T % 2 == 0)) or (has3 and not (a.T % 3 == 0 and b.T % 3 == 0)): st["s2_viol"] += 1
            if found:
                st["any_rule"] += 1; st["mod2"] += has2; st["mod3"] += has3
                if len(examples) < 15: examples.append({"node": [(a.p, a.r0, a.T), (b.p, b.r0, b.T)], "words": len(W), "rules": found})
            if SH([a, b]):
                st["sh4"] += 1; st["sh4_rule"] += bool(found)
out["S_stats"] = st; out["S_examples"] = examples
out["S1"] = st["s1_viol"] == 0; out["S2"] = st["s2_viol"] == 0
out["S3_frac"] = st["sh4_rule"] / max(1, st["sh4"]); out["S3"] = out["S3_frac"] >= 0.20
json.dump(out, open(os.path.join(HERE, "results_5.json"), "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "L1_rows"}, indent=1))
