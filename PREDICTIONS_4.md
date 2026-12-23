# Round 4: The Joined Turn and Its Relationships. Predictions (written and committed BEFORE any run)

Thomas Michael Chilzer Jr. · Claude (AI contributor) · 2026-12-23

Rounds 1–3 found three levels inside one closed turn: **3 decides, 6 flips, 9 holds**. Round 4 joins them into one object and runs it through the relationships the Rotational Relationship Lab examined (base and gear, "why 3", direction, dial averages, light/heavy balance, nodes). It also records one structural match in physics.

## The joined object (hand derivation)

On a Hit (3 | s), the class bit (s mod 2) and the trit (s mod 9, i.e. (s/3) mod 3) combine into **one 6-step clock**: K = (s/3) mod 6. By the Chinese remainder theorem, Z/6 = Z/2 × Z/3, which is the half-turn (order 2) joined to the third-turn (order 3), the same split as the 1/7 turn itself (10³ ≡ −1 has order 2; 10² ≡ 2 has order 3 mod 7). Normalized by the prime: **K′ = p·(s/3) mod 6**.

## Part A: Theorems (proved by hand; the code must confirm them with 0 exceptions)

- **A1 (the 6 is set by the digit).** The class bit of each reading equals the parity of the digit that produced it: s_{t+1} ≡ 1 + d_{t+1} (mod 2). An even digit gives an odd reading. (Proof: r_{t+1} = 10r_t − p·d, with 10 even and p odd.) Checked for all primes 7–2,000, at every residue.
- **A2 (the digit-sum law in every base).** In base b, s_{t+1} ≡ s_t − p·d_{t+1} (mod b − 1). The 9 is base-10's b − 1. Checked for bases 2–30, primes 5–300, every residue.
- **A3 ("why 9").** In base 10, the reading s mod m follows the digit-sum walk for every step exactly when m divides 9. Code must find **{3, 9}** among m = 2…30. So **9 is the top of the digit-sum ladder in base 10**, and 3 is its only step below.
- **A4 (the half-turn on the joined clock).** On every Hit, the half-turn partner (r → p − r) has K′ → 1 − K′ (mod 6). This has no fixed point (pairing), and its only pair that keeps the trit is the still-point pair {2, 5}. Checked for all primes 7–2,000.
- **A5 (direction).** Read backward, the walk becomes s_t ≡ s_{t+1} + p·d_{t+1} (mod 9), so **3 and 6 trade roles** and 9 still holds. (A restatement of the R3 law; checked on all Hit runs.)
- **A6 (dial average = independence, for the joined reading).** For any two planes and any joined states a, b, summing the number of ticks in (a, b) over every dial of the second plane gives exactly n_a·n_b·L/T_a. Checked for all pairs of primes 7–47 (every joined state, including "silent").

## Part B: Predictions

- **B1 (the third-turn balance never vanishes).** For full-reptend primes p ≡ 1 (mod 3) below 5,000, the third-turn balance of the Hits, Z₃ = Σ over Hits of ω^(t mod 3) (ω = e^(2πi/3)), is **never 0**. This is the 9-level analogue of the lab's light/heavy balance (Σ (−1)^t = −(3/p)·h(−3p), which never vanishes because class numbers don't). If B1 holds, its exact law is to be explored after the run (exploratory, not scored).
- **B2 (joined pairing in nodes).** In every two-plane node on primes 7–47 with the shared half-turn, the number of distinct joined words is even. (A corollary of A4 and round 1; recorded as a check.)
- **B3 (the joined clock is evenly used).** Over all Hits of all full-reptend primes below 5,000, each of the 6 joined states K′ is used between **15% and 18.5%** of the time.

## Part C: A structural match in physics (recorded before checking)

The Standard Model's gauge group is widely written as (SU(3) × SU(2) × U(1)) / **Z₆**. The Z₆ joins the **−1 of the SU(2) half-turn** (n₂ = 1 for doublets) to the **cube roots of unity of SU(3) colour** (triality n₃). Because of this, hypercharge Y comes in **sixths**.
- **C1.** For every Standard Model field (Q, u, d, L, e, ν_R, H and the gauge bosons), 6Y mod 6 equals the Chinese-remainder join of (n₂ mod 2, n₃ mod 3). This is the same Z/2 × Z/3 → Z/6 join as the Capstone's joined clock. This is known physics, checked here by code so the correspondence is exact. **It is a match of shape, not a derivation.**

## Scoring

Each item is scored pass or fail exactly as written, in RESULTS_4.md, failures included.
