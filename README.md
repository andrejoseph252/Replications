# Replications

Independent replications of empirical papers — mostly economics, some machine
learning. Each replication lives in its own folder under [`projects/`](projects/),
is self-contained, and can be run end to end from a single command.

## Index

| Project | Paper | Field | Language | Status |
| --- | --- | --- | --- | --- |
| _(none yet)_ | | | | |

Status legend: 🟢 replicated · 🟡 in progress · 🔵 partial · 🔴 failed to replicate

## Repository layout

```
projects/          one folder per replication (the actual work)
template/          copy-me skeleton for starting a new replication
shared/replkit/    small Python helpers used across projects
scripts/           repo tooling (new_replication.sh)
docs/              conventions: data policy, project structure
```

## Starting a new replication

```bash
./scripts/new_replication.sh 2001-acemoglu-colonial-origins
```

This copies `template/` into `projects/<name>/` and leaves a filled-in
`README.md` stub for you. Then:

```bash
cd projects/2001-acemoglu-colonial-origins
uv sync          # create the project-local environment
make all         # download → clean → analyze → figures
```

## Conventions

- **Every project is independent.** Its own environment, its own dependency
  pins. No shared lockfile, so a 2019 project with old pandas never blocks a
  new one.
- **No data in git.** `data/` is gitignored everywhere; each project's
  `data/raw/README.md` documents exactly where its data comes from and how to
  fetch it. See [docs/DATA.md](docs/DATA.md).
- **Committed output is the evidence.** Tables and figures in `output/` are
  committed so the replication's results are visible on GitHub without
  running anything.
- **Numbered pipeline scripts.** `src/01_download` → `02_clean` →
  `03_analyze` → `04_figures`, orchestrated by the project `Makefile`.
- **Every project README reports the verdict** — a side-by-side of the
  original paper's headline numbers against the replicated ones.

See [docs/STRUCTURE.md](docs/STRUCTURE.md) for the full per-project layout.

## License

Code is MIT licensed (see [LICENSE](LICENSE)). Replicated data and source
papers retain the licenses of their original authors.
