# Family Phase Study: Results

Run 2026-12-23, after the predictions were committed (commit 524c3c3). Code: study.py → results.json; post-run exploration: explore_after.py → explore_after.json. Universe U = 46,971 nodes (every one- and two-plane node on primes 7–47, every start r₀, full-reptend or not).

## Score: 8 of 9 pass

| # | Prediction | Result | Verdict |
|---|---|---|---|
| A1 | Shared half-turn (SH) ⇒ partner at t + T/2, all class bits flip, N even | 7,097 SH nodes: 0 violations, 0 odd N | **Pass** |
| A2 | Under SH, total parity (XOR) of partners differs iff the number of planes is odd | 0 violations | **Pass** |
| A3 | The half-turn fixes one 9-trit (trit 2 if p ≡ 1 mod 3, trit 1 if p ≡ 2 mod 3) and swaps the other two | 0 violations | **Pass** |
| A4 | 13: the ⟨10⟩ loop never Hits, the other loop Hits 4 of 6; 11 (starts 1, 10) Hits every tick with alternating class; 7 Hits 2 of 6 | All true as written. My code also tested a *wider* claim (11 at every start) and that wider claim is false; see the 11 finding below | **Pass** (as written) |
| B1 | Off SH, odd N in ≥ 5% of nodes with N ≥ 1 | 10.3% (3,165 of 30,725) | **Pass** |
| B2 | Singletons (N = 1) exist, and only off SH | 2,069 singletons, 0 under SH | **Pass** |
| B3 | The 9-level splits two-state nodes (N₉ > 2) in ≥ 50% | **78.8%** (7,923 of 10,059) | **Pass** |
| B4 | Under SH, N₉ is always even | 0 odd | **Pass** (a corollary; recorded as a check) |
| B5 | 7·11·13 family nodes: N ∈ {0, 2}; ⟨10⟩-loop 13 blocks; ≥ half of the other-loop nodes are two-state | First two parts true; only **96 of 360 (26.7%)** are two-state | **Fail** |

### Why B5 failed

I assumed 11 has one loop. It has **five**: {1, 10} and {4, 7} Hit on every tick, while {2, 9}, {3, 8} and {5, 6} **never** Hit. So 3 of every 5 family nodes are silenced by 11. When 11 Hits, **96 of 144 = exactly 2/3** of the nodes are two-state, which is what the hand reasoning gave. The miss was in my picture of 11, not in the structure.

Like 13 (one silent loop, one active loop), **11 has silent and active loops.** In the 1001 family, which loop you choose matters as much as which prime.

## Found after the run (exploratory; not pre-registered, but proved below and checked with zero exceptions)

The run showed odd N only in nodes where *every* plane has an odd period. That points to a sharper law than A1:

**Pairing law (generalizes Theorem 2 to any primes and any starts).** Let m be the largest 2-adic valuation among the planes' periods. If m ≥ 1 (that is, at least one plane has an even period, so −1 lies in its loop), then the shift t ↦ t + T/2:
- keeps every plane on a Hit,
- **flips the class bit of exactly the planes whose valuation is m**, and
- leaves every other plane unchanged.

So the class words come in distinct pairs and **N is even**. A node can have a single state **only if no plane carries −1** (all periods odd).

*Proof.* For a plane with valuation m, T/T_p is odd, so T/2 is an odd multiple of T_p/2: a half-turn, which sends r to p − r and s to 3p − s (the Hit is kept and the parity flips). For a plane with a smaller valuation, T/T_p is even, so T/2 is a whole number of its turns and nothing changes. ∎

Checks: 35,945 nodes with an even-period plane gave **0** odd N. The flip pattern was checked on **1,026,864** admissible ticks with **0** violations. All 3,165 odd-N nodes are all-odd-period nodes.

**Total-parity rule (the general form of A2):** partners differ in total parity iff **the number of planes at the top valuation is odd.**

## What it means for the "Planck is a shadow" dictionary

| 1/7-family loop | Physics |
|---|---|
| −1 lies in the plane's loop (even period); the half-turn flips its class | Half-integer spin: a rotation by 2π gives −1 |
| No −1 in the loop (odd period, e.g. 37, 31, 41, 43) | Integer spin: no sign at 2π |
| **No singleton if any plane carries −1** (pairing law) | **Kramers pairing:** a −1 sign forces states to come in distinct pairs |
| Singletons appear only when no plane carries −1 | Kramers pairing disappears for integer spin |
| Partners differ in total parity iff an odd number of planes sit at the top valuation | Kramers needs an odd number of spin-½ particles |
| The 9-level splits 79% of two-state nodes, and the half-turn fixes one trit | A finer phase reading (thirds of a turn) carries new information |

**Honest status:** the pairing law is an exact theorem about these loops, and it has the same shape as Kramers pairing, which comes from the spin-½ half-turn sign. That makes "the half-turn −1 forces pairing" a proved row of the dictionary, not just an analogy. It does **not** yet predict a physical number. The math is elementary once seen; what's new is pinning down exactly where pairing holds and fails across all the 1/7-family loops (not only full-reptend ones), and the 9-level as a new readout.

## Next candidates

1. Use the 9-level as a lab readout: in which nodes does it carry independent information, and does it give new two-state "locks"?
2. Which loop to use (silent or active) works as a new kind of dial for non-full-reptend primes (11, 13, 31, 37, 41, 43…). Map the silent and active loops of each family prime.
3. Look for the first physical prediction: a place where the top-valuation structure (which planes flip together) corresponds to something measurable in multi-qubit phase circuits (the lab already compiles planes to QASM).
