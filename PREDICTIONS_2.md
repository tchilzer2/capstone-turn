# Family Phase Study, Round 2: Predictions (written and committed BEFORE any run)

Thomas Michael Chilzer Jr. (ideas: 3-6-9 gate, 1/7 families, "Planck is a shadow") · Claude (formalization, code) · 2026-12-23
Follows RESULTS.md (round 1, 8/9, plus the pairing law). Definitions are as in PREDICTIONS.md.

## S1: Map of silent and active loops

For each prime 7 ≤ p < 10,000 (excluding 2, 3, 5), split (Z/p)* into the loops (cosets) of ⟨10⟩, each of length T = ord_p(10). A loop is **silent** (no Hits), **full** (every tick Hits) or **partial**.
- **S1a (theorem).** If T is even, every loop has an even number of Hits. (The half-turn pairs r with p − r, and both Hit or neither, since p − r ≡ −p mod 3 iff r ≡ −p.)
- **S1b (prediction from a rough model).** Treat each residue as Hitting with chance 1/3, independently except for the half-turn pairing. Then the silent fraction is about (2/3)^(T/2) for even T and (2/3)^T for odd T. For every T with at least 20 loops in the data, the observed silent fraction is within ±0.10 of that.
- **S1c (prediction).** The main loop (the one containing 1, i.e. 1/p itself, as 1/13 is) is silent for at least one prime other than 13 below 10,000.

## S2: The 9-level as a readout ("3 decides, 6 flips, 9 holds")

Universe U as in round 1 (one- and two-plane nodes on primes 7–47, all starts). Readouts: class word (the 6-level), **trit word** (the 9-level alone), and both together.
- **S2a (theorem).** Under the shared half-turn (SH), the class readout never has a self-paired state (round 1). The trit readout has exactly one possible self-paired word: every plane on its fixed trit. So the trit-word count is odd iff that word occurs. The 9-level holds a still point that the 6-level cannot.
- **S2b (prediction).** Among SH nodes with at least one admissible tick, the trit-word count is odd (the still point is reached) in **at least 20%**.
- **S2c (prediction).** Over all Hits of all planes p < 50 (every start), the share of Hits that sit on the plane's fixed trit is between **0.25 and 0.42**.

## S3: The half-turn sign on qubits (a circuit test of the pairing law)

Planes whose loop length is a power of 2 fit a qubit register exactly: 11 (T=2), 101 (T=4), 73 and 137 (T=8), 17 (T=16). Take every two-plane node on these primes with T ≤ 16 and at least 2 admissible ticks, all starts, and every nonzero mask c of the two planes. Prepare the state Σ over admissible t of (−1)^(c·class(t)) |t⟩ on log₂T qubits, apply the quantum Fourier transform, and measure the frequency k.
- **S3a (theorem).** The pairing law gives g(t + T/2) = σ·g(t), with σ = (−1)^(c·top-mask). So the ideal circuit gives **lowest bit of k = 1 exactly when σ = −1, with probability 1.** The family structure (which planes sit at the top 2-adic level) sets the sign. Checked by exact statevector simulation.
- **S3b (prediction).** On a realistic noisy IBM-device simulator (a fake backend), the lowest bit of k comes out correct in **at least 85%** of shots, averaged over all the circuits.
- **S3c (prediction).** The sign is read about equally well either way: the average correctness for σ = −1 and σ = +1 differs by **less than 0.05**.
- **S3d (prediction).** The lowest bit of k is the most reliable output bit: its correctness beats the noisy run's agreement with the ideal distribution on any other single bit, as measured by total-variation distance per bit, in **at least 80%** of circuits.

This is a demonstration on qubits of a proved sign (in the spirit of the 1975 neutron-interferometer experiments that measured the spin-½ −1 under one full turn). It is **not** a new physical law. A real-hardware run needs Thomas's approval and IBM time.

## Scoring

Each item is scored pass or fail exactly as written, in RESULTS_2.md, failures included.
