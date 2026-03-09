from __future__ import annotations

import json
import os
from datetime import date
from pathlib import Path

from dotenv import load_dotenv

from movietrends.extract.tmdb_client import TmdbClient


def main() -> None:
    load_dotenv()

    api_key = os.getenv("TMDB_API_KEY")
    if not api_key:
        raise RuntimeError("TMDB_API_KEY missing")

    data_dir = Path(os.getenv("DATA_DIR", "data"))
    raw_dir = data_dir / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    client = TmdbClient(api_key=api_key)

    today = date.today().strftime("%Y%m%d")
    out_path = raw_dir / f"tmdb_movies_{today}.ndjson"

    years = list(range(2018, 2026))
    max_pages = 2

    n = 0
    with out_path.open("w", encoding="utf-8") as f:
        for year in years:
            for page in range(1, max_pages + 1):
                payload = client.discover_movies(year=year, page=page)
                for movie in payload.get("results", []):
                    movie_id = int(movie["id"])
                    details = client.movie_details(movie_id)
                    f.write(json.dumps(details, ensure_ascii=False) + "\n")
                    n += 1

    print(f"Wrote raw: {out_path} (rows={n})")


if __name__ == "__main__":
    main()