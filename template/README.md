# {{PROJECT_TITLE}}

Replication of:

> **{{PAPER_TITLE}}**
> {{AUTHORS}} ({{YEAR}}). *{{JOURNAL}}*.
> [doi/link]({{PAPER_URL}})

**Status:** 🟡 in progress
**Language:** Python
**Replication package:** {{ORIGINAL_PACKAGE_URL_OR_NONE}}

## What this replicates

<!-- Which results? Table 2 and Figure 3? The whole paper? Be specific about
     scope — a partial replication is fine as long as it says so. -->

## Verdict

<!-- Fill in once results exist. This table is the point of the project. -->

| Result | Original | Replicated | Match |
| --- | --- | --- | --- |
| Table 2, col. 3 coefficient | — | — | — |

**Summary:** _pending_

## Data

Source: <!-- where the raw data comes from -->
See [`data/raw/README.md`](data/raw/README.md) for retrieval instructions.
Raw data is not committed — see [../../docs/DATA.md](../../docs/DATA.md).

## Reproducing

```bash
uv sync
make all
```

Runtime: ~{{RUNTIME}} on {{HARDWARE}}.

Individual stages:

```bash
make data      # 01_download + 02_clean
make analysis  # 03_analyze  → output/tables/
make figures   # 04_figures  → output/figures/
```

## Notes and deviations

<!-- Every judgment call you had to make that the paper didn't specify:
     ambiguous sample restrictions, software version differences, undocumented
     data cleaning. This section is usually the most valuable part of a
     replication. -->
