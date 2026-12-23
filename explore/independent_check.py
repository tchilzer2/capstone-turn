"""INDEPENDENT RE-CHECK (2026-12-23 review). Shares no code with study*.py: every reading is rebuilt from plain long
division of r0/p. Checks the core laws again, plus two hand-derived facts used in THE_MODEL.md:
  (a) the 9-lock / digit-sum equivalence, (b) under the shared half-turn, every 9-lock line passes through (2,2)."""
import random, json, os
from math import gcd
random.seed(20261223)

def primes(n): return [p for p in range(7, n) if all(p % d for d in range(2, int(p ** .5) + 1))]
def long_division(r0, p, n, b=10):
    """first n digits and the remainder BEFORE each digit, for r0/p in base b"""
    rems, digs, r = [], [], r0
    for _ in range(n):
        rems.append(r); d, r = divmod(b * r, p); digs.append(d)
    return rems, digs
def period(p, b=10):
    k, x = 1, b % p
    while x != 1: x = x * b % p; k += 1
    return k
def v2(n):
    c = 0
    while n % 2 == 0: n //= 2; c += 1
    return c

res = {}
# I1, I2: digit law (bases 10, 7, 19), class = parity of digit just written (base 10), hold digits
bad = dict(digit_law=0, class_parity=0, hold=0, checked=0)
for b in (10, 7, 19):
    for p in primes(600):
        if b % p == 0: continue
        T = period(p, b)
        for r0 in range(1, p):
            rems, digs = long_division(r0, p, T + 1, b)
            for t in range(T):
                s, s2, d = p + rems[t], p + rems[t + 1], digs[t]
                bad["checked"] += 1
                if (s2 - s + p * d) % (b - 1): bad["digit_law"] += 1
                if b == 10:
                    if s2 % 2 != (1 + d) % 2: bad["class_parity"] += 1
                    if ((s % 3 == 0) == (s2 % 3 == 0)) != (d % 3 == 0) and (s % 3 == 0): bad["hold"] += 1
res["I1_I2"] = bad

# I4: half-turn on a single plane: Hit kept, class flips, j -> 1-j, K' -> 1-K', shifted trit j'' = j-2 -> -j''
bad4 = dict(hit=0, cls=0, j=0, K=0, jneg=0, checked=0)
for p in primes(2000):
    for r in range(1, p):
        s = p + r
        if s % 3: continue
        s2 = p + (p - r)
        j = ((s // 3) * p) % 3; j2 = ((s2 // 3) * p) % 3
        K = (p * (s // 3)) % 6; K2 = (p * (s2 // 3)) % 6
        bad4["checked"] += 1
        bad4["hit"] += s2 % 3 != 0; bad4["cls"] += s2 % 2 == s % 2
        bad4["j"] += j2 != (1 - j) % 3; bad4["K"] += K2 != (1 - K) % 6
        bad4["jneg"] += (j2 - 2) % 3 != (-(j - 2)) % 3
res["I4"] = bad4

# I3, I5, I6 on random nodes of 2 planes (primes < 200, random starts), brute force over the full node period
bad3 = dict(nodes=0, pair_viol=0, mask_viol=0, lock9=0, lock9_equiv_viol=0, sh_lock9=0, sh_line_viol=0)
P = primes(200)
for _ in range(20000):
    pa, pb = random.choice(P), random.choice(P)
    ra, rb = random.randrange(1, pa), random.randrange(1, pb)
    Ta, Tb = period(pa), period(pb); L = Ta * Tb // gcd(Ta, Tb)
    if L > 6000: continue
    RA, DA = long_division(ra, pa, Ta); RB, DB = long_division(rb, pb, Tb)
    # running digit sums mod 9 at each tick (sum of digits written before tick t)
    SA = [sum(DA[:t]) % 9 for t in range(Ta)]; SB = [sum(DB[:t]) % 9 for t in range(Tb)]
    adm = [t for t in range(L) if (pa + RA[t % Ta]) % 3 == 0 and (pb + RB[t % Tb]) % 3 == 0]
    if len(adm) < 2: continue
    bad3["nodes"] += 1
    cw = {((pa + RA[t % Ta]) % 2, (pb + RB[t % Tb]) % 2) for t in adm}
    m = max(v2(Ta), v2(Tb))
    if m >= 1:
        if len(cw) % 2: bad3["pair_viol"] += 1
        mask = (int(v2(Ta) == m), int(v2(Tb) == m))
        for t in adm:
            u = (t + L // 2) % L
            ok = (pa + RA[u % Ta]) % 3 == 0 and (pb + RB[u % Tb]) % 3 == 0
            fl = (int((pa + RA[t % Ta]) % 2 != (pa + RA[u % Ta]) % 2), int((pb + RB[t % Tb]) % 2 != (pb + RB[u % Tb]) % 2))
            if not ok or fl != mask: bad3["mask_viol"] += 1; break
    # 9-level: trits and locks
    J = [(((pa + RA[t % Ta]) // 3 * pa) % 3, ((pb + RB[t % Tb]) // 3 * pb) % 3) for t in adm]
    ja, jb = {x for x, _ in J}, {y for _, y in J}
    if len(ja) > 1 and len(jb) > 1:
        for y in (1, 2):
            lock = len({(x + y * z) % 3 for x, z in J}) == 1
            # digit-sum form: y=1 <=> S_a + S_b constant mod 9 ; y=2 <=> S_a - S_b constant mod 9
            sgn = 1 if y == 1 else -1
            dsum = len({(SA[t % Ta] + sgn * SB[t % Tb]) % 9 for t in adm}) == 1
            if lock != dsum: bad3["lock9_equiv_viol"] += 1
            if lock:
                bad3["lock9"] += 1
                if v2(Ta) == v2(Tb) >= 1:
                    bad3["sh_lock9"] += 1
                    c = (J[0][0] + y * J[0][1]) % 3
                    if (2 + y * 2) % 3 != c: bad3["sh_line_viol"] += 1   # line must contain (2,2)
res["I3_I5_I6"] = bad3
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "independent_check.json"), "w"), indent=1)
