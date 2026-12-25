"""Independent re-check of rounds 3-4 by different methods than study3.py / study4.py.
- digits from one big integer division (not the remainder loop); residues by pow()
- fixed trit found by searching for the mirror's fixed point (not the p mod 3 formula)
- factorizations re-multiplied; primality re-tested
- Poisson-binomial redone with numpy convolution
Writes check_r3_r4.json."""
import json, os, random, sys
sys.set_int_max_str_digits(0)
import numpy as np
from sympy import cyclotomic_poly, Symbol, isprime, factorint
HERE = os.path.dirname(os.path.abspath(__file__)); x = Symbol('x')
out = {}
def order10(p):
    T, v = 1, 10 % p
    while v != 1: v = v * 10 % p; T += 1
    return T
def mirror_fixed(p):
    # trit a -> trit of 3p - s, i.e. a' = (p - a) mod 3; find the a with a' = a
    fx = [a for a in range(3) if (p - a) % 3 == a]; assert len(fx) == 1; return fx[0]
def reading(p, r0, k): return p + (r0 * pow(10, k, p)) % p

# 1. digit-sum law on random planes, including big primes
random.seed(25); viol = 0; n = 0
cands = [q for q in range(7, 5000) if isprime(q)] + [3541, 27961, 9091, 1111111111111111111]
for _ in range(3000):
    p = random.choice(cands); T = order10(p)
    r0 = random.randrange(1, p); digits = str((r0 * 10**T) // p).zfill(T)
    D = 0
    for k in range(T):
        n += 1
        if reading(p, r0, k) % 9 != (r0 + p * (1 - D)) % 9: viol += 1
        D += int(digits[k])
out["digit_sum_law"] = {"ticks": n, "violations": viol}

# 2. mirror u -> -u, using the searched fixed trit
viol = n = 0
for p in [q for q in range(7, 400) if isprime(q)]:
    T = order10(p)
    if T % 2: continue
    f = mirror_fixed(p)
    for r0 in range(1, p, 3):
        for k in range(T):
            s = reading(p, r0, k)
            if s % 3: continue
            s2 = reading(p, r0, k + T // 2); n += 1
            u = ((s % 9) // 3 - f) % 3; u2 = ((s2 % 9) // 3 - f) % 3
            if s2 % 3 or (u + u2) % 3: viol += 1
out["mirror"] = {"hits": n, "violations": viol}

# 3. universe V: factorizations multiply back; all prime; periods; compare with study4
V = {}; bad = 0
for nn in range(1, 61):
    val = int(cyclotomic_poly(nn, x).subs(x, 10)); f = factorint(val); prod = 1
    for q, e in f.items():
        prod *= q ** e
        if not isprime(q): bad += 1
        if q not in (2, 3, 5): V[q] = None
    if prod != val: bad += 1
for q in V: V[q] = next(d for d in range(1, 61) if pow(10, d, q) == 1)
r4 = json.load(open(os.path.join(HERE, "results_4.json")))
out["V"] = {"size": len(V), "matches_study4": sorted(V) == sorted(l["p"] for l in r4["loops"]), "factor_problems": bad}

# 4. still loops / silent / no-still recounted from digit strings
def classify(p, T):
    f = mirror_fixed(p); hits = still = 0
    for k in range(T):
        s = reading(p, 1, k)
        if s % 3 == 0:
            hits += 1; still += ((s % 9) // 3 == f)
    return hits, still
rows = {p: classify(p, T) for p, T in V.items()}
locks = sorted(p for p, (h, s) in rows.items() if h and h == s)
out["still_loops_V"] = locks
out["matches_study4_locks"] = locks == sorted(l["p"] for l in r4["still_locks"])
out["silent_V"] = sorted(p for p, (h, s) in rows.items() if h == 0)
out["counts"] = {"AS": len(locks), "NS": sum(1 for h, s in rows.values() if h and s == 0), "SL": len(out["silent_V"])}

# 5. blocks from digit strings, one-block law
def blocks(p, T):
    digits = str(10**T // p).zfill(T)  # digit k+1 sits between tick k and k+1
    joins = [digits[k] in "09" for k in range(T)]
    if all(joins): return [0] * T
    lab, b = [None] * T, -1
    start = next(k for k in range(T) if not joins[(k - 1) % T])
    for i in range(T):
        k = (start + i) % T
        if not joins[(k - 1) % T]: b += 1
        lab[k] = b
    return lab
one_block = []; law_viol = 0
for p, T in V.items():
    lab = blocks(p, T); units = set()
    for k in range(T):
        a, b = lab[k], lab[(k + T // 2) % T] if T % 2 == 0 else lab[k]
        units.add(frozenset((a, b)))
    # merge overlapping pairs
    groups = []
    for u in units:
        u = set(u); merged = [g for g in groups if g & u]
        for g in merged: u |= g; groups.remove(g)
        groups.append(u)
    if len(groups) == 1:
        h, s = rows[p]
        kind = "silent" if h == 0 else ("still" if h == s == T else ("moving" if s == 0 and h == T else "other"))
        want = "silent" if p % 3 == 1 else ("still" if p % 9 == 2 else "moving")
        law_viol += kind != want; one_block.append((p, kind))
out["one_block"] = {"loops": sorted(one_block), "law_violations": law_viol}

# 6. M0 p-values by numpy convolution
def pb(ps):
    d = np.array([1.0])
    for q in ps: d = np.convolve(d, [1 - q, q])
    return d
L = r4["loops"]; H = [l for l in L if l["hits"]]
for name, obs, ps in (("AS", out["counts"]["AS"], [(1/3) ** l["m0_hit"] for l in H]),
                      ("NS", out["counts"]["NS"], [(2/3) ** l["m0_hit"] for l in H]),
                      ("SL", out["counts"]["SL"], [(2/3) ** l["m0_all"] for l in L])):
    d = pb(ps); out["M0_" + name] = {"obs": obs, "exp": round(sum(ps), 3), "p_upper": float(d[obs:].sum())}
out["10^10+1"] = 101 * 3541 * 27961 == 10**10 + 1
json.dump(out, open(os.path.join(HERE, "check_r3_r4.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
