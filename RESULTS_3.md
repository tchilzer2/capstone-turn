# Round 3: The 9 and the Silent Loops. Results

Run 2026-12-23, after the predictions were committed and pushed (commit 10b009d). Code: study3.py → results_3.json, run3.log. (The first run crashed while saving its output file; the save step was fixed and the analysis rerun unchanged.)

## Score: 4 of 5 pass

| # | Prediction | Result | Verdict |
|---|---|---|---|
| R1 | T1 (digits drive the 9-clock) and T3 (3 and 6 turn the 9-level, 9 and 0 hold it) hold everywhere for p < 10,000 | T1: 5,735,160 steps, 0 exceptions. T3: 764,862 Hit-to-Hit steps, 0 exceptions | **Pass** |
| R2 | A parameter-free "holding walk" explains the silent loops on **unseen** primes (10⁴ to 10⁷, 14 primes, 10 loop lengths, ~840,000 loops): (a) within ±0.03 at every length; (b) better than the round-2 model | (a) every length within; at T = 11 and 16, exact to 4 decimals (0.0198 vs 0.0198; 0.0576 vs 0.0576). (b) total error 0.027 vs 0.117 | **Pass** |
| R3 | Hold digits (0, 3, 6, 9) make up ≥ 50% of silent loops and ≤ 45% of partial loops | Silent: **57.7%**; partial: **39.5%**; full loops: **100%** | **Pass** |
| R4 | A Hit is followed by another Hit 35–45% of the time | **0.40000** (764,862 of 1,912,130) | **Pass** |
| R5 | Of the steps that land on the still point, 25–45% were holds (0 or 9) | **0.50001** | **Fail**. I reasoned about where the trit had been, but the answer is simpler: on a Hit-to-Hit step the four hold digits are equally likely, and 2 of the 4 (0 and 9) hold. |

## What was found

### 1. The 3-6-9 reading is the fraction's own digit sum

For every prime, every loop and every step:

**s_t ≡ s₀ − p·(d₁ + d₂ + … + d_t) (mod 9)**

The lab's reading at the 9-level is the **running digit sum** (the digital root) of the fraction's own digits. So Thomas's earliest work on digit sums (142857 → 27, 999) and the lab's Hit rule are the same thing seen from two sides. And because a loop returns to where it started, **every closed turn has a digit sum that is a multiple of 9**. The 9 is the closing condition of the turn (1/7: 1+4+2+8+5+7 = 27).

### 2. What each digit does

| Digits | Effect on the reading |
|---|---|
| 1, 4, 7 | Move the 3-level one way (Hit ↔ no Hit) |
| 2, 5, 8 | Move it the other way |
| **3** | Keep the Hit; **turn** the 9-level one step |
| **6** | Keep the Hit; **turn** the 9-level the other way |
| **9** and 0 | Keep the Hit; **hold** the 9-level still |

This is the "369 Logic Gate" of the March 2026 notebook, now exact: the 3 and the 6 turn, and the 9 holds.

### 3. Silent, partial and full loops

- **Full loops** (a Hit on every tick) are written **only** in the digits 0, 3, 6, 9: 1/11 = 0.0909…, 4/11 = 0.3636…, 1/101 = 0.00990099…
- **Silent loops** are mostly holding: 58% hold digits, against 40% in partial loops.
- Because 4 of the 10 digits hold, the Hit state is "sticky". That is why silent loops are more common than chance (the open question from round 2). The holding walk, with **no fitted numbers**, predicts the silent share on primes up to 10 million that were never looked at, to within 0.011 at every loop length.
- A Hit is followed by a Hit exactly 40% of the time: the share of hold digits, 4 out of 10.

## What it means for the Capstone Turn (κ)

One closed turn of a family loop now has a complete internal account at all three levels:
- **3 decides:** whether a tick is a Hit, moved only by the non-3-6-9 digits.
- **6 flips:** the half-turn −1, which forces pairing (round 1). Within runs of Hits, the 6 turns the 9-level.
- **9 holds and closes:** the still point of the half-turn (round 2), the digit that holds the 9-level, and the closing law (every turn's digit sum is a multiple of 9).

Next: put the three levels together as one object (the 6 = 2 × 3 split of the 1/7 turn: the half-turn of order 2 and the third-turn of order 3) and look for what that object predicts beyond the half-turn sign.
