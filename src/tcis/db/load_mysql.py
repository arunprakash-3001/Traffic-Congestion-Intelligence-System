from __future__ import annotations

import os

import pandas as pd
from sqlalchemy import create_engine, text

from tcis.config import load_config, resolve_path


def load_processed_to_mysql(database_url: str | None = None) -> None:
    """Load processed traffic data into the MySQL warehouse."""
    config = load_config()
    url = database_url or os.getenv("DATABASE_URL")
    if not url:
        raise ValueError(
            "Set DATABASE_URL before loading MySQL tables. "
            "Example: mysql+pymysql://root:password@localhost:3306/traffic_intelligence"
        )

    data = pd.read_csv(resolve_path(config["paths"]["processed_data"]), parse_dates=["timestamp"])
    engine = create_engine(url)

    with engine.begin() as connection:
        for _, row in data[["location_id", "location_name", "latitude", "longitude"]].drop_duplicates("location_id").iterrows():
            connection.execute(
                text(
                    """
                    INSERT INTO locations (location_id, location_name, latitude, longitude)
                    VALUES (:location_id, :location_name, :latitude, :longitude)
                    ON DUPLICATE KEY UPDATE
                        location_name = VALUES(location_name),
                        latitude = VALUES(latitude),
                        longitude = VALUES(longitude)
                    """
                ),
                row.to_dict(),
            )

        for _, row in data.iterrows():
            connection.execute(
                text(
                    """
                    INSERT INTO traffic_records (
                        location_id, observed_at, traffic_volume, avg_speed_kmph,
                        road_capacity, accident_count, weather_condition
                    )
                    VALUES (
                        :location_id, :observed_at, :traffic_volume, :avg_speed_kmph,
                        :road_capacity, :accident_count, :weather_condition
                    )
                    ON DUPLICATE KEY UPDATE
                        traffic_volume = VALUES(traffic_volume),
                        avg_speed_kmph = VALUES(avg_speed_kmph),
                        road_capacity = VALUES(road_capacity),
                        accident_count = VALUES(accident_count),
                        weather_condition = VALUES(weather_condition)
                    """
                ),
                {
                    "location_id": row["location_id"],
                    "observed_at": row["timestamp"].to_pydatetime(),
                    "traffic_volume": int(row["traffic_volume"]),
                    "avg_speed_kmph": float(row["avg_speed_kmph"]),
                    "road_capacity": int(row["road_capacity"]),
                    "accident_count": int(row["accident_count"]),
                    "weather_condition": row["weather_condition"],
                },
            )

            record_id = connection.execute(
                text(
                    """
                    SELECT record_id
                    FROM traffic_records
                    WHERE location_id = :location_id AND observed_at = :observed_at
                    """
                ),
                {"location_id": row["location_id"], "observed_at": row["timestamp"].to_pydatetime()},
            ).scalar_one()

            connection.execute(
                text(
                    """
                    INSERT INTO congestion_scores (record_id, congestion_score, severity_label)
                    VALUES (:record_id, :congestion_score, :severity_label)
                    ON DUPLICATE KEY UPDATE
                        congestion_score = VALUES(congestion_score),
                        severity_label = VALUES(severity_label)
                    """
                ),
                {
                    "record_id": record_id,
                    "congestion_score": float(row["congestion_score"]),
                    "severity_label": row["severity_label"],
                },
            )


if __name__ == "__main__":
    load_processed_to_mysql()
    print("Loaded processed traffic data into MySQL.")
