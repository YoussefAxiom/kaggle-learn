# Pandas

Selecting columns and rows, counting missing values before deciding what to do with them, group-by with named aggregations, pivot tables, and derived columns.

The notebook builds its own 60-row order table from a fixed seed, so it needs no download and produces the same numbers everywhere.

```bash
jupyter nbconvert --to notebook --execute --inplace pandas/notebook.ipynb
```

What it taught me: a derived column does not update when its inputs change. The notebook blanks five `unit_price` values after computing `total`, and the check shows `total` stayed exactly as it was. That is the quiet bug pandas will let you ship.
