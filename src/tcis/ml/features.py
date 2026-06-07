from __future__ import annotations

import pandas as pd


FEATURE_COLUMNS = [
    "latitude",
    "longitude",
    "traffic_volume",
    "avg_speed_kmph",
    "road_capacity",
    "accident_count",
    "hour",
    "is_weekend",
    "volume_capacity_ratio",
]


def build_feature_matrix(data: pd.DataFrame, target: str) -> tuple[pd.DataFrame, pd.Series]:
    encoded = pd.get_dummies(data.copy(), columns=["weather_condition", "location_id"], drop_first=False)
    feature_columns = FEATURE_COLUMNS + [
        column for column in encoded.columns if column.startswith("weather_condition_") or column.startswith("location_id_")
    ]
    x = encoded[feature_columns].fillna(0)
    y = encoded[target]
    return x, y

