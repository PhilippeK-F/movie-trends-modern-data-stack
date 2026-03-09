from __future__ import annotations

import os
from pathlib import Path

import pandas as pd
import psycopg


def conninfo() -> str:
    return (
        f"host={os.getenv('WAREHOUSE_HOST')} "
        f"port={os.getenv('WAREHOUSE_PORT')} "
        f"dbname={os.getenv('WAREHOUSE_DB')} "
        f"user={os.getenv('WAREHOUSE_USER')} "
        f"password={os.getenv('WAREHOUSE_PASSWORD')}"
    )


def parquet_to_csv(parquet_path: Path, csv_out: Path) -> list[str]:
    df = pd.read_parquet(parquet_path)

    int_cols = ["movie_id", "release_year", "vote_count", "runtime", "revenue", "budget"]
    for c in int_cols:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce").astype("Int64")

    float_cols = ["popularity", "vote_average"]
    for c in float_cols:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")

    df = df.where(pd.notnull(df), None)

    csv_out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(csv_out, index=False)
    return list(df.columns)


def copy_csv(csv_path: Path, table: str, columns: list[str]) -> None:
    sql = f"COPY {table} ({', '.join(columns)}) FROM STDIN WITH (FORMAT csv, HEADER true)"
    with psycopg.connect(conninfo()) as conn:
        with conn.cursor() as cur:
            with cur.copy(sql) as cp:
                with csv_path.open("r", encoding="utf-8") as f:
                    for line in f:
                        cp.write(line)