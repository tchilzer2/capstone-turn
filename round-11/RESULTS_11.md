# Round 11: Which primes are silent? Results

Thomas Michael Chilzer Jr. (originator) · Claude (Anthropic), AI contributor (formalization, code) · 2026-12-25
Predictions: `PREDICTIONS_11.md`, committed and pushed **before** the run (commit 69857cb). Run: `python study11.py` (2 min 18 s), output `results_11.json`, log `run11.log`. Independent re-check: `check11.py` (`check11.json`).

## Score: 9 of 10 held

| # | Prediction | Result | Score |
|---|---|---|---|
| A1 | Every silent prime is ≡ 1 (mod 3) | 0 exceptions | **Pass** |
| A2 | Alternation rule: for p ≡ 1 (mod 3), silent iff the non-hold digits alternate class 1, class 2, … starting with class 1 | 0 exceptions | **Pass** |
| A3 | Mirror parity rule: an even-period loop with N/2 even (N > 0) is never silent | 0 exceptions | **Pass** |
| A4 | One-Unit Silence Law: a single Hit unit is silent iff p ≡ 1 (mod 3), else every tick Hits | 0 exceptions in 43 single-unit loops | **Pass** |
| A5 | Every prime (10ⁿ + 1)/(10ʲ + 1), n/j odd ≥ 3, n ≤ 500, is silent, ≡ 1 (mod 9), one 0/9 unit | 13 primes, all as predicted | **Pass** |
| A6 | Big repunit primes R₃₁₇ … R₂₇₀₃₄₃ follow L mod 9 | 6 of 6 as predicted | **Pass** |
| A7 | Φ_{q^k}(10) primes follow q mod 9; Φ_{3^k}(10) is never prime | 29 numbers checked; the only prime is 101; no Φ_{3^k}(10) prime | **Pass** (nearly empty: see below) |
| B1 | Every silent prime in the fresh universe W is a single Hit unit | 5 of 5 | **Pass** |
| B2 | The Hit-walk model fits the silent count in W (two-sided p ≥ 0.05) | 5 observed, 5.0 expected, p = 1.0 | **Pass** (as written, but an empty test: see below) |
| B3 | At least one silent prime in W needs the hold digits 3 and 6 (is not one 0/9 unit) | None: all 5 are single 0/9 units | **Fail** |

The checks of A1–A4 covered every main loop of the 5,130 primes 7 ≤ p < 50,000, all 137 primes of V (period ≤ 60), the 8 primes of W, and the family primes of A5 and A6.

## What was found

### 1. The rule for which primes are silent (answers open question 4 of THE_MODEL.md)

Read 1/p's repeating digits and ignore the **hold digits** 0, 3, 6, 9. Sort the rest into class 1 (1, 4, 7) and class 2 (2, 5, 8). Then **p is silent exactly when p ≡ 1 (mod 3) and the remaining digits alternate class 1, class 2, class 1, … starting with class 1.**

- 13: 1/13 = 0.076923…, and the non-hold digits are **7, 2** (class 1, class 2). Silent.
- 73: 1/73 = 0.01369863…, with non-hold digits **1, 8**. Silent.
- 271: 1/271 = 0.00369…, which has no non-hold digits at all. Silent.
- 7: 1/7 = 0.142857…, with non-hold digits 1, 4, … (class 1 twice). Not silent.

This is an exact rule (A1, A2, zero exceptions). It follows from the Digit-Sum Reading Law and the Hold-Digit Law (rows 3 and 4), so it is a corollary and not a deep new theorem. What's new is that it answers the question of *which* primes are silent, in one line, from the digits.

**Mirror parity (A3).** For an even period, the second half of the digits is the first half's 9-complement (Midy's theorem, borrowed), which swaps the classes. So a silent even-period loop needs an odd number of non-hold digits in each half.

### 2. The One-Unit Silence Law (A4)

When all of a loop's non-hold digits sit in one mirror pair (or there are none), the loop is a single **Hit unit**, and p mod 3 alone decides it: silent if p ≡ 1, a Hit on every tick if p ≡ 2. This extends the silent half of the One-Block Law (row 15) from the digits 0 and 9 to all four hold digits. It now covers **all five** of the original silent primes (13, 73, 271, 9091, 9901). Row 15 covered only the last two.

### 3. Infinite families, confirmed far out

- **(10ⁿ + 1)/(10ʲ + 1)** (A5). Every prime of this form with n ≤ 500 is silent. The search found 13: 9091, 9901, 909091, 99990001, 999999000001, (10¹⁹+1)/11, 9999999900000001, (10³¹+1)/11, (10⁵³+1)/11, (10⁶⁷+1)/11, (10⁹⁸+1)/(10¹⁴+1), (10¹⁶⁰+1)/(10³²+1) and (10²⁹³+1)/11 (292 digits). Each one's digits are all 0s and 9s except a single 1 and a single 8, at opposite points of the turn. The primes themselves are known to number theory; that they are all silent is this work's.
- **Repunit primes** (A6). All six predictions held:
  - R₃₁₇: every one of its 317 ticks is a Hit on the still point.
  - R₁₀₃₁ and R₈₆₄₅₃: every tick Hits, and none is still.
  - R₄₉₀₈₁, R₁₀₉₂₉₇ and R₂₇₀₃₄₃: silent.
  
  The largest loop walked has **270,343 ticks of a 270,343-digit number**. R₃₁₇ and R₁₀₃₁ were confirmed prime here (BPSW). The other four are taken from the published list of repunit primes.

### 4. Every silent prime found so far is a single unit (B1, plus an exploratory hunt)

- Round 10's universe V has 12 silent primes; all are single Hit units (already-seen data, the source of the idea).
- The fresh universe W has 5 silent primes; all are single units (**B1, pre-registered**).
- **Exploratory hunt (`explore11b.py`, after the run):**
  - **What was searched:** every possible two-or-more-unit silent prime with period ≤ 1000 whose cofactor (10ᵀ − 1)/p or (10ⁿ + 1)/p is at most 10⁷.
  - **Result:** none exists.
  - **Positive control (`explore11b_control.py`):** the same search, with single units allowed, re-finds R₁₉, 271, 13, 73, 9091, 9901, 909091, 5882353, 99990001 and the long (10ⁿ + 1)/11 primes. So the hunt can see silent primes when they are there.
  - **Why the candidates were few:** most (10ᵀ − 1)/m with T a multiple of a shorter period of m have algebraic factors, so they can't be prime.

So far, **silence has only ever come as a single unit**: 22 distinct silent primes from 13 up to R₂₇₀₃₄₃, and not one silent prime made of two or more units. Whether that is always true is now the sharp form of the open question. It is a **conjecture**, not a law: nothing proved here rules out a two-unit silent prime.

## What did not work, or tested less than it seemed

- **B3 failed.** None of W's silent primes needs the digits 3 and 6. The cases that do (13, 73, 271) are small primes already known. In the fresh data, every silent prime was already a 0/9 single unit.
- **B2 passed, but it tested nothing.** In W, the Hit-walk model gave every prime a chance of exactly 0 or exactly 1 (each W prime is decided by A1, A3 or A4), so there was no randomness left to test. W turned out small (8 primes), because a prime whose cofactor is ≤ 10⁶ is rare past period 60.
- **The Hit-walk model over-predicts silence on short loops (exploratory, `explore11.py`).** On V, all 12 silent primes were certain under the model. Of the 32 loops where it gave a real chance (expected 3.26 silent), **none** was silent (two-sided p = 0.037). On primes below 50,000 the gap is smaller (5 vs 6.44, p = 0.33). Together with the empty hunt, this hints at a constraint the fair-coin model leaves out. For example, the 4 even-period loops with three non-hold digits per half never showed the one silent order (1, 2, 1). This is a lead, not a result.
- **A7 was nearly empty.** Among 29 numbers Φ_{q^k}(10) up to 1,400 digits, the only prime is 101 (= Φ₄(10)), so the base-10ʲ repunit prediction had no new primes to act on. The "never prime" half for q = 3 held: each such number is divisible by 3.

## Independent re-check (`check11.py`)

The re-check uses different methods:
- readings from pow(10, k, p);
- digits from the decimal string of (10ᵀ − 1)/p;
- units from a formula rather than block merging;
- W rebuilt by gcd with the product of all primes below 10⁶ rather than by orders;
- repunits checked algebraically (r_k = 10^k exactly, so s_k ≡ L + 1 mod 9).

Results: 0 violations of A1–A4 on all sets, the same 8 primes in W (periods 62, 106, 122, 134, 317, 347, 586, 1172) with the same 5 silent single units, and the same 13 family primes, each with the exact digit pattern 0…0 1 0…0 9…9 8 9…9. The six repunit verdicts also agree.

## Coined terms (not standard in the field)

*Hit block*, *Hit unit*, *non-hold digit* and its *class*, *alternation rule*, *mirror parity rule*, *Hit-walk model*, *fresh universe W*. "Hold digit", "still point", "silent" and "Hit" are this project's earlier terms.

## Files

`PREDICTIONS_11.md` · `study11.py`, `results_11.json`, `run11.log` · `check11.py`, `check11.json`, `check11.log` · `explore11.py`, `explore11.json` (the model on V) · `explore11b.py`, `explore11b.json`, `explore11b.log` (the multi-unit hunt) · `explore11b_control.py`, `explore11b_control.json`, `explore11b_control.log` (its positive control).
