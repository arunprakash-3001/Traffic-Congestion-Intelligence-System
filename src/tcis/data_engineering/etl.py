from __future__ import annotations

from pathlib import Path

import pandas as pd

from tcis.advanced.scoring import compute_congestion_score, label_severity
from tcis.config import load_config, resolve_path


REQUIRED_COLUMNS = [
    "timestamp",
    "location_id",
    "location_name",
    "latitude",
    "longitude",
    "traffic_volume",
    "avg_speed_kmph",
    "road_capacity",
    "accident_count",
    "weather_condition",
]


def load_raw_data(raw_path: Path) -> pd.DataFrame:
    if not raw_path.exists():
        raise FileNotFoundError(f"Raw data not found: {raw_path}")
    return pd.read_csv(raw_path)


def clean_traffic_data(data: pd.DataFrame) -> pd.DataFrame:
    missing = [column for column in REQUIRED_COLUMNS if column not in data.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    cleaned = data[REQUIRED_COLUMNS].copy()
    cleaned["timestamp"] = pd.to_datetime(cleaned["timestamp"], errors="coerce")
    cleaned = cleaned.dropna(subset=["timestamp", "location_id", "location_name"])

    numeric_columns = ["latitude", "longitude", "traffic_volume", "avg_speed_kmph", "road_capacity", "accident_count"]
    for column in numeric_columns:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")

    cleaned["traffic_volume"] = cleaned["traffic_volume"].fillna(cleaned["traffic_volume"].median()).clip(lower=0)
    cleaned["avg_speed_kmph"] = cleaned["avg_speed_kmph"].fillna(cleaned["avg_speed_kmph"].median()).clip(lower=0)
    cleaned["road_capacity"] = cleaned["road_capacity"].fillna(cleaned["road_capacity"].median()).clip(lower=1)
    cleaned["accident_count"] = cleaned["accident_count"].fillna(0).clip(lower=0)
    cleaned["weather_condition"] = cleaned["weather_condition"].fillna("Unknown").str.title().str.strip()

    cleaned = cleaned.drop_duplicates(subset=["timestamp", "location_id"])
    cleaned["date"] = cleaned["timestamp"].dt.date
    cleaned["hour"] = cleaned["timestamp"].dt.hour
    cleaned["day_of_week"] = cleaned["timestamp"].dt.day_name()
    cleaned["is_weekend"] = cleaned["timestamp"].dt.dayofweek >= 5
    cleaned["volume_capacity_ratio"] = (cleaned["traffic_volume"] / cleaned["road_capacity"]).round(4)
    cleaned["congestion_score"] = compute_congestion_score(cleaned)
    cleaned["severity_label"] = cleaned["congestion_score"].apply(label_severity)
    return cleaned.sort_values(["timestamp", "location_id"]).reset_index(drop=True)


def run_etl(raw_path: Path | None = None, output_path: Path | None = None) -> Path:
    config = load_config()
    raw = raw_path or resolve_path(config["paths"]["raw_data"])
    output = output_path or resolve_path(config["paths"]["processed_data"])
    output.parent.mkdir(parents=True, exist_ok=True)

    cleaned = clean_traffic_data(load_raw_data(raw))
    cleaned.to_csv(output, index=False)
    return output


if __name__ == "__main__":
    path = run_etl()
    print(f"Processed traffic data written to: {path}")

