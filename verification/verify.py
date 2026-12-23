"""Exact finite checks for parity matching and sampling without replacement.

Parity bits 0 and 1 denote the signs +1 and -1, respectively.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb, factorial, prod

from estimate import score


def check(condition, message):
    """Keep checks active even when Python runs with optimizations."""
    if not condition:
        raise AssertionError(message)


def binomial_masses(r, p):
    """Return integer masses for Binomial(r, p), scaled by p.denominator**r."""
    a, b = p.numerator, p.denominator
    weights = [(b - a) ** r]
    for w in range(r):
        numerator = weights[-1] * (r - w) * a
        value, remainder = divmod(numerator, (w + 1) * (b - a))
        check(remainder == 0, f"inexact binomial recurrence at {w}")
        weights.append(value)
    check(sum(weights) == b ** r, "binomial masses do not sum to one")
    return weights


def interpolate(raw, t, s, k, cutoff):
    """Match raw parity t on parity s. Return integer weights and normalizer."""
    # Parity t is the target. Only the starting law on parity s is truncated.
    nodes = range(s, s + 2 * k + 1, 2)
    check(nodes[-1] <= cutoff < len(raw), "invalid interpolation range")
    base = [raw[w] if w % 2 == s else 0 for w in range(cutoff + 1)]
    delta = [(x if w % 2 == t else 0) - (base[w] if w <= cutoff else 0)
             for w, x in enumerate(raw)]

    # A common denominator clears all Lagrange fractions before summation.
    scale = 2 ** k * factorial(k)
    weights = [scale * x for x in base]
    for node in nodes:
        others = [z for z in nodes if z != node]
        denominator = prod(node - z for z in others)
        check(scale % denominator == 0, "nonintegral interpolation scale")
        correction = sum(x * prod(w - z for z in others)
                         for w, x in enumerate(delta) if x)
        weights[node] += correction * (scale // denominator)
    return weights, scale * sum(raw[t::2])


def binomial_sums(weights):
    """Compute all sums of weight[w] times binom(w,j) using only additions."""
    # Horner evaluation at 1+x gives all coefficients in one pass.
    coefficients = []
    for mass in reversed(weights):
        coefficients.append(0)
        for j in range(len(coefficients) - 1, 0, -1):
            coefficients[j] += coefficients[j - 1]
        coefficients[0] += mass
    return coefficients


def verify_row(raw, p, t, s, k, law, support):
    """Verify the entire support, all matched moments and every higher order."""
    r = len(raw) - 1
    weights, normalizer = law
    label = f"r={r}, t={t}, s={s}"
    check(normalizer > 0 and sum(weights) == normalizer, f"{label} mass")
    check(all(x >= 0 for x in weights), f"{label} negative weight")
    check({w for w, x in enumerate(weights) if x} == set(support),
          f"{label} unexpected support")
    check(all(w <= r and w % 2 == s for w in support), f"{label} parity")

    # Dividing coefficient j by normalizer * binom(r,j) gives the chance
    # that all j specified positions are in error, by exchangeability.
    moments = binomial_sums(weights)
    target_mass = sum(raw[t::2])
    for j in range(k + 1):
        target = sum(raw[w] * comb(w, j) for w in range(t, r + 1, 2))
        check(moments[j] * target_mass == target * normalizer,
              f"{label} mismatch at order {j}")
    # Orders above the support have zero inclusion probability.
    for j in range(k + 1, len(moments)):
        left = moments[j] * p.denominator ** j
        right = normalizer * comb(r, j) * p.numerator ** j
        check(left <= right, f"{label} inclusion bound at order {j}")


def verify_interpolation(r, p):
    mean = r * p
    check(0 < p <= Fraction(1, 20) and mean >= 100, "parameter range")
    k, cutoff = int(mean / 100), int(3 * mean)
    raw = binomial_masses(r, p)
    for t, s in product(range(2), repeat=2):
        law = interpolate(raw, t, s, k, cutoff)
        verify_row(raw, p, t, s, k, law, range(s, cutoff + 1, 2))
    print(f"PASS  r={r}, p={p}, k={k}, cutoff={cutoff}  "
          f"four parity pairs, orders 0 through {r}")


def two_point_law(raw, t, s):
    """Bracket the conditional mean of parity t by weights of parity s."""
    mass = sum(raw[t::2])
    first = sum(w * raw[w] for w in range(t, len(raw), 2))
    low = s + 2 * ((first - s * mass) // (2 * mass))
    high = low + 2
    weights = [0] * (high + 1)
    weights[low] = high * mass - first
    weights[high] = first - low * mass
    return weights, 2 * mass


def label_law(law, r):
    """Probabilities of the two outcomes at one specified position."""
    weights, normalizer = law
    one = Fraction(sum(w * x for w, x in enumerate(weights)), r * normalizer)
    return 1 - one, one


def verify_three_rows():
    r, p = 40, Fraction(1, 20)
    raw = binomial_masses(r, p)
    expected = {(0, 0): (0, 2), (0, 1): (1, 3),
                (1, 0): (2, 4), (1, 1): (1, 3)}
    labels = {}
    for (t, s), support in expected.items():
        law = two_point_law(raw, t, s)
        verify_row(raw, p, t, s, 1, law, support)
        labels[t, s] = label_law(law, r)

    # Compute the iid reference directly, separating the observed position
    # from the remaining 39 positions in each row.
    rest = binomial_masses(r - 1, p)
    iid = defaultdict(Fraction)
    correlated = defaultdict(Fraction)
    triples = list(product(range(2), repeat=3))
    for t in triples:
        syndrome = (t[0] ^ t[1], t[1] ^ t[2])
        parity_mass = prod(Fraction(sum(raw[v::2]), sum(raw)) for v in t)
        for bits in triples:
            iid[syndrome, bits] += prod(
                (p if b else 1 - p) * Fraction(sum(rest[(v ^ b)::2]), sum(rest))
                for v, b in zip(t, bits)
            )
            for flip in (0, 1):
                s = tuple(v ^ flip for v in t)
                observed = (s[0] ^ s[1], s[1] ^ s[2])
                logical = int(sum(s) >= 2)
                chance = prod(labels[v, u][b] for v, u, b in zip(t, s, bits))
                correlated[observed, bits, logical] += parity_mass * chance / 2
    check(len(iid) == 32 and sum(iid.values()) == 1, "iid reference")
    check(len(correlated) == 64 and sum(correlated.values()) == 1, "joint law")
    for (syndrome, bits), probability in iid.items():
        for logical in (0, 1):
            check(2 * correlated[syndrome, bits, logical] == probability,
                  f"joint mismatch at {syndrome}, {bits}, {logical}")
    print("PASS  r=40, p=1/20, B=3  four row laws and 64 joint probabilities")


def verify_sampling(r, m):
    """Check every degree d up to sample size m at every full weight w."""
    sample_count = comb(r, m)
    counts = []
    for w in range(r + 1):
        row = [comb(w, h) * comb(r - w, m - h) for h in range(m + 1)]
        check(sum(row) == sample_count, "hypergeometric normalization")
        counts.append(row)

    # Each binom(m,d) divides m!, so a single integer scale works for all d.
    scale = factorial(m)
    terms = [scale] * (m + 1)
    estimates = [0] * (m + 1)
    targets = [0] * (r + 1)
    for d in range(m + 1):
        for h in range(m + 1):
            if d:
                numerator = -2 * terms[h] * (r - d + 1) * (h - d + 1)
                terms[h], remainder = divmod(numerator, d * (m - d + 1))
                check(remainder == 0, "inexact estimator recurrence")
            direct = scale * (-2) ** d * comb(r, d) * comb(h, d)
            check(terms[h] * comb(m, d) == direct, "estimator recurrence")
            estimates[h] += terms[h]
            if d:
                for signs, orientation in [((1, 1), 1), ((-1, 1), -1)]:
                    observed = score(signs, r, m, h, d)
                    check(2 * observed * scale == scale - orientation * estimates[h],
                          "signed majority score")
        for w, row in enumerate(counts):
            targets[w] += (-2) ** d * comb(w, d)
            total = sum(n * z for n, z in zip(row, estimates))
            case = f"r={r}, m={m}, d={d}, w={w}"
            check(total == targets[w] * scale * sample_count, f"mean at {case}")
            check(abs(targets[w] - (-1) ** w) <= 2 ** (d + 1) * comb(w, d + 1),
                  f"parity remainder at {case}")


def main():
    verify_three_rows()
    for r in (2000, 4000):
        verify_interpolation(r, Fraction(1, 20))
    for m in range(41):
        verify_sampling(40, m)
    print("PASS  r=40  every sample size, degree and weight")


if __name__ == "__main__":
    main()
