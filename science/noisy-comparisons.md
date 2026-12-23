# The shot cost of noisy Shor comparisons

[Code and observations](model.md) · [Sampling with perfect checks](sampling.md) · [Four-row calibration](https://github.com/GoGoKo699/Syndrome-Readout-Self-Calibration/blob/main/science/four-row-calibration.md)

A single row sign fixes the overall orientation of a Shor block once the relative signs are known. Noisy comparisons introduce a second cost. Six detectors can disagree evenly about one row, and the majority can turn on that row. We quantify both costs even when the detector rates must be learned from the same kind of records.

## Experiment and theorem

Take an integer $`u`$ tending to infinity, row length $`r=u^2`$ and the least odd row count $`B\ge e^{5u}`$. Each independent shot draws a fresh set $`X`$ of bit flips from the same unknown law. For every set of sites $`A`$ assume

```math
\Pr(A\subseteq X)\le u^{-|A|}.
```

Write $`Y_i=(-1)^{|X\cap\mathrm{row}\ i|}`$. Each unordered pair $`e=\{i,j\}`$ of cyclic distance one, two or three has a detector reporting a noisy version of $`x_e=Y_i Y_j`$. The $`3B`$ reports are independent given the array. Each detector has two fixed unknown flip probabilities in $`[\rho/2,\rho]`$, one for each input sign. Initially assume $`\mathbb E x_e=0`$ for every checked pair.

Alongside the reports, an observer may request up to $`6u`$ true fault labels **in row one only** per shot. Choices may be adaptive. No logical output is observed. The target is the failure probability of ideal majority decoding,

```math
L=\Pr\left(\sum_{i=1}^{B}Y_i\lt0\right).
```

**Minimax theorem.** Let $`N_*`$ be the least number of shots sufficient to estimate $`L`$ within $`1/8`$ with probability at least $`2/3`$, uniformly over the allowed laws and detector rates. For a sufficiently small absolute constant $`\rho_0\gt0`$, uniformly in $`0\le\rho\le\rho_0`$,

```math
\log N_*=\Theta(u\log u+B\rho^3).
```

In particular, $`\rho=B^{-1/4}`$ gives **$`N_*=\exp(\Theta(B^{1/4}))`$**. The order holds with known rates as well. Dropping the unbiasedness assumption leaves the same shot order by the calibration extension below.

## Learning the detector channels

Let $`R_e`$ denote the report and $`a_e,b_e`$ the flip probabilities on positive and negative inputs respectively. Write

```math
\begin{aligned}
\mathbb E[R_e\mid X]&=m_e+d_e x_e,\\
m_e&=b_e-a_e,\qquad d_e=1-a_e-b_e.
\end{aligned}
```

Unbiasedness gives $`m_e=\mathbb E R_e`$. Every simple cycle has true product one. Conditional independence therefore gives a product of contrasts. In the complete graph on four consecutive rows containing $`e`$, take the two triangles $`T_1,T_2`$ sharing $`e`$ and their symmetric difference $`Q`$, a quadrilateral. Then

```math
c_C=\mathbb E\prod_{e\in C}(R_e-m_e)=\prod_{e\in C}d_e,\qquad
d_e=\sqrt{\frac{c_{T_1}c_{T_2}}{c_Q}}.
```

Only the shared edge survives cancellation. Since $`d_e\ge1-2\rho`$, the positive root is well conditioned. Recover the rates as $`(1-d_e\mp m_e)/2`$ and clip each to its allowed interval.

The [four-row calibration proof](https://github.com/GoGoKo699/Syndrome-Readout-Self-Calibration/blob/main/science/four-row-calibration.md) gives the precise guarantee we use. From $`O(\eta^{-2}\log B)`$ independent shots, with probability at least $`11/12`$ every fitted channel has expected column total variation error $`O(\eta)`$ under its true input distribution. Each shot covers all the four-row blocks. With biased true products, the same guarantee follows by fitting the eight valid six-edge words and the allowed channels jointly on each block. The guarantee averages over the actual inputs so it also covers a never-used column.

## Recovering relative signs in expectation

First consider correct channel parameters. Independently replace each report by a random sign with conditional mean

```math
(1-4\rho)\frac{R_e-m_e}{d_e}.
```

Its magnitude is at most one since $`|m_e|\le\rho/2`$ and $`d_e\ge1-2\rho`$. Given the array, these new reports are the true products with independent symmetric flips of probability $`q=2\rho`$.

For $`z_i=Y_i Y_{i+1}`$ use the direct edge and four two-edge paths through $`i-2,i-1,i+2,i+3`$, with cyclic indices. Multiply the reports on each path and take the majority of the five products. The paths for one vote are edge-disjoint and each errs with probability at most $`2q`$. Thus

```math
\widehat z_i=z_i(-1)^{E_i},\qquad
\Pr(E_i=1)\le\delta,\qquad
\delta=\binom53(2q)^3.
```

The error vector is independent of the array. Its coordinates can be strongly dependent. For example, flipping just the edges joining $`i+1`$ to $`i-1,i,i+2`$ within two neighboring votes makes both votes wrong. This event has probability of order $`q^3`$.

Join vote indices at cyclic distance at most five to form a dependency graph of maximum degree $`D=10`$. Each vote touches only rows $`i-2,\ldots,i+3`$. Two sets without a cross edge therefore use disjoint independent noise variables.

### A bound for the exact inverse

Work on functions of the full sign cube, including strings that violate $`\prod_i z_i=1`$. Let $`T_i`$ flip coordinate $`i`$ and use the operator norm induced by the sup norm. All shifts commute. For index sets $`U,C`$ define

```math
\begin{aligned}
K_U&=\mathbb E\prod_{i\in U}[I+E_i(T_i-I)],\\
w_C&=\Pr(E_i=1\ \text{for all }i\in C)\prod_{i\in C}(T_i-I).
\end{aligned}
```

In particular $`K_\varnothing=I`$. In the expansion of $`K_U`$, the weight of a selected set factors over its connected components. Separate the terms omitting $`v\in U`$ from those with component $`C`$ containing $`v`$. Write $`N[C]`$ for the component together with all its neighbors. This gives the exact recursion

```math
K_U=K_{U\setminus\{v\}}+
\sum_{\substack{v\in C\subseteq U\\ C\ \mathrm{connected}}}
w_C K_{U\setminus N[C]}.
```

We prove by induction on $`|U|`$ that $`K_U`$ is invertible and that

```math
\left\|K_{U\setminus\{v\}}K_U^{-1}\right\|\le1+O(\delta)\le2.
```

The empty set starts the induction. Multiply the recursion by $`K_{U\setminus\{v\}}^{-1}`$. For a component of size $`s`$, deleting the remaining neighbors and component vertices takes at most $`(D+1)s`$ further deletions. Telescoping the smaller ratios bounds their product in norm by $`2^{(D+1)s}`$.

By choosing a vertex and discarding its neighbors repeatedly we obtain at least $`\lceil s/(D+1)\rceil`$ mutually independent errors in the component. Hence $`\|w_C\|\le2^s\delta^{\lceil s/(D+1)\rceil}`$. A walk around a spanning tree starting at $`v`$ visits the whole component in $`2(s-1)`$ steps. There are at most $`D^{2(s-1)}`$ possible components. Consequently

```math
\left\|K_U K_{U\setminus\{v\}}^{-1}-I\right\|
\le\sum_{s\ge1}(D^2 2^{D+2})^s\delta^{\lceil s/(D+1)\rceil}
=O(\delta).
```

Grouping consecutive blocks of $`D+1`$ terms gives a convergent geometric bound for small enough $`\delta`$. The Neumann series now proves the inverse ratio bound and closes the induction. Telescope all deletions to get

```math
K=K_{[B]},\qquad \|K^{-1}\|\le \exp(O(B\rho^3)).
```

Define the relative majority on the entire cube by ignoring the closing edge,

```math
h(z)=\mathrm{sgn}\left(\sum_{i=1}^B\prod_{j\lt i}z_j\right),\qquad G=K^{-1}h.
```

The empty product is one. On physical strings $`Y_1h(z)`$ is the sign of the row sum. Since $`K`$ averages over the vote errors, $`\mathbb E[G(\widehat z)\mid X]=h(z)`$ and $`\|G\|_\infty\le\exp(O(B\rho^3))`$.

## Estimating the absolute sign and paying for precision

Use the [first-row sampling statistic](sampling.md#estimating-the-missing-sign). Sample $`m=6u`$ distinct positions uniformly in row one, independently of the array and reports. Let $`J`$ count sampled faults and $`W`$ count all faults in the row. Each fixed set of $`j`$ faults is included with probability $`\binom mj/\binom rj`$, so

```math
\begin{aligned}
Z&=\sum_{j=0}^m(-2)^j\frac{\binom rj}{\binom mj}\binom Jj,\\
\mathbb E[Z\mid X]&=\sum_{j=0}^m(-2)^j\binom Wj.
\end{aligned}
```

The full sum is $`Y_1`$. The unconditional subset bound gives $`\mathbb E\binom Wj\le\binom rj u^{-j}`$. The omitted terms satisfy

```math
\mathbb E|\mathbb E[Z\mid X]-Y_1|
\le\sum_{j\gt6u}\frac{(2u)^j}{j!}
\le\tfrac32(e/3)^{6u+1}=o(1).
```

The last inequality uses the ratio bound $`1/3`$ and $`j!\ge(j/e)^j`$. Also $`|Z|\le\sum_{j\le m}2^j\binom rj=\exp(O(u\log u))`$. Use the score

```math
U=\frac{1-ZG(\widehat z)}2.
```

Given the array the two factors are independent, so their conditional means multiply. The inverse cancels before we bound the truncation error. Thus the score has bias $`o(1)`$ and absolute value at most $`M=\exp(C[u\log u+B\rho^3])`$ for a sufficiently large fixed $`C`$.

Calibrate on separate shots with $`\eta=c/(BM)`$ for a small absolute $`c`$. Given a good fit, compare the actual reports to reports from the fitted channels on the same fresh array. Couple each pair of reports using its column total variation error, then use identical postprocessing and label samples. The probability of any mismatch is $`O(B\eta)`$ after averaging over the array. This changes the score mean by at most $`O(MB\eta)`$.

Take the truncation and calibration biases each below $`1/32`$. With $`O(M^2)`$ fresh shots, Hoeffding's inequality bounds the sampling error by $`1/16`$ except with probability $`1/12`$. Adding the calibration failure probability gives at most $`1/6`$. Including the calibration shots, the total is $`\exp(O(u\log u+B\rho^3))`$ since $`\log B=5u+o(1)`$.

## Two lower bounds

If two target values differ by more than $`1/4`$, thresholding a successful estimator at their midpoint yields a test whose decision probabilities differ by at least $`1/3`$. If the two single-shot observations can be coupled to disagree with probability at most $`d`$ for every policy, the transcript over $`N`$ shots has total variation at most $`Nd`$. Couple fresh shots while histories agree and use the same private randomness. This also covers adaptive queries. Thus $`Nd\ge1/3`$.

### Hiding the first-row sign

Fix $`Y_1=g`$ under hypothesis $`g=\pm1`$. Pair the remaining rows by matching the two halves of their ordered list. Assign independent fair opposite signs to each pair. No pair is checked, all checked products are unbiased, and the background sums to zero. Global reversal exchanges the hypotheses and leaves every check unchanged. Give each negative background row one independently uniform fault and each positive row none.

In row one choose $`u`$ uniformly random active positions. Draw their bits uniformly subject to parity sign $`g`$, with zeros elsewhere. Any $`k`$ specified positions are active with probability at most $`u^{-k}`$. Together with the independent background fault locations this implies the subset bound.

Even if membership in the active set is revealed at each queried position, every proper subset of its bits is uniform under either parity. Couple the answers until the last active site is queried. Unseen active positions remain uniform among the unqueried positions, so the probability of reaching them all is at most

```math
\frac{\binom{6u}u}{\binom{u^2}u}\le(6/u)^u.
```

The targets differ by one. The testing bound gives $`\log N_*\ge u\log(u/6)-\log 3`$.

### Hiding a majority among six noisy reports per sign

Let $`n`$ be the largest odd integer at most $`B/4`$. Place hidden signs $`V_1,\ldots,V_n`$ on rows $`2,6,\ldots,4n-2`$. They have cyclic separation at least four. Pair the remaining rows across the two halves of their ordered list as above, independently of the hidden signs. Paired rows have cyclic separation at least $`(B-n)/2\gt3`$. Every check contains a fair background sign independent of its neighbor. The background cancels, leaving $`L=\Pr(S\lt0)`$ for $`S=\sum_j V_j`$.

Give every negative row one independently uniform fault and each positive row none. A set containing two sites in a row cannot be fully faulty. Otherwise its all-fault probability is at most $`u^{-2|A|}`$ even given the signs.

Fix both directional rates at $`\rho`$. Reveal the background signs and their fault locations, including the entire first row. Background-only reports can be simulated. Removing the known neighbor signs leaves six independent noisy copies per hidden sign. A tie has probability

```math
\tau=20\rho^3(1-\rho)^3.
```

Conditional on a tie the twenty possible words are uniform under either sign. An oracle that independently erases each sign with probability $`\tau`$ and otherwise reveals it can simulate all six reports. On an erasure generate a uniform tied word. On a reveal sample the report law conditioned on no tie. Thus an upper bound on distinguishability for this stronger oracle holds for the original observations.

### Two laws near the majority boundary

Under uniform independent signs let $`P=\prod_j V_j`$ and $`\theta=\arcsin(2/3)\lt\pi/4`$. Define

```math
\begin{aligned}
f(s)&=\frac{\sin^2(\theta s)}{s^2},\qquad Z_0=\mathbb E f(S),\\
\mu_\pm(v)&=\frac{2^{-n}(1\pm P(v))f(S(v))}{Z_0}.
\end{aligned}
```

Reversal preserves the weight and swaps the product parities because $`n`$ is odd. Both laws therefore normalize. For each absolute sum exactly one sign survives in each law. Their central slices are opposite. The central binomial mass is largest and $`f(1)=4/9`$, so each law's ratio of tail mass to central mass is at most

```math
R=\frac94\sum_{k\ge1}(2k+1)^{-2}
=\frac94(\pi^2/8-1)\lt0.526.
```

The majority gap is at least $`(1-R)/(1+R)\gt0.31`$. Concentrating the weight near the center matters here. Conditioning the uniform measure on product parity alone gives a gap of just $`2^{1-n}\binom{n-1}{(n-1)/2}=O(n^{-1/2})`$.

### Cancellation under erasures

Write $`Q`$ for one coordinate's erasure channel. The complex signed input mass $`v e^{itv}/2`$ gives output masses $`(1-\tau)e^{it}/2`$, $`-(1-\tau)e^{-it}/2`$ and $`i\tau\sin t`$ on positive, negative and erased symbols respectively. Their absolute values sum to $`1-\tau+\tau|\sin t|`$. By the product structure,

```math
\left\|Q^{\otimes n}\left(2^{-n}P(v)e^{itS(v)}\right)\right\|_1
=(1-\tau+\tau|\sin t|)^n.
```

Squaring the integral of $`e^{its}/2`$ over $`[-\theta,\theta]`$ gives

```math
f(s)=\frac14\int_{-2\theta}^{2\theta}(2\theta-|t|)e^{its}\,dt.
```

The nonnegative kernel has mass $`\theta^2`$ and on its support $`|\sin t|\le\sin(2\theta)=4\sqrt5/9\lt1`$. Apply the triangle inequality. The factor two in the difference of laws cancels the half in total variation, giving

```math
\begin{aligned}
\mathrm{TV}(Q^{\otimes n}\mu_+,Q^{\otimes n}\mu_-)
&\le\frac{\theta^2}{Z_0}[1-\tau(1-\sin(2\theta))]^n
\\&\le C\sqrt n\,e^{-cn\tau}.
\end{aligned}
```

Here $`Z_0\ge(4/9)\Pr(|S|=1)\ge c'/\sqrt n`$ by the central binomial estimate under the uniform law. Since $`n=\Theta(B)`$ and $`\tau=\Theta(\rho^3)`$, testing gives $`\log N_*\ge c_1B\rho^3-O(\log B)`$.

When $`B\rho^3\ge u\log u`$, the subtraction is lower order. Otherwise the first-row bound already controls the sum up to a constant. This proves the theorem. At $`\rho=B^{-1/4}`$ the majority lower bound alone applies even with known symmetric detectors and full access to row one.

## A local implementation at the stated rate

At $`\rho=B^{-1/4}`$ with unbiased checks, the shot order can be attained with $`O(B)`$ arithmetic and random sampling operations per shot at fixed interaction range. The constants can be large. This count treats real arithmetic as one operation.

Fix a deletion order. When deleting $`v`$ from the remaining set $`U`$, define

```math
R_v=K_U K_{U\setminus\{v\}}^{-1},\qquad
A_v=\sum_{\substack{v\in C\subseteq U\\ C\ \mathrm{a\ clique}}}w_C.
```

Include the singleton. The ratio proof gives $`R_v=I+A_v+O(\delta^2)`$ uniformly and $`\|A_v\|=O(\delta)`$. Indeed, components of size above $`D+1`$ contribute $`O(\delta^2)`$ by the same grouped series. Each smaller nonclique contains two nonadjacent vertices with independent errors, giving simultaneous probability at most $`\delta^2`$. Only boundedly many smaller connected sets contain $`v`$. For each retained term, the extra deletion ratios multiply to $`I+O(\delta)`$ by the inverse proof, multiplying a weight of size $`O(\delta)`$.

All operators commute and $`\prod_v R_v=K`$. Pair each ratio with its local correction before taking norms. For $`F=\prod_v(I-A_v)`$ we get

```math
\|KF-I\|\le (1+C\delta^2)^B-1=O(B^{-1/2}).
```

Use $`Fh`$ in place of $`G`$. Given the array the two factors now average to $`KFh`$ and $`\mathbb E[Z\mid X]`$. The latter has mean absolute value at most $`1+o(1)`$ by the first-row bound. Thus the extra bias vanishes.

Expand each local factor into shifts, keeping duplicates if convenient. Their absolute coefficients sum to at most

```math
1+\sum_C 2^{|C|}\Pr(E_i=1\ \text{for all }i\in C)=1+O(\delta).
```

All these probabilities can be computed by enumerating raw flips in a fixed neighborhood. Independently sample one shift per factor in proportion to its absolute coefficient. Apply the shifts to the observed votes, evaluate the relative majority once, and multiply by every sampled coefficient sign and every local absolute sum. Given the votes this averages to $`(Fh)(\widehat z)`$ and has magnitude at most $`\exp(O(B\delta))`$. The concentration and calibration bounds therefore carry over.

For a finite check, enumerating the $`2^{13}`$ raw patterns for neighboring votes gives marginal error $`56q^3+O(q^4)`$ and joint error $`5q^3+O(q^4)`$. An inverse built from the two marginals misses a contribution already at order three. The clique correction retains this contribution.
