"""Estimate the training effect experimentally and by propensity score methods.

The paper's argument in three numbers: the NSW experiment gives the true
effect, raw non-experimental comparisons are wildly wrong, and propensity
score methods applied to those same non-experimental data recover the
experimental answer. The first two reproduce exactly; the third only partly.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm

ROOT = Path(__file__).resolve().parents[1]
DATA, OUTPUT = ROOT / "data", ROOT / "output"
SEED = 19990101
N_BOOT = 250

# Propensity score specifications, following the footnotes to Table 3. DW pick
# these with a balancing-property search rather than from theory, which is why
# the terms look arbitrary.
SPECS = {
    "psid": ["age", "age2", "age3", "education", "education2", "married",
             "nodegree", "black", "hispanic", "re74", "re75", "re742",
             "re752", "u74black"],
    "cps": ["age", "age2", "age3", "education", "education2", "married",
            "nodegree", "black", "hispanic", "re74", "re75", "u74", "u75",
            "educre74"],
}


def add_terms(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["age2"] = df["age"] ** 2
    df["age3"] = df["age"] ** 3
    df["education2"] = df["education"] ** 2
    df["re742"] = df["re74"] ** 2
    df["re752"] = df["re75"] ** 2
    df["u74black"] = df["u74"] * df["black"]
    df["educre74"] = df["education"] * df["re74"]
    return df


def raw_att(df: pd.DataFrame) -> tuple[float, float]:
    """Difference in mean re78, with a heteroskedasticity-robust standard error."""
    fit = sm.OLS(df["re78"], sm.add_constant(df[["treat"]].astype(float))).fit(cov_type="HC1")
    return fit.params["treat"], fit.bse["treat"]


def propensity_scores(df: pd.DataFrame, spec: list[str]) -> np.ndarray:
    X = sm.add_constant(df[spec].astype(float))
    return sm.Logit(df["treat"], X).fit(disp=0, maxiter=200).predict(X).to_numpy()


def on_support(treat: np.ndarray, pscore: np.ndarray) -> np.ndarray:
    """Drop comparison units scoring below every treated unit — they are
    nothing like the treated group and the paper discards them."""
    return (treat == 1) | (pscore >= pscore[treat == 1].min())


def match_att(treat: np.ndarray, y: np.ndarray, pscore: np.ndarray) -> float:
    """One-to-one nearest neighbour matching on the score, with replacement."""
    keep = on_support(treat, pscore)
    treat, y, pscore = treat[keep], y[keep], pscore[keep]
    is_t = treat == 1
    p_t, y_t = pscore[is_t], y[is_t]
    if (~is_t).sum() == 0:
        return np.nan

    order = np.argsort(pscore[~is_t])
    p_sorted, y_sorted = pscore[~is_t][order], y[~is_t][order]
    # Nearest neighbour by binary search, checking both sides of the insertion
    # point since the closer neighbour can lie on either.
    idx = np.searchsorted(p_sorted, p_t)
    left = np.clip(idx - 1, 0, len(p_sorted) - 1)
    right = np.clip(idx, 0, len(p_sorted) - 1)
    take_left = np.abs(p_t - p_sorted[left]) <= np.abs(p_sorted[right] - p_t)
    return float(y_t.mean() - np.where(take_left, y_sorted[left], y_sorted[right]).mean())


def strat_att(treat: np.ndarray, y: np.ndarray, pscore: np.ndarray, blocks: int = 10) -> float:
    """Stratification: split the common support into blocks at quantiles of the
    treated scores, take the within-block difference, weight by treated count."""
    keep = on_support(treat, pscore)
    treat, y, pscore = treat[keep], y[keep], pscore[keep]

    edges = np.quantile(pscore[treat == 1], np.linspace(0, 1, blocks + 1))
    edges[0], edges[-1] = 0.0, 1.0 + 1e-9
    num = den = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        blk = (pscore >= lo) & (pscore < hi)
        t_blk, c_blk = blk & (treat == 1), blk & (treat == 0)
        # A block with no comparison units contributes nothing and its treated
        # units drop out of the estimand.
        if t_blk.sum() and c_blk.sum():
            num += t_blk.sum() * (y[t_blk].mean() - y[c_blk].mean())
            den += t_blk.sum()
    return float(num / den) if den else np.nan


ESTIMATORS = {"nearest-neighbour matching": match_att, "stratification (10 blocks)": strat_att}


def bootstrap_se(df, spec, estimator, rng) -> float:
    """Resample treated and comparison units separately, refitting the score
    each draw — the score is estimated, so its noise belongs in the SE."""
    treat = df["treat"].to_numpy()
    t_idx, c_idx = np.flatnonzero(treat == 1), np.flatnonzero(treat == 0)
    estimates = []
    for _ in range(N_BOOT):
        draw = np.concatenate([rng.choice(t_idx, len(t_idx), replace=True),
                               rng.choice(c_idx, len(c_idx), replace=True)])
        boot = df.iloc[draw].reset_index(drop=True)
        try:
            p = propensity_scores(boot, spec)
        except Exception:
            continue  # separation in this resample; drop the draw
        est = estimator(boot["treat"].to_numpy(), boot["re78"].to_numpy(), p)
        if np.isfinite(est):
            estimates.append(est)
    return float(np.std(estimates, ddof=1))


def main() -> None:
    rng = np.random.default_rng(SEED)
    rows, scores = [], {}

    att, se = raw_att(add_terms(pd.read_csv(DATA / "experimental.csv")))
    rows.append(("NSW experimental", "difference in means", att, se))
    print(f"experimental benchmark          {att:8.0f} ({se:.0f})")

    for name, label in (("psid", "PSID-1"), ("cps", "CPS-1")):
        df = add_terms(pd.read_csv(DATA / f"{name}.csv"))
        treat, y = df["treat"].to_numpy(), df["re78"].to_numpy()

        att, se = raw_att(df)
        rows.append((label, "difference in means", att, se))
        print(f"{label} difference in means      {att:8.0f} ({se:.0f})")

        p = propensity_scores(df, SPECS[name])
        scores[label] = (treat, p)
        for desc, estimator in ESTIMATORS.items():
            att = estimator(treat, y, p)
            se = bootstrap_se(df, SPECS[name], estimator, rng)
            rows.append((label, desc, att, se))
            print(f"{label} {desc:24s} {att:8.0f} ({se:.0f})")

    results = pd.DataFrame(rows, columns=["sample", "estimator", "att", "se"])
    results.to_csv(OUTPUT / "results.csv", index=False)
    write_table(results)
    sensitivity(scores)
    plot_overlap(scores)
    print(f"\nwrote results.md, results.csv, sensitivity.md, pscore_overlap.png")


def write_table(results: pd.DataFrame) -> None:
    lines = ["| Sample | Estimator | ATT on 1978 earnings | SE |", "| --- | --- | ---: | ---: |"]
    lines += [f"| {r.sample} | {r.estimator} | {r.att:,.0f} | {r.se:,.0f} |"
              for r in results.itertuples()]
    (OUTPUT / "results.md").write_text("\n".join(lines) + "\n")


def sensitivity(scores: dict) -> None:
    """How much the answer moves across defensible implementation choices.
    This is the most informative output in the project."""
    variants = {
        "NN matching": lambda t, y, p: match_att(t, y, p),
        "NN matching on log-odds": lambda t, y, p: match_att(t, y, np.log(p / (1 - p))),
        "Stratification, 5 blocks": lambda t, y, p: strat_att(t, y, p, 5),
        "Stratification, 10 blocks": lambda t, y, p: strat_att(t, y, p, 10),
        "Stratification, 20 blocks": lambda t, y, p: strat_att(t, y, p, 20),
    }
    labels = list(scores)
    lines = ["| Implementation | " + " | ".join(labels) + " |",
             "| --- | " + " | ".join("---:" for _ in labels) + " |"]
    for desc, fn in variants.items():
        cells = []
        for label in labels:
            treat, p = scores[label]
            y = pd.read_csv(DATA / f"{'psid' if label == 'PSID-1' else 'cps'}.csv")["re78"].to_numpy()
            cells.append(f"{fn(treat, y, p):,.0f}")
        lines.append(f"| {desc} | " + " | ".join(cells) + " |")
    (OUTPUT / "sensitivity.md").write_text("\n".join(lines) + "\n")


def plot_overlap(scores: dict) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
    for ax, (label, (treat, p)) in zip(axes, scores.items()):
        bins = np.linspace(0, 1, 41)
        ax.hist(p[treat == 0], bins=bins, alpha=0.65, label="comparison", density=True)
        ax.hist(p[treat == 1], bins=bins, alpha=0.65, label="NSW treated", density=True)
        ax.set_yscale("log")
        ax.set_title(label)
        ax.set_xlabel("propensity score")
    axes[0].set_ylabel("density (log scale)")
    axes[0].legend()
    fig.suptitle("Propensity score overlap: almost no comparison unit looks treated")
    fig.tight_layout()
    fig.savefig(OUTPUT / "pscore_overlap.png", dpi=200)


if __name__ == "__main__":
    main()
