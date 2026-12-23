# Related work

[Science guide](../science/README.md) · [BibTeX](references.bib)

## Row parity and noise

[Shor’s nine-qubit code](https://doi.org/10.1103/PhysRevA.52.R2493) provides the starting point. For a first reading, see [Preskill’s Chapter 7](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf), especially Sections 7.1, 7.5 and 7.10 and Exercise 7.5. The [model](../science/model.md) fixes a rectangular stabilizer code and considers only bit flips. [Napp and Preskill](https://arxiv.org/pdf/1209.0794) explain the corresponding parity reduction for Bacon–Shor subsystem codes on pages 4–5. Their independent-error calculation, including Eq. (10), gives the reference parity bias.

The local stochastic bound follows [Ng and Preskill, Eq. (2)](https://arxiv.org/pdf/0810.4953), specialized to one location per site. It limits the probability of simultaneous faults on every specified set while allowing distant correlations.

## When syndromes reveal logical errors

- [Wagner et al.](https://arxiv.org/pdf/2209.09267) infer logical Pauli noise from syndromes under structural assumptions. Equation (12) combines independent channels on possibly overlapping supports. Definition 1 requires correctability of every pairwise support union and identity probability above one half for each component.
- [Zheng et al.](https://arxiv.org/pdf/2601.22286) analyze which logical parameters syndrome data can identify, including for circuit faults. Appendix B, Eq. (B1), expresses Fourier coefficients as products over fault processes. Lemma B.3 addresses the case of vanishing coefficients.
- [Xiao et al.](https://arxiv.org/pdf/2601.21472) characterize learnability in Clifford circuits. Section II, Eqs. (2)–(4), describes the local channel composition. Their sparse regime bounds both the size of each support and the number of channels touching any qubit.

The subset probability bound alone cannot guarantee the independent decomposition with these identity probabilities. In the [hidden channel](../science/construction.md), every row has mean sign zero. Each component with identity probability above one half would have positive mean sign because it leaves the parity unchanged more than half the time. Row signs multiply under composition, so independence would give a strictly positive product of means. The example also preserves the joint statistics of the syndrome and a limited number of adaptively chosen fault labels.

## Other sources of ambiguity

[Morales-Hashemi, Smith and Cao](https://arxiv.org/abs/2610.03545) compare coherent rotations with different temporal correlations. The models share syndrome statistics yet favor different corrections, and each becomes nearly correctable when known. Here a single interval of stochastic bit flips suffices. Even knowing the hidden law leaves the best entanglement fidelity at one half.

[Cheng and Li](https://arxiv.org/abs/2612.34378) count queries to an unknown quantum channel needed to approach its optimal recovery. Our [sampling problem](../science/sampling.md) counts independent classical records needed to estimate a specified decoder’s failure rate under a restricted noise class.

## Statistical methods

[Benjamini, Gurel-Gurevich and Peled](https://arxiv.org/abs/1201.3261) use moment methods to study Boolean functions under limited independence. The [row proof](../science/interpolation.md) matches moments of a parity-conditioned weight distribution while controlling every higher probability of simultaneous faults.

[Polyanskiy, Suresh and Wu](https://proceedings.mlr.press/v65/polyanskiy17a.html) analyze population recovery from erased or corrupted coordinates. Their comparison of estimators and hard pairs is useful background for the shot bounds. Our observation includes a complete syndrome, with a fixed inspection budget per row, and the target is one failure probability.

## Noisy comparisons

[Bravyi et al.](https://doi.org/10.1103/PhysRevA.103.042605) mitigate readout errors by signed inversion for product and correlated Markovian response models. Here the independent detectors become dependent after neighboring path votes reuse their reports. The [inverse bound](../science/noisy-comparisons.md) uses a finite dependency graph and keeps simultaneous vote errors. Population recovery estimates individual string probabilities. The event here contains half the sign cube, so a uniform additive guarantee for each string alone would accumulate too much error.

The [four-row calibration theorem](https://github.com/GoGoKo699/Syndrome-Readout-Self-Calibration/blob/23dd51ca56540df0939e8c757087a37e5d054cb0/science/four-row-calibration.md) provides the local detector estimates. This repository supplies the global correction, first-row score and matching obstructions. The original perfect-comparison lower bound uses biased checks and does not directly give the lower bound within the unbiased class.
