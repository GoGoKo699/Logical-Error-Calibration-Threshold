"""Deterministic checks for the six-copy majority lower bound. Run with Python 3."""
from itertools import product
from math import asin, comb, fsum, isclose, pi, prod, sin

THETA = asin(2 / 3)
R = (9 / 4) * (pi**2 / 8 - 1)


def priors(n, tilted):
    """Per-string probabilities indexed by the number k of negative signs."""
    weights = [(sin(THETA * s) / s) ** 2 if tilted else 1
               for s in range(n, -n - 1, -2)]
    mass = [comb(n, k) * w for k, w in enumerate(weights)]
    z = fsum(mass) / 2**n
    laws, majority = [], []
    for parity in (0, 1):
        norm = fsum(mass[parity::2])
        assert isclose(norm, z * 2**(n - 1))
        laws.append([w / norm if k % 2 == parity else 0
                     for k, w in enumerate(weights)])
        majority.append(fsum(mass[k] for k in range(parity, n + 1, 2)
                             if k > n // 2) / norm)
    gap = abs(majority[0] - majority[1])
    if tilted:
        assert gap >= (1 - R) / (1 + R) > 1 / 4
    else:
        assert isclose(gap, comb(n - 1, n // 2) / 2**(n - 1))
    return laws, gap, z


def channels(rho):
    """Check the erasure simulation on all 64 ordered six-bit reports."""
    tau = 20 * rho**3 * (1 - rho)**3
    oracle = [(1 - tau, 0), (tau, tau), (0, 1 - tau)]
    reports = [[0.0, 0.0] for _ in range(7)]
    sums = [0.0] * 3
    error = 0.0
    for y in product((1, -1), repeat=6):
        direct = [prod(rho if b != x else 1 - rho for b in y) for x in (1, -1)]
        # Postprocess +, erased, and - respectively. A tie is uniform on 20 words.
        post = ([0, 1 / 20, 0] if sum(y) == 0 else
                [direct[0] / (1 - tau), 0, direct[1] / (1 - tau)])
        sums = [s + p for s, p in zip(sums, post)]
        for i, p in enumerate(direct):
            simulated = fsum(row[i] * q for row, q in zip(oracle, post))
            error = max(error, abs(simulated - p))
            # Equal-weight words have identical likelihoods under both signs.
            reports[y.count(-1)][i] += p
    assert all(isclose(s, 1) for s in sums) and error < 1e-14
    return tau, oracle, reports, error


def output_tv(laws, channel):
    """Enumerate sorted observations, including their multinomial multiplicity."""
    n = len(laws[0]) - 1

    def visit(poly, first=0, run=0):
        # Coefficient k sums likelihoods over all inputs with k minus signs.
        i = len(poly) - 1
        if i == n:
            p, q = (fsum(a * b for a, b in zip(poly, law)) for law in laws)
            return p, q, abs(p - q) / 2
        totals = [0.0] * 3
        for j in range(first, len(channel)):
            a, b = channel[j]
            count = run + 1 if j == first else 1
            factor = (i + 1) / count
            nxt = [factor * (a * u + b * v)
                   for u, v in zip(poly + [0], [0] + poly)]
            branch = visit(nxt, j, count)
            totals = [x + y for x, y in zip(totals, branch)]
        return totals

    p, q, tv = visit([1.0])
    assert isclose(p, 1) and isclose(q, 1)
    return tv


if __name__ == "__main__":
    print(" n   prior         rho       gap     oracle TV    six-copy TV   max sim error")
    for n in (5, 7, 9, 17, 19):
        rho = (4*n + 1) ** (-0.25)  # B = 4n + 1 in the spaced embedding
        tau, oracle, reports, error = channels(rho)
        for tilted in (True, False):
            laws, gap, z = priors(n, tilted)
            erased = output_tv(laws, oracle)
            six = output_tv(laws, reports)
            assert six <= erased + 1e-12
            if tilted:
                assert erased * z <= THETA**2 * (1 - tau + tau * sin(2 * THETA))**n + 1e-12
            else:
                single_tv = fsum(abs(a - b) for a, b in reports) / 2
                assert isclose(erased, (1 - tau)**n, abs_tol=1e-12)
                assert isclose(six, single_tv**n, abs_tol=1e-12)
                # The parity difference factors across sites. Use this identity
                # to print values too small for direct subtraction of the laws.
                six = single_tv**n
            name = "tilted" if tilted else "plain"
            print(f"{n:2}   {name:6}   {rho:9.6f}  {gap:8.6f}   {erased:11.7g}"
                  f"   {six:12.7g}   {error:.2g}")
