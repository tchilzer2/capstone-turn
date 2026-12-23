"""EXPLORATORY (after round 7): for every non-mirror lock with > 6 shared ticks, the start ratio c = r0'/r0 mod p,
written as the smallest signed integer among c and 1/c (so 'x3' covers c = 3 or c = 1/3)."""
import json, os, sys
from collections import Counter
from itertools import combinations_with_replacement
from math import gcd
import numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
from study import Plane
P = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [83, 89, 97, 101, 103, 107, 109, 113]
def signed(x, p): return x if x <= p // 2 else x - p
c = Counter(); still = Counter()
for p, q in combinations_with_replacement(P, 2):
    A = [Plane(p, r) for r in range(1, p)]; B = [Plane(q, r) for r in range(1, q)]
    Ta, Tb = A[0].T, B[0].T; L = Ta * Tb // gcd(Ta, Tb); idx = np.arange(L)
    for i in range(len(A)):
        sa = np.array(A[i].s)[idx % Ta]
        for j in range(len(B)):
            if p == q and j <= i: continue
            sb = np.array(B[j].s)[idx % Tb]; m = (sa % 3 == 0) & (sb % 3 == 0); n = int(m.sum())
            if n <= 6: continue
            if p == q and (A[i].r0 + B[j].r0) % p == 0: continue
            xa, xb = sa[m], sb[m]
            c1, c2 = xa % 2, xb % 2; j1, j2 = (p * (xa // 3)) % 3, (q * (xb // 3)) % 3
            l6 = len(set(c1.tolist())) == 2 and len(set(c2.tolist())) == 2 and len(set(((c1 + c2) % 2).tolist())) == 1
            l9 = len(set(j1.tolist())) > 1 and len(set(j2.tolist())) > 1 and any(len(set(((j1 + y * j2) % 3).tolist())) == 1 for y in (1, 2))
            if not (l6 or l9): continue
            if p != q: c[("different primes", p, q, "6" if l6 else "", "9" if l9 else "")] += 1; continue
            ratio = B[j].r0 * pow(A[i].r0, -1, p) % p
            cand = min((signed(ratio, p), signed(pow(ratio, -1, p), p)), key=abs)
            c[("x%d" % cand, "6" if l6 else "", "9" if l9 else "")] += 1
            still[("plane A at still point" if len(set(j1.tolist())) == 1 and j1[0] == 2 else "", "plane B at still point" if len(set(j2.tolist())) == 1 and j2[0] == 2 else "")] += 1
print(json.dumps({"big non-mirror locks by start ratio": {str(k): v for k, v in sorted(c.items(), key=lambda x: -x[1])},
                  "still-point pattern": {str(k): v for k, v in still.items()}}, indent=1))
