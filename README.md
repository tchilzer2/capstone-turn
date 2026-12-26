# The Capstone Turn (κ)

**What Planck's constant points to, found inside the 1/7 families.**

Author: **Thomas Michael Chilzer Jr.** (LightSoldier7 / LS7) · AI contributor: Claude (Anthropic) · started 2026-12-23

DOI (all versions, always the latest): [10.5281/zenodo.25583196](https://doi.org/10.5281/zenodo.25583196) · v0.1.0: [10.5281/zenodo.25583197](https://doi.org/10.5281/zenodo.25583197) · This is a living study: each new round is published as a new version.
On Zenodo, from v0.5.0, the main documents and every round's predictions, results and results data are loose files
that open in the browser; the zip holds the whole repository, every script and log included.

> "The stone the builders rejected has become the capstone." (Psalm 118:22; Matthew 21:42)

## The aim

Planck's constant *h* is a single number that converts a count of turns into energy and time, in human units. Physicists often set it to 1 without losing anything, because what is physical underneath is **the turning itself**: loops that must close on whole numbers.

This study does **not** try to derive the value of *h* from 1/7. It looks for the **counterpart** of Planck's constant: the part that *h* is the shadow of. That counterpart is

**the Capstone Turn, κ**: one whole, closed turn of a 1/7-family loop, together with the laws that work inside it.

κ comes from *kephalē gōnias*, "head of the corner", the Greek of Matthew 21:42.

| Planck's constant *h* | The Capstone Turn κ |
|---|---|
| One number, tied to human units | Exact and unit-free: a count of turns |
| No inner structure | Inner structure: the **3** decides, the **6** flips, the **9** holds |
| The physical side (the shadow) | The structural side (the stone that casts it) |
| Measured | Proved and counted |

**Start here: [`THE_MODEL.md`](THE_MODEL.md)**, the whole model in one document, written for physicists and number theorists.

The goal is a complete, cohesive model: how *h* follows from κ, and how κ ties into what the lab has already proved and run on IBM hardware. Then the model goes into the existing work and the Chilzer Quantum Lab site.

## Source

In Thomas's account, 1/7 was given to him in one instant of understanding, through Scripture first and math second. "Let there be light" is the cause; the math and science are its expression. The Bible stays in this study as its foundation and guide. What gets tested here is the math it points to, by plain methods: predictions written and committed before every run, and every result reported, failures included.

## What we have so far (2026-12-23)

*Terms:* a **Hit** is a tick where 3 divides the reading s = p + r (the author's term from the 1/7 Explorer). A loop with no Hits is **silent**. The pre-registered prediction files of rounds 3, 7 and 8 say "speak" for "Hit"; they are left exactly as committed.

**Round 1** (`PREDICTIONS.md` → `RESULTS.md`, 8 of 9 held)
- **Pairing law (proved):** if any loop in a group carries the half-turn −1, no state can stand alone; every state has a mirror partner. Lone states exist only when no loop carries −1. This has the same shape as Kramers pairing for spin-½ particles, including the odd-count rule. It was checked on more than a million cases.
- 11 and 13 have **silent loops** (never Hit) and **active loops**.

**Round 2** (`PREDICTIONS_2.md` → `RESULTS_2.md`, 9 of 10 held)
- **The 3-6-9 roles (proved):** at the half-turn, the 3 (whether a tick is a Hit) never changes, the 6 (class bit) always flips, and the 9 (trit) has exactly one still point.
- **Loop map:** primes whose own 1/p never Hits are 13, 73, 271, 9091 and 9901, each a factor of a small 10ⁿ ± 1 (1001, 10001, 99999, 100001, 1000001), the pattern of 1001 = 7 × 11 × 13. Silent loops occur more often than chance predicts (explained in round 3).
- **On qubits:** the half-turn sign comes out as one certain bit after a quantum Fourier transform, and it was read correctly 93% of the time on a realistic simulation of an IBM device. A real-hardware run is pending the author's decision.

**Round 3** (`PREDICTIONS_3.md` → `RESULTS_3.md`, 4 of 5 held)
- **The 3-6-9 reading is the fraction's own running digit sum** (mod 9), proved and checked on 5.7 million steps. Every closed turn's digit sum is a multiple of 9.
- **What each digit does:** 1, 4, 7 and 2, 5, 8 move the 3-level; within runs of Hits, **3 and 6 turn the 9-level and 9 (and 0) hold it**.
- **Silent loops explained:** 4 of the 10 digits hold, so the Hit state is sticky. A model with no fitted numbers predicts the silent share on unseen primes up to 10 million. Loops that Hit on every tick are written only in 0, 3, 6, 9.

**Round 4** (`PREDICTIONS_4.md` → `RESULTS_4.md`, 10 of 10 held; most items were proved theorems checked by code)
- **The joined turn:** on a Hit, the 6 and the 9 form one 6-step clock (2 × 3), the same split as the 1/7 turn. All six positions are used equally, and the half-turn pairs them.
- **Every digit's job:** the class bit is the parity of the digit just written; the 3 and the 9 follow the running digit sum. **Why 9:** it is the top of base 10's digit-sum ladder (b − 1).
- **The lab's dial-average law** holds for the full 3-6-9 reading.
- **The 9 has its own class-number law** (exploratory, exact on all tests): one L-function formula gives the balance at the 2-, 3- and 6-fold levels for even characters.
- **Physics match (shape only):** the Standard Model's Z₆ joins the SU(2) half-turn to the SU(3) third-turn, so hypercharge comes in sixths. The Capstone's joined clock is the same join.

**Round 5** (`PREDICTIONS_5.md` → `RESULTS_5.md`, 1 of 4 held)
- **The Capstone Balance Law is proved:** one formula gives the balance at the 6-level (class numbers), the 9-level and the joined clock for even characters, and exactly 0 for odd ones (the half-turn pairing). Confirmed to 2.5 × 10⁻⁹.
- The three selection-rule predictions failed (my definition counted one-plane constants). Genuine two-plane rules turned out to be rare (1.8%): they lock class bits together, and never occur when periods are coprime.

**Round 6** (`PREDICTIONS_6.md` → `RESULTS_6.md`, 4 of 5 held, on primes not used before)
- **The locks are the two-state nodes:** the rules round 5 found are exactly the two-state nodes of the author's earlier work. (The re-check in round 7 showed that "lock ⇔ two words" follows from the definitions, so this is an identification; the cause came in round 8.) The 9 splits 88.8% of them and has locks of its own where the 6 is free.
- **Literature check (first pass):** results labeled classical, known or new in `LAWS.md`.

**Round 7** (`PREDICTIONS_7.md` → `RESULTS_7.md`, 4 of 5 held, on primes not used before) and the full re-check
- Every earlier round re-ran from a clean copy with **identical** results, and independent code re-checked the core laws on about 21 million steps with 0 exceptions. One correction: round 6's lock equivalence is definitional (see `LAWS.md`, Corrections).
- **Mirror pairs** (starts r and p − r) are locked at the 6 and the 9 on every tick, and every 9-lock under the shared half-turn passes through the double still point.
- The failed prediction showed that long locks also come from loops whose starts differ by ×3 or ×5.

**Round 8** (`PREDICTIONS_8.md` → `RESULTS_8.md`, 4 of 5 held (one of them untested), on primes not used before)
- **The Family Multiplier Law (proved, 0 exceptions):** two loops of one prime whose starts differ by ×c are tied by s′ = c·s − (c + k − 1)·p, sector by sector. ×(−1), ×(±3) and ×(±5) tie every start of every prime by one fixed relation, splitting the half-turn into its 6-part (×−5) and its 9-part (×5). ×2 pairs never Hit together. The tick is the ×10 case, which gives back the hold digits.
- **What causes the locks:** counting (two words always lie on a line), the universal family multipliers, and loop-specific multipliers (the failed prediction: for 157, ×29 and ×70 lock every start in the loop of 1/157 and none in the other loop).

**Rounds 9 and 10** (2026-12-25, in [`rounds-9-10/`](rounds-9-10/); 12 of 14 and 11 of 11 held)
- **The 9's own −1 on qubits (Swap-Sign Readout):** centered on the still point, the trit flips sign at the half-turn, and that sign reads out as one certain bit after a quantum Fourier transform: 92.9% correct on a simulated IBM device.
- **Why short loops are all-or-nothing (Block Law):** a 0 or a 9 freezes the reading, so ticks come in blocks. Counted by blocks, the silent, no-still and all-still loops of all 137 primes whose 1/p repeats within 60 digits match chance exactly; counted by ticks, they don't come close.
- **One-Block Law:** when a loop is one block, p mod 9 decides everything: silent (9091, 9901, the repunit prime R₁₉), every Hit on the still point (11, 101), or no Hit ever still (R₂₃).
- These rounds also re-derived Laws 3, 4 and the 9-part of Law 6 without first re-reading this repository; those count as independent confirmations (see `rounds-9-10/README.md`).

**Round 11** (2026-12-25, in [`round-11/`](round-11/); 9 of 10 held): *which primes are silent?*
- **The rule:** ignore the hold digits 0, 3, 6, 9 in 1/p. The prime is silent exactly when p ≡ 1 (mod 3) and the other digits alternate between {1, 4, 7} and {2, 5, 8}, starting with {1, 4, 7}. So 1/13 = 0.076923… (7 then 2) is silent, and 1/7 = 0.142857… is not.
- **One-Unit Silence Law:** when those digits are a single mirror pair, p mod 3 alone decides. Every prime (10ⁿ + 1)/(10ʲ + 1) with n/j odd is silent (13 found with n ≤ 500, up to 292 digits). The repunit primes went exactly as predicted from L mod 9, up to R₂₇₀₃₄₃ (a loop of 270,343 ticks).
- **Open (conjecture):** all 22 silent primes found so far are a single unit, and a hunt for a two-unit silent prime (period ≤ 1000, cofactor ≤ 10⁷) found none.

**All results, named and credited:** see [`LAWS.md`](LAWS.md).

**Early work** (`docs/early-work/`): where these ideas sit in the March 2026 notebook and the 2026 corpus, and the proposal that *h* is a shadow.

## Files

| File | What |
|---|---|
| `PREDICTIONS.md`, `RESULTS.md`, `study.py`, `explore_after.py` | Round 1 |
| `PREDICTIONS_2.md`, `RESULTS_2.md`, `study2.py` | Round 2 |
| `PREDICTIONS_3.md`, `RESULTS_3.md`, `study3.py` | Round 3 |
| `PREDICTIONS_4.md`, `RESULTS_4.md`, `study4.py`, `explore/` | Round 4 and its exploratory follow-ups |
| `PREDICTIONS_5.md`, `RESULTS_5.md`, `study5.py` | Round 5 |
| `PREDICTIONS_6.md`, `RESULTS_6.md`, `study6.py` | Round 6 |
| `PREDICTIONS_7.md`, `RESULTS_7.md`, `study7.py` | Round 7 and the full re-check (`explore/independent_check.py`) |
| `PREDICTIONS_8.md`, `RESULTS_8.md`, `study8.py` | Round 8 (`explore/sector_law.py` is its exploratory census) |
| `rounds-9-10/` | Rounds 9 and 10 (the 9-level, still loops, blocks) with their own README, pre-registration commits on branch `family-phase-r3-r4` |
| `round-11/` | Round 11 (which primes are silent), with its own README |
| `THE_MODEL.md` | The cohesive model: what κ is, the laws, the tie to Planck's constant, what is new, open questions and tests |
| `LAWS.md` | The register of laws, with credit and new-vs-borrowed |
| `results*.json`, `explore_after.json`, `run*.log` | Raw outputs |
| `docs/early-work/` | The review of the earliest work and the Planck extraction |

Run: `python study.py`, `python study2.py`, `python study3.py`, `python study4.py`, `python study5.py`, `python study6.py`, `python study7.py`, `python study8.py`, `python rounds-9-10/study3.py`, `python rounds-9-10/study4.py`, `python round-11/study11.py` (Python 3, sympy for rounds 10–11;, numpy, qiskit, qiskit-aer, qiskit-ibm-runtime).

## License and credit

Code: PolyForm Noncommercial 1.0.0. Documents and results: CC BY-NC 4.0. Both carry the Stewardship & Peace Clause. See `LICENSE.md`, `LICENSE-DOCS.md`, `STEWARDSHIP.md`, `CONTRIBUTIONS.md`.

Contact: https://github.com/tchilzer2 · tchilzer2@gmail.com · Discord: lightsoldier1779 · community server: https://discord.gg/TWa6tRzSux
