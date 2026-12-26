"""Round 11 runner: scores A1-A7 and B1-B3 of PREDICTIONS_11.md. Writes results_11.json.
Usage: python study11.py   (needs sympy; about a few minutes)"""
import json, os, sys, time
from sympy import isprime, cyclotomic_poly, factorint, Symbol, divisors, primerange
sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))
HOLD = {0, 3, 6, 9}
t_start = time.time()
def log(*a): print(f"[{time.time() - t_start:7.1f}s]", *a, flush=True)

# ---------------- walking a main loop directly (exact integers)
def walk(p, max_ticks=None):
    """Ticks k = 0..T-1 of 1/p. Returns (T, s mod 9 per tick, digit between tick k and k+1)."""
    r, s9, digs = 1, [], []
    while True:
        s9.append((p + r) % 9)                 # the reading itself, reduced mod 9
        ten = 10 * r; d = ten // p
        digs.append(d); r = ten - d * p
        if r == 1: break
        if max_ticks and len(s9) > max_ticks: raise RuntimeError("period too long")
    return len(s9), s9, digs

def units(T, digs, breakers):
    """Number of blocks and of units (block + half-turn image). A break sits after tick k when digs[k] is in breakers."""
    cuts = [k for k in range(T) if digs[k] in breakers]
    if not cuts: return 1, 1
    bid = [0] * T; b = 0
    start = (cuts[-1] + 1) % T                  # first tick of some block
    for i in range(T):
        k = (start + i) % T; bid[k] = b
        if digs[k] in breakers and i != T - 1: b += 1
    nb = b + 1
    if T % 2: return nb, nb
    par = list(range(nb))
    def f(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for k in range(T): par[f(bid[k])] = f(bid[(k + T // 2) % T])
    return nb, len({f(a) for a in range(nb)})

NONHOLD = {1, 2, 4, 5, 7, 8}; ZERO_NINE_BREAK = set(range(1, 9))
def analyze(p, T, s9, digs):
    hits = [x % 3 == 0 for x in s9]; still_res = (6 * p) % 9
    still = [x == still_res for x in s9]
    nh = [d % 3 for d in digs if d in NONHOLD]; N = len(nh)
    nb, nu = units(T, digs, NONHOLD); nb9, nu9 = units(T, digs, ZERO_NINE_BREAK)
    silent = not any(hits)
    alt = all(c == (1 if i % 2 == 0 else 2) for i, c in enumerate(nh))
    # Hit-walk model chance of silence
    if p % 3 == 2: P = 0.0
    elif T % 2:
        P = 1.0 if N == 0 else (0.0 if N % 2 else 3 / (2 ** N + 2))
    else:
        h = N // 2
        P = 1.0 if h == 0 else (0.0 if h % 2 == 0 else 3 / (2 ** h + 1))
    return dict(p=p, T=T, N=N, blocks=nb, units=nu, units09=nu9, hits=sum(hits), still=sum(a and b for a, b in zip(hits, still)),
                silent=silent, alt=alt, P=P, pmod3=p % 3, pmod9=p % 9)

def theorem_checks(L):
    """A1-A4 on a list of analyzed loops. Returns violation counts."""
    v = dict(A1=0, A2=0, A3=0, A4=0, A4_cases=0)
    for l in L:
        if l["silent"] and l["pmod3"] != 1: v["A1"] += 1
        if l["pmod3"] == 1 and l["alt"] != l["silent"]: v["A2"] += 1
        if l["T"] % 2 == 0 and l["N"] > 0 and (l["N"] // 2) % 2 == 0 and l["silent"]: v["A3"] += 1
        if l["units"] == 1:
            v["A4_cases"] += 1
            ok = l["silent"] if l["pmod3"] == 1 else l["hits"] == l["T"]
            if not ok: v["A4"] += 1
        if l["T"] % 2 == 0 and l["N"] % 2: v["A3"] += 1      # Midy: N must be even for even T
    return v

out = {}
# ---------------- set 1: all primes 7 <= p < 50,000
small = []
for p in primerange(7, 50_000):
    small.append(analyze(p, *walk(p)))
out["small"] = {"primes": len(small), "checks": theorem_checks(small),
                "silent": [l["p"] for l in small if l["silent"]]}
log("primes < 50000:", len(small), out["small"]["checks"], "silent:", out["small"]["silent"])

# ---------------- set 2: V (period <= 60), as in round 10
x = Symbol('x'); V = {}
for n in range(1, 61):
    for q in factorint(int(cyclotomic_poly(n, x).subs(x, 10)), use_ecm=True):
        if q in (2, 3, 5): continue
        T = next(d for d in divisors(n) if pow(10, d, q) == 1)
        V[q] = T
Vl = [analyze(p, *walk(p)) for p in sorted(V)]
assert all(l["T"] == V[l["p"]] for l in Vl)
out["V"] = {"primes": len(Vl), "checks": theorem_checks(Vl),
            "silent": [l["p"] for l in Vl if l["silent"]],
            "silent_units": [l["units"] for l in Vl if l["silent"]]}
log("V:", len(Vl), out["V"]["checks"], "silent units:", out["V"]["silent_units"])

# ---------------- set 3: the fresh universe W
B = 10 ** 6
spf = list(range(B + 1))
for i in range(2, int(B ** 0.5) + 1):
    if spf[i] == i:
        for j in range(i * i, B + 1, i):
            if spf[j] == j: spf[j] = i
by_ord = {}
for q in range(3, B):
    if spf[q] != q or q == 5: continue
    o, m = q - 1, q - 1; fs = set()
    while m > 1: fs.add(spf[m]); m //= spf[m]
    for l in fs:
        while o % l == 0 and pow(10, o // l, q) == 1: o //= l
    by_ord.setdefault(o, []).append(q)
log("orders of primes below 10^6 done")
Wset, W_src = {}, {}
for n in range(1, 601):
    for sign in (-1, 1):
        Nn = 10 ** n + sign
        if sign == -1: ords = [d for d in divisors(n)]
        else: ords = [d for d in divisors(2 * n) if n % d]
        M, S = Nn, 1
        for d in ords:
            for q in by_ord.get(d, ()):
                while M % q == 0: M //= q; S *= q
        if S <= B and M > B and isprime(M):
            T = next(d for d in divisors(2 * n) if pow(10, d, M) == 1)
            if T > 60 and M not in Wset:
                Wset[M] = T; W_src[M] = (n, sign, S)
log("W:", len(Wset), "primes")
Wl = []
for p in sorted(Wset):
    l = analyze(p, *walk(p)); assert l["T"] == Wset[p]
    n, sign, S = W_src[p]; l["source"] = f"(10^{n}{'+' if sign > 0 else '-'}1)/{S}"; Wl.append(l)
out["W"] = {"primes": len(Wl), "checks": theorem_checks(Wl),
            "loops": [{k: (v if k != "p" else (str(v) if v < 10 ** 30 else f"{len(str(v))}-digit")) for k, v in l.items()} for l in Wl]}
log("W checks:", out["W"]["checks"])

# ---------------- A5: (10^n + 1)/(10^j + 1), n/j odd >= 3, n <= 500
fam = {}
for n in range(3, 501):
    for j in divisors(n):
        if j < n and (n // j) % 2 == 1:
            p = (10 ** n + 1) // (10 ** j + 1)
            if p not in fam and isprime(p): fam[p] = (n, j)
a5 = []
for p, (n, j) in sorted(fam.items(), key=lambda kv: kv[1]):
    l = analyze(p, *walk(p))
    a5.append(dict(n=n, j=j, digits=len(str(p)), T=l["T"], silent=l["silent"], pmod9=l["pmod9"], units09=l["units09"], units=l["units"]))
out["A5_family"] = a5
out["A5"] = bool(a5) and all(e["silent"] and e["pmod9"] == 1 and e["units09"] == 1 for e in a5)
log("A5:", len(a5), "primes", [(e["n"], e["j"]) for e in a5], out["A5"])

# ---------------- A6: big repunit primes
pred6 = {317: "still", 1031: "moving", 49081: "silent", 86453: "moving", 109297: "silent", 270343: "silent"}
a6 = {}
for Lr, want in pred6.items():
    p = (10 ** Lr - 1) // 9
    bpsw = isprime(p) if Lr <= 1031 else None
    T, s9, digs = walk(p); l = analyze(p, T, s9, digs)
    got = "silent" if l["silent"] else ("still" if l["hits"] == T and l["still"] == T else ("moving" if l["hits"] == T and l["still"] == 0 else "mixed"))
    a6[Lr] = dict(predicted=want, observed=got, T=T, hits=l["hits"], still=l["still"], blocks09=l["units09"], bpsw=bpsw, pass_=got == want)
    log("A6 R", Lr, a6[Lr])
out["A6_detail"] = a6
out["A6"] = all(v["pass_"] for v in a6.values()) and a6[317]["bpsw"] and a6[1031]["bpsw"]

# ---------------- A7: Phi_{q^k}(10), k >= 2, phi(q^k) <= 1400
a7 = []
for q in primerange(2, 50):
    k = 2
    while (q - 1) * q ** (k - 1) <= 1400:
        e = q ** k; j = q ** (k - 1)
        P = (10 ** e - 1) // (10 ** j - 1)
        pr = isprime(P); rec = dict(qk=f"{q}^{k}", digits=len(str(P)), mod9=P % 9, prime=pr)
        if q == 3: rec["div3"] = P % 3 == 0
        if pr:
            T, s9, digs = walk(P); l = analyze(P, T, s9, digs)
            want = "silent" if q % 3 == 1 else ("still" if q % 9 == 2 else "moving")
            got = "silent" if l["silent"] else ("still" if l["hits"] == T == l["still"] else ("moving" if l["hits"] == T and l["still"] == 0 else "mixed"))
            rec.update(predicted=want, observed=got, blocks09=l["units09"])
        a7.append(rec); k += 1
out["A7_detail"] = a7
out["A7"] = all((not r["prime"] or (r["observed"] == r["predicted"] and r["blocks09"] == 1)) and r["mod9"] == int(r["qk"].split("^")[0]) % 9
                and (r.get("div3", True)) and not (r["qk"].startswith("3^") and r["prime"]) for r in a7)
log("A7:", [(r["qk"], r["prime"]) for r in a7], out["A7"])

# ---------------- scoring A1-A4 over every set (small, V, W, families)
fam_loops = []   # theorem checks on the family primes too (A5 + A6 small ones + A7 primes)
for p in fam: fam_loops.append(analyze(p, *walk(p)))
for Lr in (317, 1031): fam_loops.append(analyze((10 ** Lr - 1) // 9, *walk((10 ** Lr - 1) // 9)))
allc = [out["small"]["checks"], out["V"]["checks"], out["W"]["checks"], theorem_checks(fam_loops)]
for key in ("A1", "A2", "A3", "A4"):
    out[key] = sum(c[key] for c in allc) == 0
out["A_violations"] = {key: sum(c[key] for c in allc) for key in ("A1", "A2", "A3", "A4")}
out["A4_single_unit_loops_checked"] = sum(c["A4_cases"] for c in allc)

# ---------------- Part B on W
def pb(probs):
    dist = [1.0]
    for q in probs:
        new = [0.0] * (len(dist) + 1)
        for i, v in enumerate(dist): new[i] += v * (1 - q); new[i + 1] += v * q
        dist = new
    return dist
def test(obs, probs):
    d = pb(probs); hi = sum(d[obs:]); lo = sum(d[:obs + 1])
    return {"observed": obs, "expected": round(sum(probs), 3), "p_upper": hi, "p_lower": lo, "p_two": min(1.0, 2 * min(hi, lo))}
silW = [l for l in Wl if l["silent"]]
out["B1"] = ("untested" if len(silW) < 3 else all(l["units"] == 1 for l in silW))
out["B1_detail"] = {"silent_in_W": len(silW), "units_of_silent": [l["units"] for l in silW]}
out["B2_test"] = test(len(silW), [l["P"] for l in Wl])
out["B2"] = out["B2_test"]["p_two"] >= 0.05
out["B3"] = any(l["units09"] != 1 for l in silW)
# exploratory (not scored): the model on the already-seen sets
out["explore_model"] = {name: test(sum(l["silent"] for l in L), [l["P"] for l in L]) for name, L in (("small", small), ("V", Vl))}
out["score"] = {k: out[k] for k in ("A1", "A2", "A3", "A4", "A5", "A6", "A7", "B1", "B2", "B3")}
log("SCORE", out["score"])
log("B2", out["B2_test"], "B1", out["B1_detail"])
with open(os.path.join(HERE, "results_11.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1, default=str)
log("done")
