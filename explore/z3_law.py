"""EXPLORATORY (after round 4): is the third-turn balance Z3 an L-value, like the light/heavy balance is a class number?
Z3 = sum over Hits of w^(t mod 3) (r = 10^t) = sum_{r<p, r = -p mod 3} chi(r), chi cubic with chi(10) = w.
Test: Z3 / (tau(chi) * L(1, conj(chi)*psi3) / pi) for a constant."""
import numpy as np, json
w = np.exp(2j * np.pi / 3)
def order(b, p):
    k, x = 1, b % p
    while x != 1: x = x * b % p; k += 1
    return k
ps = [p for p in range(7, 700) if all(p % d for d in range(2, int(p**.5) + 1)) and p % 3 == 1 and order(10, p) == p - 1]
rows = []
N = 3_000_000; n = np.arange(1, N + 1)
for p in ps:
    ind = np.zeros(p, dtype=int); r = 1
    for t in range(p - 1): ind[r] = t; r = r * 10 % p
    chi = np.zeros(p, dtype=complex); chi[1:] = w ** (ind[1:] % 3)
    Z3 = sum(chi[r] for r in range(1, p) if (p + r) % 3 == 0)
    tau = sum(chi[a] * np.exp(2j * np.pi * a / p) for a in range(1, p))
    psi = np.array([0, 1, -1])
    phi = np.conj(chi[n % p]) * psi[n % 3]
    # smoothed partial sums (Cesaro) of sum phi(n)/n
    terms = phi / n; cs = np.cumsum(terms); L = cs[-N // 2:].mean()
    ratio = Z3 / (tau * L / np.pi)
    rows.append({"p": p, "Z3": [round(Z3.real, 6), round(Z3.imag, 6)], "ratio": [round(ratio.real, 4), round(ratio.imag, 4)], "abs_ratio": round(abs(ratio), 4)})
print(json.dumps(rows, indent=0))
json.dump(rows, open("C:/Users/TC/research-publish/capstone-turn/explore/z3_law.json", "w"), indent=1)

# Phase check: is ratio = -sqrt(3) * chi(3)^e for a fixed e?
out = {"e=+1": 0, "e=-1": 0, "n": 0}
for row in rows:
    p = row["p"]; ind = {}; r = 1
    for t in range(p - 1): ind[r] = t; r = r * 10 % p
    c3 = w ** (ind[3] % 3); ratio = complex(*row["ratio"])
    out["n"] += 1
    out["e=+1"] += abs(ratio - (-np.sqrt(3) * c3)) < 1e-3
    out["e=-1"] += abs(ratio - (-np.sqrt(3) * np.conj(c3))) < 1e-3
print(out)
