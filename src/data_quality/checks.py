"""Validate sampled records without changing or filling them."""

from datetime import datetime, timedelta
import math


def assess(rows, cadence: timedelta):
    """Return (previous timestamp, next timestamp, missing slots) for each gap."""
    if not isinstance(cadence, timedelta) or cadence <= timedelta(0):
        raise ValueError("cadence must be a positive timedelta")
    previous = None
    gaps = []
    for index, (stamp, value) in enumerate(rows):
        if not isinstance(stamp, datetime) or stamp.tzinfo is None or stamp.utcoffset() != timedelta(0):
            raise ValueError(f"row {index}: expected timezone-aware UTC")
        if (isinstance(value, bool) or not isinstance(value, (int, float))
                or isinstance(value, float) and not math.isfinite(value)):
            raise ValueError(f"row {index}: value must be finite")
        if previous is not None:
            delta = stamp - previous
            if delta <= timedelta(0) or delta % cadence:
                raise ValueError(f"row {index}: unordered or off-grid timestamp")
            if delta > cadence:
                gaps.append((previous, stamp, delta // cadence - 1))
        previous = stamp
    return gaps
