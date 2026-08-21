# Data

Not committed. `uv run python src/01_data.py` downloads everything into this
folder from Rajeev Dehejia's archive at NBER:
<https://users.nber.org/~rdehejia/nswdata2.html>

| File | Rows | What it is |
| --- | --- | --- |
| `nswre74_treated.txt` | 185 | NSW experimental treated, Dehejia–Wahba subsample |
| `nswre74_control.txt` | 260 | NSW experimental control, same subsample |
| `psid_controls.txt` | 2,490 | PSID-1 non-experimental comparison group |
| `cps_controls.txt` | 15,992 | CPS-1 non-experimental comparison group |

The DW subsample is the 445 of LaLonde's 722 NSW observations for whom 1974
earnings are observed — the restriction that makes the paper's pre-treatment
matching possible.

All files are headerless, space-delimited, columns in this order:

```
treat age education black hispanic married nodegree re74 re75 re78
```

Earnings (`re74`, `re75`, `re78`) are in nominal dollars for those years.
