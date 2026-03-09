from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any

import requests


@dataclass(frozen=True)
class TmdbClient:
    api_key: str
    base_url: str = "https://api.themoviedb.org/3"
    sleep_s: float = 0.05

    def _get(self, path: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        url = f"{self.base_url}{path}"
        p = {"api_key": self.api_key, **(params or {})}

        r = requests.get(url, params=p, timeout=30)
        if r.status_code == 429:
            time.sleep(2.0)
            r = requests.get(url, params=p, timeout=30)

        r.raise_for_status()
        time.sleep(self.sleep_s)
        return r.json()

    def discover_movies(self, year: int, page: int = 1) -> dict[str, Any]:
        return self._get(
            "/discover/movie",
            params={
                "primary_release_year": year,
                "sort_by": "popularity.desc",
                "page": page,
                "vote_count.gte": 50,
            },
        )

    def movie_details(self, movie_id: int) -> dict[str, Any]:
        return self._get(f"/movie/{movie_id}")