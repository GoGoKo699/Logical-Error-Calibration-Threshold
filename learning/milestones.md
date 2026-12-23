# Thirty milestones for logical error calibration

[Learning guide](README.md) · [Proof map](../science/README.md)

The first 12 questions build the code, its observable record and a statistical model for the faults. The next 18 follow the argument from constructing two indistinguishable channels to measuring the cost of telling them apart. Section numbers refer to [Preskill, Chapter 7, March 2026](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf). Each step names its prerequisites and links to the relevant proof or example.

## Background and preliminaries

### M01 · What counts as one fault?

Start with `7.1. Represent a Pauli X by one bit and explain why this label describes a noise event even on an unknown superposition. [Code and observations](../science/model.md)

### M02 · What does a stabilizer measure?

Using M01 and `7.10.1, turn anticommutation into an outcome sign. Explain how a check reveals an error while protecting the logical amplitudes. [Code and observations](../science/model.md)

### M03 · Why does the rectangle encode one qubit?

From M02, count independent generators along and between rows. Account for their commutation and the two remaining dimensions. Compare `7.7. [Code and observations](../science/model.md)

### M04 · Why keep only a parity within each row?

Use M02–M03 to write any pair of flips as a product of neighboring pairs. Connect the equivalence of patterns to degeneracy in `7.10. [Code and observations](../science/model.md)

### M05 · Which information crosses a row boundary?

From M04, multiply adjacent row signs to obtain the nonconstant checks. Reconstruct every relative sign. Work through the three-row example. [Code and observations](../science/model.md)

### M06 · Where is the logical X?

Combine M03–M05 with `7.10.4. Exhibit an undetectable operation reversing every row and a logical Z that anticommutes with it. [Code and observations](../science/model.md)

### M07 · Why is guessing a sign enough for quantum recovery?

Use M06 and `7.3.3 to follow a reference entangled with the logical qubit. Explain the trace bound on an arbitrary recovery. [Code and observations](../science/model.md)

### M08 · What makes majority reliable?

From M04–M07 and `7.5.2, multiply single-site sign means, then turn the independent row bias into a majority guarantee. [Hidden flip](../science/construction.md)

### M09 · What does a bound on simultaneous faults permit?

Using M01 and M08, compare a product probability with a one-sided inequality for every specified set. Explain why a marginal bound alone is weaker. [Code and observations](../science/model.md)

### M10 · How does row weight predict sampled labels?

From M04 and M09, randomize locations at fixed weight. Count the ways a specified set lies inside the faults to derive the binomial moments. [Row proof](../science/interpolation.md)

### M11 · Can all-ones events describe zeros too?

Use M10 to compute the chance of seeing one, zero by subtracting the probability of two ones from the first marginal. Generalize by inclusion and exclusion. [Sampling](../science/sampling.md)

### M12 · What exactly has to be learned?

Combine M05–M11. Separate the syndrome, the sampled labels and the logical answer. Identify the ambiguity that could remain even with exact observation probabilities. [Synthesis](../science/README.md)

## Narrative and innovation

### M13 · How could the logical answer change invisibly?

Starting at M12, introduce a single random sign for all rows. Track its effect on each comparison and on the logical class. [Hidden flip](../science/construction.md)

### M14 · Why would a direct logical flip be detected?

Combine M09 and M13. Compute the changed marginal of a designated flipped site. Explain why matching only the syndrome misses the challenge. [Hidden flip](../science/construction.md)

### M15 · How can an odd row imitate an even one?

Use M10 and M14 to mix the nearest two weights of the requested parity around a given mean. Reconstruct one line of the forty-site table. [Hidden flip](../science/construction.md)

### M16 · Which moments must a larger imitation preserve?

Generalize M11 and M15 to a conditional reference distribution. Explain why the degree-zero constraint fixes the normalization before changing parity. [Row proof](../science/interpolation.md)

### M17 · How do a few weights restore all the small moments?

From M16, interpolate a polynomial on equally spaced nodes of the chosen parity. Explain why assigning exactly the moment deficit to those nodes restores every lower degree. [Row proof](../science/interpolation.md)

### M18 · When does the signed correction give probabilities?

Use M17 to compare each correction with its original binomial mass. Track the two sources of the correction separately in the positivity proof. [Row proof](../science/interpolation.md)

### M19 · Why remove the high weights?

Combine M09, M16 and M18. For a row conditioned to be even, compare the probability of two specified ones with its independent value. Identify the need for slack at higher orders. [Row proof](../science/interpolation.md)

### M20 · How much does interpolation return to the tail moments?

Using M17–M19, group sites in pairs and expand their generating polynomial. Identify the nonnegative terms the interpolant misses and the contribution of the first discarded weight. [Row proof](../science/interpolation.md)

### M21 · How does the row proof extend to distant sites?

Combine M09 and M20. Average over the latent reference parity before bounding low-order events. Multiply the resulting bounds across rows conditional on the common coin. [Hidden flip](../science/construction.md)

### M22 · Can adaptive queries expose the coin?

Use M11, M13 and M21. Fix a transcript and factor its likelihood into conditional row probabilities. Explain why the argument survives interleaving and repeated trials. [Hidden flip](../science/construction.md)

### M23 · Why does the gap persist for an informed decoder?

From M07, M08 and M22, identify the conditional logical channel. Explain both the exact half and the need for sufficiently many rows to make the reference reliable. [Hidden flip](../science/construction.md)

### M24 · Which parity statistic can a partial sample estimate?

From M10 and M16, expand the parity of the first row as an alternating binomial sum. Correct each sampled term for its inclusion probability. [Sampling](../science/sampling.md)

### M25 · Why does a short expansion suffice?

Combine M09 and M24. Sum the stochastic bound over subsets and control the omitted tail without conditioning on the syndrome. Locate the inspection scale. [Sampling](../science/sampling.md)

### M26 · What does the exact law tell us about all decoders?

Using M07, M23 and M25, reconstruct the clipped conditional sign mean. Convert its average error into a total variation bound uniform over syndrome decoders. [Sampling](../science/sampling.md)

### M27 · Why can an informative statistic require many trials?

Combine M24–M26. Relate the weights of rare events to the second moment of a single estimate. Budget trials for estimating majority failure. [Sampling](../science/sampling.md)

### M28 · How much information leaks beyond the matched orders?

From M11 and M22, count how many observed patterns a higher-order inclusion probability can affect. Derive a one-row distance bound. [Sampling](../science/sampling.md)

### M29 · Does inspecting every row defeat the lower bound?

Combine M23 and M28. Simulate adaptive labels by exchangeable row lists and couple complete trials. Relate the best possible test to estimation cost. [Sampling](../science/sampling.md)

### M30 · What should a calibration claim report?

Synthesize M23 and M26–M29. Distinguish impossible inference, identification from the exact law and estimation with finite data. Give the geometry, assumptions, access and decoder for each. Use the [exact checks](../verification/README.md) to explain what the finite examples establish. [Synthesis](../science/README.md)
