#!/usr/bin/env python3
"""Enumerate the residual channel of two adjacent five-path decoders.

Each raw edge independently flips with probability q after symmetrization.
A row-product report along a path is wrong exactly when an odd number of
its edges flip. The true endpoint signs therefore drop out of the counts.
The local calculation holds on any cycle of length B >= 7.

Run with Python 3.8+ using only the standard library.
"""

from fractions import Fraction
from itertools import combinations, product
from math import comb


def routes(i):
    """Use local integer coordinates on the cycle, including negative ones."""
    def edge(a, b):
        assert 1 <= abs(a - b) <= 3
        return tuple(sorted((a, b)))

    paths = [{edge(i, i + 1)}]
    for j in (i - 2, i - 1, i + 2, i + 3):
        paths.append({edge(i, j), edge(j, i + 1)})
    assert len(set.union(*paths)) == 9  # No shared edge within a decoder.
    return paths


def wrong(paths, flips):
    return sum(len(p & flips) % 2 for p in paths) >= 3


def enumerate_errors():
    left, right = routes(0), routes(1)
    edges = sorted(set.union(*left, *right))
    n = len(edges)
    assert n == 13
    # Index each row by the number k of raw flips. Each pattern in the row
    # has probability q**k * (1-q)**(n-k). Columns count residual bit pairs.
    counts = []
    for k in range(n + 1):
        row = [0] * 4
        for pattern in combinations(edges, k):
            flips = set(pattern)
            row[2 * wrong(left, flips) + wrong(right, flips)] += 1
        assert sum(row) == comb(n, k)
        assert row[1] == row[2]
        counts.append(row)
    return counts


def inverse(matrix):
    """Gauss-Jordan inversion with exact rational operations."""
    n = len(matrix)
    aug = [list(row) + [Fraction(i == j) for j in range(n)]
           for i, row in enumerate(matrix)]
    for i in range(n):
        pivot = next(j for j in range(i, n) if aug[j][i])
        aug[i], aug[pivot] = aug[pivot], aug[i]
        scale = aug[i][i]
        aug[i] = [x / scale for x in aug[i]]
        for j in range(n):
            if j != i:
                factor = aug[j][i]
                aug[j] = [x - factor * y for x, y in zip(aug[j], aug[i])]
    return [row[n:] for row in aug]


def apply(matrix, f):
    return [sum(a * b for a, b in zip(row, f)) for row in matrix]


def main():
    counts = enumerate_errors()
    n = len(counts) - 1
    left = [row[2] + row[3] for row in counts]
    right = [row[1] + row[3] for row in counts]
    joint = [row[3] for row in counts]
    assert left == right
    assert left[:4] == [0, 0, 0, 56] and joint[:4] == [0, 0, 0, 5]
    print(f"Enumerated {2**n} patterns on {n} edges.")
    print("Raw flip counts k =", list(range(n + 1)))
    print("Left errors       =", left)
    print("Right errors      =", right)
    print("Joint errors      =", joint)
    print("P(left) = P(right) = 56 q^3 + O(q^4)")
    print("P(both) = 5 q^3 + O(q^4)")

    q = Fraction(1, 16)
    probs = [sum(row[j] * q**k * (1 - q)**(n - k)
                 for k, row in enumerate(counts)) for j in range(4)]
    assert sum(probs) == 1
    p = probs[2] + probs[3]
    assert probs[3] > p * p
    print(f"At q = {q}, marginal = {p}, joint = {probs[3]}, product = {p*p}.")

    # K[x,y] is P(decoded pair y | true pair x), in bit order 00,01,10,11.
    # A bit equal to 1 represents a negative adjacent product.
    states = list(product((0, 1), repeat=2))
    K = [[probs[i ^ j] for j in range(4)] for i in range(4)]
    K_inv = inverse(K)
    for j in range(4):
        unit = [int(i == j) for i in range(4)]
        assert apply(K, apply(K_inv, unit)) == unit

    # The tensor inverse uses the correct one-bit marginal in both factors.
    def factor(x, y):
        return (1 - p if x == y else -p) / (1 - 2 * p)

    tensor_inv = [[factor(a, c) * factor(b, d) for c, d in states]
                  for a, b in states]
    # Negative majority of three signs anchored at +1, with adjacent
    # products (-1)^a and (-1)^b. This observable uses their interaction.
    f = [int(1 + (-1)**a + (-1)**(a + b) < 0) for a, b in states]
    tensor_result = apply(K, apply(tensor_inv, f))
    joint_result = apply(K, apply(K_inv, f))
    error = max(abs(x - y) for x, y in zip(tensor_result, f))
    assert error == (probs[3] - p*p) / (1 - 2*p)**2 > 0
    assert joint_result == f
    print(f"Tensor inverse maximum bias = {error} ({float(error):.8g}).")
    print(f"Exact 4x4 inverse recovers {f} with zero bias in all states.")


if __name__ == "__main__":
    main()
