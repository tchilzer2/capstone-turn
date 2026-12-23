# Round 8: The Family Multiplier Law. Predictions (written and committed BEFORE any run)

Thomas Michael Chilzer Jr. · Claude (AI contributor) · 2026-12-23

## The law (found after round 7's failed N4; hand proof below)

Take two loops of one prime p with starts r₀ and r₀′ ≡ c·r₀ (mod p), where c is any integer (the "multiplier"). Both loops multiply by 10 at each tick, so at every tick r′ ≡ c·r. Write r′ = c·r − k·p with k = ⌊c·r/p⌋ (the **sector** of r). With s = p + r and s′ = p + r′:

**s′ = c·s − (c + k − 1)·p.**

*Proof.* s′ = p + c·r − k·p = p + c·(s − p) − k·p. ∎

Consequences, given that the first loop speaks (3 | s):
- **Speaking together.** The partner speaks ⇔ 3 | (c + k − 1)·p ⇔ **k ≡ 1 − c (mod 3)**.
- **The 6.** For odd c, class′ ≡ class + k (mod 2).
- **The 9.** trit′ ≡ c·trit − (c + k − 1)/3 (mod 3). On the joined clock, K′′ ≡ c·K′ − (c + k − 1)/3 (mod 6), using p² ≡ 1 (mod 6). Each sector carries one fixed relation.

**Single-sector multipliers.** The sectors that can speak are those k with k ≡ 1 − c (mod 3) and k between 0 and c − 1 (or between c and −1 for negative c). There is exactly one such sector only for c = ±1, ±3, ±5. Those pairs follow one relation at every shared tick, for every start and every prime:

| Multiplier | Sector | Reading | The 6 | The 9 | Joined clock |
|---|---|---|---|---|---|
| ×(−1), the mirror | k = −1 | s′ = 3p − s | flips | j′ = 1 − j | K′ → 1 − K′ |
| ×5 | k = 2 | s′ = 5s − 6p | same | j′ = 1 − j | K′ → 4 − K′ |
| ×(−5) | k = −3 | s′ = 9p − 5s | flips | j′ = j | K′ → K′ + 3 |
| ×3 | k = 1 | s′ = 3s − 3p | flips | j′ = 2 (still point) | K′′ ∈ {2, 5} |
| ×(−3) | k = −2 | s′ = 6p − 3s | same | j′ = 2 (still point) | K′′ ∈ {2, 5} |
| ×(±2) | none | – | – | – | **never speak together** |
| ×10 (the tick itself) | k = the digit d | s′ = 10s − (9 + d)p | parity of the digit | j′ = j − d/3 | – (this is the hold-digit law: speaking continues ⇔ d ∈ {0, 3, 6, 9}) |

On the joined clock, the maps {K′, K′ + 3, 1 − K′, 4 − K′} of the mirror and the ×(±5) pairs form a four-element group:
- the half-turn (×−1) flips the 6 and reflects the 9;
- ×(−5) flips the 6 only;
- ×5 reflects the 9 only, and its reflection fixes exactly the still pair {2, 5};
- ×(±3) lands the partner on that still pair.

Apart from the tick, nothing here depends on base 10.

**Exploration that led here** (rounds 1, 6 and 7 primes, explore/sector_law.py and explore/sector_law_r*primes.json):
- sector law: 0 exceptions;
- ×(±2) pairs that ever speak together: 0 of 3,112;
- every long lock was a single-sector pair;
- every 9-lock between different primes had exactly two words.

## Fresh universe (never used in any node test before)

Every two-plane node on the primes **127, 131, 139, 149, 151, 157**, all starts, same prime allowed. (137 is excluded because round 2's circuit test used it.)

## Predictions

- **M1 (theorem: sector law).** For every same-prime pair, s′ = c·s − (c + k − 1)·p at every tick, and both speak ⇔ the first speaks and k ≡ 1 − c (mod 3). Here c is the signed least residue of r₀′/r₀. 0 exceptions.
- **M2 (theorem: ×2 silence).** Two loops whose starts differ by ×2 or ×(−2), either way round, never speak at the same tick. 0 exceptions.
- **M3 (theorem: the single-sector table).** At every shared speaking tick of a ×(−1), ×(±3) or ×(±5) pair, the joined clocks follow the table above. 0 exceptions.
- **M4 (prediction: different primes make only two-word 9-locks).** Every 9-lock between loops of two different primes has exactly two trit words.
- **M5 (prediction: long locks are family multipliers).** Every lock (6 or 9) with more than 6 shared speaking ticks is a same-prime pair whose starts differ by −1, ±3 or ±5 (either way round).

## Scoring

Each item is scored pass or fail exactly as written, in RESULTS_8.md, failures included.
