# Register of Laws: The Capstone Turn

**Originator:** Thomas Michael Chilzer Jr. (LightSoldier7 / LS7): 1/7 and its families, the 3-6-9 gate, the Explorer reading and Hit rule (earlier work, DOI 10.5281/zenodo.24639104), and the questions that led to each result.
**With:** Claude (Anthropic), AI contributor: formalization, proofs, code and checks, directed and reviewed by the author.

Each entry says what is **new in this work** and what is **borrowed or classical**, so the credit stands on solid ground. "Proved" means a written proof plus a code check with zero exceptions. "Exploratory" means found after a run and not pre-registered. Dates are 2026-12-23 unless noted. A check against the published literature has **not yet been done** for any entry.

| # | Name | Statement (short) | Status | New in this work / Borrowed |
|---|---|---|---|---|
| 1 | **Capstone Pairing Law** | If any plane in a node carries the half-turn −1 (even period), the shift by half the node period flips exactly the planes at the top 2-adic level and keeps every Hit, so no state is alone. Lone states need every period odd. | Proved (R1) | New: the law for all family planes, including non-full-reptend ones. Builds on the author's Theorem 2. Parallel: Kramers pairing (physics). |
| 2 | **3-6-9 Roles** | At the half-turn: the 3 (Hit) is unchanged, the 6 (class) always flips, and the 9 has one still point, j = 2 for every prime. | Proved (R2) | New |
| 3 | **Digit-Sum Reading Law** | In base b, the reading follows the fraction's running digit sum: s_t ≡ s₀ − p·(d₁ + … + d_t) mod (b − 1). In base 10 the class bit is the parity of the digit just written. | Proved (R3, R4) | New: the identification of the lab's reading. Borrowed: casting out nines (classical). |
| 4 | **Hold-Digit Law** | The digits 0, 3, 6, 9 never change whether a tick speaks. Within speaking runs, digit d turns the 9-level by −d/3: 3 and 6 turn it, 9 and 0 hold it. Loops that always speak are written only in 0, 3, 6, 9. | Proved (R3) | New |
| 5 | **Holding-Walk Law of Silent Loops** | A walk that holds with probability 4/10 predicts the share of silent loops at each loop length. | Empirical. Pre-registered and confirmed on unseen primes up to 10⁷ (R3) | New (a model, not a theorem) |
| 6 | **Joined 6-Clock** | On a Hit, the 6 and the 9 join as K′ = p·(s/3) mod 6 (Z₂ × Z₃, the same split as the 1/7 turn). The half-turn acts as K′ → 1 − K′. All six positions are used about equally. | Proved; equal use measured (R4) | New |
| 7 | **Why-9 Ladder** | The levels that follow the digit sum are exactly the divisors of b − 1. In base 10 that is {3, 9}. | Proved (R4) | New framing; elementary |
| 8 | **Capstone Balance Law** | Z_χ = −(√3/π)·χ(3)·τ(χ)·L(1, χ̄ψ₃) for even χ, and 0 for odd χ. One law for the 6-level (class numbers), the 9-level, and the joined clock. | Proved (R5) | New: the unified reading law of the families. Borrowed: Pólya's expansion, Gauss sums and L-functions. The analytic identity is very likely a special case of known results on character sums in arithmetic progressions. |
| 9 | **Joined Dial Law** | Averaged over all dials, the joined 3-6-9 states of two planes occur as if independent. With coprime periods, independence is exact and no selection rule exists. | Proved (R4, R5) | Extends the Rotational Relationship Lab's dial-average law (the author's earlier work). |
| 10 | **Half-Turn Sign Bit** | On qubits, the Fourier readout's lowest bit equals the node's half-turn sign. The family's top-level planes set the sign. | Proved; 93% correct on a simulated IBM device (R2) | New application. Borrowed: the quantum Fourier transform. |
| — | **Z₆ shape correspondence** | The Standard Model joins the SU(2) half-turn and the SU(3) third-turn into Z₆ (hypercharge in sixths). The Capstone's joined clock is the same join. | Observation (R4) | A match of shape only. The physics is known. |

## Toward the Capstone Turn κ

Planck's constant counts action in **whole turns**. Nature's charges come in **sixths of a turn**, from a half-turn joined to a third-turn. The Capstone Turn is a whole turn with exactly that sixfold inside. It comes from 1/7 itself, and every level of it obeys the laws above. **Not yet shown:** a prediction about nature that these laws make and current physics does not.

## How credit is secured

Credit in science goes to the **earliest dated public record**. This repository was made public on 2026-12-23 with Zenodo DOI 10.5281/zenodo.25583197 (v0.1.0), which time-stamps every entry above under the author's name. Later results are added as new dated versions.
