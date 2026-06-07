from __future__ import annotations

import pandas as pd


def recommend_low_congestion_routes(data: pd.DataFrame, top_n: int = 3) -> pd.DataFrame:
    route_scores = (
        data.groupby(["location_id", "location_name"], as_index=False)
        .agg(avg_congestion=("congestion_score", "mean"), avg_speed=("avg_speed_kmph", "mean"))
        .sort_values(["avg_congestion", "avg_speed"], ascending=[True, False])
        .head(top_n)
    )
    route_scores["recommendation"] = "Preferred alternate route"
    return route_scores

