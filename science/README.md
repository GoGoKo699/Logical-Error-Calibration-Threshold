# From error records to a logical guarantee

[Overview](../README.md) · [Related work](../references/README.md) · [Exact checks](../verification/README.md)

Imagine knowing the frequency of **every** syndrome on a quantum memory. On separate calibration trials, a monitor can even tell you which of several chosen qubits actually flipped. Can an undetected dependence among the faults still destroy the stored state?

The answer turns on how many sites the monitor can examine within a single row in one trial. Repeating a very narrow inspection on fresh trials can never supply the missing information.

## Reading order

1. [Code and observations](model.md) explains the reduction to a binary prediction problem. Even a quantum recovery with full knowledge of the channel cannot improve on guessing the more probable of the two complementary sign vectors.
2. [Hidden logical flip](construction.md) gives two channels and a worked example with row length 40. A common random sign changes the logical action while keeping the syndrome fixed.
3. [Changing parity](interpolation.md) proves the key probability lemma. Truncating the weight distribution and correcting small moments controls all larger fault sets simultaneously.
4. [Sampling and precision](sampling.md) turns an estimate of the first row's sign into a calibration protocol. The last section proves a lower bound for every adaptive sampling policy in the model.
5. [Noisy comparisons](noisy-comparisons.md) adds unknown directional readout errors. It proves the shot bound by combining calibration, a correction for correlated votes and two testing examples.

## Which threshold with perfect checks?

Take the smallest odd row count $`B\ge e^{5\lambda}`$, where $`\lambda=rp`$ and $`0\lt p\le1/20`$. The allowed laws are local stochastic at strength $`p`$. The system has $`Br`$ data qubits. A trial provides the syndrome and at most $`m`$ fault labels per row.

Let $`D_m`$ be the largest difference in optimal syndrome-only entanglement fidelity between two such laws agreeing on every allowed observation distribution. For $`\lambda\ge100`$, the construction implies

```math
D_{\lfloor\lambda/100\rfloor}
\ge \frac12-\exp(-B(1-2p)^{2r}/2).
```

The sampling proof gives

```math
D_{\lceil6\lambda\rceil}
\le \frac32(e/3)^{\lceil6\lambda\rceil+1}.
```

Thus the smallest inspection budget that brings the ambiguity below any fixed tolerance strictly between zero and one half is of order $`\lambda`$ as $`\lambda`$ grows. The bounds hold as well for the failure probability of the fixed majority decoder. Exact probabilities suffice for this conclusion. The constants leave an interval where the precise transition is unknown.

## Why observations can be sufficient yet impractical

Estimating majority failure to within one eighth, with success probability at least two thirds, takes

```math
\exp\!\big[\Theta(\lambda\log(r/m))\big]
```

independent trials when $`\lceil6\lambda\rceil\le m=o(r)`$ and $`\lambda\to\infty`$. For instance, take $`r=u^2`$, $`p=1/u`$ and $`m=6u`$ for growing integers $`u`$. Then the exact law is informative but the number of trials grows as $`\exp[\Theta(u\log u)]`$. Reading a whole row would give the failure indicator directly in each trial. The intermediate regime with a fixed fraction of a row inspected lies outside this shot theorem.

The bounds above concern bit flips in one perfect-check interval. Access to a logical test output would change the calibration task. The one-half fidelity example here leaves open the performance of codes designed to handle arbitrary local stochastic noise.

## When readout adds a second cost

The [noisy experiment](noisy-comparisons.md) replaces perfect checks with one report per cyclic pair at distances one through three. Only row one can be inspected. With $`6u`$ labels there, the exponent grows by an additional term of order $`B\rho^3`$. The target remains ideal majority failure. The procedure estimates an ensemble probability without reconstructing each shot’s true syndrome.
