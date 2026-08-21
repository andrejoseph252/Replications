"""raw -> processed. Produces the analysis-ready dataset."""

import pandas as pd

from replkit import config, paths, log

logger = log.setup(__file__)


def main() -> None:
    cfg = config.load()

    df = pd.read_csv(paths.data("raw") / "example.csv")
    logger.info("loaded %d rows", len(df))

    df = df[df["year"].between(cfg["sample"]["start_year"], cfg["sample"]["end_year"])]
    if excluded := cfg["sample"]["exclude_countries"]:
        df = df[~df["country"].isin(excluded)]
    logger.info("after sample restrictions: %d rows", len(df))

    out = paths.data("processed") / "analysis.parquet"
    df.to_parquet(out, index=False)
    logger.info("wrote %s", out)


if __name__ == "__main__":
    main()
