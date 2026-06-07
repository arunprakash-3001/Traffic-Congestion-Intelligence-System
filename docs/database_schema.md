# Phase 5 - Database Design

The MySQL schema is implemented in `sql/schema.sql`.

## Tables

- `locations(location_id, location_name, latitude, longitude, created_at)`
- `traffic_records(record_id, location_id, observed_at, traffic_volume, avg_speed_kmph, road_capacity, accident_count, weather_condition, created_at)`
- `congestion_scores(score_id, record_id, congestion_score, severity_label, calculated_at)`
- `prediction_results(prediction_id, location_id, predicted_for, model_name, prediction_type, predicted_value, created_at)`
- `ingestion_runs(run_id, source_name, started_at, completed_at, records_loaded, status, raw_path)`

## Index Strategy

- `traffic_records(location_id, observed_at)` accelerates dashboard filters and trend queries.
- `traffic_records(observed_at)` supports daily/hourly aggregations.
- `prediction_results(location_id, predicted_for)` supports forecast lookups.
- `congestion_scores(severity_label)` supports hotspot reporting.
