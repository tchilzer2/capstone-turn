# Round 6: The Locks Are the Two-State Locks. Predictions (written and committed BEFORE any run)

Thomas Michael Chilzer Jr. · Claude (AI contributor) · 2026-12-23

## What the round-5 data showed (exploratory; explore/lock_profile.py)

Genuine class-bit locks (the two class bits always equal, or always opposite, with both varying) occurred only in sparse nodes (4–16 admissible ticks). Every (7, 19) node with ≥ 4 joined words locked, and (7, 19) is the lab's known two-state pair. A lock with both bits varying means the class words are exactly two: **{(0, c), (1, 1 − c)}**. That is, **a lock is the same thing as a two-state node** (N = 2) in the lab's language (full-reptend-node-constraints, DOI 10.5281/zenodo.24639104; Rotational Relationship Lab). Every genuine trit lock in round 5 (196 of 196) sat inside such a two-state node.

## Fresh universe (not seen before)

Every two-plane node on the primes **53, 59, 61, 67, 71, 73, 79**: all starts, same prime allowed (with different starts), ≥ 2 admissible ticks.

## Predictions

- **K1 (equivalence, checked).** A genuine class-bit lock occurs exactly when the node is two-state with both class bits varying. 0 exceptions.
- **K2 (prediction).** Every genuine **trit lock** (j₁ + y·j₂ ≡ c mod 3, with neither plane's trit constant) occurs inside a two-state node. 0 exceptions.
- **K3 (prediction).** The 9-level splits at least **60%** of the two-state nodes (more than 2 distinct joined words). The 9 sees inside the two-state locks.
- **K4 (theorem).** No lock of either kind when gcd(T₁, T₂) = 1.
- **K5 (prediction).** Under the shared half-turn, every two-state node's two class words are half-turn partners of each other (from the pairing law), and in at least **90%** of the two-state nodes that the 9-level splits, **every** joined word's half-turn partner is also present.

## Scoring

Each item is scored pass or fail exactly as written, in RESULTS_6.md, failures included.
