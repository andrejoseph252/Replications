"""Fetch raw data into data/raw/.

Script the download whenever the source permits it — a script is a far better
record than prose. If the data can only be obtained manually (login, DUA,
request form), leave this as a check that the expected files are present and
document the manual steps in data/raw/README.md.
"""

from replkit import paths, log

logger = log.setup(__file__)

EXPECTED = ["example.csv"]


def main() -> None:
    raw = paths.data("raw")
    missing = [f for f in EXPECTED if not (raw / f).exists()]
    if missing:
        raise SystemExit(
            f"Missing raw files: {missing}\nSee {raw / 'README.md'} for how to obtain them."
        )
    logger.info("all %d raw files present", len(EXPECTED))


if __name__ == "__main__":
    main()
