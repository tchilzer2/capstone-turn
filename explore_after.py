"""EXPLORATORY (written AFTER the pre-registered run): checks the sharper pairing law the run suggested.
E1: N is even whenever at least one plane has an even period; odd N needs ALL planes odd-period.
E2: the shift T/2 flips exactly the planes of maximal 2-adic valuation and fixes the others.
E3: B5 cause: share of family nodes where 11 is in a silent loop; two-state rate when 11 speaks."""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from study import Plane, primes, node, v2
from itertools import combinations_with_replacement
P = primes(7, 50); planes = {p: [Plane(p, r) for r in range(1, p)] for p in P}
e = dict(nodes=0, any_even=0, any_even_oddN=0, all_odd=0, all_odd_oddN=0, all_odd_pos=0, e2_checked=0, e2_viol=0)
def visit(nd):
    T, adm, W, _ = node(nd); N = len(W); e["nodes"] += 1
    if any(pl.T % 2 == 0 for pl in nd):
        e["any_even"] += 1; e["any_even_oddN"] += N % 2
        m = max(v2(pl.T) for pl in nd)
        for t in adm:
            u = (t + T // 2) % T; e["e2_checked"] += 1
            for pl in nd:
                flipped = pl.s[t % pl.T] % 2 != pl.s[u % pl.T] % 2
                hit_u = pl.s[u % pl.T] % 3 == 0
                if flipped != (v2(pl.T) == m) or not hit_u: e["e2_viol"] += 1
    else:
        e["all_odd"] += 1; e["all_odd_pos"] += N >= 1; e["all_odd_oddN"] += N % 2
for p in P:
    for a in planes[p]: visit([a])
for p, q in combinations_with_replacement(P, 2):
    for i, a in enumerate(planes[p]):
        for j, b in enumerate(planes[q]):
            if p == q and j <= i: continue
            visit([a, b])
loops11 = {}
for r in range(1, 11):
    key = tuple(sorted({r, r * 10 % 11})); loops11[key] = sum(1 for s in Plane(11, r).s if s % 3 == 0)
sub13 = {1, 10, 9, 12, 3, 4}; speak = two = 0
for a in planes[7]:
    for r11 in range(1, 11):
        b = Plane(11, r11)
        if not any(s % 3 == 0 for s in b.s): continue
        for r13 in range(1, 13):
            if r13 in sub13: continue
            speak += 1; two += len(node([a, b, Plane(13, r13)])[2]) == 2
e["loops_of_11_hits"] = {str(k): v for k, v in loops11.items()}
e["family_11_speaks_nodes"] = speak; e["family_11_speaks_two_state"] = two
print(json.dumps(e, indent=1)); json.dump(e, open("explore_after.json", "w"), indent=1)
