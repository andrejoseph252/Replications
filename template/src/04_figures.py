"""Figures. Writes to output/figures/."""

import matplotlib.pyplot as plt
import pandas as pd

from replkit import config, paths, log

logger = log.setup(__file__)


def main() -> None:
    cfg = config.load()
    df = pd.read_parquet(paths.data("processed") / "analysis.parquet")

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.scatter(df["x"], df["y"], s=12, alpha=0.7)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Figure 1 (replicated)")
    fig.tight_layout()

    out = paths.output("figures") / f"figure1.{cfg['figures']['format']}"
    fig.savefig(out, dpi=cfg["figures"]["dpi"])
    logger.info("wrote %s", out)


if __name__ == "__main__":
    main()
