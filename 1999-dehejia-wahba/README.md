# Dehejia & Wahba (1999)

Replication of:

> **Causal Effects in Nonexperimental Studies: Reevaluating the Evaluation of
> Training Programs**
> Rajeev H. Dehejia & Sadek Wahba (1999). *Journal of the American Statistical
> Association* 94(448), 1053–1062.

Which itself re-examines LaLonde (1986), "Evaluating the Econometric
Evaluations of Training Programs with Experimental Data", *AER* 76(4).

**Status:** 🔵 partial — the experimental and raw non-experimental results
reproduce exactly; the propensity score estimates reproduce for CPS-1 but not
for PSID-1.

## The argument being tested

LaLonde (1986) took the NSW randomized job training experiment, threw away the
experimental control group, and substituted non-experimental comparison groups
drawn from the PSID and CPS. Standard econometric estimators applied to those
substitutes missed the experimental benchmark badly — often with the wrong
sign. His conclusion was that observational evaluations of training programs
could not be trusted.

Dehejia & Wahba revisit this with propensity score methods, and argue that the
observational data can recover the experimental answer after all, provided you
match on the estimated probability of treatment and honour the common support.

Three quantities settle it: the experimental benchmark, the naive
non-experimental comparison, and the propensity-score-adjusted comparison.

## Results

Effect of NSW training on 1978 earnings (ATT, nominal dollars). Bootstrap
standard errors in parentheses, 250 resamples, refitting the propensity score
in each draw.

| Sample | Estimator | Replicated | Paper |
| --- | --- | ---: | ---: |
| NSW experimental (185 t / 260 c) | difference in means | **1,794** (671) | **1,794** |
| PSID-1 (185 t / 2,490 c) | difference in means | **−15,205** (656) | **−15,205** |
| PSID-1 | nearest-neighbour matching | 565 (1,218) | ~1,691 |
| PSID-1 | stratification, 10 blocks | 655 (1,070) | ~1,691 |
| CPS-1 (185 t / 15,992 c) | difference in means | **−8,498** (582) | **−8,498** |
| CPS-1 | nearest-neighbour matching | 731 (1,033) | ~1,582 |
| CPS-1 | stratification, 10 blocks | **1,565** (727) | ~1,582 |

Bold rows reproduce the published figure. The paper column is transcribed from
the numbers conventionally cited from its Table 3 — **I have not checked these
against the PDF**, so treat the three approximate ones as unverified targets
rather than as confirmed.

## Verdict

**The core qualitative claim replicates.** The raw non-experimental
comparisons are catastrophically wrong — PSID-1 says the program destroyed
$15,205 of annual earnings — and propensity score adjustment moves both of
them from that to somewhere in the neighbourhood of the $1,794 experimental
benchmark. Sign, order of magnitude, and the direction of the correction all
come out right. That is the paper's actual argument and it survives.

**The point estimates only partly replicate.** CPS-1 under stratification
gives 1,565 against roughly 1,582 published, which is as close as this kind of
replication gets. PSID-1 lands near 600 against roughly 1,691 — the right sign
and a huge improvement on −15,205, but a third of the published magnitude, and
not distinguishable from zero given its standard error.

**The estimates are fragile in a way the paper understates.** Across five
defensible implementations of the same method, PSID-1 ranges over 235–655 and
CPS-1 over 731–1,695 ([output/sensitivity.md](output/sensitivity.md)):

| Implementation | PSID-1 | CPS-1 |
| --- | ---: | ---: |
| NN matching | 565 | 731 |
| NN matching on log-odds | 384 | 731 |
| Stratification, 5 blocks | 398 | 1,474 |
| Stratification, 10 blocks | 655 | 1,565 |
| Stratification, 20 blocks | 235 | 1,695 |

Choices that no reader would consider substantive — how many strata, whether
to match on the score or its log-odds — move the answer by a factor of two to
three, which is larger than the effect being estimated. This is the sensitivity
that Smith & Todd (2005) later made the centre of their critique, and it is
visible from the replication alone.

The reason is the overlap problem in
[output/pscore_overlap.png](output/pscore_overlap.png): the comparison groups
pile up at a propensity score of zero, so the estimate rests on the handful of
PSID and CPS respondents who happen to look like NSW participants. With that
few effective comparison units, implementation details carry real weight.

## Reproducing

```bash
uv sync
uv run python src/01_data.py       # downloads from NBER into data/
uv run python src/02_estimate.py   # writes output/
```

Runs end to end in about 15 seconds, including the download. Results are
fully deterministic — the bootstrap is seeded.

## Notes and deviations

- **Propensity score specifications** are taken from the footnotes to Table 3
  (cubics in age, quadratics in education, the earnings terms, and the
  interactions). DW select these by a balancing-property search that the paper
  does not fully specify, so an exact match here is not achievable from the
  published description alone. This is the most likely source of the PSID-1
  gap.
- **Matching** is one-to-one on the propensity score with replacement.
  Comparison units scoring below the lowest treated score are dropped as off
  the common support; treated units are all retained. Dropping treated units
  above the highest comparison score as well moves PSID-1 to −17, which is
  reported in the sensitivity table's spirit but not its rows.
- **Standard errors** are bootstrapped over both groups with the score refit in
  each draw. The paper's SEs are not computed this way, so the SE columns are
  not directly comparable to it. Analytic matching standard errors of the
  Abadie–Imbens kind are not implemented.
- **Earnings are nominal**, as in the source files; no deflation is applied.
- **Numerical note:** the PSID specification includes `re74²` and `re75²`,
  which reach ~2×10¹⁰ and produce overflow warnings inside the logit link.
  The likelihood still converges, and rescaling earnings to thousands gives an
  identical log-likelihood and an identical estimate, so the warnings are
  cosmetic rather than a conditioning failure.
- **Not replicated:** the paper's balance diagnostics and its results for the
  PSID-2/3 and CPS-2/3 subsets.
