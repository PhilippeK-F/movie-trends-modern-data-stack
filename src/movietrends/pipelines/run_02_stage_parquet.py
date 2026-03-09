from __future__ import annotations

import json
import os
from pathlib import Path

import pandas as pd


def main() -> None:
    data_dir = Path(os.getenv("DATA_DIR", "/opt/airflow/data"))
    raw_dir = data_dir / "raw"
    raw_files = sorted(raw_dir.glob("tmdb_movies_*.ndjson"))

    if not raw_files:
        raise FileNotFoundError(f"No raw ndjson found in {raw_dir.resolve()}. Run step 1.")

    non_empty = [p for p in raw_files if p.stat().st_size > 0]
    if not non_empty:
        raise FileNotFoundError(f"Only empty ndjson files in {raw_dir.resolve()}. Run step 1 again.")

    raw_path = non_empty[-1]
    print(f"Reading raw: {raw_path} (size={raw_path.stat().st_size} bytes)")

    rows: list[dict] = []
    bad_lines = 0
    total_lines = 0

    with raw_path.open("r", encoding="utf-8") as f:
        for line in f:
            total_lines += 1
            line = line.strip()
            if not line:
                continue

            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                bad_lines += 1
                continue

            genres = obj.get("genres") or []
            genre_names = [
                g.get("name") for g in genres if isinstance(g, dict) and g.get("name")
            ]

            release_date = obj.get("release_date") or None
            year = release_date[:4] if release_date and len(release_date) >= 4 else None

            rows.append(
                {
                    "movie_id": obj.get("id"),
                    "title": obj.get("title"),
                    "release_date": release_date,
                    "release_year": year,
                    "original_language": obj.get("original_language"),
                    "popularity": obj.get("popularity"),
                    "vote_average": obj.get("vote_average"),
                    "vote_count": obj.get("vote_count"),
                    "runtime": obj.get("runtime"),
                    "revenue": obj.get("revenue"),
                    "budget": obj.get("budget"),
                    "genres": ",".join(genre_names) if genre_names else None,
                }
            )

    print(f"Raw lines read: {total_lines}, parsed rows: {len(rows)}, bad JSON lines: {bad_lines}")

    df = pd.DataFrame(rows)

    if df.empty:
        raise RuntimeError(f"Staging dataframe is empty. Check raw file content: {raw_path}")

    df["movie_id"] = pd.to_numeric(df["movie_id"], errors="coerce").astype("Int64")
    df = df.dropna(subset=["movie_id"])

    df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce").astype("Int64")

    for c in ["popularity", "vote_average"]:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")

    for c in ["vote_count", "runtime", "revenue", "budget"]:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce").astype("Int64")

    before = len(df)
    df = df.drop_duplicates(subset=["movie_id"], keep="last")
    after = len(df)
    if after != before:
        print(f"Dedup movie_id: {before} -> {after}")

    out_dir = data_dir / "staging"
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / "movies.parquet"
    df.to_parquet(out_path, index=False)

    print(f"Wrote staging: {out_path} (rows={len(df):,})")


if __name__ == "__main__":
    main()
