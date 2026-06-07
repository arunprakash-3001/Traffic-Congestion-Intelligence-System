# Traffic Congestion Intelligence System

End-to-end traffic analytics platform for congestion analysis, hotspot detection, forecasting, and operational alerts.

## Target Users

- City traffic authorities
- Transportation planners
- Data analysts
- Researchers

## Architecture

```mermaid
flowchart LR
    A["Public CSV / Traffic API / Sample Generator"] --> B["Raw Data Zone"]
    B --> C["Python ETL: pandas validation, cleaning, dedupe"]
    C --> D["Processed Data Zone"]
    D --> E["MySQL Warehouse"]
    D --> F["EDA and Plotly/Matplotlib Reports"]
    D --> G["ML Training: Linear Regression, Random Forest, XGBoost"]
    G --> H["Saved Best Model"]
    E --> I["Streamlit / Power BI Dashboard"]
    H --> I
    D --> J["Advanced Features: severity, alerts, routes"]
```

## Technology Stack

- **Python + pandas**: reliable ETL, feature engineering, and analytics.
- **MySQL**: relational storage for traffic records, locations, congestion scores, and predictions.
- **SQLAlchemy + PyMySQL**: reusable database integration.
- **scikit-learn**: baseline and production-friendly ML models.
- **XGBoost**: high-performing nonlinear forecasting option, enabled when installed.
- **Plotly + Matplotlib**: interactive and static traffic analytics.
- **Streamlit**: optional local dashboard for portfolio demonstration.
- **pytest**: fast tests for ETL and scoring logic.

## Folder Structure

```text
Traffic-Congestion-Intelligence-System/
  config/                 Runtime configuration
  data/
    raw/                  Collected source data
    processed/            Clean ETL outputs
    sample/               Portfolio sample datasets
  docs/                   Architecture, roadmap, resume content
  models/                 Trained model artifacts
  sql/                    MySQL schema and queries
  src/tcis/               Reusable Python package
  tests/                  Unit tests
```

## Quick Start

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m tcis.data_collection.generate_sample_data
python -m tcis.data_engineering.etl
python -m tcis.eda.analysis
python -m tcis.ml.train
streamlit run src/tcis/dashboard/app.py
```

If running from source without installing the package, use:

```powershell
$env:PYTHONPATH="src"
```

## MySQL Setup

If the `mysql` command is available:

```powershell
mysql -u root -p -e "CREATE DATABASE traffic_intelligence;"
mysql -u root -p traffic_intelligence < sql/schema.sql
```

If Windows says `mysql` is not recognized, use the Python initializer instead:

```powershell
$env:MYSQL_PASSWORD="1234"
python -m tcis.db.init_mysql
```

Optional load:

```powershell
$env:DATABASE_URL="mysql+pymysql://root:password@localhost:3306/traffic_intelligence"
python -m tcis.db.load_mysql
```

## Data Sources

The repo includes a realistic sample dataset in `data/sample/traffic_sample.csv`. For public data, set `PUBLIC_TRAFFIC_CSV_URL` and run:

```powershell
python -m tcis.data_collection.public_csv_collector
```

Expected columns can be mapped in `config/config.yaml`.

## Testing

```powershell
$env:PYTHONPATH="src"
pytest
```

## Deliverables

- Source code for ingestion, ETL, EDA, ML, dashboard, and advanced features
- MySQL schema and sample SQL queries
- Streamlit dashboard
- ML model training pipeline and saved best model
- Architecture and roadmap documentation
- Resume-ready project bullets
