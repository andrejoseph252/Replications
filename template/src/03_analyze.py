"""Estimation. Writes tables to output/tables/."""

import pandas as pd
import statsmodels.formula.api as smf

from replkit import config, paths, log

logger = log.setup(__file__)


def main() -> None:
    cfg = config.load()
    df = pd.read_parquet(paths.data("processed") / "analysis.parquet")

    model = smf.ols("y ~ x + C(year)", data=df).fit(
        cov_type="cluster",
        cov_kwds={"groups": df[cfg["estimation"]["cluster_var"]]},
    )
    logger.info("N=%d, R2=%.3f", int(model.nobs), model.rsquared)

    out = paths.output("tables") / "table2.txt"
    out.write_text(model.summary().as_text())
    logger.info("wrote %s", out)


if __name__ == "__main__":
    main()
