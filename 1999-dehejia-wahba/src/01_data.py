"""Fetch / assemble the raw data into data/."""

from pathlib import Path
import pandas as pd

BASE_URL = "http://www.nber.org/~rdehejia/data/"
# Specifying that compiler looks exactly where this file is and use that folder
DATA_DIR = Path(__file__).resolve().parent.parent / "data" if "__file__" in globals() else Path("../data")

# Strict column names and order
COLS = [
    "treat", "age", "education", "black", "hispanic",
    "married", "nodegree", "re74", "re75", "re78"
]

def load_data(name: str) -> pd.DataFrame:
    """Function to get and clean dta files"""
    url = f"{BASE_URL}{name}.dta"
    print(f"Fetching {name}.dta...")
    df = pd.read_stata(url)
    return df[COLS].reset_index(drop=True)

def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    nsw = load_data("nsw_dw")
    cps = load_data("cps_controls")
    psid = load_data("psid_controls")

    # Separate the treated group from the entire nsw group
    treated_only = nsw[nsw['treat'] == 1]

    datasets = {
        # The entire nsw group (185 treated + 260 random controls)
        "nsw_dw": nsw,

        # 1999 CPS observational setup
        "cps_controls": pd.concat([treated_only, cps], ignore_index=True),

        # 1999 PSID OBservational setup
        "psid_controls": pd.concat([treated_only, psid], ignore_index=True)
    }

    # Save locally as clean CSVs
    print("\nSaving datasets to /data folder...")
    for filename, df in datasets.items():
        out_path = DATA_DIR / f"{filename}.csv"
        df.to_csv(out_path, index=False)

        n_treated = (df['treat'] == 1).sum()
        n_control = (df['treat'] == 0).sum()
        print(f"Saved: {filename}.csv | Treated: {n_treated:>4} | Control: {n_control:>6}")
    
if __name__ == "__main__":
    main()
