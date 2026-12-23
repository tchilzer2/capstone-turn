# Round 8: The Family Multiplier Law. Results

Thomas Michael Chilzer Jr. · Claude (AI contributor) · 2026-12-23
Predictions: PREDICTIONS_8.md (committed and pushed before the run, fdb9d08). Run: `python study8.py` (run8.log, results_8.json).
Universe: every two-plane node on the fresh primes 127, 131, 139, 149, 151, 157, all starts. That is 59,856 same-prime pairs, and 356,608 nodes with ≥ 2 shared speaking ticks.

## Score: 4 of 5 (one of the 4 untested)

| # | Prediction | Result | Verdict |
|---|---|---|---|
| M1 | Sector law: s′ = c·s − (c + k − 1)·p, and both speak ⇔ k ≡ 1 − c (mod 3) (theorem) | 59,856 pairs, every tick, 0 exceptions | **Pass** |
| M2 | ×(±2) pairs never speak together (theorem) | 1,696 pairs, 0 shared speaking ticks | **Pass** |
| M3 | The single-sector table, on the joined clock (theorem) | 3,732 pairs, 38,327 shared ticks, 0 exceptions | **Pass** |
| M4 | Every 9-lock between different primes has exactly two words | **No lock of any kind occurred between different primes** here (their nodes share many speaking ticks) | **Pass, but untested**: true only because nothing tested it |
| M5 | Every lock with > 6 shared speaking ticks is a ×(−1), ×(±3) or ×(±5) pair | 2,396 long locks; **312 are not**: pairs of 157 whose starts differ by ×(±29) or ×(±70), each locked at the 6 on 8 shared ticks | **Fail** |

## What the failure found

**The loop decides the extra locks.** For 157 (two loops of 78), the pairs with ratio ×29, ×70, ×(−29) or ×(−70) are locked for **all 78 starts in the loop of 1/157 and for none in the other loop**. The Family Multiplier Law still holds there (M1, 0 exceptions). Each sector carries its fixed relation. At the 6, class + class′ ≡ k (mod 2), so the lock means every shared tick falls in sectors of one parity, and the loop of 1/157 never visits the others. The same law explains the rich 9-locks of ×28 for 107, ×25 for 89 and ×11 for 103 in round 7. There, either the visited sectors agree, or the sector moves in step with the trit, so all words still fall on one line.

So the locks have three causes:
1. **Counting.** Two words always lie on one line, so any node with only two words is locked. Every 6-lock is such a node, and so are most 9-locks.
2. **The universal family multipliers.** ×(−1), ×(±3) and ×(±5) tie every pair, at every start, for every prime, by one fixed relation (a lock wherever both sides vary). This is proved and held with 0 exceptions on fresh primes.
3. **Loop-specific multipliers.** A loop whose own remainders line the sector relations up locks the pair. Which loops do this is decided loop by loop. No closed rule for it has been found yet.

Locks between different primes appeared only in sparse nodes, always with two words (rounds 1, 6 and 7). Coprime periods never lock (a theorem, by the Chinese remainder theorem).

## Census (fresh primes)

| Lock | ×(−1) | ×(±3) | ×(±5) | other ratio, same prime | different primes |
|---|---|---|---|---|---|
| 6-locks | 424 | 1,696 | 1,312 | 7,736 | 0 |
| 9-locks, three words | 424 | – (partner fixed at the still point) | 1,188 | 1,012 | 0 |
| 9-locks, two words | 0 | – | 332 | 2,044 | 0 |
