from __future__ import annotations

from pathlib import Path

import joblib
import pandas as pd

from tcis.config import load_config, resolve_path
from tcis.ml.features import build_feature_matrix


def predict_from_processed(data_path: Path | None = None, model_path: Path | None = None) -> pd.DataFrame:
    config = load_config()
    data = pd.read_csv(data_path or resolve_path(config["paths"]["processed_data"]))
    artifact = joblib.load(model_path or resolve_path(config["paths"]["model_artifact"]))
    x, _ = build_feature_matrix(data, target=artifact["target"])
    x = x.reindex(columns=artifact["features"], fill_value=0)
    predictions = artifact["model"].predict(x)

    output = data[["timestamp", "location_id", "location_name"]].copy()
    output["model_name"] = artifact["model_name"]
    output["prediction_type"] = artifact["target"]
    output["predicted_value"] = predictions
    return output

