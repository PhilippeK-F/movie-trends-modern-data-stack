from __future__ import annotations

import os
from pathlib import Path

from movietrends.load.postgres_copy_loader import copy_csv, parquet_to_csv


def main() -> None:
    data_dir = Path(os.getenv("DATA_DIR", "/opt/airflow/data"))
    parquet_path = data_dir / "staging" / "movies.parquet"

    if not parquet_path.exists():
        raise FileNotFoundError(f"Missing staging parquet: {parquet_path}")

    csv_path = data_dir / "staging" / "movies.csv"
    cols = parquet_to_csv(parquet_path, csv_path)

    copy_csv(csv_path, table="bronze_movies", columns=cols)
    print("Loaded: bronze_movies")


if __name__ == "__main__":
    main()