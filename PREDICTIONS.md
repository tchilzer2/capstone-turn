# Family Phase Study: Predictions (written and committed BEFORE any run)

Thomas Michael Chilzer Jr. (ideas: the March 2026 notebook, the 3-6-9 gate, the 1/7 families, "Planck is a shadow") · Claude (formalization, code)
Date: 2026-12-23

## Why this study

This is step 2 of the "Planck is a shadow" path (see ../early-work-review/PLANCK_SHADOW_EXTRACTION.md). In physics, the half-turn sign −1 of spin-½ forces **Kramers pairing**: every state has a distinct partner, so no state stands alone. In the lab, every plane has a −1 at its half-turn, and Theorem 2 says nodes can't be singletons. This study asks three things:
1. Does the lab's pairing behave like Kramers pairing, appearing exactly when the −1 is shared and vanishing when it isn't (as Kramers pairing vanishes for integer spin)?
2. Does the 9-level of Thomas's 3-6-9 gate (never used before) carry new information?
3. What do the 1/7 family planes (7, 11, 13 and others that aren't full-reptend) do?

## Definitions (same reading as the published lab)

- A **plane** is (p, r₀), with p a prime ≥ 7 and r₀ any nonzero residue mod p. Its remainders are r(t) = r₀·10^t mod p, in {1..p−1}, with period T_p = ord_p(10). The start r₀ covers both the lab's dial (offset) and the coset choice (the "seed": 1/13 vs 2/13). Full-reptend planes with r₀ = 10^d are exactly the lab's planes at dial d.
- **Reading** s = p + r. **Hit:** 3 | s. **Class bit:** s mod 2 (the same as 6 | s on a Hit). **9-trit:** (s mod 9)/3 ∈ {0,1,2} on a Hit.
- **Node:** a list of planes; T = lcm of their periods. Admissible ticks are the t in [0, T) where every plane Hits. N = the number of distinct class words; N₉ = the number of distinct (class, trit) words.
- **Shared half-turn condition (SH):** every plane's period is even, with the same 2-adic valuation (so T/T_p is odd for every plane).

## Part A: Theorems (derived by hand before the run; the code must confirm them with zero exceptions)

- **A1 (Kramers-type pairing).** If SH holds, then t ↦ t + T/2 maps admissible ticks to admissible ticks, and flips every class bit. So the set of class words is closed under complement and contains no self-complementary word, which makes **N even**.
  Proof: T/2 ≡ T_p/2 (mod T_p) because T/T_p is odd; 10^(T_p/2) ≡ −1 (mod p), so r ↦ p − r and s ↦ 3p − s. 3 | s ⇔ 3 | 3p − s, and the parity flips because 3p is odd.
- **A2 (total-parity count rule).** Under SH, the XOR of all class bits at t + T/2 equals the XOR at t, plus k mod 2 (k = the number of planes). So the partners are told apart by total parity **iff k is odd**, the same count rule as Kramers (an odd number of spin-½ particles).
- **A3 (self-paired trit).** Under the half-turn, s mod 9 maps to 3p − s mod 9. For p ≡ 1 (mod 3), trit 2 (s ≡ 6 mod 9) maps to itself and trits 0 ↔ 1 swap. For p ≡ 2 (mod 3), trit 1 maps to itself and 0 ↔ 2 swap.
- **A4 (family hand results).** p = 13: r₀ in ⟨10⟩ = {1, 10, 9, 12, 3, 4} gives **zero Hits**; r₀ in the other coset {2, 7, 5, 11, 6, 8} gives **4 Hits in 6**. p = 11: **every tick Hits** (for both r₀ in {1, 10}), and the class bit alternates. p = 7: 2 Hits in 6 for every r₀.

## Part B: Predictions (real guesses; any may fail)

Universe U: all nodes of **two planes** (p, r₀), (q, r₀′) with 7 ≤ p ≤ q < 50 (all primes in that range, full-reptend or not), every r₀ and r₀′ (when p = q, unordered with r₀ ≠ r₀′), plus all **one-plane** nodes.

- **B1 (pairing vanishes without the shared −1).** Among U-nodes that FAIL SH and have N ≥ 1, an odd N occurs in **at least 5%**. (Under SH, odd N occurs in 0%, by A1.)
- **B2 (singletons exist only off SH).** N = 1 occurs at least once in U, and every N = 1 case fails SH.
- **B3 (the 9-level carries new information).** Among U-nodes with N = 2, the 9-trit splits the states (N₉ > 2) in **at least 50%**.
- **B4 (the 9-level keeps the pairing).** Under SH, N₉ is also always even. (This doesn't follow from A1 alone: it needs the partner's (class, trit) word to differ, and it does, because the class flips. So it is in fact a corollary; recorded as a check.)
- **B5 (family three-plane nodes).** Over all (7, r₀), (11, r₀′), (13, r₀″) nodes: N ∈ {0, 2} only; N = 0 whenever the 13-plane uses the ⟨10⟩ coset; and **at least half** of the nodes whose 13-plane uses the other coset are two-state (N = 2).

## Scoring

Each of A1–A4 and B1–B5 is scored pass or fail exactly as written. Results go in RESULTS.md, failures included.
