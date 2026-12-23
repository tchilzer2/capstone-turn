"""EXPLORATORY (after round 5): split 'rules' into one-plane constants (a or b = 0) and genuine two-plane rules (a, b both nonzero)."""
import json, os, sys
from math import gcd
from itertools import combinations_with_replacement
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from study import Plane, SH, node, primes
def Kp(p, s): return (p * (s // 3)) % 6
P = primes(7, 50); pl = {p: [Plane(p, r) for r in range(1, p)] for p in P}
st = dict(nodes4=0, coprime4=0, coprime_indep_fail=0, coprime_genuine=0, genuine=0, genuine2=0, genuine3=0,
          genuine2_bad_period=0, genuine3_bad_period=0, sh4=0, sh4_genuine=0, genuine2_sh=0, genuine2_rule_c={})
for p, q in combinations_with_replacement(P, 2):
    for i, a in enumerate(pl[p]):
        for j, b in enumerate(pl[q]):
            if p == q and j <= i: continue
            T, adm, _, _ = node([a, b])
            W = {(Kp(a.p, a.s[t % a.T]), Kp(b.p, b.s[t % b.T])) for t in adm}
            if len(W) < 4: continue
            st["nodes4"] += 1
            g2 = len({(k1 + k2) % 2 for k1, k2 in W}) == 1
            g3 = any(len({(k1 + y * k2) % 3 for k1, k2 in W}) == 1 for y in (1, 2))
            # a genuine rule must not follow from one-plane constants
            A2 = len({k1 % 2 for k1, _ in W}) == 1; B2 = len({k2 % 2 for _, k2 in W}) == 1
            A3 = len({k1 % 3 for k1, _ in W}) == 1; B3 = len({k2 % 3 for _, k2 in W}) == 1
            g2 = g2 and not (A2 or B2); g3 = g3 and not (A3 or B3)
            sh = SH([a, b])
            if gcd(a.T, b.T) == 1:
                st["coprime4"] += 1
                A = {k1 for k1, _ in W}; B = {k2 for _, k2 in W}
                st["coprime_indep_fail"] += len(W) != len(A) * len(B)
                st["coprime_genuine"] += g2 or g3
            if g2 or g3: st["genuine"] += 1
            if g2:
                st["genuine2"] += 1; st["genuine2_bad_period"] += not (a.T % 2 == 0 and b.T % 2 == 0); st["genuine2_sh"] += sh
            if g3:
                st["genuine3"] += 1; st["genuine3_bad_period"] += not (a.T % 3 == 0 and b.T % 3 == 0)
            if sh: st["sh4"] += 1; st["sh4_genuine"] += g2 or g3
print(json.dumps(st, indent=1)); json.dump(st, open(os.path.join(os.path.dirname(__file__), "selection_split.json"), "w"), indent=1)
