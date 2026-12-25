"""Round 3 runner: scores A1-A5, B1-B4, C1-C3 of PREDICTIONS_3.md. Writes results_3.json."""
import json, os, sys, math
from itertools import combinations_with_replacement, product
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from study import Plane, primes, order10, node, SH, v2

out = {}
fixed = lambda p: 2 if p % 3 == 1 else 1
def u_of(p, s):            # centered trit in {-1,0,1}; s must be a Hit
    a = (s % 9) // 3; d = (a - fixed(p)) % 3
    return {0: 0, 1: 1, 2: -1}[d]

# ---------------- A1 digit-sum law: all planes p < 300, all starts; main loops p < 10,000
a1 = dict(ticks=0, s_viol=0, hit_viol=0, still_viol=0, u_viol=0)
def check_a1(p, r0):
    inv = pow(p, -1, 9); Dstar = (r0 * inv + 4) % 9
    T = order10(p); r, D = r0 % p, 0
    for k in range(T):
        s = p + r; a1["ticks"] += 1
        if s % 9 != (r0 + p * (1 - D)) % 9: a1["s_viol"] += 1
        hit = s % 3 == 0
        if hit != (D % 3 == (1 + r0 * inv) % 3): a1["hit_viol"] += 1
        if hit:
            still = u_of(p, s) == 0
            if still != (D % 9 == Dstar): a1["still_viol"] += 1
            # u = p*(D*-D)/3 mod 3
            pred = (p * (((Dstar - D) % 9) // 3)) % 3
            if (u_of(p, s) % 3) != pred: a1["u_viol"] += 1
        d = 10 * r // p; D += d; r = 10 * r % p
for p in primes(7, 300):
    for r0 in range(1, p): check_a1(p, r0)
for p in primes(300, 10000): check_a1(p, 1)
out["A1"] = all(a1[k] == 0 for k in ("s_viol", "hit_viol", "still_viol", "u_viol")); out["A1_detail"] = a1

# ---------------- A2 mirror: u -> -u under the half-turn, all planes p < 300 with even period
a2 = dict(hits=0, viol=0)
for p in primes(7, 300):
    T = order10(p)
    if T % 2: continue
    for r0 in range(1, p):
        pl = Plane(p, r0)
        for t in range(T):
            s = pl.s[t]
            if s % 3: continue
            s2 = pl.s[(t + T // 2) % T]; a2["hits"] += 1
            if s2 % 3 or u_of(p, s2) != -u_of(p, s) or s2 != 3 * p - s: a2["viol"] += 1
out["A2"] = a2["viol"] == 0; out["A2_detail"] = a2

# ---------------- loop helpers
def loop_info(p, r0):
    pl = Plane(p, r0); T = pl.T
    hits = [(t, s) for t, s in enumerate(pl.s) if s % 3 == 0]
    still = [h for h in hits if u_of(p, h[1]) == 0]
    return pl, T, hits, still
def is_still_lock(p, r0):
    _, T, hits, still = loop_info(p, r0)
    return len(hits) > 0 and len(still) == len(hits), len(hits) == T

# ---------------- A3, A4
out["A3"] = all(is_still_lock(p, 1) == (True, True) for p in (11, 101))
def trits(p, r0): return [((s % 9) // 3) for s in Plane(p, r0).s if s % 3 == 0]
a4 = {}
a4["7"] = sorted(set(trits(7, 1))) == [0, 1] and len(trits(7, 1)) == 2
a4["11_1"] = is_still_lock(11, 1) == (True, True)
a4["11_4"] = sorted(trits(11, 4)) == [0, 2] and not is_still_lock(11, 4)[0]
_, _, h, st = loop_info(13, 2); a4["13_2"] = len(h) == 4 and len(st) == 2 and sorted(set(trits(13, 2))) == [0, 1, 2]
_, T, h, st = loop_info(137, 1); a4["137"] = T == 8 and len(h) == 6 and len(st) == 6
_, T, h, st = loop_info(101, 1); a4["101"] = T == 4 and len(h) == 4 and len(st) == 4
out["A4"] = all(a4.values()); out["A4_detail"] = a4

# ---------------- B1, B2 main loops p < 10,000
locks, hits_tot, still_tot = [], 0, 0
for p in primes(7, 10000):
    _, T, h, st = loop_info(p, 1)
    hits_tot += len(h); still_tot += len(st)
    if h and len(st) == len(h): locks.append({"p": p, "T": T, "hits": len(h), "full": len(h) == T, "p_mod9": p % 9})
others = [L for L in locks if L["p"] not in (11, 101, 137)]
out["B1_still_lock_primes"] = locks
out["B1a"] = len(others) >= 2
out["B1b"] = all(L["p_mod9"] == 2 for L in locks)
out["B1c"] = all(L["T"] % 2 == 0 for L in locks)
out["B2_share"] = still_tot / hits_tot; out["B2"] = abs(out["B2_share"] - 1 / 3) <= 0.03
out["B2_counts"] = {"hits": hits_tot, "still": still_tot}

# ---------------- B3 universe U
P50 = primes(7, 50); planes = {p: [Plane(p, r) for r in range(1, p)] for p in P50}
b3 = dict(n2=0, n2_adm2=0, n2_adm2_split=0, n2_ge4=0, n2_ge4_split=0, by_adm={})
def visit(nd):
    T, adm, W, W9 = node(nd)
    if len(W) != 2: return
    b3["n2"] += 1; split = len(W9) > 2; A = len(adm)
    row = b3["by_adm"].setdefault(A, [0, 0]); row[0] += 1; row[1] += split
    if A == 2: b3["n2_adm2"] += 1; b3["n2_adm2_split"] += split
    if A >= 4: b3["n2_ge4"] += 1; b3["n2_ge4_split"] += split
for p in P50:
    for a in planes[p]: visit([a])
for p, q in combinations_with_replacement(P50, 2):
    for i, a in enumerate(planes[p]):
        for j, b in enumerate(planes[q]):
            if p == q and j <= i: continue
            visit([a, b])
b3["by_adm"] = {k: b3["by_adm"][k] for k in sorted(b3["by_adm"])}
out["B3_frac"] = b3["n2_ge4_split"] / max(1, b3["n2_ge4"]); out["B3"] = out["B3_frac"] >= 0.90
out["B3_detail"] = b3

# ---------------- B4 swap-sign types, main loops p < 1000
b4 = dict(loops=0, mixed=0, rows=[])
for p in primes(7, 1000):
    pl, T, h, st = loop_info(p, 1)
    if T % 2: continue
    types = []
    for t, s in h:
        if t >= T // 2: continue
        uu = u_of(p, s)
        if uu == 0: continue
        plus_s = s if uu == 1 else pl.s[t + T // 2]
        types.append(plus_s % 2)
    if len(types) >= 2:
        b4["loops"] += 1; mixed = len(set(types)) == 2; b4["mixed"] += mixed
        b4["rows"].append({"p": p, "pairs": len(types), "type0": types.count(0), "type1": types.count(1)})
out["B4_frac"] = b4["mixed"] / max(1, b4["loops"]); out["B4"] = out["B4_frac"] >= 0.5
out["B4_detail"] = {k: v for k, v in b4.items() if k != "rows"}; out["B4_rows"] = b4["rows"]
json.dump(out, open(os.path.join(HERE, "results_3.json"), "w"), indent=1, default=str)
print("A/B done", json.dumps({k: out[k] for k in ("A1","A2","A3","A4","B1a","B1b","B1c","B2","B2_share","B3","B3_frac","B4","B4_frac")}), flush=True)

# ---------------- C qubit tests
Q = [11, 101, 73, 137, 17]
qpl = {p: [Plane(p, r) for r in range(1, p)] for p in Q}
nodes = [[a] for p in Q for a in qpl[p]]
for p, q in combinations_with_replacement(Q, 2):
    for i, a in enumerate(qpl[p]):
        for j, b in enumerate(qpl[q]):
            if p == q and j <= i: continue
            nodes.append([a, b])
cases = {}
def add(key, sigma, kind, ex):
    c = cases.setdefault(key, {"sigma": sigma, "kind": set(), "ex": ex})
    if c["sigma"] != sigma: c["conflict"] = True
    c["kind"].add(kind)
n_nodes = 0
for nd in nodes:
    T, adm, W, _ = node(nd)
    if T > 16 or not adm: continue
    n_nodes += 1; k = len(nd)
    m2 = max(v2(pl.T) for pl in nd); top = [int(v2(pl.T) == m2) for pl in nd]
    U = {t: [u_of(pl.p, pl.s[t % pl.T]) for pl in nd] for t in adm}
    C = {t: [pl.s[t % pl.T] % 2 for pl in nd] for t in adm}
    ex = [(pl.p, pl.r0) for pl in nd]
    for m in product((0, 1), repeat=k):
        if not any(m): continue
        for c in product((0, 1), repeat=k):
            g = np.zeros(T, dtype=int)
            for t in adm:
                if all(U[t][i] != 0 for i in range(k) if m[i]):
                    v = (-1) ** sum(ci * x for ci, x in zip(c, C[t]))
                    for i in range(k):
                        if m[i]: v *= U[t][i]
                    g[t] = v
            if np.count_nonzero(g) >= 2:
                sigma = (-1) ** (sum(ci * ti for ci, ti in zip(c, top)) + sum(mi * ti for mi, ti in zip(m, top)))
                add(tuple(g), sigma, "swap", ex + [m, c])
        e = np.zeros(T, dtype=int)
        for t in adm:
            if all(U[t][i] == 0 for i in range(k) if m[i]): e[t] = 1
        if np.count_nonzero(e) >= 2: add(tuple(e), 1, "still", ex + [m])
out["C_nodes"] = n_nodes; out["C_unique_circuits"] = len(cases)
out["C_kinds"] = {"swap": sum("swap" in c["kind"] for c in cases.values()), "still": sum("still" in c["kind"] for c in cases.values())}
print("circuits:", len(cases), out["C_kinds"], flush=True)

from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import StatePreparation, QFTGate
from qiskit.quantum_info import Statevector
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime.fake_provider import FakeBrisbane
backend = AerSimulator.from_backend(FakeBrisbane())
def circ(g, measure):
    T = len(g); n = int(math.log2(T)); amp = g / np.linalg.norm(g)
    qc = QuantumCircuit(n, n if measure else 0)
    qc.append(StatePreparation(amp), range(n)); qc.append(QFTGate(n), range(n))
    if measure: qc.measure(range(n), range(n))
    return qc, n
c1_viol, rows = 0, []
for idx, (key, info) in enumerate(cases.items()):
    g = np.array(key, dtype=float); qc, n = circ(g, False)
    probs = Statevector(qc).probabilities(); want = 1 if info["sigma"] == -1 else 0
    p_ok = sum(pr for kk, pr in enumerate(probs) if (kk & 1) == want)
    if abs(p_ok - 1) > 1e-9 or info.get("conflict"): c1_viol += 1
    qm, _ = circ(g, True)
    tq = transpile(qm, backend, optimization_level=1, seed_transpiler=7)
    counts = backend.run(tq, shots=2000, seed_simulator=11).result().get_counts()
    shots = sum(counts.values())
    correct = sum(cn for bits, cn in counts.items() if (int(bits, 2) & 1) == want) / shots
    rows.append({"n": n, "sigma": info["sigma"], "kind": sorted(info["kind"]), "correct": round(correct, 4), "ex": info["ex"]})
    if idx % 200 == 0: print("  circuit", idx, flush=True)
out["C1"] = c1_viol == 0; out["C1_violations"] = c1_viol
sw = [r["correct"] for r in rows if "swap" in r["kind"]]; stl = [r["correct"] for r in rows if "still" in r["kind"]]
out["C2_mean"] = float(np.mean(sw)); out["C2"] = out["C2_mean"] >= 0.85
out["C3_mean"] = float(np.mean(stl)) if stl else None; out["C3"] = bool(stl) and out["C3_mean"] >= 0.85
out["C_by_n"] = {n: {"swap": [len([r for r in rows if r["n"] == n and "swap" in r["kind"]]), float(np.mean([r["correct"] for r in rows if r["n"] == n and "swap" in r["kind"]] or [0]))],
                     "still": [len([r for r in rows if r["n"] == n and "still" in r["kind"]]), float(np.mean([r["correct"] for r in rows if r["n"] == n and "still" in r["kind"]] or [0]))]}
                 for n in sorted({r["n"] for r in rows})}
neg = [r["correct"] for r in rows if "swap" in r["kind"] and r["sigma"] == -1]; pos = [r["correct"] for r in rows if "swap" in r["kind"] and r["sigma"] == 1]
out["C_swap_by_sigma"] = {"minus": [len(neg), float(np.mean(neg)) if neg else None], "plus": [len(pos), float(np.mean(pos)) if pos else None]}
out["C_rows"] = rows
json.dump(out, open(os.path.join(HERE, "results_3.json"), "w"), indent=1, default=str)
print(json.dumps({k: v for k, v in out.items() if k not in ("C_rows", "B4_rows", "B1_still_lock_primes", "B3_detail")}, indent=1, default=str))
print("still-lock primes:", [(L["p"], L["T"], L["hits"], L["full"]) for L in locks])
