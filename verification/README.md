# Exact checks

From this directory, run the verifier with Python 3.8 or later.

```sh
python3 verify.py
```

The script uses only the standard library and exact arithmetic. A successful run prints four lines beginning with `PASS`. A failed check stops the run.

- For rows of 2,000 and 4,000 bits at a 5% error rate, the script constructs all four parity pairs. It checks positivity, normalization, agreement at the required orders and the bound on simultaneous errors at every higher order.
- For three rows of 40 bits, it checks the two possible weights for each parity pair. It compares all 64 joint probabilities for the syndrome, one observed bit per row and the logical class. Each class receives half the corresponding independent model probability.
- For a row of 40 bits, it checks the estimator recurrence and its mean under sampling without replacement for every sample size, degree and row weight. The mean equals the truncated polynomial. The script also checks the error bound for approximating parity.

These finite checks complement the proofs in the [scientific account](../README.md).

## Scoring observations

[estimate.py](estimate.py) accepts the ordered comparison signs, row length, number of uniformly sampled sites in the first row, their observed fault count and the polynomial degree. Run `python3 estimate.py` for the three-row syndrome in the model, with one fault among twelve sampled sites in a row of forty. It returns `-7/3`. Signed scores can be negative. Average the scores from independent trials before clipping. Choose the degree and trial count according to the [sampling theorem](../science/sampling.md).

## Noisy comparisons

Run these standard-library checks from this directory with Python 3.10 or later. Use normal mode with assertions enabled.

```sh
python3 check_spacing.py
python3 check_routes.py
python3 check_local.py
python3 check_majority.py
```

- [Spacing](check_spacing.py) verifies the cyclic separations of the hidden rows and the opposite pairs, and checks the active-position probability bound.
- [Shared paths](check_routes.py) enumerates all 8,192 patterns on the 13 edges used in two neighboring votes. Five triples of flips spoil both votes. The joint inverse is exact and the product of marginal inverses is biased.
- [Local correction](check_local.py) enumerates up to five raw flips on a 13-row cycle. The exact correction through degree five uses the graph of shared edge supports. This is a dependency graph contained in the more conservative distance-five graph used in the proof.
- [Six reports](check_majority.py) checks all 64 words under both signs, then compares the majority gap and total variation for the tilted and uniform parity laws. The small examples take four times the number of hidden signs plus one row to illustrate the channel. They test the reduction separately from the asymptotic choice of row count.

See the [shot theorem](../science/noisy-comparisons.md) for the general bounds and the [cycle tests](https://github.com/GoGoKo699/Syndrome-Readout-Self-Calibration/blob/main/verification/check_cycles.py) for the detector calculation.
