# Phase 1 - Project Architecture

## System Overview

The Traffic Congestion Intelligence System is organized as a lakehouse-style analytics project:

1. **Ingestion layer** collects public traffic CSV/API data and records update timestamps.
2. **Raw zone** stores immutable source snapshots.
3. **ETL layer** validates fields, fixes missing values, removes duplicates, standardizes timestamps, and computes congestion features.
4. **Processed zone** stores analytics-ready datasets.
5. **MySQL warehouse** stores normalized traffic records, locations, congestion scores, and prediction results.
6. **Analytics layer** generates peak-hour, weekly, hotspot, and heatmap insights.
7. **ML layer** trains congestion and volume models and persists the best model.
8. **Dashboard layer** exposes interactive filters, trends, hotspots, and future predictions.

## Folder Structure

```text
config/       YAML configuration for paths, collectors, and ML
data/raw/     source snapshots
data/sample/  portfolio sample data
data/processed/ cleaned datasets and summaries
docs/         architecture, roadmap, data flow, resume bullets
models/       trained model artifacts
sql/          MySQL DDL and reusable queries
src/tcis/     application package
tests/        unit tests
```

## Database Schema

Core entities:

- `locations`: one row per monitored road segment or junction.
- `traffic_records`: observed volume, speed, incidents, and weather per timestamp/location.
- `congestion_scores`: severity outputs derived from traffic records.
- `prediction_results`: forecast outputs with model metadata.
- `ingestion_runs`: data lineage and freshness tracking.

## Data Flow

See `docs/data_flow.mmd` for the Mermaid diagram.

## Roadmap

See `docs/roadmap.md`.
