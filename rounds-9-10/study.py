"""Family Phase Study runner. Scores A1-A4 and B1-B5 of PREDICTIONS.md.
Usage: python study.py   (writes results.json next to this file)"""
import json, os
from math import gcd
from itertools import combinations_with_replacement

def primes(lo, hi):
    return [p for p in range(lo, hi) if p > 1 and all(p % d for d in range(2, int(p**0.5) + 1))]

def order10(p):
    k, x = 1, 10 % p
    while x != 1:
        x = x * 10 % p; k += 1
    return k

def v2(n):
    c = 0
    while n % 2 == 0: n //= 2; c += 1
    return c

def lcm(a, b): return a * b // gcd(a, b)

class Plane:
    __slots__ = ("p", "r0", "T", "s")
    def __init__(self, p, r0):
        self.p, self.r0, self.T = p, r0, order10(p)
        r, self.s = r0 % p, []
        for _ in range(self.T):
            self.s.append(p + r); r = r * 10 % p

def SH(planes):
    vs = {v2(pl.T) for pl in planes}
    return all(pl.T % 2 == 0 for pl in planes) and len(vs) == 1

def node(planes):
    T = 1
    for pl in planes: T = lcm(T, pl.T)
    adm = [t for t in range(T) if all(pl.s[t % pl.T] % 3 == 0 for pl in planes)]
    words = {tuple(pl.s[t % pl.T] % 2 for pl in planes) for t in adm}
    words9 = {tuple((pl.s[t % pl.T] % 2, (pl.s[t % pl.T] % 9) // 3) for pl in planes) for t in adm}
    return T, adm, words, words9

def main():
    out = {}
    # ---- A4 family hand results
    a4 = {}
    sub = set(); x = 1
    while True:
        sub.add(x); x = x * 10 % 13
        if x == 1: break
    a4["13_coset10_hits"] = sorted({sum(1 for s in Plane(13, r).s if s % 3 == 0) for r in sub})
    a4["13_other_hits"] = sorted({sum(1 for s in Plane(13, r).s if s % 3 == 0) for r in range(1, 13) if r not in sub})
    a4["11_hits_per_period"] = sorted({sum(1 for s in Plane(11, r).s if s % 3 == 0) for r in range(1, 11)})
    a4["11_class_alternates"] = all(Plane(11, r).s[0] % 2 != Plane(11, r).s[1] % 2 for r in range(1, 11))
    a4["7_hits"] = sorted({sum(1 for s in Plane(7, r).s if s % 3 == 0) for r in range(1, 7)})
    a4["pass"] = (a4["13_coset10_hits"] == [0] and a4["13_other_hits"] == [4] and a4["11_hits_per_period"] == [2]
                  and a4["11_class_alternates"] and a4["7_hits"] == [2])
    out["A4"] = a4

    # ---- Universe U: one- and two-plane nodes, primes 7..47
    P = primes(7, 50)
    planes = {p: [Plane(p, r) for r in range(1, p)] for p in P}
    stats = dict(total=0, sh=0, nsh=0, sh_odd=0, nsh_pos=0, nsh_odd=0, n1=0, n1_sh=0,
                 n2=0, n2_split=0, sh_n9_odd=0, a1_viol=0, a2_viol=0, a3_viol=0)
    n1_examples, nsh_odd_by_reason = [], {}
    def visit(nd):
        T, adm, W, W9 = node(nd)
        N, N9, sh = len(W), len(W9), SH(nd)
        stats["total"] += 1
        if sh:
            stats["sh"] += 1
            if N % 2: stats["sh_odd"] += 1
            if N9 % 2: stats["sh_n9_odd"] += 1
            # A1: complement closure + partner admissible; A2: xor rule; A3 trit map
            k = len(nd)
            for t in adm:
                u = (t + T // 2) % T
                if not all(pl.s[u % pl.T] % 3 == 0 for pl in nd): stats["a1_viol"] += 1; continue
                w = [pl.s[t % pl.T] % 2 for pl in nd]; w2 = [pl.s[u % pl.T] % 2 for pl in nd]
                if any(a == b for a, b in zip(w, w2)): stats["a1_viol"] += 1
                if (sum(w2) % 2) != ((sum(w) + k) % 2): stats["a2_viol"] += 1
                for pl in nd:
                    a, b = (pl.s[t % pl.T] % 9) // 3, (pl.s[u % pl.T] % 9) // 3
                    fixed = 2 if pl.p % 3 == 1 else 1
                    if (a == fixed) != (b == fixed) or (a != fixed and a == b): stats["a3_viol"] += 1
        else:
            stats["nsh"] += 1
            if N >= 1:
                stats["nsh_pos"] += 1
                if N % 2:
                    stats["nsh_odd"] += 1
                    reason = "odd period present" if any(pl.T % 2 for pl in nd) else "unequal v2"
                    nsh_odd_by_reason[reason] = nsh_odd_by_reason.get(reason, 0) + 1
        if N == 1:
            stats["n1"] += 1
            if sh: stats["n1_sh"] += 1
            if len(n1_examples) < 12: n1_examples.append([(pl.p, pl.r0, pl.T) for pl in nd])
        if N == 2:
            stats["n2"] += 1
            if N9 > 2: stats["n2_split"] += 1
    for p in P:
        for a in planes[p]: visit([a])
    for p, q in combinations_with_replacement(P, 2):
        for i, a in enumerate(planes[p]):
            for j, b in enumerate(planes[q]):
                if p == q and j <= i: continue
                visit([a, b])
    out["U_stats"] = stats; out["N1_examples"] = n1_examples; out["nsh_odd_by_reason"] = nsh_odd_by_reason
    out["A1"] = stats["a1_viol"] == 0 and stats["sh_odd"] == 0
    out["A2"] = stats["a2_viol"] == 0
    out["A3"] = stats["a3_viol"] == 0
    out["B1_frac"] = stats["nsh_odd"] / max(1, stats["nsh_pos"]); out["B1"] = out["B1_frac"] >= 0.05
    out["B2"] = stats["n1"] >= 1 and stats["n1_sh"] == 0
    out["B3_frac"] = stats["n2_split"] / max(1, stats["n2"]); out["B3"] = out["B3_frac"] >= 0.5
    out["B4"] = stats["sh_n9_odd"] == 0

    # ---- B5 family triples
    fam = dict(total=0, Ns={}, coset10=0, coset10_zero=0, other=0, other_two=0)
    for a in planes[7]:
        for b in [Plane(11, r) for r in range(1, 11)]:
            for c in [Plane(13, r) for r in range(1, 13)]:
                T, adm, W, W9 = node([a, b, c]); N = len(W)
                fam["total"] += 1; fam["Ns"][N] = fam["Ns"].get(N, 0) + 1
                if c.r0 in sub:
                    fam["coset10"] += 1; fam["coset10_zero"] += (N == 0)
                else:
                    fam["other"] += 1; fam["other_two"] += (N == 2)
    out["B5_detail"] = fam
    out["B5"] = (set(fam["Ns"]) <= {0, 2} and fam["coset10_zero"] == fam["coset10"]
                 and fam["other_two"] >= fam["other"] / 2)
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json")
    with open(path, "w") as f: json.dump(out, f, indent=1, default=str)
    print(json.dumps(out, indent=1, default=str))

if __name__ == "__main__":
    main()
