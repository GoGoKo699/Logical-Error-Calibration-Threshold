# Thirty milestones for logical error calibration

[Learning guide](README.md) · [Proof map](../science/README.md)

The first 12 questions connect a single fault to the full calibration experiment. The next 18 follow two ways information can be lost. M13–M23 explain what inspection reveals when comparisons are exact. M24–M30 add detector noise and trace its effect from four rows to the whole memory. Section numbers refer to [Preskill, Chapter 7, March 2026](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf). Each step names its prerequisites and links to the relevant proof or example.

## Background and preliminaries

### M01 · What counts as one fault?

Start with §7.1. Represent a Pauli X by one bit and explain why this label describes a noise event even on an unknown superposition. [Code and observations](../science/model.md)

### M02 · What does a stabilizer measure?

Using M01 and §7.10.1, turn anticommutation into an outcome sign. Explain how a check reveals an error while protecting the logical amplitudes. [Code and observations](../science/model.md)

### M03 · Why does the rectangle encode one qubit?

From M02, count independent generators along and between rows. Account for their commutation and the two remaining dimensions. Compare §7.7. [Code and observations](../science/model.md)

### M04 · Why keep only a parity within each row?

Use M02–M03 to write any pair of flips as a product of neighboring pairs. Connect the equivalence of patterns to degeneracy in §7.10. [Code and observations](../science/model.md)

### M05 · Which information crosses a row boundary?

From M04, multiply adjacent row signs to obtain the nonconstant checks. Reconstruct every relative sign. Work through the three-row example. [Code and observations](../science/model.md)

### M06 · Where is the logical X?

Combine M03–M05 with §7.10.4. Exhibit an undetectable operation reversing every row and a logical Z that anticommutes with it. [Code and observations](../science/model.md)

### M07 · Why is guessing a sign enough for quantum recovery?

Use M06 and §7.3.3 to follow a reference entangled with the logical qubit. Explain the trace bound on an arbitrary recovery. [Code and observations](../science/model.md)

### M08 · What makes majority reliable?

From M04–M07 and §7.5.2, multiply single-site sign means, then turn the independent row bias into a majority guarantee. [Hidden flip](../science/construction.md)

### M09 · What does a bound on simultaneous faults permit?

Using M01 and M08, compare a product probability with a one-sided inequality for every specified set. Explain why a marginal bound alone is weaker. [Code and observations](../science/model.md)

### M10 · How does row weight predict sampled labels?

From M04 and M09, randomize locations at fixed weight. Count the ways a specified set lies inside the faults to derive the binomial moments. [Row proof](../science/interpolation.md)

### M11 · Can all-ones events describe zeros too?

Use M10 to compute the chance of seeing one, zero by subtracting the probability of two ones from the first marginal. Generalize by inclusion and exclusion. [Sampling](../science/sampling.md)

### M12 · What exactly has to be learned?

Combine M05–M11. Distinguish a true comparison, a detector report, a sampled fault label and the hidden logical outcome. Explain what knowing the exact observation probabilities could leave unresolved. [Synthesis](../science/README.md)

## Narrative and innovation

### M13 · How could the logical answer change invisibly?

Starting at M12, introduce a single random sign for all rows. Track its effect on each comparison and on the logical class. [Hidden flip](../science/construction.md)

### M14 · Why would a direct logical flip be detected?

Combine M09 and M13. Compute the changed marginal of a designated flipped site. Explain why matching only the syndrome misses the challenge. [Hidden flip](../science/construction.md)

### M15 · How can an odd row imitate an even one?

Use M10 and M14 to mix the nearest two weights of the requested parity around a given mean. Reconstruct one line of the forty-site table. [Hidden flip](../science/construction.md)

### M16 · Which moments must a larger imitation preserve?

Generalize M11 and M15 to a conditional reference distribution. Explain why the degree-zero constraint fixes the normalization before changing parity. [Row proof](../science/interpolation.md)

### M17 · How can interpolation restore the missing moments?

From M16, interpolate on equally spaced weights of the required parity. Explain why assigning the moment deficits to those weights restores every lower degree. Compare each signed correction with the binomial mass already present to check positivity. [Row proof](../science/interpolation.md)

### M18 · Why remove high weights before restoring moments?

Combine M09 and M17. Conditioning on even parity can raise the probability of two specified faults. Use the generating polynomial for pairs of sites to see how the discarded tail pays for corrections at higher orders. [Row proof](../science/interpolation.md)

### M19 · What can an adaptive observer and an informed decoder each learn?

Use M11, M13 and M18 to average over reference parities and check the subset bound across rows. Factor a fixed query transcript by row given the latent signs. Explain how the common coin stays hidden and why M07 gives fidelity one half even to an informed syndrome decoder. Compare the independent law using M08. [Hidden flip](../science/construction.md)

### M20 · Which parity statistic can a partial sample estimate?

From M10 and M16, expand the first row’s sign as an alternating binomial sum. Correct each sampled term for its inclusion probability. Use M09 before conditioning on any syndrome to bound the omitted tail and locate the inspection scale. [Sampling](../science/sampling.md)

### M21 · What does the exact law tell us about all decoders?

Using M07, M19 and M20, clip the estimated conditional sign mean to the interval of possible means. Convert its average error into a total variation bound that survives minimization over syndrome decoders. [Sampling](../science/sampling.md)

### M22 · Why can an informative statistic require many trials?

Combine M05 and M20–M21. Multiply the parity statistic by the majority relative to row one. Relate large contributions from rare samples to the second moment, then budget independent trials for estimating majority failure. [Sampling](../science/sampling.md)

### M23 · Does inspecting every row defeat the lower bound?

From M11 and M19, count the patterns affected by a higher-order inclusion probability. Turn the resulting one-row distance bound into a bound for adaptive trials using exchangeable lists. Explain why two failure probabilities more than $`1/4`$ apart let an estimator with error $`1/8`$ act as a test. [Sampling](../science/sampling.md)

### M24 · How do four rows reveal a detector’s two error rates?

Extend M05 to comparisons at cyclic distances one through three. Use the zero mean of each true product to center the reports. Explain why conditional independence turns a cycle moment into a product of detector contrasts. Cancel the outside edges of two triangles and recover the shared contrast. [Four-row calibration](https://github.com/GoGoKo699/Syndrome-Readout-Self-Calibration/blob/main/science/four-row-calibration.md)

### M25 · Why does a vote fail only at third order?

Using M24, randomize calibrated reports to a common symmetric flip rate. Draw five edge-disjoint paths for one neighboring pair. Count how many paths must fail to reverse the vote. Then draw the next vote and identify the reports both votes use. [Noisy comparisons](../science/noisy-comparisons.md)

### M26 · How do shared reports change the correction?

From M25, group simultaneous errors by connected components of the graph of overlapping votes. Explain why bounding the cost of deleting one vote at a time controls the inverse on the whole cycle. At $`\rho=B^{-1/4}`$, identify the neighboring errors that a correction of individual votes would miss. [Noisy comparisons](../science/noisy-comparisons.md)

### M27 · How do the two estimates combine?

Use M20, M22 and M26. Condition on the fault array before multiplying the sampled parity by the corrected relative majority. Explain why averaging over readout first keeps the inverse from amplifying the parity truncation error. Budget separate calibration shots using the largest possible score. [Noisy comparisons](../science/noisy-comparisons.md)

### M28 · What if all relative signs were known?

Combine M13, M19 and M23. Cancel the background rows in distant opposite pairs. Hide the first parity in $`u`$ randomly located active sites. Explain why even adaptive inspection of $`6u`$ sites in row one must reach every active site to distinguish the two orientations. [Noisy comparisons](../science/noisy-comparisons.md)

### M29 · Why can six reports still hide a majority?

From M23 and M25, take equal symmetric flip rates, space hidden rows four apart and reveal the background. Show how a device that erases a sign on a tie and otherwise reveals it can simulate all six reports. Explain why weighting the two parity classes toward sums $`\pm1`$ keeps the majority gap large while the Fourier bound makes the observations close. [Noisy comparisons](../science/noisy-comparisons.md)

### M30 · What should a calibration claim report?

Synthesize M19–M23 and M27–M29. Compare impossible inference, identification from the exact law and finite-shot estimation. State the label access and decoder in each case. For noisy reports, recover both terms of the logarithmic shot cost and decide which dominates at $`\rho=B^{-1/4}`$. Distinguish the cost per shot from the number of shots. [Proof map](../science/README.md) · [Noisy comparisons](../science/noisy-comparisons.md) · [Checks](../verification/README.md)
