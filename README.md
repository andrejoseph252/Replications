# Replications

Replications of empirical papers, mostly economics. One folder per paper,
each self-contained and runnable end to end.

| Replication | Paper | Status |
| --- | --- | --- |
| [1999-dehejia-wahba](1999-dehejia-wahba/) | Dehejia & Wahba (1999), *JASA* — propensity score matching on the LaLonde NSW data | 🔵 partial |

## Conventions

- Folders are named `<paper-year>-<authors>`.
- Each project has its own `pyproject.toml` and lockfile, so old projects
  never constrain new ones. Run one with `uv sync && uv run python src/...`.
- **No data in git.** Every project's `data/README.md` documents where its
  data comes from; the download is scripted wherever the source allows.
- Results in `output/` are committed, so they're readable on GitHub without
  running anything.
- Each project README ends with a table comparing the paper's published
  numbers against the replicated ones.

Code is MIT licensed. Data and papers keep their original licenses.
