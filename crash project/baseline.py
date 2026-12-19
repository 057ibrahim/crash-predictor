"""Simple descriptive baseline for crash-game multiplier data."""

import pandas as pd


def summarize(values):
    series = pd.Series(values, dtype="float64").dropna()
    if series.empty:
        return {"count": 0}
    return {
        "count": int(series.count()),
        "mean": float(series.mean()),
        "median": float(series.median()),
        "minimum": float(series.min()),
        "maximum": float(series.max()),
    }
