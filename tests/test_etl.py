import pandas as pd

from tcis.data_engineering.etl import clean_traffic_data


def test_clean_traffic_data_removes_duplicates_and_adds_features():
    raw = pd.DataFrame(
        [
            {
                "timestamp": "2026-01-01 08:00:00",
                "location_id": "L1",
                "location_name": "Test Junction",
                "latitude": 12.9,
                "longitude": 77.6,
                "traffic_volume": 1000,
                "avg_speed_kmph": 20,
                "road_capacity": 1500,
                "accident_count": 1,
                "weather_condition": "clear",
            },
            {
                "timestamp": "2026-01-01 08:00:00",
                "location_id": "L1",
                "location_name": "Test Junction",
                "latitude": 12.9,
                "longitude": 77.6,
                "traffic_volume": 1000,
                "avg_speed_kmph": 20,
                "road_capacity": 1500,
                "accident_count": 1,
                "weather_condition": "clear",
            },
        ]
    )
    cleaned = clean_traffic_data(raw)
    assert len(cleaned) == 1
    assert "congestion_score" in cleaned.columns
    assert cleaned.loc[0, "weather_condition"] == "Clear"

