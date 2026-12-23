# Round 5: The Balance Law Proved, and Selection Rules. Results

Run 2026-12-23, after the predictions were committed and pushed (commit 781f49e). Code: study5.py → results_5.json, run5.log. Exploratory follow-up (after the run): explore/selection_split.py → selection_split.json.

## Score: 1 of 4 pass

| # | Prediction | Result | Verdict |
|---|---|---|---|
| L1 | The balance law: even χ matches the formula; odd χ gives exactly 0 | 71 cases (k = 2, 3, 4, 6). Even: 45 of 45, largest error 2.5 × 10⁻⁹. Odd: 26 of 26, |Z| < 3 × 10⁻¹⁴ | **Pass** |
| S1 | Coprime periods ⇒ no selection rule | 5,912 exceptions | **Fail** (definition error; see below) |
| S2 | Mod-2 rules need both periods even; mod-3 rules need 3 dividing both | 7,464 exceptions | **Fail** |
| S3 | ≥ 20% of shared-half-turn nodes have a rule | 12.5% | **Fail** |

### Why the selection-rule items failed

My definition of a "rule" counted **one-plane constants**: cases where a single plane's class or trit never changes across the node's ticks. Those aren't relations *between* planes. The failures stand as scored. The exploratory split below separates the genuine two-plane rules, and it still shows S2's period condition is simply wrong.

## The Capstone Balance Law (proved)

For a full-reptend prime p and a character χ mod p, the balance of the Hits at the k-fold level, Z_χ = Σ over Hits of χ(r), satisfies:
- **χ even:** Z_χ = −(√3/π) · χ(3) · τ(χ) · L(1, χ̄ψ₃)
- **χ odd:** Z_χ = 0, because the half-turn pairs each Hit r with p − r, and an odd χ gives them opposite signs.

The proof is in PREDICTIONS_5.md (written before the run). The code confirms it on every case to rounding error. One law covers the 6-level (k = 2; for p ≡ 1 mod 4 it is the lab's class-number law −(3/p)·h(−3p)), the 9-level (k = 3), k = 4, and the joined 6-clock (k = 6). The tools (Pólya's Fourier expansion, Gauss sums, Dirichlet L-functions) are classical, and the analytic identity is very likely a special case of known results on character sums over arithmetic progressions. What this work adds is the law as the balance law of the 1/7-family readings, unified across the 3, 6 and 9.

## Selection rules: what is actually there (exploratory, after the run)

Counting only **genuine two-plane rules** (neither plane constant on its own), in 30,916 nodes with ≥ 4 joined words:
- **Coprime periods:** independence is exact (every combination of states occurs, 15,548 of 15,548) and there are **0 genuine rules**. S1's idea was right; its definition was wrong.
- Genuine rules are **rare: 548 nodes (1.8%)**. Every one of them includes a **mod-2 rule**, meaning the two class bits are locked (always equal or always opposite). 196 of them also have a mod-3 rule (the trits locked together).
- In shared-half-turn nodes, **9.4%** (452 of 4,816) lock their class bits. The half-turn flips both bits together, so a lock survives it.
- The period condition (S2) fails even for genuine rules: 96 mod-2 and 148 mod-3 rules occur without the predicted period divisibility. What sets them is still open.

## Score so far across the study

Round 1: 8/9 · Round 2: 9/10 · Round 3: 4/5 · Round 4: 10/10 · Round 5: 1/4. Every failure is kept and explained.
