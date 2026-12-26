"""POSITIVE CONTROL for explore11b.py: same search with single-unit loops allowed (N = 0 on the minus side, h = 1 on the plus side), cofactors <= 10^6. It must re-find the known silent primes.
Round 11, exploratory (after the run, not pre-registered): hunt for a silent prime that is MORE than one Hit unit.
If 1/p is silent, its digits are fixed by a cofactor: p*m = 10^T - 1 (odd period T, digits = m) or p*m = 10^n + 1
(period 2n, first half = m - 1, second half its 9-complement). Search every cofactor m <= 10^7 whose digits already pass
the alternation rule (A2) with more than one Hit unit, for every period up to 1000, and test the matching p for primality."""
import json, os, sys, time
sys.set_int_max_str_digits(0)
from sympy import isprime, n_order
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "study11.py"), encoding="utf-8").read().split("out = {}")[0])
MMAX, TMAX = 10 ** 6, 1000
CLS = {"1": 1, "4": 1, "7": 1, "2": 2, "5": 2, "8": 2}
def classes(sv): return [CLS[c] for c in sv if c in CLS]
def alternates(cs): return all(c == (1 if i % 2 == 0 else 2) for i, c in enumerate(cs))
t0 = time.time(); found, tested = [], 0
# minus side: odd T, digits of the repetend = m; silent multi-unit needs N >= 2 even, alternating; 9 | m; p = 1 (mod 3)
for m in range(9, MMAX + 1, 18):            # odd multiples of 9
    if m % 5 == 0: continue
    cs = classes(str(m))
    if len(cs) % 2 or not alternates(cs): continue
    t = n_order(10, m)
    for T in range(t, TMAX + 1, t):
        N = 10 ** T - 1
        if T < len(str(m)) + 1: continue
        p = N // m
        if p % 3 != 1: continue
        tested += 1
        if isprime(p):
            l = analyze(p, *walk(p)); found.append(dict(side="10^T-1", T_exp=T, m=m, **{k: (str(v) if k == "p" else v) for k, v in l.items()}))
print("minus side done", round(time.time() - t0, 1), "s, primality tests:", tested, flush=True)
# plus side: p*m = 10^n + 1, first half digits = m - 1 (padded); multi-unit silent needs h odd >= 3, alternating; p = 1 (mod 3) so m = 2 (mod 3)
for m in range(11, MMAX + 1, 2):
    if m % 5 == 0 or m % 3 != 2: continue
    cs = classes(str(m - 1))
    if len(cs) % 2 == 0 or not alternates(cs): continue
    t = n_order(10, m)
    if t % 2 or pow(10, t // 2, m) != m - 1: continue
    for n in range(t // 2, TMAX // 2 + 1, t):          # n = (t/2) * odd
        if n < len(str(m)): continue
        p = (10 ** n + 1) // m
        if p % 3 != 1: continue
        tested += 1
        if isprime(p):
            l = analyze(p, *walk(p)); found.append(dict(side="10^n+1", n=n, m=m, **{k: (str(v) if k == "p" else v) for k, v in l.items()}))
print("plus side done", round(time.time() - t0, 1), "s, primality tests:", tested, flush=True)
multi_silent = [f for f in found if f["silent"] and f["units"] > 1]
res = {"cofactor_max": MMAX, "period_max": TMAX, "primality_tests": tested, "primes_found": len(found),
       "silent_multi_unit": multi_silent, "all_found": found}
json.dump(res, open(os.path.join(HERE, "explore11b_control.json"), "w", encoding="utf-8"), indent=1)
print("primes found:", len(found), "silent:", sum(f["silent"] for f in found), "silent with >1 unit:", len(multi_silent))
for f in found[:40]:
    print({k: f[k] for k in ("side", "m", "T", "N", "units", "silent", "pmod9")}, f["p"][:40])
