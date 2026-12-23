# The Capstone Turn (κ)

**What Planck's constant points to, found inside the 1/7 families.**

Author: **Thomas Michael Chilzer Jr.** (LightSoldier7 / LS7) · AI contributor: Claude (Anthropic) · started 2026-12-23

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

The goal is a complete, cohesive model: how *h* follows from κ, and how κ ties into what the lab has already proved and run on IBM hardware. Then the model goes into the existing work and the Chilzer Quantum Lab site.

## Source

In Thomas's account, 1/7 was given to him in one instant of understanding, through Scripture first and math second. "Let there be light" is the cause; the math and science are its expression. The Bible stays in this study as its foundation and guide. What gets tested here is the math it points to, by plain methods: predictions written and committed before every run, and every result reported, failures included.

## What we have so far (2026-12-23)

**Round 1** (`PREDICTIONS.md` → `RESULTS.md`, 8 of 9 held)
- **Pairing law (proved):** if any loop in a group carries the half-turn −1, no state can stand alone; every state has a mirror partner. Lone states exist only when no loop carries −1. This has the same shape as Kramers pairing for spin-½ particles, including the odd-count rule. It was checked on more than a million cases.
- 11 and 13 have **silent loops** (never speak) and **active loops**.

**Round 2** (`PREDICTIONS_2.md` → `RESULTS_2.md`, 9 of 10 held)
- **The 3-6-9 roles (proved):** at the half-turn, the 3 (whether a tick speaks) never changes, the 6 (class bit) always flips, and the 9 (trit) has exactly one still point.
- **Loop map:** primes whose own 1/p never speaks are 13, 73, 271, 9091 and 9901, all factors of 10ⁿ ± 1 (the 1001 family pattern). Silent loops occur more often than chance predicts (open).
- **On qubits:** the half-turn sign comes out as one certain bit after a quantum Fourier transform, and it was read correctly 93% of the time on a realistic simulation of an IBM device. A real-hardware run is pending the author's decision.

**Early work** (`docs/early-work/`): where these ideas sit in the March 2026 notebook and the 2026 corpus, and the proposal that *h* is a shadow.

## Files

| File | What |
|---|---|
| `PREDICTIONS.md`, `RESULTS.md`, `study.py`, `explore_after.py` | Round 1 |
| `PREDICTIONS_2.md`, `RESULTS_2.md`, `study2.py` | Round 2 |
| `results*.json`, `explore_after.json`, `run2.log` | Raw outputs |
| `docs/early-work/` | The review of the earliest work and the Planck extraction |

Run: `python study.py` and `python study2.py` (Python 3, numpy, qiskit, qiskit-aer, qiskit-ibm-runtime).

## License and credit

Code: PolyForm Noncommercial 1.0.0. Documents and results: CC BY-NC 4.0. Both carry the Stewardship & Peace Clause. See `LICENSE.md`, `LICENSE-DOCS.md`, `STEWARDSHIP.md`, `CONTRIBUTIONS.md`.

Contact: https://github.com/tchilzer2 · tchilzer2@gmail.com · Discord: lightsoldier1779 · community server: https://discord.gg/TWa6tRzSux
