"""EXPLORATORY: does ONE formula give the balance at every level?
Z_chi = sum over Hits of chi(r),  candidate = -sqrt(3) * chi(3) * tau(chi) * L(1, conj(chi)*psi3) / pi,
for characters chi of order k = 2 (light/heavy), 3 (third-turn), 6 (joined clock), chi(10) = e^(2 pi i / k)."""
import numpy as np, json
def order(b, p):
    k, x = 1, b % p
    while x != 1: x = x * b % p; k += 1
    return k
N = 3_000_000; n = np.arange(1, N + 1); psi = np.array([0, 1, -1])
res = {}
for k in (2, 3, 6):
    z = np.exp(2j * np.pi / k); ok = tot = 0; parity = {}
    for p in [p for p in range(7, 400) if all(p % d for d in range(2, int(p**.5) + 1)) and order(10, p) == p - 1 and (p - 1) % k == 0]:
        ind = np.zeros(p, dtype=int); r = 1
        for t in range(p - 1): ind[r] = t; r = r * 10 % p
        chi = np.zeros(p, dtype=complex); chi[1:] = z ** (ind[1:] % k)
        Z = sum(chi[r] for r in range(1, p) if (p + r) % 3 == 0)
        tau = sum(chi[a] * np.exp(2j * np.pi * a / p) for a in range(1, p))
        cs = np.cumsum(np.conj(chi[n % p]) * psi[n % 3] / n); L = cs[-N // 2:].mean()
        cand = -np.sqrt(3) * chi[3] * tau * L / np.pi
        even = bool(abs(chi[p - 1] - 1) < 1e-9)
        good = bool(abs(Z - cand) < 1e-2 * max(1, abs(Z)))
        tot += 1; ok += good
        parity.setdefault("chi even" if even else "chi odd", [0, 0]); parity["chi even" if even else "chi odd"][0] += 1; parity["chi even" if even else "chi odd"][1] += good
    res[f"order {k}"] = {"primes": tot, "formula holds": ok, "by parity [count, holds]": parity}
print(json.dumps(res, indent=1)); json.dump(res, open("explore/unified_law.json", "w"), indent=1)
