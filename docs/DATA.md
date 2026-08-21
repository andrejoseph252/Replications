# Data policy

**No raw or intermediate data is ever committed to this repository.**
`data/raw/`, `data/interim/`, and `data/processed/` are gitignored in every
project. Git is bad at large binaries, replication data is often
redistribution-restricted, and a repo that stays small stays clonable.

## What that means in practice

Every project must contain a `data/raw/README.md` that makes the raw data
recoverable by someone who only has the repo. At minimum:

- the source (journal replication package, ICPSR, FRED, a specific URL)
- the exact file names expected in `data/raw/`
- any access requirements (login, DUA, request form)
- retrieval date and version/vintage, since sources revise silently
- a checksum for each file, so you can tell if the source changed under you

Generate checksums with:

```bash
shasum -a 256 data/raw/* > data/raw/CHECKSUMS.txt
```

Prefer scripting the download in `src/01_download.py` when the source allows
it — a script beats prose instructions every time.

## Derived data

`data/interim/` and `data/processed/` are treated as disposable: anything in
them must be reproducible by rerunning the pipeline from `data/raw/`. Never
hand-edit a processed file.

## Exceptions

If a project genuinely needs a data file committed — a small hand-coded
crosswalk, a digitized table from the paper — keep it under a few hundred KB,
put it in `data/raw/` with a matching `!` un-ignore rule in `.gitignore`, and
say why in the project README.

For anything larger that must be versioned, enable Git LFS (see the commented
block in `.gitattributes`) rather than committing the file directly.
