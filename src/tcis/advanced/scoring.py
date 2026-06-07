from __future__ import annotations

import numpy as np
import pandas as pd


def compute_congestion_score(data: pd.DataFrame) -> pd.Series:
    """Return a 0-100 congestion score using volume, capacity, speed, and accident pressure."""
    volume_pressure = data["traffic_volume"] / data["road_capacity"].replace(0, np.nan)
    speed_pressure = 1 - (data["avg_speed_kmph"] / 60).clip(upper=1)
    accident_pressure = (data["accident_count"] / 5).clip(upper=1)
    score = (0.55 * volume_pressure + 0.35 * speed_pressure + 0.10 * accident_pressure) * 100
    return score.fillna(0).clip(0, 100).round(2)


def label_severity(score: float) -> str:
    if score >= 80:
        return "Severe"
    if score >= 60:
        return "High"
    if score >= 35:
        return "Moderate"
    return "Low"


def detect_accident_prone_locations(data: pd.DataFrame, min_accidents: int = 3) -> pd.DataFrame:
    grouped = (
        data.groupby(["location_id", "location_name"], as_index=False)
        .agg(total_accidents=("accident_count", "sum"), avg_congestion=("congestion_score", "mean"))
        .query("total_accidents >= @min_accidents")
        .sort_values(["total_accidents", "avg_congestion"], ascending=False)
    )
    return grouped

