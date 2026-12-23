# The sign missing from a syndrome

[Science guide](README.md) · [Hidden errors](construction.md) · [Sampling](sampling.md)

A bit flip either changes a row's parity or cancels another flip there. The code can compare adjacent row parities. It needs one absolute parity to locate every error up to a stabilizer. The statistical problem is to learn how often a decoder gets that last sign wrong.

## One logical qubit

Use an odd number $`B\ge3`$ of rows of length $`r\ge2`$. In this orientation of the rectangular Shor code, measure the commuting checks

- $`X_{i,j}X_{i,j+1}`$ for neighbors in each row,
- $`Z^{\otimes r}`$ on row $`i`$ times $`Z^{\otimes r}`$ on row $`i+1`$ for adjacent rows.

Every intersection between an X check and a Z check has even size. Each chain of neighbor checks is independent, as can be seen by starting at its left endpoint. The X and Z families give $`B(r-1)+B-1=Br-1`$ independent stabilizers. Their common positive eigenspace encodes one qubit.

Consider a classical mixture of Pauli X errors. Denote its binary array by $`X`$, distinguishing it from a Pauli operator by context. Write

```math
W_i=\sum_{j=1}^r X_{i,j},
\qquad Y_i=(-1)^{W_i}.
```

All X checks remain positive. The complete nonconstant syndrome is

```math
S_i=Y_iY_{i+1},\qquad 1\le i\lt B.
```

Two errors with the same row parities differ by X stabilizers, since adjacent pairs span the even-weight strings. Reversing every sign multiplies the error, up to stabilizers, by a logical X with one flip per row. This operator commutes with every check and anticommutes with logical Z on the full first row.

For example, a syndrome $`(-1,+1)`$ admits just two sign vectors, $`(+1,-1,-1)`$ and $`(-1,+1,+1)`$. Increasing the row count leaves the same binary ambiguity.

## What a decoder can achieve

Put $`R_1=1`$ and $`R_i=\prod_{j\lt i}S_j`$. Then $`Y_i=Y_1 R_i`$. The majority rule guesses

```math
h(S)=\mathrm{sign}\Big(\sum_i R_i\Big)
```

for $`Y_1`$. It assumes most rows have even parity. Flip the first qubit of each row predicted odd. This corrects exactly when the guess is right. Its failure probability is

```math
L=\mathbb E\frac{1-h(S)Y_1}{2}.
```

The performance measure is entanglement fidelity for one encoded half of a Bell pair, averaged over all trials, with no access to the reference. For each syndrome, identify its two-dimensional sector with the code by applying a representative correction. The conditional logical channel then applies identity or logical X. Write $`q`$ for the probability of identity. A recovery using arbitrary quantum processing has entanglement fidelity at most $`\max(q,1-q)`$.

To prove this, let $`A_\ell`$ be Kraus operators of the remaining qubit recovery. The conditional fidelity is

```math
\frac14\sum_\ell\left(
q|\mathrm{Tr}\,A_\ell|^2
+(1-q)|\mathrm{Tr}(A_\ell X)|^2\right).
```

By Pauli orthogonality the sum of the two squared traces over all Kraus operators is at most $`2\sum_\ell\mathrm{Tr}(A_\ell^\dagger A_\ell)=4`$. Choosing the more likely correction attains the bound. As the physical mixture is already block diagonal in syndrome, even an unrestricted recovery gains nothing by keeping sectors coherent. The proof applies as well with additional classical information by conditioning on it.

Thus optimal syndrome-only fidelity is the probability of correctly guessing $`Y_1`$ from $`S`$. Majority achieves it for independent flips at rate $`p\lt1/2`$, because the sign vector with more positive entries is more probable within each complementary pair. Under general correlated noise majority may be suboptimal.

## What the investigator can observe

In each independent calibration trial the same unknown distribution generates a new array. The investigator receives the full perfect syndrome and may ask which of up to $`m`$ specified positions **in each row** actually flipped. The next site can depend on all previous answers and the syndrome. The investigator sees no logical input or output.

These labels are ideal side information about the realized faults. A hardware measurement of the data qubit would generally disturb the state and would not supply such a label. Giving this information makes an impossibility result stronger. The sampling protocol assumes a way to obtain the labels on calibration trials. It needs a syndrome-only decoder during use.

Fix a known bound $`0\lt p\le1/20`$. For every set $`A`$ of sites require

```math
\Pr(X_a=1\text{ for all }a\in A)\le p^{|A|}.
```

This local stochastic condition limits simultaneous events on **every** subset, even disconnected ones. It allows dependence between faraway rows. The independent Bernoulli law attains equality. The row scale $`\lambda=rp`$ is its expected number of faults in one row and an upper bound for the whole class.

The results concern a single storage interval with perfect checks of weight up to $`2r`$. Rates for a noisy extraction circuit, general Pauli errors, protection from Z faults and thresholds for bounded-weight check families require separate models. See the [related work](../references/README.md) for the distinction between local stochastic bounds and independent fault processes.
