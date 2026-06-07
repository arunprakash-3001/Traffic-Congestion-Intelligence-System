from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from tcis.advanced.alerts import generate_alerts
from tcis.advanced.route_recommendation import recommend_low_congestion_routes
from tcis.config import load_config, resolve_path


@st.cache_data
def load_data() -> pd.DataFrame:
    config = load_config()
    data = pd.read_csv(resolve_path(config["paths"]["processed_data"]), parse_dates=["timestamp"])
    return data


st.set_page_config(page_title="Traffic Congestion Intelligence System", layout="wide")
st.title("Traffic Congestion Intelligence System")

data = load_data()

locations = st.sidebar.multiselect("Locations", sorted(data["location_name"].unique()), default=sorted(data["location_name"].unique()))
severity = st.sidebar.multiselect("Severity", sorted(data["severity_label"].unique()), default=sorted(data["severity_label"].unique()))
filtered = data[data["location_name"].isin(locations) & data["severity_label"].isin(severity)]

kpi_1, kpi_2, kpi_3, kpi_4 = st.columns(4)
kpi_1.metric("Records", f"{len(filtered):,}")
kpi_2.metric("Avg Congestion", f"{filtered['congestion_score'].mean():.1f}")
kpi_3.metric("Avg Speed", f"{filtered['avg_speed_kmph'].mean():.1f} km/h")
kpi_4.metric("Accidents", f"{int(filtered['accident_count'].sum()):,}")

tab_overview, tab_hotspots, tab_peak, tab_prediction, tab_advanced = st.tabs(
    ["Overview", "Hotspots", "Peak Hours", "Prediction", "Advanced"]
)

with tab_overview:
    hourly = filtered.groupby("hour", as_index=False).agg(avg_congestion=("congestion_score", "mean"), volume=("traffic_volume", "sum"))
    st.plotly_chart(px.line(hourly, x="hour", y=["avg_congestion", "volume"], markers=True), use_container_width=True)
    st.plotly_chart(
        px.scatter_mapbox(
            filtered,
            lat="latitude",
            lon="longitude",
            color="congestion_score",
            size="traffic_volume",
            hover_name="location_name",
            zoom=10,
            height=450,
        ).update_layout(mapbox_style="open-street-map"),
        use_container_width=True,
    )

with tab_hotspots:
    hotspots = filtered.groupby("location_name", as_index=False).agg(avg_congestion=("congestion_score", "mean"))
    st.plotly_chart(px.bar(hotspots.sort_values("avg_congestion", ascending=False), x="location_name", y="avg_congestion"), use_container_width=True)

with tab_peak:
    heatmap = filtered.pivot_table(index="day_of_week", columns="hour", values="congestion_score", aggfunc="mean")
    st.plotly_chart(px.imshow(heatmap, aspect="auto", labels=dict(color="Congestion")), use_container_width=True)

with tab_prediction:
    st.write("Run `python -m tcis.ml.train` to train and save the best model. Prediction serving can be connected with `tcis.ml.predict`.")
    st.dataframe(filtered[["timestamp", "location_name", "traffic_volume", "congestion_score", "severity_label"]])

with tab_advanced:
    st.subheader("Traffic Alerts")
    st.dataframe(generate_alerts(filtered))
    st.subheader("Recommended Low-Congestion Routes")
    st.dataframe(recommend_low_congestion_routes(filtered))

