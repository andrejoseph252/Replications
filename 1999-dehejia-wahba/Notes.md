# Dehejia & Wahba (1999) — Causal Effects in Nonexperimental Studies: Reevaluating the Evaluation of Training Programs

**Authors:** Rajeev H. Dehejia (Columbia), Sadek Wahba (Morgan Stanley & Co.)
**Source:** *Journal of the American Statistical Association*, Vol. 94, No. 448 (Dec. 1999), pp. 1053–1062.
**Keywords:** Matching; Program evaluation; Propensity score.

> **What it does, overall:** Re-runs Lalonde's (1986) test of nonexperimental estimators against a randomized-experiment benchmark, but replaces Lalonde's regression/fixed-effects/selection estimators with **propensity score methods** (Rosenbaum and Rubin 1983). Shows the propensity score estimates land much closer to the experimental benchmark, and that the method's real value is diagnostic — it reveals *how much overlap* exists between treatment and comparison groups before you trust any estimate.

## Abstract (as stated)

- Uses propensity score methods to estimate the treatment impact of the National Supported Work (NSW) Demonstration on postintervention earnings.
- Combines treated units from a randomized evaluation of NSW with nonexperimental comparison units drawn from survey datasets (Lalonde's composite dataset).
- Relative to Lalonde's estimators, propensity score estimates of the treatment impact are much closer to the experimental benchmark estimate.
- Propensity score methods assume selection on observables (ignorable treatment assignment) — even under this assumption, controlling for differences between dissimilar treatment/comparison groups with many preintervention variables is hard.
- The estimated propensity score summarizes the preintervention variables into one number, offering a diagnostic on comparability via checking its overlap across groups.
- Methods discussed: stratification and matching on the propensity score.
- **When the range of estimated propensity scores of the two groups overlap**, these methods can estimate the treatment impact for the treatment group.
- Sensitivity analysis: estimates are **not** sensitive to the specification of the propensity score, but **are** sensitive to the assumption of selection on observables.
- Conclusion: when groups overlap and assignment-determining variables are observed, these methods estimate the treatment impact; even when not universally applicable, they diagnose comparison-group quality on observable preintervention variables.

## 1. Introduction

> **What it does:** Motivates the problem (treatment effects without randomization), situates the paper against Lalonde (1986), and previews the propensity-score approach and its central assumption.

- **Motivation:** randomized experiments cannot always be implemented, so estimating treatment effects in observational studies matters (cites Manski and Garfinkel 1992; Heckman and Hotz 1989; Manski, Sandefur, McLanahan, and Powers 1992).
- **Lalonde (1986)** estimated the impact of the NSW Demonstration on postintervention income using data from a randomized evaluation, and checked how well nonexperimental estimators applied to a composite dataset (experimental treated units + nonexperimental comparison units) could replicate the unbiased experimental estimate.
  - **Lalonde's conclusion:** standard nonexperimental estimators — regression, fixed-effects, and latent variable selection models — are either inaccurate relative to the experimental benchmark, or sensitive to the regression specification used.
  - This result **renewed the experimental-vs-nonexperimental evaluation debate** and spurred a search for alternative estimators/specification tests (Heckman and Hotz 1989; Manski, Sandefur, McLanahan, and Powers 1992).
- **This paper's move:** apply propensity score methods (Rosenbaum and Rubin 1983) to Lalonde's dataset.
  - **Propensity score** ≡ probability of assignment to treatment, conditional on covariates.
  - ⭐ Propensity score methods focus on **comparability of treatment and nonexperimental comparison groups in terms of preintervention variables** — this is genuinely hard to assess directly when the groups are dissimilar and there are many preintervention variables. The estimated propensity score is a single variable on the unit interval that summarizes all of them, so **just comparing the propensity score across the two groups is a comparability diagnostic.**
  - Applying these methods across a range of specifications and estimators to Lalonde's nonexperimental data yields treatment-impact estimates **much closer to the experimental benchmark** than Lalonde's nonexperimental estimates.
- **Identifying assumption:** ignorable treatment assignment / **selection on observables** — assignment to treatment depends only on observable preintervention variables (Heckman and Robb 1985; Holland 1986; Rubin 1974, 1977, 1978).
  - ⭐ Even though this is a strong assumption, the paper argues propensity score methods are still an informative *starting point*, because they quickly reveal the extent of covariate overlap between treatment and comparison groups — a diagnostic that's useful regardless of whether selection-on-observables literally holds.

### §1 in one line

Lalonde (1986) showed standard nonexperimental estimators fail to recover the NSW experimental benchmark; this paper shows propensity score methods get much closer **and** double as a diagnostic for comparison-group quality, under the selection-on-observables assumption.

## 2. Lalonde's Results

> **What it does:** Describes the NSW data and how the analysis sample is constructed (§2.1), then reproduces Lalonde's original nonexperimental estimates on both his original sample and the paper's derived RE74 subsample, to establish that Lalonde's basic conclusion is not an artifact of the specific subsample used later in the paper (§2.2).

### 2.1 The Data

- **NSW** = National Supported Work Demonstration [Manpower Demonstration Research Corporation (MDRC) 1983], a federally and privately funded program implemented in the mid-1970s.
  - Provided work experience for 6–18 months to individuals who had faced economic and social problems prior to enrollment.
  - Work types: restaurant work, construction work.
  - Preintervention variables (earnings, education, age, ethnicity, marital status) from initial surveys and Social Security Administration records.
  - Both treatment and control groups had follow-up interviews at specific intervals.
  - Lalonde analyzed male and female participants separately; **this paper focuses on males** — Lalonde found male estimates most sensitive to functional-form specification.
- **Randomization window:** candidates randomized into NSW between **March 1975 and July 1977**.
  - **"Cohort phenomenon"** (MDRC 1983, p. 48): individuals joining early in the 2-year window had different characteristics than those entering later, because of the randomization period's length.
  - Consequence: NSW data are delineated in **experimental time**, but Lalonde's nonexperimental comparison groups are delineated in **calendar time** — so Lalonde **annualized** the experimental earnings data to align them.
  - To make preintervention/postintervention years line up:
    - Restricted to those **assigned to treatment after December 1975** → retrospective earnings info includes calendar-**1975** earnings, used as preintervention earnings.
    - Restricted to those **no longer in the program by January 1978** → postintervention data includes calendar-**1978** earnings, taken as the outcome.
  - Earnings data for both years (1975, 1978) are available for both nonexperimental comparison groups.
  - **This reduces "Lalonde's original sample" to 297 treated / 425 control observations (male).**
- **Why look further back:** multiple years of preintervention earnings matter for evaluating job-training programs (Angrist 1990, 1998; Ashenfelter 1978; Ashenfelter and Card 1985; Card and Sullivan 1988).
  - D&W further restrict to the subset of NSW data for which **1974 earnings** can be obtained: those who joined early enough for 1974 retrospective data, plus those who joined later but were known to be unemployed prior to randomization.
  - **Selection of this subset is based only on preintervention variables** (month of assignment, employment history) — not on outcomes.
  - ⭐ Because the initial randomization was independent of preintervention covariates, this **"RE74 subset" retains a key property of the full experimental data**: treatment and control groups still have the same distribution of preintervention variables (though that distribution can differ from the larger sample's). **A simple difference in means remains an unbiased estimator of the average treatment impact for the reduced sample.**
  - **RE74 subset: 185 treated, 260 control observations.**

**Table 1. Sample Means of Characteristics for NSW and Comparison Samples**

| | No. of obs. | Age | Education | Black | Hispanic | No degree | Married | RE74 ($) | RE75 ($) |
|---|---|---|---|---|---|---|---|---|---|
| **NSW/Lalonde**ᵃ | | | | | | | | | |
| Treated | 297 | 24.63 (.32) | 10.38 (.09) | .80 (.02) | .09 (.01) | .73 (.02) | .17 (.02) | — | 3,066 (236) |
| Control | 425 | 24.45 (.32) | 10.19 (.08) | .80 (.02) | .11 (.02) | .81 (.02) | .16 (.02) | — | 3,026 (252) |
| **RE74 subset**ᵇ | | | | | | | | | |
| Treated | 185 | 25.81 (.35) | 10.35 (.10) | .84 (.02) | .059 (.01) | .71 (.02) | .19 (.02) | 2,096 (237) | 1,532 (156) |
| Control | 260 | 25.05 (.34) | 10.09 (.08) | .83 (.02) | .1 (.02) | .83 (.02) | .15 (.02) | 2,107 (276) | 1,267 (151) |
| **Comparison groups**ᶜ | | | | | | | | | |
| PSID-1 | 2,490 | 34.85 [.78] | 12.11 [.23] | .25 [.03] | .032 [.01] | .31 [.04] | .87 [.03] | 19,429 [991] | 19,063 [1,002] |
| PSID-2 | 253 | 36.10 [1.00] | 10.77 [.27] | .39 [.04] | .067 [.02] | .49 [.05] | .74 [.04] | 11,027 [853] | 7,569 [695] |
| PSID-3 | 128 | 38.25 [1.17] | 10.30 [.29] | .45 [.05] | .18 [.03] | .51 [.05] | .70 [.05] | 5,566 (686) ⚠️ | 2,611 [499] |
| CPS-1 | 15,992 | 33.22 [.81] | 12.02 [.21] | .07 [.02] | .07 [.02] | .29 [.03] | .71 [.03] | 14,016 [705] | 13,650 [682] |
| CPS-2 | 2,369 | 28.25 [.87] | 11.24 [.19] | .11 [.02] | .08 [.02] | .45 [.03] | .46 [.03] | 8,728 [667] | 7,397 [600] |
| CPS-3 | 429 | 28.03 [.87] | 10.23 [.23] | .21 [.04] | .14 [.03] | .60 [.04] | .51 [.04] | 5,619 [552] | 2,467 [288] |

- Note: standard errors in parentheses; the standard error on the difference in means with the RE74 subset/treated group is given in brackets. Age = years; Education = years of schooling; Black/Hispanic/No degree/Married = indicators; RE*x* = earnings in calendar year 19*x*.
- ᵃ NSW sample as constructed by Lalonde (1986). ᵇ Subset of Lalonde's sample for which RE74 is available.
- ᶜ **Comparison group definitions (Lalonde 1986):**
  - **PSID-1:** all male household heads under age 55 who did not classify themselves as retired in 1975.
  - **PSID-2:** selects from PSID-1 all men not working when surveyed in spring 1976.
  - **PSID-3:** selects from **PSID-2** all men not working in 1975.
  - **CPS-1:** all CPS males under age 55.
  - **CPS-2:** selects from CPS-1 all males not working when surveyed in March 1976.
  - **CPS-3:** selects from CPS-2 all unemployed males in 1976 whose 1975 income was below the poverty line.
  - PSID1–3 and CPS-1 are identical to Lalonde's; CPS2–3 are similar but not identical (Lalonde's original subset could not be recreated).
- ⚠️ **Table note:** the RE74 entry for PSID-3 (5,566) is printed with the standard error in **parentheses** — "(686)" — while every other RE74/RE75 entry in the comparison-groups block uses **brackets** (e.g., PSID-1's [991], PSID-2's [853]). Given the table's own legend defines parentheses as "standard error" and brackets as "SE of the difference in means with the RE74 subset," this looks like a typesetting slip rather than a deliberate distinction — flagged here so a reader doesn't over-read the bracket/parenthesis difference as meaningful.
- **Reading the table:** PSID-1 and CPS-1 differ dramatically from the treatment group in age, marital status, ethnicity, and preintervention earnings — all mean differences significant beyond the 1% level except the Hispanic indicator. Lalonde's narrower subsets (PSID-2/-3, CPS-2/-3), built to resemble the treatment group on one or two preintervention characteristics (e.g., age or employment status), still remain statistically significantly different from the treatment group in age, ethnicity, marital status, and earnings, at the 1% level — narrower gaps, but still present.

### 2.2 Lalonde's Results

> **What it does:** Reproduces Lalonde (1986, Table 5) on his original data (Panel A), then re-runs the identical estimators on D&W's RE74-subset data both without (Panel B) and with (Panel C) 1974 earnings as a regressor — to confirm Lalonde's conclusion is robust to this paper's later choice of sample.

- Table 3's analysis (Section 4) uses D&W's RE74 subset plus the additional 1974-earnings variable; Table 2 first reproduces Lalonde's results to show his conclusions survive the switch to this subset/variable set.

**Table 2. Lalonde's Earnings Comparisons and Estimated Training Effects for the NSW Male Participants Using Comparison Groups From the PSID and the CPS**ᵃ

*(estimated effect of training on RE78; standard errors in parentheses; estimates in 1982 dollars)*

**Panel A. Lalonde's original sample**

| Comparison group | (1) Unadjustedᵇ | (2) Adjustedᶜ | (3) Unadjustedᵈ | (4) Adjustedᵉ | (5) Controlling for all variablesᶠ |
|---|---|---|---|---|---|
| NSW | 886 (472) | 798 (472) | 879 (467) | 802 (468) | 820 (468) |
| PSID-1 | −15,578 (913) | −8,067 (990) | −2,380 (680) | −2,119 (746) | −1,844 (762) |
| PSID-2 | −4,020 (781) | −3,482 (935) | −1,364 (729) | −1,694 (878) | −1,876 (885) |
| PSID-3 | 697 (760) | −509 (967) | 629 (757) | −552 (967) | −576 (968) |
| CPS-1 | −8,870 (562) | −4,416 (577) | −1,543 (426) | −1,102 (450) | −987 (452) |
| CPS-2 | −4,195 (533) | −2,341 (620) | −1,649 (459) | −1,129 (551) | −1,149 (551) |
| CPS-3 | −1,008 (539) | −1 (681) | −1,204 (532) | −263 (677) | −234 (675) |

**Panel B. RE74 subsample (results do not use RE74)**

| Comparison group | (1) Unadjustedᵇ | (2) Adjustedᶜ | (3) Unadjustedᵈ | (4) Adjustedᵉ | (5) Controlling for all variablesᶠ |
|---|---|---|---|---|---|
| NSW | **1,794** (633) | 1,672 (637) | 1,750 (632) | 1,631 (637) | 1,612 (639) |
| PSID-1 | −15,205 (1,155) | −7,741 (1,175) | −582 (841) | −265 (881) | 186 (901) |
| PSID-2 | −3,647 (960) | −2,810 (1,082) | 721 (886) | 298 (1,004) | 111 (1,032) |
| PSID-3 | 1,070 (900) | 35 (1,101) | 1,370 (897) | 243 (1,101) | 298 (1,105) |
| CPS-1 | −8,498 (712) | −4,417 (714) | −78 (537) | 525 (557) | 709 (560) |
| CPS-2 | −3,822 (671) | −2,208 (746) | −263 (574) | 371 (662) | 305 (666) |
| CPS-3 | −635 (657) | 375 (821) | −91 (641) | 844 (808) | 875 (810) |

**Panel C. RE74 subsample (results use RE74)**

| Comparison group | (1) Unadjustedᵇ | (2) Adjustedᶜ | (3) Unadjustedᵈ | (4) Adjustedᵉ | (5) Controlling for all variablesᶠ |
|---|---|---|---|---|---|
| NSW | 1,794 (633) | 1,688 (636) | 1,750 (632) | 1,672 (638) | 1,655 (640) |
| PSID-1 | −15,205 (1,155) | −879 (931) | −582 (841) | 218 (866) | 731 (886) |
| PSID-2 | −3,647 (960) | 94 (1,042) | 721 (886) | 907 (1,004) | 683 (1,028) |
| PSID-3 | 1,070 (900) | 821 (1,100) | 1,370 (897) | 822 (1,101) | 825 (1,104) |
| CPS-1 | −8,498 (712) | −8 (572) | −78 (537) | 739 (547) | 972 (550) |
| CPS-2 | −3,822 (671) | 615 (672) | −263 (574) | 879 (654) | 790 (658) |
| CPS-3 | −635 (657) | 1,270 (798) | −91 (641) | **1,326** (796) | **1,326** (798) |

- Notes: Panel A replicates the sample of Lalonde (1986, Table 5). Estimates for columns (1)–(4), for NSW, PSID1–3, and CPS-1, are identical to Lalonde's; CPS-2 and CPS-3 are similar but not identical (subset could not be exactly recreated). Column (5) differs because the obtained data file lacked all covariates used in column (10) of Lalonde's Table 5.
  - ᵃ Estimated effect of training on RE78; SEs in parentheses; 1982 dollars.
  - ᵇ NSW-control-based estimates are **unbiased** estimates of the treatment impact for the original sample (**$886**) and for the RE74 sample (**$1,794**).
  - ᶜ Regression-adjusted equations' exogenous variables: age, age², years of schooling, high-school dropout status, race (and RE74 in Panel C).
  - ᵈ Regresses RE78 on a treatment indicator and RE75.
  - ᵉ Same as (d), but adds the additional variables listed under (c).
  - ᶠ Controls for all pretreatment covariates.
- **Reading the panels:**
  - The **experimental** treatment effect is higher in the RE74 subsample ($1,794) than in Lalonde's original sample ($886) — reflects the two samples' different composition: a higher treatment effect obtains for those who joined the program earlier or who were unemployed prior to participation.
  - The *success* of nonexperimental estimators is **qualitatively similar across both samples**.
  - **Col (1), simple difference in means:** negative treatment effects for CPS and PSID comparison groups in both samples — **except PSID-3**, which is positive in both panels (697 in A, 1,070 in B).
  - **Col (3), fixed-effects-type differencing estimator:** fares somewhat better than col (1), but many estimates are still negative or **deteriorate when covariates are added** (col 3→4) in both panels — e.g., Panel A PSID-3 flips from +629 to −552; Panel A PSID-2 worsens from −1,364 to −1,694.
  - **Col (5) estimates are closest to the experimental benchmark**, and consistently closer than col (2) (which doesn't control for 1975 earnings).
  - In Panel B col (5), the treatment effect is **underestimated by about $1,000 for the CPS groups and $1,500 for the PSID groups** — Lalonde's conclusion from Panel A (regression specifications and comparison groups fail to replicate the treatment impact) **also holds in Panel B**.
  - **Panel C** (adding 1974 earnings) does not overturn Lalonde's basic message, though estimates improve relative to Panel B:
    - Cols (1) and (3) are identical to Panel B by construction (they don't use RE74) — confirmed: PSID-1 col1 = −15,205 in both B and C; col3 = −582 in both.
    - Col (2): PSID-1 and CPS-1 estimates remain negative, but the narrower subsets' col (2) estimates improve.
    - Cols (4)–(5) move closer to the $1,794 benchmark than Panel B — by roughly $250–$570 for PSID1–3 and CPS-1–2, and by about $450 for CPS-3, when compared on col (5). *(The paper describes this loosely as "about $1,000 ... and $400 for CPS-3"; the col-5 deltas actually run from about $260 to $570 for the six comparison groups — the paper's figures read as rounded/approximate rather than a tight range.)*
    - **Overall, the results closest to the experimental benchmark in Table 2 are CPS-3, Panel C** (col 5 = 1,326, vs. benchmark 1,794 — the smallest gap in the table).
  - **This raises the paper's key issue:** narrowing the comparison group (subsetting on 1–2 preintervention variables, à la PSID-2/3, CPS-2/3) improves benchmark-relative estimates, but Table 1 shows these subsets still differ significantly from the treatment group on several dimensions — because they're built from just one or two preintervention characteristics at a time. Sections 3–4 argue propensity score methods give a **systematic** way to build such subsets, using *all* the preintervention variables simultaneously.

### §2 in one line

Lalonde's basic finding — nonexperimental regression/fixed-effects estimators fail to recover the experimental benchmark, and improve only modestly when hand-picked subsets narrow the comparison group on a characteristic or two — survives unchanged on D&W's RE74 subsample, motivating a systematic (propensity-score-based) way to build comparison subsets.

## 3. Identifying and Estimating the Average Treatment Effect

> **What it does:** Formalizes the treatment-effect estimand in potential-outcomes notation, states the selection-on-observables assumption, introduces the propensity score theorem (Rosenbaum and Rubin 1983) as the tool that makes conditioning on high-dimensional covariates tractable, then lays out the two-step estimation strategy (estimate the score, then stratify/match on it).

### 3.1 Identification

- **Potential outcomes:** $Y_{i1}$ = outcome under treatment (regime 1), $Y_{i0}$ = outcome under control (regime 0). Only one is ever observed for a given unit $i$.
- **Treatment indicator:** $T_i$ (1 = treated, 0 = control). **Observed outcome:** $Y_i = T_iY_{i1} + (1-T_i)Y_{i0}$.
- **Unit-level treatment effect:** $\tau_i = Y_{i1} - Y_{i0}$ (never itself observed).
- **Experimental setting:** randomization ⟹ treatment and control groups are drawn from the same population, so the population average treatment effect is $\tau = E(Y_{i1}) - E(Y_{i0})$.
  - Randomization implies $\{Y_{i1}, Y_{i0}\} \perp T_i$ (Dawid's 1979 independence notation), so for $j=0,1$: $E(Y_{ij}|T_i=1) = E(Y_{ij}|T_i=0) = E(Y_{ij}|T_i=j)$, giving
  $$\tau = E(Y_{i1}|T_i=1) - E(Y_{i0}|T_i=0) = E(Y_i|T_i=1) - E(Y_i|T_i=0),$$
  which is **readily estimated** (a simple difference in means).
- **Observational setting:** treatment and comparison groups are often drawn from *different* populations.
  - Here: the treatment group is drawn from the population of interest (welfare recipients eligible for the program); the nonexperimental comparison group (CPS, PSID) is drawn from a different population — more representative of the general U.S. population.
  - So the target estimand is the **average treatment effect for the treated (ATT)**:
  $$\tau|_{T=1} = E(Y_{i1}|T_i=1) - E(Y_{i0}|T_i=1).$$
  - **This cannot be estimated directly**, because $Y_{i0}$ is never observed for treated units (no control counterfactual for them).
- ⭐ **Selection on observables** (Rubin 1974, 1977): assume $\{Y_{i1}, Y_{i0}\} \perp T_i \mid X_i$ for a vector of preintervention covariates $X_i$. Then for $j=0,1$:
  $$E(Y_{ij}|X_i, T_i=1) = E(Y_{ij}|X_i, T_i=0) = E(Y_i|X_i, T_i=j).$$
  - Interpretation: conditional on observables $X_i$, there's no systematic pretreatment difference between the treatment- and control-assigned groups.
  - This identifies the ATT:
  $$\tau|_{T=1} = E\{E(Y_i|X_i,T_i=1) - E(Y_i|X_i,T_i=0) \mid T_i=1\} \tag{1}$$
  where the outer expectation is over the distribution of $X_i \mid T_i=1$ (preintervention variables in the treated population).
  - In this application, both an experimental control group *and* a nonexperimental comparison group exist. Since the experimental control is drawn from the same population as the treated group, the paper economizes on notation: $T_i=1$ denotes the **entire group of interest** (treated + experimental control), and $T_i=0$ denotes the **nonexperimental comparison group**. So in (1) the expectation is over $X_i$ for the whole NSW population.
- **Why not estimate (1) directly:** one could estimate $E(Y_i|X_i,T_i=1)$ and $E(Y_i|X_i,T_i=0)$ as two nonparametric regressions — but this hits the **curse of dimensionality** when $X_i$ is high-dimensional. The propensity score gives an intermediate step.

**Proposition 1** (Rosenbaum and Rubin 1983). Let $p(X_i) \equiv \Pr(T_i=1|X_i) = E(T_i|X_i)$ be the propensity score — the probability of unit $i$ being assigned to treatment. Assume $0 < p(X_i) < 1$ for all $X_i$, and
$$\Pr(T_1,\dots,T_N \mid X_1,\dots,X_N) = \prod_{i=1,\dots,N} p(X_i)^{T_i}(1-p(X_i))^{1-T_i}.$$
Then
$$\{(Y_{i1},Y_{i0}) \perp T_i\} \mid X_i \;\Rightarrow\; \{(Y_{i1},Y_{i0}) \perp T_i\} \mid p(X_i).$$

**Corollary.** If $\{(Y_{i1},Y_{i0}) \perp T_i\}\mid X_i$ and Proposition 1's assumptions hold, then
$$\tau|_{T=1} = E\{E(Y_i \mid T_i=1, p(X_i)) - E(Y_i \mid T_i=0, p(X_i)) \mid T_i=1\}, \tag{2}$$
assuming these expectations are defined; the outer expectation is over the distribution of $p(X_i) \mid T_i=1$.

| Symbol | Meaning |
|---|---|
| $Y_{i1}, Y_{i0}$ | potential outcomes under treatment / control |
| $T_i$ | treatment indicator |
| $X_i$ | vector of preintervention covariates |
| $p(X_i)$ | propensity score: $\Pr(T_i=1\mid X_i)$ |
| $\tau\mid_{T=1}$ | average treatment effect for the treated (ATT) |

- ⭐⭐ **The move this makes:** conditioning on $X_i$ directly (Eq. 1) means finding observations with similar covariate *vectors* — hard in high dimensions. Conditioning on $p(X_i)$ (Eq. 2) is conditioning on a **single scalar**, because Proposition 1 guarantees observations sharing a propensity score share the same distribution of the *full* covariate vector $X_i$. This is the paper's central technical idea: it collapses a high-dimensional matching/balancing problem into a one-dimensional one.

### 3.2 The Estimation Strategy

- **Two steps:** (i) estimate the propensity score, (ii) use it to estimate the treatment effect.

**Step 1 — estimating the propensity score.**
- Estimated **separately for each nonexperimental sample** (experimental treatment units + one of PSID1–3 or CPS1–3).
- Uses a **logistic** probability model (other standard models give similar results).
- Functional-form question (what terms of $X_i$ to include in the logit) is resolved via:

**Proposition 2** (Rosenbaum and Rubin 1983). If $p(X_i)$ is the propensity score, then $X_i \perp T_i \mid p(X_i)$.

  - Interpretation: conditional on the propensity score, covariates are independent of treatment assignment — so observations sharing a propensity score should have the *same distribution* of covariates across treatment and comparison groups, exactly as under randomization.
  - **Model-selection procedure:** start with covariates entered linearly; group observations into strata defined on the estimated score; **test for statistically significant differences in the within-stratum distribution of covariates** (first and second moments; see Rosenbaum and Rubin 1984) between treatment and comparison groups.
    - No significant within-stratum differences ⟹ **accept the specification**.
    - Significant differences ⟹ **add higher-order terms and interactions** until balance is achieved.
    - Section 5 shows results are **not sensitive** to which higher-order/interaction terms get added.

**Step 2 — estimating the treatment effect given $\hat p(X_i)$.**
- Need a univariate nonparametric regression $E(Y_i \mid T_i=j, p(X_i))$ for $j=0,1$.
- Paper focuses on two simple, flexible methods — **stratification** and **matching** — rather than general nonparametric techniques (cf. Härdle and Linton 1994; Heckman, Ichimura, and Todd 1997).
  - **Stratification:**
    - Sort observations low→high on estimated propensity score.
    - **Discard** comparison units with an estimated score below the minimum (or above the maximum) score among treated units.
    - Choose strata so that covariates are balanced across treatment/comparison within each stratum (guaranteed to exist by Proposition 1).
    - Within each stratum, take the treatment − comparison difference in means of the 1978 outcome, then **weight by the number of treated observations** in that stratum and sum.
  - **Matching:**
    - Each treatment unit is matched **with replacement** to the comparison unit with the closest propensity score.
    - Unmatched comparison units are **discarded**.
    - (See Dehejia and Wahba 1998 for details; also Heckman, Ichimura, Smith, and Todd 1998; Heckman, Ichimura, and Todd 1998; Rubin 1979.)
- **Why this two-step approach over direct estimation of (1):**
  1. Direct nonparametric regression on (1) hits the curse of dimensionality with many covariates — as would nonparametric estimation of the propensity score itself. Hence a **parametric** (logit) model is used for the score.
  2. This is preferable to applying a parametric model *directly* to (1), because the results turn out **less sensitive to the logit specification** than regression models are (cf. Table 2's sensitivity to specification).
  3. Depending on the second-step estimator (e.g., stratification), a *precise* estimate of the propensity score isn't even required — what's needed is a **partition structure that balances covariates within strata**, which by Eq. (1) suffices for an unbiased treatment-impact estimate. The score-validation process (testing balance, adding terms until it holds) directly produces such a partition.

### §3 in one line

Selection on observables identifies the ATT via Eq. (1), but conditioning on high-dimensional $X_i$ is intractable; the propensity score theorem (Prop. 1) shows conditioning on the scalar $p(X_i)$ is equivalent (Eq. 2), and Prop. 2 turns "is my logit specification adequate" into a testable covariate-balance question, which is answered via a two-step stratify/match procedure.

## 4. Results Using the Propensity Score

> **What it does:** Estimates the propensity score for each treatment-vs-PSID and treatment-vs-CPS sample, uses the resulting histograms as an overlap diagnostic (Figures 1–2), then reports stratification and matching estimates of the training effect (Table 3) and compares them to Table 2's benchmark-plus-Lalonde-estimator results.

- Propensity score estimated **separately** for each comparison sample and the treatment group.

**Figure 1.** Histogram of the estimated propensity score, NSW treated units (solid) vs. PSID-1 comparison units (dashed).
- X-axis: estimated $p(X_i)$, 0 to 1 (bins of width .05). Y-axis: count, 0–150.
- **1,333 of 2,490** PSID-1 units are discarded (score below the minimum for treated units).
- The **first bin (0–.05) alone contains 928** of the remaining comparison units — a huge mass right at the bottom.
- **Three bins (.8–.85, .85–.9, .9–.95) contain zero comparison units.**
- **97 treated units** (more than half the treatment group) have an estimated score **> .8**, but only **7 comparison units** do.
- **Visual takeaway:** comparison-unit mass is heavily concentrated near 0, while treated units are spread across the range and cluster again near 1 — very little overlap in the upper range where most treated units sit.

**Figure 2.** Same histogram, NSW treated vs. CPS-1 comparison units.
- **12,611 of 15,992** CPS units discarded; **first bin contains 2,969** comparison units.
- Only **one bin (.45–.5)** has zero comparison units — noticeably better coverage than Figure 1's three empty bins.
- **35 treated units and 7 comparison units** with score **> .8**.
- **Visual takeaway:** still a heavy near-zero spike for comparison units, but comparison units are present across almost the whole range — **greater overlap than the PSID case**, though still thin at the high end.

- ⭐ **Diagnostic reading of Figures 1–2:** despite the comparison groups being *much larger* than the treatment group, there is **limited overlap** in preintervention characteristics. Had there been no comparison units overlapping a broad range of treatment units, the average treatment effect could not have been estimated at all (even in principle). With limited but nonzero overlap, one can proceed, but cautiously — a caution the paper can afford to test here because it has the experimental benchmark to check against; absent a benchmark, Section 5's multiple-comparison-group approach substitutes as an evaluation device.

**Table 3. Estimated Training Effects for the NSW Male Participants Using Comparison Groups From PSID and CPS**

| Comparison group | (1) Unadj. | (2) Adjustedᵃ | (3) Quadratic in scoreᵇ | Stratifying (4) Unadj. | Stratifying (5) Adjusted | (6) Obs.ᶜ | Matching (7) Unadj. | Matching (8) Adjustedᵈ |
|---|---|---|---|---|---|---|---|---|
| NSW | 1,794 (633) | 1,672 (638) | | | | | | |
| PSID-1ᵉ | −15,205 (1,154) | 731 (886) | 294 (1,389) | 1,608 (1,571) | 1,494 (1,581) | 1,255 | 1,691 (2,209) | 1,473 (809) |
| PSID-2ᶠ | −3,647 (959) | 683 (1,028) | 496 (1,193) | 2,220 (1,768) | 2,235 (1,793) | 389 | 1,455 (2,303) | 1,480 (808) |
| PSID-3ᶠ | 1,069 (899) | 825 (1,104) | 647 (1,383) | 2,321 (1,994) | 1,870 (2,002) | 247 | 2,120 (2,335) | 1,549 (826) |
| CPS-1ᵍ | −8,498 (712) | 972 (550) | 1,117 (747) | 1,713 (1,115) | 1,774 (1,152) | 4,117 | 1,582 (1,069) | 1,616 (751) |
| CPS-2ᵍ | −3,822 (670) | 790 (658) | 505 (847) | 1,543 (1,461) | 1,622 (1,346) | 1,493 | 1,788 (1,205) | 1,563 (753) |
| CPS-3ᵍ | −635 (657) | 1,326 (798) | 556 (951) | 1,252 (1,617) | 2,219 (2,082) | 514 | 587 (1,496) | 662 (776) |

- ᵃ Least squares regression: RE78 on a constant, treatment indicator, age, age², education, no degree, black, Hispanic, RE74, RE75.
- ᵇ Least squares regression of RE78 on a quadratic in the estimated propensity score and a treatment indicator, for observations used under stratification; see note (d) [table's own cross-reference].
- ᶜ Number of observations = actual count of comparison + treatment units used for cols (3)–(5): all treatment units, plus comparison units whose score exceeds the minimum treated score.
- ᵈ Weighted least squares: treatment observations weighted 1, control observations weighted by the number of times they're matched to a treatment observation [same covariates as (a)].
- Propensity scores estimated using logit, with specifications: ᵉ PSID-1: $\Pr(T_i=1) = F(\text{age}, \text{age}^2, \text{education}, \text{education}^2, \text{married}, \text{no degree}, \text{black}, \text{Hispanic}, \text{RE74}, \text{RE75})$. ᶠ PSID-2, PSID-3: adds RE74², RE75², $u74\times\text{black}$. ᵍ CPS-1,-2,-3: $F(\text{age}, \text{age}^2, \text{education}^2, \text{no degree}, \text{married}, \text{black}, \text{Hispanic}, \text{RE74}, u74, \text{RE75}, u74\times\text{RE75}, u74\times\text{age}^3)$ — *(note: the table's footnote (g) lists "RE74, u74, u75" as terms in a way that reads slightly telegraphically in the source; transcribed here as printed.)*
- **Reading the table (§4 text):**
  - **PSID sample:** stratification estimate **$1,608**, matching estimate **$1,691** — vs. the $1,794 benchmark. Full-sample difference-in-means and regression give −$15,205 and $731.
  - **CPS sample:** stratification **$1,713**, matching **$1,582** — vs. full-sample −$8,498 and $972.
  - **Col (5) vs col (2):** controlling for covariates has little impact on the stratification and matching estimates — a sign the score has already balanced the covariates, so additional regression adjustment shouldn't (and doesn't) move the estimate much.
  - **Col (3)** illustrates the value of allowing both a heterogeneous treatment effect *and* a nonlinear functional form in the propensity score simultaneously: cols (4)–(8) allow both, while col (3) uses a **quadratic** (rather than the step function implicit in stratification) and a treatment indicator — landing close to col (2) and farther from the benchmark than cols (4)–(8). ⭐ This "demonstrates the ability of the propensity score to summarize all preintervention variables, but underlines the importance of using the propensity score in a sufficiently nonlinear functional form."
  - **Standard errors are higher in Table 3 than Table 2:** e.g., col (5) SEs are 1,152 (CPS) and 1,581 (PSID), vs. 550 and 886 in Table 2 Panel C col (5). Reason: propensity-score estimators **use fewer observations** — stratifying discards irrelevant controls, so strata can hold as few as seven treated observations. The **adjusted matching estimator's SEs (751, 809)** are comparable to Table 2's, because matching retains more usable observations than stratification here.
  - ⭐⭐ **This is the paper's central empirical result:** propensity-score stratification/matching on Lalonde's PSID/CPS comparison groups recovers estimates in the **$1,473–$1,774** range (Table 3), much closer to the **$1,794** experimental benchmark than Lalonde's regression-based Table 2 estimates (which range far more widely, including large negative values).
- **Subsets revisited (PSID-2/-3, CPS-2/-3):** in Table 2 these narrower ad hoc subsets *improved* on the full comparison sample, ranging from −$3,822 to $1,326. In Table 3, propensity-score estimates on the subsets **don't improve further** relative to PSID-1/CPS-1 — range is $587 to $2,321, narrower in spread than Table 2's but not closer to target on average. *(Arithmetic check: scanning cols (2), (3), (4), (5), (7), (8) across all PSID/CPS rows in Table 3, the extremes are indeed 587 [CPS-3, col 7] and 2,321 [PSID-3, col 4] — the paper's stated range checks out.)*
- **Table 4** shows *why*: even the matched subsamples from PSID/CPS (see below) still show declining match quality for the PSID as one narrows to PSID-2/-3, and the CPS-3 matched subset's 1974 earnings run substantially higher than the treatment group's — so hand-built single-characteristic subsets don't necessarily fix comparability, but propensity-score matching (which uses *all* covariates at once) does a better and more transparent job of selecting which comparison units are actually relevant.

**Table 4. Sample Means of Characteristics for Matched Control Samples**

| Matched sample | No. obs. | Age | Education | Black | Hispanic | No degree | Married | RE74 ($) | RE75 ($) |
|---|---|---|---|---|---|---|---|---|---|
| NSW | 185 | 25.81 | 10.35 | .84 | .06 | .71 | .19 | 2,096 | 1,532 |
| MPSID-1 | 56 | 26.39 [2.56] | 10.62 [.63] | .86 [.13] | .02 [.06] | .55 [.13] | .15 [.12] | 1,794 [1,406] | 1,126 [1,146] |
| MPSID-2 | 49 | 25.32 [2.63] | 11.10 [.83] | .89 [.14] | .02 [.08] | .57 [.16] | .19 [.16] | 1,599 [1,905] | 2,225 [1,228] |
| MPSID-3 | 30 | 26.86 [2.97] | 10.96 [.84] | .91 [.13] | .01 [.08] | .52 [.16] | .25 [.16] | 1,386 [1,680] | 1,863 [1,494] |
| MCPS-1 | 119 | 26.91 [1.25] | 10.52 [.32] | .86 [.06] | .04 [.04] | .64 [.07] | .19 [.06] | 2,110 [841] | 1,396 [563] |
| MCPS-2 | 87 | 26.21 [1.43] | 10.21 [.37] | .85 [.08] | .04 [.05] | .68 [.09] | .20 [.06] | 1,758 [896] | 1,204 [661] |
| MCPS-3 | 63 | 25.94 [1.68] | 10.69 [.48] | .87 [.09] | .06 [.06] | .53 [.10] | .13 [.09] | 2,709 [1,285] | 1,587 [760] |

- Standard error on the difference in means with the NSW sample is given in brackets. MPSID1–3 and MCPS1–3 are the subsamples of PSID1–3 and CPS1–3 matched to the treatment group.
- ⭐ MCPS-1 and MPSID-1's characteristics correspond closely to the treatment group; **none of the differences is statistically significant.**
- As one narrows to the -2/-3 matched subsets, **match quality declines**, most dramatically for the PSID: MPSID-2/-3's earnings *increase* from 1974 to 1975, whereas the treatment group's *decline* — i.e., the matched subsets lose the training literature's well-known **"dip"** in preprogram earnings (Ashenfelter 1974, 1978), a hallmark of genuine training-program participants. The CPS subsamples retain the dip, but MCPS-3's 1974 earnings ($2,709) are **substantially higher** than the treatment group's ($2,096).
- ⭐ **Paper's takeaway from this:** ad hoc subsampling of the nonexperimental comparison group on one or two preintervention characteristics is **neither necessary nor desirable**. The propensity score sorts out which comparison units are relevant by considering *all* preintervention characteristics simultaneously, not one at a time.

### §4 in one line

Propensity-score stratification and matching, applied to Lalonde's *full* PSID-1/CPS-1 comparison groups, recover estimates ($1,473–$1,774) far closer to the $1,794 experimental benchmark than any of Lalonde's regression-based estimates, and do so by using all preintervention covariates jointly — succeeding where hand-built single-characteristic subsets (PSID-2/3, CPS-2/3) only partially succeed.

## 5. Sensitivity Analysis

> **What it does:** Checks how fragile the Table 3 results are along two axes — the functional-form specification of the logit used to estimate the propensity score (§5.1), and the set of preintervention variables available at all, specifically whether 1974 earnings are observed (§5.2).

### 5.1 Sensitivity to the Specification of the Propensity Score

- ⭐ **Headline finding:** estimated treatment impacts are **not particularly sensitive** to the propensity-score specification. Specifications 1 and 4 in Table 5 reproduce Table 3's specifications (and hence balance the preintervention characteristics).

**Table 5. Sensitivity of Estimated Training Effects to Specification of the Propensity Score**

| Comparison group / spec | (1) Unadj. | (2) Adjustedᵃ | (3) Quadraticᶜ | Strat. (4) Unadj. | Strat. (5) Adjusted | (6) Obsᵈ | Match (7) Unadj. | Match (8) Adjustedᵇ |
|---|---|---|---|---|---|---|---|---|
| NSW | 1,794 (633) | 1,672 (638) | | | | | | |
| **Dropping higher-order terms** | | | | | | | | |
| PSID-1, Spec. 1 | −15,205 (1,154) | 218 (866) | 294 (1,389) | 1,608 (1,571) | 1,254 (1,616) | 1,255 | 1,691 (2,209) | 1,054 (831) |
| PSID-1, Spec. 2 | −15,205 (1,154) | 105 (863) | 539 (1,344) | 1,524 (1,527) | 1,775 (1,538) | 1,533 | 2,281 (1,732) | 2,291 (796) |
| PSID-1, Spec. 3 | −15,205 (1,154) | 105 (863) | 1,185 (1,233) | 1,237 (1,144) | 1,155 (1,280) | 1,373 | 1,140 (1,720) | 855 (906) |
| CPS-1, Spec. 4 | −8,498 (712) | 738 (547) | 1,117 (747) | 1,713 (1,115) | 1,774 (1,152) | 4,117 | 1,582 (1,069) | 1,616 (751) |
| CPS-1, Spec. 5 | −8,498 (712) | 684 (546) | 1,248 (731) | 1,452 (632) | 1,454 (2,713) | 6,365 | 835 (1,007) | 904 (769) |
| CPS-1, Spec. 6 | −8,498 (712) | 684 (546) | 1,241 (671) | 1,299 (547) | 1,095 (925) | 6,017 | 1,103 (877) | 1,471 (787) |
| **Dropping RE74** | | | | | | | | |
| PSID-1, Spec. 7 | −15,205 (1,154) | −265 (880) | −697 (1,279) | −869 (1,410) | −1,023 (1,493) | 1,284 | 1,727 (1,447) | 1,340 (845) |
| PSID-2, Spec. 8 | −3,647 (959) | 297 (1,004) | 521 (1,154) | 405 (1,472) | 304 (1,495) | 356 | 530 (1,848) | 276 (902) |
| PSID-3, Spec. 8 | 1,069 (899) | 243 (1,100) | 1,195 (1,261) | 482 (1,449) | −53 (1,493) | 248 | 87 (1,508) | 11 (938) |
| CPS-1, Spec. 9 | −8,498 (712) | 525 (557) | 1,181 (698) | 1,234 (695) | 1,347 (683) | 4,558 | 1,402 (1,067) | 861 (786) |
| CPS-2, Spec. 9 | −3,822 (670) | 371 (662) | 482 (731) | 1,473 (1,313) | 1,588 (1,309) | 1,222 | 1,941 (1,500) | 1,668 (755) |
| CPS-3, Spec. 9 | −635 (657) | 844 (807) | 722 (942) | 1,348 (1,601) | 1,262 (1,600) | 504 | 1,097 (1,366) | 1,120 (783) |

- Specification key: **1** = same as Table 3 note (c). **2** = Spec. 1 without higher powers. **3** = Spec. 2 without higher-order terms. **4** = same as Table 3 note (e). **5** = Spec. 4 without higher powers. **6** = Spec. 5 without higher-order terms. **7** = same as Table 3 note (c), with RE74 removed. **8** = same as Table 3 note (d), with RE74 removed. **9** = same as Table 3 note (e), with RE74 removed.
- ᵃ Regression: RE78 on a constant, treatment indicator, age, education, no degree, black, Hispanic, RE74, RE75.
- **Reading the "dropping higher-order terms" block:** in specifications 2–3 and 5–6, the squares and cubes of the covariates are dropped, then the interactions and dummy variables; specs 3 and 6 use the covariates linearly in the logit.
  - These estimates are **farther from the experimental benchmark** than Table 3, ranging from **$835 to $2,291**, but remain **concentrated** relative to Table 2's range. *(Arithmetic check: scanning cols (4), (5), (7), (8) across specs 1–6, min = 835 [CPS-1 spec 5, col 7], max = 2,291 [PSID-1 spec 2, col 8] — matches the paper's stated range exactly.)*
  - ⚠️ For these alternative specifications, the authors **could not find a partition structure that balances preintervention characteristics within each stratum** — i.e., the covariate-balance test from §3.2 that motivated specs 1/4 in the first place doesn't pass for specs 2–3/5–6. This means specs 1 and 4 aren't picked arbitrarily; they're the specifications that *survive* the balance criterion, and the "linear-only" specs 3/6 are shown as an illustration of what happens when you skip that check, not as candidates the paper actually endorses.
  - The paper's own specification search **starts linear, then adds higher-order/interaction terms until within-stratum balance is achieved** — so specs 1 and 4 are literally the terminal output of that search, not an independently chosen "richest" model.
- **Reading the "dropping RE74" block (§5.2 setup):** re-estimates the treatment impact without using 1974 earnings, to see how estimators fare with only 1 year (rather than 2 years) of preintervention earnings.
  - **PSID1–3:** stratification estimates range from **−$1,023 to $482** — *more variable* than the col-(2) regression estimates (**−$265 to $297**) and more variable than Table 3's RE74-using stratification estimates (**$1,494 to $2,321**, restricting to cols 4–5). *(Checked: PSID cols 4–5 in Table 3 are 1608, 1494, 2220, 2235, 2321, 1870 → min 1494, max 2321 — matches when the comparison is restricted to the stratification columns, as the surrounding text's parallel sentence implies.)* Matching estimates vary less than stratification's.
  - **CPS**, compared to PSID, is **closer to the experimental benchmark**: **$1,234 to $1,588** for stratification, **$861 to $1,941** for matching — both ranges verified directly against the "Dropping RE74" CPS rows (Spec. 9) in Table 5 — and both closer to $1,794 than the col-(2) regression estimates.

### 5.2 Sensitivity to Selection on Observables

- **Setup:** one important assumption of propensity score methods is that **all variables influencing treatment assignment and correlated with potential outcomes are observed** — this is what motivated restricting to the RE74 subset in the first place (2 years, not 1, of preintervention earnings).
- **Bottom-line finding:** results are **sensitive to the set of preintervention variables used**, but the degree of sensitivity **varies with the comparison group** — PSID estimates swing much more than CPS estimates when RE74 is dropped.
- ⭐ **Value of multiple comparison groups as a diagnostic:** even without knowing the experimental benchmark, the fact that dropping RE74 makes the CPS- and PSID-based estimates **diverge from each other** (whereas *with* RE74 both track the benchmark closely, per Table 3) would itself signal that the remaining observed variables **don't fully control for differences between treatment and comparison groups**. If all relevant variables were observed, estimates from multiple comparison groups should agree (as they do in Table 3). When an experimental benchmark isn't available, this cross-comparison-group agreement (or disagreement) is the diagnostic (cites Rosenbaum 1987 for further development of this idea).

### §5 in one line

Propensity-score estimates are robust to the functional-form specification of the logit (provided it passes the within-stratum balance test) but are meaningfully sensitive to *which* preintervention variables are available — dropping 1974 earnings destabilizes the PSID-based estimates much more than the CPS-based ones, and this cross-group divergence is itself a usable diagnostic for missing observables even without an experimental benchmark.

## 6. Conclusions

- Demonstrates estimating the treatment impact in an observational study via propensity score methods; applies them to assess their efficacy against the NSW/Lalonde composite dataset (an experimental + nonexperimental hybrid).
- **Results:** propensity-score-based training-effect estimates are close to the $1,794 benchmark and **robust to the specification of the comparison group and the functional form used for the propensity score**.
- **Range across the paper's preferred methods:** a researcher using this approach would arrive at estimates ranging from **$1,473 to $1,774**, close to the unbiased experimental estimate of **$1,794**.
- ⭐⭐ **Why the method works, per the authors:** it succeeds "for a transparent reason" — it uses only the subset of the comparison group that is comparable to the treatment group, and discards the rest. Although Lalonde attempted a version of this (informal selection based on preintervention variables when constructing PSID-2/3, CPS-2/3), the propensity score method's advantage is that it considers **all preintervention characteristics simultaneously**, rather than one at a time.
- **Limits acknowledged:** the method is not relevant in all situations — there may be important **unobservable** covariates for which propensity score methods cannot account. But rather than abandoning the analysis or leaning on assumptions about the unobserved variables, there is substantial value in first exhausting the information contained in the variables that **are** observed.
- **Dual contribution:** propensity score methods offer both (i) a **diagnostic** on the quality of the comparison group (via covariate/score overlap) and (ii) a **means of estimating** the treatment impact, when that overlap is adequate.

### §6 in one line

Propensity score stratification/matching — applied to *all* preintervention covariates jointly, and validated by a within-stratum balance test — recovers treatment-effect estimates ($1,473–$1,774) close to the $1,794 experimental benchmark, succeeding precisely because it identifies and keeps only the genuinely comparable subset of the nonexperimental comparison group, while offering no help for confounding from truly unobserved variables.