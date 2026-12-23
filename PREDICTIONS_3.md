# Round 3: The 9 and the Silent Loops. Predictions (written and committed BEFORE any run)

Thomas Michael Chilzer Jr. · Claude (AI contributor) · 2026-12-23

## The hand derivation (done before the run)

Take a plane (p, r₀) with remainders r_t = r₀·10^t mod p and readings s_t = p + r_t. The next decimal digit of r_t/p is d = ⌊10·r_t / p⌋, and r_{t+1} = 10·r_t − p·d. Since 10 ≡ 1 (mod 9):

**T1 (the digits drive the 9-clock).** s_{t+1} ≡ s_t − p·d_{t+1} (mod 9). So s_t ≡ s₀ − p·(d₁ + … + d_t) (mod 9): **the 3-6-9 reading is the running digit sum (the digital root) of the fraction's own digits, scaled by −p.** Thomas's earliest digit-sum work (27, 999) and the lab's Hit rule are one thing.

**T2 (hold digits).** Mod 3, the digits 0, 3, 6, 9 leave s unchanged, so **they never change whether a tick speaks**. The digits 1, 4, 7 move it one way and 2, 5, 8 the other. A silent loop is a walk on the two non-speaking states that never steps onto the speaking state.

**T3 (the 9-level in prime-free form).** On a Hit, write s ≡ 3p·j (mod 9), with j ∈ {0, 1, 2}. Then:
- the half-turn maps j → 1 − j, so the **still point is j = 2 for every prime**;
- between two consecutive Hits the digit must be 0, 3, 6 or 9, and **j steps by −d/3: digits 9 and 0 hold j, digit 3 turns it one way and digit 6 the other.** In a run of Hits, the 3 and the 6 turn and the 9 holds.

## Predictions

Data: every loop (coset of ⟨10⟩) of every prime 7 ≤ p < 10,000 (seen in round 2), and a **new, unseen** set: every prime 10,000 ≤ p < 10,000,000 whose loop length T = ord_p(10) is ≤ 30.

- **R1 (theorems T1, T3 checked by code).** T1 holds at every step of every loop of every prime p < 10,000. T3 holds at every pair of consecutive Hits there. 0 exceptions allowed.
- **R2 (a parameter-free model of silent loops).** Model the speaking state mod 3 as a walk whose step is "hold" with probability 0.4 (digits 0, 3, 6, 9) and ±1 with probability 0.3 each. Condition on the loop closing: u_T = u₀ for odd T, and u_{T/2} = −u₀ for even T (the half-turn). The silent fraction is P(the walk never visits 0). On the **unseen** primes, for every T with ≥ 20 loops:
  - (a) the observed silent fraction is within **±0.03** of the walk model;
  - (b) the walk model's total absolute error is **smaller** than that of round 2's independent model ((2/3)^(T/2) or (2/3)^T).
  (Round 2 already showed that silent loops are more common than the independent model says, so R2 is an explanation test on new data, with no fitted numbers.)
- **R3 (silent loops are made of holding).** The share of hold digits (0, 3, 6, 9) is **≥ 0.50** across all silent loops, and **≤ 0.45** across all partial loops (both data sets pooled).
- **R4 (runs of Hits).** Over all loops of all primes p < 10,000, the chance that a Hit is followed by another Hit is between **0.35 and 0.45**.
- **R5 (the still point is reached by holding).** Among consecutive Hit pairs that end on the still point j = 2, the share where the last digit was a hold (0 or 9) and the previous Hit was already at j = 2 is between **0.25 and 0.45**.

## Scoring

Each item is scored pass or fail exactly as written, in RESULTS_3.md, failures included.
