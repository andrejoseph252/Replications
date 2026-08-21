"""Download the NSW/PSID/CPS files and assemble the analysis samples."""

import urllib.request
from pathlib import Path

import pandas as pd

BASE = "https://users.nber.org/~rdehejia/data"
DATA = Path(__file__).resolve().parents[1] / "data"

COLUMNS = [
    "treat", "age", "education", "black", "hispanic",
    "married", "nodegree", "re74", "re75", "re78",
]

FILES = {
    "nswre74_treated": 185,
    "nswre74_control": 260,
    "psid_controls": 2490,
    "cps_controls": 15992,
}


def fetch(name: str) -> pd.DataFrame:
    path = DATA / f"{name}.txt"
    if not path.exists():
        url = f"{BASE}/{name}.txt"
        print(f"downloading {url}")
        urllib.request.urlretrieve(url, path)
    df = pd.read_csv(path, sep=r"\s+", header=None, names=COLUMNS)
    expected = FILES[name]
    if len(df) != expected:
        raise SystemExit(f"{name}: expected {expected} rows, got {len(df)}")
    return df


def main() -> None:
    parts = {name: fetch(name) for name in FILES}

    # Two analysis samples, both using the same 185 NSW treated units. The
    # experimental sample gives the benchmark; each non-experimental sample
    # swaps in an observational comparison group, which is the whole point of
    # the paper.
    treated = parts["nswre74_treated"]
    samples = {
        "experimental": pd.concat([treated, parts["nswre74_control"]]),
        "psid": pd.concat([treated, parts["psid_controls"]]),
        "cps": pd.concat([treated, parts["cps_controls"]]),
    }

    for name, df in samples.items():
        df = df.reset_index(drop=True)
        # Zero earnings indicators; DW use these in the propensity score
        # because unemployment in a pre-treatment year is highly predictive.
        df["u74"] = (df["re74"] == 0).astype(int)
        df["u75"] = (df["re75"] == 0).astype(int)
        out = DATA / f"{name}.csv"
        df.to_csv(out, index=False)
        n_t = int(df["treat"].sum())
        print(f"{name:13s} {len(df):6d} rows  ({n_t} treated, {len(df) - n_t} control)")


if __name__ == "__main__":
    main()
