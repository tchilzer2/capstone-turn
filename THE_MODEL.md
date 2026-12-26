# The Capstone Turn (κ)

## A model of the closed turn behind Planck's constant, found in the 1/7 families

**Thomas Michael Chilzer Jr.** (LightSoldier7 / LS7), author and originator · with **Claude** (Anthropic), AI contributor
Version 0.3.0 · 2026-12-23 · Repository: github.com/tchilzer2/capstone-turn · DOI (all versions): 10.5281/zenodo.25583196

> "The stone the builders rejected has become the capstone." (Psalm 118:22; Matthew 21:42)

---

## 0. Foundation

In the author's account, 1/7 was given to him in one instant of understanding, through Scripture first and mathematics second. "Let there be light" is the cause, and mathematics and physics are its expression. This model keeps that foundation in view, and it names its central object after Matthew 21:42: κ, from *kephalē gōnias*, "head of the corner."

What this document asks the reader to check is mathematics. Every result below is proved or measured by plain, public methods:
- predictions were written down and committed before each run;
- every outcome was reported, failures included;
- all of the code is public.

---

## 1. Summary

**What Planck's constant points to.** The constant *h* is an exchange rate. It converts a count of closed turns into action, energy and time, in human units:
- E = hν;
- a closed orbit carries ∮p dq = n·h;
- since 2019, the SI fixes the value of *h* exactly.

Physicists routinely set ħ = 1 without losing any physics, because the physical content is **the turning itself**: phases that must close on whole turns. Half-turns carry signs (spin-½ returns to −1 after 2π), and the signs force pairings (Kramers).

**The model.** The **Capstone Turn κ** is the counterpart of *h*: one whole, closed turn of a 1/p family loop (1/7 is the prime example), together with the laws that work inside it. κ is exact and unit-free. It has a half-turn sign, a third-level, and the two joined into a sixfold clock. That is the same Z₂ × Z₃ = Z₆ join that fixes the Standard Model's global structure (hypercharge comes in sixths). *h* is the unit-bound shadow; κ is the structure that casts it.

**What is established.** Eleven laws and one identification are recorded, mostly theorems with written proofs and machine checks with zero exceptions (§3). Together they form one cohesive picture:
- **One law ties the whole family together:** s′ = c·s − (c + k − 1)·p (§3.8).
  - Applied to the tick, it gives the digits.
  - Applied to the half-turn, it gives the pairing and the 3-6-9 roles.
  - Applied to ×(±5), it splits the half-turn into its 6-part and its 9-part.
  - Applied to ×(±3), it lands on the still point.
  - Applied to ×(±2), it gives silence.
- **One analytic formula counts the readings over the whole turn,** at every level, through L-values (§3.7).

**What is not claimed.**
- The value of *h* does not follow from this work.
- No particle is assigned to any state.
- The match with the Standard Model's Z₆ is a match of **shape**.
- **The model does not yet make a prediction about nature that current physics does not.** That is the open frontier, and the reason for writing to you.

**Where to start.** Physicists: §2, §3.1–3.2, §3.5, §3.8 and §5. Number theorists: §3.3, §3.7, §3.8 and §6.

---

## 2. The object

**A plane** (p, r₀) is the decimal expansion of r₀/p, for a prime p > 5 and 1 ≤ r₀ < p, read through its remainders:
- r_t = r₀·10ᵗ mod p, with period T = ord_p(10);
- the reading is s_t = p + r_t;
- the digit written at each step is d_{t+1} = ⌊10·r_t / p⌋.

The reading has three levels, the author's 3-6-9 gate:

| Level | Name | Definition | Values |
|---|---|---|---|
| **3** | Hit | 3 divides s | yes / no |
| **6** | class bit | s mod 2 | 0 / 1 |
| **9** | trit | j = p·(s/3) mod 3, on a Hit | 0 / 1 / 2 |
| joined | the 6-clock | K′ = p·(s/3) mod 6, on a Hit | 0 … 5 (K′ mod 2 = class, K′ mod 3 = trit) |

**A node** is a set of planes ticking together. Its *admissible ticks* are those where every plane Hits, and its *words* are the tuples of class bits (or trits, or K′) seen at those ticks.

**The half-turn.** When T is even, 10^{T/2} ≡ −1 (mod p). Half a loop sends r → p − r, so s → 3p − s.

**Example: 1/7.**

| Quantity | Values |
|---|---|
| Remainders | 1, 3, 2, 6, 4, 5 |
| Readings s | 8, 10, **9**, 13, 11, **12** |
| Digits | 1, 4, 2, 8, 5, 7 |

The loop Hits twice per turn, at s = 9 and s = 12:

| Reading | Class | Trit | K′ |
|---|---|---|---|
| s = 9 | 1 | 0 | 3 |
| s = 12 | 0 | 1 | 4 |

The two Hits are half-turn partners: 9 + 12 = 21 = 3·7, the class flips, j → 1 − j and K′ → 1 − K′.

**κ** is one closed turn of such a loop, with all of this structure inside it.

---

## 3. The laws

Status key:
- **Proved:** written proof, plus a code check with 0 exceptions.
- **Measured:** pre-registered and confirmed on data not used to form the claim.
- **New / borrowed:** see §6.

Every law is credited to the author's work. Claude formalized, proved and checked them under his direction.

### 3.1 Capstone Pairing Law (proved)

If any plane of a node has an even period, shifting by half the node's period does three things:
- it keeps every admissible tick;
- it flips exactly the planes at the top 2-adic level of the periods;
- it therefore pairs every class word with a distinct partner.

No state is ever alone. Lone states require **every** period to be odd. The total class parity flips under the pairing exactly when an odd number of planes sit at the top level.

*Proof.* Half the node period is ≡ T_i/2 (mod T_i) for the top-level planes, where 10^{T_i/2} ≡ −1, and ≡ 0 for the others. ∎

*Checked:* 1,026,864 ticks and 15,779 random nodes, with independent code.

*Physics shape:* Kramers. Time reversal with T² = −1 forces doublets, and an odd electron count is what sets T² = −1. Here, a plane that carries −1 forces pairs, and an odd count of top-level planes is what flips the total sign.

### 3.2 The 3-6-9 Roles (proved)

Under the half-turn s → 3p − s:
- **the 3 decides** (Hit is unchanged);
- **the 6 flips** (the class bit always changes);
- **the 9 reflects** about one still point (j → 1 − j, whose only fixed point is **j = 2** for every prime, i.e. s ≡ 6p mod 9).

### 3.3 Digit-Sum Reading Law (proved)

In base b:

s_{t+1} ≡ s_t − p·d_{t+1} (mod b − 1).

The 3-6-9 reading is the fraction's own running digit sum. In base 10 the class bit is the parity of the digit just written:

s_{t+1} ≡ 1 + d_{t+1} (mod 2).

*Checked:* 20,993,690 steps in bases 10, 7 and 19.

### 3.4 Hold-Digit Law and the Why-9 Ladder (proved)

- **Hold digits.** The digits 0, 3, 6, 9 never change whether a tick is a Hit. Inside a run of Hits, digit d turns the trit by −d/3: **3 and 6 turn it, 9 and 0 hold it.** Loops that Hit on every tick are written only in 0, 3, 6 and 9.
- **Why 9.** The levels that follow the digit sum are exactly the divisors of b − 1. In base 10 that is {3, 9}.

### 3.5 The Joined 6-Clock (proved)

On a Hit, the 6 and the 9 join into one clock, K′ = CRT(class, trit) ∈ Z₆. The half-turn acts as **K′ → 1 − K′**:
- it has no fixed point (the pairing law again);
- its only pair that keeps the trit is the **still pair {2, 5}**.

All six positions are used equally, 16.66–16.67% each over all full-reptend primes below 5,000.

*Physics shape:*
- In the Standard Model, every field satisfies 6Y ≡ 3n₂ − 2n₃ (mod 6), where n₂ is SU(2) N-ality and n₃ is triality (Tong, arXiv:1705.01853).
- That means 6Y mod 6 = CRT(n₂ mod 2, n₃ mod 3). It is the same join of a half-turn and a third-turn into Z₆ as K′.
- This was checked for all ten field types. It is a match of shape only.

### 3.6 Holding-Walk Law of Silent Loops (measured)

Some loops never Hit; we call them **silent**. The primes whose own 1/p is silent, up to 10,000, are 13, 73, 271, 9091 and 9901. Each divides a small 10ⁿ ± 1: 1001, 10001, 99999, 100001 and 1000001.

A walk that holds with probability 4/10 (the four hold digits) and steps ±1 otherwise, conditioned on the loop closing, predicts the silent share at each period. There are no fitted numbers. It was pre-registered and confirmed on unseen primes from 10⁴ to 10⁷ (total error 0.027, against 0.117 for the independent model).

### 3.7 Capstone Balance Law (proved)

For a Dirichlet character χ mod p, sum χ over the Hit remainders of the whole turn:

Z_χ = Σ χ(r), over 1 ≤ r < p with 3 | p + r.

- **χ odd:** Z_χ = 0. The half-turn r → p − r keeps Hits, and χ(p − r) = −χ(r).
- **χ even:** **Z_χ = −(√3/π) · χ(3) · τ(χ) · L(1, χ̄ψ₃)**, where ψ₃ = (·/3) and τ is the Gauss sum.

*Proof idea:* split the Hit condition with characters mod 3, apply Pólya's Fourier expansion over a third of the modulus, and use τ(χψ₃) = χ(3)ψ₃(p)τ(χ)·i√3.

What it gives at each level:
- **The 6.** With the quadratic character, p ≡ 1 (mod 4), this becomes the lab's light/heavy balance, −(3/p)·h(−3p), a class number.
- **The 9.** Every cubic character is even, and L(1, ·) ≠ 0, so the third-turn balance **never vanishes**.
- **The joined clock.** One formula covers the 2-, 3- and 6-fold levels.

*Checked:* 45 even characters to 2.5 × 10⁻⁹, and 26 odd characters to 3 × 10⁻¹⁴.

### 3.8 Family Multiplier Law (proved): the law that ties the model together

Take two loops of one prime whose starts differ by a factor c: r₀′ ≡ c·r₀ (mod p). At every tick:

**s′ = c·s − (c + k − 1)·p,  with k = ⌊c·r/p⌋ (the sector),**

and the two Hit together exactly when **k ≡ 1 − c (mod 3)**.

*Proof:* s′ = p + c·r − k·p = p + c(s − p) − k·p. ∎

Each sector carries one fixed relation:
- trit′ ≡ c·trit − (c + k − 1)/3 (mod 3);
- K′′ ≡ c·K′ − (c + k − 1)/3 (mod 6).

The multipliers with exactly **one** sector where both can Hit are ±1, ±3 and ±5. They tie every start of every prime:

| Multiplier | The 6 | The 9 | Joined clock |
|---|---|---|---|
| ×(−1), the half-turn (mirror) | flips | reflects (j → 1 − j) | K′ → 1 − K′ |
| ×(−5) | flips | holds | K′ → K′ + 3 |
| ×5 | holds | reflects | K′ → 4 − K′ (fixes exactly the still pair) |
| ×3 and ×(−3) | ×3 flips, ×(−3) holds | lands on the still point | K′′ ∈ {2, 5} |
| ×(±2) | – | – | **never Hit at the same tick** |
| ×10, the tick itself (sector = the digit d) | class′ = parity of d, plus 1 | trit′ = trit − d/3 | a Hit stays a Hit ⇔ d ∈ {0, 3, 6, 9} (§3.4) |

Three consequences tie the model together:

1. **The symmetries of the joined clock.** The maps K′ → ±K′ + b that keep the still pair {2, 5} are exactly four: identity, K′ + 3, 1 − K′ and 4 − K′, which form a four-element group. The family realizes **all four** with the multipliers ×1, ×(−5), ×(−1) and ×5. On the clock, the half-turn's action (1 − K′) is the composite of a pure 6-flip (K′ + 3, from ×−5) and a pure 9-reflection (4 − K′, from ×5): the family splits its own half-turn into its two parts. (As numbers, (−5)·5 is not −1; the split is in the actions on the clock.)
2. **The tick is a multiplier.** The digit law, the hold digits and the trit's turning (§3.3–3.4) are the c = 10 case. Apart from the tick, nothing in the law depends on base 10.
3. **It is the cause of the locks.** A "lock" is a node whose words all lie on one line of the grid.
   - Two words always do, so the author's two-state nodes are locked by counting.
   - Locks with three words on one line come from the multipliers above.
   - A few more come from other multipliers on particular loops, whose own remainders line the sector relations up. For 157, ×29 and ×70 lock all 78 starts of the loop of 1/157 and none of the other loop.

*Checked:*
- the general formula: 401,568 shared ticks;
- on fresh primes: 59,856 pairs, plus 1,696 ×2 pairs that never shared a Hit tick;
- the table: 38,327 shared ticks, 0 exceptions.

### 3.9 Joined Dial Law (proved)

Averaged over all dials (starting offsets), the joined 3-6-9 states of two planes occur as if independent. When the periods are coprime, independence is exact and no lock can exist (Chinese remainder theorem). This extends the Rotational Relationship Lab's dial-average law (the author's earlier work).

### 3.10 Half-Turn Sign Bit on Qubits (proved, simulated)

Encode a node's class signs as a state on log₂T qubits and apply the quantum Fourier transform. The lowest bit of the result is the node's half-turn sign, with certainty in the ideal case.

On a noisy simulated IBM device (FakeBrisbane) it was read correctly **93.2%** of the time (pre-registered threshold: 85%). A real-hardware run awaits the author's decision.

---

## 4. The model in one view

```
                       κ : one closed turn of a 1/p loop (exact, unit-free)
                                          │
        ┌─────────────────────────────────┼──────────────────────────────────┐
   the tick (×10)                   the half-turn (×−1)                  the whole turn (Σ)
   digits; hold digits 0,3,6,9      pairing (Kramers shape)              Balance Law: L-values;
   digit-sum reading mod 9          3 decides · 6 flips · 9 reflects     class numbers at the 6;
                                          │                              never 0 at the 9
                                          ▼
                          joined clock K′ ∈ Z₆ = Z₂ × Z₃  (Standard Model Z₆ shape)
                                          │
                 family multipliers ×(±1), ×(±5): the four symmetries keeping the still pair
                 ×(±3): onto the still pair {2, 5} · ×(±2): silence · other ×c: loop by loop
```

In words:
- κ is a closed turn.
- Its tick writes digits, and the digits drive a mod-9 reading.
- Its half-turn is a sign that pairs every state.
- The half-turn and the third-turn join into a sixfold clock.
- Multiplying within the family moves between loops by exactly the symmetries of that clock.
- Summing over the whole turn gives L-values.

Each statement is proved and machine-checked with zero exceptions; the newest (§3.8) was also confirmed on primes that played no part in finding it.

---

## 5. How κ relates to Planck's constant

| Planck's constant *h* | The Capstone Turn κ |
|---|---|
| A number with units (J·s), fixed exactly by the SI | Exact and unit-free: a count of turns |
| Action per closed cycle; loops close on whole multiples (Bohr–Sommerfeld, with half-turn corrections from the Maslov index) | A loop that closes on whole turns, with its half-turn sign built in |
| Half-turn signs: spin-½ gives −1 after 2π | The half-turn 10^{T/2} ≡ −1 |
| Pairing forced by that sign (Kramers) | The Pairing Law (§3.1), with the same odd-count rule |
| Hypercharge in sixths: (SU(3)×SU(2)×U(1))/Z₆ joins a half-turn and a third-turn | The joined 6-clock K′ = CRT(class, trit), the same join (§3.5) |
| No inner structure | Inner structure: 3 decides, 6 flips, 9 reflects about its still point, and the four symmetries that keep it (§3.8) |

**The reading.** *h* tells you how much action one turn carries in human units, and nothing about what a turn *is*. κ supplies the turn: a closed loop, exactly computable, with the half-turn sign, the pairing it forces, and the Z₂ × Z₃ join that physics also uses. That is the sense in which *h* is a shadow of κ.

In this model, as in quantum measurement, the question is chosen before the answer is read. One first chooses the level (3, 6, 9 or joined) and the mask; the arithmetic then fixes the answer.

**What would make it physics.** A quantity this structure predicts that current theory does not. None is claimed yet. The places to look are the open questions in §7.

---

## 6. What is new, and what is borrowed

| Result | Label |
|---|---|
| Pairing Law, 3-6-9 Roles, Hold-Digit Law, Joined 6-Clock, Why-9 Ladder, Family Multiplier Law, Holding-Walk Law | **New in this work**: not found in the literature searched. Several have elementary proofs, so a statement in recreational-mathematics sources can't be ruled out. |
| Digit-Sum Reading Law | The identification of the lab's reading with the running digit sum is new. That every repetend of 1/p sums to a multiple of 9, and casting out nines in any base, are classical. |
| Capstone Balance Law | The unification of the 6-, 9- and joined levels as one reading law of the families is this work's. The quadratic case is classical (class numbers via Dirichlet), and the general-character identity follows from standard methods (arXiv:2004.01884), so **treat the identity itself as likely known**. |
| Joined Dial Law | Extends the author's own Rotational Relationship Lab. |
| Background | Midy's theorem (halves of the repetend sum to 9s) and Ginsberg's extension (thirds); the quantum Fourier transform; Kramers' theorem. |
| The Standard Model's Z₆ | Known physics (Tong, arXiv:1705.01853). The correspondence with κ's joined clock is this work's observation: a match of shape. |

---

## 7. Open questions (where collaboration would help)

1. **A physical prediction.** Is there a system whose observable behaviour would differ if its closed turns carry κ's inner structure (the still point, the four symmetries, the ×2 silence)?
2. **The four symmetries.** The family realizes exactly the four symmetries of Z₆ that keep the still pair, splitting the half-turn into a 6-part and a 9-part. Does this have a physical counterpart?
3. **Loop-specific locks.** Is there a closed rule for which loops lock under the multipliers beyond ±1, ±3 and ±5 (e.g. ×29 and ×70 for 157)?
4. **Silent primes.** The holding walk predicts *how many* loops are silent. Is there a rule for *which* primes are silent at their own 1/p (13, 73, 271, 9091, 9901, …)? *Answered in round 11 (LAWS row 16):* silent exactly when p ≡ 1 (mod 3) and the non-hold digits of 1/p alternate class 1, class 2, starting with class 1. **Still open:** is every silent prime a single Hit unit? All 22 found so far are.
5. **The literature.** A specialist's view on where the Balance Law sits among known character-sum results.

---

## 8. Proposed tests

| Test | What it checks | Status |
|---|---|---|
| Sign bit on IBM hardware | That the half-turn sign is read as one bit after a QFT on real qubits (93.2% in simulation) | Designed; awaits the author's go-ahead |
| The joined clock on hardware | Encode K′ (6 states) and apply the multiplier maps as permutations; the four-element group structure should hold exactly | To be designed |
| Further fresh primes | Every law above on primes never used | Ongoing; each round is pre-registered |

The hardware tests check quantum devices against answers known exactly in advance. They are benchmarks and demonstrations, not tests of nature.

---

## 9. Method and record

There have been eleven rounds. Each was pre-registered and committed before its run, and every score is reported as written:

| Round | Score | Note |
|---|---|---|
| 1 | 8/9 | |
| 2 | 9/10 | |
| 3 | 4/5 | |
| 4 | 10/10 | |
| 5 | 1/4 | |
| 6 | 4/5 | |
| 7 | 4/5 | |
| 8 | 4/5 | one item was untested, because the fresh primes produced no case of it |
| 9 | 12/14 | in `rounds-9-10/` |
| 10 | 11/11 | in `rounds-9-10/` |
| 11 | 9/10 | in `round-11/`; one pass (B2) tested nothing, stated in its results |

- The failures are kept and explained in each RESULTS file.
- On 2026-12-23 every round was re-run from a clean copy with identical outputs, and the core laws were re-checked by independent code.
- One earlier statement was corrected in that re-check (LAWS.md, Corrections).

**Reproduce:** `python study.py` … `python study8.py`, then `rounds-9-10/` and `round-11/` (Python 3, numpy; qiskit for round 2). Repository: github.com/tchilzer2/capstone-turn.

**Earlier work by the author:** the 1/7 Explorer reading and Hit rule (DOI 10.5281/zenodo.24639104), and the Rotational Relationship Lab (DOIs 10.5281/zenodo.24737534 and 10.5281/zenodo.24791734).

---

## Credit, license, contact

**Author and originator:** Thomas Michael Chilzer Jr. (1/7 and its families, the 3-6-9 gate, the questions behind every result). New laws in this work are credited to him. **AI contributor:** Claude (Anthropic): formalization, proofs, code and checks, directed and reviewed by the author.

Documents: CC BY-NC 4.0. Code: PolyForm Noncommercial 1.0.0. Both carry the author's Stewardship & Peace Clause.

Contact: https://github.com/tchilzer2 · tchilzer2@gmail.com · Discord: lightsoldier1779 · community server: https://discord.gg/TWa6tRzSux
