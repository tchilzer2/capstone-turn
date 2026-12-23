"""Round 3 runner: scores R1-R5 of PREDICTIONS_3.md. Writes results_3.json."""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
HOLD = {0, 3, 6, 9}

def sieve(n):
    b = bytearray([1]) * n; b[0] = b[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if b[i]: b[i * i::i] = bytearray(len(range(i * i, n, i)))
    return [i for i in range(n) if b[i]]

def order10(p, cap=None):
    k, x = 1, 10 % p
    while x != 1:
        x = x * 10 % p; k += 1
        if cap and k > cap: return None
    return k

def walk_model(T):
    M = np.array([[.4, .3, .3], [.3, .4, .3], [.3, .3, .4]])
    M0 = M[1:, 1:]                       # states 1,2 only (never speak)
    neg = {0: 0, 1: 2, 2: 1}
    if T % 2:
        A, A0 = np.linalg.matrix_power(M, T), np.linalg.matrix_power(M0, T)
        return (A0[0, 0] + A0[1, 1]) / np.trace(A)
    H = T // 2
    A, A0 = np.linalg.matrix_power(M, H), np.linalg.matrix_power(M0, H)
    return (A0[0, 1] + A0[1, 0]) / sum(A[u, neg[u]] for u in range(3))

def indep_model(T):
    return (2 / 3) ** (T / 2 if T % 2 == 0 else T)

def scan_prime(p, T, acc, check=False, ck=None):
    """Walk every loop of p; update acc[kind]=[digits, hold] and per-T silent counts; optional theorem checks."""
    seen = bytearray(p); res = {"loops": 0, "silent": 0}
    for r0 in range(1, p):
        if seen[r0]: continue
        rs = []; x = r0
        for _ in range(T): rs.append(x); seen[x] = 1; x = x * 10 % p
        ss = [p + r for r in rs]; ds = [(10 * r) // p for r in rs]   # ds[t] = digit produced going t -> t+1
        hit = [s % 3 == 0 for s in ss]; h = sum(hit)
        kind = "silent" if h == 0 else ("full" if h == T else "partial")
        a = acc[kind]; a[0] += T; a[1] += sum(d in HOLD for d in ds)
        res["loops"] += 1; res["silent"] += (h == 0)
        if check:
            for t in range(T):
                u = (t + 1) % T
                if (ss[u] - ss[t] + p * ds[t]) % 9: ck["t1_viol"] += 1
                ck["t1_steps"] += 1
                if hit[t]:
                    ck["hits"] += 1
                    if hit[u]:
                        ck["hit_hit"] += 1
                        jt = ((ss[t] // 3) % 3 * (p % 3)) % 3; ju = ((ss[u] // 3) % 3 * (p % 3)) % 3
                        d = ds[t]
                        if d not in HOLD or ju != (jt - d // 3) % 3: ck["t3_viol"] += 1
                        ck["t3_pairs"] += 1
                        if ju == 2:
                            ck["end_still"] += 1; ck["end_still_hold"] += (d in (0, 9))
    return res

out = {}
acc = {"silent": [0, 0], "partial": [0, 0], "full": [0, 0]}
ck = dict(t1_viol=0, t1_steps=0, hits=0, hit_hit=0, t3_viol=0, t3_pairs=0, end_still=0, end_still_hold=0)
for p in sieve(10000):
    if p < 7: continue
    scan_prime(p, order10(p), acc, True, ck)
out["R1_checks"] = ck
out["R1"] = ck["t1_viol"] == 0 and ck["t3_viol"] == 0
out["R4_rate"] = ck["hit_hit"] / ck["hits"]; out["R4"] = 0.35 <= out["R4_rate"] <= 0.45
out["R5_rate"] = ck["end_still_hold"] / ck["end_still"]; out["R5"] = 0.25 <= out["R5_rate"] <= 0.45

# unseen primes 1e4..1e7 with T <= 30
byT, newp = {}, []
for p in sieve(10_000_000):
    if p < 10000: continue
    T = order10(p, cap=30)
    if T is None: continue
    newp.append((p, T))
    r = scan_prime(p, T, acc)
    d = byT.setdefault(T, [0, 0]); d[0] += r["loops"]; d[1] += r["silent"]
out["unseen_primes"] = newp
rows, ok_a, err_w, err_i = [], True, 0.0, 0.0
for T in sorted(byT):
    n, s = byT[T]
    if n < 20: continue
    obs, w, i = s / n, walk_model(T), indep_model(T)
    ok = bool(abs(obs - w) <= 0.03); ok_a &= ok; w = float(w)
    err_w += abs(obs - w); err_i += abs(obs - i)
    rows.append({"T": T, "loops": n, "silent_obs": round(obs, 4), "walk_model": round(w, 4), "indep_model": round(i, 4), "within_0.03": ok})
out["R2_rows"] = rows; out["R2a"] = ok_a and bool(rows)
out["R2b"] = bool(err_w < err_i); out["R2_total_err"] = {"walk": round(float(err_w), 4), "indep": round(err_i, 4)}
out["R2"] = out["R2a"] and out["R2b"]
hs = {k: (v[1] / v[0] if v[0] else None) for k, v in acc.items()}
out["R3_hold_share"] = hs; out["R3"] = hs["silent"] >= 0.50 and hs["partial"] <= 0.45
# round-2 data, re-modeled (already seen; reported for reference only, not scored)
json.dump(out, open(os.path.join(HERE, "results_3.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
