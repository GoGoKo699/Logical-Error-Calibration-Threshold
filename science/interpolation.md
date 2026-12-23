# Changing parity while preserving local statistics

[Model](model.md) · [Construction](construction.md)

The row construction has two jobs. It must reproduce the statistics of small samples from a row of a specified parity, even when the new row has the opposite parity. It must also keep the chance of many simultaneous faults small. Cutting off the upper tail of a binomial law leaves enough room to do both.

## Row lemma

Let $`r`$ be a positive integer and set

```math
\begin{gathered}
0\lt p\le 1/20,\qquad \lambda=rp\ge100,\\
k=\lfloor\lambda/100\rfloor.
\end{gathered}
```

Write $`W`$ for the number of ones in a row of $`r`$ bits. Its parity sign is $`(-1)^W`$. For every pair of signs $`s,t\in\{+1,-1\}`$, there is an exchangeable law $`\nu_{s,t}`$ with the following properties.

1. Its parity sign is $`s`$ and its weight is at most $`3\lambda`$.
2. On any set of at most $`k`$ sites, its joint law agrees with independent Bernoulli $`p`$ bits conditioned on parity sign $`t`$.
3. For any $`j\gt k`$ specified sites, the probability that all are one is at most $`p^j`$.

All estimates below are uniform in the stated range, including when $`p`$ tends to zero. The proof constructs the weight law explicitly. Given the weight, choose the occupied sites uniformly.

## Raw binomial weights

Let $`\mu`$ be the binomial law with parameters $`r,p`$ and put $`b=1-2p`$. For either sign $`u`$, let $`\alpha_u`$ be the restriction of $`\mu`$ to weights of that sign, with its original mass. Write $`\eta(f)`$ for the sum of $`f`$ against any weight measure $`\eta`$. Define

```math
\begin{aligned}
f_j(w)&=\binom{w}{j},\\
B_j&=\binom{r}{j}p^j,\\
m_u&=\alpha_u(1)=\frac{1+u b^r}{2}.
\end{aligned}
```

For $`0\le j\le r`$,

```math
\alpha_u(f_j)
=\frac{B_j}{2}\bigl(1+u(-1)^j b^{r-j}\bigr).
```

Indeed, count each set of $`j`$ ones separately. Its sign contribution is $`(-1)^j`$ and the remaining independent bits have mean sign $`b^{r-j}`$.

The goal is to match $`\alpha_t(f_j)`$ through degree $`k`$ using weights of sign $`s`$. The degree-zero constraint fixes the final mass at $`m_t`$. We divide by that mass only at the end.

## Interpolating the deficit

Take $`d=0`$ for $`s=+1`$ and $`d=1`$ for $`s=-1`$. Use the nodes

```math
\begin{gathered}
x_i=d+2i,\qquad 0\le i\le k,\\
a=x_k\le0.03\lambda.
\end{gathered}
```

Let $`\tau`$ be the part of $`\alpha_s`$ above $`3\lambda`$ and put $`\Delta=\alpha_t-\alpha_s`$. Start with $`\alpha_s-\tau`$. The missing moments come from $`\Delta+\tau`$.

For the Lagrange basis and interpolant write

```math
\begin{aligned}
L_i(w)&=\prod_{h\ne i}\frac{w-x_h}{x_i-x_h},\\
If&=\sum_{i=0}^k f(x_i)L_i .
\end{aligned}
```

Here the product uses the other nodes. At node $`x_i`$ add mass $`(\Delta+\tau)(L_i)`$. The resulting signed measure $`\beta`$ satisfies

```math
\beta(f)=\alpha_s(f)+\Delta(If)-\tau(f-If).
```

Thus $`\beta(f)=\alpha_t(f)`$ for all polynomials of degree at most $`k`$. It remains to prove positivity and the upper bounds for higher degrees.

## Why the node masses stay positive

The absolute denominator of $`L_i`$ is $`2^k i!(k-i)!\ge k!`$. In the monomial basis, the absolute coefficients of $`L_i`$ are bounded term by term by those of

```math
H(w)=\frac{(w+a)^k}{k!}.
```

The same domination holds in the basis $`f_j`$ because every monomial is a nonnegative combination of the $`f_j`$. For example, $`w^m`$ counts maps from $`m`$ elements to $`w`$ elements grouped by image size.

The raw moment formula gives $`|\Delta(f_j)|\le B_j b^{r-k}`$ for $`j\le k`$. Therefore

```math
|\Delta(L_i)|\le b^{r-k}\mu(H).
```

Use $`H(w)\le100^k e^{0.01(w+a)}`$ from the exponential series and the binomial bound

```math
\mathbb E_\mu e^{vW}\le e^{\lambda(e^v-1)}.
```

Since $`b\le e^{-2p}`$ and $`pk\le\lambda/2000`$, we have $`b^{r-k}\le e^{-1.999\lambda}`$. It follows that

```math
|\Delta(L_i)|\le e^{-1.942\lambda}.
```

Indeed, the exponent divided by $`\lambda`$ is at most

```math
\begin{aligned}
&-1.999+0.01\log100\\
&\quad+e^{0.01}-1+0.0003
\lt -1.942.
\end{aligned}
```

On the discarded tail, all nodes are smaller than $`w`$, so $`|L_i(w)|\le w^k/k!`$. Bound this by $`100^k e^{0.01w}`$. On $`w\gt3\lambda`$ we can increase the exponential rate to $`\log 3`$ while extracting a factor $`e^{-3\lambda(\log3-0.01)}`$. Hence

```math
\begin{aligned}
|\tau(L_i)|
&\le100^k e^{2\lambda-3\lambda(\log3-0.01)}\\
&\le e^{-1.219\lambda}.
\end{aligned}
```

The binomial masses increase up to at least $`a`$, by the adjacent mass ratio $`(r-w)p/((w+1)(1-p))`$. Each node starts with mass at least

```math
(1-p)^r\ge e^{-\lambda/(1-p)}
\ge e^{-1.053\lambda}.
```

This exceeds the sum of the two correction bounds for $`\lambda\ge100`$. All other retained weights keep their original nonnegative masses.

## A lower bound on the discarded mass

Let $`w_*`$ be the first weight of sign $`s`$ strictly above $`3\lambda`$. Then

```math
3\lambda\lt w_*\le3\lambda+2\le3.02\lambda.
```

Let $`P_*=\Pr_\mu(W=w_*)`$. We will use $`P_*\ge e^{-1.60\lambda}`$. To see this, put $`q=w_*/r`$ and write $`D(q\Vert p)`$ for the binary relative entropy in natural units. Stirling's bounds give

```math
P_*\ge
\frac{e^{-rD(q\Vert p)}}{\sqrt{8w_*}}.
```

In detail, the factorial correction in $`n!=\sqrt{2\pi n}(n/e)^n e^{\theta_n}`$ satisfies $`0\lt\theta_n\lt1/(12n)`$. Both $`w_*`$ and $`r-w_*`$ exceed 100, so the prefactor is at least $`e^{-1/600}/\sqrt{2\pi w_*}`$.

Set $`z=w_*/\lambda`$. Expanding the relative entropy gives

```math
\frac{rD(q\Vert p)}{\lambda}
=z\log z+\frac{1-zp}{p}\log\frac{1-zp}{1-p}.
```

Apply $`\log(1-y)\le-y`$ with $`y=(z-1)p/(1-p)`$ to get

```math
\frac{rD(q\Vert p)}{\lambda}
\le z\log z-(z-1)\frac{1-zp}{1-p}.
```

The ratio on the right decreases as either $`z`$ or $`p`$ increases. Thus the entire right side is at most

```math
3.02\log3.02-2\frac{1-3.02/20}{1-1/20}
\lt1.553.
```

Also $`\log(8w_*)/(2\lambda)\le\log(2416)/200\lt0.039`$ since $`\log(24.16\lambda)/\lambda`$ decreases on this range. These two bounds prove the claimed mass estimate.

## Why the higher moments decrease

Fix $`k\lt j\le3\lambda`$. The raw moment identity and $`2p(r-j)\ge1.7\lambda`$ give the first error bound

```math
\begin{aligned}
|\alpha_s(f_j)-m_t B_j|
&\le b^{r-j}B_j\\
&\le e^{-1.7\lambda}B_j .
\end{aligned}
```

For $`j\le a`$ we have $`\binom{a}{j}\le B_j`$ because each factor in $`\binom{a}{j}/\binom{r}{j}`$ is at most $`a/r\le p`$. For $`j\gt a`$ the interpolant vanishes. Consequently

```math
|\Delta(If_j)|\le(k+1)e^{-1.942\lambda} B_j.
```

The decisive point is that interpolation restores only part of the discarded high moments. We show

```math
\tau(f_j-If_j)\ge P_* B_j.
```

For a weight $`w=d+2u`$ above the cutoff, expand the generating polynomial

```math
(1+z)^w=(1+z)^d
\sum_{m=0}^u\binom{u}{m}(2z+z^2)^m.
```

Taking the coefficient of $`z^j`$ gives $`f_j(w)`$. Keeping only $`m\le k`$ gives $`If_j(w)`$, since this truncation is a polynomial in $`u`$ of degree at most $`k`$ agreeing at $`u=0,\ldots,k`$. Every discarded term contributes a nonnegative coefficient. In particular, the remainder is nonnegative throughout the tail.

For $`j\le a`$, take $`u_*=(w_*-d)/2`$. We have $`u_*\ge j`$, and the discarded term $`m=j`$ alone contributes

```math
\begin{aligned}
2^j\binom{u_*}{j}
&=\frac{\prod_{h=0}^{j-1}(w_*-d-2h)}{j!}\\
&\ge\frac{\lambda^j}{j!}\ge B_j.
\end{aligned}
```

Each factor exceeds $`\lambda`$ since $`w_*\gt3\lambda`$ and $`d+2j\le0.07\lambda`$.

For $`j\gt a`$ the remainder at $`w_*`$ is $`\binom{w_*}{j}`$. Each factor $`(w_*-h)/(j-h)`$ for $`0\le h\lt j`$ is at least $`w_*/j`$. Using $`j!\ge(j/e)^j`$ and $`e\lt3`$ gives

```math
\binom{w_*}{j}
\ge (3\lambda/j)^j
\ge \lambda^j/j!
\ge B_j.
```

This proves the tail bound in both cases.

Finally $`k+1\le e^{0.01\lambda}`$. For $`\lambda\ge100`$ this yields

```math
e^{-1.7\lambda}+(k+1)e^{-1.942\lambda}
\lt e^{-1.60\lambda}.
```

The tail term therefore dominates both errors and $`\beta(f_j)\le m_t B_j`$. For $`j\gt3\lambda`$ this follows from the support cutoff.

## From weights to bits

Normalize $`\beta`$ by $`m_t`$ and randomize the positions of the ones uniformly. For $`j`$ specified positions the probability of seeing all ones is

```math
\frac{\beta(f_j)}{m_t\binom{r}{j}}.
```

Through degree $`k`$ this is exactly the corresponding conditional probability for sign $`t`$. Inclusion and exclusion recover every pattern of ones and zeros on those sites. For larger sets the probability is at most $`p^j`$, as required. The [construction](construction.md) uses these two properties separately.
