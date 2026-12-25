# Family Phase Study, Round 3: The 9-level — Results

Run 2026-12-25, after the predictions were committed (commit 9e75ba1). Code: study3.py → results_3.json, run3.log. Exploratory follow-ups (not pre-registered): explore3.py → explore3.json, explore3b.py → explore3b.json.
Ideas: Thomas Michael Chilzer Jr. (3-6-9 gate, 9-level, 1001 family). Formalization and code: Claude.

> **Relation to the Capstone Turn (added 2026-12-25 after a check).** This round was run without first re-reading the Capstone Turn study (github.com/tchilzer2/capstone-turn, public since 2026-12-23), which grew out of this same study. Several results here **re-derive laws already published there**: A1 is Capstone Law 3 (Digit-Sum Reading Law), the role of 0 and 9 is part of Law 4 (Hold-Digit Law), and A2 (u ↦ −u) is the 9-part of Law 6 (Joined 6-Clock, K′ → 1 − K′). They count as independent confirmations, not new results. **New here:** the 9's own −1 read on qubits (A5, C1–C3), the still-loop census (B1 and §4), and B3/B4.
> *Conventions:* the trit here is (s mod 9)/3, whose fixed value depends on p mod 3. The Capstone's trit p·(s/3) mod 3 puts the same still point (s ≡ 6p mod 9) at j = 2 for every prime. *Naming:* "still lock" here means a **still loop** (a loop whose every Hit sits on the still point). It is not the Capstone's "lock" (a two-state node).

## Score: 12 of 14 pass

| # | Prediction | Result | Verdict |
|---|---|---|---|
| A1 | The gate reads the running digit sum: s_k ≡ r₀ + p(1 − D_k) (mod 9); Hit, still and centered-trit rules follow | 4,202,729 ticks (every plane p < 300, every start; main loops p < 10,000): 0 violations on all four rules | **Pass** |
| A2 | The half-turn mirrors the centered trit: u ↦ −u | 235,460 Hits (all even-period planes p < 300, all starts): 0 violations | **Pass** |
| A3 | 11 and 101 (the 10ⁿ + 1 primes) are full still locks | True | **Pass** |
| A4 | Hand results (1/7, both loops of 11, 2/13, 1/137, 1/101) | All six true | **Pass** |
| A5 | The swap sign carries its own half-turn −1; the still indicator is even | Checked as C1: 0 exceptions | **Pass** (same check as C1) |
| B1a | Besides 11, 101, 137, at least 2 more main-loop still-lock primes below 10,000 | Only 1: **3541** | **Fail** |
| B1b | Every still-lock prime is ≡ 2 (mod 9) | 3541 ≡ 4 (mod 9) | **Fail** |
| B1c | Every still-lock prime has an even period (divides some 10ⁿ + 1) | 11, 101, 137, 3541: all even | **Pass** |
| B2 | Still share of main-loop Hits, p < 10,000, is 1/3 ± 0.03 | 0.3327 (370,078 of 1,112,295) | **Pass** |
| B3 | The 9 splits ≥ 90% of N = 2 nodes with ≥ 4 admissible ticks | **99.7%** (7,635 of 7,659) | **Pass** |
| B4 | ≥ 50% of main loops (p < 1,000, ≥ 2 moving pairs) carry both swap-sign types | **99.0%** (101 of 102; only 859 is one-type) | **Pass** |
| C1 | Exact statevector: lowest QFT bit = the half-turn sign (swap-sign and still states) | 404 distinct circuits from 19,376 nodes: 0 exceptions | **Pass** |
| C2 | Noisy FakeBrisbane: swap-sign bit correct ≥ 85% | **92.9%** | **Pass** |
| C3 | Noisy FakeBrisbane: still-indicator bit correct ≥ 85% | **94.3%** | **Pass** |

### Why B1a and B1b failed

I guessed that still locks would be ≡ 2 (mod 9) like 11, 101 and 137, and that more of them would turn up below 10,000. Only one more did, 3541, and it is ≡ 4 (mod 9), so both guesses were wrong as written. Tick 0 forces p ≡ 2 (mod 9) only when 1/p Hits at tick 0. 1/3541 doesn't: its two Hits sit at ticks 4 and 14.

## What the results say

### 1. The 3-6-9 gate is a running digit sum

This is the headline. At every tick, Thomas's gate is reading the **digit sum of the decimal digits so far** (of r₀/p), mod 9:
- **3** (Hit): the running digit sum is in one particular third.
- **9** (trit): how far the running digit sum is from one target value, D* = r₀·p⁻¹ + 4 (mod 9), counted in thirds.
- **The still point** is when the running digit sum lands exactly on D*.

This was proved by hand and confirmed on 4.2 million ticks (independently re-checked by check_r3_r4.py). It was already proved in the Capstone Turn (Law 3, round 3, 2026-12-23); this is a second, independent derivation. Digit sums mod 9 ("casting out nines") are classical.

### 2. The 9 has its own −1

Across the half-turn, the 9-level mirrors around its still point (u ↦ −u). That gives the 9 its own −1, the swap sign, separate from the 6's class flip, and the two cancel when they sit on the same top plane. Midy's theorem (digits become 9-complements across a half-turn) is the borrowed engine behind it.

**On qubits:** the 9's −1 reads out exactly like the 6's did. It was exact on all 404 circuits, and read correctly **92.9%** of the time on a realistic noisy IBM simulator. The still point reads as a +1 at **94.3%**. Simulator only; no IBM time was used.

### 3. The 9 almost always adds information once there's room

Round 1 found the 9 splits 79% of two-state nodes. Round 3 shows where the other 21% come from. **2,112 of the 2,136 non-splits are nodes with only 2 admissible ticks**, where splitting is impossible. With 3 or more ticks the 9 splits every node except 24 (all at exactly 4 ticks): **99.7%**.

The swap sign isn't a copy of the class bit either. 101 of 102 loops carry both types. So the 9 is a genuinely independent reading.

### 4. Still locks: the 10ⁿ + 1 primes (exploratory)

Searching main loops up to **1,000,000** (explore3.py, after the run) finds exactly **five** still-lock primes:

| p | period | Hits | still | divides |
|---|---|---|---|---|
| 11 | 2 | 2 | 2 | 10¹ + 1 |
| 101 | 4 | 4 | 4 | 10² + 1 |
| 137 | 8 | 6 | 6 | 10⁴ + 1 = 73 · 137 |
| 3541 | 20 | 2 | 2 | 10¹⁰ + 1 |
| 27961 | 20 | 2 | 2 | 10¹⁰ + 1 |

- Every one divides a number 10ⁿ + 1, so B1c holds all the way to a million.
- **10¹⁰ + 1 = 101 · 3541 · 27961, and all three of its prime factors are still locks.**
- In 10³ + 1 = 7 · 11 · 13 (the 1001 family), the three primes take the three roles: 7 moves, 11 is still, 13 is silent.

How surprising is the list? Among the 48 main loops with period ≤ 40 below a million, the chance model (each half-turn Hit pair still with chance 1/3) expects **2.7** still locks. There are **5**. It also expects **10.1** loops with no still Hit at all, and there are **15**. Both extremes are over-represented, while the overall still share is exactly chance (36 of 109 pairs, 0.33). This matches the round 2 **silent-loop excess**: short base-10 loops are more all-or-nothing than chance.

The numbers are small. On its own, P(≥ 5 | 2.7) is about 0.13, so this is suggestive, not significant. A likely mechanism, from A1: neighboring ticks share almost all their digits, so their running digit sums are correlated, not independent coin flips. That's a hypothesis to test, not a result.

## Next

1. **The all-or-nothing excess (silent loops and still locks together):** test the digit-correlation explanation by pre-registering a model where consecutive running digit sums are correlated, and see if it predicts both excesses.
2. **10¹⁰ + 1:** why are all three of its factors still? Look at 1/3541 and 1/27961 digit by digit.
3. **Real hardware:** the swap-sign and class-sign circuits are ready for IBM when Thomas has minutes and gives the OK.
