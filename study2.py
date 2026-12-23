"""Round 2 runner: scores S1-S3 of PREDICTIONS_2.md. Writes results_2.json."""
import json, os, sys, math
from itertools import combinations_with_replacement, product
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from study import Plane, primes, order10, node, SH, v2

out = {}
# ---------------- S1 loop map
P = [p for p in primes(7, 10000)]
byT, s1a_viol, main_silent, family_map = {}, 0, [], {}
for p in P:
    T = order10(p); seen = set(); loops = []
    for r0 in range(1, p):
        if r0 in seen: continue
        loop, x = [], r0
        for _ in range(T): loop.append(x); seen.add(x); x = x * 10 % p
        hits = sum(1 for r in loop if (p + r) % 3 == 0)
        if T % 2 == 0 and hits % 2: s1a_viol += 1
        kind = "silent" if hits == 0 else ("full" if hits == T else "partial")
        loops.append((min(loop), hits, kind))
        d = byT.setdefault(T, [0, 0]); d[0] += 1; d[1] += (hits == 0)
        if 1 in loop and hits == 0: main_silent.append(p)
    if p < 200: family_map[p] = {"T": T, "loops": len(loops), "silent": sum(k == "silent" for _, _, k in loops),
                                 "full": sum(k == "full" for _, _, k in loops), "partial": sum(k == "partial" for _, _, k in loops),
                                 "main_loop": next(k for m, _, k in loops if m == 1)}
s1b_rows, s1b_ok = [], True
for T in sorted(byT):
    n, s = byT[T]
    if n < 20: continue
    model = (2 / 3) ** (T / 2 if T % 2 == 0 else T); obs = s / n
    ok = abs(obs - model) <= 0.10; s1b_ok &= ok
    s1b_rows.append({"T": T, "loops": n, "silent_obs": round(obs, 4), "model": round(model, 4), "ok": ok})
out["S1a"] = s1a_viol == 0; out["S1a_violations"] = s1a_viol
out["S1b"] = s1b_ok; out["S1b_rows"] = s1b_rows
out["S1c"] = any(p != 13 for p in main_silent); out["main_loop_silent_primes"] = main_silent
out["family_map_under_200"] = family_map

# ---------------- S2 trit readout
fixed = lambda p: 2 if p % 3 == 1 else 1
P50 = primes(7, 50); planes = {p: [Plane(p, r) for r in range(1, p)] for p in P50}
s2 = dict(sh_pos=0, sh_trit_odd=0, a_viol=0)
def visit(nd):
    if not SH(nd): return
    T, adm, W, _ = node(nd)
    if not adm: return
    tw = {tuple((pl.s[t % pl.T] % 9) // 3 for pl in nd) for t in adm}
    allfix = tuple(fixed(pl.p) for pl in nd)
    s2["sh_pos"] += 1
    if len(tw) % 2: s2["sh_trit_odd"] += 1
    if (len(tw) % 2 == 1) != (allfix in tw): s2["a_viol"] += 1
for p in P50:
    for a in planes[p]: visit([a])
for p, q in combinations_with_replacement(P50, 2):
    for i, a in enumerate(planes[p]):
        for j, b in enumerate(planes[q]):
            if p == q and j <= i: continue
            visit([a, b])
hits = onfix = 0
for p in P50:
    for pl in planes[p]:
        for s in pl.s:
            if s % 3 == 0: hits += 1; onfix += ((s % 9) // 3 == fixed(p))
out["S2a"] = s2["a_viol"] == 0
out["S2b_frac"] = s2["sh_trit_odd"] / max(1, s2["sh_pos"]); out["S2b"] = out["S2b_frac"] >= 0.20
out["S2c_frac"] = onfix / hits; out["S2c"] = 0.25 <= out["S2c_frac"] <= 0.42
out["S2_detail"] = s2

# ---------------- S3 qubit sign test
Q = [11, 101, 73, 137, 17]
qpl = {p: [Plane(p, r) for r in range(1, p)] for p in Q}
cases = {}   # unique amplitude vector -> list of (node, mask, sigma)
n_nodes = 0
for p, q in combinations_with_replacement(Q, 2):
    for i, a in enumerate(qpl[p]):
        for j, b in enumerate(qpl[q]):
            if p == q and j <= i: continue
            nd = [a, b]; T, adm, W, _ = node(nd)
            if T > 16 or len(adm) < 2: continue
            n_nodes += 1
            m = max(v2(pl.T) for pl in nd); top = [int(v2(pl.T) == m) for pl in nd]
            for c in [(1, 0), (0, 1), (1, 1)]:
                g = np.zeros(T)
                for t in adm: g[t] = (-1) ** sum(ci * (pl.s[t % pl.T] % 2) for ci, pl in zip(c, nd))
                sigma = (-1) ** sum(ci * ti for ci, ti in zip(c, top))
                key = tuple(g.astype(int))
                cases.setdefault(key, {"sigma": sigma, "examples": []})
                if cases[key]["sigma"] != sigma: cases[key]["conflict"] = True
                if len(cases[key]["examples"]) < 2: cases[key]["examples"].append([(a.p, a.r0), (b.p, b.r0), c])
out["S3_nodes"] = n_nodes; out["S3_unique_circuits"] = len(cases)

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
s3a_viol, rows = 0, []
for key, info in cases.items():
    g = np.array(key, dtype=float); qc, n = circ(g, False)
    probs = Statevector(qc).probabilities()
    want = 1 if info["sigma"] == -1 else 0
    p_lsb = sum(pr for k, pr in enumerate(probs) if (k & 1) == want)
    if abs(p_lsb - 1) > 1e-9 or info.get("conflict"): s3a_viol += 1
    qm, _ = circ(g, True)
    tq = transpile(qm, backend, optimization_level=1, seed_transpiler=7)
    counts = backend.run(tq, shots=2000, seed_simulator=11).result().get_counts()
    shots = sum(counts.values())
    noisy = np.zeros(2 ** n)
    for bits, c in counts.items(): noisy[int(bits, 2)] += c / shots
    correct = sum(pr for k, pr in enumerate(noisy) if (k & 1) == want)
    tvs = []
    for b in range(n):
        pi = sum(pr for k, pr in enumerate(probs) if (k >> b) & 1); pn = sum(pr for k, pr in enumerate(noisy) if (k >> b) & 1)
        tvs.append(abs(pi - pn))
    lsb_best = all(tvs[0] < tvs[b] for b in range(1, n)) if n > 1 else True
    rows.append({"n": n, "sigma": info["sigma"], "correct": round(correct, 4), "tv_bits": [round(x, 4) for x in tvs],
                 "lsb_best": lsb_best, "two_qubit_gates": sum(v for k, v in tq.count_ops().items() if k in ("ecr", "cx", "cz")),
                 "example": info["examples"][0]})
out["S3a"] = s3a_viol == 0; out["S3a_violations"] = s3a_viol
acc = [r["correct"] for r in rows]; out["S3b_mean"] = float(np.mean(acc)); out["S3b"] = out["S3b_mean"] >= 0.85
neg = [r["correct"] for r in rows if r["sigma"] == -1]; pos = [r["correct"] for r in rows if r["sigma"] == 1]
out["S3c_means"] = {"sigma_minus": float(np.mean(neg)) if neg else None, "sigma_plus": float(np.mean(pos)) if pos else None,
                    "n_minus": len(neg), "n_plus": len(pos)}
out["S3c"] = bool(neg and pos and abs(np.mean(neg) - np.mean(pos)) < 0.05)
multi = [r for r in rows if r["n"] > 1]
out["S3d_frac"] = sum(r["lsb_best"] for r in multi) / max(1, len(multi)); out["S3d"] = out["S3d_frac"] >= 0.80
out["S3_by_n"] = {n: {"circuits": sum(r["n"] == n for r in rows), "mean_correct": float(np.mean([r["correct"] for r in rows if r["n"] == n]))}
                  for n in sorted({r["n"] for r in rows})}
out["S3_rows"] = rows
json.dump(out, open(os.path.join(HERE, "results_2.json"), "w"), indent=1, default=str)
print(json.dumps({k: v for k, v in out.items() if k not in ("S3_rows", "family_map_under_200", "S1b_rows")}, indent=1, default=str))
print(json.dumps(out["S1b_rows"]))
