# Per-project structure

Every folder in `projects/` follows this layout, copied from `template/`.

```
projects/<year>-<first-author>-<short-title>/
├── README.md               paper details, how to run, replication verdict
├── pyproject.toml          project-local dependencies (uv)
├── Makefile                the pipeline: make data / analysis / figures / all
├── config/
│   └── config.yaml         parameters, sample restrictions, file paths
├── data/
│   ├── raw/                gitignored — README.md says where it comes from
│   ├── interim/            gitignored — intermediate steps
│   └── processed/          gitignored — analysis-ready datasets
├── src/
│   ├── 01_download.py      fetch raw data
│   ├── 02_clean.py         raw → processed
│   ├── 03_analyze.py       estimation, writes tables
│   └── 04_figures.py       plots
├── notebooks/              exploration only, never the source of truth
├── output/
│   ├── figures/            committed
│   ├── tables/             committed
│   └── logs/               gitignored
└── paper/
    └── notes.md            reading notes; the PDF itself stays gitignored
```

## Naming

`<year>-<first-author-lastname>-<short-title>`, all lowercase, hyphenated:

- `2001-acemoglu-colonial-origins`
- `2016-chetty-land-of-opportunity`
- `2017-vaswani-attention`

Year is the paper's publication year, not the replication's. This sorts
chronologically by literature, which is how you actually look for things.

## Rules that matter

**`notebooks/` is not the pipeline.** Notebooks are for exploring. Once a
result is real, it moves into a numbered `src/` script that the Makefile runs.
If `make all` on a clean checkout doesn't produce everything in `output/`, the
replication isn't done.

**Scripts are ordered and idempotent.** Each numbered script reads from a known
place and writes to a known place; rerunning it is always safe.

**No absolute paths.** Use `replkit.paths` (see `shared/replkit/`) so paths
resolve relative to the project root regardless of where you launched from.

**Config, not constants.** Sample windows, cluster variables, seeds, and
specification switches go in `config/config.yaml`, not scattered through
scripts.

## Using R or Stata instead

The layout is language-agnostic — keep the same directories and the same
Makefile targets, and swap the contents of `src/`:

- **R**: `01_download.R` … `04_figures.R`, with `renv.lock` in place of
  `pyproject.toml`. Initialize with `renv::init()`.
- **Stata**: `01_download.do` … `04_figures.do`, plus a `_setup.do` that sets
  the working directory and version. Note the Stata version in the README,
  since it is the closest thing to a lockfile you get.

Mixed-language projects are fine; the Makefile is the thing that ties them
together.
