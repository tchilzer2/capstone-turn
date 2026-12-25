"""Exploratory: every prime p < 1,000,000 with period T <= 40; per main loop, Hit pairs and still Hits.
Chance model: each half-turn Hit pair is still with chance 1/3."""
import json, os
from math import isqrt
N = 1_000_000
sieve = bytearray([1]) * N; sieve[0] = sieve[1] = 0
for i in range(2, isqrt(N) + 1):
    if sieve[i]: sieve[i*i::i] = bytearray(len(range(i*i, N, i)))
rows = []
for p in range(7, N):
    if not sieve[p]: continue
    r, T = 10 % p, 1
    while r != 1 and T <= 40: r = r * 10 % p; T += 1
    if r != 1: continue
    f = 2 if p % 3 == 1 else 1
    rr, hits, still, seq = 1, 0, 0, []
    for k in range(T):
        s = p + rr
        if s % 3 == 0:
            hits += 1; st = (s % 9) // 3 == f; still += st; seq.append((k, "S" if st else "m"))
        rr = rr * 10 % p
    rows.append({"p": p, "T": T, "hits": hits, "still": still, "p_mod9": p % 9, "seq": seq})
for r in rows: print(r["p"], "T", r["T"], "hits", r["hits"], "still", r["still"], "mod9", r["p_mod9"], r["seq"] if r["hits"] <= 8 else "")
ev = [r for r in rows if r["T"] % 2 == 0 and r["hits"] > 0]
exp = sum((1/3) ** (r["hits"] // 2) for r in ev)
obs = sum(r["hits"] == r["still"] for r in ev)
print("even-T loops with Hits:", len(ev), "still locks observed:", obs, "chance expectation:", round(exp, 2))
pairs = sum(r["hits"] // 2 for r in ev); stillpairs = sum(r["still"] // 2 for r in ev)
print("Hit pairs:", pairs, "still pairs:", stillpairs, "share", round(stillpairs / pairs, 3))
json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "explore3b.json"), "w"), indent=1)
