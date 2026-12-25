# Family Phase Study, Round 4: The all-or-nothing excess — Results

Run 2026-12-25, after the predictions were committed (commit 402906f). Code: study4.py → results_4.json, run4.log.
Ideas: Thomas Michael Chilzer Jr. (3-6-9 gate, 9-level, 1001 family). Formalization and code: Claude.

Universe V: **137 primes**, every prime (not 2, 3, 5) whose 1/p repeats within 60 digits, found by factoring Φ_n(10) for n ≤ 60 (20.6 s). The largest has 30 digits.

> **Relation to the Capstone Turn (added 2026-12-25 after a check).** Like round 3, this round was run without first re-reading the Capstone Turn study (github.com/tchilzer2/capstone-turn). A1 (0s and 9s freeze the gate) is part of Capstone Law 4 (Hold-Digit Law). The Capstone's Law 5 (Holding-Walk Law) had already explained the silent-loop share with a probabilistic holding walk. **New here:** the block model, which uses each loop's actual 0 and 9 digits and explains all three excesses at once (silent, no-still and all-still) on the complete set of short loops; the One-Block Law (§3); and the 10¹⁰ + 1 explanation. "Still lock" means a **still loop** (see the round 3 note).

## Score: 11 of 11 pass

| # | Prediction | Result | Verdict |
|---|---|---|---|
| A1 | A 0 or 9 digit freezes the gate (next tick reads the same mod 9) | Every tick of all 137 loops: 0 violations | **Pass** |
| A2 | The leading block reads s ≡ 1 + p; Hits iff p ≡ 2 (mod 3); still iff p ≡ 2 (mod 9) | 0 violations | **Pass** |
| A3 | V matches the round 3 list below 1,000,000 (period ≤ 40) | 54 = 54, identical | **Pass** |
| A4 | 1/101 is one block; 1/3541 and 1/27961 each have one Hit pair | True | **Pass** |
| B1a | Still locks exceed the old independent-tick model M0 (p < 0.05) | 9 vs 3.75 expected, p = 0.004 | **Pass** |
| B1b | No-still loops exceed M0 | 32 vs 14.75, p = 8 × 10⁻⁸ | **Pass** |
| B1c | Silent loops exceed M0 | 12 vs 3.38, p = 2 × 10⁻⁶ | **Pass** |
| B2a | Block model M1: still locks within chance (p ≥ 0.05) | 9 vs 8.20, p = 0.88 | **Pass** |
| B2b | M1: no-still loops within chance | 32 vs 29.40, p = 0.60 | **Pass** |
| B2c | M1: silent loops within chance | 12 vs 14.55, p = 0.46 | **Pass** |
| B3 | Some still lock has an odd period | p = 201763709900322803748657942361, period 41 | **Pass** |

**Note on the model as written.** A block that contains its own half-turn image is forced to Hit and to be still (it reads the same on both sides of a mirror, so it sits on the mirror point). M1 as pre-registered still gave it a 1/3 chance. This affects only 11 and 101. The fit was scored as written. With the correction (computed after the run), the M1 expectations become 9.53 still locks (p = 1.0), 28.07 no-still (p = 0.39) and 13.22 silent (p = 0.80), all still within chance.

## What the results say

### 1. The excess is real, and it is explained

With the full set of short loops, the all-or-nothing excess is no longer a hint. It's strong under the old model: silent loops at p = 2 × 10⁻⁶, no-still loops at p = 8 × 10⁻⁸, still locks at p = 0.004.

The cause is the one predicted. **A 0 or a 9 in the decimal digits of 1/p freezes the gate for a tick.** Every 1/p begins with zeros, and by Midy's theorem the second half begins with nines, so ticks clump into blocks that read the same thing. On average a block holds 1.8 ticks. Once blocks are counted instead of ticks, all three excesses fall to plain chance (p = 0.88, 0.60, 0.46).

This explains the round 2 silent-loop excess (already explained by the Capstone's Holding-Walk Law) and the round 3 still-lock and no-still excesses with one mechanism.

### 2. 10¹⁰ + 1 is explained too

1/101 = 0.0099…: every digit is 0 or 9, so the whole loop is one block, and A2 forces it still (101 ≡ 2 mod 9). 1/3541 and 1/27961 each have one Hit pair, and each landed still with chance 1/3. Together that's a 1-in-9 event: nice, but not a deep law.

### 3. One-block loops are decided by p mod 9 (exploratory, proved)

When a whole loop is a single block (or one block and its mirror), every tick reads the leading block's value, so **p mod 9 alone decides the loop**:
- **p ≡ 1 (mod 3):** silent, never Hits.
- **p ≡ 2 (mod 9):** full still lock, every tick Hits on the still point.
- **p ≡ 5 or 8 (mod 9):** full moving lock, every tick Hits and none is still.

Proof: A1 and A2, plus round 3 A2 for the mirror block. All 11 such loops in V obey it:

| Kind | Primes |
|---|---|
| Silent | 9091, 9901, 909091, 99990001, 999999000001, 9999999900000001, 909090909090909091, and the repunit prime R₁₉ = 1111111111111111111 |
| Full still lock | 11, 101 |
| Full moving lock | the repunit prime R₂₃ = 11111111111111111111111 |

These are the primes whose 1/p is almost all 0s and 9s. They are the "pure" members of the 10ⁿ ± 1 families, and their 9-reading is fixed by one number, p mod 9.

## Honest status

Everything here is elementary once the digit-sum law is seen. The digit-sum law and the hold digits were already published in the Capstone Turn (Laws 3 and 4). New in this round: the block model, which explains the silent, no-still and all-still excesses together, exactly, on the complete set of short loops, and the One-Block Law (p mod 9 decides every one-block loop). An independent re-check (check_r3_r4.py) reproduced every number. These are facts about base 10, not physical predictions.

## Next

1. Real hardware for the qubit sign tests (round 2 and round 3), when Thomas has IBM minutes and gives the OK.
2. The untested notebook leads: 3 (perturbation map), 4 (rotation table = discrete log), 5 (light/heavy = quadratic residues), 6 (the doubling page).
