from __future__ import annotations

import os
from pathlib import Path

import pandas as pd

from tcis.config import load_config, resolve_path


def collect_public_csv(output_path: Path | None = None) -> Path:
    """Collect a public traffic CSV defined by PUBLIC_TRAFFIC_CSV_URL."""
    config = load_config()
    url_env = config["collector"]["public_csv_url_env"]
    url = os.getenv(url_env)
    if not url:
        raise ValueError(f"Set {url_env} to a public traffic CSV URL before running collector.")

    raw_path = output_path or resolve_path(config["paths"]["raw_data"])
    raw_path.parent.mkdir(parents=True, exist_ok=True)

    data = pd.read_csv(url)
    mapping = config["collector"]["column_mapping"]
    available_mapping = {source: target for source, target in mapping.items() if source in data.columns}
    data = data.rename(columns=available_mapping)
    data["ingested_at"] = pd.Timestamp.utcnow()
    data.to_csv(raw_path, index=False)
    return raw_path


if __name__ == "__main__":
    path = collect_public_csv()
    print(f"Collected public CSV data: {path}")

