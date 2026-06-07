from __future__ import annotations

import pandas as pd


def generate_alerts(data: pd.DataFrame, severe_threshold: float = 80) -> pd.DataFrame:
    alerts = data.loc[data["congestion_score"] >= severe_threshold].copy()
    if alerts.empty:
        return pd.DataFrame(columns=["timestamp", "location_id", "location_name", "alert_message"])

    alerts["alert_message"] = alerts.apply(
        lambda row: (
            f"Severe congestion at {row['location_name']} "
            f"({row['congestion_score']:.1f}/100). Consider diversion."
        ),
        axis=1,
    )
    return alerts[["timestamp", "location_id", "location_name", "alert_message"]]

