from __future__ import annotations

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from tcis.config import load_config, resolve_path
from tcis.ml.features import build_feature_matrix

try:
    from xgboost import XGBRegressor
except ImportError:  # pragma: no cover - optional dependency
    XGBRegressor = None


def candidate_models(random_state: int) -> dict[str, object]:
    models: dict[str, object] = {
        "Linear Regression": Pipeline([("scaler", StandardScaler()), ("model", LinearRegression())]),
        "Random Forest": RandomForestRegressor(n_estimators=150, random_state=random_state, min_samples_leaf=2),
    }
    if XGBRegressor is not None:
        models["XGBoost"] = XGBRegressor(
            n_estimators=100,
            max_depth=3,
            learning_rate=0.08,
            objective="reg:squarederror",
            random_state=random_state,
        )
    return models


def evaluate_model(name: str, model: object, x_train, x_test, y_train, y_test) -> dict:
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    return {
        "model_name": name,
        "mae": float(mean_absolute_error(y_test, predictions)),
        "rmse": float(np.sqrt(mean_squared_error(y_test, predictions))),
        "r2": float(r2_score(y_test, predictions)),
        "model": model,
    }


def train_best_model(target: str = "congestion_score") -> dict:
    config = load_config()
    data = pd.read_csv(resolve_path(config["paths"]["processed_data"]))
    x, y = build_feature_matrix(data, target=target)
    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=config["ml"]["test_size"],
        random_state=config["ml"]["random_state"],
    )

    results = [
        evaluate_model(name, model, x_train, x_test, y_train, y_test)
        for name, model in candidate_models(config["ml"]["random_state"]).items()
    ]
    best = min(results, key=lambda item: item["rmse"])

    artifact = {
        "model": best["model"],
        "model_name": best["model_name"],
        "target": target,
        "features": list(x.columns),
        "metrics": {key: best[key] for key in ["mae", "rmse", "r2"]},
    }
    model_path = resolve_path(config["paths"]["model_artifact"])
    model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(artifact, model_path)

    metrics_path = model_path.with_suffix(".metrics.json")
    metrics_path.write_text(pd.DataFrame(results).drop(columns=["model"]).to_json(indent=2), encoding="utf-8")
    return artifact


if __name__ == "__main__":
    best_artifact = train_best_model()
    print(f"Best model: {best_artifact['model_name']} with metrics {best_artifact['metrics']}")

