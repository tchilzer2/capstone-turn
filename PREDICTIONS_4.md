# Family Phase Study, Round 4: The all-or-nothing excess (predictions written and committed BEFORE any run)

Thomas Michael Chilzer Jr. (ideas: 3-6-9 gate, 9-level, 1001 family) · Claude (formalization, code) · 2026-12-25
Follows RESULTS_3.md (round 3, 12/14). Definitions as in PREDICTIONS.md and PREDICTIONS_3.md.

## Why this round

Short loops are more all-or-nothing than chance. Round 2 found extra silent loops, and the round 3 follow-up found extra still locks (5 vs 2.7) and extra no-still loops (15 vs 10.1). That sample was small (48 loops). This round:
1. tests the excess on a much larger sample;
2. tests one specific explanation for it, worked out by hand since round 3.

**The explanation (hand reasoning).** By round 3's digit-sum law, s_k ≡ r₀ + p(1 − D_k) (mod 9). When the next digit of 1/p is 0 or 9, D changes by 0 (mod 9), so the gate reads exactly the same thing on the next tick. Every 1/p begins with a run of zeros (one fewer than the number of digits of p), so its first ticks all read the same. By Midy's theorem the half-turn begins with a run of 9s, which read the same too. So the ticks aren't independent coin flips. They come in **blocks** that share one reading, and a loop with few blocks is all-or-nothing far more often than a loop with many independent ticks.

## Universe V

Every prime p (not 2, 3 or 5) with period T = ord_p(10) ≤ 60. They're found by factoring Φ_n(10) for n ≤ 60 (sympy; primality by sympy's isprime, BPSW, which is probable-prime). Only main loops (1/p) are used. This is the complete list of short loops, including primes with up to dozens of digits.

## Definitions

- **Digit** d_{k+1} = ⌊10·r_k / p⌋: the digit produced between tick k and tick k + 1.
- **Block:** a maximal run of consecutive ticks (cyclic) where neighbors are joined when the digit between them is 0 or 9.
- **Unit under M0 (independent ticks, the old model):** each tick is a unit, and for even T a tick and its half-turn partner make one unit. For the silent test, each unit Hits with chance 1/3. For AS and NS, each Hit unit is still with chance 1/3.
- **Unit under M1 (block model):** the same, but with blocks in place of ticks: each block is a unit, and a block and its half-turn image are one unit.
- Counts over V: **AS** = all-still loops (still locks, ≥ 1 Hit, every Hit still). **NS** = no-still loops (≥ 1 Hit, none still). **SL** = silent loops (no Hits).
- Expected counts and exact p-values come from the Poisson-binomial distribution of each count under each model (each loop's own probability).

## Part A: Theorems (proved by hand; the code must confirm them with zero exceptions)

- **A1 (0s and 9s freeze the gate).** If d_{k+1} ∈ {0, 9}, then s_{k+1} ≡ s_k (mod 9): the same Hit status and the same trit. Proof: round 3 A1, since D_{k+1} − D_k ∈ {0, 9}. ∎ Checked on every tick of every loop in V.
- **A2 (the leading block).** If p has d digits, ticks 0, …, d − 1 of 1/p (or all T ticks if T < d) read s ≡ 1 + p (mod 9). So the leading block **Hits iff p ≡ 2 (mod 3)**, and it is **still iff p ≡ 2 (mod 9)** and moving iff p ≡ 5 or 8 (mod 9). Proof: r_k = 10^k < p for k < d, so D_k = 0; s ≡ 1 + p; Hit iff 3 | 1 + p; still iff 1 + p ≡ 6p, that is, 5p ≡ 1, that is, p ≡ 2 (mod 9). ∎
- **A3 (V is complete).** Every prime below 1,000,000 with period ≤ 40, as listed in explore3b.json, is in V, and V has no other primes below 1,000,000 with period ≤ 40.
- **A4 (10¹⁰ + 1, from the round 3 data).** 1/101 is a single block (digits 0, 0, 9, 9), forced still by A2 (101 ≡ 2 mod 9). 1/3541 and 1/27961 each have exactly one Hit unit (one half-turn pair). So under M0, given the Hit units, the chance that all three are still is 1/9: notable, but not rare. The code confirms the unit counts.

## Part B: Predictions (real guesses; any may fail)

- **B1 (the excess is real under the old model M0)**, one-sided p < 0.05:
  - **B1a.** AS is above its M0 expectation.
  - **B1b.** NS is above its M0 expectation.
  - **B1c.** SL is above its M0 expectation.
- **B2 (blocks explain it: under M1 there is no significant excess or deficit)**, two-sided p ≥ 0.05:
  - **B2a** for AS, **B2b** for NS, **B2c** for SL.
- **B3 (still locks don't need the −1).** At least one still lock in V has an odd period. (Round 3's "all even" would then be a small-sample accident.)

## Scoring

Each of A1–A4, B1a–c, B2a–c and B3 is scored pass or fail exactly as written, in RESULTS_4.md, failures included. Anything found after the run is marked exploratory.
