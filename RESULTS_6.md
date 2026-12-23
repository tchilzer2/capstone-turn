# Round 6: The Locks Are the Two-State Locks. Results

> **Correction (2026-12-23, full re-check in round 7):** K1's equivalence follows directly from the definitions (two words that differ in both bits always have a constant sum; three or four words never do), so it is a restatement, not a new law. Its content is the identification of round 5's rules with the author's two-state nodes. The cause of the locks is the Family Multiplier Law (RESULTS_8.md, LAWS.md row 12). All 574 "own" 9-locks of K2 have exactly two trit words.

Run 2026-12-23 on primes never used before in this study (53, 59, 61, 67, 71, 73, 79), after the predictions were committed and pushed (commit 865ae0e). Code: study6.py → results_6.json, run6.log. 90,744 two-plane nodes.

## Score: 4 of 5 pass

| # | Prediction | Result | Verdict |
|---|---|---|---|
| K1 | A class-bit lock occurs exactly when the node is two-state with both bits varying | 2,246 locks = 2,246 two-state nodes with both bits varying; 0 exceptions | **Pass** |
| K2 | Every trit lock sits inside a two-state node | 574 of 2,136 trit locks do not | **Fail** |
| K3 | The 9-level splits ≥ 60% of two-state nodes | **88.8%** (18,242 of 20,542) | **Pass** |
| K4 | No locks when the periods are coprime | 0 | **Pass** |
| K5 | Under the shared half-turn, a two-state node's two words are half-turn partners, and in ≥ 90% of split nodes every joined word's partner is present | 1,311 of 1,311, and 607 of 607 (100%) | **Pass**. This follows from the pairing law (with a shared half-turn every plane is at the top level), so it is a check, not a real test. |

## What was found

1. **The "selection rules" of round 5 are the author's two-state locks.** A lock between two planes' flip bits (the 6-level) is exactly the two-state node that the author's earlier work (full-reptend-node-constraints; Rotational Relationship Lab) is built on. The Capstone study rediscovered the two-state law from the joined 3-6-9 side.
2. **The 9 sees inside the two-state locks.** In 88.8% of two-state nodes, the 9-level splits the two states into more. A lock at the 6-level is not a lock at the 9-level.
3. **The 9 makes locks of its own** (the failed prediction). 27% of trit locks (574 of 2,136) occur in nodes that are not two-state at the 6-level. The third-turn locks and the half-turn locks are separate phenomena: a pair of loops can be locked at the 9 while free at the 6.
4. **Coprime clocks never lock** at either level. Independence is exact there.
