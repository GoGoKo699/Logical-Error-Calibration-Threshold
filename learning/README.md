# From Shor’s code to a calibration test

[Thirty milestones](milestones.md) · [Scientific account](../science/README.md) · [Project overview](../README.md)

Use John Preskill’s [Quantum Information, Chapter 7, Quantum Error Correction](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf), updated March 2026. The chapter supplies the code, recovery and noise concepts. This guide develops the additional statistical question. What can an observer infer when the logical outcome is missing?

## 1. Change the basis and stretch the code

Read §7.1 and Exercise 7.5 alongside [the rectangular model](../science/model.md). Shor’s original nine sites form three triples. Conjugating every site by a Hadamard exchanges X and Z. Here neighboring X checks run along each row, and the Z checks compare two entire rows. Stretch the triples to length $`r`$ and use an odd number $`B`$ of rows. In the notes’ code notation this gives $`n=Br`$ physical qubits and one encoded qubit. The symbol $`k`$ in our proof counts inspection sites.

Sections 7.7 and 7.10 explain why products of checks still act as identity on the code. Multiply the X checks joining sites one and two, then two and three. The middle X cancels. Continuing along a row shows how to move a single error to its first site. The row’s parity is all that remains.

**Try three rows.** Suppose the measured comparisons are negative, then positive. Taking the first sign positive gives positive, negative, negative. Reversing all three signs gives negative, positive, positive. Majority chooses the second possibility. The two corrections differ by one X in every row, which changes the logical state. This is the distinction between stabilizers and logical operators in §7.10.4.

## 2. Protect the reference qubit

Section 7.3.3 explains why a reference tests the preservation of quantum information. Start with a Bell pair and encode one half. If two equally probable errors differ by logical X, a correction aligned with one leaves the other in an orthogonal Bell state. Averaging gives entanglement fidelity one half. The [trace calculation](../science/model.md) proves that no other quantum operation improves that figure.

Now use §7.5.2. A physical sign is positive with probability $`1-p`$ and negative with probability $`p`$. Its mean is $`1-2p`$. Under independence the mean sign of the whole row is $`(1-2p)^r`$. As the row grows, this bias shrinks. Comparing many more rows restores a reliable majority. That is why the aspect ratio enters the theorem.

## 3. Replace independence by an experimentally meaningful question

Suppose every specified pair of qubits flips together with probability at most $`p^2`$, and likewise for larger sets. Can we still multiply the single-site means? The subset bounds alone give no such factorization. The bounds let us control rare events, but the sign is an alternating sum of many probabilities.

For a concrete example choose two positions uniformly to host exactly two faults among forty sites. Each site flips with probability $`1/20`$, and the parity is always even. Choosing either one or three faults with equal probability gives the same single-site rate and opposite parity. A complete syndrome could distinguish some combinations of these rows. The [forty-site example](../science/construction.md) adjusts the mixing weights to match labels **jointly with** the syndrome.

## 4. Inspect more than one bit

If a random row has weight $`W`$, there are $`\binom W2`$ faulty pairs. Dividing its expectation by $`\binom r2`$ gives the two-site inclusion probability for an exchangeable row. Matching all the analogous counts up to degree $`k`$ matches all small samples, because a zero can be written as one minus the corresponding fault indicator. This is the step from M10–M11 to [interpolation](../science/interpolation.md).

The reverse direction uses the same counts. A random sample contains only a fraction of the faulty pairs. Dividing by the pair inclusion probability compensates for the missing ones. Doing that at each order lets us estimate the alternating expansion of parity. High orders receive large weights and a single trial can yield a value outside the probability range. The [sampling proof](../science/sampling.md) explains why both the degree and the number of trials matter.

Finish by comparing the two experiments in M30. With exact probabilities we can reconstruct the missing sign distribution approximately. With finite trials the proven cost concerns the majority rule. The [verification program](../verification/README.md) checks the sample calculation directly by enumerating the possible observed counts.
