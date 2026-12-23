# AI data quality pipeline

An independently written demonstration of timestamp and numeric checks for chronological records. It is not an extraction of XDTA production code.

```text
records → validate timestamps and values → report missing intervals
```

Requires Python 3.10+. Install with `python -m pip install .`, run `python examples/demo.py`, and test with `python -m unittest discover -s tests`.

The checker rejects naive/non-UTC timestamps, nonfinite values, duplicates and off-grid intervals. It reports missing slots without fabricating data. The synthetic example reports two missing hourly slots. Passing these checks does not establish the correctness of the measured values or instrument health.
