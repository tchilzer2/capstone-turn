"""EXPLORATORY (2026-12-23, before round 7): profile the 9-level's own locks on the round-6 primes (53-79).
Hand-derived before this profile (checked in explore/independent_check.py):
  - between two shared speaking ticks, trit change = -(digits written in between)/3 (mod 3), so
    a 9-lock  j1 + y*j2 = c  is the same as  'the two loops write digit sums in step' (y=1: opposite, y=2: equal, mod 9);
  - under the shared half-turn every 9-lock line passes through the double still point (2,2), so a locked node's trit
    words lie in {(2,2),(0,0),(1,1)} ('equal') or {(2,2),(0,1),(1,0)} ('opposite')."""
import json, os, sys
from collections import Counter
from itertools import combinations_with_replacement
from math import gcd
import numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
from study import Plane

def arrays(pl):
    s = np.array(pl.s); hit = s % 3 == 0
    K = (pl.p * (s // 3)) % 6
    return hit, K

def scan(P):
    pl = {p: [Plane(p, r) for r in range(1, p)] for p in P}
    ar = {p: [arrays(x) for x in pl[p]] for p in P}
    rows = []
    for p, q in combinations_with_replacement(P, 2):
        Ta, Tb = pl[p][0].T, pl[q][0].T; L = Ta * Tb // gcd(Ta, Tb); idx = np.arange(L)
        ia, ib = idx % Ta, idx % Tb
        sh = Ta % 2 == 0 and Tb % 2 == 0 and (Ta & -Ta) == (Tb & -Tb)
        for i, (ha, Ka) in enumerate(ar[p]):
            HA, KA = ha[ia], Ka[ia]
            for j, (hb, Kb) in enumerate(ar[q]):
                if p == q and j <= i: continue
                m = HA & hb[ib]
                n = int(m.sum())
                if n < 2: continue
                k1, k2 = KA[m], Kb[ib][m]
                cw = set(zip((k1 % 2).tolist(), (k2 % 2).tolist()))
                tw = set(zip((k1 % 3).tolist(), (k2 % 3).tolist()))
                ja, jb = {x for x, _ in tw}, {y for _, y in tw}
                lock3 = None
                if len(ja) > 1 and len(jb) > 1:
                    for y in (1, 2):
                        if len({(x + y * z) % 3 for x, z in tw}) == 1: lock3 = "opposite" if y == 1 else "equal"
                rows.append((p, q, n, len(cw), len(tw), sh, lock3, len(set(zip(k1.tolist(), k2.tolist())))))
    return rows

if __name__ == "__main__":
    rows = scan([53, 59, 61, 67, 71, 73, 79])
    locks = [r for r in rows if r[6]]
    own = [r for r in locks if r[3] != 2]   # outside two-state nodes
    def dist(rs, k): return dict(sorted(Counter(r[k] for r in rs).items()))
    out = {"nodes": len(rows), "trit_locks": len(locks), "own_locks": len(own),
           "own: admissible ticks": dist(own, 2), "all nodes: admissible ticks (first 15)": dict(list(dist(rows, 2).items())[:15]),
           "own: class words": dist(own, 3), "own: trit words": dist(own, 4), "own: SH": dist(own, 5), "own: type": dist(own, 6),
           "all locks: type": dist(locks, 6), "own: same prime": sum(r[0] == r[1] for r in own),
           "lock rate by ticks": {n: f"{sum(1 for r in rows if r[2] == n and r[6])}/{sum(1 for r in rows if r[2] == n)}" for n in sorted({r[2] for r in rows})[:14]}}
    print(json.dumps(out, indent=1, default=str))
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "trit_lock_profile.json"), "w"), indent=1, default=str)
