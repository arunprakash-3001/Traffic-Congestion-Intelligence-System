# Project Roadmap

## Phase 1 - Planning

- Define architecture, database schema, folder layout, data flow, and technology stack.

## Phase 2 - Data Collection

- Collect public CSV/API traffic data.
- Store raw records.
- Track ingestion timestamps in `ingestion_runs`.
- Handle missing values during validation and ETL.

## Phase 3 - Data Engineering

- Clean missing values.
- Remove duplicates.
- Standardize timestamps and categorical values.
- Generate congestion, time, and incident features.

## Phase 4 - Exploratory Data Analysis

- Peak and least congested hours.
- Most congested locations.
- Daily and weekly trends.
- Heatmap-ready latitude/longitude outputs.

## Phase 5 - Database Design

- Create MySQL schema.
- Add indexes for timestamp, location, and prediction queries.
- Provide analyst-facing SQL examples.

## Phase 6 - Machine Learning

- Train Linear Regression, Random Forest, and XGBoost when available.
- Evaluate MAE, RMSE, and R2.
- Save best model artifact.

## Phase 7 - Dashboard

- Provide Streamlit dashboard.
- Include Power BI build specification for portfolio screenshots.

## Phase 8 - Advanced Features

- Congestion severity scoring.
- Accident-prone area detection.
- Route recommendation.
- Alert generation.

## Phase 9 - Deployment

- Local setup, database setup, tests, and dashboard commands documented.

## Phase 10 - Resume Content

- ATS-friendly bullets for Data Analyst, Data Engineer, and ML roles.
