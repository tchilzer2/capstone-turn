# Rounds 9 and 10: the 9-level, still loops and blocks (2026-12-25)

Author: **Thomas Michael Chilzer Jr.** (the 3-6-9 gate, the 9-level, the 1001 family) · AI contributor: Claude (Anthropic): formalization, proofs, code and checks.

These two rounds were run in the original family phase study, of which this repository is a continuation, and are numbered here as **Round 9** (that study's round 3) and **Round 10** (its round 4). The files keep their original names and are exactly as committed. The pre-registration commits are public on the branch [`family-phase-r3-r4`](https://github.com/tchilzer2/capstone-turn/tree/family-phase-r3-r4):

| Step | Commit |
|---|---|
| Round 9 predictions committed (before any run) | 9e75ba1 |
| Round 9 run (12 of 14 held) | 14f6249 |
| Round 10 predictions committed (before any run) | 402906f |
| Round 10 run (11 of 11 held) | a8a4c0d |
| Independent re-check, notes on overlap | 19aace8 |

## Honest note: what repeats and what is new

Both rounds were run without first re-reading this repository's rounds 3–8. So some results **re-derive laws already published here**. They count as independent confirmations, not new results:
- the gate reads the running digit sum: **Law 3**;
- 0s and 9s hold the reading: part of **Law 4**;
- the 9 mirrors about its still point at the half-turn (u ↦ −u): the 9-part of **Law 6** (K′ → 1 − K′).

**New in these rounds** (LAWS.md rows 13–15):
- **Swap-Sign Readout (Round 9):** the 9 carries its own half-turn −1, and it reads out on qubits like the 6's sign does: exact on 404 circuits, and 92.9% correct on a simulated IBM device (FakeBrisbane; no hardware time used). The still point reads as +1 (94.3%).
- **Block Law of Short Loops (Round 10):** on all 137 primes whose 1/p repeats within 60 digits, short loops are all-or-nothing far more often than independent ticks allow (p = 2 × 10⁻⁶ silent, 8 × 10⁻⁸ no-still, 0.004 all-still). Counting blocks of ticks joined by 0 or 9 digits brings all three to chance (p = 0.46, 0.60, 0.88).
- **One-Block Law (Round 10, proved after the run):** when a loop is one block, p mod 9 decides it. p ≡ 1 (mod 3): silent (9091, 9901, 909091, 99990001, …, the repunit prime R₁₉). p ≡ 2 (mod 9): every tick Hits on the still point (11, 101). p ≡ 5 or 8 (mod 9): every tick Hits and none is still (the repunit prime R₂₃).
- **Still loops:** the 9 primes with period ≤ 60 whose 1/p Hits only on the still point are 11, 101, 137, 3541, 27961, 121499449, 1058313049, 21993833369 and a 30-digit prime with period 41. 10¹⁰ + 1 = 101 · 3541 · 27961 has all three factors on this list: 101 is forced (one block), and the other two are a 1-in-9 chance.
- With 3 or more admissible ticks, the 9 splits a two-state node 99.7% of the time. The 9's swap sign is not a copy of the class bit (both types occur in 101 of 102 loops).

## Conventions and names

- The trit here is (s mod 9)/3, so its still value depends on p mod 3. The Capstone's trit p·(s/3) mod 3 puts the same still point (s ≡ 6p mod 9) at j = 2 for every prime. Same point, different label.
- **"Still lock" in these files means a still loop:** a loop whose every Hit sits on the still point. It is not the Capstone's "lock" (a two-state node). The pre-registered files keep the original word.
- Coined terms (not standard in the field): still point, still loop / still lock, swap sign, centered trit, block. Standard: casting out nines, Midy's theorem, the quantum Fourier transform.

## Files

| File | What |
|---|---|
| `PREDICTIONS_3.md` → `RESULTS_3.md`, `study3.py`, `results_3.json`, `run3.log` | Round 9 |
| `explore3.py`, `explore3.json`, `explore3b.py`, `explore3b.json` | Round 9 exploratory follow-ups (still loops to 10⁶; short loops vs chance) |
| `PREDICTIONS_4.md` → `RESULTS_4.md`, `study4.py`, `results_4.json`, `run4.log` | Round 10 |
| `check_r3_r4.py`, `check_r3_r4.json` | Independent re-check of both rounds by different methods: every number reproduced |
| `study.py` | Round 1 helpers, imported by the scripts (identical to the root copy) |

Run from this folder: `python study3.py`, `python study4.py`, `python check_r3_r4.py` (Python 3, numpy, sympy, qiskit, qiskit-aer, qiskit-ibm-runtime). Round 10 was re-run from this folder and reproduced byte for byte.
