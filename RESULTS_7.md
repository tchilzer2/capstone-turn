# Round 7: What Causes the Locks. Results

Thomas Michael Chilzer Jr. · Claude (AI contributor) · 2026-12-23
Predictions: PREDICTIONS_7.md (committed and pushed before the run, cdb0d29). Run: `python study7.py` (run7.log, results_7.json).
Universe: every two-plane node on the fresh primes 83, 89, 97, 101, 103, 107, 109, 113, all starts, ≥ 2 shared Hit ticks: **275,497 nodes**.

## Score: 4 of 5

| # | Prediction | Result | Verdict |
|---|---|---|---|
| N1 | Digit form of the locks (theorem) | 0 exceptions in 275,497 nodes, at the 6 and at the 9 | **Pass** |
| N2 | Under the shared half-turn, every 9-lock line passes through the double still point (2, 2) (theorem) | 2,799 such locks, 0 exceptions | **Pass** |
| N3 | Every mirror pair is locked at the 6 and the 9 on every tick (theorem) | 373 of 373 | **Pass** |
| N4 | Every lock with more than 6 shared Hit ticks is a mirror pair | **1,072 are not** (up to 12 shared ticks at the 6, 8 at the 9) | **Fail** |
| N5 | Among non-mirror 9-locks, "equal" and "opposite" each ≥ 30% | exactly 50.0% / 50.0% (1,558 each) | **Pass** |

## What the failure found

**N4.** Every one of the 1,072 long non-mirror locks is a pair of loops of **one prime** whose starts differ by a factor of **3 or 5** (with either sign, either way round):
- **×3 / ×(−3):** 632 nodes, locked at the 6. At every shared Hit tick, the ×3 partner sits on the **still point** of the 9.
- **×5 / ×(−5):** 440 nodes, locked at the 6 **and** the 9.

Working out why gave a single law for every relation between two readings of one prime's family: the **Family Multiplier Law**. It is stated and proved in PREDICTIONS_8.md and tested on fresh primes in round 8. In short:
- If two loops of the prime p have starts r and c·r, then at every tick s′ = c·s − (c + k − 1)·p, where k = ⌊c·r/p⌋ is the "sector" of r.
- The two Hit together exactly when k ≡ 1 − c (mod 3).
- For c = −1, ±3 and ±5 only one sector can ever give a joint Hit, so those pairs are locked at every start, for every prime.
- For c = ±2 no sector can give a joint Hit, so those pairs never Hit together.

**N5.** The exact 50/50 split is forced, not measured. Replace one plane by its mirror: every shared tick stays shared, and an "equal" line becomes an "opposite" line, so the two kinds pair off one to one. The prediction (≥ 30% each) was weaker than what is true.

## The cause of the 9's own locks (round 6, K2)

Round 6 found 574 locks at the 9 in nodes that are not two-state at the 6. All 574 have **exactly two trit words** (explore/trit_lock_profile.json). Two points always lie on one line. So these are the 9-level's own two-state nodes. The same counting is behind every lock at the 6: a 6-lock *is* a node with two class words (see the correction below).

The locks with **three** words on one line, which counting can't force, come from the family multipliers:
- the mirror (×−1);
- ×5 and ×(−5);
- a few prime-specific ratios, where the loop's own remainders line the sector relations up: ×28 for 107, ×25 for 89 and ×11 for 103 (explore/sector_law_r7primes.json).

Across the primes of rounds 1, 6 and 7, every 9-lock between two **different** primes had exactly two words.

## Corrections from the full re-check (2026-12-23)

- **Reproduction.** All six earlier rounds and the round-1 exploration re-ran from a clean copy of the repository. The outputs were identical to the published results.
- **Independent check.** explore/independent_check.py rebuilds every reading from plain long division and shares no code with the studies. It found 0 exceptions:
  - digit law, class = parity of the digit and hold digits: 20,993,690 steps in bases 10, 7 and 19;
  - half-turn roles, including K′ → 1 − K′: 92,348 Hits;
  - pairing law and flip mask: 15,779 random nodes;
  - digit-sum form of the 9-locks, and the still-point pivot.
- **Correction to round 6, K1 ("Lock Law").** The equivalence "a 6-lock ⇔ a two-state node with both bits varying" follows directly from the definitions. Two words that differ in both bits always have a constant sum. Three or four words in the 2 × 2 grid can never share one. So K1 is a restatement, not a new law of the loops. Its real content is the identification: the "selection rules" that round 5 searched for are exactly the two-state nodes of the author's earlier work. LAWS.md row 11 now says this. The cause of the locks is the Family Multiplier Law (LAWS.md row 12, pending round 8).
