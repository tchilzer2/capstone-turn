"""Round 4 runner: scores A1-A4, B1-B3 of PREDICTIONS_4.md. Writes results_4.json."""
import json, os, time
from sympy import cyclotomic_poly, factorint, Symbol, divisors
HERE = os.path.dirname(os.path.abspath(__file__))
x = Symbol('x'); L = 60
fixed = lambda p: 2 if p % 3 == 1 else 1
def u_of(p, s):
    d = ((s % 9) // 3 - fixed(p)) % 3
    return {0: 0, 1: 1, 2: -1}[d]

# ---------------- universe V
t0 = time.time(); V = {}
for n in range(1, L + 1):
    for q in factorint(int(cyclotomic_poly(n, x).subs(x, 10)), use_ecm=True):
        if q in (2, 3, 5): continue
        T = next(d for d in divisors(n) if pow(10, d, q) == 1)
        if T <= L: V[q] = T
print("V:", len(V), "primes, factoring", round(time.time() - t0, 1), "s", flush=True)

a1_viol = a2_viol = 0; loops = []
for p in sorted(V):
    T = V[p]; r = 1; S, digs = [], []
    for k in range(T):
        S.append(p + r); digs.append(10 * r // p); r = 10 * r % p   # digs[k] = digit between tick k and k+1
    assert r == 1
    # A1
    for k in range(T):
        if digs[k] in (0, 9) and S[k] % 9 != S[(k + 1) % T] % 9: a1_viol += 1
    # A2
    dlen = len(str(p))
    for k in range(min(dlen, T)):
        if S[k] % 9 != (1 + p) % 9: a2_viol += 1
    lead_hit = (1 + p) % 3 == 0
    if lead_hit != (S[0] % 3 == 0): a2_viol += 1
    if lead_hit and ((u_of(p, S[0]) == 0) != (p % 9 == 2)): a2_viol += 1
    # blocks (cyclic): join k -> k+1 when digs[k] in {0,9}
    joins = [digs[k] in (0, 9) for k in range(T)]
    if all(joins): block = [0] * T
    else:
        start = next(k for k in range(T) if not joins[(k - 1) % T])  # a tick not joined to its predecessor
        block = [None] * T; b = -1
        for i in range(T):
            k = (start + i) % T
            if not joins[(k - 1) % T]: b += 1
            block[k] = b
    nb = max(block) + 1
    hits = [k for k in range(T) if S[k] % 3 == 0]
    still = [k for k in hits if u_of(p, S[k]) == 0]
    # M0 units
    if T % 2 == 0: m0_all = T // 2; m0_hit = len(hits) // 2
    else: m0_all = T; m0_hit = len(hits)
    # M1 units: orbits of blocks under the half-turn
    par = list(range(nb))
    def find(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    if T % 2 == 0:
        for k in range(T):
            a, bb = find(block[k]), find(block[(k + T // 2) % T])
            if a != bb: par[a] = bb
    m1_all = len({find(b) for b in range(nb)})
    m1_hit = len({find(block[k]) for k in hits})
    selfpaired = T % 2 == 0 and any(block[k] == block[(k + T // 2) % T] for k in range(T))
    loops.append(dict(p=p, T=T, digits=len(str(p)), p_mod9=p % 9, hits=len(hits), still=len(still), blocks=nb,
                      m0_all=m0_all, m0_hit=m0_hit, m1_all=m1_all, m1_hit=m1_hit, selfpaired_block=selfpaired))
out = {"V_size": len(V), "max_T": L}
out["A1"] = a1_viol == 0; out["A1_violations"] = a1_viol
out["A2"] = a2_viol == 0; out["A2_violations"] = a2_viol
ref = {r["p"]: r["T"] for r in json.load(open(os.path.join(HERE, "explore3b.json"))) if r["T"] <= 40}
mine = {p: T for p, T in V.items() if p < 1_000_000 and T <= 40}
out["A3"] = ref == mine; out["A3_detail"] = {"ref": len(ref), "V_part": len(mine)}
lk = {l["p"]: l for l in loops}
out["A4"] = lk[101]["blocks"] == 1 and lk[3541]["m0_hit"] == 1 and lk[27961]["m0_hit"] == 1 and lk[101]["still"] == lk[101]["hits"] == 4
out["A4_detail"] = {p: {k: lk[p][k] for k in ("blocks", "hits", "still", "m0_hit", "m1_hit")} for p in (101, 3541, 27961)}

# ---------------- Poisson-binomial tests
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
H = [l for l in loops if l["hits"] > 0]
AS = sum(l["hits"] == l["still"] for l in H); NS = sum(l["still"] == 0 for l in H); SL = sum(l["hits"] == 0 for l in loops)
res = {}
for name, key_hit, key_all in (("M0", "m0_hit", "m0_all"), ("M1", "m1_hit", "m1_all")):
    res[name] = {"AS": test(AS, [(1 / 3) ** l[key_hit] for l in H]),
                 "NS": test(NS, [(2 / 3) ** l[key_hit] for l in H]),
                 "SL": test(SL, [(2 / 3) ** l[key_all] for l in loops])}
out["tests"] = res
out["B1a"] = res["M0"]["AS"]["observed"] > res["M0"]["AS"]["expected"] and res["M0"]["AS"]["p_upper"] < 0.05
out["B1b"] = res["M0"]["NS"]["observed"] > res["M0"]["NS"]["expected"] and res["M0"]["NS"]["p_upper"] < 0.05
out["B1c"] = res["M0"]["SL"]["observed"] > res["M0"]["SL"]["expected"] and res["M0"]["SL"]["p_upper"] < 0.05
out["B2a"] = res["M1"]["AS"]["p_two"] >= 0.05; out["B2b"] = res["M1"]["NS"]["p_two"] >= 0.05; out["B2c"] = res["M1"]["SL"]["p_two"] >= 0.05
locks = [l for l in H if l["hits"] == l["still"]]
out["B3"] = any(l["T"] % 2 for l in locks)
out["still_locks"] = [{k: l[k] for k in ("p", "T", "hits", "blocks", "m1_hit", "p_mod9")} for l in locks]
out["silent"] = [{k: l[k] for k in ("p", "T", "blocks", "m1_all", "p_mod9")} for l in loops if l["hits"] == 0]
out["selfpaired_loops"] = [l["p"] for l in loops if l["selfpaired_block"]]
out["counts"] = {"loops": len(loops), "with_hits": len(H), "AS": AS, "NS": NS, "SL": SL}
out["loops"] = loops
json.dump(out, open(os.path.join(HERE, "results_4.json"), "w"), indent=1, default=str)
print(json.dumps({k: v for k, v in out.items() if k not in ("loops",)}, indent=1, default=str))
