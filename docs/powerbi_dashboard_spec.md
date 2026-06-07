# Power BI Dashboard Specification

Use `data/processed/traffic_processed.csv` as the primary import table.

## Pages

1. **Traffic Overview**
   - KPI cards: total records, average congestion score, average speed, total incidents.
   - Line chart: traffic volume by hour.
   - Map: locations colored by average congestion.

2. **Congestion Hotspots**
   - Bar chart: top congested locations.
   - Matrix: location by severity label.
   - Slicer: weather condition.

3. **Peak Hour Analysis**
   - Heatmap: weekday vs hour by congestion score.
   - Column chart: peak and least congested hours.

4. **Traffic Prediction**
   - Forecast table from `prediction_results`.
   - Line chart: actual vs predicted traffic volume.

## Recommended Measures

```DAX
Average Congestion = AVERAGE(traffic_processed[congestion_score])
Average Speed = AVERAGE(traffic_processed[avg_speed_kmph])
Total Incidents = SUM(traffic_processed[accident_count])
Traffic Volume = SUM(traffic_processed[traffic_volume])
```

