# How many shots reveal the failure rate?

[Model](model.md) · [Construction](construction.md)

A syndrome fixes the relative row signs. One absolute sign would settle the logical ambiguity. We show how to estimate that sign in expectation from a random sample within one row. The estimator sometimes assigns a very large weight to a rare observation. A lower bound shows that the resulting cost in independent shots is intrinsic even if every row can be sampled.

Use the [model](model.md) with row length $`r`$, odd row count $`B`$, local stochastic bound $`p`$ and $`\lambda=rp`$. The syndrome is $`S`$ and the first row sign is $`Y_1`$. Each shot supplies a fresh independent error array from the same unknown law. After seeing the syndrome, the investigator can inspect at most $`m`$ actual error bits **in each row**, with adaptive choices within and across shots. The labels are for estimating performance. The decoder itself sees the syndrome alone.

## What the exact observation law determines

Let $`1\le d\le m\le r`$ and define

```math
\beta_d=\sum_{j=d+1}^{r}\frac{(2\lambda)^j}{j!}.
```

**Population bound.** From the exact law of the syndrome and a uniform sample of $`m`$ distinct sites in the first row, one can construct a joint distribution of the syndrome and first sign within total variation $`\beta_d/2`$ of the truth. Thus the failure probabilities of all syndrome decoders, including the minimum attainable failure, are determined to additive error at most $`\beta_d/2`$. Two laws giving the same observations have failure rates differing by at most $`\beta_d`$ for any fixed decoder or for their respective optimal decoders.

### Estimating the missing sign

Choose the sample independently of the array. Let $`W`$ count errors in the entire first row and $`K`$ count the sampled errors. Use the signed statistic

```math
Z=\sum_{j=0}^{d}(-2)^j
\frac{\binom rj}{\binom mj}\binom Kj.
```

Given the full array $`X`$, each particular set of $`j`$ errors in the row is included with probability $`\binom mj/\binom rj`$. Consequently

```math
\mathbb E[Z\mid X]=\sum_{j=0}^{d}(-2)^j\binom Wj.
```

The full sum equals $`(1-2)^W=Y_1`$. By summing the local stochastic bound over all sets of $`j`$ sites,

```math
\mathbb E\binom Wj\le\binom rj p^j.
```

Taking absolute values of the omitted terms gives

```math
\mathbb E\big|\mathbb E[Z\mid X]-Y_1\big|
\le\beta_d.
```

This argument permits arbitrary correlations inside a shot. In particular it never conditions the local stochastic bound on a syndrome.

### From one sign to all decoders

For each syndrome $`s`$ of positive probability, clip $`\mathbb E[Z\mid S=s]`$ to the interval $`[-1,1]`$ and call the result $`a_s`$. Retain the observed syndrome marginal and assign conditional sign probabilities $`(1\pm a_s)/2`$. Clipping can only reduce the distance to the true conditional mean of $`Y_1`$. The total variation distance of the two joint laws is therefore bounded by

```math
\frac12\mathbb E\big|
\mathbb E[Z-Y_1\mid S]\big|
\le \frac{\beta_d}{2},
```

using the preceding bound and the fact that $`S`$ is determined by $`X`$. Each decoder's conditional loss given the syndrome and true sign is in $`[0,1]`$, including for randomized decisions. The same uniform error bound survives minimization over decoders. The comparison of two compatible laws follows by the triangle inequality.

With $`d=\lceil6\lambda\rceil\le m`$, consecutive tail terms have ratio at most $`1/3`$. The factorial bound $`j!\ge(j/e)^j`$ gives

```math
\beta_d\le\frac32(e/3)^{d+1}.
```

This conclusion assumes exact observation probabilities. Learning a full conditional table from samples can have additional costs.

## Independent shots for majority failure

**Minimax theorem.** Suppose $`0\lt p\le1/20`$ and $`B`$ is the smallest odd integer at least $`e^{5\lambda}`$. Let $`N_*`$ be the least shot budget that guarantees additive error at most $`1/8`$ with probability at least $`2/3`$ for majority failure, uniformly over all allowed laws. As $`\lambda\to\infty`$ with $`\lceil6\lambda\rceil\le m=o(r)`$,

```math
\log N_*=\Theta\big(\lambda\log(r/m)\big).
```

More precisely, the ratio of the left side to $`\lambda\log(r/m)`$ has limit inferior at least $`1/100`$ and limit superior at most $`6`$. The regime implies $`p\to0`$. All logarithms are natural.

### Upper bound using only the first row

Set $`d=\lceil6\lambda\rceil`$. Write $`h(S)`$ for the majority of the row signs relative to the first. The failure indicator is $`(1-h(S)Y_1)/2`$. On each shot compute

```math
U=\frac{1-h(S)Z}{2}.
```

Its bias is at most $`\beta_d/2`$ by the conditional estimate above. Individual values can lie outside the unit interval. Average them before optionally clipping the final estimate.

To bound the second moment, fix the sampled sites. Let $`I_A`$ indicate that all bits in the subset $`A`$ of those sites are faulty. When $`I_A=1`$ and $`|A|=j`$, there are $`2^{K-j}`$ subsets of faults among the remaining sampled sites. Sum over all such subsets $`D`$ to get

```math
\begin{aligned}
\mathbb E[I_A2^K]
&=2^j\sum_D\mathbb E[I_{A\cup D}]\\
&\le (2p)^j(1+p)^{m-j}.
\end{aligned}
```

The sum runs over all subsets of the sample disjoint from $`A`$. Each expectation is at most $`p^{j+|D|}`$. Since $`\binom Kj\le2^K`$, summing over $`A`$ gives

```math
\mathbb E\binom Kj^2
\le\binom mj(2p)^j e^{mp}.
```

Write $`R_j=\binom rj/\binom mj`$. For $`j\ge1`$, the usual binomial bounds $`\binom rj\le(er/j)^j`$ and $`\binom mj\ge(m/j)^j`$ imply $`R_j\le(er/m)^j`$. Also $`R_0=1`$. By Cauchy–Schwarz on the sum for $`Z`$,

```math
\begin{aligned}
\frac{\mathbb E Z^2}{(d+1)e^{mp}}
&\le\sum_{j=0}^{d} R_j\binom rj(8p)^j\\
&\le (er/m)^d e^{8\lambda}.
\end{aligned}
```

Denote the resulting upper bound on $`\mathbb E Z^2`$ by $`V`$. The variance of $`U`$ is at most $`V/4`$. For sufficiently large $`\lambda`$, the bias is at most $`1/16`$. Chebyshev's inequality for the average of $`\lceil192V\rceil`$ independent shots bounds the probability of a further error above $`1/16`$ by $`1/3`$. Since $`mp\le\lambda`$ and $`r/m\to\infty`$, this proves the claimed upper coefficient.

Each shot uses the $`B-1`$ comparisons and only $`m`$ labels in one row. A running product of comparison signs and a running sum give $`h(S)`$ in $`O(B)`$ steps. Counting sampled errors takes $`O(m)`$ steps. Successive terms of $`Z`$ use $`O(d)`$ arithmetic operations by multiplying term $`j`$ by

```math
-2\frac{(r-j)(K-j)}{(m-j)(j+1)}
```

for $`j\lt d`$, stopping at $`j=K`$ if earlier. These are arithmetic counts. Exact computation can use the common denominator $`m(m-1)\cdots(m-d+1)`$, with $`O(d\log(2r))`$ bits per statistic and an additional $`O(\log N)`$ bits to sum $`N`$ shots.

### Lower bound even with adaptive access to all rows

Compare the independent Bernoulli $`p`$ law to the hidden law of the [construction](construction.md). Draw the same independent row signs $`t_i`$ as in the Bernoulli law and a common independent fair sign $`g`$. In the independent experiment row $`i`$ has sign $`t_i`$ and the conditional Bernoulli row law. In the hidden experiment it has sign $`s_i=gt_i`$ and law $`\nu_{s_i,t_i}`$. The syndrome agrees exactly in the two experiments. Conditional on these latent variables, both experiments have independent exchangeable rows.

The hidden majority fails with probability $`1/2`$ by the fair global sign. In the independent law each sign has mean $`\delta=(1-2p)^r`$. Since $`\log(1-x)\ge-x/(1-x)`$ for $`0\le x\lt1`$,

```math
\delta\ge e^{-20\lambda/9},
\qquad B\delta^2\ge e^{5\lambda/9}.
```

Hoeffding's inequality bounds independent majority failure by $`\exp(-B\delta^2/2)`$. Thus the two failure rates eventually differ by more than $`1/4`$.

**One row.** Fix the latent variables and consider the first $`m`$ positions. Let $`q(A)`$ be the probability that every position in $`A`$ is faulty. The probability of seeing exactly the faulty subset $`D`$ is

```math
\sum_{A\supseteq D}(-1)^{|A|-|D|}q(A).
```

By the construction, the two values of $`q(A)`$ coincide for $`|A|\le k=\lfloor\lambda/100\rfloor`$. For $`j=|A|\gt k`$ they are bounded by $`p^j`$ in the hidden law and $`3p^j`$ in the conditional Bernoulli law. In the latter case the conditioning event has probability at least $`(1-\delta)/2\ge1/3`$ for large $`\lambda`$.

Each $`A`$ contributes to $`2^{|A|}`$ exact patterns. Summing absolute differences and dividing by two bounds the conditional row total variation $`\tau`$ by

```math
\begin{aligned}
\tau &\le2\sum_{j=k+1}^{m}\binom mj(2p)^j\\
&\le2\sum_{j=k+1}^{\infty}\frac{(2mp)^j}{j!}\\
&\le4(200e\,m/r)^{k+1}.
\end{aligned}
```

Indeed $`2mp/(k+1)\le200m/r\to0`$, so the tail is eventually bounded by twice its first term.

**The whole transcript.** For each row, supply a list of the first $`m`$ bits to a simulator. Whenever the investigator queries a new site in that row, the simulator returns the next unused bit and records it for repeat queries. Conditional exchangeability and independence across rows make this exact even if the next site depends on answers from other rows. The simulator also receives the syndrome. It needs no latent variables.

Conditional product coupling bounds the probability that any row list differs by $`B\tau`$ per shot. Averaging over the common latent variables leaves the bound unchanged. Couple the lists and syndromes on $`N`$ fresh shots and share all investigator randomness. Even for adaptive strategies the transcript total variation is at most $`NB\tau`$.

An estimator succeeding on both laws yields a test by thresholding at the midpoint of the two failure rates. Its decision probabilities differ by at least $`1/3`$. Consequently $`NB\tau\ge1/3`$, which requires

```math
N\ge\frac1{12B}
\left(\frac r{200e\,m}\right)^{k+1}.
```

Taking logarithms proves the lower coefficient because $`\log B=5\lambda+o(1)`$ and $`\log(r/m)\to\infty`$. This lower bound already holds for a test between two specified laws. It leaves the exact exponent coefficient open.
