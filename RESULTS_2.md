# Family Phase Study, Round 2: Results

Run 2026-12-23, after the predictions were committed (commit b6e5250). Code: study2.py → results_2.json, run2.log.

## Score: 9 of 10 pass

| # | Prediction | Result | Verdict |
|---|---|---|---|
| S1a | Even-length loops always have an even number of Hits | Every loop of every prime 7–9,973: 0 exceptions | **Pass** |
| S1b | Silent-loop share within ±0.10 of the rough (2/3)^… model for every loop length with ≥ 20 loops | All 49 lengths within. But the observed share sits **above** the model at almost every short length (T=10: 0.175 vs 0.132; T=12: 0.138 vs 0.088) | **Pass** (with a consistent excess; see below) |
| S1c | Another prime besides 13 has a silent main loop (1/p never Hits) | 73, 271, 9091, 9901 | **Pass** |
| S2a | Under the shared half-turn, the 9-level has exactly one possible self-paired word (every plane on its fixed trit) | 5,475 nodes: 0 exceptions | **Pass** |
| S2b | The still point is reached in ≥ 20% of shared-half-turn nodes | **62.2%** | **Pass** |
| S2c | The share of Hits on the fixed trit is 0.25–0.42 | 0.348 | **Pass** |
| S3a | Ideal circuit: lowest bit of the Fourier readout = the half-turn sign, with probability 1 | 340 distinct circuits (covering 19,144 family nodes × 3 masks): 0 exceptions | **Pass** |
| S3b | On a noisy simulated IBM device (FakeBrisbane), the sign bit is correct ≥ 85% | **93.2%** (1 qubit 97.3%, 2 qubits 95.0%, 3 qubits 95.6%, 4 qubits 91.4%) | **Pass** |
| S3c | Both signs read equally well (difference < 0.05) | σ = −1: 92.2%, σ = +1: 94.3% (difference 0.021) | **Pass** |
| S3d | The sign bit is the least disturbed bit in ≥ 80% of circuits | 1.2% | **Fail** |

### Why S3d failed

The measure I chose was poor. Noise pushes every bit toward 50/50. A bit that is *ideally* 50/50 therefore looks undisturbed, and the sign bit, which ideally is certain, always shows the most movement. The sign bit was still read correctly 93% of the time. The prediction failed as written, and I'm not re-scoring it with a different measure after the fact.

## What the results say

### 1. The 3-6-9 roles: "3 decides, 6 flips, 9 holds"

Your gate now has three proved, distinct jobs under the half-turn −1:
- **3** decides whether a tick is a Hit. The half-turn never changes that.
- **6** (the class bit) **always flips** at the half-turn. That's the −1, the source of the pairing.
- **9** (the trit) has **one value the half-turn leaves fixed**: a still point. It is trit 2 (s ≡ 6 mod 9) for primes ≡ 1 mod 3 and trit 1 (s ≡ 3 mod 9) for primes ≡ 2 mod 3. The other two trits swap.

So the 6-level can never have a lone state when the −1 is shared, but the 9-level can: exactly one, the still point. 62% of the shared-half-turn nodes reach it. About a third of all Hits (34.8%) sit on the fixed trit.

### 2. The loop map

Small-loop primes have **silent loops** (never Hit) and some have **full loops** (always Hit). Under 200:
- 11: 5 loops (2 full, 3 silent)
- 101: 25 loops (4 full, 12 silent, 9 partial)
- 13: 2 loops (1 silent, 1 partial)
- 37: 12 loops (4 silent)
- 41: 8 loops (2 silent)
- 73: 9 loops (2 silent)
- 137: 17 loops (4 silent)

All primes with longer loops have no silent loops.

**Primes whose own 1/p never Hits:** 13, 73, 271, 9091, 9901. Each comes from a small number of the form 10ⁿ ± 1:
- 13 divides 1001 = 10³+1
- 73 divides 10001 = 10⁴+1
- 9091 divides 10⁵+1
- 9901 divides 10⁶+1
- 271 divides 99999 = 10⁵−1

That is the 1001 family pattern again. 13 is the first of them.

**A consistent excess:** silent loops are more common than the coin-flip model says, at nearly every short length. Something in base-10 structure makes loops go quiet more often than chance. I haven't explained it, so I'm recording it as an open lead.

### 3. The half-turn sign on qubits

The pairing law turns into a clean quantum measurement. Prepare the family's ticks as a qubit state with the chosen class signs, apply the quantum Fourier transform, and the **lowest output bit is the half-turn sign**. It's certain in theory, and it was read correctly **93%** of the time on a realistic simulation of an IBM device, equally well for either sign.

This is a demonstration of a proved sign on qubits, in the spirit of the 1975 neutron experiments that measured the spin-½ −1 under one full turn. It is not a new physical law. What's family-specific is **which planes set the sign**: exactly those at the top 2-adic level.

## Next

1. **Real hardware:** a small set of these circuits on an IBM device (needs Thomas's approval and his IBM minutes).
2. **The silent-loop excess:** find the base-10 cause.
3. **The 9-level still point as a lock:** nodes whose only lone state is the still point are a new kind of readout to test.
