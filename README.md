# Can local error checks certify a quantum memory?

Two quantum memories can produce **exactly the same error syndromes** and agree on every permitted inspection of the underlying faults. One preserves an encoded qubit with fidelity approaching one. The other has optimal entanglement fidelity **one half**, even when the decoder knows the noise law.

[Scientific account](science/README.md) · [Learning guide](learning/README.md) · [30 milestones](learning/milestones.md) · [Related work](references/README.md) · [Exact checks](verification/README.md)

## When the comparisons are noisy

[**Syndrome Readout Self-Calibration**](https://github.com/GoGoKo699/Syndrome-Readout-Self-Calibration) shows how four consecutive rows reveal the directional detector errors. The [noisy comparison theorem](science/noisy-comparisons.md) here determines how many shots it takes to estimate the probability of a negative row majority after that calibration.

Take rows of $`u^2`$ sites, fault bound $`1/u`$, and the least odd $`B\ge e^{5u}`$. Use at most $`6u`$ true labels from row one. Each pair at cyclic distance one through three has one independent detector with fixed unknown flip rates in $`[\rho/2,\rho]`$. For small $`\rho`$, additive error one eighth and success probability two thirds, the minimax cost satisfies

```math
\log N_*=\Theta(u\log u+B\rho^3).
```

At $`\rho=B^{-1/4}`$ this takes $`\exp(\Theta(B^{1/4}))`$ shots **even with known rates**. A three-against-three split can hide the sign of a row. The [four-row proof](https://github.com/GoGoKo699/Syndrome-Readout-Self-Calibration/blob/23dd51ca56540df0939e8c757087a37e5d054cb0/science/four-row-calibration.md) gives a direct formula for unbiased comparisons and a weighted guarantee for biased inputs.

## The missing sign with perfect comparisons

A rectangular Shor code compares the parity of bit flips in adjacent rows. The comparisons survive a reversal of every row parity. That reversal changes the logical qubit.

The [construction](science/construction.md) hides a fair coin in this global reversal. It redistributes faults within each row so that small samples, even chosen after seeing the syndrome, give exactly the same answers in distribution as independent flips. Both noise laws satisfy the same stringent bound. Any specified set of $`j`$ sites all flip with probability at most $`p^j`$.

For example, take **40 qubits per row**, a 5% flip rate and 100,001 rows. An observer can inspect one true fault label in every row on every trial. The independent model’s failure probability is below 0.000019. Under the correlated model even optimal recovery fails half the time. No number of fresh trials with those observations distinguishes the models.

## How many sites must be inspected?

Let $`r`$ be the row length, $`0\lt p\le1/20`$ and $`\lambda=rp`$. Count the number of revealed fault labels **per row per trial**. Use the smallest odd row count at least $`e^{5\lambda}`$ so that independent flips remain correctable as $`\lambda`$ grows.

| Access | What follows |
|---|---|
| Up to $`\lfloor\lambda/100\rfloor`$ labels in every row | The two channels agree on every adaptive transcript for $`\lambda\ge100`$. |
| $`\lceil6\lambda\rceil`$ random labels in one row | The exact observation law determines optimal syndrome-only fidelity up to exponentially small error in $`\lambda`$. |
| One complete row | The syndrome and that row reveal whether majority decoding succeeded on this trial. |

The [inspection threshold](science/README.md) therefore scales as the expected number of independent faults in one row. The constants in the table are sufficient bounds.

## How many trials with perfect checks?

Sample $`m`$ sites uniformly without replacement in one row. Count faulty subsets in the sample and correct for the chance of including each subset. The resulting [parity estimator](science/sampling.md), implemented in [estimate.py](verification/estimate.py), uses the syndrome to estimate majority-decoder failure.

When $`\lceil6\lambda\rceil\le m=o(r)`$ and $`\lambda\to\infty`$, the worst-case number of independent trials for additive error one eighth and success probability two thirds is

```math
N_*=\exp\!\big[\Theta(\lambda\log(r/m))\big].
```

The lower bound allows adaptive inspection of every row. This finite-data statement concerns a fixed decoder. Estimating the optimal decoder’s performance from finitely many trials is a separate question.

## Scope and reproduction

The [original model](science/model.md) allows arbitrary correlations within one interval of bit flips, subject to the stated subset bound. It assumes perfect syndrome measurements, growing check weights and an ideal monitor supplying the selected fault labels. It gives no hardware prescription for obtaining those labels. Direct access to logical test outcomes changes the problem.

Run the [standard-library verification](verification/README.md) from the repository root.

```sh
python3 verification/verify.py
```

The checks use integer and rational arithmetic for the worked example, the higher-order probability bounds and the sampling estimator. The [row proof](science/interpolation.md) establishes the general result. For noisy comparisons, run the [additional checks](verification/README.md#noisy-comparisons).

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
