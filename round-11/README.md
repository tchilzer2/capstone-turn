# Round 11: Which primes are silent?

Thomas Michael Chilzer Jr. (originator: 1/7 and its families, the 3-6-9 gate, the Hit rule) · Claude (Anthropic), AI contributor (formalization, code, checks) · 2026-12-25

This round takes on open question 4 of [`THE_MODEL.md`](../THE_MODEL.md). The predictions (`PREDICTIONS_11.md`) were committed and pushed to `master` (commit 69857cb) **before** any run. **Score: 9 of 10 held.** Full results: [`RESULTS_11.md`](RESULTS_11.md). Register entry: row 16 of [`LAWS.md`](../LAWS.md).

## In short

- **The rule.** In the repeating digits of 1/p, ignore 0, 3, 6, 9 (they never change whether a tick is a Hit, row 4). The prime is silent exactly when p ≡ 1 (mod 3) and the remaining digits alternate between {1, 4, 7} and {2, 5, 8}, starting with {1, 4, 7}.
- **One-Unit Silence Law.** When those digits are a single mirror pair (or there are none), p mod 3 alone decides. This covers 13, 73, 271, 9091 and 9901, and every prime (10ⁿ + 1)/(10ʲ + 1) with n/j odd.
- **Far out.** Thirteen family primes (n ≤ 500, up to 292 digits) are silent, as proved. The repunit primes R₃₁₇, R₁₀₃₁, R₄₉₀₈₁, R₈₆₄₅₃, R₁₀₉₂₉₇ and R₂₇₀₃₄₃ behave exactly as L mod 9 predicts. The largest is walked tick by tick: 270,343 ticks of a 270,343-digit number.
- **Open.** All 22 silent primes found so far are a single unit. An exploratory hunt (period ≤ 1000, cofactor ≤ 10⁷, with a positive control) found no silent prime made of two or more units. This is a conjecture.
- **Honest limits.**
  - B3 failed.
  - B2 passed but tested nothing: every fresh prime's chance was exactly 0 or 1.
  - The per-prime chance model over-predicts silence on short loops (exploratory, p = 0.037), a lead toward a constraint it leaves out.

## Overlap with earlier rounds

This round was designed after re-reading LAWS.md. It builds on rows 2, 3, 4 and 15 and says so in its predictions. The tick-zero rule (A1) is round 10's A2.

## Files

| File | What |
|---|---|
| `PREDICTIONS_11.md` | The pre-registration (A1–A7 theorems, B1–B3 predictions, the fresh universe W, the Hit-walk model) |
| `study11.py`, `results_11.json`, `run11.log` | The scored run |
| `check11.py`, `check11.json`, `check11.log` | Independent re-check by different methods |
| `explore11.py`, `explore11.json` | Exploratory: where the Hit-walk model misses on round 10's V |
| `explore11b.py`, `explore11b.json`, `explore11b.log` | Exploratory: the hunt for a silent prime of two or more units |
| `explore11b_control.py`, `explore11b_control.json`, `explore11b_control.log` | Its positive control (re-finds the known silent primes) |
| `RESULTS_11.md` | Results, scored as written, failures included |

Run: `python study11.py` (about 2–3 minutes; Python 3 with sympy). Then `python check11.py`, `python explore11.py`, `python explore11b.py` and `python explore11b_control.py`.

Coined terms (not standard): Hit block, Hit unit, non-hold digit and its class, alternation rule, mirror parity rule, Hit-walk model.

Code: PolyForm Noncommercial 1.0.0. Documents: CC BY-NC 4.0. Both carry the Stewardship & Peace Clause (see the repository root).
