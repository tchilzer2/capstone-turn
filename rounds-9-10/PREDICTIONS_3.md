# Family Phase Study, Round 3: The 9-level (predictions written and committed BEFORE any run)

Thomas Michael Chilzer Jr. (ideas: the 3-6-9 gate, the 9-level, the 1/7 families, the 1001 family) · Claude (formalization, code) · 2026-12-25
Follows RESULTS.md (round 1, 8/9) and RESULTS_2.md (round 2, 9/10). Definitions are as in PREDICTIONS.md. Nothing in this file has been computed by code yet. The hand results in A4 were worked by hand only.

## Why this round

Rounds 1 and 2 showed that the 9-level carries new information (it splits 79% of two-state nodes) and that the half-turn leaves one trit fixed (the **still point**). Three questions were left open:
1. Can the still point serve as a lock (a readout)?
2. When does the 9 add information the 6 doesn't?
3. Can the 9-level be read on qubits, as the 6-level's sign was?

## Extra definitions

- On a Hit, **trit** a = (s mod 9)/3 ∈ {0, 1, 2}. **Fixed trit** f = 2 if p ≡ 1 (mod 3), f = 1 if p ≡ 2 (mod 3) (round 1, A3).
- **Centered trit** u = a − f, read as −1, 0 or +1 (mod 3). u = 0 is the still point.
- **Swap sign** of a Hit with u ≠ 0: sign(u) = ±1.
- **Still Hit:** a Hit with u = 0. **Moving Hit:** a Hit with u ≠ 0.
- **Still lock (loop):** a loop of ⟨10⟩ with at least one Hit, where every Hit is a still Hit. **Full still lock:** additionally every tick Hits.
- **Main loop** of p: the loop containing 1 (the plane 1/p).
- **D_k:** the digit sum of the first k decimal digits of r₀/p (D₀ = 0).

Coined terms (not standard in the field): still point, still lock, swap sign, centered trit. Standard terms used: digit sum / casting out nines, Midy's theorem.

## Part A: Theorems (proved by hand before the run; the code must confirm them with zero exceptions)

- **A1 (the gate reads the running digit sum).** For every plane (p, r₀) and tick k:
  s_k ≡ r₀ + p(1 − D_k) (mod 9).
  Proof: r_k = r₀·10^k − p·q_k with q_k = ⌊r₀·10^k / p⌋, which is the number formed by the first k digits of r₀/p, so q_k ≡ D_k (mod 9). Also 10^k ≡ 1 (mod 9). ∎
  Consequences (p⁻¹ taken mod 9):
  - Hit ⇔ D_k ≡ 1 + r₀p⁻¹ (mod 3).
  - Still Hit ⇔ D_k ≡ r₀p⁻¹ + 4 (mod 9).
  - In general u_k ≡ p·(D* − D_k)/3 (mod 3), where D* is the still value r₀p⁻¹ + 4. So **the 9-level measures how far the running digit sum of r₀/p is from one target value, in thirds.**
- **A2 (the half-turn mirrors the trit about the still point).** Under the half-turn s ↦ 3p − s, the centered trit goes u ↦ −u. So the still point stays put, and the swap sign flips, exactly as the class bit does.
  Proof: s = 3a + 9m gives 3p − s = 3(p − a) − 9m, so a′ ≡ p − a (mod 3). With f ≡ −p (mod 3): u′ = a′ − f ≡ 2p − a ≡ −p − a ≡ −(a − f) = −u. ∎
  (In digit terms this is Midy's theorem: across a half-turn, digits become their 9-complements. That part is borrowed and standard.)
- **A3 (10ⁿ + 1 primes are full still locks).** If p = 10ⁿ + 1 is prime (p = 11 and p = 101), the main loop of p is a full still lock: every tick Hits, and every Hit is a still Hit.
  Proof: the loop is {10^k, p − 10^k : 0 ≤ k < n}, and p ≡ 2 (mod 9), so f = 1 and the still value is s ≡ 3 (mod 9). s = p + 10^k ≡ 2 + 1 = 3, and s = 2p − 10^k ≡ 4 − 1 = 3 (mod 9). Both Hit, and both are still. ∎
- **A4 (hand results).**
  - 1/7: Hits on trits 0 and 1 (s = 9 and 12) and never still.
  - 11: the loop {1, 10} is a full still lock (s = 12, 21). The loop {4, 7} is one moving pair (s = 15 on trit 2, s = 18 on trit 0).
  - 2/13: 4 Hits, 2 still (s = 15, 24) and one moving pair (s = 18, 21). All three trits occur.
  - 1/137: 6 Hits in 8, and all 6 are still. So 1/137 is a still lock that is not full.
  - 1/101: 4 Hits in 4, all still (A3).
- **A5 (the 9-level on qubits: a second −1).** Take a node with at least one even-period plane, and let "top" be the planes at the largest 2-adic valuation of the period (round 1 pairing law). Pick a class mask c and a swap mask m over the planes, not both zero. Define the amplitude over ticks t in [0, T):
  g(t) = (−1)^(c·class(t)) · Π over i in m of sign(u_i(t)) on admissible ticks where every plane in m is moving, and 0 otherwise.
  Then g(t + T/2) = σ·g(t), with σ = (−1)^(|c ∩ top| + |m ∩ top|). After the quantum Fourier transform, **the lowest bit of the output frequency equals 1 exactly when σ = −1, with probability 1.**
  The **still indicator** e(t) = 1 on admissible ticks where every plane in m is still (and 0 otherwise) has σ = +1: lowest bit 0 with probability 1.
  So the 9-level carries its own half-turn −1 (the swap sign), and a class flip and a swap flip on the same top plane cancel.
  Proof: from A2 and the round 1 pairing law (top planes take a half-turn; the others take a whole number of turns and don't change). ∎

## Part B: Predictions (real guesses; any may fail)

- **B1 (where still locks live).** Over primes 7 ≤ p < 10,000, count the primes whose main loop is a still lock.
  - **B1a.** Besides 11, 101 and 137, at least 2 more primes have one.
  - **B1b.** Every such prime is ≡ 2 (mod 9). (For p ≡ 2 (mod 3), tick 0 forces this. For p ≡ 1 (mod 3), it's a guess that none occur.)
  - **B1c.** Every such prime has an even period, so it divides some 10ⁿ + 1 (it belongs to the 1001 kind of family).
- **B2 (base 10 doesn't tilt the 9 at scale).** Pooled over all Hits of the main loops of primes 7 ≤ p < 10,000, the share of still Hits is 1/3 ± 0.03.
- **B3 (when the 9 adds information).** In universe U (round 1), the 9-level can't split an N = 2 node with only 2 admissible ticks (N₉ is at most the number of admissible ticks). Prediction: among N = 2 nodes with **at least 4** admissible ticks, the 9-level splits (N₉ > 2) in **at least 90%**.
- **B4 (the swap sign is not a copy of the class bit).** Each moving partner pair has a type: the class bit of its + side. Among main loops of primes 7 ≤ p < 1,000 with at least 2 moving pairs, **at least 50%** contain both types.

## Part C: Qubit tests (simulator only; no IBM hardware time is used)

Same qubit-sized primes as round 2: 11, 101, 73, 137, 17. Use every one- and two-plane node from these with T ≤ 16 (all starts), every swap mask m ≠ 0, and every class mask c (including 0), keeping only amplitude vectors with at least 2 nonzero entries. Duplicate vectors are run once. Same circuit as round 2: state preparation, QFT, measure.
- **C1 (theorem A5, exact statevector).** 0 exceptions, for both the swap-sign states and the still-indicator states.
- **C2 (prediction).** On the noisy FakeBrisbane simulator, the lowest bit is correct in **at least 85%** of shots, averaged over the swap-sign circuits.
- **C3 (prediction).** The still-indicator circuits read lowest bit 0 in **at least 85%** of shots on average.

## Scoring

Each of A1–A5, B1a–B4 and C1–C3 is scored pass or fail exactly as written. Results go in RESULTS_3.md, failures included. Any finding made after the run is marked exploratory.
