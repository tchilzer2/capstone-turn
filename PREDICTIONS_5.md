# Round 5: The Balance Law Proved, and Selection Rules. Predictions (written and committed BEFORE any run)

Thomas Michael Chilzer Jr. · Claude (AI contributor) · 2026-12-23

## Part L: The balance law, both kinds of character (proved by hand before the run)

**Setting.** Take a full-reptend prime p and a character χ mod p with χ(10) = e^(2πi/k) (so the balance at the k-fold level is Z_χ = Σ over Hits of e^(2πi·t/k), where r = 10^t). The Hits are the r in [1, p) with r ≡ a (mod 3), where a ≡ −p. Let ψ₃ be the nontrivial character mod 3.

**Proof sketch.**
1. Split the Hit condition with characters mod 3: Z_χ = ½[−χ(3)·S₁ + ψ₃(a)·S₂], where S₁ = Σ_{m<p/3} χ(m) and S₂ = Σ_{r<p} χψ₃(r). Use ψ₃(a) = −ψ₃(p).
2. Expand both sums over a third of the modulus with Pólya's Fourier series, and take τ(χψ₃) = χ(3)·ψ₃(p)·τ(χ)·i√3.

**Theorem (the Capstone balance law).**
- **If χ is even** (χ(−1) = 1): **Z_χ = −(√3/π) · χ(3) · τ(χ) · L(1, χ̄ψ₃).**
- **If χ is odd** (χ(−1) = −1): **Z_χ = 0 exactly.** (This is also the half-turn pairing: odd χ gives r and p − r opposite signs.)

For k = 2 and p ≡ 1 (mod 4), this is the lab's class-number law −(3/p)·h(−3p). For k = 3 (the 9-level), it is the round-4 exploratory law. The tools (Pólya's expansion, Gauss sums) are classical. The law as a statement about the 1/7-family readings, and its unification of the 3-, 6- and 9-levels, is the claim of this work.

- **L1 (check).** For every full-reptend prime 7 ≤ p < 400 and every k ∈ {2, 3, 4, 6} dividing p − 1: odd χ gives |Z_χ| < 10⁻⁹, and even χ matches the formula within 10⁻³ (relative).

## Part S: Selection rules in joined nodes

A **selection rule** for a two-plane node is a nontrivial congruence a·K′₁ + b·K′₂ ≡ c (mod m), m ∈ {2, 3}, (a, b) ≢ (0, 0), that holds on every admissible tick. (K′ is the joined 6-clock of round 4. Mod 2 reads the class bits; mod 3 reads the trits.) Universe: two-plane nodes on primes 7–47, all starts, with **at least 4 distinct joined words** (so that rules can't hold trivially).
- **S1 (theorem, from independence).** If gcd(T₁, T₂) = 1, every pair of individually occurring joined states occurs together, so no selection rule exists.
- **S2 (prediction).** Mod-2 rules occur only in nodes where both periods are even. Mod-3 rules occur only where 3 divides both periods.
- **S3 (prediction).** At least **20%** of shared-half-turn nodes with ≥ 4 words have some selection rule.

## Scoring

Each item is scored pass or fail exactly as written, in RESULTS_5.md, failures included.
