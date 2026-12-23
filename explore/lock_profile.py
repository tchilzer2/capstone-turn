"""EXPLORATORY: profile genuine class-bit locks (two-plane nodes, primes 7-47, >= 4 joined words)."""
import json, os, sys
from math import gcd
from collections import Counter
from itertools import combinations_with_replacement
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from study import Plane, SH, node, primes
def Kp(p, s): return (p * (s // 3)) % 6
P = primes(7, 50); pl = {p: [Plane(p, r) for r in range(1, p)] for p in P}
lock_pairs, all_pairs, feat_lock, feat_all = Counter(), Counter(), Counter(), Counter()
ex = []
for p, q in combinations_with_replacement(P, 2):
    for i, a in enumerate(pl[p]):
        for j, b in enumerate(pl[q]):
            if p == q and j <= i: continue
            T, adm, _, _ = node([a, b])
            W = {(Kp(a.p, a.s[t % a.T]), Kp(b.p, b.s[t % b.T])) for t in adm}
            if len(W) < 4: continue
            c1 = {k1 % 2 for k1, _ in W}; c2 = {k2 % 2 for _, k2 in W}
            lock = len({(k1 + k2) % 2 for k1, k2 in W}) == 1 and len(c1) == 2 and len(c2) == 2
            g = gcd(a.T, b.T)
            f = (f"g={g}", f"ticks={len(adm)}", "SH" if SH([a, b]) else "noSH")
            all_pairs[(p, q)] += 1; feat_all[f] += 1
            if lock:
                lock_pairs[(p, q)] += 1; feat_lock[f] += 1
                if len(ex) < 12:
                    ex.append({"a": (a.p, a.r0), "b": (b.p, b.r0), "T": (a.T, b.T), "adm": adm,
                               "cls_a": [a.s[t % a.T] % 2 for t in adm], "cls_b": [b.s[t % b.T] % 2 for t in adm]})
print("lock share by prime pair:", {f"{k}": f"{lock_pairs[k]}/{all_pairs[k]}" for k in all_pairs if lock_pairs[k]})
print("lock share by feature:", {str(k): f"{feat_lock[k]}/{feat_all[k]}" for k in sorted(feat_all, key=str) if feat_lock[k]})
print("features never locking (top):", sorted(((str(k), feat_all[k]) for k in feat_all if not feat_lock[k]), key=lambda x: -x[1])[:12])
for e in ex[:6]: print(e)
