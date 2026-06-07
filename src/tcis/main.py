from __future__ import annotations

from tcis.data_collection.generate_sample_data import generate_sample_raw_data
from tcis.data_engineering.etl import run_etl
from tcis.eda.analysis import run_eda
from tcis.ml.train import train_best_model


def run_full_pipeline() -> None:
    raw_path = generate_sample_raw_data()
    processed_path = run_etl(raw_path=raw_path)
    summary_path = run_eda()
    model = train_best_model()
    print(f"Raw data: {raw_path}")
    print(f"Processed data: {processed_path}")
    print(f"EDA summary: {summary_path}")
    print(f"Best model: {model['model_name']} metrics={model['metrics']}")


if __name__ == "__main__":
    run_full_pipeline()

