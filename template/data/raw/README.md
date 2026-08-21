# Raw data

Not committed to git. Recover it as follows.

## Sources

| File | Source | Access | Retrieved |
| --- | --- | --- | --- |
| `example.csv` | <url> | public / login / DUA | YYYY-MM-DD |

## Steps

1. <!-- exact steps, or "run `make data`, which scripts this" -->

## Verifying

```bash
make check   # compares against CHECKSUMS.txt
```

If a checksum fails, the upstream source revised the data. Note the new
vintage in the project README before proceeding — results may legitimately
differ from the paper because of it.
