"""Round 7 runner: scores N1-N5 of PREDICTIONS_7.md on the fresh primes 83-113. Writes results_7.json."""
import json, os, sys
from math import gcd
from itertools import combinations_with_replacement
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from study import Plane

P = [83, 89, 97, 101, 103, 107, 109, 113]
def plane_arrays(pl):
    s = np.array(pl.s); r = s - pl.p
    d_out = (10 * r) // pl.p                      # digit written going t -> t+1
    d_in = np.roll(d_out, 1)                      # digit just written, arriving at tick t
    S = np.concatenate([[0], np.cumsum(d_out)[:-1]]) % 9   # digit sum written before tick t (periodic mod 9)
    return s, d_in, S

st = dict(nodes=0, n1_viol=0, lock6=0, lock9=0, sh_lock9=0, n2_viol=0, mirror=0, n3_viol=0, n4_viol=0,
          nm_lock9=0, nm_equal=0, nm_opposite=0, max_ticks_nonmirror_lock6=0, max_ticks_nonmirror_lock9=0)
big_examples = []
pls = {p: [Plane(p, r) for r in range(1, p)] for p in P}
arr = {p: [plane_arrays(x) for x in pls[p]] for p in P}
for p, q in combinations_with_replacement(P, 2):
    Ta, Tb = pls[p][0].T, pls[q][0].T; L = Ta * Tb // gcd(Ta, Tb); idx = np.arange(L); ia, ib = idx % Ta, idx % Tb
    sh = Ta % 2 == 0 and Tb % 2 == 0 and (Ta & -Ta) == (Tb & -Tb)
    A = [(s[ia], di[ia], S[ia]) for s, di, S in arr[p]]; B = [(s[ib], di[ib], S[ib]) for s, di, S in arr[q]]
    for i, (sa, da, Sa) in enumerate(A):
        ha = sa % 3 == 0
        for j, (sb, db, Sb) in enumerate(B):
            if p == q and j <= i: continue
            m = ha & (sb % 3 == 0); n = int(m.sum())
            if n < 2: continue
            st["nodes"] += 1
            mirror = p == q and (pls[p][i].r0 + pls[q][j].r0) % p == 0
            xa, xb = sa[m], sb[m]
            c1, c2 = xa % 2, xb % 2
            k1, k2 = (p * (xa // 3)) % 6, (q * (xb // 3)) % 6
            j1, j2 = k1 % 3, k2 % 3
            # 6-lock, by class bits and by digit evenness
            both6 = len(np.unique(c1)) == 2 and len(np.unique(c2)) == 2
            lock6 = both6 and len(np.unique((c1 + c2) % 2)) == 1
            e1, e2 = da[m] % 2, db[m] % 2
            lock6d = len(np.unique(e1)) == 2 and len(np.unique(e2)) == 2 and len(np.unique((e1 + e2) % 2)) == 1
            if lock6 != lock6d: st["n1_viol"] += 1
            # 9-locks, by trits and by digit sums
            ytype = None
            if len(np.unique(j1)) > 1 and len(np.unique(j2)) > 1:
                for y in (1, 2):
                    lk = len(np.unique((j1 + y * j2) % 3)) == 1
                    sgn = 1 if y == 1 else -1
                    lkd = len(np.unique((Sa[m] + sgn * Sb[m]) % 9)) == 1
                    if lk != lkd: st["n1_viol"] += 1
                    if lk:
                        ytype = y
                        if sh:
                            st["sh_lock9"] += 1
                            if (2 + y * 2) % 3 != int((j1[0] + y * j2[0]) % 3): st["n2_viol"] += 1
            st["lock6"] += lock6; st["lock9"] += ytype is not None
            if mirror:
                st["mirror"] += 1
                if not (np.all(c1 != c2) and np.all((j1 + j2) % 3 == 1)): st["n3_viol"] += 1
            else:
                if lock6: st["max_ticks_nonmirror_lock6"] = max(st["max_ticks_nonmirror_lock6"], n)
                if ytype:
                    st["max_ticks_nonmirror_lock9"] = max(st["max_ticks_nonmirror_lock9"], n)
                    st["nm_lock9"] += 1; st["nm_equal"] += ytype == 2; st["nm_opposite"] += ytype == 1
                if (lock6 or ytype) and n > 6:
                    st["n4_viol"] += 1
                    if len(big_examples) < 10: big_examples.append([(p, pls[p][i].r0), (q, pls[q][j].r0), n, "6" if lock6 else "", "9" if ytype else ""])
out = {"stats": st, "N4_counterexamples": big_examples}
out["N1"] = st["n1_viol"] == 0; out["N2"] = st["n2_viol"] == 0; out["N3"] = st["n3_viol"] == 0 and st["mirror"] > 0
out["N4"] = st["n4_viol"] == 0
fe = st["nm_equal"] / max(1, st["nm_lock9"]); fo = st["nm_opposite"] / max(1, st["nm_lock9"])
out["N5_shares"] = {"equal": fe, "opposite": fo}; out["N5"] = fe >= 0.3 and fo >= 0.3
json.dump(out, open(os.path.join(HERE, "results_7.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
