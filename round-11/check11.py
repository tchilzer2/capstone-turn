"""Independent re-check of Round 11 (different methods from study11.py). Writes check11.json.
- periods of big primes from the divisors of 2n (n_order would factor p - 1)
- readings from pow(10, k, p), not a running remainder
- digits from the decimal string of (10^T - 1) // p, not long division
- units from a formula (odd T: max(N, 1); even T: max(N/2, 1)), not block merging
- W rebuilt by gcd with the product of all primes below 10^6, not by orders
- repunits checked algebraically: r_k = 10^k exactly, so s_k = R_L + 10^k"""
import json, os, sys, time
from math import gcd, prod
sys.set_int_max_str_digits(0)
from sympy import isprime, primerange, n_order, cyclotomic_poly, factorint, Symbol, divisors
HERE = os.path.dirname(os.path.abspath(__file__))
t0 = time.time()
def row(p, T=None):
    T = T or n_order(10, p)
    hits = [(p + pow(10, k, p)) % 3 == 0 for k in range(T)]
    rep = str((10 ** T - 1) // p).zfill(T)
    cl = [int(c) % 3 for c in rep if c in "124578"]; N = len(cl)
    units = max(N, 1) if T % 2 else max(N // 2, 1)
    alt = all(c == (1 if i % 2 == 0 else 2) for i, c in enumerate(cl))
    return dict(p=p, T=T, N=N, units=units, silent=not any(hits), allhit=all(hits), alt=alt)
def viol(rows):
    v = dict(A1=0, A2=0, A3=0, A4=0)
    for r in rows:
        if r["silent"] and r["p"] % 3 != 1: v["A1"] += 1
        if r["p"] % 3 == 1 and r["alt"] != r["silent"]: v["A2"] += 1
        if r["T"] % 2 == 0 and r["N"] > 0 and (r["N"] // 2) % 2 == 0 and r["silent"]: v["A3"] += 1
        if r["units"] == 1 and not (r["silent"] if r["p"] % 3 == 1 else r["allhit"]): v["A4"] += 1
    return v
out = {}
small = [row(p) for p in primerange(7, 50_000)]
out["small"] = dict(viol=viol(small), silent=[r["p"] for r in small if r["silent"]])
x = Symbol('x'); Vp = set()
for n in range(1, 61):
    Vp |= {q for q in factorint(int(cyclotomic_poly(n, x).subs(x, 10)), use_ecm=True) if q not in (2, 3, 5)}
V = [row(p) for p in sorted(Vp)]
out["V"] = dict(n=len(V), viol=viol(V), silent=[str(r["p"]) for r in V if r["silent"]], silent_units=[r["units"] for r in V if r["silent"]])
print(f"[{time.time()-t0:.0f}s] small + V done", out["small"]["viol"], out["V"]["viol"], flush=True)
# W by gcd with the primorial below 10^6
P = prod(primerange(2, 10 ** 6))
W = {}
for n in range(1, 601):
    for N in (10 ** n - 1, 10 ** n + 1):
        S, M = 1, N
        g = gcd(M, P % M)
        while g > 1:
            while M % g == 0: M //= g; S *= g
            g = gcd(M, g)
            if g == 1: g = gcd(M, P % M) if M > 1 else 1
        if S <= 10 ** 6 and M > 10 ** 6 and isprime(M):
            T = next(d for d in divisors(2 * n) if pow(10, d, M) == 1)
            if T > 60: W.setdefault(M, T)
Wr = [row(p, W[p]) for p in sorted(W)]
out["W"] = dict(n=len(Wr), viol=viol(Wr), silent=sum(r["silent"] for r in Wr), silent_units=[r["units"] for r in Wr if r["silent"]],
                periods=sorted(r["T"] for r in Wr))
print(f"[{time.time()-t0:.0f}s] W:", out["W"], flush=True)
# A5 family: digit pattern 0^(n-j-1) 1 0^j 9^(n-j-1) 8 9^j and silence
a5 = []
for n in range(3, 501):
    for j in divisors(n):
        if j < n and (n // j) % 2:
            p = (10 ** n + 1) // (10 ** j + 1)
            if isprime(p):
                pat = "0" * (n - j - 1) + "1" + "0" * j + "9" * (n - j - 1) + "8" + "9" * j
                rep2n = str((10 ** (2 * n) - 1) // p).zfill(2 * n)
                r = row(p, next(d for d in divisors(2 * n) if pow(10, d, p) == 1))
                a5.append(dict(n=n, j=j, pattern=rep2n == pat, silent=r["silent"], mod9=p % 9))
out["A5"] = dict(count=len(a5), all_ok=all(e["pattern"] and e["silent"] and e["mod9"] == 1 for e in a5), list=[(e["n"], e["j"]) for e in a5])
# A6 algebraic: s_k = R_L + 10^k, so s_k = L + 1 (mod 9) for every k; still iff L + 1 = 6L (mod 9)
a6 = {}
for L in (317, 1031, 49081, 86453, 109297, 270343):
    s9 = (L + 1) % 9; hit = s9 % 3 == 0; still = s9 == (6 * L) % 9
    a6[L] = "silent" if not hit else ("still" if still else "moving")
out["A6"] = a6
out["seconds"] = round(time.time() - t0, 1)
json.dump(out, open(os.path.join(HERE, "check11.json"), "w", encoding="utf-8"), indent=1)
print(json.dumps({k: out[k] for k in ("A5", "A6")}, indent=0)); print("done", out["seconds"], "s")
