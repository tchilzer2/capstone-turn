"""Family Multiplier (Sector) Law check + full lock census.
For planes (p, r0) and (p, c*r0) of one prime, at every tick r' = c*r - k*p with k = floor(c*r/p), so
    s' = c*s - (c + k - 1)*p,
and (given plane A speaks) plane B speaks  <=>  k = 1 - c (mod 3).   c = signed least residue of r0'/r0 mod p.
Usage: python explore/sector_law.py 53,59,61   (writes nothing; prints JSON)"""
import json, os, sys
from collections import Counter
from itertools import combinations_with_replacement
from math import gcd
import numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
from study import Plane

def signed(x, p): x %= p; return x if x <= p // 2 else x - p
def census(P):
    pls = {p: [Plane(p, r) for r in range(1, p)] for p in P}
    st = Counter(); rich = Counter(); kinds = Counter()
    for p, q in combinations_with_replacement(P, 2):
        A, B = pls[p], pls[q]; Ta, Tb = A[0].T, B[0].T; L = Ta * Tb // gcd(Ta, Tb); idx = np.arange(L)
        SA = [np.array(x.s)[idx % Ta] for x in A]; SB = [np.array(x.s)[idx % Tb] for x in B]
        for i in range(len(A)):
            for j in range(len(B)):
                if p == q and j <= i: continue
                sa, sb = SA[i], SB[j]; m = (sa % 3 == 0) & (sb % 3 == 0); n = int(m.sum())
                tag = "different primes"
                if p == q:
                    c = signed(B[j].r0 * pow(A[i].r0, -1, p), p); ci = signed(pow(c, -1, p), p)
                    r = sa - p; k = (c * r) // p
                    if np.any(sb != c * sa - (c + k - 1) * p): st["sector identity viol"] += 1
                    pred = (sa % 3 == 0) & ((k - (1 - c)) % 3 == 0)
                    if np.any(pred != m): st["sector speaking viol"] += 1
                    small = {c, ci} & {-1, 3, -3, 5, -5}
                    if {c, ci} & {2, -2}:
                        st["x2 pairs"] += 1; st["x2 pairs that ever speak together"] += n > 0
                    tag = "same prime, x%+d" % sorted(small, key=abs)[0] if small else "same prime, other ratio"
                if n < 2: continue
                x, y = sa[m], sb[m]
                c1, c2 = x % 2, y % 2; j1, j2 = (p * (x // 3)) % 3, (q * (y // 3)) % 3
                cw = set(zip(c1.tolist(), c2.tolist())); tw = set(zip(j1.tolist(), j2.tolist()))
                l6 = len(set(c1.tolist())) == 2 and len(set(c2.tolist())) == 2 and len({(a + b) % 2 for a, b in cw}) == 1
                l9 = None
                if len(set(j1.tolist())) > 1 and len(set(j2.tolist())) > 1:
                    for yy in (1, 2):
                        if len({(a + yy * b) % 3 for a, b in tw}) == 1: l9 = "opposite" if yy == 1 else "equal"
                if tag.startswith("same prime, x"):
                    kinds[(tag, "6-lock" if l6 else ("6 free" if len(set(c1.tolist())) == 2 and len(set(c2.tolist())) == 2 else "6 n/a"),
                           l9 or ("9 free" if len(set(j1.tolist())) > 1 and len(set(j2.tolist())) > 1 else "9 n/a: trit fixed %s" % sorted({a for a in j2.tolist()} if len(set(j2.tolist())) == 1 else {a for a in j1.tolist()})))] += 1
                if l6: st["6-locks"] += 1; st["6-locks with != 2 words (must be 0)"] += len(cw) != 2
                if l9:
                    st["9-locks"] += 1
                    rich[(tag, len(tw))] += 1
                if (l6 or l9) and n > 6: st["long locks (>6 ticks) " + tag] += 1
    return {"stats": dict(st), "9-locks by (kind, trit words)": {str(k): v for k, v in sorted(rich.items())},
            "single-sector pairs (n>=2)": {str(k): v for k, v in sorted(kinds.items())}}

if __name__ == "__main__":
    P = [int(v) for v in sys.argv[1].split(",")]
    print(json.dumps(census(P), indent=1))
