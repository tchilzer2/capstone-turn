"""Check the Family Multiplier Law (Chilzer, 2026) on every prime 7..300. Plain Python 3, no packages, a few seconds.
Reading of r (0 < r < p): s = p + r.  Hit: 3 | s.  Class: s mod 2.  Trit (on a Hit): j = p*(s/3) mod 3."""
def primes(n): return [p for p in range(7, n) if all(p % d for d in range(2, int(p**.5) + 1))]
fails = checked = 0
for p in primes(300):
    for r in range(1, p):
        s = p + r
        for c in range(-(p // 2), p // 2 + 1):
            if c % p == 0: continue
            r2 = c * r % p; s2 = p + r2; k = (c * r) // p           # k = the sector of r
            ok = s2 == c * s - (c + k - 1) * p                      # the law
            both = s % 3 == 0 and s2 % 3 == 0
            ok &= both == (s % 3 == 0 and (k - (1 - c)) % 3 == 0)   # joint Hit <=> k = 1 - c (mod 3)
            if c in (2, -2): ok &= not both                         # x2 pairs never Hit together
            if both:
                j, j2 = p * (s // 3) % 3, p * (s2 // 3) % 3
                same = s % 2 == s2 % 2
                if c == -1: ok &= (not same) and j2 == (1 - j) % 3  # half-turn: flips the 6, reflects the 9
                if c == -5: ok &= (not same) and j2 == j            # flips the 6 only
                if c == 5:  ok &= same and j2 == (1 - j) % 3        # reflects the 9 only
                if c in (3, -3): ok &= j2 == 2                      # lands on the still point
            checked += 1; fails += not ok
print(f"checked {checked:,} cases, {fails} failures")
