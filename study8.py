"""Round 8 runner: scores M1-M5 of PREDICTIONS_8.md on the fresh primes 127-157. Writes results_8.json."""
import json, os, sys
from collections import Counter
from itertools import combinations_with_replacement
from math import gcd
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from study import Plane

P = [127, 131, 139, 149, 151, 157]
FAMILY = {-1, 3, -3, 5, -5}
def signed(x, p): x %= p; return x if x <= p // 2 else x - p
def expect_ok(c, KA, KB):
    """KB is the joined clock of the xc partner of the plane with joined clock KA (single-sector table)."""
    if c == -1: return np.all(KB == (1 - KA) % 6)
    if c == 5:  return np.all(KB == (4 - KA) % 6)
    if c == -5: return np.all(KB == (KA + 3) % 6)
    if c == 3:  return np.all(np.isin(KB, [2, 5]) & ((KB % 2) != (KA % 2)))
    if c == -3: return np.all(np.isin(KB, [2, 5]) & ((KB % 2) == (KA % 2)))

st = Counter(); ex = {"M1": [], "M2": [], "M3": [], "M4": [], "M5": []}
census = Counter()
pls = {p: [Plane(p, r) for r in range(1, p)] for p in P}
for p, q in combinations_with_replacement(P, 2):
    A, B = pls[p], pls[q]; Ta, Tb = A[0].T, B[0].T; L = Ta * Tb // gcd(Ta, Tb); idx = np.arange(L)
    SA = [np.array(x.s)[idx % Ta] for x in A]; SB = [np.array(x.s)[idx % Tb] for x in B]
    for i in range(len(A)):
        sa = SA[i]; ha = sa % 3 == 0
        for j in range(len(B)):
            if p == q and j <= i: continue
            sb = SB[j]; m = ha & (sb % 3 == 0); n = int(m.sum())
            fam = None
            if p == q:
                c = signed(B[j].r0 * pow(A[i].r0, -1, p), p); ci = signed(pow(c, -1, p), p)
                r = sa - p; k = (c * r) // p
                st["M1 pairs"] += 1
                bad = np.any(sb != c * sa - (c + k - 1) * p) or np.any(m != (ha & ((k - (1 - c)) % 3 == 0)))
                if bad:
                    st["M1 viol"] += 1
                    if len(ex["M1"]) < 5: ex["M1"].append([p, A[i].r0, B[j].r0])
                if {c, ci} & {2, -2}:
                    st["M2 pairs"] += 1
                    if n > 0:
                        st["M2 viol"] += 1
                        if len(ex["M2"]) < 5: ex["M2"].append([p, A[i].r0, B[j].r0, n])
                fam = {c, ci} & FAMILY
                if fam and n > 0:
                    KA = (p * (sa[m] // 3)) % 6; KB = (p * (sb[m] // 3)) % 6
                    st["M3 pairs"] += 1; st["M3 ticks"] += n
                    ok = True
                    if c in FAMILY: ok &= bool(expect_ok(c, KA, KB))
                    if ci in FAMILY: ok &= bool(expect_ok(ci, KB, KA))
                    if not ok:
                        st["M3 viol"] += 1
                        if len(ex["M3"]) < 5: ex["M3"].append([p, A[i].r0, B[j].r0, c, ci])
            if n < 2: continue
            st["nodes"] += 1
            x, y = sa[m], sb[m]
            c1, c2 = x % 2, y % 2; j1, j2 = (p * (x // 3)) % 3, (q * (y // 3)) % 3
            v1, v2 = c1.min() != c1.max(), c2.min() != c2.max()
            l6 = bool(v1 and v2 and np.all((c1 ^ c2) == (c1[0] ^ c2[0])))
            l9 = False
            if j1.min() != j1.max() and j2.min() != j2.max():
                for yy in (1, 2):
                    z = (j1 + yy * j2) % 3
                    if np.all(z == z[0]): l9 = True
            nw9 = len(np.unique(j1 * 3 + j2))
            kind = "different primes" if p != q else ("family x%+d" % sorted(fam, key=abs)[0] if fam else "same prime, other")
            if l6: census[("6-lock", kind)] += 1
            if l9: census[("9-lock", kind, "%d words" % nw9)] += 1
            if p != q and l9:
                st["M4 different-prime 9-locks"] += 1
                if nw9 != 2:
                    st["M4 viol"] += 1
                    if len(ex["M4"]) < 5: ex["M4"].append([(p, A[i].r0), (q, B[j].r0), n, nw9])
            if (l6 or l9) and n > 6:
                st["M5 long locks"] += 1
                if not fam:
                    st["M5 viol"] += 1
                    if len(ex["M5"]) < 5: ex["M5"].append([(p, A[i].r0), (q, B[j].r0), n, "6" if l6 else "", "9" if l9 else ""])
out = {"stats": dict(st), "census": {str(k): v for k, v in sorted(census.items())}, "examples": ex}
for t in ("M1", "M2", "M3", "M4", "M5"): out[t] = st[t + " viol"] == 0
json.dump(out, open(os.path.join(HERE, "results_8.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
