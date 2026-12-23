"""Round 6 runner: scores K1-K5 of PREDICTIONS_6.md on the fresh primes 53-79. Writes results_6.json."""
import json, os, sys
from math import gcd
from itertools import combinations_with_replacement
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from study import Plane, SH, node
def Kp(p, s): return (p * (s // 3)) % 6
P = [53, 59, 61, 67, 71, 73, 79]
pl = {p: [Plane(p, r) for r in range(1, p)] for p in P}
st = dict(nodes=0, two_state=0, two_state_both=0, lock2=0, k1_viol=0, lock3=0, k2_viol=0,
          split=0, k4_viol=0, sh_two=0, k5_cls_viol=0, sh_split=0, sh_split_closed=0)
for p, q in combinations_with_replacement(P, 2):
    for i, a in enumerate(pl[p]):
        for j, b in enumerate(pl[q]):
            if p == q and j <= i: continue
            T, adm, W, _ = node([a, b])
            if len(adm) < 2: continue
            st["nodes"] += 1
            J = {(Kp(a.p, a.s[t % a.T]), Kp(b.p, b.s[t % b.T])) for t in adm}
            c1 = {k1 % 2 for k1, _ in J}; c2 = {k2 % 2 for _, k2 in J}
            j1 = {k1 % 3 for k1, _ in J}; j2 = {k2 % 3 for _, k2 in J}
            lock2 = len(c1) == 2 and len(c2) == 2 and len({(x + y) % 2 for x, y in J}) == 1
            lock3 = len(j1) > 1 and len(j2) > 1 and any(len({(x + yy * y) % 3 for x, y in J}) == 1 for yy in (1, 2))
            two = len(W) == 2; both = two and len(c1) == 2 and len(c2) == 2
            st["two_state"] += two; st["two_state_both"] += both; st["lock2"] += lock2; st["lock3"] += lock3
            if lock2 != both: st["k1_viol"] += 1
            if lock3 and not two: st["k2_viol"] += 1
            if two and len(J) > 2: st["split"] += 1
            if gcd(a.T, b.T) == 1 and (lock2 or lock3): st["k4_viol"] += 1
            if two and SH([a, b]):
                st["sh_two"] += 1
                w = sorted(W)
                if not (w[0][0] != w[1][0] and w[0][1] != w[1][1]): st["k5_cls_viol"] += 1
                if len(J) > 2:
                    st["sh_split"] += 1
                    closed = all(((1 - x) % 6, (1 - y) % 6) in J for x, y in J)
                    st["sh_split_closed"] += closed
out = {"stats": st}
out["K1"] = st["k1_viol"] == 0
out["K2"] = st["k2_viol"] == 0
out["K3_frac"] = st["split"] / max(1, st["two_state"]); out["K3"] = out["K3_frac"] >= 0.60
out["K4"] = st["k4_viol"] == 0
out["K5_closed_frac"] = st["sh_split_closed"] / max(1, st["sh_split"])
out["K5"] = st["k5_cls_viol"] == 0 and out["K5_closed_frac"] >= 0.90
json.dump(out, open(os.path.join(HERE, "results_6.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
