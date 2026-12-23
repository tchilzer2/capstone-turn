# Round 4: The Joined Turn and Its Relationships. Results

Run 2026-12-23, after the predictions were committed and pushed (commit b7a04db). Code: study4.py → results_4.json, run4.log. Exploratory follow-ups (not pre-registered): explore/z3_law.py, explore/unified_law.py.

## Score: 10 of 10 pass

Most of round 4 (A1–A6, B2) were **hand-proved theorems** that the code had to confirm, and C1 is known physics checked by code. The real guesses were **B1 and B3**, and both held.

| # | Item | Result | Verdict |
|---|---|---|---|
| A1 | The class bit is the parity of the incoming digit (even digit → odd reading) | Primes 7–2,000, every residue: 0 exceptions | **Pass** |
| A2 | Digit-sum law in every base b, modulo b − 1 | 237,914 checks (bases 2–30): 0 exceptions | **Pass** |
| A3 | In base 10, the digit-sum levels are exactly {3, 9} | Found {3, 9} | **Pass** |
| A4 | The half-turn acts on the joined 6-clock as K′ → 1 − K′ | 0 exceptions | **Pass** |
| A5 | Read backward, 3 and 6 trade roles and 9 still holds | 0 exceptions | **Pass** |
| A6 | Dial average = independence, for the joined reading | Every pair of primes 7–47, every state: exact | **Pass** |
| B1 | The third-turn balance Z₃ never vanishes (full-reptend p ≡ 1 mod 3, p < 5,000) | Never 0 | **Pass** |
| B2 | Joined pairing in shared-half-turn nodes (even count of joined words) | 6,939 nodes: 0 exceptions | **Pass** |
| B3 | Each of the 6 joined states is used 15–18.5% of the time | All six between 16.66% and 16.67%: almost exactly 1/6 each | **Pass** |
| C1 | Standard Model: 6Y mod 6 = the join of (n₂ mod 2, n₃ mod 3) for every field | 10 of 10 fields | **Pass** (known physics) |

## What was found

### 1. The joined turn is a 6-step clock, the same shape as 1/7 itself

On a Hit, the 6-level (class bit) and the 9-level (trit) together form **one 6-step clock**, K′ = p·(s/3) mod 6. Its six positions are used almost exactly equally (1/6 each). It splits as **2 × 3** (a half-turn and a third-turn), just as the 1/7 turn does: 10³ ≡ −1 is its half-turn and 10² ≡ 2 is its third-turn.

The half-turn moves the joined clock by K′ → 1 − K′. No position is left in place (this is the pairing), and the only pair that keeps its trit is {2, 5}: the still point, seen at both class values.

### 2. Every digit's full job

| Level | Set by |
|---|---|
| **3** (Hit or not) | the running digit sum, mod 3 |
| **6** (class bit) | **the parity of the digit just written**: even digit → odd reading |
| **9** (trit) | the running digit sum, mod 9 |

Read backward, 3 and 6 trade roles (they turn the other way), and 9 still holds.

### 3. Why 9

In any base b, the reading follows the running digit sum modulo **b − 1** (proved, and checked in bases 2–30). In base 10 the levels that follow the digit sum are exactly **3 and 9**, and nothing else. So the 9 is the top of base 10's digit-sum ladder. In base 7 the ladder would be {2, 3, 6}; in base 19 it would be {2, 3, 6, 9, 18}, and there the whole joined reading would be a digit sum.

### 4. The Rotational Relationship Lab's dial law carries over

Averaged over every dial setting, the joined states of two planes occur exactly as often as if the planes were independent, at every state including "silent". The lab's dial-average law holds for the full 3-6-9 reading.

### 5. The 9-level has its own class-number law (exploratory, exact to 4 decimals)

The lab proved that the 6-level's light/heavy balance is a class number. Round 4 asked the same of the 9-level's third-turn balance, Z₃ = Σ over Hits of ω^(t mod 3). It is never zero (B1), and on all 20 primes tested it equals

**Z₃ = −√3 · χ(3) · τ(χ) · L(1, χ̄·ψ₃) / π**

where χ is the cubic character with χ(10) = ω, τ is its Gauss sum, ψ₃ is the character mod 3, and L is the Dirichlet L-function. The phase is fixed by whether 3 is a cube mod p. This held on 20 of 20 primes, with the ratio exactly √3 in size every time.

The same formula then holds **at all three levels** for even characters: order 2 (light/heavy) 16 of 16, order 3 (third-turn) 13 of 13, order 6 (joined clock) 8 of 8. For odd characters it fails every time (0 of 18), so those need a second form, which is still open. Status: an exact numerical law, not yet proved here. It should be provable with standard Fourier methods for character sums.

### 6. The match in physics: the Standard Model's Z₆

The Standard Model's gauge group is (SU(3) × SU(2) × U(1)) / Z₆. For every particle, hypercharge in sixths (6Y mod 6) is exactly the join of its SU(2) half-turn sign (n₂, the −1 of spin-like doublets) and its colour third-turn (n₃, triality). That is the same Z/2 × Z/3 → Z/6 join as the Capstone's joined clock (checked for all 10 field types).

**What this is:** a match of shape. Nature quantizes hypercharge in sixths of a turn by joining a half-turn to a third-turn, and the 1/7 turn is a sixfold turn built from exactly that join. **What it isn't:** a derivation of hypercharges, or a mapping of particles onto the 6 states (that would be a labeling choice, so it is not claimed).

## What it means for the Capstone Turn (κ)

- **Planck's constant** quantizes action in **whole turns**: one *h* per turn.
- **The Standard Model** quantizes hypercharge in **sixths of a turn**, joining the half-turn (Z₂) to the third-turn (Z₃).
- **The Capstone Turn κ** is a whole turn with exactly that sixfold inner join. It comes from 1/7 itself (period 6 = 2 × 3), with the 6-level as the half-turn and the 9-level as the third-turn. Both levels carry an exact balance law of the same form (class number / L-value).

## Open

1. The odd-character form of the unified balance law, and a proof of both forms.
2. Whether the family structure singles out *which* of the six joined classes occur together (in the Standard Model, particles use certain classes and antiparticles their mirrors).
3. The IBM hardware run of the half-turn sign bit (awaiting the author's decision), and a joined-clock (6-state) version of the circuit.
