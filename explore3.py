"""Exploratory (after round 3 run, not pre-registered): main-loop still locks up to 1,000,000,
with early exit; and which 10^n+1 each divides."""
import json, os
def isprime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True
from math import isqrt
N = 1_000_000
sieve = bytearray([1]) * N; sieve[0] = sieve[1] = 0
for i in range(2, isqrt(N) + 1):
    if sieve[i]: sieve[i*i::i] = bytearray(len(range(i*i, N, i)))
res = []
for p in range(7, N):
    if not sieve[p] or p == 7: 
        if p != 7: continue
    if p in (2, 3, 5): continue
    f = 2 if p % 3 == 1 else 1
    r, hits, ok, T = 1, 0, True, 0
    while True:
        s = p + r
        if s % 3 == 0:
            hits += 1
            if (s % 9) // 3 != f: ok = False; break
        r = r * 10 % p; T += 1
        if r == 1: break
    if ok and hits:
        n_minus = next((n for n in range(1, T + 1) if pow(10, n, p) == p - 1), None)
        res.append({"p": p, "T": T, "hits": hits, "p_mod9": p % 9, "divides_10^n+1_n": n_minus})
print(json.dumps(res))
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "explore3.json"), "w"), indent=1)
