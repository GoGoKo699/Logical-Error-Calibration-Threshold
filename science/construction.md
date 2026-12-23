# A logical flip hidden in the noise

[Model](model.md) · [Row lemma](interpolation.md) · [Sample costs](sampling.md)

A tempting way to hide a logical error is to toss a coin and flip one qubit in every row. This preserves all syndrome comparisons but changes the single-site error rates. Instead we change **the distribution of the number of flips** in each row. The new distribution can reverse parity while giving a small sample exactly the original statistics.

## Separation theorem

Let $`0\lt p\le1/20`$, $`\lambda=rp\ge100`$ and $`k=\lfloor\lambda/100\rfloor`$. On any odd $`B\ge3`$ rows, compare independent bit flips of rate $`p`$ with the channel below. Both obey the [local stochastic condition](model.md). They give the same joint law of the full syndrome and every adaptive transcript using at most $`k`$ fault labels per row. Nevertheless,

- independent flips give majority failure at most $`\exp(-B(1-2p)^{2r}/2)`$,
- the constructed channel gives exactly $`1/2`$ optimal entanglement fidelity, even if the recovery knows the channel and receives those labels.

The first bound follows from Hoeffding's inequality on independent signs with mean $`\delta=(1-2p)^r`$. With $`B`$ the smallest odd integer at least $`e^{5\lambda}`$, we have $`B\delta^2\ge e^{5\lambda/9}`$, as shown in the [sampling proof](sampling.md). The independent fidelity then tends to one. This choice makes the cost of repetition explicit. At fixed $`p`$ the row length is logarithmic in the total number of qubits. Taking a square array at fixed positive error rate would lose the reliable baseline.

## Building the channel

1. Draw independent signs $`T_i`$ with probabilities $`\Pr(T_i=t)=(1+t\delta)/2`$. These have the same distribution as the row parities before any modification.
2. Draw one independent fair sign $`G`$ for the entire array. Set $`Y_i=GT_i`$.
3. Conditional on these draws, sample the rows independently. Use the [row lemma](interpolation.md) with actual sign $`s=GT_i`$ and reference sign $`t=T_i`$. Draw a weight from $`\nu_{s,t}`$ and place that many flips uniformly without replacement. Apply the corresponding X operators.

The random variables are internal to the noise. Only the stipulated syndrome and labels are available. The construction specifies a correlated Pauli channel, with no assumption about implementing it by short-range physical interactions.

## Why every permitted transcript agrees

For fixed latent signs the observed syndrome always has entries $`T_iT_{i+1}`$. In the independent experiment one may draw these same latent signs and then draw each Bernoulli row conditioned to have sign $`T_i`$.

Fix the investigator's randomness and a particular path of its decision tree. The path prescribes a syndrome and particular values on at most $`k`$ distinct sites of each row. Contradictory repeated answers have zero probability. Otherwise the likelihood given $`T,G`$ is the syndrome indicator times the product of the row probabilities. The row lemma makes each factor equal to its reference value, independently of $`G`$. This holds even for paths that switch rows after every answer. Summing over paths and averaging over the random seed gives the asserted equality of laws. Independent trials preserve equality, including under adaptive choice of the next trial's policy.

Even conditional on $`T`$ and the transcript, $`G`$ remains fair. Thus $`Y_1=GT_1`$ is fair. In each sector the logical noise after a representative correction is

```math
\rho\longmapsto(\rho+X\rho X)/2 .
```

This channel removes coherence between the logical X eigenstates. The [two-correction bound](model.md) proves the fidelity claim for arbitrary quantum recovery. The syndrome and labels are classical. They carry no coherent copy of the hidden coin.

## Why the original stochastic bound survives

For a specified set of sites let $`j_i`$ be its size in row $`i`$. Condition first on the common sign $`G=g`$. The latent signs still have their original independent law. The conditional probability that every designated site is faulty factors over rows after averaging each $`T_i`$ separately.

For $`j_i\le k`$, matching the conditional Bernoulli marginals and averaging over the reference parity gives exactly $`p^{j_i}`$. For $`j_i\gt k`$ the row lemma bounds the probability by $`p^{j_i}`$ even before averaging. The product is at most $`p^{\sum_i j_i}`$ for either value of the coin. This proves the bound on all subsets. Equality holds for singletons, so the smallest valid strength is exactly $`p`$.

The distinction matters. A conditional Bernoulli row of known odd parity can give a single-site probability **above** $`p`$. Applying the bound to every conditional low-order event would invalidate the proof.

## A row of forty qubits

There is a smaller example with one label per row, independent of the large-parameter lemma. Take $`r=40`$, $`p=1/20`$, and $`b=1-2p`$. The reference mean weight conditioned on sign $`t`$ is

```math
a_t=rp\,\frac{1-t b^{r-1}}{1+t b^r}.
```

For actual sign $`s`$, mix the two weights in the table with upper-weight probability $`(a_t-w_{\mathrm{low}})/2`$. Place the flips uniformly.

| Reference | Actual | Weights | Maximum higher-order ratio |
|---|---|---|---|
| Even | Even | 0 and 2 | 0.4971 |
| Even | Odd | 1 and 3 | 0.7219 |
| Odd | Even | 2 and 4 | 0.5940 |
| Odd | Odd | 1 and 3 | 0.8180 |

The final column rounds the largest probability of all faults on a specified set of size $`j\ge2`$, divided by $`p^j`$. Compute it by averaging $`\binom Wj/\binom{40}j`$ over the two weights and dividing by $`p^j`$. Only orders two through four can contribute. The mean gives the correct one-site marginal. The [exact checks](../verification/README.md) verify all four laws and enumerate the joint transcript for three rows.

The example works for any odd row count. With 100,001 rows the independent failure bound is below 0.000019, while the hidden failure is still one half. The three-row check illustrates equality of observations. The larger row count supplies high reliability under independent noise.

## What remains identifiable

For the independent and hidden pair, no number of trials at the stated small inspection budget can resolve the fidelity gap. With access to an entire row the sign is known exactly. [Sampling](sampling.md) closes the order gap for sparse noise by showing that only a constant times $`rp`$ labels in one row suffice at the level of exact probabilities, and explains the statistical cost of using so few labels.
