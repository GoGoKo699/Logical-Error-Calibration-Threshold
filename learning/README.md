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

With exact observation probabilities, this reconstructs the missing sign distribution approximately for every syndrome decoder. The finite-trial result concerns the majority rule. The [verification program](../verification/README.md) checks the sample calculation by enumerating observed counts.

## 5. Calibrate a noisy comparison

Write $`Y_i=+1`$ for an even number of faults in row $`i`$ and $`Y_i=-1`$ for an odd number. Now arrange the rows in a cycle and compare every pair at distance one, two or three. A detector reports $`Y_iY_j`$ with a possible sign error. Its two flip rates, one for each input sign, are fixed in $`[\rho/2,\rho]`$. Reports are independent given the fault array. The comparisons still leave the overall sign undetermined.

**Try four consecutive rows.** Multiply the true products around the triangle of rows 1, 2 and 3. Each row occurs twice, so the answer is always one. The same holds around rows 1, 2 and 4. Both triangles contain the edge joining rows 1 and 2.

Suppose each true comparison has mean zero. Subtract each report’s mean and let $`c_C`$ be the expected product of these centered reports around a cycle $`C`$. Each detector contributes a factor equal to one minus the sum of its flip rates. This factor is its contrast. Multiplying the two triangle moments counts the shared contrast twice. Dividing by the moment for the outer cycle removes the other four factors.

```math
d_{12}^2=\frac{c_{123}\,c_{124}}{c_{13241}}.
```

To check the arithmetic, suppose each triangle gives $`0.9^3`$ and the outer cycle gives $`0.9^4`$. The contrast is $`0.9`$. The two rates sum to $`0.1`$. If the report also has mean zero, each flip rate is $`0.05`$. This illustrates the identity alone. The [four-row derivation](https://github.com/GoGoKo699/Syndrome-Readout-Self-Calibration/blob/main/science/four-row-calibration.md) explains the role of centering. With biased true comparisons, the [joint proof](../science/noisy-comparisons.md) instead fits the frequencies of the six reports together and controls the error averaged over inputs that occur.

## 6. Count the shots needed for majority

After calibration we can add randomness to give every report the same symmetric flip rate $`2\rho`$. To compare consecutive rows, take the direct report and four more votes through their common neighbors. A vote through a neighbor multiplies two reports, so the neighbor’s true sign cancels. Three of the five paths must fail to reverse the majority. The paths share no edges within this vote, giving error probability $`O(\rho^3)`$. Neighboring votes reuse reports. Correcting their joint errors is the step from M25 to M26.

Now take growing integers $`u`$, row length $`r=u^2`$, fault bound $`p=1/u`$ and the smallest odd $`B\ge e^{5u}`$. On each fresh shot we may inspect up to $`6u`$ actual fault labels **in row one only**. We see no logical output. The target is the failure probability of the ideal majority rule,

```math
L=\Pr\!\left(\sum_i Y_i\lt0\right).
```

To estimate it within $`1/8`$ with probability at least $`2/3`$, the required number of independent shots for sufficiently small $`\rho\ge0`$ satisfies

```math
\log N_*=\Theta(u\log u+B\rho^3).
```

The first term measures the difficulty of learning the absolute sign from a partial row. The second persists even with known detector rates. In the lower-bound example with symmetric rates equal to $`\rho`$, six reports about a hidden row can split three against three. A tie has probability $`20\rho^3(1-\rho)^3`$ and reveals nothing about that row’s sign. M29 explains how many such rows can hide a difference in majority failure.

At $`\rho=B^{-1/4}`$ the second term is $`B^{1/4}`$ and dominates. Under the zero-mean assumption the local correction uses $`O(B)`$ arithmetic and sampling operations per shot, while the required shot count is exponential in $`B^{1/4}`$. See [noisy comparisons](../science/noisy-comparisons.md) for both bounds and the distinction between arithmetic and bit costs.
