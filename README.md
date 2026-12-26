# AI data quality pipeline

Check timestamp order and numeric values before using chronological records. The validator reports missing intervals without filling them.

```text
records → validate timestamps and values → report missing intervals
```

Requires Python 3.10+. From the repository root:

```sh
python -m pip install .
python examples/demo.py
python -m unittest discover -s tests
```

The example has readings at 00:00 and 03:00 UTC. With an hourly cadence, `assess(rows, cadence)` returns a tuple for the gap: the two bounding timestamps and a count of two missing slots. The first timestamp anchors the grid; the checker does not infer gaps before the first or after the last record.

Naive and nonzero-offset timestamps, duplicate or out-of-order rows, off-grid intervals, and nonfinite or nonnumeric measurements are rejected. These checks establish record consistency, not measurement accuracy. For the timestamp conventions, see [Python's aware and naive datetime objects](https://docs.python.org/3/library/datetime.html#aware-and-naive-objects).
