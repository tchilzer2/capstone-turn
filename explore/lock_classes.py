"""EXPLORATORY: classify every 9-lock (round-6 primes) as mirror node / two trit words / other."""
import json, os, sys
from collections import Counter
from itertools import combinations_with_replacement
from math import gcd
import numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
from study import Plane

def classify(P):
    pl = {p: [Plane(p, r) for r in range(1, p)] for p in P}
    c = Counter(); mirror_total = 0; mirror_locked_both = 0
    for p, q in combinations_with_replacement(P, 2):
        A, B = pl[p], pl[q]; Ta, Tb = A[0].T, B[0].T; L = Ta * Tb // gcd(Ta, Tb); idx = np.arange(L)
        SA = [np.array(x.s)[idx % Ta] for x in A]; SB = [np.array(x.s)[idx % Tb] for x in B]
        for i in range(len(A)):
            for j in range(len(B)):
                if p == q and j <= i: continue
                sa, sb = SA[i], SB[j]; m = (sa % 3 == 0) & (sb % 3 == 0)
                if m.sum() < 2: continue
                mirror = p == q and (A[i].r0 + B[j].r0) % p == 0
                k1 = (p * (sa[m] // 3)) % 6; k2 = (q * (sb[m] // 3)) % 6
                tw = set(zip((k1 % 3).tolist(), (k2 % 3).tolist())); cw = set(zip((k1 % 2).tolist(), (k2 % 2).tolist()))
                if mirror:
                    mirror_total += 1
                    mirror_locked_both += all(a != b for a, b in cw) and all((a + b) % 3 == 1 for a, b in tw)
                ja, jb = {x for x, _ in tw}, {y for _, y in tw}
                if len(ja) < 2 or len(jb) < 2: continue
                if not any(len({(x + y * z) % 3 for x, z in tw}) == 1 for y in (1, 2)): continue
                kind = "mirror" if mirror else ("two trit words" if len(tw) == 2 else "OTHER")
                c[(kind, len(tw))] += 1
    return {"locks by kind": {str(k): v for k, v in sorted(c.items())}, "mirror nodes": mirror_total,
            "mirror nodes locked at 6 and 9 on every tick": mirror_locked_both}

if __name__ == "__main__":
    P = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [53, 59, 61, 67, 71, 73, 79]
    out = classify(P); print(json.dumps(out, indent=1))
