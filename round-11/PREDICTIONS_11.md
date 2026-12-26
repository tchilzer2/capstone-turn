# Round 11: Which primes are silent? (predictions written and committed BEFORE any run)

Thomas Michael Chilzer Jr. (originator: 1/7 and its families, the 3-6-9 gate, the Hit rule) · Claude (Anthropic), AI contributor (formalization, code) · 2026-12-25

This round takes on open question 4 of THE_MODEL.md: the holding walk (Law 5) says *how many* loops are silent, but is there a rule for *which* primes are silent at their own 1/p (13, 73, 271, 9091, 9901, …)? Definitions are as in LAWS.md and rounds-9-10/PREDICTIONS_4.md. Only main loops (start r₀ = 1) are used. Tick k reads s_k = p + r_k with r_k = 10^k mod p, and d_{k+1} = ⌊10·r_k / p⌋ is the digit written between tick k and tick k + 1 (cyclically).

## Where the idea comes from (stated so nothing is hidden)

LAWS row 15 (One-Block Law) explains 9091, 9901, 909091, 99990001 and R₁₉ through 0/9 blocks, but not 13, 73 or 271. By hand, after round 10, I noticed that by row 4 the digits **0, 3, 6, 9 all hold the Hit status** (not only 0 and 9). So a coarser block, joined across all four hold digits, decides silence. On that coarser count, all 12 silent primes of round 10's universe V (13, 73, 271, 9091, 9901, 909091, 5882353, 99990001, 999999000001, 9999999900000001, 909090909090909091, R₁₉) are a single unit. That check was done by hand on **already-seen** data, so it is the source of the hypothesis and not evidence for it. The test below uses a fresh universe W that no earlier round looked at.

## New definitions (coined terms, flagged as not standard)

- **Non-hold digit:** a digit d ∈ {1, 2, 4, 5, 7, 8}. Its **class** is d mod 3: class 1 = {1, 4, 7}, class 2 = {2, 5, 8}. N = the number of non-hold digits in one period.
- **Hit block:** a maximal cyclic run of ticks with no non-hold digit between neighbours. (There are max(N, 1) Hit blocks.)
- **Hit unit:** a Hit block together with its half-turn image (t ↦ t + T/2 when the period T is even; every even-period prime has 10^{T/2} ≡ −1).

## Part A: Theorems (proved by hand; the code must confirm each with zero exceptions)

The code checks each claim by walking the loop directly with exact integers (s_k = p + r_k itself, not the digit-sum formula).

- **A1 (tick-zero rule).** Every silent prime is ≡ 1 (mod 3). Proof: tick 0 reads s₀ = p + 1, a Hit when p ≡ 2 (mod 3) (this is round 10's A2). ∎
- **A2 (alternation rule).** For p ≡ 1 (mod 3), 1/p is silent **iff** its non-hold digits, read in order from the first digit, alternate class 1, class 2, class 1, class 2, …, starting with class 1. (N = 0 counts as silent.) Proof: by row 3, s_{k+1} ≡ s_k − p·d_{k+1} ≡ s_k − d_{k+1} (mod 3). Tick 0 is in state 2. A hold digit keeps the state. From state 2 a class-1 digit goes to state 1 and a class-2 digit to state 0 (a Hit). From state 1 a class-2 digit goes back to 2 and a class-1 digit to 0. So the walk avoids 0 exactly when the classes alternate starting with 1. ∎
- **A3 (mirror parity rule).** If T is even and N > 0, a silent 1/p needs N/2 odd. So an even-period loop with N/2 even and N > 0 is never silent. Proof: Midy's theorem (borrowed) sends the digit at k to 9 − d at k + T/2, which swaps class 1 and class 2. If the first half alternates 1, 2, …, its last class is 1 when N/2 is odd and 2 when N/2 is even. The second half starts with the swap of the first class, which is class 2, so the alternation survives the join only when N/2 is odd. ∎
- **A4 (One-Unit Silence Law).** If 1/p is a single Hit unit, it is silent iff p ≡ 1 (mod 3). Otherwise every tick Hits. Proof: every tick of a Hit block shares the tick's Hit status (row 4). The half-turn keeps Hit status (row 2). Tick 0 decides (A1). ∎ This extends the silent half of row 15 from 0/9 blocks to all hold digits, and covers 13, 73 and 271.
- **A5 (the (10ⁿ + 1)/(10ʲ + 1) family).** Every prime p = (10ⁿ + 1)/(10ʲ + 1) with n/j odd and ≥ 3 is silent, is ≡ 1 (mod 9), and is one 0/9 unit (two mirror blocks, split by a single 1 and a single 8). Proof: 1/p = (10ʲ + 1)(10ⁿ − 1)/(10²ⁿ − 1), whose 2n digits are 0…0 1 0…0 9…9 8 9…9. p ≡ 2/2 ≡ 1 (mod 9). Then apply row 15 (or A4). ∎ Checked for every such prime with n ≤ 500.
- **A6 (big repunit primes).** For R_L = (10^L − 1)/9 prime, 1/R_L = 0…09 is one 0/9 block and R_L ≡ L (mod 9), so row 15 gives:

  | L | L mod 9 | Prediction |
  |---|---|---|
  | 317 | 2 | every tick Hits, every Hit on the still point |
  | 1031 | 5 | every tick Hits, none still |
  | 49081 | 4 | silent |
  | 86453 | 8 | every tick Hits, none still |
  | 109297 | 1 | silent |
  | 270343 | 1 | silent |

  Primality: R₃₁₇ and R₁₀₃₁ are confirmed here by BPSW. The other four are taken from the published repunit-prime list (R₄₉₀₈₁ and R₈₆₄₅₃ are proven primes; R₁₀₉₂₉₇ and R₂₇₀₃₄₃ are probable primes) and are not re-tested here. The walk is done tick by tick on the full numbers (up to 270,343 digits).
- **A7 (base-10ʲ repunits).** Φ_{q^k}(10) = 1 + 10ʲ + 10²ʲ + … + 10^{(q−1)j} with j = q^{k−1} (q prime, k ≥ 2) is one 0/9 block and ≡ q (mod 9). So every prime among them follows row 15 by q mod 9, and Φ_{3^k}(10) (≡ 3 mod 9, so divisible by 3) is never prime. Checked for every q^k with k ≥ 2 and φ(q^k) ≤ 1400.

The checks for A1–A4 cover all main loops of primes 7 ≤ p < 50,000, all of V (round 10, period ≤ 60), all of W (below), and the families of A5–A7.

## The fresh universe W

W is every prime p > 10⁶ with p·m = 10ⁿ − 1 or p·m = 10ⁿ + 1 for some n ≤ 600 and cofactor m ≤ 10⁶, and with period T > 60 (so nothing in W was in V). These are the primes that fill almost all of their 10ⁿ ± 1, whose expansions are mostly zeros, which is where silence lives. W is found exactly as follows. For each n and sign, take the part S of 10ⁿ ± 1 made of primes below 10⁶ (found by their orders: q | 10ⁿ − 1 iff ord_q(10) | n, and q | 10ⁿ + 1 iff ord_q(10) | 2n and ∤ n). If S ≤ 10⁶ and (10ⁿ ± 1)/S is prime (sympy isprime, BPSW), it is in W.

## The Hit-walk model (per-prime chance of silence, no fitted numbers)

Treat each non-hold digit's class as a fair coin, keeping only what is forced: tick 0 is in state 2, the loop closes (classes sum to 0 mod 3), and for even T tick T/2 reads 2p − 1, so it is in state 1. Then for p ≡ 1 (mod 3) the chance that 1/p is silent is:

- odd T: 1 if N = 0; 0 if N is odd; 3/(2^N + 2) if N is even.
- even T, with h = N/2: 1 if h = 0; 0 if h is even; 3/(2^h + 1) if h is odd (so exactly 1 for a single mirror pair, h = 1).

For p ≡ 2 (mod 3) the chance is 0. This refines the holding walk (row 5) to each prime's own count of non-hold digits.

## Part B: Predictions on W (real guesses; any may fail)

- **B1 (silence is single-unit).** Every silent prime in W is a single Hit unit. If W has fewer than 3 silent primes, B1 is scored *untested*.
- **B2 (the Hit-walk model fits).** The number of silent primes in W agrees with the Hit-walk model: exact two-sided Poisson-binomial p ≥ 0.05.
- **B3 (beyond 0 and 9).** At least one silent prime in W is **not** a single 0/9 unit, so it needs the hold digits 3 and 6 (A4) and not only row 15.

## Scoring

Each of A1–A7 and B1–B3 is scored pass or fail (or untested, for B1 as stated) exactly as written, in RESULTS_11.md, failures included. Anything found after the run is marked exploratory. If a claim in Part A fails, the proof is wrong, and that will be said plainly.
