"""One calibration shot for the majority decoder. Only the first row is sampled."""

from fractions import Fraction


def score(comparisons, row_length, sample_size, sample_faults, degree):
    """Return an exact signed score. Average scores before clipping to [0, 1].

    comparisons contains adjacent parity products in order, each +1 or -1.
    sample_faults counts ones in a uniform sample of distinct first-row sites,
    chosen independently of the syndrome and the faults.
    """
    values = (row_length, sample_size, sample_faults, degree)
    if any(type(x) is not int for x in values):
        raise TypeError("integer counts required")
    if not (row_length >= 2 and 0 <= sample_faults <= sample_size <= row_length
            and 1 <= degree <= sample_size):
        raise ValueError("inconsistent row size, sample, count or degree")
    relative, total, rows = 1, 1, 1
    for sign in comparisons:
        if sign not in (-1, 1):
            raise ValueError("syndrome entries must be signs")
        relative *= sign
        total += relative
        rows += 1
    if rows < 3 or rows % 2 == 0:
        raise ValueError("need an odd number of rows, at least three")
    h = 1 if total > 0 else -1
    parity = Fraction(1)
    term = Fraction(1)
    for j in range(min(degree, sample_faults)):
        term *= Fraction(-2 * (row_length - j) * (sample_faults - j),
                         (sample_size - j) * (j + 1))
        parity += term
    return (1 - h * parity) / 2


if __name__ == "__main__":
    # The three-row example in the model, with one sampled fault.
    print(score([-1, 1], 40, 12, 1, 12))
