"""A small, dependency-free validator. Does not modify inputs."""

from datetime import datetime, timedelta
import math


def assess(rows, cadence: timedelta):
    """Check strict UTC ordering, missing slots and finite numeric values."""
    if cadence <= timedelta(0):
        raise ValueError("cadence must be positive")
    previous = None
    gaps = []
    for index, (stamp, value) in enumerate(rows):
        if not isinstance(stamp, datetime) or stamp.tzinfo is None or stamp.utcoffset() != timedelta(0):
            raise ValueError(f"row {index}: expected timezone-aware UTC")
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            raise ValueError(f"row {index}: value must be finite")
        if previous is not None:
            delta = stamp - previous
            if delta <= timedelta(0) or delta % cadence:
                raise ValueError(f"row {index}: unordered or off-grid timestamp")
            if delta > cadence:
                gaps.append((previous, stamp, int(delta // cadence) - 1))
        previous = stamp
    return gaps
