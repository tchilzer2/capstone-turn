# Round 7: What Causes the Locks. Predictions (written and committed BEFORE any run)

Thomas Michael Chilzer Jr. · Claude (AI contributor) · 2026-12-23

## Hand derivation and exploration (before this round)

**Digit form of the locks.** By the Digit-Sum Reading Law, the trit changes between two shared speaking ticks by −(digits written in between)/3 (mod 3), and the class bit of each reading is the parity of the digit just written. So:
- a **6-lock** means that at every shared speaking tick, the two digits just written have locked evenness (always the same, or always opposite);
- a **9-lock** j₁ + y·j₂ ≡ c means that between any two shared speaking ticks the two loops write digit sums that are **opposite** (y = 1) or **equal** (y = 2) mod 9.

**Geometry.** A 9-lock means the node's trit words lie on one line of the 3 × 3 grid. Under the shared half-turn, each plane's trit is reflected about its still point (j → 1 − j), so a locked line must pass through the **double still point (2, 2)**. The locked words are then within {(2,2), (0,0), (1,1)} ("equal") or {(2,2), (0,1), (1,0)} ("opposite").

**Mirror pairs.** For any prime p, the plane (p, p − r₀) reads p − r_t at every tick, where (p, r₀) reads r_t. That is the half-turn made into a second plane. For even periods the mirror is the same loop's other half; for odd periods it is a different loop. A mirror pair is locked at every tick: the class bits are always opposite and j₁ + j₂ ≡ 1.

**Exploration on the round-6 primes** (explore/trit_lock_profile.py, explore/lock_classes.py, independent_check.py): every 9-lock was either a mirror pair or a sparse node (at most 4 shared speaking ticks). Every 6-lock was a mirror pair or had at most 6 shared speaking ticks. Every mirror pair was locked (220 of 220).

## Fresh universe (never used before)

Every two-plane node on the primes **83, 89, 97, 101, 103, 107, 109, 113**: all starts, same prime allowed, ≥ 2 shared speaking ticks.

## Predictions

- **N1 (theorem: digit form).** 6-lock ⇔ the digits just written have locked evenness at every shared speaking tick. 9-lock (y) ⇔ the running digit sums satisfy S₁ + S₂ (y = 1) or S₁ − S₂ (y = 2) constant mod 9 on the shared speaking ticks. 0 exceptions.
- **N2 (theorem: still-point pivot).** Under the shared half-turn, every 9-lock line contains (2, 2). 0 exceptions.
- **N3 (theorem: mirror pairs).** Every mirror pair is locked at the 6 and the 9 on every tick, for even and odd periods. 0 exceptions.
- **N4 (prediction: big locks are mirrors).** Every lock (6 or 9) with **more than 6** shared speaking ticks is a mirror pair.
- **N5 (prediction: both kinds of 9-lock).** Among non-mirror 9-locks, "equal" and "opposite" each make up at least **30%**.

## Scoring

Each item is scored pass or fail exactly as written, in RESULTS_7.md, failures included.
