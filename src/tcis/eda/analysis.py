from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px

from tcis.config import load_config, resolve_path


def load_processed_data(path: Path | None = None) -> pd.DataFrame:
    config = load_config()
    processed_path = path or resolve_path(config["paths"]["processed_data"])
    data = pd.read_csv(processed_path, parse_dates=["timestamp"])
    return data


def build_eda_summary(data: pd.DataFrame) -> dict:
    peak_hours = data.groupby("hour")["congestion_score"].mean().sort_values(ascending=False)
    location_scores = data.groupby("location_name")["congestion_score"].mean().sort_values(ascending=False)
    return {
        "peak_traffic_hour": int(peak_hours.index[0]),
        "least_congested_hour": int(peak_hours.index[-1]),
        "most_congested_location": location_scores.index[0],
        "daily_trends": data.groupby("date")["traffic_volume"].sum().to_dict(),
        "weekly_trends": data.groupby("day_of_week")["traffic_volume"].sum().to_dict(),
    }


def create_visualizations(data: pd.DataFrame, output_dir: Path | None = None) -> None:
    output = output_dir or resolve_path("reports")
    output.mkdir(parents=True, exist_ok=True)

    hourly = data.groupby("hour", as_index=False).agg(avg_congestion=("congestion_score", "mean"))
    plt.figure(figsize=(10, 5))
    plt.plot(hourly["hour"], hourly["avg_congestion"], marker="o")
    plt.title("Average Congestion by Hour")
    plt.xlabel("Hour")
    plt.ylabel("Congestion Score")
    plt.tight_layout()
    plt.savefig(output / "avg_congestion_by_hour.png")
    plt.close()

    hotspot_map = px.scatter_mapbox(
        data,
        lat="latitude",
        lon="longitude",
        color="congestion_score",
        size="traffic_volume",
        hover_name="location_name",
        zoom=10,
        height=500,
        title="Traffic Congestion Heatmap",
    )
    hotspot_map.update_layout(mapbox_style="open-street-map")
    hotspot_map.write_html(output / "traffic_heatmap.html")


def run_eda() -> Path:
    config = load_config()
    data = load_processed_data()
    summary = build_eda_summary(data)
    summary_path = resolve_path(config["paths"]["eda_summary"])
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    create_visualizations(data)
    return summary_path


if __name__ == "__main__":
    path = run_eda()
    print(f"EDA summary written to: {path}")

