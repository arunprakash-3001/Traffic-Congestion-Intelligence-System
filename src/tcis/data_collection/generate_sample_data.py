from __future__ import annotations

from pathlib import Path

import pandas as pd

from tcis.config import load_config, resolve_path


def generate_sample_raw_data(output_path: Path | None = None) -> Path:
    """Copy the portfolio sample dataset into the raw zone."""
    config = load_config()
    sample_path = resolve_path(config["paths"]["sample_data"])
    raw_path = output_path or resolve_path(config["paths"]["raw_data"])
    raw_path.parent.mkdir(parents=True, exist_ok=True)

    data = pd.read_csv(sample_path)
    data["ingested_at"] = pd.Timestamp.utcnow()
    data.to_csv(raw_path, index=False)
    return raw_path


if __name__ == "__main__":
    path = generate_sample_raw_data()
    print(f"Generated raw sample data: {path}")

