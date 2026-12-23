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
